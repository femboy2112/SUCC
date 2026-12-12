# Validation (2026-12-11; cloud container, Python 3.13, stdlib only)

| gate | command | result |
|---|---|---|
| packet probe | `python research/2026-12-11/principia_portarum/probe.py` | 38 171 exact assertions (A 17 851, B 5, C 48, D 312, E 634, F 19 317, G 4), 10 s; `receipt.json` |
| packet tests | `python -W error -m unittest tests.test_principia_portarum` | 8 tests OK |
| provenance | `python scripts/verify_provenance.py` | `SOURCE_PROVENANCE_VERIFIED` |

- Exact throughout (integers and Fractions). π's hex digits come from Machin's formula in integer arithmetic and, independently, from the BBP closed-rail formula; the two agree on 8 digits at 45 clocks up to n = 127.
- Section A is an independent replay of SPECULI's mirror law (five programs, 200 random rational mixtures, 25 steps each); section F of its Collatz transfer formula and Abel identity. SPECULI's own probes were not rerun.
- The classical theorems used (Coburn, Wold, Minsky, Rice, Ki–Linton, Agafonov, Schnorr–Stimm, Pólya–Carlson, Szegő, Hardy–Littlewood, van der Corput, Wall, BBP, Stoneham, Bailey–Crandall, Nyman–Beurling–Báez-Duarte) are cited from the literature and **not** re-proved or formally checked here; the two that carry proofs in this packet (PT-04, PT-05c) are elementary and self-contained.
- PT-06(d) is exact for K ≤ 8 and says nothing beyond those K; the inequality D* < P^(-1/2) is recorded as an observed regression, not a law.
- Read-only inputs: SPECULI in #888 @ 03794e20 (README and the author-facing summary read; MIRROR/ARITHMETIC/TANGENT not audited line by line), FIDELITATIS #890 @ 83b0656b (README only), ANULI #889 @ 6f23b7a8, #883/#884 as cited.
- Not run: full repository suite for this branch, hosted CI, Lean.
