# Validation

Additive partial research mirror, exact parent #1093 1b6b847fe135912369f22518d340f4abe2334966, original modules unmodified; append-only claim ledger. Commands from repository root:

    python -m unittest discover -s tests -p 'test_principia_*.py'
    python research/2026-12-26/principia_origamatis_arithmetici/probe.py >/tmp/origami-replay.json
    cmp /tmp/origami-replay.json research/2026-12-26/principia_origamatis_arithmetici/receipt.json

23 focused tests (8 new, 15 parent) passed. Deterministic receipt: 25,000 odd root-template/terminal-anchor cases; 100,000 doubling-fold exit cases including nonconverting k≥2 and high-exit controls; 99,976 witnessed parallel runway edges; 12,502 immediate conversions; exactly anchor 3 under the stated short seam in the scanned regime; 121 finite words (including empty), 484 lifted fold checks against direct inverse application on four branches, 14,641 common-target word-pair tests, 3,279 full ternary finite clock checks, exact prime period and aperture examples. These probes exercise the proof formulas; no universal claim is inferred from the finite scan.

Proofs and hostile domains are recorded in README/CLAIMS. Full repository provenance/observer/ordinal scripts, full discovery, Lean and hosted CI not available/certified in this partial mirror. No imported source edits or claim promotion; actual Collatz convergence and normality OPEN.
