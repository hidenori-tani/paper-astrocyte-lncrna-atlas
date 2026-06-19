"""Convert v4_glia (author-year) manuscript to Mol Neurobiol Springer Basic numbered format.

Pipeline:
1. Parse 09_references_glia.md → ref list with (first_author_last, year, suffix) → bib entry
2. Scan text files in citation order: 02_abstract, 03_intro, 04_methods, 05_results, 06_discussion, 07_figure_legends
3. Find citations matching (Author et al., YEAR) / (Author and Author, YEAR) / (Author, YEAR)
4. Assign first-appearance numbers
5. Replace in-text → [n] or [n, m] or [n-k]
6. Output 09_references_molneuro.md (Springer Basic, numbered, DOI hyperlinks)
7. Output converted *_molneuro.md files for each text file
"""
import re
from pathlib import Path
from collections import OrderedDict

SRC = Path(__file__).parent
REF_FILE = SRC / "09_references_glia.md"
TEXT_FILES = [
    "02_abstract_250w.md",
    "03_introduction.md",
    "04_methods.md",
    "05_results.md",
    "06_discussion.md",
    "07_figure_legends.md",
]

# ---- Step 1: parse reference list ----
def parse_refs():
    """Each ref entry is one paragraph. Pattern: 'Authors. YEAR[a-z]?. Title. Journal vol:pages.'"""
    lines = REF_FILE.read_text().splitlines()
    entries = []
    cur = []
    for ln in lines:
        if ln.startswith("#") or not ln.strip():
            if cur:
                entries.append(" ".join(cur).strip())
                cur = []
            continue
        cur.append(ln.strip())
    if cur:
        entries.append(" ".join(cur).strip())

    refs = []  # list of dict
    for e in entries:
        # Find year: first occurrence of '. YYYY[a-z]?.'
        m = re.search(r"\.\s+(\d{4})([a-z]?)\.\s+", e)
        if not m:
            print(f"WARN: no year found in entry: {e[:80]}...")
            continue
        year = m.group(1)
        suffix = m.group(2)
        # Authors part = everything before the year-period
        authors_str = e[:m.start()].strip()
        rest = e[m.end():].strip()
        # First author last name = first whitespace-separated word
        first_author_last = authors_str.split()[0]
        # For "CZI Cell Science Program," entries, first_author_last == "CZI"
        # For corporate/multi-word first, this still gives the right key
        refs.append({
            "raw": e,
            "first_author_last": first_author_last,
            "year": year,
            "suffix": suffix,
            "authors_str": authors_str,
            "title_etc": rest,
        })
    return refs

REFS = parse_refs()
print(f"Parsed {len(REFS)} references")

# Build lookup map: (lastname_lower, year_with_suffix) -> ref idx
REF_MAP = {}
for i, r in enumerate(REFS):
    key = (r["first_author_last"].lower(), r["year"] + r["suffix"])
    if key in REF_MAP:
        print(f"WARN: duplicate key {key}: {r['raw'][:80]}")
    REF_MAP[key] = i

# ---- Step 2: scan text files, find citations ----
# Citation patterns:
#  - (Author et al., YYYY[a-z]?)
#  - (Author and Author, YYYY[a-z]?)
#  - (Author, YYYY[a-z]?)
#  - Multiple separated by ';'  e.g. (Author1 et al., 2020; Author2, 2021)
#  - Narrative: Author et al. (YYYY)  or Author and Author (YYYY)
# Year can have suffix like 2025a, 2025b, 2025c (multiple Tani 2025 entries)

# Inline narrative pattern: e.g. "Schröder et al. (2024)"
NARRATIVE_RE = re.compile(
    r"\b([A-ZÀ-ÿ][\w-]+(?:\s+(?:and|&)\s+[A-ZÀ-ÿ][\w-]+|\s+et\s+al\.?)?)\s+\((\d{4})([a-z]?)\)"
)
# Parenthetical pattern: e.g. "(Author et al., 2020; Author2 and Author3, 2021; Author, 2025a)"
PAREN_RE = re.compile(r"\(([^()]*?\d{4}[a-z]?[^()]*?)\)")

PREFIX_RE = re.compile(
    r"^(?:e\.g\.,?\s+|reviewed\s+in\s+|see\s+also\s+|see\s+|cf\.\s+)",
    re.IGNORECASE,
)

def match_author_to_ref(author_token, year_with_suffix):
    """Return ref idx (1-based final number not assigned yet) or None."""
    cleaned = PREFIX_RE.sub("", author_token).strip()
    first_word = cleaned.split()[0].rstrip(",.")
    key = (first_word.lower(), year_with_suffix)
    if key in REF_MAP:
        return REF_MAP[key]
    print(f"  no ref match: '{author_token}' {year_with_suffix}")
    return None

# Assign final numbers in order of first appearance across all text files
appearance_order = OrderedDict()  # ref_idx -> final_number

def assign_number(ref_idx):
    if ref_idx not in appearance_order:
        appearance_order[ref_idx] = len(appearance_order) + 1
    return appearance_order[ref_idx]

# Process each citation found
def process_paren_citation(content):
    """content is text inside parens, e.g. 'Mathys et al., 2019; Schirmer et al., 2019'.
    Returns (numbers_list, success) where numbers_list is sorted list of int."""
    # Split by ';'
    parts = [p.strip() for p in content.split(";")]
    nums = []
    for p in parts:
        # Pattern: AUTHORS, YEAR[a-z]?
        m = re.match(r"^(.+?),\s*(\d{4})([a-z]?)\s*$", p)
        if not m:
            return None, False
        authors = m.group(1).strip()
        yr = m.group(2) + m.group(3)
        ref_idx = match_author_to_ref(authors, yr)
        if ref_idx is None:
            return None, False
        nums.append(assign_number(ref_idx))
    return sorted(set(nums)), True

def format_num_list(nums):
    """Convert [1,2,3,5,7,8] -> '1-3, 5, 7, 8' (Springer style)."""
    if not nums:
        return ""
    nums = sorted(set(nums))
    runs = []
    start = nums[0]
    prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
            continue
        runs.append((start, prev))
        start = n
        prev = n
    runs.append((start, prev))
    parts = []
    for s, e in runs:
        if s == e:
            parts.append(str(s))
        elif e == s + 1:
            parts.append(f"{s}, {e}")
        else:
            parts.append(f"{s}-{e}")
    return ", ".join(parts)

def convert_text(text, fname):
    """Replace citations in text. Returns converted text."""
    print(f"\n=== {fname} ===")

    # Process narrative citations FIRST (before they get caught as parts of other patterns)
    def narr_repl(m):
        authors = m.group(1)
        yr = m.group(2) + m.group(3)
        ref_idx = match_author_to_ref(authors, yr)
        if ref_idx is None:
            return m.group(0)  # leave as-is, warn already printed
        n = assign_number(ref_idx)
        return f"{authors} [{n}]"
    text = NARRATIVE_RE.sub(narr_repl, text)

    # Process parenthetical citations
    def paren_repl(m):
        content = m.group(1)
        nums, ok = process_paren_citation(content)
        if not ok:
            return m.group(0)  # leave as-is
        return f"[{format_num_list(nums)}]"
    text = PAREN_RE.sub(paren_repl, text)

    return text

# ---- Step 3: process each file ----
for fname in TEXT_FILES:
    fp = SRC / fname
    if not fp.exists():
        print(f"SKIP: {fname} not found")
        continue
    text = fp.read_text()
    converted = convert_text(text, fname)
    out = SRC / fname.replace(".md", "_molneuro.md")
    out.write_text(converted)
    print(f"  -> {out.name}")

# ---- Step 4: emit numbered reference list in Springer Basic format ----
# Springer Basic: "Authors (YEAR) Title. Journal vol:pages. https://doi.org/..."
# Source has: "Authors. YEAR. Title. Journal vol:pages."
# Conversion: move year to parens, drop period after year, append DOI if known

print(f"\n=== Used references: {len(appearance_order)} / {len(REFS)} ===")

def to_springer_basic(ref):
    """Convert one ref entry from author-year to Springer Basic. DOI optional."""
    authors = ref["authors_str"]
    yr = ref["year"] + ref["suffix"]
    rest = ref["title_etc"]
    # If rest ends with 'doi:...' or has 'https://doi.org/...', keep
    # Otherwise leave as-is for now; DOI lookup is a separate step
    # Drop final period if present
    if rest.endswith("."):
        rest = rest[:-1]
    # Convert 'doi:10.x/y' → 'https://doi.org/10.x/y'
    rest = re.sub(r"\bdoi:(\S+)", r"https://doi.org/\1", rest, flags=re.IGNORECASE)
    return f"{authors} ({yr}) {rest}"

# Write numbered ref list in appearance order
ref_lines = ["# References", ""]
sorted_appearance = sorted(appearance_order.items(), key=lambda x: x[1])
for ref_idx, final_num in sorted_appearance:
    r = REFS[ref_idx]
    sb = to_springer_basic(r)
    ref_lines.append(f"{final_num}. {sb}")
    ref_lines.append("")

(SRC / "09_references_molneuro.md").write_text("\n".join(ref_lines))
print(f"Wrote 09_references_molneuro.md")

# Also write mapping file for QC
mapping_lines = ["# Citation mapping (final# → ref entry)", ""]
for ref_idx, final_num in sorted_appearance:
    r = REFS[ref_idx]
    mapping_lines.append(f"[{final_num}] {r['first_author_last']} {r['year']}{r['suffix']}  →  {r['raw'][:120]}")
(SRC / "_citation_mapping.txt").write_text("\n".join(mapping_lines))
print(f"Wrote _citation_mapping.txt (QC)")

# Report unused refs (in glia bib but not cited in v5)
unused = [REFS[i] for i in range(len(REFS)) if i not in appearance_order]
if unused:
    print(f"\nWARN: {len(unused)} refs in bib NOT cited in v5 (will be dropped):")
    for r in unused:
        print(f"  - {r['first_author_last']} {r['year']}{r['suffix']}: {r['title_etc'][:80]}")
