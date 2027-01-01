# Validation receipt

## Reproduction (from full repository root)

```sh
d=research/2026-12-30/principia_coercivitatis_selectoris
g++ -O2 -std=c++17 "$d/native_full.cpp" -lgmpxx -lgmp -o /tmp/cs_native
set -o pipefail
/tmp/cs_native | PYTHONPATH=. python "$d/gmp_receipt.py" > /tmp/receipt.json
python "$d/oracle.py" > /tmp/oracle.json
PYTHONPATH=. python "$d/probe.py" > /tmp/controls.json
PYTHONPATH=. python "$d/flat.py" > /tmp/flat.json
python -m unittest discover -s tests -p 'test_talisman_*.py'
```

For complete expanded native tape save /tmp/cs_native stdout before
the reduction. It emits exact checkpoint D,a,Q,R, and every
step's conductor ratio, reduced force and signed quotient carry,
plus exact high precision phase floor, aperture residue and seam
certificate per observed stage. Literal lane numerators/denominators
are reconstructed from the clock by CS-01; none are replaced by a
floating source. The independent primary Python replay emits the
complete carry-reconstructible packets with --full and keeps signed
taps explicitly. For the TO controls this also emits the full
entry, anchor, descendant brackets, offsets, and rank marks.
The flat script --full emits all modified-force receipts.

In the isolated partial mirror, the package initializer imports other
unmirrored modules: a namespace-only package shim supplied its path,
without changing any source/test byte. All 196 focused Talisman
tests passed, including 7 new classes of spacing/transport controls.
The full repository test/guard suite, CI, and expanded gigabyte-scale
JSON tape emission were not run here. Input pins verified against
the parent: 85 exact local Git blobs; separate sibling pin.

## Exact data

The GMP full-carry scan ran to n=131086; initial zero plus
17 nonzero checkpoint lifts verified directly by exact division
identity. At every observed clock its raw remainder and quotient
recover the phase exactly; every native seam certified strictly
by the analytic source tail. The independent modular Python
oracle ran the explicit four fractions through 131071. The native
score lower AND upper rational endpoints, charges and ordered
pair counts agree exactly at all three epochs; a third unwrapped
Python replay agrees at 2^14. Precise values are in RECEIPT,
ORACLE and CONTROLS; decimal summaries below are rounded for reading,
not interval endpoints.

| B | L | M | q | Native C_B | F_B long | Proven finite bound on F_B | Completion factor minus 1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16384 | 64 | 256 | 1 | 4.883091009 | 1917/2048 | 19.532365 (up) | 1.467e-8 (up) |
| 32768 | 64 | 256 | 1 | 4.921678173 | 943/1024 | 19.686713 (up) | 1.834e-9 (up) |
| 65536 | 128 | 256 | 1 | 4.900087365 | 7889/8192 | 19.600350 (up) | 9.241e-10 (up) |

Native rank interval widths <2.2e-10. Native longest-ridge data
for the first two scales are inherited from TO, not a new output.
No new precision-floor ties in the native epochs (see receipt).
All finite scales have q=1; higher q was tested in exact finite
synthetic controls, not an asymptotic native observation.

| Distinct hostile history | B | C_B approx. | F_B long | Source/entry |
|---|---:|---:|---:|---|
| TO tagged | 16384 | 114.97543865 | 6171/256 | native force, nonzero entry; 0 seams |
| EC/TO lock | 16384 | 252.00024411 | 1891/8 | native force, nonzero entry; every seam +1 |
| RO flat | 256 | 208.44604227 | 93 | original zero, altered force (461 changed steps) |

The lock and tag satisfy the same proven CS-3 inequality; the
native finite upper bound at 2^14 is strictly below the tagged
actual charge at that scale. Correct observed native rank value
times the declared conservative constant is a certificate of this
separation, not a probabilistic classifier. All control source and
winding marks are separate. The shifted entry certificates retain
the native bank, coarse, and late residues. The flat replay
explicitly checks every actual step equals the declared modified
force and rejects literal-source identification.

The initial combined Python run reached the complete native range
and tagged control but deliberately stopped at the lock's unresolved
generic tail seam routine (its completed phase is exponentially close
to the seam; depth 64 is not adequate). It emitted no final JSON:
not counted as a successful run. The repaired Python control uses
the proved TO whole-prefix and positive-offset analytic seam
certificates, verifies every raw word against the certified
prefix/lock, and exited successfully. GMP native and independent
modular scans both exited zero. No ambiguous seam was rounded
away. No claim of independent full-control replay.

## Boundaries

All finite values at the prescribed epochs are observations, not
a proof of CS-R. The theorem's proof is independent of these samples.
The source tail factor has the stated asymptotic proof; the
compression upper bound on every future epoch does not.
