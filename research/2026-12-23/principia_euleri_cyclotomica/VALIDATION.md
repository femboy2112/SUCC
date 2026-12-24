# Validation — PRINCIPIA EULERI CYCLOTOMICA

Exact parent draft #997 head 65e91f36a5c004f8020cefd5d4e5567af7006b60,
tree de08248ba5db22f73f05f15a1c239ef91e69a831. Continuing maintainer
authorized research series; new additive draft branch, no main merge,
release, tag or change to older branches/live systems.

Copied previous runnable reconstruction to new scratch directory,
excluding caches. Revalidated 206 earlier inherited Git blob IDs and
six previous additions previously read back from exact remote commit
(212 total at current parent). Confirmed parent PR ref unchanged.
Read pinned UM, HP, PT, CO notes and unchanged source generator and
certified character instrument. Not full checkout, hosted CI or
independent referee report. Python 3.12.16.

Baseline commands actually run:
- python scripts/verify_provenance.py: exit 0, 72 verified imports
  (17 byte-identical archives, 55 mechanical namespace migrations).
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- python -m unittest discover -s tests -p 'test_*.py':
  456 tests, OK in 133.744 s.

Final:
- Three prerequisite probes repeated and baseline/final outputs
  compared byte-identical by cmp.
- python -m unittest discover -s tests -p test_principia_euleri_cyclotomica.py:
  17 tests, OK in 0.245 s.
- python -m unittest discover -s tests -p 'test_*.py':
  473 tests, OK in 127.428 s.
- python research/2026-12-23/principia_euleri_cyclotomica/probe.py:
  generated full original JSON (406328 bytes), second execution
  compared byte-identical. Packed full receipt with gzip level 9,
  mtime=0; decompression reproduces exact original bytes.
  RESULTS.json is the compact human-readable summary, not an
  alternative run. Full raw arrays preserved in FULL_RECEIPT.json.gz.
- 212 inherited blobs rechecked unchanged; SHA256SUMS covers all
  six other newly added files, not whole repo. No hosted CI.

Replay full receipt (from repository root):
    python research/2026-12-23/principia_euleri_cyclotomica/probe.py > /tmp/euleri-raw.json
    gzip -dc research/2026-12-23/principia_euleri_cyclotomica/FULL_RECEIPT.json.gz | cmp - /tmp/euleri-raw.json

Summary generation: from the full raw bytes loaded as JSON, add
full_receipt_raw_sha256 (hash of raw bytes) and full_receipt_file
("FULL_RECEIPT.json.gz"). At every native/lag record remove
raw_n_t_coords_floors_errors and insert raw_count (length) and
raw_rows_sha256 (SHA256 over json.dumps(rows,separators=(',',':'))).
Serialize with json.dumps(indent=2,sort_keys=True) plus newline.
The source generator and bounds remain pinned; the gzip contains
all marks actually evaluated, not every future unobserved atom.

Crucible: direct LTE/order and factorization checks, actual marked
lane units, exact completed periodic denominators, CRT joint grid
and lag histograms, overlap/duplicate/malformed grid tests, heldout
q=27,25 chart; additive vs coherent interaction controls, exact
folded pair count. Machin/Taylor and small exact BBP-prefix
calibration inherited and rerun. Four nonfolded actual lag boxes
exclude zero despite exact pure-vacuum cancellation; two folded
boxes also exclude zero. Rational interval endpoints, not rounded
displays, establish the finite statements. Real native complement
specified by full generating law, not discarded or modeled as
random. No source fitting, independence or blind-source claim.
No physical/network testing. No cofinal coverage, residual
interaction decay or pi normality proof.
