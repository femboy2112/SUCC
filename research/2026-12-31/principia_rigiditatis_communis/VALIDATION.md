# Validation receipt

- Parent 11-file SHA256 manifest verified; 172 carried source blobs individually authenticated against pinned Git SHA-1 before changing ledger.
- Baseline on parent mirror: 96 targeted Talisman unit tests passed (21.900s).
- Four new exact regression tests passed (3.593s); combined targeted suite: 100 tests passed in 25.671s; independent repeat of same suite passed in 25.084s (same implementation, not independent witnesses).
- Commands (from repo root):
  - `python -m unittest discover -s tests -p 'test_talisman*.py'`
  - `PYTHONPATH=. python research/2026-12-31/principia_rigiditatis_communis/probe.py`
  - `PYTHONPATH=. python research/2026-12-31/principia_rigiditatis_communis/probe.py --full`
- Compact replay byte-identical to RECEIPT.json. Full run 541,946,711 bytes; parsed records checked against compact: 5,532 (1,364 words, 4,096 origins, 21 bounded cases, 30 locks, 16 histories, 5 aliases). For full history rows checked all compact fields and exact shadow/spectrum digests. Full replay can be regenerated; not committing the half-gigabyte expansion, since all raw marks/values are exactly recoverable from the pinned code and complete input schedule. No hand-curated exclusion of failing cases.
- Exhaustive finite valuation words length 1–5 with alphabet {1,2,3,4}; positive integer companion checked by direct rational minus iteration. For 4,096 odd origins 1–8191 at n=16, t=1 and t=3 anchors checked against independent direct signed arrow computation, not merely Gamma congruence.
- Bounded shadow cases: 17 compatible k=1 slices, 4 no_k1, 16 of the 17 compatible next real arrows fail positivity. The one next-positive control is x=233,n=12. Missing k=1 witnesses are not classified as all-lattice failure.
- Held-out histories 10087,99991,837799,670617279 at 48 or 64 letters; 5 report aliases. Direct brute ordered-pair recomputation for several histories and poles at s=0; exact transport/coarse/roof assertions for s=0,1,2. Root x=1 controls; odd-denominator mismatch and nonodd input controls; near-threshold actual seed 27 control.
- Full-repository required checks (all tests, provenance/observer/ordinal scripts), Lean, and remote CI were not run on this dependency mirror; do not label them passed. The mirror lacks those scripts and the entire tree. No independent physical experiment; no Collatz completion claim.
