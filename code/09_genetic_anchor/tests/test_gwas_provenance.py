"""Tests for the file-based GWAS provenance writer in fetch_gwas_loci.py.

These verify that build_source_provenance() records the truthful provenance of the
GWAS loci that are ALREADY on disk — endpoint, access date, per-disorder locus
counts, and a SHA256 checksum of each gwas_loci_{disorder}.tsv — WITHOUT
re-downloading anything (no network access).
"""

import hashlib
import json

from fetch_gwas_loci import (
    build_source_provenance,
    GWAS_CATALOG_RELEASE,
    GWAS_CATALOG_BULK_ZIP,
)


def _write_tsv(path, n_rows):
    """Write a minimal valid gwas_loci TSV with n_rows data rows."""
    lines = ["chr\tstart\tend\tlead_rsid\tmin_p"]
    for i in range(n_rows):
        lines.append(f"1\t{1000 + i}\t{2000 + i}\trs{i}\t1e-9")
    path.write_text("\n".join(lines) + "\n")


def test_build_source_provenance_counts_and_checksums(tmp_path):
    """Counts come from the files on disk; checksums are SHA256 of each file."""
    counts = {"AD": 3, "ALS": 1, "MS": 2, "MDD": 4}
    for disorder, n in counts.items():
        _write_tsv(tmp_path / f"gwas_loci_{disorder}.tsv", n)

    meta = build_source_provenance(tmp_path)

    # Per-disorder counts reflect the files on disk
    for disorder, n in counts.items():
        assert meta["disorders"][disorder]["n_loci"] == n
        # Checksum equals an independent SHA256 of the same file
        expected = hashlib.sha256(
            (tmp_path / f"gwas_loci_{disorder}.tsv").read_bytes()
        ).hexdigest()
        assert meta["disorders"][disorder]["sha256"] == expected


def test_build_source_provenance_records_endpoint_and_date(tmp_path):
    """Endpoint URL and access date are recorded truthfully."""
    for disorder in ("AD", "ALS", "MS", "MDD"):
        _write_tsv(tmp_path / f"gwas_loci_{disorder}.tsv", 1)

    meta = build_source_provenance(tmp_path)

    assert meta["source_url"] == GWAS_CATALOG_BULK_ZIP
    assert "releases/latest/" in meta["source_url"]
    assert meta["access_date"] == GWAS_CATALOG_RELEASE
    assert meta["genome_build"] == "GRCh38"
    # honest note that latest is not immutable
    assert "not immutable" in meta["reproducibility_note"].lower() or \
           "not pinnable" in meta["reproducibility_note"].lower() or \
           "moving" in meta["reproducibility_note"].lower()


def test_build_source_provenance_is_json_serializable(tmp_path):
    for disorder in ("AD", "ALS", "MS", "MDD"):
        _write_tsv(tmp_path / f"gwas_loci_{disorder}.tsv", 2)
    meta = build_source_provenance(tmp_path)
    # round-trips through JSON without error
    s = json.dumps(meta, indent=2)
    assert json.loads(s)["disorders"]["AD"]["n_loci"] == 2
