# Reproduction and claim boundaries

Direct parent 07993d014b74e5fc52200dc2ec5ae51c0f5b47c0 (#839). Read AGENTS.md at that head. Only new research files; no imported theorem/code modified. Three standalone JS replays executed in the connected tool's V8 isolate. No full repository checkout or full Python suite/provenance/Lean run in this turn. Exact integers, finite formal phase labels and rational assertions use BigInt or bounded exact integer arithmetic; floating phasor magnitudes and decimal row differences are labelled diagnostics. These scripts are not machine-checks of the infinite paper proofs. No invented CI pass or external referee.

Run the files with Node.js (each prints a JSON receipt):

- node probe.js
- node independent.js
- node atlas.js

Compare with the corresponding JSON receipt. IEEE floating arithmetic may differ slightly across engines; exact assertion counts should agree.

## Executed receipts

| Probe | Exact work | Scope |
|---|---|---|
| probe.js | 180 literal source steps; 780 factor round trips; 180 formal spectral pairs and 12 exact coefficient multiset comparisons; 36,636 joint key/inverse checks, 266 adjacent keys; 5,460 Hilbert visits, 5,454 edge checks, 5,456 nested blocks, 5,460 real-leaf cells and 5,456 transverse refinement checks; 1,244 exact formal root filters; 10,070 mixed stationary root evaluations over 45 censuses | Complex magnitudes floating only; bounded exponents and finite grids |
| independent.js | 2,512 local modular literal pole transitions across conductor cases (plus common-denominator replay); nine terminal port matches; 168 exact primary pairs; 504 exact reduced shifted CRT checks; 2,129 finite-field sample/inverse coefficient checks including adaptive grids; 441 reference quadrature identities | Different common-denominator/modular implementations agree; 168 relative-chart comparisons are floating phase diagnostics, not exact checks; finite field is an algebraic calibration of DFT, not an interval certificate for complex amplitudes |
| atlas.js | 4,416 exact row sums and column sums each; 384,960 enumerated sparse transition entries across the matrix builds (including direct composites); 1,360 coarse/direct composition row comparisons, 1,024 nonzero exact defects; 336 exact refinement-cell comparisons | Exact rational mismatch, approximate max row L¹ decimal; L=4,8,16 zero in tested two-step case, L=32 all rows differ |

At N=32, p=2,q=3, source phase correlation magnitude ~0.126586211115927; at p=3,q=5 ~0.165490071068476. These reproduce corresponding BF measurements. At N=32 with auxiliary pairs (7,11),(7,13),(11,13), primary correlation magnitudes ~0.1257720, 0.1210644, 0.1106719, respectively; corresponding complementary magnitudes agree to floating precision in this sample. Birth times are retained in the receipts. Small samples cannot establish the exponent in CR-07; the completion/differencing paper proof is the basis for that claim.

Controls: core loss and marginal collision proven algebraically, direct vs projected composition distinguished exactly, unequal coefficients (one nonunit) included in local stationary root censuses. BF-07 moving lock and constant-tape countermodel preserved in CR-08. Neither a random auxiliary primary nor a Hilbert walk is treated as a selected orbit.

## Integrity

Exact source blob SHAs of the executed scripts and their receipts:
- probe.js 41d1229dce2e17de9c8a10544405d729b4d08a54
- receipt.json def2d9d6de906b9bc386c215266599fe5d56c7af
- independent.js cbd115aeca2a226d47a4c81ec0c58f04308fd353
- independent_receipt.json 184d0456728d451aad809248ee88bad5c2d69429
- atlas.js 91bc3ba2ab644a71743980050ea34197d1d64b9a
- atlas_receipt.json fb7e2d3392f247167c75511a7b8b969f79431315

All paper statements are scoped in README and the theorem files. A suitable next falsifier is an independent mathematical review of the two-conductor stationary phase/differencing estimate, additional conductor and harmonic mutations, plus a genuinely source-sensitive estimate on the diagonal signed overlap. For a physical interpretation the missing instruments are lawful state preparation, coherent reference, actual clock transport, and a local covariant field coupling with separately calibrated stress. No physical spacetime reconstruction, ER=EPR theorem, RH or pi normality theorem is claimed.
