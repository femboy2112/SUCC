# Validation — 2026-12-25

Parent VIATORIS #1065 at cbd26e589849322070e734608549545714cac358. Read AGENTS/METHOD, mainline routing and claim audit, source and exact read-only FO/CP/EG donor manuscripts. Connector-backed partial mirror, not a full Git checkout. All nine parent packet/test blobs checked against the parent commit; 45 locally present inherited source-manifest entries checked against their recorded Git SHA. See SOURCE_BLOBS.txt.

Reproduce from repository root:
```sh
python -m unittest discover -s tests -p 'test_principia_viatoris.py' -v
python -m unittest discover -s tests -p 'test_principia_navigationis_causalis.py' -v
python research/2026-12-25/principia_navigationis_causalis/probe.py > /tmp/nav-replay.json
cmp research/2026-12-25/principia_navigationis_causalis/receipt.json /tmp/nav-replay.json
(cd research/2026-12-25/principia_navigationis_causalis && sha256sum -c SHA256SUMS)
```

7/7 fresh parent tests passed (1.642 s). Final 8/8 new tests passed (2.344 s). Final receipt regenerated twice byte-identically. --full retains exact journals, cofactor words, actual per-endpoint two-head data and signed masked numerators; default receipt contains summaries plus SHA-256 of full structures. Direct raw recurrence vs integer cofactor recurrence and independent residual-prime CRT evaluated on the actual source; exact rational arithmetic and inherited certified phasor boxes are used, not floating point proof. Fixed finite native banks starts 64, 192, 320; good starts 2/24, 0/24, 0/24, and the additional fixed width-2 bank at 320 has 4/24. Zero good starts is an empty good-component sum and *full omitted mass*, not measured cancellation. Finite head split at 64 has 2/12 good, 10/12 bad; both shared-age debts are retained. Synthetic uniform fiber H=17 and H=15 alias controls, H=19/257 nonalias. Actual word histogram vs direct word energy. Countermodel at clocks 38, 158, 638, with prior edits and negative harmonic holdout. 84+285+953 protected (clock,prime) marks checked exactly; every normalized anchor and later new birth digit checked throughout each finite horizon, only the declared nonbirth carry changes relative to preceding edit history. For s=638 the edit magnitude ~2.4859e-96, completed phase distance cap ~1.0913e-114 (finite rational bound), 448 decimal digits in its integer conductor price. Rounded values are descriptions of exact receipt fractions. Long cofactor-only block energy is NOT close to 1 despite locked completed phase; tests intentionally preserve this failed overlong-aperture expectation and verify the corrected short-aperture rule. Infinite shadow theorem relies on the written construction, not finite extrapolation.

No full-root, provenance/foundations/ordinal executable gate, CI or Lean certification: complete tree unavailable in this mirror. No independent agents, no independent donor source. Source-specific FO analytic theorem is used conditionally, not machine-proved by these tests. Absolute nonbirth cancellation unresolved. Research-only draft PR; no release/merge or canonical status promotion.
