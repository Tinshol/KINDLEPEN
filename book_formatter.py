"""
Comprehensive Book Formatter

What it does (drop-in utility):
- TEXT (pre-DOCX): remove all asterisks (*) and hashes (#) from content strings
- TEXT: prune generic headings like "Chapter Content" / "Subchapter Content"
- DOCX: center-align Heading 1 & Heading 2, justify all body/list text
- DOCX: remove duplicate consecutive headers (H1/H2) and stray blank lines
- DOCX: remove any '#' or '*' characters that slipped into paragraphs/runs
- DOCX: remove generic headings ("Chapter Content", "Subchapter Content")

How to use:
1) Pre-clean a big text string before you render a DOCX:
    from book_formatter import clean_text_pre
    content = clean_text_pre(content)

2) Post-format an existing .docx (preferred after you generate it):
    from book_formatter import format_file
    out_path = format_file("generated_books/your_book.docx")  # returns output path
"""

import os
import re
from typing import Optional
from docx import Document
from docx.text.paragraph import Paragraph
from docx.enum.text import WD_ALIGN_PARAGRAPH


# ----------------------------- TEXT PREPROCESSING ----------------------------- #

_GENERIC_HEADING_PATTERNS = [
    r"^\s*chapter\s*content\s*$",
    r"^\s*subchapter\s*content\s*$",
]

def _remove_styling_chars(text: str, remove_hashes: bool = True, remove_asterisks: bool = True) -> str:
    """Remove '#' and/or '*' from text entirely."""
    if not text:
        return text
    if remove_hashes:
        text = text.replace("#", "")
    if remove_asterisks:
        text = text.replace("*", "")
    return text

def _prune_generic_headings(text: str) -> str:
    """Remove generic headings like 'Chapter Content'/'Subchapter Content' if they appear on their own lines."""
    if not text:
        return text
    lines = text.splitlines()
    out = []
    for ln in lines:
        if any(re.match(pat, ln.strip(), flags=re.I) for pat in _GENERIC_HEADING_PATTERNS):
            continue
        out.append(ln)
    return "\n".join(out)

def _collapse_blank_lines(text: str) -> str:
    """Collapse 3+ blank lines to max 2, and strip leading/trailing whitespace."""
    if not text:
        return text
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()

def clean_text_pre(text: str, remove_hashes: bool = True, remove_asterisks: bool = True) -> str:
    """
    Pre-clean a markdown-like content string before DOCX generation:
    - remove '#' and '*'
    - drop generic placeholder headings
    - collapse excessive blank lines
    """
    t = (text or "")
    t = _remove_styling_chars(t, remove_hashes=remove_hashes, remove_asterisks=remove_asterisks)
    t = _prune_generic_headings(t)
    t = _collapse_blank_lines(t)
    return t


# ----------------------------- DOCX POST-PROCESS ----------------------------- #

def _paragraph_has_field_char(p: Paragraph) -> bool:
    """Detect Word field code fragments (e.g., TOC). If present, we avoid modifying text runs."""
    return "w:fldChar" in p._p.xml

def _normalize_runs_text(p: Paragraph, remove_hashes: bool = True, remove_asterisks: bool = True) -> None:
    """Strip '#' and '*' from every run in a paragraph (unless it's a field-code paragraph)."""
    if _paragraph_has_field_char(p):
        return
    for r in p.runs:
        txt = r.text or ""
        if remove_hashes:
            txt = txt.replace("#", "")
        if remove_asterisks:
            txt = txt.replace("*", "")
        r.text = txt

def _paragraph_is_generic_heading(p: Paragraph) -> bool:
    """Is the paragraph exactly one of the generic placeholder headings?"""
    t = (p.text or "").strip()
    return any(re.match(pat, t, flags=re.I) for pat in _GENERIC_HEADING_PATTERNS)

def _delete_paragraph(p: Paragraph) -> None:
    """Remove a paragraph from the document."""
    element = p._element
    parent = element.getparent()
    if parent is not None:
        parent.remove(element)

def _is_heading(p: Paragraph) -> bool:
    s = p.style.name if p.style else ""
    return s in ("Heading 1", "Heading 2")

def _heading_level(p: Paragraph) -> int:
    s = p.style.name if p.style else ""
    return 1 if s == "Heading 1" else 2 if s == "Heading 2" else 0

def _normalize_alignment(p: Paragraph) -> None:
    """Center headers; justify everything else (including lists)."""
    lvl = _heading_level(p)
    if lvl in (1, 2):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def _remove_consecutive_duplicate_headers(doc: Document) -> None:
    """
    Remove consecutive duplicate H1/H2 paragraphs (same normalized text).
    Keeps the first, deletes the following duplicates in a run.
    """
    prev_h1 = None
    prev_h2 = None
    i = 0
    while i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        if not _is_heading(p):
            # reset trackers when encountering body
            prev_h1 = None
            prev_h2 = None
            i += 1
            continue

        lvl = _heading_level(p)
        text_norm = (p.text or "").strip().lower()

        if lvl == 1:
            if prev_h1 is not None and text_norm == prev_h1:
                _delete_paragraph(p)
                # do not increment i; list shrank
                continue
            prev_h1 = text_norm
            prev_h2 = None  # entering new H1 resets H2 tracker

        elif lvl == 2:
            if prev_h2 is not None and text_norm == prev_h2:
                _delete_paragraph(p)
                continue
            prev_h2 = text_norm

        i += 1

def _remove_spurious_blanks(doc: Document) -> None:
    """Remove sequences of more than one completely empty paragraph."""
    i = 0
    prev_empty = False
    while i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        empty = (p.text or "").strip() == ""
        if empty and prev_empty:
            _delete_paragraph(p)
            continue
        prev_empty = empty
        i += 1

def _drop_generic_heading_paragraphs(doc: Document) -> None:
    """Delete paragraphs that equal 'Chapter Content'/'Subchapter Content'."""
    i = 0
    while i < len(doc.paragraphs):
        p = doc.paragraphs[i]
        if _paragraph_is_generic_heading(p):
            _delete_paragraph(p)
            continue
        i += 1

def _justify_lists(doc: Document) -> None:
    """Ensure bullet/numbered list paragraphs are justified."""
    for p in doc.paragraphs:
        name = p.style.name if p.style else ""
        if name.startswith("List "):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

def format_document(doc: Document, *, remove_hashes: bool = True, remove_asterisks: bool = True) -> Document:
    """
    Apply comprehensive formatting to an in-memory python-docx Document.

    - Strip '#' and '*' from paragraph runs
    - Center Heading 1 & 2, justify all other paragraphs
    - Remove duplicate consecutive headers (H1/H2)
    - Remove generic placeholder headings
    - Remove excessive blank paragraphs
    - Ensure list paragraphs are justified
    """
    # 1) Clean runs & set alignment
    for p in doc.paragraphs:
        _normalize_runs_text(p, remove_hashes=remove_hashes, remove_asterisks=remove_asterisks)
        _normalize_alignment(p)

    # 2) Remove placeholder headings, duplicates, and blank spam
    _drop_generic_heading_paragraphs(doc)
    _remove_consecutive_duplicate_headers(doc)
    _remove_spurious_blanks(doc)

    # 3) Lists: enforce justification
    _justify_lists(doc)

    return doc

def format_file(input_path: str, output_path: Optional[str] = None,
                *, remove_hashes: bool = True, remove_asterisks: bool = True) -> str:
    """
    Load a .docx, apply formatting, and save.
    Returns the path to the formatted file.
    """
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"File not found: {input_path}")

    doc = Document(input_path)
    format_document(doc, remove_hashes=remove_hashes, remove_asterisks=remove_asterisks)

    if not output_path:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_formatted{ext}"

    doc.save(output_path)
    return output_path
