# Validation

Dependency mirror: 255 authenticated paths, not a full repository clone.
Direct parent SHA256 manifest 11/11 verified before editing. Baseline
132 inherited Talisman tests passed. Initial full integration 140/140
(8 new tests) passed; after strengthening failed-shadow witnesses,
exact regeneration split and anchor-window pricing, all eight new
tests passed again, and the full suite is rerun before branch update.
Repository-wide scripts/CI not available in this mirror; no global CI
or formal proof-assistant result asserted.

Reproduce from SUCC root:

    python -m unittest discover -s tests -p 'test_talisman*.py'
    PYTHONPATH=. python research/2026-12-31/principia_dissipationis_ternariae/probe.py > /tmp/dt.json
    cmp /tmp/dt.json research/2026-12-31/principia_dissipationis_ternariae/RECEIPT.json
    sha256sum -c research/2026-12-31/principia_dissipationis_ternariae/SHA256SUMS

367 deterministic receipts: 78 raw traces, 3,414 raw arrows,
176 rank congruence lifts on independent enumerated apertures,
1,879 finite inverse edges (omitted rail tails retained), 3,163
nonvacuum anchors, 8,926 reserve shares including 40 active newly
unlocked shares, 8 CP assist records, 360 marked RZ pairs.
969 ground stops, 5,386 parity turns, 629 origin stops; these are
signed reference checks, not frequencies of actual forward ground
events. 329 zero shadows and 301 steady packets retained.
Fresh 40 128-bit origins, seed 202612312359, length 64, plus 32
small controls and six discovery traces. Finite replay checks
independent raw recurrence, unoptimized finite residue enumeration,
direct signed rational reverse suffix, independently multiplied
branch-price paths and sum of actual historic packet receipts.
Exact receipt hashes are stored per record class, with discovery
detail retained. No inference of universal convergence from counts.

Unit tests calibrate wrong parity, truncated rail tail, both nonzero
reference stops, zero/steady mask, actual CP recharge with period
729→81, source-prefix anchor-window cap, and independent marked pair
sum, including nonzero mixed GS/SG channels. Root 1 has no positive
nonvacuum history but raw emission grows exactly (4/3)^n-1.
88 unrestricted inverse layers yield residual fraction <=
(20/21)^88; no time scale, physical power or velocity measured.

No physical interpretation of the chosen routing kernel beyond its
exact arithmetic conservation and Gamma pullback. Unweighted CP
coercivity, global Collatz, cycle exclusion and ER=EPR remain open.
