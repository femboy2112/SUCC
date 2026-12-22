# Validation — 2026-12-21

Parent #982 54665324bc3293f2e46b6447d1f60ddb2181d315; all four
prior 2026-12-21 packets, required scripts, and tested core files were
available in the prior hash-checked reconstructed workspace. This is
not a complete Git checkout (direct Git transport previously failed).
Do not represent this subset as the entire repository-wide suite.

Final executed gates:
- python -m unittest discover -s tests -p 'test_principia_frontis.py':
  **10 tests passed**, including held-out old-grid mutation prefix 31
  through clock 130.
- python -m unittest discover -s tests -p 'test_*.py':
  **276 tests passed** in 97.010s on the reconstructed subset.
- python scripts/verify_provenance.py: exit 0; 72 items, 17 identical
  archives, 55 mechanical migrations.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- PYTHONPATH=. python research/2026-12-21/principia_frontis/probe.py:
  final receipt replay byte-identical (cmp exit 0).

Exact receipt covers 1,025 chronological rows through n=1024,
434,902 primary coordinates, 833 exact denominator births and
251,104 protected-stripe leading-unit comparisons. Joint native
principal-coordinate bank sizes 15, 135, 35, 1071; three translations
per bank; 72 coherent tower comparisons, 126 full-history fold
comparisons and 120 even-to-odd tiled pairs. Five exact Green
diagnostics have independent piecewise primitive checks. Adversarial
parity contrasts at 2/3/5 primes have equal every-proper marginals
but J=1/5,31/420,631/80080, respectively. The two rational-endpoint
old-grid controls change 67 and 88 old pulses on exact prefixes
12 and 21, retaining all historical conductor and binary checks;
a third held-out prefix 31 changes 92 pulses.

Diagnostics, not convergence: best constant isolated ternary birth
wave shifts at q=9 and 81 had mean joint circular errors approximately
0.157535 and 0.190014, respectively. Different windows and sizes;
no monotonic or asymptotic inference. Arbitrary circular sorted
phase matching is a deliberately non-native diagnostic, not proof
or a proposed selector. Larger wave-only windows beyond n=1024 are
tested on modular labels only, not on the full U histories.
Exact numerators hashed in hexadecimal where fractions are very
large; rounded decimals are explanatory only. First intermediate
replay hit Python's decimal integer conversion length limit; corrected
with hexadecimal rational hashes before final byte-identical replay.

Checks are different calculation routes (full Fraction vs modular
rail; B2 pair sum vs CDF primitive), not independent mathematical
referees. Root-wide checkout, hosted CI, Lean and external review
unverified. The claims are direct deductions within stated domains;
FC-H remains OPEN and no empirical result is promoted to normality.
