"""Build the "Revised Manuscript (marked)" item as a real Word tracked-changes document.

The Associate Editor asked that the revised manuscript itself carry no colour or italic
change marking, and it does not. Editorial Manager offers a separate marked item for a
revision, and the standard way to mark a separate copy is Word's own revision marks, which
Word renders as a redline without the author applying any formatting.

The redline is computed against the version that was actually submitted
(submission/07_brain_research_submission/manuscript_brain_research.docx), paragraph by
paragraph, and word by word inside paragraphs that survived in recognisable form.

Output: ./Revised_Manuscript_marked.docx   (never writes outside this directory)
"""
import difflib
import re
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent
OLD = HERE.parents[1] / "submission" / "07_brain_research_submission" / "manuscript_brain_research.docx"
NEW = HERE / "manuscript_revised_R1.docx"
OUT = HERE / "Revised_Manuscript_marked.docx"
assert OUT.resolve().parent == HERE.resolve(), "builder must not write outside its own directory"

AUTHOR = "Hidenori Tani"
STAMP = "2026-08-07T00:00:00Z"       # fixed, so rebuilding gives the same file
PAIR_RATIO = 0.45                    # below this, a paragraph is a rewrite, not an edit

_ids = iter(range(1000, 100000))


def paragraphs(path):
    return [p.text.strip() for p in Document(str(path)).paragraphs if p.text.strip()]


def set_doc_defaults(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = 2.0
    pf.space_after = Pt(0)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")


def add_line_numbers(section, start=1):
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:start"), str(start))
    ln.set(qn("w:restart"), "continuous")
    section._sectPr.append(ln)


def _wrap(run, tag):
    """Wrap a run in <w:ins> or <w:del>, which is what Word reads as a tracked change."""
    el = OxmlElement(f"w:{tag}")
    el.set(qn("w:id"), str(next(_ids)))
    el.set(qn("w:author"), AUTHOR)
    el.set(qn("w:date"), STAMP)
    run._r.addprevious(el)
    el.append(run._r)


def add_plain(para, text):
    if text:
        para.add_run(text)


def add_ins(para, text):
    if not text:
        return
    _wrap(para.add_run(text), "ins")


def add_del(para, text):
    """A deletion carries its text in <w:delText>, not <w:t>."""
    if not text:
        return
    run = para.add_run(text)
    t = run._r.find(qn("w:t"))
    t.tag = qn("w:delText")
    _wrap(run, "del")


TOKEN = re.compile(r"\S+\s*")


def diff_into(para, old, new):
    """Word-level redline of one paragraph against its predecessor."""
    a, b = TOKEN.findall(old), TOKEN.findall(new)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            add_plain(para, "".join(a[i1:i2]))
        elif tag == "delete":
            add_del(para, "".join(a[i1:i2]))
        elif tag == "insert":
            add_ins(para, "".join(b[j1:j2]))
        else:
            add_del(para, "".join(a[i1:i2]))
            add_ins(para, "".join(b[j1:j2]))


def align(a_block, b_block, gap=-0.35):
    """Monotonic alignment of two paragraph blocks by similarity (Needleman-Wunsch).

    Yields ("pair", old, new) | ("del", old, None) | ("ins", None, new) in an order that
    is consistent with both documents at once.
    """
    n, m = len(a_block), len(b_block)
    sim = [[0.0] * m for _ in range(n)]
    for i, a in enumerate(a_block):
        for j, b in enumerate(b_block):
            r = difflib.SequenceMatcher(None, a, b).quick_ratio()
            sim[i][j] = r if r >= PAIR_RATIO else -1e9

    best = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        best[i][0] = best[i - 1][0] + gap
    for j in range(1, m + 1):
        best[0][j] = best[0][j - 1] + gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            best[i][j] = max(best[i - 1][j - 1] + sim[i - 1][j - 1],
                             best[i - 1][j] + gap,
                             best[i][j - 1] + gap)

    out, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and best[i][j] == best[i - 1][j - 1] + sim[i - 1][j - 1]:
            out.append(("pair", a_block[i - 1], b_block[j - 1])); i -= 1; j -= 1
        elif i > 0 and best[i][j] == best[i - 1][j] + gap:
            out.append(("del", a_block[i - 1], None)); i -= 1
        else:
            out.append(("ins", None, b_block[j - 1])); j -= 1
    return list(reversed(out))


def build():
    old, new = paragraphs(OLD), paragraphs(NEW)
    doc = Document()
    set_doc_defaults(doc)
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Inches(1.0)
    add_line_numbers(sec)

    stats = dict(equal=0, edited=0, deleted=0, inserted=0)

    def whole_del(text):
        p = doc.add_paragraph(); add_del(p, text); stats["deleted"] += 1

    def whole_ins(text):
        p = doc.add_paragraph(); add_ins(p, text); stats["inserted"] += 1

    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new,
                                                       autojunk=False).get_opcodes():
        if tag == "equal":
            for t in old[i1:i2]:
                add_plain(doc.add_paragraph(), t)
                stats["equal"] += 1
            continue
        if tag == "delete":
            for t in old[i1:i2]:
                whole_del(t)
            continue
        if tag == "insert":
            for t in new[j1:j2]:
                whole_ins(t)
            continue

        # replace: align the two blocks monotonically, so that accepting every change
        # reproduces the revised manuscript in its own order and rejecting every change
        # reproduces the submitted one. A greedy best-match pairing can cross, and then
        # one of the two states comes out in the wrong order.
        for kind, a_text, b_text in align(list(old[i1:i2]), list(new[j1:j2])):
            if kind == "pair":
                diff_into(doc.add_paragraph(), a_text, b_text)
                stats["edited"] += 1
            elif kind == "del":
                whole_del(a_text)
            else:
                whole_ins(b_text)

    doc.save(str(OUT))
    print(f"Wrote {OUT}  ({OUT.stat().st_size/1024:.1f} KB)")
    print(f"  paragraphs: unchanged {stats['equal']}, edited in place {stats['edited']}, "
          f"deleted {stats['deleted']}, inserted {stats['inserted']}")
    return stats


if __name__ == "__main__":
    build()
