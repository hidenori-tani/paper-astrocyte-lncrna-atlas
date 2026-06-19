#!/usr/bin/env python3
"""Build Brain (Oxford) Original Article submission DOCX from v2_polished + v3_brain markdown."""

from __future__ import annotations
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path("/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain")
V2 = ROOT / "manuscript/v2_polished"
V3 = ROOT / "manuscript/v3_brain"
SUB = ROOT / "submission/03_brain_submission"

# ----- Citation mapping (PMID → reference number) ----------------------------

PMID_TO_REF = {
    "28099414": 1, "26108722": 2, "33589835": 3, "19782411": 4,
    "31042697": 5, "37774677": 6, "31316211": 7, "32341540": 8,
    "32341542": 9, "35381189": 10, "38907103": 11, "37217515": 12,
    "39402379": 13, "39402332": 14, "37466726": 15, "41006208": 16,
    "33353982": 17, "39207536": 18, "37205548": 19, "35778934": 20,
    "27783602": 21, "18587408": 22, "23932716": 23, "34045744": 24,
    "27027288": 25, "11156606": 26, "11799060": 27, "29409532": 28,
    "22115189": 29, "25516281": 30, "37669147": 31, "31691826": 32,
    "31066453": 33, "39607691": 34, "28945705": 35, "27257258": 36,
    "19001483": 37, "41884707": 38, "41923359": 39,
    "22369889": 45, "28190799": 46, "39673327": 47, "40282307": 48,
    "39699752": 49,
}
DOI_TO_REF = {"10.1101/2022.08.06.503062": 40, "10.1101/2021.12.16.473007": 44}
ARXIV_TO_REF = {"2006.04884": 43}
S_TO_REF = {"S1": 45, "S2": 46, "S3": 47, "S4": 48, "S5": 49}
NAME_TO_REF = {"Paszke": 41, "Pedregosa": 42}


def convert_citations(text: str) -> str:
    """Convert all in-text citation forms to numbered [N, M, ...] format.

    Handles:
    - Single PMID: [Author Year Journal, PMID:XXX]
    - Single DOI:  [Author Year, DOI:XXX]
    - Single arXiv: [Author Year, arXiv:XXX]
    - Compound brackets: [A, PMID:X; B, PMID:Y; ...] with semicolons
    - Parenthesised DOI: (Virshup et al., bioRxiv 2021, DOI:XXX) → [44]
    - Parenthesised name: (Chen et al., bioRxiv 2022) ← skip (already covered as ref 40 via DOI)
    - Bracketed name without PMID: [Paszke et al., NeurIPS 2019] → [41]
    - Self-citation S-tokens: [S1], [S1, S2]
    - Already-numeric: [N], [N, M] — preserved
    """
    # --- Step 1: Name-based brackets that have NO PMID/DOI (Paszke / Pedregosa) ---
    text = re.sub(r"\[Paszke[^\[\]]*\]", "[41]", text)
    text = re.sub(r"\[Pedregosa[^\[\]]*\]", "[42]", text)

    # --- Step 2: Parenthesised DOI citations (Virshup, etc.) ---
    # Replace whole `(Virshup et al., ... DOI:...)` block with `[44]`
    def repl_paren_doi(m):
        inner = m.group(0)
        for doi, ref in DOI_TO_REF.items():
            if doi in inner:
                return f"[{ref}]"
        return inner
    text = re.sub(r"\([^()]*DOI:\s*[0-9.]+/[^\s),]+[^()]*\)", repl_paren_doi, text)

    # --- Step 3: S-token compound brackets [S1, S2] ---
    def repl_s_compound(m):
        ss = re.findall(r"S(\d)", m.group(0))
        refs = []
        for s in ss:
            r = S_TO_REF.get("S" + s)
            if r and r not in refs:
                refs.append(r)
        if refs:
            return "[" + ", ".join(str(r) for r in refs) + "]"
        return m.group(0)
    text = re.sub(r"\[S\d(?:\s*,\s*S\d)+\]", repl_s_compound, text)

    # --- Step 3b: Mixed compound brackets [22, S4] or [S2, 30] ---
    def repl_mixed(m):
        inner = m.group(1)
        refs = []
        for tok in re.split(r"\s*,\s*", inner):
            tok = tok.strip()
            if tok.startswith("S") and tok[1:].isdigit():
                r = S_TO_REF.get(tok)
            elif tok.isdigit():
                r = int(tok)
            else:
                r = None
            if r and r not in refs:
                refs.append(r)
        if refs:
            return "[" + ", ".join(str(r) for r in refs) + "]"
        return m.group(0)
    text = re.sub(r"\[((?:\d+|S\d)(?:\s*,\s*(?:\d+|S\d))+)\]", repl_mixed, text)

    # --- Step 4: Single S-token [S1] ---
    for s, n in S_TO_REF.items():
        text = text.replace(f"[{s}]", f"[{n}]")

    # --- Step 5: Compound brackets with semicolons containing multiple PMID/DOI/arXiv ---
    def repl_compound(m):
        inner = m.group(1)
        refs = []
        for pmid in re.findall(r"PMID:(\d+)", inner):
            r = PMID_TO_REF.get(pmid)
            if r and r not in refs:
                refs.append(r)
        for doi in re.findall(r"DOI:\s*([0-9.]+/[^\s,;\]]+)", inner):
            r = DOI_TO_REF.get(doi.strip())
            if r and r not in refs:
                refs.append(r)
        for arxiv in re.findall(r"arXiv:\s*(\d+\.\d+)", inner):
            r = ARXIV_TO_REF.get(arxiv.strip())
            if r and r not in refs:
                refs.append(r)
        # Name fallback inside compound (rare)
        for name, nref in NAME_TO_REF.items():
            if name in inner and nref not in refs:
                refs.append(nref)
        if refs:
            return "[" + ", ".join(str(r) for r in refs) + "]"
        return m.group(0)
    text = re.sub(
        r"\[([^\[\]]*(?:PMID:\d+|DOI:[^;\]]+|arXiv:\d+\.\d+)[^\[\]]*(?:;[^\[\]]*(?:PMID:\d+|DOI:[^;\]]+|arXiv:\d+\.\d+)[^\[\]]*)+)\]",
        repl_compound,
        text,
    )

    # --- Step 6: Single PMID brackets ---
    def repl_pmid(m):
        pmid = m.group(1)
        r = PMID_TO_REF.get(pmid)
        return f"[{r}]" if r else m.group(0)
    text = re.sub(r"\[[^\[\]]*PMID:(\d+)[^\[\]]*\]", repl_pmid, text)

    # --- Step 7: Single DOI brackets ---
    def repl_doi(m):
        doi = m.group(1).strip()
        r = DOI_TO_REF.get(doi)
        return f"[{r}]" if r else m.group(0)
    text = re.sub(r"\[[^\[\]]*DOI:\s*([0-9.]+/[^\[\]\s,]+)[^\[\]]*\]", repl_doi, text)

    # --- Step 8: Single arXiv brackets ---
    def repl_arxiv(m):
        arxiv = m.group(1).strip()
        r = ARXIV_TO_REF.get(arxiv)
        return f"[{r}]" if r else m.group(0)
    text = re.sub(r"\[[^\[\]]*arXiv:\s*(\d+\.\d+)[^\[\]]*\]", repl_arxiv, text)

    # Final: collapse "[N], [M]" (adjacent) and " [N] [M]" (separated by space) into "[N, M]"
    # AMA allows both forms; we leave them as-is for clarity.

    return text


# ----- Markdown parsing -----------------------------------------------------

SKIP_HEADING_PATTERNS = [
    r"^Stage \d+",
    r"^v\d+ →",
    r"^Polish",
    r"^Citation Mapping",
    r"^In-text citation style",
    r"^投稿前",
    r"^関連",
    r"^出典",
    r"^Editorial review",
    r"^Reproducibility",
    r"^Tone audit",
    r"^Issues",
    r"^Cover Letter — v",
    r"^v1 →",
    r"^cover letter キー要素",
    r"^Notes on figure production",
    r"^Notes for submission",
    r"^Removed",
    r"^Pending",
    r"^Available for additional",
    r"^Self-citations",  # H3 wrapper for refs 45-49; handled by silent-skip below
    r"^Statistics",
    r"^Generation timeline",
    r"^Dependencies",
    r"^Supplementary Figures",
    r"^Supplementary Tables",
    r"^Tables",
    # v3 Brain delta logs / version-tracking sections
    r"^Manuscript v\d",
    r"^Citations referenced",
    r"^Added \(Brain",
    r"^Maintained from",
    r"^Subtle pitch",
    r"^References notation",
    r"^Suggested reviewers",
]


def should_skip_heading(text: str) -> bool:
    for pat in SKIP_HEADING_PATTERNS:
        if re.match(pat, text, re.IGNORECASE):
            return True
    return False


SKIP_PARAGRAPH_PATTERNS = [
    r"^\*\*Status\*\*:",
    r"^Status:",
    r"^\*\*Word count\*\*:",
    r"^Word count:",
    r"^\*\*Word count target\*\*:",
    r"^\*\*Subheadings used\*\*:",
    r"^Subheadings used:",
    r"^\(\d+\s*characters?",  # e.g. "(90 characters — within Brain's 100-character limit)"
    r"^For inclusion after Discussion",
]


def should_skip_paragraph(text: str) -> bool:
    s = text.strip()
    for pat in SKIP_PARAGRAPH_PATTERNS:
        if re.match(pat, s):
            return True
    return False


INLINE_BOLD_RE = re.compile(r"\*\*([^*]+)\*\*")
INLINE_ITALIC_RE = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
INLINE_CODE_RE = re.compile(r"`([^`]+)`")


def add_paragraph_with_runs(doc, text):
    """Add a paragraph parsing simple **bold**, *italic*, and `code` markdown inline."""
    p = doc.add_paragraph()
    pos = 0
    # First, tokenize using a single regex
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")
    parts = pattern.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            r = p.add_run(part[1:-1])
            r.italic = True
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            r.font.name = "Courier New"
        else:
            p.add_run(part)
    return p


def process_markdown(md_text: str, doc: Document, label: str = ""):
    """Convert markdown to docx, skipping meta sections.

    Uses hierarchical skip flags: if H1 is skipped, all H2/H3/H4 underneath are skipped.
    Same for H2 → H3/H4 inheritance.
    """
    lines = md_text.split("\n")
    in_code = False
    skip_table = False

    # Hierarchical skip state
    skip_h1 = False
    skip_h2 = False
    skip_h3 = False

    buf = []  # paragraph buffer (collect contiguous text lines)

    def flush():
        if buf:
            joined = " ".join(s.strip() for s in buf if s.strip())
            if joined and not should_skip_paragraph(joined):
                converted = convert_citations(joined)
                add_paragraph_with_runs(doc, converted)
            buf.clear()

    def any_skip():
        return skip_h1 or skip_h2 or skip_h3

    i = 0
    while i < len(lines):
        line = lines[i]
        # Code fences
        if line.startswith("```"):
            flush()
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue

        # YAML frontmatter delimiter
        if line.strip() == "---":
            flush()
            i += 1
            continue

        # Table rows — skip
        if line.startswith("|"):
            flush()
            skip_table = True
            i += 1
            continue
        elif skip_table and line.strip() == "":
            skip_table = False
            i += 1
            continue
        elif skip_table:
            i += 1
            continue

        # Headings (with hierarchical skip)
        if line.startswith("# "):
            flush()
            heading = line[2:].strip()
            skip_h1 = should_skip_heading(heading)
            skip_h2 = False
            skip_h3 = False
            # Silent-skip: H1s that are meta wrappers like "Manuscript v2 — Introduction"
            # should be hidden but their children (## Introduction etc.) should still be emitted.
            if skip_h1 and re.match(r"^Manuscript v\d", heading):
                skip_h1 = False  # un-skip so children are emitted
            elif not skip_h1:
                doc.add_heading(heading, level=1)
            i += 1
            continue
        if line.startswith("## "):
            flush()
            heading = line[3:].strip()
            if skip_h1:
                i += 1
                continue
            skip_h2 = should_skip_heading(heading)
            skip_h3 = False
            if not skip_h2:
                # Promote top-level manuscript section H2s to H1 for visual consistency
                # with Title Page / Abstract / Discussion / References / Figure Legends.
                if heading in ("Introduction", "Methods", "Results"):
                    doc.add_heading(heading, level=1)
                else:
                    doc.add_heading(heading, level=2)
            i += 1
            continue
        if line.startswith("### "):
            flush()
            heading = line[4:].strip()
            if skip_h1 or skip_h2:
                i += 1
                continue
            skip_h3 = should_skip_heading(heading)
            # Silent-skip H3 wrappers like "Self-citations (Tani group prior work, 5 entries)"
            # — hide the heading but keep its children (refs 45-49) in the body.
            if skip_h3 and re.match(r"^Self-citations", heading, re.IGNORECASE):
                skip_h3 = False
            elif not skip_h3:
                doc.add_heading(heading, level=3)
            i += 1
            continue
        if line.startswith("#### "):
            flush()
            heading = line[5:].strip()
            if any_skip():
                i += 1
                continue
            if not should_skip_heading(heading):
                doc.add_heading(heading, level=4)
            i += 1
            continue

        # If currently skipping a meta section, just skip body
        if any_skip():
            i += 1
            continue

        # List items
        if line.startswith("- ") or line.startswith("* "):
            flush()
            content = line[2:].strip()
            content = convert_citations(content)
            p = doc.add_paragraph(style="List Bullet")
            # Bold/italic inline
            pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
            parts = pattern.split(content)
            for part in parts:
                if not part:
                    continue
                if part.startswith("**") and part.endswith("**"):
                    r = p.add_run(part[2:-2])
                    r.bold = True
                elif part.startswith("*") and part.endswith("*") and len(part) > 2:
                    r = p.add_run(part[1:-1])
                    r.italic = True
                else:
                    p.add_run(part)
            i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            flush()
            # Preserve the manual number as text and emit as a Normal paragraph
            # to avoid Word's "List Number" style accumulating across separate lists
            # (which previously caused References to start at 6 instead of 1).
            content = line.strip()
            content = convert_citations(content)
            add_paragraph_with_runs(doc, content)
            i += 1
            continue

        # Blank line = paragraph break
        if line.strip() == "":
            flush()
            i += 1
            continue

        # Buffer the line
        buf.append(line)
        i += 1

    flush()


def main():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    for section in doc.sections:
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)

    files_in_order = [
        (V3 / "01_title_page.md", "title page"),
        (V3 / "02_abstract_400w.md", "abstract"),
        (V2 / "02_introduction.md", "introduction"),
        (V2 / "05_methods.md", "methods"),
        (V2 / "03_results.md", "results"),
        (V3 / "04_discussion.md", "discussion"),
        (V3 / "09_front_matter.md", "front matter"),
        (V3 / "10_references_brain.md", "references"),
        (V3 / "08_figure_legends.md", "figure legends"),
    ]

    for path, label in files_in_order:
        if not path.exists():
            print(f"WARNING: missing {path}")
            continue
        md = path.read_text()
        process_markdown(md, doc, label)
        doc.add_page_break()

    out = V3 / "manuscript.docx"
    doc.save(str(out))
    print(f"✅ Manuscript: {out}")

    # Cover letter as separate DOCX
    cl_md = (SUB / "04_cover_letter_brain_v2.md").read_text()
    m = re.search(r"```(.*?)```", cl_md, re.DOTALL)
    cl_doc = Document()
    cl_style = cl_doc.styles["Normal"]
    cl_style.font.name = "Times New Roman"
    cl_style.font.size = Pt(12)
    if m:
        body = m.group(1).strip()
        for line in body.split("\n"):
            cl_doc.add_paragraph(line)
    cl_out = SUB / "cover_letter.docx"
    cl_doc.save(str(cl_out))
    print(f"✅ Cover letter: {cl_out}")


if __name__ == "__main__":
    main()
