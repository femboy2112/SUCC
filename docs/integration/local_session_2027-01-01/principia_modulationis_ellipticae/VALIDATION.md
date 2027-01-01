# Exact local validation

Final standalone run: Python 3.12.16, stdlib Fraction and integer/cyclotomic arithmetic, exited 0. No network from the probe and no repo checkout or write. See final_run.json for exact summary, receipt.json for source rows, finite field sizes, witnesses, lane intervals and polynomial-aperture checks.

| Test | Count |
|---|---:|
| Signed Gaussian digit/deck reconstructions | 3,528 |
| Explicit primitive character multisets restricted to integer rail | 180 |
| Full genuinely two-axis Gaussian shell cases | 254 |
| Exact two-sheet Haar Parseval/reconstruction fibers | 127 |
| Sum and rotated-contrast residue pairs at k=1..8 | 87,380 |
| Actual finite elliptic points checked for CM and Frobenius laws | 3,728 |
| Finite component-character chord law pairs | 8,192 |
| Literal two-lane BBP recurrence ticks across four replays | 384 |
| Literal marked BBP pairs with lag at least 3 | 566 |

For each Gaussian level build characters by ring residues and evaluate the numerator exactly in the cyclotomic root basis; compare to the valuation indicator formula and for integer differences verify complete sorted phase exponent multiset. The first characteristic coefficient and higher harmonic traces are independently checked. Compare actual elliptic point law over Fp for the character and, for CM, over Fp or Fp[i] as required. For each available finite field record actual sizes of rational kernels through six isogeny powers (not expected full geometric sizes). Sum and contrast are tested exhaustively at small apertures. Weil phase tests check coordinate exponent algebra; they do not numerically implement Weil functions, certify a physical phase, or establish rational torsion access in an untested field.

The four-lane raw force and distinct C,D coefficient compiler reconstruct the original U_n from zero. Store all original pole denominators/signs, both rational signed forces/accumulators, raw lane floors and remainders, epsilon and corrected Gaussian word, exact varpi digits and deck, signed chronological impulse, raw RZ odd conductor/remainder, and certified completion interval with unresolved outcome. Complex source labels are chosen in the stated convention. The original raw RZ phase from the remainder determinant is checked per pair against the word difference.

Four diagnostic windows (not the asymptotic atlas):

| Binary depth | Clocks [lo,hi) | Paid pairs | Native sum equal | Gaussian odd equal | Gaussian even equal | Sum equal but odd distinguished |
|---|---|---:|---:|---:|---:|---:|
| 4 | [1,17) | 91 | 7 | 1 | 1 | 6 |
| 4 | [45,65) | 153 | 8 | 0 | 0 | 8 |
| 8 | [16,32) | 91 | 0 | 0 | 0 | 0 |
| 8 | [72,96) | 231 | 1 | 0 | 0 | 1 |

All 76 rows in these four comparison windows have certified completed sum words using six tail terms plus a rational absolute bound per lane; raw and completed words agree within these small apertures. This need not hold elsewhere. Seam eps was nonzero on respectively 8,8,12,14 rows. The first explicit alias is clocks 3 and 16 at M=16, exact Gaussian difference (25572617290405305641, -83524772955022275513), residues (9,7), sum residue 0. The exact pair is reproduced by probe.py. Selected scalar collisions may occur with different actual transverse history.

All seven hostile controls passed: dropping C changes original force; cyclic-four mutation; noninjective sum quotient; two chiral reads need one deck bit; positive nonsquare twist changes finite-field point count; omitted seam changes raw word; actual joint equality differs from sum equality. During development a bad test for J² at two-torsion was corrected (negation fixes order-two points, doubling maps to O); the final run uses the correct negation identity and every checked point passes. No full repo or Lean run, no statistical or physical inference.
