# Validation · December 27, 2026

Pinned remote parent 61ad633498eef9f91140d938247fdfa2faf1c008, tree b97fd28169c4b8c53823df81d0638155654c3973 (#1150). #1148 and #1149 fetched read-only at the exact listed source commits. No source or imported archival theorem modified.

From repository root:

    python -m unittest discover -s tests -p 'test_principia_diagrammatum_virtualium.py'
    python -m unittest discover -s tests -p 'test_principia_quarticae_causalis.py'
    python -m unittest discover -s tests -p 'test_principia_coercivitatis_quarticae.py'
    python research/2026-12-27/principia_diagrammatum_virtualium/probe.py
    sha256sum -c research/2026-12-27/principia_diagrammatum_virtualium/SHA256SUMS
    python scripts/verify_provenance.py
    python scripts/observer_foundations_probe.py
    python scripts/ordinal_succ_report_probe.py
    python -m unittest discover -s tests -p 'test_*.py'

| Check | Result |
|---|---|
| New focused suite | PASS 7 tests; includes 897 paid binary / odd-conductor cases, 400 deterministic Fourier frame/seam comparisons, 27 separate literal prime Fourier histograms, exhaustive residue loop character comparisons, full pole and charge/current identities, signed/mutated frames, marked segment rejection and actual Talisman replay. |
| Parent quartic realization | PASS 11 tests. |
| Parent quartic coercivity | PASS 7 tests. |
| Deterministic holdout | PASS 512 distinct seeded positive sources above 2^32, 10240 actual odd arrows, checked literal cucc.actual_word, inherited WordMark product, direct character exponents and retarded reconstruction, anchor triangulation and actual prime-divisible endpoint controls. |
| Deterministic receipt and SVG | PASS byte-identical regeneration, valid XML and SVG rendered/visually inspected with Inkscape. |
| Source provenance | PASS process exit 0. |
| Observer foundations probe | PASS process exit 0. |
| Ordinal report probe | PASS process exit 0. |
| Full repository test discovery | INCOMPLETE, timeout 180s exit 124; progress dots but no completed unittest verdict. Some final additive controls were added after starting that run and are covered by the final focused suite. No CI green claim. |

Exact rational arithmetic; no floating comparison or random-time assumption. The reproducible seed for holdout selection is in the receipt, and finite sample calibration does not prove universal orbit properties. Exact prime histogram evaluates only small declared primes and up to two arrows; general character formula has a mathematical proof. Finite complex phase checks reduce polynomial coefficients, not approximate numerical phase. Diagram positions are schematic while every printed coefficient is exact. The full-carry explicit tests for source 165 reconstruct after an earlier descent; the ghost loop test proves a false closure in an observer chart, not an actual positive source cycle. No physical or asymptotic theorem beyond the stated domains.
