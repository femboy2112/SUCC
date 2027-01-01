# Validation

Parent: #1225, commit 76f9ac644b524d111ffbafa1d94d11c92dc1d984.
Additive child; three sibling manuscripts were read at pinned commits
and their relevant arguments checked without silently merging stacks.
Exact native dependencies and sibling source blobs in SOURCE_BLOBS.txt.

Reproduce from repository root (Python 3.12):

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py'
PYTHONPATH=. python scripts/observer_foundations_probe.py
PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
PYTHONPATH=. python research/2026-12-31/principia_pressurae_intertextilis/probe.py > /tmp/pi.json
cmp /tmp/pi.json research/2026-12-31/principia_pressurae_intertextilis/RECEIPT.json
sha256sum -c research/2026-12-31/principia_pressurae_intertextilis/SHA256SUMS
```

37 test methods passed in pinned sparse mirror (7 new, 30 inherited).
Both observer probes passed. Exact deterministic receipt regenerated
byte-identically. Seven new methods cover 128 nine-arrow actual
histories and all five raw sectors; independent integer recurrence
and affine carry; 252 local chord comparisons and ordered triples;
odd-aperture low-count census m=0..3 (including 32768 odds at m=3);
40 seven-arrow pressure/quadrature histories; four six-arrow marked
RZ cohorts; steady transport/zero-current control; one-interval
diagonal-only control; same-word source/primitive alias; 65-clock
sparse language and static recurrence mutant. Finite scans do not
establish infinite nonrepeat.

The exact machine/primitive APIs are used directly; an independent
integer loop checks histories, direct expansion checks chord C and
the finite aperture enumeration checks the shell count formula.
These are independent methods within one arithmetic source, not
independent human provenance. No fitted or statistical parameters.
The sparse-language mutant is inherited CA, not new evidence of
escape; static mutant is deliberately not trajectory-consistent.

Root archive provenance verification attempted: missing
provenance/IMPORT_MANIFEST.json in the sparse mirror. Thus full
repository validation/hosted CI is not certified. Direct Git TLS
certificate verification had failed during parent checkout;
authorized repository connector used for publishing, not disabled TLS.
No formal kernel certificate. Receipt is compact deterministic JSON
with all declared raw events and lookahead included, not a complete
serialization of every temporary test object.

Source intuition/names: Leah, 2026-12-31. No prior receipt, archive
source, or previous claim changed.
