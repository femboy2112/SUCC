# Validation and provenance

Intake #1164, pinned head
`3f2cf4de8515416bad960d564e7b88f24a334336`.
Authenticated partial mirror (no full Git worktree); exact donor blob SHA
checks for the prior Talisman overlap implementation, manuscript and tests,
duck_bbp, and joint-observer entropy implementation and tests.
Read repo AGENTS.md. Direct git remote TLS verification failed (self-signed
chain); no verification bypass. GitHub connector for branch delivery.
No changes to imported theorem bodies or archival originals. The new
packet and two navigation additions are the only changes.

Python 3.12.16; actual local unit discovery: 33 passing tests (7 new,
9 inherited Talisman, 17 inherited joint entropy).
Controls include transported interval equalities and nested enclosure,
brute-force grid/cylinder counting (including boundaries), compiled
word overlap, exact historical conductor, literal same-force lock, full
integer quotient overflow, altered complement row, rational shift
support and altered cell label, disjoint-mark count and overlap
rejection. A later probe serialization exceeded Python's decimal integer
string cap at X=12288; replaced the diagnostic with binary integer
digests without changing arithmetic or the theorem.

Fresh finite conservative good-prime banks with X=2048,4096,12288
(16,31,87 primes; 725,1425,4228 starts).
At the prescribed M=16 the comparison locks at least 257,513,1537
consecutive starts in the last cell, respectively, while preserving
every bank residue and literal force on the full overlap and using
only the entry conductor. M=256 is off-schedule calibration, not
the prescribed scale. The actual BBP state and comparison state
are separately hashed; shift and row digests retain unwrapped
integer data. Weighted charges use positive integer bit-length
weights for exact finite accounting (the paper permits log p);
logs are descriptive diagnostics only. A comparison is reset at
The initial complete reference replay and both optimized replays were byte-identical.
each scale, not a counterexample to π normality.

No repository-wide provenance/observer/ordinal/full-suite/Lean/CI
certification: this is a partial mirror, not the full checkout.
RE-03 is a conditional-grid counting theorem with classical PNT-AP
as already used in OT-07, not a statistical statement about the
selected π source. RE-04 disproves a stronger uniform-in-entry
statement; RE-06/OT-08 remain open.

Reproduce from full checkout:
```sh
python -m unittest discover -s tests -p 'test_talisman_extension.py' -v
PYTHONPATH=. python research/2026-12-28/principia_rigiditatis_extensionis/probe.py
sha256sum -c research/2026-12-28/principia_rigiditatis_extensionis/SHA256SUMS
```
