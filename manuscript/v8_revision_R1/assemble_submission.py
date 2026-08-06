"""Assemble the Brain Research R1 submission package.

The package is never assembled by hand. This script is the only thing that writes
submission/08_brain_research_R1/, it refuses to run unless every manuscript gate
passes, and it verifies each copied file by SHA-256 against its source. It also
reports any file sitting in the destination that it did not write, so that an
internal note cannot drift into the upload set unnoticed.

Usage:  python3 assemble_submission.py
"""
import hashlib
import shutil
import sys
from pathlib import Path

import check_revision_gates as gates

HERE = Path(__file__).parent
DEST = HERE.parents[1] / "submission" / "08_brain_research_R1"

# (source relative to HERE, name in the package, Editorial Manager item type)
PACKAGE = [
    ("Cover_Letter.docx", "Cover_Letter.docx", "Cover Letter"),
    ("Response_to_Reviewers.docx", "Response_to_Reviewers.docx", "Response to Reviewers"),
    ("Title_Page.docx", "Title_Page.docx", "Title Page"),
    ("Highlights.docx", "Highlights.docx", "Highlights"),
    ("Abstract.docx", "Abstract.docx", "Abstract"),
    ("manuscript_revised_R1.docx", "Revised_Manuscript_unmarked.docx",
     "Revised Manuscript (un-marked)"),
    ("Revised_Manuscript_marked.docx", "Revised_Manuscript_marked.docx",
     "Revised Manuscript (marked)"),
    ("figures/Fig1.pdf", "Figure_1.pdf", "Figure 1"),
    ("figures/Fig2.pdf", "Figure_2.pdf", "Figure 2"),
    ("figures/Fig3.pdf", "Figure_3.pdf", "Figure 3"),
    ("figures/Fig4.pdf", "Figure_4.pdf", "Figure 4"),
    ("figures/Fig5.pdf", "Figure_5.pdf", "Figure 5"),
    ("figures/Graphical_Abstract.pdf", "Graphical_Abstract.pdf", "Graphical Abstract"),
    ("Data_Availability.docx", "Data_Availability.docx", "Data Availability"),
    ("Declaration_of_Generative_AI.docx", "Declaration_of_Generative_AI.docx",
     "Declaration of Generative AI"),
    ("supplementary/Supplementary_Tables.xlsx",
     "Supplementary_Tables.xlsx", "Supplementary Material"),
    ("supplementary/Supplementary_Data_DifferentialExpression.xlsx",
     "Supplementary_Data_DifferentialExpression.xlsx", "Supplementary Material"),
]

MANIFEST = "MANIFEST.md"


def sha256(path, buf=1 << 20):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(buf), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    fails = gates.run()
    if fails:
        print(f"\nREFUSING to assemble: {fails} gate(s) failed.")
        return 1

    missing = [src for src, _, _ in PACKAGE if not (HERE / src).exists()]
    if missing:
        print(f"\nREFUSING to assemble: source file(s) missing: {missing}")
        return 1

    DEST.mkdir(parents=True, exist_ok=True)

    # A superseded manuscript sitting in the upload folder is indistinguishable from a
    # live one at upload time. Reporting it is not enough - a copy carrying the
    # pre-correction P values and the "Figure 4d" reference survived here once, next to
    # the corrected file. Refuse instead.
    UPLOADABLE = {".docx", ".doc", ".rtf", ".pdf", ".xlsx", ".xls",
                  ".ppt", ".pptx", ".tif", ".tiff", ".eps", ".jpg", ".jpeg", ".png"}
    expected = {name for _, name, _ in PACKAGE} | {MANIFEST}
    stray = sorted(p.name for p in DEST.iterdir()
                   if p.name not in expected and p.suffix.lower() in UPLOADABLE)
    if stray:
        print(f"\nREFUSING to assemble: {len(stray)} upload-type file(s) in {DEST.name}/ "
              f"are not part of the package:")
        for n in stray:
            print(f"    {n}")
        print("  Move or delete them, then re-run. Nothing was written.")
        return 1

    print(f"\nassembling into {DEST}")
    rows = []
    for src, name, item_type in PACKAGE:
        s, d = HERE / src, DEST / name
        shutil.copy2(s, d)
        digest_s, digest_d = sha256(s), sha256(d)
        if digest_s != digest_d:
            print(f"  COPY VERIFICATION FAILED for {name}")
            return 1
        rows.append((name, item_type, d.stat().st_size, digest_s))
        print(f"  {name:<52}{d.stat().st_size/1024:>9.1f} KB  {digest_s[:12]}")

    written = {name for _, name, _ in PACKAGE} | {MANIFEST}
    extra = sorted(p.name for p in DEST.iterdir() if p.name not in written)

    lines = [f"# Submission package — Brain Research BRAINRES-D-26-01221 (R1)", "",
             "Portal: the Editorial Manager link in the decision letter "
             "(both editorialmanager.com/bres/ and /brainres/ resolve).  "
             "Article type: Research Report.  "
             "Route: subscription, not gold open access.", "",
             "Assembled by `manuscript/v8_revision_R1/assemble_submission.py`. "
             "Every manuscript gate passed before these files were written, and each "
             "copy was verified against its source by SHA-256.", "",
             "## Upload to Editorial Manager in this order", "",
             "| # | File | Item type | Size | SHA-256 (first 16) |",
             "|---|---|---|---|---|"]
    for i, (name, item_type, size, digest) in enumerate(rows, 1):
        lines.append(f"| {i} | `{name}` | {item_type} | {size/1024:.1f} KB | `{digest[:16]}` |")
    lines += ["", "## Files in this directory that are NOT part of the upload", ""]
    lines += ([f"- `{n}`" for n in extra] if extra else ["- none"])
    lines += ["", "The archived analysis code carries its own DOI: "
                  "https://doi.org/10.5281/zenodo.21824683", ""]
    (DEST / MANIFEST).write_text("\n".join(lines))

    print(f"\nwrote {DEST / MANIFEST}")
    if extra:
        print("NOT part of the upload set (left in place, not deleted):")
        for n in extra:
            print(f"  - {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
