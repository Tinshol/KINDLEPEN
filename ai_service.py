"""
AI Service for Content Generation
- Chapters/Subchapters: GPT-4.1 (primary)
- Outlines/TOC: o4-mini (primary)
- Automatic fallbacks + light retries
- No auto "Chapter Content"/"Subchapter Content" headers
- Compatible with OpenAI SDK v1.x and legacy v0.28.x
"""

import os
import time
import logging
from typing import List, Dict, Optional

# Try to load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        level=logging.INFO,
    )

# --- API key / model settings ---
OPENAI_API_KEY = (os.getenv("OPENAI_API_KEY") or "").strip()

# Primary models (override via env if needed)
BOOK_MODEL_CHAPTER = os.getenv("BOOK_MODEL_CHAPTER", "gpt-4.1")
BOOK_MODEL_SUBCHAPTER = os.getenv("BOOK_MODEL_SUBCHAPTER", "gpt-4.1")
BOOK_MODEL_OUTLINE = os.getenv("BOOK_MODEL_OUTLINE", "o4-mini")

# Fallback chains
FALLBACKS_CHAPTER = [m.strip() for m in os.getenv("BOOK_MODEL_CHAPTER_FALLBACKS", "gpt-4o,gpt-4-turbo,gpt-3.5-turbo").split(",") if m.strip()]
FALLBACKS_OUTLINE = [m.strip() for m in os.getenv("BOOK_MODEL_OUTLINE_FALLBACKS", "gpt-4.1,gpt-4o,gpt-3.5-turbo").split(",") if m.strip()]

# Temperatures (fiction vs non-fiction)
TEMP_NONFICTION = float(os.getenv("TEMP_NONFICTION", "0.35"))
TEMP_FICTION = float(os.getenv("TEMP_FICTION", "0.65"))


class AIService:
    """
    Keeps your old public API:
      - generate_chapter_content(prompt)
      - generate_subchapter_content(prompt)
      - generate_book_content(prompt)

    Internally auto-detects OpenAI SDK:
      * v1.x  -> openai.OpenAI().chat.completions.create(...)
      * 0.28  -> openai.ChatCompletion.create(...)
    """

    def __init__(self):
        self.api_key = OPENAI_API_KEY
        self.mode = None       # "v1" | "legacy" | None
        self.client = None     # v1 client or legacy module
        self._init_openai_client()

    def _init_openai_client(self):
        if not self.api_key:
            logger.warning("⚠️ OPENAI_API_KEY not found in environment variables")
            return
        try:
            import openai  # type: ignore
        except Exception as e:
            logger.exception("❌ 'openai' package not installed or import failed: %s", e)
            return

        # v1.x exposes OpenAI class; legacy exposes ChatCompletion on module
        try:
            if hasattr(openai, "OpenAI"):
                # v1.x
                self.client = openai.OpenAI(api_key=self.api_key)
                self.mode = "v1"
                logger.info("✅ OpenAI SDK v1.x initialized.")
            elif hasattr(openai, "ChatCompletion"):
                # legacy
                openai.api_key = self.api_key
                self.client = openai
                self.mode = "legacy"
                logger.info("✅ OpenAI legacy SDK (0.28.x) initialized.")
            else:
                logger.error("❌ 'openai' package present but no supported interface (no OpenAI/ChatCompletion).")
                self.client = None
                self.mode = None
        except Exception as e:
            logger.exception("❌ Failed initializing OpenAI client: %s", e)
            self.client = None
            self.mode = None

    # ---------------- helpers ----------------

    def _temperature_for_prompt(self, prompt: str) -> float:
        """Lower temperature for likely non-fiction; higher for fiction."""
        if not prompt:
            return TEMP_FICTION
        p = prompt.lower()
        non_fiction_cues = [
            "non-fiction", "nonfiction", "educational", "self-help", "self help",
            "business", "health", "fitness", "guide", "manual", "study", "sat",
            "how to", "reference", "exam", "tutorial", "workbook", "test prep", "prep",
        ]
        return TEMP_NONFICTION if any(k in p for k in non_fiction_cues) else TEMP_FICTION

    def _chat_completion(
        self,
        messages: List[Dict[str, str]],
        primary_model: str,
        *,
        max_tokens: int = 1000,
        temperature: float = 0.5,
        presence_penalty: float = 0.1,
        frequency_penalty: float = 0.1,
        retries: int = 2,
        fallback_models: Optional[List[str]] = None,
    ) -> str:
        """
        Small retry wrapper with optional fallback models.
        Works across both SDKs transparently.
        """
        if not self.api_key or not self.client or not self.mode:
            return "Error: OpenAI API key not configured or client not initialized."

        models_chain = [primary_model] + (fallback_models or [])
        last_err = None

        for model in models_chain:
            for attempt in range(retries + 1):
                try:
                    if self.mode == "v1":
                        # openai >= 1.x
                        resp = self.client.chat.completions.create(
                            model=model,
                            messages=messages,
                            max_tokens=max_tokens,
                            temperature=temperature,
                            presence_penalty=presence_penalty,
                            frequency_penalty=frequency_penalty,
                        )
                        text = (resp.choices[0].message.content or "").strip()
                    else:
                        # legacy 0.28.x
                        resp = self.client.ChatCompletion.create(
                            model=model,
                            messages=messages,
                            max_tokens=max_tokens,
                            temperature=temperature,
                            presence_penalty=presence_penalty,
                            frequency_penalty=frequency_penalty,
                        )
                        text = (resp["choices"][0]["message"]["content"] or "").strip()

                    if not text:
                        raise RuntimeError("empty response")
                    return text

                except Exception as e:
                    last_err = e
                    # brief backoff before retry / next model
                    time.sleep(0.8 * (attempt + 1))
                    continue

        return f"Error: generation failed ({type(last_err).__name__}: {last_err})"

    # ---------------- public API ----------------

    def generate_chapter_content(self, prompt: str) -> str:
        """Generate chapter content (no auto headers)."""
        system_prompt = (
            "You are a professional book author and content creator. "
            "Write high-quality chapter content aligned to the requested genre and audience. "
            "Use flowing paragraphs with natural transitions, keeping bullet or numbered lists for moments where they genuinely clarify complex information. "
            "Maintain a human, engaging voice and avoid filler."
        )
        temp = self._temperature_for_prompt(prompt)

        return self._chat_completion(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Generate comprehensive content for this chapter:\n\n{prompt}"},
            ],
            primary_model=BOOK_MODEL_CHAPTER,
            max_tokens=1000,
            temperature=temp,
            fallback_models=FALLBACKS_CHAPTER,
        )

    def generate_subchapter_content(self, prompt: str) -> str:
        """Generate subchapter content (no auto headers)."""
        system_prompt = (
            "You are a professional book author specializing in detailed subsection content. "
            "Provide focused, practical, and well-structured subchapter text. "
            "Write primarily in cohesive paragraphs, keeping any lists brief and purposeful, and do not invent characters or scenes unless explicitly asked."
        )
        temp = self._temperature_for_prompt(prompt)

        return self._chat_completion(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Generate detailed content for this subchapter:\n\n{prompt}"},
            ],
            primary_model=BOOK_MODEL_SUBCHAPTER,
            max_tokens=700,
            temperature=temp,
            fallback_models=FALLBACKS_CHAPTER,
        )

    def generate_book_content(self, prompt: str) -> str:
        """
        Generate long-form/outline/TOC content.
        Defaults to a cheaper model (o4-mini) with fallbacks.
        """
        system_prompt = (
            "You are a professional book architect. "
            "Generate logically structured outlines/TOCs with clear, concise headings."
        )
        # Outlines benefit from lower temperature to stay rigid
        temp = min(TEMP_NONFICTION, 0.4)

        return self._chat_completion(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Generate the requested book content or outline:\n\n{prompt}"},
            ],
            primary_model=BOOK_MODEL_OUTLINE,
            max_tokens=2000,
            temperature=temp,
            fallback_models=FALLBACKS_OUTLINE,
        )


# Singleton instance
ai_service = AIService()

