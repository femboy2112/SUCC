# PRINCIPIA SCALAE

**The laps-per-kick ladder and the consolidated π route.** Research-only, additive, on main
`08c107e1`. Base-16 normality of π is **OPEN**; nothing here claims otherwise.

[Route](ROUTE.md) · [Ladder and proofs](LADDER.md) · [Poli Polorum](POLI_POLORUM.md) ·
[Explicit descent](DESCENT.md) · [Growing breadth](LATITUDINIS.md) · [Claims](CLAIMS.md) · [Validation](VALIDATION.md) ·
[Receipts](RESULTS.json)

How many laps of its current clock does a BBP-type orbit complete before the source kicks
it again? Writing `λ = log(gap)/log(conductor)`:

- For `λ > 1/2`, with the radix of large order on the conductor, the constant is normal
  (LK-03; Bailey–Crandall for a single tower). The proof is a finite inequality (LK-3).
- A literal sub-series of the BBP source lies there: lane 0 at its ternary births,
  `β = Σ_j 4/(9^j·16^{(9^j+7)/8})`, is normal, and each of its blocks is **exactly** three
  laps with exactly vanishing block sums (LK-04).
- Keeping all four lanes at the same ticks already breaks the tower (LK-05, four exact rows).
- The literal source has `λ = 0`. The block inequality is vacuous there for every
  conductor (LK-06), and force-only statistics are seed-blind (LK-07). So the one missing
  estimate is cross-kick and seed-coupled; [ROUTE](ROUTE.md) states it, collapses the seven
  equivalent gates onto it, lists the controls it must reject, and records scope notes on
  the 2026-12-25 stacks.

Later layers on the same branch:

- [POLI POLORUM](POLI_POLORUM.md) (second contributor) closes the ladder for every fixed
  `λ > 0` on a fixed finite prime support by differencing plus lifting the exponent.
- [DESCENT](DESCENT.md) confirms that proof step by step, makes the descent a finite
  inequality with explicit constants (LK-08), lets the order grow without bound so that
  `λ_j → 0` (LK-09), and measures why the mechanism cannot reach the literal source: its
  conductor is first powers of many primes, with `O(√n log n)` nats of depth out of about
  `6n` (LK-10).

- [LATITUDINIS PRIMARIAE](LATITUDINIS.md) gives growing-support bounds,
  selective screening of entire short-period breadth sectors, a normal model
  with both scale coordinates tending to zero, and a literal signed four-pole
  BBP normal subseries with unbounded retained primes (LP-03B). For the literal
  full source it proves a cross-kick compensation frame and fixed-state
  observable selectivity, not absolute moving-phase cancellation. It repairs
  the underflow and adds a rational certificate API to LK-08.

- [SORTES](SORTES.md) confirms LATITUDINIS, withdraws the reading it corrected, and changes
  the axis: toss a fair coin for each term of the BBP series and delete it on tails. Almost
  surely the remaining number is normal (LK-13), it still has a heavy, broad conductor and a
  kick at half of all ticks, and coins on a density-zero set of ticks suffice (LK-14). π is
  the outcome with no tails; that corner has probability zero and remains OPEN.

Reproduce from the repository root:

```sh
python -m unittest tests/test_principia_scalae.py tests/test_principia_scalae_descent.py tests/test_principia_poli_polorum.py tests/test_principia_latitudinis_primariae.py -v
python research/2026-12-25/principia_scalae/probe.py          # prints the receipt
python research/2026-12-25/principia_scalae/probe.py --write  # rewrites RESULTS.json
```

Standard library only. No external digits of π and no random seeds.

- [AEQUIVALENTIAE GEODESICAE](AEQUIVALENTIA.md): exact neutral pole-section and chronological endpoint gauges; true-gauge geodesic equivalence and a no-go for independent damping inside a decaying gauge; higher-order literal chirps and a deterministic excitation schedule with o(N/log N) marks giving almost-sure normality relative to each fixed background. π's selected all-heads path remains OPEN.

- [TRANSDUCTIONIS ADELICAE](TRANSDUCTIONIS.md): the authentic zero-origin rational
  BBP state inverts the dyadic ordinal clock and resolves event-driven ternary
  holonomy; TA-04 proves a growing-precision joint counting law with all signed pole
  arrivals. TA-05 identifies the deeper selected-floor precision boundary. TA-05B
  proves sparse floor-correction transitions and density-one oriented-word residue
  transfer at ternary return lags. The completed word distribution remains OPEN.
  [Local ledger](TRANSDUCTIONIS_CLAIMS.md) · [Exact receipt](TRANSDUCTIONIS_RESULTS.json).

- [TRANSGRESSIONIS PRIMARIAE](TRANSGRESSIONIS.md): exact compatible critical-depth
  numerator transport and complementary quotient; full return conductors
  16^d−1 preserve oriented words up to the two extremes and constrain the
  selected floor correction to adjacent cyclic carry. TG-04/05 transfer
  collision entropy at constant cost and reduce normality to subexponential
  collision excess; TG-06 gives the large-prime return bank and exact
  nonnegative conditional collision budget. The authentic arithmetic bound
  is OPEN. [Ledger](TRANSGRESSIONIS_CLAIMS.md) · [Receipt](TRANSGRESSIONIS_RESULTS.json).

- [DISSIPATIONIS COLLISIONUM](DISSIPATIONIS.md): the two-digit return ring
  is an exact overlap crib system (prime 17 gives the raw symbol difference;
  full 255 permits at most three raw lifts). Coprime large-primary cribs leave
  a global shift. Equal transcripts localize authentic phases exponentially
  and rigorously distinguish every finite set of starts at sufficient length.
  Uniform late-window bit-path bounds pay subexponential carry cost.
  Temporal conditional pair-collision excess on the fixed 17-primary clock
  is an equivalent normality target in the stated limiting regimes; its
  arithmetic estimate remains OPEN.
  [Ledger](DISSIPATIONIS_CLAIMS.md) · [Exact receipts](DISSIPATIONIS_RESULTS.json).

- [INTERFERENTIAE ROTORUM](INTERFERENTIAE_ROTORUM.md): exact nested history
  attention and covariance differential, strictly earlier-start signed
  conditional collision ledger on the 17-primary clipped-symbol path,
  historical phase/Green reconstruction aperture and primitive symbol
  characters. With inherited SP-1, literal low-rank crib receivers have
  vanishing reference-rotation energy but selected historical phase energy
  tending to one, even with past-only keys. This separates reconstruction
  from future-facing conditional cancellation, which remains OPEN.
  [Ledger](INTERFERENTIAE_ROTORUM_CLAIMS.md) · [Receipts](INTERFERENTIAE_ROTORUM_RESULTS.json).

- [PRAEVISIONIS CAUSALIS](PRAEVISIONIS.md): future endpoint queries and
  the native reciprocal Gamma digit deck, including exact terminal
  and raw-16 edge marks. Uniform conditional edge cancellation;
  invertible Gamma aperture with explicit chronological seam;
  one growing-depth row-weighted conditional test suffices for
  every fixed word law, with carry prevalence derived only after
  normality of either alphabet. Strict prequential predictive capital
  has an exact factorial/Gamma ledger and explicit context capacity.
  Selected arithmetic capital nonconcentration / future innovation
  remains OPEN. [Ledger](PRAEVISIONIS_CLAIMS.md) ·
  [Exact finite receipts](PRAEVISIONIS_RESULTS.json).

- [CAPITALIS PRAEDICTIVI](CAPITALIS.md): exact pointed arithmetic
  and inherited-count capital cocycles; sublinear knowledge-chart
  checkpoints approximate the whole causal log-capital path.
  Two-branch carry-aware Fejér majorants and a bounded-variation
  receiver commute with fixed-shape Gamma up to paid seams.
  Native unscaled 3/5 terminal splits and SP-1 give unconditional
  deletion of low complementary bands at an explicit growing
  historical depth. The same selected high-band signed current
  survives in both primary charts; its upper bound remains OPEN.
  [Ledger](CAPITALIS_CLAIMS.md) · [Receipts](CAPITALIS_RESULTS.json).

- [RESIDUI PRAEDICTIVI](RESIDUI.md): exact forward-born deep
  Euler-jet/CRT transport and terminal unborn-deck gauge;
  actual short-age Gram, charged structural switches, common
  Gamma fleet and causal-chart low-band deletion. The terminal
  capital remainder becomes a signed centered common-age
  covariance; arbitrary growing crew-rank sectors and
  factorized-age response vanish unconditionally. Relative
  age alignments are sparse and the estimates uniform over a
  deep valuation sweep; selected signed remainder stays OPEN.
  [Ledger](RESIDUI_CLAIMS.md) · [Receipts](RESIDUI_RESULTS.json).

- [COFACTORIS NONNATALIS](COFACTORIS.md): exact marked
  birth-relative cofactor restart and invertible birth-coset
  transport; literal instantaneous denominator/edit lattice.
  Paired cofactor restart words and frozen receiver retain
  all error/carry; local Gamma Gram permits polynomially many
  adaptive rank deletions, a joint harmonic-age alias bound,
  and conditional between-cell cancellation. The new hostile
  shadow keeps EXACT instantaneous reduced denominators and
  birth marks with vanishing relative force error yet is
  nonnormal; literal numerator/endpoint differ. Selected
  within-cell signed residual remains OPEN.
  [Ledger](COFACTORIS_CLAIMS.md) · [Receipts](COFACTORIS_RESULTS.json).

- [ATTENTIONIS PERMUTATIVAE](PERMUTATIVAE.md): reusable
  [marked CUCC attention component](permutative_attention.py),
  mass-weighted joint/adjoint and conditional graph Laplacian;
  genuine birth-coset Fourier transport and native contextual
  Gamma permutation-symbol mixing. Exact high-radix analytic
  pullback gives a literal numerator-plus-tail chirp and pure
  inherited cofactor. Source dispersion deletes all outside
  a thin complementary matched band (or narrower local
  frequency ridge); a shorter primary bank deletes low
  complementary modes inside it. The signed matched-ridge
  residue remains OPEN, and CFN-06's shadow survives the
  mesoscopic force signature.
  [Ledger](PERMUTATIVAE_CLAIMS.md) · [Receipts](PERMUTATIVAE_RESULTS.json).

- [RESOLUTIONIS NUMERATORUM](NUMERATORUM.md): adjacent
  cofactor character comparator, signed CRT numerator and
  logarithmic robust lattice-phase code with winding. Exact
  B^4 analytic mission lift, actual mixed analytic–adelic
  Gamma Gram by successive prime-power differences and
  Fourier completion for any fixed odd-prime bank.
  Selected low complementary band deletion without freezing
  the fast numerator; quadratic matched-ridge and adaptive
  mixed rank deletion inside the same selected response.
  All edits of the denominator-faithful shadow detected
  pointwise; sparse edit transport and the surviving signed
  response remain OPEN.
  [Ledger](NUMERATORUM_CLAIMS.md) · [Receipts](NUMERATORUM_RESULTS.json).

- [CONICAE CAUSALIS](CONICAE.md): exact positive inverse-square
  mixture of the literal signed BBP source, rational shift 9/16
  and conic offset 73/256. Strict transported curvature defect,
  harmonic tail coefficient 73/512 and native Gamma/Euler–Mascheroni
  limit; inverse-golden coupling not derived. Uniform marked
  squared-conic fidelity forces eventual literal numerator equality.
  Phase-rigid whole-shell rational conic gauge, mixed cancellation
  against arbitrary global quadratic templates and thinner global
  matched-ridge Gamma sieve. Actual selected nonlinear sign remains
  OPEN. [Ledger](CONICAE_CLAIMS.md) · [Receipts](CONICAE_RESULTS.json).

- [FOLIORUM CONICORUM](FOLIORUM.md): exact reciprocal sheet
  exchange retains all BBP marks and the changing conic product.
  Asymptotic sheet orthogonality, parity-amplitude harmonic debt,
  native marked 1/sqrt(2)−γ paired ledger and silver stereographic
  coordinate. Complete whole-lane-age Cantor aperture atlas (base-16
  digits 0,4,5,6,9,A,B,F), native 1/sqrt(3) lane amplitude and
  certified gap/nearest comparison to γ; metallic, delay, polygon
  and equal-sheet families typed separately. Sheet parity alone
  does not cancel the even actual cofactor. New actual mixed
  near/far conic-atlas estimate, including arbitrary quadratic
  twists, and polynomial adaptive stable dictionary deletion
  before the existing Gamma sieve. Fully compensated selected
  nonlinear sign OPEN.
  [Ledger](FOLIORUM_CLAIMS.md) · [Receipts](FOLIORUM_RESULTS.json).

- [OLEI BERNOULLIANI](OLEI.md): actual signed pole measure is
  the differential of the normalized conic density; exact Green
  intertwining and sharp odd-energy lane coercivity, geodesic
  Bernoulli point metric and separately retained winding.
  Native analytic mass = future aperture norm = antipodal
  Green gap = −3ζ(−1)=1/4. Paired source leading-mass / curvature
  ledger converges to 1/4−γ with finite-dilation correction.
  Exact base-16 four-parity-rail budget, odd-grid floor and
  one-rail refutation. New uniform partially compensated conic
  cancellation on actual 3/5 births: persistent comparator
  coherence forces bounded effective residual conductors at BOTH
  ports, even for adaptive integer inverse multipliers. Expanded
  stable dictionary deletion with actual Gamma/carry retained;
  full-depth nonlinear selected sign OPEN.
  [Ledger](OLEI_CLAIMS.md) · [Receipts](OLEI_RESULTS.json).

- [COMPENSATIONIS ABSOLUTAE](ABSOLUTAE.md): native conic is
  quinary-integral at integer clocks; absolute top-charge
  character decomposition of the actual born high-primary ridge
  excludes the exact homogeneous full-depth inverse sector.
  Bernoulli orbit metric and actual Gamma birth return spacing
  give localized Fejér reference ridge dispersion, including the
  distinct positive exposure receiver of EXPOSITIONIS NATIVAE.
  Same-force single rational 7-primary seed control retains both
  shallow 3/5 complementary depths but keeps the identity ridge
  occupied; selected zero-origin exclusion remains OPEN.
  [Ledger](ABSOLUTAE_CLAIMS.md) · [Receipts](ABSOLUTAE_RESULTS.json).

- [GENESIS ARITHMETICAE](GENESIS.md): exact ancestral odd-denominator
  lattice audit and exponential coherent restart cylinder bound.
  Stronger same-force adversaries fit the born raw envelopes for
  an entire shell and even preserve normalized birth reports on
  a positive-fraction locked shell. Genuine first-prime exposure
  has a growing conic-integral guard, with at least quarter lower
  density of covered ticks by the fixed-progression PNT and sieve.
  The full two-clock conic sheets yield the elliptic curve
  Y²=X(X²+110X+5329); under golden-square radix and pole-free
  calibration, F_11 is unique, with F_121 sheet completion and
  a full-depth 11-adic complementary clock. Three-clock genus
  five prevents replacing chronological overlap by elliptic
  translation. Selected zero-origin signed cancellation OPEN.
  [Ledger](GENESIS_CLAIMS.md) · [Receipts](GENESIS_RESULTS.json).

- [CORRESPONDENTIAE AUREAE](AUREAE.md): five's exact ramified
  golden–Gaussian norm-one sheet and complementary relative
  5/11 clock with joint order 2·5^k·11^(l−1). The native
  elliptic quarter-turn is an exact signed-curve correspondence;
  its same-curve defect has order one at both 5 and 11.
  Nested literal births prove density-one growing 11-depth
  without an all-row top-digit assumption. Five-residue time
  splitting repairs the shared 5/11 period; actual selected
  mixed incomplete-sum cancellation, growing finite-depth
  clock/epoch conditional power, common Gamma age deletion,
  and near-conic partially compensated quadratic tests follow.
  Full-depth clock reports reconstruct time; already-born
  altered-origin controls preserve all 3/5/11 ports and
  still lock completed phase. Actual selected cofactor OPEN.
  [Ledger](AUREAE_CLAIMS.md) · [Receipts](AUREAE_RESULTS.json).

- [APHEXI ARITHMETICI](APHEXI.md): simultaneous principal-unit
  normalization of the signed common 2/3 and 5/11 exponent
  lattice. Seven's matrix has unit determinant at all depths;
  eleven's one-digit loss is repaired by a witnessed incidence
  scheme. Natural representable isomorphisms (Yoneda), compatible
  CRT and exact signed winding retain integral realization.
  Literal BBP numerator births intertwine by affine conjugacy,
  including non-diagonal seven-adic birth matrices. AU-07 extends
  to growing finite normalized reports, with binary transient
  paid. Full complementary phase OPEN.
  [Ledger](APHEXI_CLAIMS.md) · [Receipts](APHEXI_RESULTS.json).

- [GEMINITATIS PRIMARIAE](GEMINITATIS.md): native consecutive
  offset-4 BBP lane gives 4(6k−1),4(6k+1), isolated p≥5
  denominator births and the true base-six 5→1 carry seam.
  Twelve's endpoint conjugation classes, even/odd pole energy
  40/12+25/12 and primary-root sieve are exact. CRT admissibility
  has a zero-origin-only globally factor-free integral source;
  birth-relative square-root cutoff is essential. Reference mask
  Green deficit O(p_max^−2), explicit Selberg upper-bound recovery,
  and inherited selected-primary cancellation on growing
  twin-admissible clocks. Actual twin infinitude and full BBP
  complementary cancellation OPEN.
  [Ledger](GEMINITATIS_CLAIMS.md) · [Receipts](GEMINITATIS_RESULTS.json).

- [TRANSITUS GEMINORUM](TRANSITUS.md): exact maximal Collatz
  depth-one exchange on x+1, induced affine segment return
  with arbitrary equal-depth ternary carry, inverse catalogue,
  binary/ternary word cylinders and explicit Oily stationary
  reference law. Actual BBP twin-lane endpoint switch is
  K(k)=ceil(3k/2), not a single Collatz orbit. Its binary
  future and ternary Cantor past form an invertible two-sided
  shift; only 0 and −1 are signed integral infinite pasts.
  Complete intermediate BBP chronology retained; inherited
  selected phase bound on growing finite clock cells.
  [Ledger](TRANSITUS_CLAIMS.md) · [Receipts](TRANSITUS_RESULTS.json).
