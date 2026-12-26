# Reproduction and calibration

Partial connector-backed checkout of the exact RECURRENTIAE parent, not a full clone: 16 parent source/artifact blobs independently matched by git hash-object. Root rules and ledger fetched at that parent; source/sister provenance in SOURCE_BLOBS. No changes to inherited code. The root required provenance and foundations/ordinal scripts and full-root/Lean/CI tests are not available in this partial checkout; do not infer they passed.

From repository root:
```sh
python -m unittest discover -s tests -p test_principia_impetus_observatoris.py -v
python research/2026-12-25/principia_impetus_observatoris/probe.py > /tmp/io-compact.json
cmp /tmp/io-compact.json research/2026-12-25/principia_impetus_observatoris/receipt.json
python research/2026-12-25/principia_impetus_observatoris/probe.py --full > /tmp/io-full.json
sha256sum -c research/2026-12-25/principia_impetus_observatoris/SHA256SUMS
```
8 focused tests passed; all 84 available Principia regression tests passed (python -m unittest discover -s tests -p 'test_principia_*.py'); regenerated compact receipt is byte-identical. 512 literal clocks, 170 prime births; full payload 11 MB, all 26 compact stream hashes recomputed against parsed full raw payload. Canonical JSON sorting after key normalization fixed a numeric-key vs string-key ordering discrepancy; it was a receipt encoding issue, not a source discrepancy. Receipt is reproducible from unmodified parent, no source row discarded from the full payload. All finite gap intervals include every lag via rigorous positive tail cap and are grounded by the constant-midpoint trial and nearest-edge estimate (no numerical diagonalization claimed).

Representative **certified intervals**, displayed rounded outwards, h=1:
| X | X^4 lambda_open | X^3 lambda_cyclic |
|---:|---:|---:|
|16 | [0.00067737, 0.00068635] | [0.00054625, 0.00057339] |
|32 | [0.00073558, 0.00074062] | [0.00058626, 0.00060724] |
|64 | [0.00076681, 0.00076948] | [0.00060918, 0.00062471] |
|128 | [0.00078301, 0.00078439] | [0.00062235, 0.00063359] |
|256 | [0.00079126, 0.00079197] | [0.00063002, 0.00063806] |

Theoretical limits 0.0007996207... and 0.0006425523... respectively; convergence is proved analytically, not fit from these five shells. Additional signed h=-3 shell at X=128. Rational direct rail phase products vs independently rephased edge split; zero midpoint-relative velocity but nonzero geometric work; exact rational unit-half-angle controls; identical-rail mutation removes the gap; h=0 boundary rejected by nonzero-h probe; wrapped shell comparison; common shifted seed (not literal) preserves Delta and a certified comparison lock return lower bound >0.998 at X=256. Four actual empirical histories (2 shells, static/adaptive) match exact count energy to independent enclosed finite character sum with bin carry retained and first-visit work paid.

Assessment: proofs use independent algebraic and asymptotic arguments; the interval calibrations reuse the same literal arithmetic, and do not constitute independent samples of an unknown source law. Explicit stationarity, same-null lock and wrap controls falsify stronger claims. Selected forcing remains open.
