# docx_generator.py
"""
DOCX Generator
Creates professional DOCX documents in 6x9 inch book format

- Chapter headers: Heading 1 in two lines -> "CHAPTER N" (line break) "<Chapter Title>"
- Subchapters: Heading 2 with ONLY the subchapter title (no chapter prefix)
- Headers color: black; Heading 1 & 2 centered
- Body text: justified
- Real Table of Contents (updates in Word)
- Integrated pre/post formatting:
    * PRE: clean_text_pre(...) on intro/chapters/subchapters (removes *, #, generic headings, collapses blanks)
    * POST: format_file(...) on the saved .docx (centers headers, justifies lists/body, removes duplicate headers, stray symbols)
"""

import os
import re
import json
import logging
from datetime import datetime
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# --- Optional import for extra non-fiction cleanup ---
try:
    from generators.non_fiction_generator import clean_non_fiction_output
except Exception:
    def clean_non_fiction_output(t: str) -> str:
        return t

# >>> Formatter utilities <<<
from book_formatter import clean_text_pre, format_file

# --- Logging setup ---
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


class DOCXGenerator:
    def __init__(self):
        self.page_width = Inches(6)   # 6 inches
        self.page_height = Inches(9)  # 9 inches
        self.margin = Inches(0.75)    # 0.75 inch margins
        self._chapter_counter = 0

    # ----------------- PUBLIC -----------------

    def generate_from_metadata(self, title: str, description: str, category: str, niche: str, content: str = None) -> str:
        """
        Build a full book (intro + ALL chapters + ALL subchapters) and save DOCX.
        Adds detailed logging around each AI/generation step.
        """
        logger.info("📖 Starting DOCX generation")
        logger.info("Title: %s", title)
        logger.info("Description: %s", description)
        logger.info("Category: %s | Niche: %s", category, niche)

        # Import here to avoid circular imports at module load time
        from generators.fiction_generator import fiction_generator
        from generators.non_fiction_generator import non_fiction_generator
        from ai_service import ai_service

        # 1) TOC via AI (with fallback)
        try:
            chapter_structure, _ = self.generate_toc_from_ai(title, description)
            if not chapter_structure:
                logger.warning("TOC generation returned empty structure; using minimal fallback.")
                chapter_structure = {"Chapter 1": {"subchapters": {"Section 1.1": {}, "Section 1.2": {}}}}
        except Exception as e:
            logger.exception("❌ Exception while generating TOC; applying fallback.")
            chapter_structure = {"Chapter 1": {"subchapters": {"Section 1.1": {}, "Section 1.2": {}}}}

        # 2) Introduction (no auto headers inside) + PRE-CLEAN
        intro_prompt = (
            f"Write an informative introduction for a book titled '{title}'. "
            f"Description: {description}. The introduction should clearly state the book's purpose and scope."
        )
        try:
            introduction = ai_service.generate_chapter_content(intro_prompt)
            if introduction is None or (isinstance(introduction, str) and not introduction.strip()):
                logger.error("❌ Introduction generation returned empty content.")
                introduction = "⚠️ Introduction could not be generated."
            if isinstance(introduction, str) and introduction.strip().lower().startswith("error:"):
                logger.error("❌ Introduction generator reported error: %s", introduction)
                introduction = f"⚠️ Introduction failed.\n\n{introduction}"
            introduction = self._normalize_generated_text(introduction, is_sub=False)
            introduction = clean_text_pre(introduction)  # <<< PRE
        except Exception:
            logger.exception("❌ Exception during introduction generation; inserting fallback text.")
            introduction = "⚠️ Introduction could not be generated due to an error."

        # 3) Build ALL chapters + subchapters (we’ll render headings in DOCX, not as markdown) + PRE-CLEAN each
        def build(structure, category, niche, title, description):
            blocks = []
            for chapter_title, chapter_data in structure.items():
                # Chapter
                try:
                    if (category or "").strip().lower() == "fiction":
                        ch = fiction_generator.generate_chapter_content(title, description, niche, chapter_title)
                    else:
                        ch = non_fiction_generator.generate_chapter_content(title, description, category, chapter_title)
                        ch = clean_non_fiction_output(ch)

                    if ch is None or (isinstance(ch, str) and not ch.strip()):
                        logger.error("❌ Empty chapter content for '%s'.", chapter_title)
                        ch = f"⚠️ Failed to generate content for chapter: {chapter_title}"
                    if isinstance(ch, str) and ch.strip().lower().startswith("error:"):
                        logger.error("❌ Chapter generator error for '%s': %s", chapter_title, ch)
                        ch = f"⚠️ Error while generating chapter '{chapter_title}'.\n\n{ch}"

                    ch = self._normalize_generated_text(ch, is_sub=False)
                    ch = clean_text_pre(ch)  # <<< PRE
                except Exception:
                    logger.exception("❌ Exception generating chapter '%s'", chapter_title)
                    ch = f"⚠️ Exception occurred while generating chapter '{chapter_title}'."

                blocks.append(("CHAPTER", chapter_title, ch))

                # Subchapters
                subs = (chapter_data or {}).get("subchapters", {}) or {}
                for sub_title in subs.keys():
                    try:
                        if (category or "").strip().lower() == "fiction":
                            sub = fiction_generator.generate_subchapter_content(
                                title, description, niche, chapter_title, sub_title
                            )
                        else:
                            sub = non_fiction_generator.generate_subchapter_content(
                                title, description, category, chapter_title, sub_title
                            )
                            sub = clean_non_fiction_output(sub)

                        if sub is None or (isinstance(sub, str) and not sub.strip()):
                            logger.error("❌ Empty subchapter content for '%s' → '%s'.", chapter_title, sub_title)
                            sub = f"⚠️ Failed to generate content for subchapter: {sub_title}"
                        if isinstance(sub, str) and sub.strip().lower().startswith("error:"):
                            logger.error("❌ Subchapter generator error for '%s' → '%s': %s", chapter_title, sub_title, sub)
                            sub = f"⚠️ Error while generating subchapter '{sub_title}'.\n\n{sub}"

                        sub = self._normalize_generated_text(sub, is_sub=True)
                        sub = clean_text_pre(sub)  # <<< PRE
                    except Exception:
                        logger.exception("❌ Exception generating subchapter '%s' → '%s'", chapter_title, sub_title)
                        sub = f"⚠️ Exception occurred while generating subchapter '{sub_title}'."

                    blocks.append(("SUB", sub_title, sub))
            return blocks

        try:
            blocks = build(chapter_structure, category, niche, title, description)
            if not blocks:
                logger.warning("Generated blocks list is empty; inserting fallback block.")
                blocks = [("CHAPTER", "Chapter 1", "⚠️ No content was generated.")]
        except Exception:
            logger.exception("❌ Exception while building content blocks; using single fallback block.")
            blocks = [("CHAPTER", "Chapter 1", "⚠️ No content was generated due to an error.")]

        # 4) Render directly to DOCX with precise styles
        try:
            output_path = self._render_docx(title, description, category, niche, introduction, blocks)
        except Exception:
            logger.exception("❌ Exception while rendering DOCX")
            raise

        # >>> POST: open the saved .docx, tidy layout, remove duplicates/symbols, center headers, justify lists/body
        try:
            logger.info("🧹 Running post-formatting on DOCX: %s", output_path)
            output_path = format_file(output_path)
            logger.info("✅ Post-formatting complete: %s", output_path)
        except Exception:
            logger.exception("⚠️ Post-formatting failed; returning unformatted file.")
            # keep original output_path

        logger.info("✅ DOCX generation pipeline complete: %s", output_path)
        return output_path

    # ----------------- RENDERING -----------------

    def _render_docx(self, title, description, category, niche, introduction, blocks, output_path: str = None) -> str:
        logger.info("🧩 Rendering DOCX (title page, TOC, chapters, subchapters)")
        doc = Document()

        # Page size & margins
        section = doc.sections[0]
        section.page_width = self.page_width
        section.page_height = self.page_height
        section.left_margin = self.margin
        section.right_margin = self.margin
        section.top_margin = self.margin
        section.bottom_margin = self.margin

        # Styles
        self._configure_styles(doc)

        # Title page
        self._add_title_page(doc, title, category, niche)

        # Real Table of Contents (Word will populate on open via Update Field)
        self._add_table_of_contents(doc)

        # Reset chapter counter for this document
        self._chapter_counter = 0

        # Introduction (not as a chapter header)
        if (introduction or "").strip():
            self._add_body_text(doc, introduction)

        # Chapters & subchapters
        for kind, heading, body in blocks:
            if kind == "CHAPTER":
                self._chapter_counter += 1
                self._add_chapter_header(doc, self._chapter_counter, heading)
                if (body or "").strip():
                    self._add_body_text(doc, body)
            elif kind == "SUB":
                self._add_subchapter_header(doc, heading)
                if (body or "").strip():
                    self._add_body_text(doc, body)

        # Final page
        self._add_final_page(doc)

        # Output path
        if not output_path:
            books_dir = "generated_books"
            os.makedirs(books_dir, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_title = (title or "untitled").strip().replace(" ", "_")
            safe_title = "".join(ch for ch in safe_title if ch.isalnum() or ch in ("_", "-", "."))
            filename = f"{safe_title}_{timestamp}.docx"
            output_path = os.path.join(books_dir, filename)

        doc.save(output_path)
        logger.info("💾 DOCX saved: %s", output_path)
        return output_path

    # ----------------- TOC (robust) -----------------

    def generate_toc_from_ai(self, title, description, max_chapters: int = 12, max_subchapters: int = 5):
        """
        Ask AI for TOC as strict JSON; fallback to defaults.
        Returns: (structure_dict, toc_text)
        """
        from ai_service import ai_service

        logger.info("🧠 Generating TOC via AI (max %d chapters, %d subs each)", max_chapters, max_subchapters)

        toc_prompt = (
            "Return ONLY JSON. No prose.\n\n"
            '{"chapters":[{"title":"Chapter 1 Title", "subchapters":["Sub 1","Sub 2"]}]}\n\n'
            f"Book title: {title}\nDescription: {description}\n"
            f"Limit to at most {max_chapters} chapters and {max_subchapters} subchapters each."
        )

        raw = ai_service.generate_book_content(toc_prompt)
        if raw is None or not str(raw).strip():
            logger.warning("TOC AI returned empty response; using default structure.")
            return self._default_structure()

        def extract_json(s: str) -> str:
            m = re.search(r"\{.*\}", s, flags=re.S)
            return m.group(0) if m else s

        try:
            data = json.loads(extract_json(raw))
            structure = {}
            for ch in data.get("chapters", []):
                tt = (ch.get("title") or "").strip()
                if not tt:
                    continue
                subs = [x.strip() for x in (ch.get("subchapters") or []) if str(x).strip()]
                structure[tt] = {"subchapters": {s: {} for s in subs}}

            if not structure:
                logger.warning("TOC AI parsed but empty; using default structure.")
                return self._default_structure()

            toc_text = "\n".join(
                [f"{i+1}. {t}" for i, t in enumerate(structure.keys())] +
                [f"    - {s}" for t in structure.values() for s in t["subchapters"].keys()]
            )
            logger.info("✅ TOC generated with %d chapters", len(structure))
            return structure, toc_text
        except Exception:
            logger.exception("❌ Failed to parse TOC JSON; using default structure.")
            return self._default_structure()

    def _default_structure(self, n_ch=8, n_sub=4):
        struct = {}
        for i in range(1, n_ch + 1):
            ct = f"Chapter {i}"
            struct[ct] = {"subchapters": {f"Section {i}.{j}": {} for j in range(1, n_sub + 1)}}
        toc_txt = "\n".join([f"{i+1}. {t}" for i, t in enumerate(struct.keys())])
        return struct, toc_txt

    # ----------------- INTERNAL: Helpers & Formatting -----------------

    def _normalize_generated_text(self, text: str, is_sub: bool) -> str:
        """Strip any model-added headings and generic 'Chapter/Subchapter Content' headers at the start."""
        t = (text or "").lstrip("\ufeff").strip()
        if not t:
            return ""
        lines = t.splitlines()

        drop_patterns = [
            r"^\s*##\s*chapter content\s*$",
            r"^\s*###\s*subchapter content\s*$",
            r"^\s*chapter content\s*$",
            r"^\s*subchapter content\s*$",
            r"^\s*##\s+.*",   # drop any H2 at the very start
            r"^\s*###\s+.*",  # drop any H3 at the very start
        ]

        i = 0
        while i < len(lines) and lines[i].strip() == "":
            i += 1

        if i < len(lines):
            first = lines[i]
            if any(re.match(p, first, flags=re.I) for p in drop_patterns):
                i += 1
                while i < len(lines) and lines[i].strip() == "":
                    i += 1

        cleaned = "\n".join(lines[i:]).lstrip()
        cleaned = self._reduce_bullet_lists(cleaned)
        cleaned = self._strip_redacted_markers(cleaned)
        return cleaned


    def _strip_redacted_markers(self, text: str) -> str:
        if not text:
            return ""
        cleaned = re.sub(r'\s*\[REDACTED:[^\]]*\]\s*', '\n\n', text)
        return cleaned

    def _reduce_bullet_lists(self, text: str) -> str:
        """Convert markdown-style bullet and number lists into plain paragraphs."""
        if not text:
            return ""
        lines = text.splitlines()
        normalized = []
        for line in lines:
            stripped = line.strip()
            if not stripped:
                normalized.append(line)
                continue
            indent = line[: len(line) - len(line.lstrip())]
            if re.match(r'^[-*•]\s+', stripped):
                content = re.sub(r'^[-*•]\s+', '', stripped)
                normalized.append(indent + self._normalize_bullet_line(content))
                continue
            if re.match(r'^\d+[\.)]\s+', stripped):
                content = re.sub(r'^\d+[\.)]\s+', '', stripped)
                normalized.append(indent + self._normalize_bullet_line(content))
                continue
            normalized.append(line)
        return "\n".join(normalized)


    def _normalize_bullet_line(self, text: str) -> str:
        t = (text or "").strip()
        if not t:
            return ""
        first = t[0]
        if first.isalpha() and first.islower():
            t = first.upper() + t[1:]
        if t[-1] not in ".!?" and not t.endswith(('"', "'", ")", "]", "}")):
            t += "."
        return t

    def _configure_styles(self, doc):
        styles = doc.styles

        # Title style (black, centered)
        title_style = styles['Title']
        title_style.font.size = Pt(24)
        title_style.font.bold = True
        title_style.font.color.rgb = RGBColor(0, 0, 0)
        title_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title_style.paragraph_format.space_after = Pt(24)

        # Heading 1 (black, centered)
        h1 = styles['Heading 1']
        h1.font.size = Pt(16)
        h1.font.bold = True
        h1.font.color.rgb = RGBColor(0, 0, 0)
        h1.paragraph_format.space_before = Pt(24)
        h1.paragraph_format.space_after = Pt(12)
        h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Heading 2 (black, centered)
        h2 = styles['Heading 2']
        h2.font.size = Pt(14)
        h2.font.bold = True
        h2.font.color.rgb = RGBColor(0, 0, 0)
        h2.paragraph_format.space_before = Pt(18)
        h2.paragraph_format.space_after = Pt(6)
        h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Heading 3 (unused here, but consistent)
        h3 = styles['Heading 3']
        h3.font.size = Pt(12)
        h3.font.bold = True
        h3.font.color.rgb = RGBColor(0, 0, 0)
        h3.paragraph_format.space_before = Pt(12)
        h3.paragraph_format.space_after = Pt(3)

        # Normal (justified)
        normal = styles['Normal']
        normal.font.size = Pt(11)
        normal.font.name = 'Times New Roman'
        normal.font.color.rgb = RGBColor(0, 0, 0)
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.line_spacing = 1.15
        normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def _add_title_page(self, doc, title, category, niche):
        for _ in range(8):
            doc.add_paragraph()

        title_para = doc.add_paragraph(title or "Untitled Book"); title_para.style = 'Title'
        doc.add_paragraph()
        cp = doc.add_paragraph(f"Category: {str(category).title()}"); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        np = doc.add_paragraph(f"Niche: {str(niche).replace('_',' ').title()}"); np.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_paragraph()
        dp = doc.add_paragraph(f"Generated on: {datetime.now().strftime('%B %d, %Y')}"); dp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        doc.add_page_break()

    def _add_table_of_contents(self, doc):
        # Visible heading
        toc_heading = doc.add_paragraph("Table of Contents")
        toc_heading.style = 'Heading 1'

        # Insert a real TOC field: TOC \o "1-2" \h \z \u  (we only use H1 & H2)
        p = doc.add_paragraph()
        r = p.add_run()

        fld_begin = OxmlElement('w:fldChar'); fld_begin.set(qn('w:fldCharType'), 'begin')
        instr_text = OxmlElement('w:instrText'); instr_text.set(qn('xml:space'), 'preserve')
        instr_text.text = r'TOC \o "1-2" \h \z \u'
        fld_separate = OxmlElement('w:fldChar'); fld_separate.set(qn('w:fldCharType'), 'separate')
        fld_end = OxmlElement('w:fldChar'); fld_end.set(qn('w:fldCharType'), 'end')

        r._r.append(fld_begin); r._r.append(instr_text); r._r.append(fld_separate); r._r.append(fld_end)

        doc.add_page_break()

    def _add_chapter_header(self, doc, chapter_number: int, chapter_title: str):
        """One Heading 1 paragraph with a line break between 'CHAPTER N' and the title."""
        p = doc.add_paragraph()
        p.style = 'Heading 1'
        run = p.add_run(f"CHAPTER {chapter_number}")
        run.add_break()  # line break in same H1 paragraph
        p.add_run(chapter_title)

    def _add_subchapter_header(self, doc, sub_title: str):
        """Subchapter as Heading 2 with only the subchapter title."""
        p = doc.add_paragraph(sub_title)
        p.style = 'Heading 2'

    def _add_body_text(self, doc, text: str):
        """Add body text, preserving simple paragraphs and lists."""
        lines = (text or "").split('\n')
        for line in lines:
            s = line.rstrip()
            if not s:
                doc.add_paragraph()
                continue

            if s.startswith('- '):
                p = doc.add_paragraph(s[2:].strip(), style='List Bullet')
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            elif re.match(r'^\d+\.\s+', s):
                p = doc.add_paragraph(re.sub(r'^\d+\.\s+', '', s), style='List Number')
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            elif s.startswith('**') and s.endswith('**') and len(s) > 4:
                p = doc.add_paragraph(); run = p.add_run(s[2:-2].strip()); run.bold = True
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            else:
                p = doc.add_paragraph(s); p.style = 'Normal'
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def _add_final_page(self, doc):
        doc.add_page_break()
        fp = doc.add_paragraph("Book Generation Complete"); fp.style = 'Heading 1'
        doc.add_paragraph()
        info = (
            "This book was automatically generated using the Intelligent Content Generation System.\n\n"
            "Consider reviewing, adding examples, formatting for your target platform, and proofreading."
        )
        p = doc.add_paragraph(info)
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY


# Singleton
docx_generator = DOCXGenerator()
