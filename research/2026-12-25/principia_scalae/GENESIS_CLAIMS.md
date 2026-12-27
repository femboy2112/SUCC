# Local claim ledger — GENESIS ARITHMETICAE

Research-only [manuscript](GENESIS.md), exact parent
4d1ada0ee1a7a639dfa397b84d3d42ed686a4309, draft PR #1061.
No change to canonical proof status; base-16 π normality OPEN.

| Claim | State | Scope and discriminator |
|---|---|---|
| GA-01 | PROVED LOCAL | Literal odd envelope M and normalized H, full absolute same-force ancestor lattice; legal integer-origin class iff δ_s∈16^s Z, exact zero-anchor iff δ_s=0. Odd numerator restart rejected on immediate backward lift. Modulo-winding-only shortcut loses this information. |
| GA-02 | PROVED COUNTERTHEOREM | Full shell lock in already-born raw envelope M_s; stricter H_(s−1) restart preserves normalized theta and subsequent raw birth digits, locks asymptotic two-thirds prefix, unfiltered Weyl modulus liminf ≥1/3, unfiltered conic ridge liminf ≥2/3. Full raw control also inherits CA-06's full-cofactor filtered limit. PNT used for conductor capacity. Both are false ancestries, no change to authentic U. |
| GA-03 | PROVED LOCAL / SELECTED OPEN | For any odd restart grid, full L consecutive ε-near-integer phases (ε<1/17) give exact shrinking cylinder; fraction ≤2ε16^(-(L−1))+2/Q. No selected origin probability or arbitrary mean concentration inference. |
| GA-04 | PROVED LOCAL | Every sufficiently large actual prime first appearance in the literal source has explicit new p-primary residue and growing conic-integral guard; p-free exact inverse excluded, growing relative Galois Gram cancellation on distinct-grade subwindows. Identity embedding not averaged. |
| GA-04b | PROVED LOCAL | Native p≡3 mod4 guarded tick union liminf ≥1/4 on full shells for CAP harmonic range by fixed modulus PNT and Brun–Titchmarsh. Overlaps retained. Relative arithmetic charge exposure, not selected archimedean sign or full coverage. |
| GA-05 | PROVED LOCAL | Full adjacent two-sheet fiber product from moment-selected conic and shift 16 birational to nonsingular E: Y²=X(X²+110X+5329); explicit inverse on charts. Product quartic loses simultaneous sign bit. Bad primes of given model 2,3,73. Analytic conic defect retained. |
| GA-06 | PROVED UNDER EXPLICIT CRITERION | g²=g+1=16 and all-clock pole-free good conic select F_11 uniquely (F_19 fails firewall); full sheets in F_121, group counts 12 and 144 independently enumerated. Criterion is newly imposed, not inferred as a necessary BBP law. |
| GA-07 | PROVED LOCAL | Simple root lift g≡37 mod121, v11(g²/16−1)=1 and order of ratio 11^(k−1) mod11^k. Exact equality of golden and radix clocks at all depths refuted. Chronological/radix joint return 5·11^k. |
| GA-08 | PROVED LOCAL / SHORTCUT REFUTED | r-sheet complete cover genus 1+2^(r−1)(r−2) in char0, also F_11 for r≤11. Third independent sheet cannot be a rational function of E; E(F_11), E(F_121) lack clock-order torsion. Use marked correspondence, not translation. |
| GA-09 / CA-07 / OB-16 / CNC-20 / EN-8/9 / CAP-13 / PV-C / G0 | OPEN | Selected actual zero-origin signed cross-primary cancellation with all birth and complementary support. No global archimedean dispersion or normality proved. |

## Reproducibility

From repository root:

~~~sh
python -m unittest discover -s tests -p 'test_principia_*.py' -q
python research/2026-12-25/principia_scalae/genesis_probe.py | diff - research/2026-12-25/principia_scalae/GENESIS_RESULTS.json
(cd research/2026-12-25/principia_scalae && sha256sum -c SHA256SUMS)
~~~

Independent finite checks: direct raw rational history and marked
cofactor recurrences, all three literal prime classes including
negative and 5-divisible harmonics, backward odd-denominator
rejection, full and stricter restart controls (B=512 normalized
holdout), small exact cylinder enumeration, explicit birational
inverse on finite points, field enumeration over F11 and F121,
golden root lifts to depth six, and separate integer sieve
incidence counts. Small normalized shell lock lengths shrink
to the certified available mesh rather than being assumed equal
to the asymptotic target. Numerical conic ridge/trace readings
are calibration only. No finite probe is an asymptotic proof.

Verification on isolated exact-parent SCALAE snapshot: see
final validation record below. Full repository/Lean/provenance,
observer and ordinal scripts unavailable in this isolated
snapshot; no CI result asserted.

Final validation: 82 inherited manifest entries verified in the exact
parent snapshot, 271 inherited focused tests plus 12 new tests
(283 total) passed; standalone receipt replay byte-for-byte.
