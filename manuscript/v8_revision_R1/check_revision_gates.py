"""
Machine gates for the R1 revision. Every gate has a negative control in
self_test() so that a gate which checks nothing is detectable.

Usage:  python3 check_revision_gates.py              run the gates
        python3 check_revision_gates.py --self-test  prove each gate can fail
"""
import re, sys, json, zipfile
from pathlib import Path

HERE = Path(__file__).parent
DOCX = HERE / "manuscript_revised_R1.docx"
FIGDIR = HERE / "figures"
BODY = ["01_title_page.md", "02_abstract.md", "03_introduction.md", "04_methods.md",
        "05_results.md", "06_discussion.md", "07_figure_legends.md"]


def prose():
    return "\n".join((HERE / f).read_text() for f in BODY if (HERE / f).exists())


def gate_no_change_marking(_):
    """Editor: no colour text and no italics used as change marks, in the built DOCX."""
    if not DOCX.exists():
        return False, "DOCX not built"
    with zipfile.ZipFile(DOCX) as z:
        xml = z.read("word/document.xml").decode("utf8")
    colours = set(re.findall(r'<w:color w:val="([0-9A-Fa-f]{6}|auto)"', xml))
    bad = {c for c in colours if c.lower() not in {"000000", "auto"}}
    italics = len(re.findall(r"<w:i/>", xml))
    # "un-marked" means no tracked change and no highlighting either, not just no colour
    tracked = len(re.findall(r"<w:(?:ins|del|moveFrom|moveTo)[ />]", xml))
    highlight = len(re.findall(r"<w:highlight ", xml))
    strike = len(re.findall(r"<w:(?:strike|dstrike)[ />]", xml))
    underline = len(re.findall(r'<w:u w:val="(?!none)', xml))
    marks = tracked + highlight + strike + underline
    if bad or italics or marks:
        return False, (f"non-default colours {sorted(bad)}, italic runs {italics}, "
                       f"tracked {tracked}, highlight {highlight}, strike {strike}, "
                       f"underline {underline}")
    return True, (f"{len(colours)} colour token(s), all default; 0 italic, 0 tracked change, "
                  "0 highlight, 0 strikethrough, 0 underline")


def gate_no_biomarker_language(t):
    """Any use of the word must sit inside an explicit disclaimer, never as a claim."""
    bad = []
    for sent in re.split(r"(?<=[.!?])\s+", t):
        if re.search(r"biomarker", sent, re.I) and not re.search(
                r"\b(?:no claim|not|never|nothing)\b", sent, re.I):
            bad.append(sent[:90])
    return (not bad), f"{len(bad)} claim-like use(s)" + (f": {bad}" if bad else "")


def gate_withdrawn_claims_absent(t):
    """The withdrawn claims must not be asserted as current claims."""
    pats = {
        "pan-neuroinflammation core asserted":
            r"\bpan-neuroinflammation core\b(?![^.]*(?:withdraw|previously|superseded|not significant"
            r"|does not survive|no longer|of the submitted version|is not significant))",
        "binomial test used": r"\bbinomial\b(?![^;]{0,160}?(?:replaced|removed|not an appropriate|not a valid|has been removed))",
        "DAA expansion asserted": r"\bDAA (?:expansion|expanded)\b",
        "motility enrichment asserted":
            r"enrich\w+ for (?:cell motility|locomotion|cell–cell|cell-cell)"
            r"(?![^.]*(?:not|no term|withdraw|artefact|artifact))",
    }
    bad = {k: len(re.findall(v, t, re.I)) for k, v in pats.items()}
    bad = {k: n for k, n in bad.items() if n}
    return (not bad), (json.dumps(bad) if bad else "none of the withdrawn claims is asserted")


def gate_no_overclaim_verbs(t):
    hits = re.findall(r"\b(?:demonstrat\w+|prove[sd]?|establish(?:es|ed)|confirm(?:s|ed))\b", t, re.I)
    return (len(hits) == 0), (f"{len(hits)} verb(s): {sorted(set(h.lower() for h in hits))}"
                              if hits else "0")


def gate_scope_correct(t):
    """MDD must never be described as cortical; the discovery ALS genotype must be stated."""
    bad = [m for m in re.finditer(r"cortical[^.]{0,80}(?:four disorders|MDD|major depressive)", t, re.I)
           if not re.search(r"(?:rather than|not|non-)\s*$", t[max(0, m.start()-20):m.start()], re.I)]
    has_c9 = bool(re.search(r"C9orf72", t))
    has_amyg = bool(re.search(r"amygdala", t, re.I))
    ok = (not bad) and has_c9 and has_amyg
    return ok, f"mis-scoped phrases {len(bad)}; C9orf72 stated {has_c9}; amygdala stated {has_amyg}"


def gate_reference_orphans(_):
    """Every cited number resolves and every listed reference is cited.
    Ranges are expanded, and Supplementary Methods/Notes are scanned as well."""
    extra = ["10_statements.md", "11_supplementary_methods.md", "SUPP_noteS1_F5.md"]
    t = prose() + "\n" + "\n".join((HERE/f).read_text() for f in extra if (HERE/f).exists())
    refs = (HERE / "09_references.md").read_text()
    listed = {int(m) for m in re.findall(r"^(\d+)\.\s", refs, re.M)}
    cited = set()
    for grp in re.findall(r"\[([\d,\s–—-]+)\]", t):
        for part in grp.split(","):
            part = part.strip().replace("–", "-").replace("—", "-")
            if re.fullmatch(r"\d+-\d+", part):
                a, b = map(int, part.split("-"))
                cited.update(range(a, b + 1))
            elif part.isdigit():
                cited.add(int(part))
    dangling = sorted(cited - listed)
    orphan = sorted(listed - cited)
    return (not dangling and not orphan), f"listed {len(listed)}, cited {len(cited)}, dangling {dangling}, uncited {orphan}"


def gate_abstract_length(_):
    a = (HERE / "02_abstract.md").read_text()
    body = "\n".join(l for l in a.split("\n") if not l.startswith("#"))
    n = len(re.findall(r"\S+", body))
    return (n <= 250), f"{n} words"


def gate_figures_separate_no_jpeg(_):
    pdfs = sorted(FIGDIR.glob("Fig*.pdf"))
    jpegs = list(FIGDIR.glob("*.jpg")) + list(FIGDIR.glob("*.jpeg"))
    return (len(pdfs) == 5 and not jpegs), f"{len(pdfs)} figure PDFs, {len(jpegs)} JPEG"


def gate_response_covers_every_point(_):
    r = (HERE / "00_response_letter.md").read_text()
    need = ([f"Reviewer #1 Point {i}" for i in range(1, 9)] +
            [f"Reviewer #2 Point {i}" for i in range(1, 15)] +
            [f"Reviewer #3 Point {i}" for i in range(1, 13)] +
            [f"Editor Point {i}" for i in range(1, 5)])
    missing = [n for n in need if n not in r]
    pend = len(re.findall(r"\[PENDING|\[STATUS|\[MACHINE GATE", r))
    return (not missing and pend == 0), \
           f"{len(need)-len(missing)}/{len(need)} points present, {pend} placeholder(s) left"


# Ban the concept, not the string: an unfilled slot of any spelling, so a future
# "TBD" or "<insert DOI>" is caught even though the token that once sat in this
# manuscript was spelled DOI_PLACEHOLDER.
PLACEHOLDER_RX = re.compile(
    r"\b[A-Z0-9_]*PLACEHOLDER\b"
    r"|\bTBD\b|\bTODO\b|\bFIXME\b|\bXXX+\b"
    r"|<[^<>\n]{0,40}(?:insert|to be added|to be supplied|fill in)[^<>\n]{0,40}>"
    r"|\[[^\[\]\n]{0,40}(?:insert|to be added|to be supplied|pending|placeholder)"
    r"[^\[\]\n]{0,40}\]",
    re.I)

SUBMISSION_FILES = BODY + ["09_references.md", "10_statements.md",
                           "11_supplementary_methods.md", "00_response_letter.md"]


def gate_no_unfilled_slots_text(t):
    """Nothing that stands in for a value the author has not supplied yet."""
    hits = [m.group(0) for m in PLACEHOLDER_RX.finditer(t)]
    return (not hits), ("0 unfilled slots" if not hits
                        else f"{len(hits)}: " + ", ".join(repr(h) for h in hits[:5]))


def gate_no_unfilled_slots(_):
    hits = []
    for f in SUBMISSION_FILES:
        p = HERE / f
        if not p.exists():
            continue
        for i, line in enumerate(p.read_text().splitlines(), 1):
            for m in PLACEHOLDER_RX.finditer(line):
                hits.append(f"{f}:{i} {m.group(0)!r}")
    return (not hits), (f"{len(SUBMISSION_FILES)} files scanned, 0 unfilled slots"
                        if not hits else "; ".join(hits[:5]))


def gate_code_doi_present_text(t):
    """Code Availability must carry a resolvable archive DOI, not a promise."""
    dois = sorted(set(re.findall(r"10\.5281/zenodo\.\d+", t)))
    promised = re.search(r"will be (?:deposited|made available|provided|supplied)"
                         r"|upon (?:acceptance|publication)|on acceptance", t, re.I)
    return (bool(dois) and not promised), \
           f"DOI(s) {dois}, deferral phrasing {'present' if promised else 'absent'}"


COPIES = {"08_highlights.md": None, "00_cover_letter.md": None,
          "02_abstract.md": None, "figures/Graphical_Abstract.pdf": "pdf"}


def _pdf_text(path):
    try:
        import fitz
        return "\n".join(p.get_text() for p in fitz.open(str(path)))
    except Exception:
        return ""


def gate_copies_free_of_withdrawn_claims(_):
    """Every short copy of the paper carries the same claims as the paper.

    The highlights, the abstract, the cover letter and the graphical abstract are all
    read on their own, and Editorial Manager keeps the previous version's copies unless
    they are replaced. The original graphical abstract stated the 25-lncRNA core, its
    two classes and the host-gene enrichment, and concluded with a shared signature
    across four disorders, which is the opposite of what this version reports.
    """
    bad = []
    for name, kind in COPIES.items():
        p = HERE / name
        if not p.exists():
            bad.append(f"{name}: missing")
            continue
        text = _pdf_text(p) if kind == "pdf" else p.read_text()
        if kind == "pdf" and not text:
            bad.append(f"{name}: could not read text")
            continue
        ok, detail = gate_withdrawn_claims_absent(text)
        if not ok:
            bad.append(f"{name}: {detail}")
        # highlights and the graphical abstract are read without the paper beside them,
        # so a withdrawn term must not appear there at all, with or without context
        if name in ("08_highlights.md", "figures/Graphical_Abstract.pdf"):
            for phrase in ("pan-neuroinflammation", "pan-NI", "shared signature",
                           "DAA-specific", "globally-suppressed", "DAA-"):
                if re.search(re.escape(phrase), text, re.I):
                    bad.append(f"{name}: still says {phrase!r}")
    return (not bad), ("; ".join(bad) if bad
                       else f"{len(COPIES)} copies carry no withdrawn claim")


def gate_highlights_format_text(t):
    """Elsevier: 3 to 5 bullet points, each at most 85 characters including spaces."""
    items = [l[2:].strip() for l in t.splitlines() if l.startswith("- ")]
    over = [(len(s), s[:40]) for s in items if len(s) > 85]
    ok = 3 <= len(items) <= 5 and not over
    return ok, (f"{len(items)} bullets, longest {max((len(s) for s in items), default=0)} chars"
                + (f", over the 85-character limit: {over}" if over else ""))


def gate_highlights_format(_):
    p = HERE / "08_highlights.md"
    if not p.exists():
        return False, "08_highlights.md missing"
    return gate_highlights_format_text(p.read_text())


MARKED = HERE / "Revised_Manuscript_marked.docx"
SUBMITTED = HERE.parents[1] / "submission" / "07_brain_research_submission" / "manuscript_brain_research.docx"


def _docx_paragraphs(path):
    from docx import Document
    return [" ".join(p.text.split()) for p in Document(str(path)).paragraphs if p.text.strip()]


def _marked_states(path):
    """The two states a reader can choose in Word: accept every change, reject every change."""
    import lxml.etree as ET
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    root = ET.fromstring(zipfile.ZipFile(str(path)).read("word/document.xml"))
    acc, rej = [], []
    for para in root.iter(f"{W}p"):
        a, r = [], []
        for run in para.iter(f"{W}r"):
            parent = run.getparent()
            tag = ET.QName(parent).localname if parent is not None else ""
            txt = "".join(t.text or "" for t in run.iter()
                          if ET.QName(t).localname in ("t", "delText"))
            if tag == "ins":
                a.append(txt)
            elif tag == "del":
                r.append(txt)
            else:
                a.append(txt); r.append(txt)
        if "".join(a).strip():
            acc.append(" ".join("".join(a).split()))
        if "".join(r).strip():
            rej.append(" ".join("".join(r).split()))
    return acc, rej


def gate_marked_manuscript_roundtrip(_):
    """The marked copy must be a true redline of the submitted version.

    A redline is only trustworthy if accepting every change gives the revised manuscript
    and rejecting every change gives the version the reviewers read. Counting revision
    marks proves nothing about that; reconstructing both states does.
    """
    for p in (MARKED, DOCX, SUBMITTED):
        if not p.exists():
            return False, f"missing {p.name}"
    xml = zipfile.ZipFile(str(MARKED)).read("word/document.xml").decode("utf8")
    n_ins = len(re.findall(r"<w:ins ", xml))
    n_del = len(re.findall(r"<w:del ", xml))
    # the marking must be Word revision marks, not colour or highlighting the author applied
    formatting = (len({c for c in re.findall(r'<w:color w:val="([0-9A-Fa-f]{6}|auto)"', xml)
                       if c.lower() not in {"000000", "auto"}})
                  + len(re.findall(r"<w:highlight ", xml)) + len(re.findall(r"<w:i/>", xml)))
    acc, rej = _marked_states(MARKED)
    ok_acc = acc == _docx_paragraphs(DOCX)
    ok_rej = rej == _docx_paragraphs(SUBMITTED)
    ok = bool(n_ins and n_del) and ok_acc and ok_rej and formatting == 0
    return ok, (f"{n_ins} insertions, {n_del} deletions, {formatting} formatting marks; "
                f"accept-all reproduces the revision {ok_acc}; "
                f"reject-all reproduces the submitted version {ok_rej}")


def gate_code_doi_present(_):
    """The DOI must be in the source *and* in the built DOCX, so a stale build fails."""
    src = (HERE / "10_statements.md").read_text()
    ok, detail = gate_code_doi_present_text(src)
    if not ok:
        return ok, detail
    if not DOCX.exists():
        return False, detail + "; DOCX not built"
    with zipfile.ZipFile(DOCX) as z:
        # strip tags so a DOI split across runs still matches
        built = re.sub(r"<[^>]+>", "", z.read("word/document.xml").decode("utf8"))
    missing = [d for d in set(re.findall(r"10\.5281/zenodo\.\d+", src)) if d not in built]
    return (not missing), detail + ("; in built DOCX" if not missing
                                    else f"; MISSING from built DOCX: {missing}")


RESULTS = HERE.parents[1] / "results"
SUP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-")


def _sci(s):
    """'2 × 10⁻⁶' -> 2e-06 ; plain '0.36' -> 0.36"""
    m = re.fullmatch(r"\s*([\d.]+)\s*×\s*10([⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)\s*", s)
    if m:
        return float(m.group(1)) * 10.0 ** int(m.group(2).translate(SUP))
    return float(s.strip().rstrip(".").replace(",", "").replace("−", "-").replace("+", ""))


def _figure_panels_defined(t):
    """Panels a-e that each figure legend actually defines."""
    leg = {}
    for m in re.finditer(r"\*\*Fig\.?\s*(\d)\*\*(.*?)(?=\*\*Fig\.?\s*\d\*\*|\Z)", t, re.S):
        leg[m.group(1)] = set(re.findall(r"\*\*([a-e])\*\*", m.group(2)))
    return leg


def gate_figure_panel_refs_text(t):
    """Every figure panel cited in the prose must be a panel the legend defines.

    The submitted version cited 'Figure 4d' for a control that lives in panel b.
    Counting figure references cannot see that; resolving them against the legend can.
    """
    defined = _figure_panels_defined(t)
    if not defined:
        return False, "no figure legends found - gate cannot check"
    bad = []
    for m in re.finditer(r"Fig(?:ure|\.)?\s*(\d)\s*([a-e])?(?:,\s*([a-e]))?", t):
        n = m.group(1)
        for p in (m.group(2), m.group(3)):
            if p and n in defined and p not in defined[n]:
                bad.append(f"Fig {n}{p} (Fig {n} defines {sorted(defined[n]) or 'no panels'})")
    return not bad, (f"{len(defined)} legends, all panel references resolve"
                     if not bad else f"dangling: {sorted(set(bad))}")


def gate_figure_panel_refs(t):
    return gate_figure_panel_refs_text(t)


def _claims():
    """(label, regex with one capture group, expected value, tolerance-test).

    Every number here is recomputed from the deposited results, so a statistic that
    drifts away from the analysis it describes cannot survive in the prose. Gates that
    only count words are blind to this: the submitted version passed 14/14 while
    carrying two P values overstated by four and five orders of magnitude.
    """
    import pandas as pd
    from scipy.stats import spearmanr

    rd = lambda p: pd.read_csv(RESULTS / p)
    idx = lambda p, k="gene_symbol": rd(p).drop_duplicates(k).set_index(k)

    AD = idx("M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv")
    panelB = rd("M10_replicated_core/AD_signature_panelB_autosomal.csv")
    panelA = rd("M10_replicated_core/AD_signature_panelA_raw.csv")
    SIG = set(panelB.gene_symbol)
    dn = set(AD[(AD.padj < 0.05) & (AD.log2FoldChange < 0)].index)
    up = set(AD[(AD.padj < 0.05) & (AD.log2FoldChange > 0)].index)
    a2 = idx("M9_covariate_adjusted/AD_pseudobulk_within_Astro_2_full_adjusted.csv")
    comp = rd("M9_covariate_adjusted/AD_supertype_composition_test.csv")
    grub = idx("M7_replication/cohort2_astro_lncRNA_DE.csv", "gene")
    conc = json.loads((RESULTS / "M10_replicated_core/panel_AB_concordance.json").read_text())
    detect = rd("M11_revision/R2p5_detectability.csv")
    mdd = json.loads((RESULTS / "M11_revision/MDD_exploratory.json").read_text())
    COH = {"MSd": "M1/MS_demye_vs_ctrl_pseudobulk_DE.csv",
           "ALSd": "M1/ALS_vs_normal_pseudobulk_DE.csv",
           "MSi": "M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv",
           "ALSi": "M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv"}
    T = {k: idx(v) for k, v in COH.items()}

    def pct(genes, t):
        s = t[t.index.isin(genes)].dropna(subset=["log2FoldChange"])
        return 100.0 * (s.log2FoldChange < 0).mean()

    def rho_p(t):
        s = panelB.copy()
        s["o"] = s.gene_symbol.map(t.log2FoldChange)
        s = s.dropna(subset=["o"])
        return spearmanr(s.log2FoldChange, s.o)

    def d(key, state):
        r = detect[(detect.set.str.contains("full signature")) & (detect.cohort.str.startswith(key))]
        return int(r.iloc[0][state])

    def med(k):
        return T[k][T[k].index.isin(SIG)].baseMean.median()

    a2s = a2[a2.index.isin(SIG)].dropna(subset=["log2FoldChange"])
    gs = grub[grub.index.isin(SIG)].dropna(subset=["log2FC_pseudobulk"])
    a6 = comp[comp.supertype == "Astro_6-SEAAD"].iloc[0]
    exact = lambda a, b: a == b
    near = lambda tol: (lambda a, b: abs(a - b) <= tol)
    factor2 = lambda a, b: 0.5 <= a / b <= 2.0

    C = []
    add = lambda lab, rx, val, cmp: C.append((lab, rx, val, cmp))
    add("lncRNAs tested", r"Testing ([\d,]+) lncRNAs", len(AD), exact)
    add("ladder: condition only", r"design returned ([\d,]+) down-regulated", len(dn), None)
    add("panel B size", r"signature of \*\*([\d,]+) autosomal", len(panelB), exact)
    add("panel A size", r"unfiltered ([\d,]+)-member panel", len(panelA), exact)
    add("Astro_2 testable", r"of ([\d,]+) signature members testable within Astro_2", len(a2s), exact)
    add("Astro_2 concordant", r"\*\*([\d,]+) \(99\.9%\) remained", int((a2s.log2FoldChange < 0).sum()), exact)
    add("Astro_2 significant", r"and ([\d,]+) remained significant at FDR",
        int(((a2s.padj < 0.05) & (a2s.log2FoldChange < 0)).sum()), exact)
    add("Astro_6 P", r"P = ([\d.]+), FDR = 0\.47", float(a6.mannwhitney_p), near(0.006))
    add("replication testable", r"of the ([\d,]+) \(78\.0%\)", len(gs), exact)
    add("replication concordant", r"\*\*Thirty-two of the 41 \(([\d.]+)%\)",
        100.0 * (gs.log2FC_pseudobulk < 0).mean(), near(0.06))
    add("MS discovery concordance", r"strongly concordant: ([\d.]+)% of testable",
        100 * conc["MS_Fagiani_discovery|panelB"]["frac"], near(0.06))
    add("MS discovery null", r"same direction against a null of ([\d.]+)%",
        100 * conc["MS_Fagiani_discovery|panelB"]["null"], near(0.06))
    add("MS discovery rho", r"Spearman ρ = \+([\d.]+), P", abs(rho_p(T["MSd"])[0]), near(0.006))
    add("MS discovery Spearman P", r"Spearman ρ = \+[\d.]+, P = ([\d.]+ × 10[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)",
        rho_p(T["MSd"])[1], factor2)
    add("MS independent concordance", r"\*\*: ([\d.]+)% concordance",
        100 * conc["MS_Jakel2019_independent|panelB"]["frac"], near(0.06))
    add("MS independent P", r"a null of 62\.5% \(P = ([\d.]+)\)",
        conc["MS_Jakel2019_independent|panelB"]["p"], near(0.006))
    add("ALS discovery concordance", r"only ([\d.]+)% of members were down-regulated",
        100 * conc["ALS_C9orf72_discovery|panelB"]["frac"], near(0.06))
    add("ALS discovery Spearman P", r"ρ = −[\d.]+, P = ([\d.]+ × 10[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+)\)",
        rho_p(T["ALSd"])[1], factor2)
    add("ALS independent concordance", r"observed: ([\d.]+)% concordance",
        100 * conc["ALS_Takeuchi2025_independent|panelB"]["frac"], near(0.06))
    add("ALS independent Spearman P", r"ρ = −0\.15, P = ([\d.]+ × 10[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+) \(Figure",
        rho_p(T["ALSi"])[1], factor2)
    add("inversion: AD-down set size", r"— ([\d,]+) down and [\d,]+ up —", len(dn), exact)
    add("inversion: AD-up set size", r"— [\d,]+ down and ([\d,]+) up —", len(up), exact)
    # printed as a magnitude ("... points less likely"), so compare on the magnitude
    add("inversion: ALS discovery", r"the down set ([\d.]+) and [\d.]+ percentage points",
        abs(pct(dn, T["ALSd"]) - pct(up, T["ALSd"])), near(0.06))
    add("inversion: ALS independent", r"the down set [\d.]+ and ([\d.]+) percentage points",
        abs(pct(dn, T["ALSi"]) - pct(up, T["ALSi"])), near(0.06))
    add("inversion: MS discovery", r"opposite sign \(\+([\d.]+) points\)",
        pct(dn, T["MSd"]) - pct(up, T["MSd"]), near(0.06))
    add("inversion: MS independent", r"far smaller \(\+([\d.]+) points\)",
        pct(dn, T["MSi"]) - pct(up, T["MSi"]), near(0.06))
    add("depth: MS discovery testable", r"([\d,]+) of the 1,019 in the discovery data",
        d("MS_Fagiani", "annotated_and_tested"), exact)
    add("depth: MS independent testable", r"and ([\d,]+) in the independent data",
        d("MS_Jakel", "annotated_and_tested"), exact)
    add("depth: MS discovery expressed", r"([\d,]+) of the 256 reach a mean normalised",
        d("MS_Fagiani", "expressed_baseMean_ge1"), exact)
    add("depth: MS independent expressed", r"against ([\d,]+) of the 276 here",
        d("MS_Jakel", "expressed_baseMean_ge1"), exact)
    add("depth: median discovery", r"falls from ([\d.]+) to [\d.]+", med("MSd"), near(0.06))
    add("depth: median independent", r"falls from [\d.]+ to (\d+\.\d+)", med("MSi"), near(0.006))
    add("MDD estimable lower", r"([\d,]+) of the 23 independently replicated members",
        mdd["n_down"], exact)
    C = [c for c in C if c[3] is not None]
    return C


def gate_prose_numbers_reproduce_text(t):
    try:
        claims = _claims()
    except Exception as e:                      # a gate that cannot check must not pass
        return False, f"could not recompute from results/: {type(e).__name__}: {e}"
    missing, wrong = [], []
    for lab, rx, expected, cmp in claims:
        m = re.search(rx, t)
        if not m:
            missing.append(lab)
            continue
        got = _sci(m.group(1))
        if not cmp(got, float(expected)):
            wrong.append(f"{lab}: prose {m.group(1)!r} vs recomputed {expected:.6g}")
    ok = not missing and not wrong
    detail = f"{len(claims)} statistics recomputed from results/, all reproduce"
    if not ok:
        detail = (f"{len(wrong)} disagree {wrong[:4]}" if wrong else "") + \
                 (f" | {len(missing)} claim(s) no longer found: {missing[:4]}" if missing else "")
    return ok, detail


def gate_prose_numbers_reproduce(t):
    return gate_prose_numbers_reproduce_text(t)


GATES = [("no change-marking in DOCX", gate_no_change_marking),
         ("no biomarker language", gate_no_biomarker_language),
         ("withdrawn claims not asserted", gate_withdrawn_claims_absent),
         ("no overclaiming verbs", gate_no_overclaim_verbs),
         ("scope stated correctly", gate_scope_correct),
         ("no dangling references", gate_reference_orphans),
         ("abstract within 250 words", gate_abstract_length),
         ("figures separate, no JPEG", gate_figures_separate_no_jpeg),
         ("response letter complete", gate_response_covers_every_point),
         ("no unfilled slots", gate_no_unfilled_slots),
         ("archive DOI present", gate_code_doi_present),
         ("copies carry no withdrawn claim", gate_copies_free_of_withdrawn_claims),
         ("highlights within Elsevier limits", gate_highlights_format),
         ("marked copy is a true redline", gate_marked_manuscript_roundtrip),
         ("figure panel refs resolve", gate_figure_panel_refs),
         ("prose numbers reproduce", gate_prose_numbers_reproduce)]


def run():
    t = prose()
    fails = 0
    print(f"{'GATE':<34}{'RESULT':<8}DETAIL")
    print("-" * 104)
    for name, fn in GATES:
        ok, detail = fn(t)
        print(f"{name:<34}{'PASS' if ok else 'FAIL':<8}{detail}")
        fails += (not ok)
    print("-" * 104)
    print(f"{len(GATES)-fails}/{len(GATES)} passed")
    return fails


def self_test():
    """Negative control: feed each text gate a defective input and require it to FAIL."""
    print("\nNEGATIVE CONTROL - each gate must FAIL on a deliberately defective input")
    print("-" * 104)
    cases = [
        ("no biomarker language", gate_no_biomarker_language,
         "This atlas provides a prioritized resource for biomarker investigation."),
        ("withdrawn claims not asserted", gate_withdrawn_claims_absent,
         "The 25-lncRNA pan-neuroinflammation core replicated by a binomial test against 0.5."),
        ("no overclaiming verbs", gate_no_overclaim_verbs,
         "These data demonstrate the mechanism and confirm the proposed model."),
        ("scope stated correctly", gate_scope_correct,
         "Integrating cortical single-nucleus data from the four disorders including MDD."),
        ("no unfilled slots", gate_no_unfilled_slots_text,
         "An archived release is deposited with a DOI: DOI_PLACEHOLDER."),
        ("no unfilled slots", gate_no_unfilled_slots_text,
         "The archive identifier is <insert DOI> and the panel count is TBD."),
        ("archive DOI present", gate_code_doi_present_text,
         "An archived release with a DOI will be deposited on acceptance."),
        ("archive DOI present", gate_code_doi_present_text,
         "All analysis code is publicly available on GitHub under an MIT licence."),
        ("copies carry no withdrawn claim", gate_withdrawn_claims_absent,
         "A 25-lncRNA pan-neuroinflammation core is shared across the four disorders."),
        ("highlights within Elsevier limits", gate_highlights_format_text,
         "- " + "x" * 90 + "\n- short one\n- another short one"),
        ("highlights within Elsevier limits", gate_highlights_format_text,
         "- only one bullet, which is below the three-bullet minimum"),
        # the three defects the submitted version actually carried
        ("figure panel refs resolve", gate_figure_panel_refs_text,
         "**Fig. 4** Tested outside AD. **a** Agreement. **b** Inversion control. "
         "**c** Effect sizes.\n\nThe two sets move apart (Figure 4d)."),
        ("prose numbers reproduce", gate_prose_numbers_reproduce_text,
         prose().replace("P = 2 × 10⁻⁶; Figure 4a", "P = 6 × 10⁻¹¹; Figure 4a")),
        ("prose numbers reproduce", gate_prose_numbers_reproduce_text,
         prose().replace("far smaller (+7.9 points)", "near zero (+3.3 points)")),
        ("prose numbers reproduce", gate_prose_numbers_reproduce_text,
         prose().replace("against 119 of the 276 here", "against 205 of the 276 here")),
    ]
    broken = 0
    for name, fn, text in cases:
        ok, detail = fn(text)
        broken += ok
        print(f"{name:<34}{'OK (gate caught it)' if not ok else 'BROKEN - gate saw nothing':<28}{detail}")
    print("-" * 104)
    print("negative control:", "all gates are live" if broken == 0 else f"{broken} gate(s) check nothing")
    return broken


if __name__ == "__main__":
    sys.exit(self_test() if "--self-test" in sys.argv else run())
