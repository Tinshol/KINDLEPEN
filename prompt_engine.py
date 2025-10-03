"""
Prompt Engine
Generates dynamic, intelligent prompts based on book metadata and content strategy
"""

from content_strategy import generate_prompt_from_strategy, get_content_strategy
from metadata_analyzer import metadata_analyzer

class PromptEngine:
    def __init__(self):
        self.metadata_analyzer = metadata_analyzer

    def generate_content_prompt(self, title: str, description: str, category: str = "", niche: str = "") -> str:
        """
        Generate a comprehensive content generation prompt
        """
        # Analyze metadata if category/niche not provided
        if not category or not niche:
            analysis = self.metadata_analyzer.analyze_metadata(title, description, category)
            category = analysis["category"]
            niche = analysis["niche"]
        
        # Get content strategy
        strategy = get_content_strategy(category, niche)
        
        # Generate base prompt from strategy
        base_prompt = generate_prompt_from_strategy(strategy, title, description)
        
        # Add category-specific enhancements
        enhanced_prompt = self._enhance_prompt(base_prompt, category, niche, title, description)
        
        return enhanced_prompt

    def _enhance_prompt(self, base_prompt: str, category: str, niche: str, title: str, description: str) -> str:
        """
        Enhance prompt with category-specific instructions
        """
        enhancements = {
            "fiction": self._enhance_fiction_prompt,
            "non-fiction": self._enhance_non_fiction_prompt,
            "children": self._enhance_children_prompt
        }
        
        enhancer = enhancements.get(category, self._enhance_general_prompt)
        return enhancer(base_prompt, niche, title, description)

    def _enhance_fiction_prompt(self, base_prompt: str, niche: str, title: str, description: str) -> str:
        """Enhance fiction prompts"""
        enhancements = [
            "Develop compelling characters with depth and personality.",
            "Create an engaging plot with conflict and resolution.",
            "Build a vivid setting that immerses the reader.",
            "Use descriptive language to create atmosphere and mood.",
            "Include dialogue that reveals character and advances the story.",
            "Maintain consistent pacing throughout the narrative."
        ]
        
        niche_specific = {
            "fantasy": [
                "Include magical elements and world-building details.",
                "Create unique creatures, magic systems, or fantasy realms.",
                "Balance wonder with relatable human experiences."
            ],
            "romance": [
                "Focus on emotional connection and relationship development.",
                "Include romantic tension and heartfelt moments.",
                "Create believable chemistry between characters."
            ],
            "mystery": [
                "Plant clues throughout the story for the reader to discover.",
                "Maintain suspense and keep readers guessing.",
                "Create a satisfying reveal and resolution."
            ]
        }
        
        return self._build_enhanced_prompt(base_prompt, enhancements, niche_specific.get(niche, []))

    def _enhance_non_fiction_prompt(self, base_prompt: str, niche: str, title: str, description: str) -> str:
        """Enhance non-fiction prompts"""
        enhancements = [
            "Provide practical, actionable advice and strategies.",
            "Include real-world examples and case studies.",
            "Use clear, concise language that's easy to understand.",
            "Structure information logically with headings and subheadings.",
            "Include exercises, worksheets, or reflection questions where appropriate.",
            "Cite relevant research or data to support claims.",
            "Make complex concepts accessible to the target audience."
        ]
        # Guardrail to prevent fictional narratives in non-fiction output
        enhancements.append("Important: Do NOT include fictional characters, invented scenarios, or storytelling. Use only factual examples or anonymized real-world cases.")

        niche_specific = {
            "self-help": [
                "Focus on personal transformation and growth.",
                "Include motivational stories and success examples.",
                "Provide step-by-step guidance for implementation.",
                "Address common challenges and solutions."
            ],
            "educational": [
                "Present information in a structured, learning-friendly format.",
                "Include examples, diagrams, and learning activities.",
                "Break down complex topics into digestible chunks.",
                "Include review questions or knowledge checks."
            ],
            "cookbook": [
                "Provide clear, precise measurements and instructions.",
                "Include cooking tips, variations, and serving suggestions.",
                "Add nutritional information where relevant.",
                "Include beautiful descriptions of dishes and flavors."
            ],
            "business": [
                "Focus on practical business strategies and implementation.",
                "Include case studies and real business examples.",
                "Provide frameworks and templates for business planning.",
                "Address common business challenges and solutions."
            ]
        }
        
        return self._build_enhanced_prompt(base_prompt, enhancements, niche_specific.get(niche, []))

    def _enhance_children_prompt(self, base_prompt: str, niche: str, title: str, description: str) -> str:
        """Enhance children's book prompts"""
        enhancements = [
            "Use simple, age-appropriate language.",
            "Include repetitive patterns or rhyming for younger readers.",
            "Create engaging, relatable characters for children.",
            "Include educational elements and learning opportunities.",
            "Use vivid, descriptive language to spark imagination.",
            "Keep sentences short and paragraphs brief.",
            "Include positive messages and moral lessons."
        ]
        
        niche_specific = {
            "picture_books": [
                "Create content suitable for reading aloud.",
                "Include opportunities for illustrations on every page.",
                "Use rhythmic language and repetition.",
                "Keep stories simple with clear beginnings and endings."
            ],
            "educational_children": [
                "Focus on specific learning objectives.",
                "Include interactive elements and questions.",
                "Make learning fun and engaging.",
                "Use familiar concepts and everyday situations."
            ]
        }
        
        return self._build_enhanced_prompt(base_prompt, enhancements, niche_specific.get(niche, []))

    def _enhance_general_prompt(self, base_prompt: str, niche: str, title: str, description: str) -> str:
        """Enhance general prompts"""
        enhancements = [
            "Create engaging, well-structured content.",
            "Use appropriate tone for the subject matter.",
            "Provide value and useful information to readers.",
            "Maintain consistency in style and approach.",
            "Ensure content is original and plagiarism-free.",
            "Adapt content to the target audience's needs."
        ]
        
        return self._build_enhanced_prompt(base_prompt, enhancements, [])

    def _build_enhanced_prompt(self, base_prompt: str, general_enhancements: list, niche_enhancements: list) -> str:
        """Build the final enhanced prompt"""
        prompt_parts = [base_prompt]
        
        # Add general enhancements
        prompt_parts.append("\nAdditional instructions:")
        for enhancement in general_enhancements:
            prompt_parts.append(f"- {enhancement}")
        
        # Add niche-specific enhancements
        if niche_enhancements:
            prompt_parts.append("\nNiche-specific requirements:")
            for enhancement in niche_enhancements:
                prompt_parts.append(f"- {enhancement}")
        
        # Add quality requirements
        prompt_parts.append("\nQuality requirements:")
        prompt_parts.append("- Ensure content is engaging and holds reader interest")
        prompt_parts.append("- Maintain consistent tone and style throughout")
        prompt_parts.append("- Use appropriate vocabulary for the target audience")
        prompt_parts.append("- Check for grammatical accuracy and readability")
        prompt_parts.append("- Make sure content flows logically from section to section")
        
        return "\n".join(prompt_parts)

    def generate_chapter_prompt(self, chapter_title: str, chapter_purpose: str, overall_context: str) -> str:
        """
        Generate prompt for a specific chapter
        """
        return f"""
Write a chapter titled "{chapter_title}".

Chapter purpose: {chapter_purpose}

Overall book context: {overall_context}

Instructions:
- Write detailed, comprehensive content for this chapter that aligns with the context above.
- Develop the chapter fully with examples and clear explanations. For non-fiction topics, rely on real-world cases or anonymized anecdotes rather than invented stories; for fiction, craft immersive scenes consistent with the genre.
- Present the material primarily in flowing paragraphs with smooth transitions. Use bullet or numbered lists only when they meaningfully improve clarity, and keep them short.
- Ensure the content advances the main topic appropriately and maintains consistency with the rest of the book.
- Provide practical value in a warm, professional tone that feels human and supportive.
- Flow naturally from previous content, set up subsequent content effectively, and aim for approximately 600-1000 words.
"""

# Singleton instance
prompt_engine = PromptEngine()


        # --- Added by fixer: Non-fiction kill switch text ---
NON_FICTION_KILL_SWITCH = """
ABSOLUTE RULES (must follow):
- This is non-fiction. Do NOT invent fictional characters or dramatic scenes; rely on real-world style explanations or anonymized case studies.
- Do NOT address the reader as "dear reader" or use flowery filler.
- Write primarily in cohesive paragraphs with natural transitions. Bullet or numbered lists should appear only when they genuinely improve clarity, and they must stay brief.
- Maintain a warm, professional tone that feels human and supportive while delivering practical, evidence-informed advice.
"""


def append_non_fiction_rules(prompt_text: str, category: str = "") -> str:
    try:
        cat = (category or "").lower().replace("-", "_")
    except Exception:
        cat = ""
    NON_FICTION_CATS = {
        "non-fiction","non_fiction","general","self_help",
        "educational","business","health_fitness","health & fitness",
        "how_to","reference","study_guide"
    }
    return prompt_text + "\n" + NON_FICTION_KILL_SWITCH if cat in NON_FICTION_CATS else prompt_text



