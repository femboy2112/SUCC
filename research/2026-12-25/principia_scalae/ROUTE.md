# The π route, consolidated

2026-12-25. Reading of main `08c107e1c8d963841d947a23213c4764640798c1` and of the three
research stacks live on 2026-12-25 (tips pinned in §6). This file reorganizes existing
results and adds the [laps-per-kick ladder](LADDER.md). It promotes no donor status and
edits no donor file. **It is a proof route with one named missing estimate, not a proof.
Base-16 normality of π is OPEN.**

## 1. One page

| Layer | Content | Status |
|---|---|---|
| Source | `U_0=0`, `U_n=16U_{n-1}+r(n)`, four signed poles, `U_n+T_n=16^nπ/16`, `0<T_n<(8n+1)^{-2}` | PROVED on main ([spine §1](../../../docs/principia/PROOF_SPINE.md)); replayed independently here |
| Criterion | TARGET PS ⇔ normality (positive primitive tent kernel = Weyl) | PROVED on main (spine §4) |
| Gates | Six later criteria, each ⇔ normality (§2) | PROVED equivalences; no estimate |
| Fence | The controls that any closing argument must reject (§3) | PROVED / OBSERVED as labelled by donors |
| Ladder | Normality as a function of laps per kick; proved for `λ>1/2` | PROVED LOCAL ([LK-03/04](LADDER.md)) |
| Placement | The literal source has `λ=0`: all cancellation is cross-kick | PROVED vacuity + cited asymptotics (LK-06) |
| Missing | One cross-kick, seed-coupled estimate at scale `B²` (§4) | **OPEN** |

## 2. The gates are one gate

Every criterion below was proved equivalent to base-16 normality by its donor. They are
listed so that future work can stop re-deriving them.

| Gate | Coordinates | Donor |
|---|---|---|
| G0 TARGET PS | selected far carry pairs, tent of width `1/16` | [PROOF_SPINE §4](../../../docs/principia/PROOF_SPINE.md) |
| G1 one deck | first-cover deck invariance `A_1(g(y+1)-g(y))=0` | [TR-03/04](../../2026-12-21/principia_turris_radicalis/TURRIS.md) |
| G2 product volume | `(n,y_n)` → Haar(Ω)⊗Haar(T) | [HP-05 (5)](../../2026-12-22/principia_horologii_polorum/HOROLOGIA.md) |
| G3 transverse energy | `Tbar_N→0` on some slow cofinal route | [VC-03 (6)](../../2026-12-23/principia_vacui_cofinalis/VACUUM.md) |
| G4 one-axis action | mean one-axis extruded action → `1/6` | [EX-04 (11)](../../2026-12-23/principia_extrusionis/EXTRUSIO.md) |
| G5 first descent / jet | mean `V_1→0`, mean selected JET → 0 | [FM-05 (12)](../../2026-12-23/principia_formarum_mobilium/MOBILIUM.md) |
| G6 one-lag Gram | `limsup Re R_N(h,r,k)/N² ≤ 0` | DGm-03 (pinned, §6) |

**Why they coincide.** Each donor proof is Weyl's criterion composed with at most three
reusable lemmas, all already proved in the repository:

1. *Tail transport.* Raw, cofactor and completed phases differ by `o(1)` per clock
   (spine §3; LK-02 gives the same `O(1)`-per-kick statement for every kick source).
2. *Rigidity.* A `×16`-invariant probability whose image under an integer multiplication
   `M_c` is Haar is Haar: bounded density, then Riemann–Lebesgue along `16^j h`
   ([VC-04](../../2026-12-23/principia_vacui_cofinalis/VACUUM.md); again in DGm-03).
3. *Progressions.* Normality implies Haar conditional laws on every residue class of the
   clock, by ergodicity of `×16^M` (HP-05).

G1–G6 change the coordinates in which the missing estimate is written. None of them
changes its size. In G3–G5 the reverse implication is existential over slow schedules and
is used only for the equivalence; the forward estimate on any one route is the open part.
**Recommendation:** treat G0 as canonical on main and G6 as its one-lag form, and require
of any new packet an inequality that is *not* an equivalence (§5).

## 3. The fence

Each control satisfies everything a class of arguments uses and is not normal (or shows
the statistic is blind). A closing estimate must fail on each, at a named hypothesis.

| Control | What it keeps | What it rules out | Donor |
|---|---|---|---|
| Locked seed `-π/16` | forcing, drift, curvature; attains `12-16 log 2` | any force-only argument | [SP3](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md), [XB-01](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) |
| Alias seed `1/16` | every later circle phase | "phases determine the seed" | spine §5 |
| All-place counterfeit | finite prefix, zero seed, every local place to any depth, forcing to any tolerance | asymptotic or local-place agreement | [TR-07](../../2026-12-21/principia_turris_radicalis/TURRIS.md) |
| Analytic twins | `N` exact pulses, jets at both endpoints, positivity | finite moments or jets of the kernel | [HZ-04](../../2026-12-22/principia_horizontis/HORIZON.md) |
| Sparse reset | prime-birth injections, state denominators, prefix | birth checkpoints plus denominators | [SPARSE_RESET](../../2026-11-04/gamma_prybar/front3/SPARSE_RESET.md) |
| Nonbirth shadow | every new birth digit, birth carries, top residues | birth-only products | CP-11 (pinned) |
| Common mutation | every monitored primary, exact signed kicks on a finite bank | finite-bank port agreement | DGm-06 (pinned) |
| CRT ensemble | the full coset of admissible lifts | typical member ⇒ selected member (mass `exp(-(2+o(1))B)`) | [LC-09/10](../../2026-12-07/principia_talisman_conductor/SELECTION.md) |
| de Bruijn rival, sixteen roots | any fixed depth; zero primitive energy | fixed finite depth; primitive energy on an arbitrary cloud | spine §5 |
| Order-2 conductor | arbitrarily long gaps | sparsity without order | [LK-03 control](LADDER.md) |
| Four lanes at ternary ticks | the lane-0 tower | tower structure of the full source | [LK-05](LADDER.md) (finite) |

Read together: finite data, local places, jets, births, denominators and force are all
insufficient. What no control keeps is the **exact four-pole law at every tick together
with the rational zero-seeded state**. That pair is the only admissible input.

## 4. The missing estimate

Canonical statement (unchanged from main):

> **TARGET PS (OPEN).** For every `ε>0` and all large integers `B`,
> `G_B ≤ |S_B|/16 + εB²`, where `G_B=Σ_{(n,l)∈S_B}(1-16 d_{n,l})_+` on the selected
> integer carries.

What the present consolidation adds to its description:

- **It is cross-kick.** By LK-06 no within-block cancellation exists at unit gaps. The
  estimate must correlate states at different ticks through the recurrence.
- **It is seed-coupled.** By XB-01 and LK-07 no functional of the forcing alone can
  suffice; the locked seed has the same forcing and far energy tending to 15.
- **It lives at scale `B²`.** SP3 already saves the sharp constant `12-16 log 2` in the
  unnormalized sum, a relative saving of order `B^{-2}`; the locked seed attains it.
- **Smaller rungs.** normality ⟹ (CH_k) ⟹ (CH) ⟹ R1 ⟹ R0
  ([frontier](../../../docs/PI_NORMALITY_FRONTIER.md)). All are OPEN. External context:
  the irrationality measure of π yields only about `log N` digit changes among the first
  `N` binary digits, so even R0 (positive lower density) is beyond published results; the
  frontier already records that no bound on `μ(π)` can supply (CH).

**Uniqueness → typicality**, the phrasing of Main XXXII, is this estimate seen from the
ensemble: LC-03 makes the literal forcing the *unique* small member of its CRT coset, the
averaged bounds (RP-03, LR-03, MR-02) control the *typical* member, and the selected member
has exponentially small mass. No averaging argument can cross that.

## 5. Acceptance test for a closing estimate

A packet advances the route only if its main statement

1. is an inequality for the literal source (zero seed, four poles), not an equivalence;
2. names, for each control in §3, the hypothesis that control violates;
3. is stated at fixed width with error `o(B²)` (or `o(N²)` in G6), on every late shell;
4. uses the state as well as the force (it is false or inapplicable for the locked seed).

A packet that proves a theorem on the ladder (a sub-source or a thinned source) advances it
too, on a different axis: it enlarges the set of kick laws for which the estimate is known.

## 6. Scope notes on the live stacks (pinned, donors unchanged)

Pins: COHAERENTIAE PRIMARIAE
[`53fe8e54`](https://github.com/femboy2112/SUCC/blob/53fe8e54c5a49ec87fd8121f2f48e8ac4959bcf5/research/2026-12-25/principia_cohaerentiae_primariae/MANUSCRIPT.md);
DISSIPATIONIS GAMMAE
[`d534ea4f`](https://github.com/femboy2112/SUCC/blob/d534ea4fdf29c4af5fabc46535804853d954f88e/research/2026-12-25/principia_dissipationis_gammae/README.md);
GEOMETRIAE INVARIANTIS
[`56762d44`](https://github.com/femboy2112/SUCC/blob/56762d4481e0de4b5dc3d44e25c25c1274ab0d1d/research/2026-12-25/principia_geometriae_invariantis/CLAIMS.md).

**SN-1 (CP-14).** The isolated-prime event theorem is correct as argued: for a nonzero
linear relation `kp-k'p'=D`, restricting `p` to the residue classes modulo a finite set of
primes on which `p'` can be prime and applying PNT in progressions gives relative density
at most `C∏(1-1/(ℓ-1))`, and the product tends to zero. It is an upper-bound sieve, needs no
prime-tuple conjecture, and is a theorem about primes. *Reading, not a formal audit.*

**SN-2 (CP-15, DGm-07).** The stated vanishing is a statement about **supports**. The
innovation is `I_n^W=e(H_n r_W(n))-1`, a function of the force only. The lag-zero cross
moment vanishes because an isolated event excites one rail; the fixed-lag moments vanish
because two events at a fixed gap are rare (CP-14). The same limits hold for *any* bounded
sequences with those supports, and for every seed (LK-07). The donors' own boundary
paragraphs say the absolute carrier is not reached; the sharper label is: CP-15 and DGm-07
are **seed-blind and phase-blind**, so by XB-01 they cannot enter a closing estimate unless
coupled to the state. This is a relabelling proposal with a proof, not a refutation; the
theorems stand as stated.

**SN-3 (DGm-03).** A seventh equivalent gate (G6). Its real content is the finite identity
`(2/N²)Re R_N = |W_N(hc_0)|² + o(1)` under the pinned IA/GC hypotheses, which shows the
signed residual is asymptotically nonnegative. Useful as bookkeeping; no estimate.

**SN-4 (CP-14 as a kick normal form).** In anchor coordinates the literal source is a
sparse-kick system with about `(50/3)N/log N` event ticks. This is the statement that puts
π on the ladder of LADDER.md, one scale below its raw placement (LK-06).

## 7. Reading in SUCC × FUCC ∼ CUCC terms [INTERPRETATION, not a theorem]

Kept separate from the mathematics above, per AGENTS rule 3.

- **SUCC** is the kick journal: the ticks `n_k`, the injected rationals `c_k`, the block
  state `u_k/D_k`. It is exact and it only grows. LK-02 is the statement that the journal
  is lossless: block state plus tail reproduces `b^nα` identically.
- **FUCC** is the reciprocal clock view: the same state read modulo `D_k`, where the radix
  is a unit and time is a rotation of period `τ_k`. Inside a block FUCC sees a closed rail.
- **CUCC** asks which pairs (real phase, clock position) actually occur together. On the
  ternary lane the answer is complete: every block is three exact laps, so the joint record
  is the full coset and the real phase inherits the count (LK-04(b)). Frodo walks three
  whole circuits between kicks, Sam's ledger costs `O(1)` per kick, and Sméagol's
  reconstruction is exact.
- **Gollum** appears when a kick arrives before a lap closes. Then the clock position no
  longer certifies the phase, and aligned-looking reports (births, digits at every finite
  depth, ports that agree) can hide that the source has been replaced; §3 is the list of
  ways this happens. For the literal source a kick arrives every tick (`λ=0`): FUCC never
  sees a closed rail, and the whole question is CUCC's — the joint law *across* kicks.

In these terms the missing estimate says: the zero-seeded journal and its reciprocal clocks
decohere across kicks at the rate a typical journal would, although it is the unique
admissible one.


## 8. Addendum: differential conductor descent (2026-12-25)

[PRINCIPIA POLI POLORUM](POLI_POLORUM.md) advances the ladder rather than a new equivalent gate: all positive scales for fixed finite prime banks (PP-02/03), all fixed derivative orders (PP-04), and a synchronized four-pole result (PP-05). PP-06 derives an exact cross-kick identity and a limitation of old-state-only differencing. G0/TARGET PS, S4 and the unbounded-prime regime remain OPEN. See [the local ledger](POLI_POLORUM_CLAIMS.md).


## 9. Addendum: explicit descent and the breadth axis (2026-12-25)

[DESCENT.md](DESCENT.md) confirms POLI POLORUM by re-derivation, replaces its unspecified constants by the finite inequality LK-08, extends the ladder to `λ_j→0` (LK-09), and adds a second axis to §1: the depth share `σ` of the conductor. Proved results live on `σ=1`; the literal source is at `(λ,σ)=(0,0)` (LK-10). §4 and §5 are unchanged: the missing estimate is still cross-kick and seed-coupled, and no rung on `σ=1` supplies it.


## Addendum: primary breadth and cross-kick selectivity (2026-12-25)

[LP-01–03B](LATITUDINIS.md) advance the ladder along growing primary support and show that even joint limits (λ,σ)=(0,0) do not prohibit normality in structured banks. LP-03B retains actual signed BBP contributions from every pole with unbounded retained support. LP-04/05 give an actual inequality for the literal four-pole transfer Gram, uniform against any one fixed-across-lag selected state observable. They do not bound the moving state frequency h(16^d-1) in the absolute lag phase; the locked seed is an exact countercontrol to that inference. G0/TARGET PS remains OPEN. [Local ledger and validation](LATITUDINIS_CLAIMS.md).


## 11. Addendum: the coin ensemble (2026-12-25)

[SORTES.md](SORTES.md) proves typicality in the tightest ensemble so far: delete each term of the series by an independent fair coin, on all ticks (LK-13) or on a set of ticks of density zero (LK-14), and the member is almost surely normal. Every member has zero seed and terms from π's own series, and is as heavy and broad as the literal source. §4 is unchanged and now has a number: the carried state must supply, across kicks, the decorrelation that about `5 ln ln B` coins per window of `log B` ticks supply. The literal source is the corner with no coins.


## Addendum: pole gauges and thin conditional typicality (2026-12-25)

[AG-01/02](AEQUIVALENTIA.md) prove the exact neutral divisor/cycle quotient and endpoint-preserving temporal gauge rigidity. A stochastic walk in this true gauge class is normal iff the authentic geodesic is; independent damping cannot arise from the internally compensated kicks. AG-03 isolates the nonuniform prefix-conditioning boundary. AG-04/05 advance the stochastic axis with higher-order native chirps and o(N/log N) excitable marks, conditioning on every prior carried state. This success changes an endpoint, not a gauge; the selected literal fixed harmonic / TARGET PS remains OPEN. [Local claims](AEQUIVALENTIA_CLAIMS.md).

## Addendum: native cross-place computation (2026-12-25)

[TA-01–04](TRANSDUCTIONIS.md) establish a literal binary ordinal-clock
isometry and parity-resolved ternary birth-shell holonomy, with joint
TV error O(2^u 3^(2k−a)) at growing observation precision. TA-05 proves
the critical floor information is deeper than these observations.
TA-05B transfers selected completed word residues at returning ternary
lags outside a density-zero floor-transition exception set; the active
bit itself is not assumed sparse. TA-06 gives exact oriented endpoint
word decoding and a completed rational-cover product Haar criterion,
with a constant-digit joint-clock countercontrol. G0/TARGET PS remains
OPEN; a projected mixing law cannot replace the moving floor-coupled
word estimate. [Local ledger](TRANSDUCTIONIS_CLAIMS.md).

## Addendum: critical-depth return-conductor collision gate (2026-12-25)

[TG-01–02](TRANSGRESSIONIS.md) cross TA-05's precision boundary by an exact
modular numerator recurrence with denominator depth plus observation depth
and retain the complementary CRT fiber needed for the rational floor.
TG-03 extends the sparse return-lag correction to the *full* return conductor
16^d−1, for which only the two extreme words share a residue. Even without
sparsity, the correction is one of three adjacent cyclic displacements and
costs at most log 3 nats on a return residue (TG-04). TG-05 shows π is normal
iff subexponential collision excess holds in the stated ordered two-limit
long-word return-bank regime. TG-06 may select prime d≥7 and
K_d=(16^d−1)/15, all its primes p≡1 mod 2d, and decompose the logarithmic
collision excess into a nonnegative sum of ordered conditional prime-pair
excesses. The missing arithmetic estimate is this *joint* excess o(d),
not uniform individual prime marginals. Finite diagonal bias is explicit.
No proof of G0/TARGET PS yet. [Local ledger](TRANSGRESSIONIS_CLAIMS.md).

## Addendum: overlap crib dissipation (2026-12-25)

[DC-01–02](DISSIPATIONIS.md) derive the raw-symbol 17-primary rotor
and full 255 overlapping-word crib, with at most three raw lifts and
exact linear propagation. Single large return moduli permit bounded
initial lists; coprime prime banks leave only one global symbol shift.
DC-03 localizes authentic overlapping collisions to exponentially
small scaled-phase neighborhoods and proves finite pair dissipation
to the diagonal, witnessed by rigorous native tail certificates.
DC-04 charges the complete late-window correction path a subexponential
list budget. DC-05 supplies a nonnegative temporal conditional collision
excess on the clipped 16-symbol alphabet via the fixed 17-primary
transducer; sublinear excess in the correct limits is equivalent to
normality in the stated sense. DC-06 bounds the overlap collision law
by the authentic Fejér-weighted harmonic energy at the growing scale.
The previous TG-13 large-primary collision target and this temporal
target remain OPEN. Finite crib decoding, pair separation, and rare
floor transitions do not replace the asymptotic energy estimate.
[Local ledger](DISSIPATIONIS_CLAIMS.md).

## Addendum: causal-historical attention and conditional interference (2026-12-25)

[IR-01–02](INTERFERENTIAE_ROTORUM.md) identify the native equality
crib attention as nested conditional projections, the historical
differential as conditional covariance, and the DC collision budget
as a signed, pair-weighted strictly earlier-start attention score
with diagonal explicitly retained. IR-03 localizes reconstruction
inside the observed history and pays its discarded/interference
budget; already encoded phase is coherent, not decorrelated.
IR-04 resolves primitive symbol harmonics with authentic carry weights.
IR-05/06, using inherited SP-1, prove a native selected/reference
contrast at low rank on the authentic 15-scaled terminal primary
and complement, even for past-only receiver keys. Rank and temporal
Fourier breadth of the demodulated receiver are distinct. Future
next-symbol conditional cancellation IR-8/DC-9 remains OPEN.
No attention normalization, reference scrambling or retrospectively
faithful decoder supplies the arithmetic bound.
[Local ledger](INTERFERENTIAE_ROTORUM_CLAIMS.md).

## Addendum: future innovation and reciprocal Gamma aperture (2026-12-25)

[PV-01](PRAEVISIONIS.md) transports the actual clipped next-symbol
deck through GC's native one-sided Gamma kernel. The raw remainder
recurrence keeps its terminal and clipped-edge source; the latter
has unconditional O(1/log B) conditional L¹ effect on late shells.
PV-02 inverts the filter inside the causal hierarchy with explicit
seam and inverse-tail terms. At a single fixed positive shape,
vanishing row-weighted conditional future energy at one growing
depth implies every fixed word frequency on all late shells.
PV-03 proves equivalence to normality for an existential slowly
growing depth and derives active carry sparsity from either alphabet's
normality, not from rare transitions alone. PV-04 turns the other
unsmoothed gate into an exact strict prequential capital estimate
with history-context regret; the uniform-reference betting identity
does not prove that estimate for π. Neither a deep singleton crib
nor negative finite capital without a capacity term is sufficient.
PV-G/PV-C remain OPEN, as does G0/TARGET PS.
[Local ledger](PRAEVISIONIS_CLAIMS.md).

## Addendum: predictive capital, crew charts and primary spectral deletion

[CAP-01](CAPITALIS.md) proves the pointed restart and inherited
Gamma capital cocycles and a uniform log-capital checkpoint
approximation; no fresh source seed. CAP-02 charges both carry
branches and all seam atoms via a pointwise trigonometric
upper frame and shows the live predictor coefficient variation
is O(B/log B). CAP-03 transports the moving receiver with fixed
shape Gamma, keeping missing ages. CAP-04 uses the authentic
unscaled single-prime split and inherited SP-1, not a scaled
orbit substitution. CAP-05 unconditionally suppresses a growing
o(B) complementary low band (and declared dilated sparse bands)
on a concrete, slowly growing context schedule with sublinear
capacity. The actual signed high-band residual is equal up to
o(1) between the 3 and 5 repartitionings; limsup≤0 would give
PV-C and π normality. CAP-06 proves frozen reference RMS decay,
not a selected origin estimate. The remaining CAP-13/14, PV-C,
G0/TARGET PS are OPEN; see [ledger](CAPITALIS_CLAIMS.md).

## Addendum: birth-gauged predictive residual and crew-rank sieve

[RP-01](RESIDUI.md) splits actual deep Euler jets at their literal
births with compensating CRT rail; the terminal gauge contains
past low-depth and modularly transported unborn contributions.
RP-02 proves the actual short-age primary Gram (3,5,35) with
sparse deep epochs and all structural/carry exclusions charged.
RP-03 removes the forward low band and independent/factorized
age response under the authentic VI-06 fleet. RP-04 identifies
the remaining CAP-13 current with the signed centered shared-age
covariance; RP-05 deletes ANY adaptive growing-rank sector
of that HIGH-band covariance using a primary column operator
norm O(M^-1/2). RP-05B/C establish local relative-age Bessel
sparsity and uniformity across a deep valuation sweep.
NC-08 and coherent comparison locks explain why none rules out
the selected alignment. The signed rank-deleted remainder
RP-14, CAP-13, PV-C, G0/TARGET PS remain OPEN.
[Local ledger](RESIDUI_CLAIMS.md).

## Addendum: two-wavefront cofactor restarts and local conditional deletion

[CFN-01](COFACTORIS.md) lifts CAP's pointed restriction to
the true integer cofactor cocycle, a bijection onto the
birth image with full carry, θ and integer winding.
CFN-02 classifies the marked-edit lattice and obtains
Θ(n^4) for the exact raw force denominator. CFN-03 reduces
the selected current to shared-age restart primary/cofactor
codes plus bounded frozen receiver errors. CFN-04 localizes
the crew Gram to polynomially many adaptive neighborhoods,
deleting distinct growing-rank row/age sectors; CFN-04B
groups radix aliases and improves shared cross-harmonic rank.
CFN-05 removes between-cell response for any admitted
cofactor/feature partition and gives an exact signed
within-cell paired-collision gate. CFN-06 is a stronger
shadow than NC-08 in denominator faithfulness (not error
size): one nonnormal edited real keeps exact instantaneous
reduced denominators, normalized angles, new birth digits,
and vanishing relative force error. Its numerators and
analytic endpoint are different. It refutes a relaxed
shortcut, not the immutable BBP carrier. The signed gate
CFN-12, RP-14, CAP-13, PV-C, G0/TARGET PS remain OPEN.
[Local ledger](COFACTORIS_CLAIMS.md).

## Addendum: contextual permutation attention and matched cofactor ridge

[APT-01](PERMUTATIVAE.md) provides the reusable finite
CUCC marked conditional joint, reciprocal adjoint and
polarized round-trip Laplacian; mixing relies on actual
compatibility/masses and a mission-specific criterion.
APT-02 proves the prime-birth affine Fourier pullback.
APT-03 proves literal force mesoscopic contextual
Gamma-symbol cancellation (actual plateau comparison,
not selected transport). APT-04 exactly lifts original
low mission harmonics back through the analytic
endpoint to high q=h·16^d, retaining every intervening
birth and the full analytic tail. The source chirp is
r+T, with leading 1/(4n²), and complement pure k/H.
APT-05 deletes all outside an opposite matched temporal
band O(B/sqrt M); APT-05B sharpens to a block-local
ridge of O(B/(log B)^(3/4)) bins. APT-06 deletes low
complementary primary frequencies inside that selected
response using the shorter actual Gamma bank.
APT-07 exhibits a coherent lock and shows the CFN-06
shadow preserves the mesoscopic signature up to o(1).
The literal selected matched-ridge sign APT-15,
CFN-12, RP-14, CAP-13, PV-C, G0/TARGET PS remain OPEN.
[Local ledger](PERMUTATIVAE_CLAIMS.md).

## Addendum: full numerator-lattice resolution and joint quadratic ridge

[RNU-01](NUMERATORUM.md) extracts the literal force difference
from paired adjacent cofactor transports, retaining signed primary
numerators and integer winding. A logarithmic reference-offset
character bank separates any nonzero lattice edit robustly at
frequencies of comparable B^4 scale. RNU-02 lifts the selected
low harmonic exactly to this scale with all analytic tail and birth
marks. RNU-03 proves actual lattice-scale force Gram dispersion.
RNU-04 proves mixed analytic–adelic age cancellation for any FIXED
odd-prime bank (including joint 3/5) by successive prime-power
strides lowering the arithmetic conductor while preserving real
curvature; no growing-prime uniformity asserted. RNU-05 deletes
low complementary modes against the fast coupled force. RNU-06
uses a source-determined local quadratic chirp, retaining only
O(B/(log B)^(3/4)) matched coordinates. RNU-07 centers the SAME
remaining quadratic-ridge response on the actual Gamma bank and
deletes adaptive locally low-rank sectors on a distinct macro-window
scale. RNU-08 separates exact sparse-edit detection from its
prevalence and selected transport. The signed RNU-16 gate,
APT-15, CFN-12, RP-14, CAP-13, PV-C, G0/TARGET PS remain OPEN.
Next: quantitative cofactor susceptibility to the exact numerator
code, not just pointwise source authentication.
[Local ledger](NUMERATORUM_CLAIMS.md).

## Addendum: authentic conic completion and harmonic curvature debt

[CNC-01](CONICAE.md) rewrites the exact signed BBP analytic source
as a positive marked inverse-square mixture (no chronological
independence assumption), deriving mean 9/16, variance 73/768 and
strict inverse-clock concavity. CNC-02 gives the source-specific
rational hyperbolic comparison X²−Y²=73/256, with nonzero
1/X squared-clock error and harmonic inverse-clock deficit
73/(512x). Its projective conic completion is a circle, but actual
positive-time path occupancy is NOT full-circle coverage.
CNC-03 derives Euler–Mascheroni and the Euler Gamma product
from the normalized moving curvature tail, charging the absolutely
summable source correction. Direct BBP forward tail return is
parabolic, not Fibonacci; an authentic inverse-golden return
remains to be established. CNC-04 gives full-shell rational B⁴
phase accuracy O(B^−1) and parameter rigidity, even modulo
a common phase. CNC-05 gives a two-clock unwrapped susceptibility
bound: uniform conic fidelity forces eventual literal numerator
equality on the marked denominator lattice; sparse edit averages
are insufficient. CNC-06 extends RNU-04 with one extra chronological
difference, cancelling the actual mixed source against arbitrary
global quadratic twists, fixed prime bank. CNC-07 deletes all
outside a single full-shell conic ridge of relative rank
O((log B)^−11/12) and reapplies the actual mixed adaptive
Gamma rank sieve INSIDE that response, with no commuting-filter
assumption. The signed nonlinear CNC-20 / RNU-16 / APT-15 /
CFN-12 / RP-14 / CAP-13 / PV-C / G0/TARGET PS remain OPEN.
Next: selected cumulative susceptibility to the two adjacent conic
discrepancies, or arithmetic exclusion of the remaining nonlinear lock.
[Local ledger](CONICAE_CLAIMS.md).

## Addendum: reciprocal conic sheets, source aperture atlas and nonlinear dictionary deletion

[FOL-01](FOLIORUM.md) lifts the exact BBP conic clock to two
reciprocal labelled sheets, retains the changing product K(x),
and preserves every original carried mark under exchange.
FOL-02 derives sheet overlap O(x^−2), parity amplitudes,
summable transported frame corrections, and metric firewall.
FOL-03 recovers the harmonic inverse-clock debt directly from
the parity amplitude difference and radial factor, with a
convergent paired source ledger approaching 1/sqrt(2)−γ under
the declared equal-metric marked geometry. Its balanced circle
point has inverse-silver stereographic coordinate; involution
dynamics are not a Pell return or chronological mixing law.
FOL-04 classifies the entire whole-lane-age mark mass algebra
as a base-16 Cantor-type set of dimension 3/4; literal lane
masses 2/5,4/15,1/3 and age masses 15/16,1/16 yield native
unit-circle amplitudes. The gap at mass 1/2 separates the
sheet mechanism; the certified prefix 554B2 of γ² puts it
in another gap and yields unique nearest amplitude-value
sqrt(349361/1048576), a nearest-match diagnostic only.
FOL-05 records meaningful metallic, delay recurrence, equal
sheet and cyclotomic projection comparisons with selection
boundaries. FOL-06 proves the actual cofactor is even under
the literal sheet lift, so symmetry alone cannot cancel it.
FOL-07 derives actual joint source cancellation against an entire
bounded nonlinear conic atlas even with arbitrary quadratic
twists on long macro-windows: far shifts use real/prime
differencing; near incl. the exact conic use the larger
comparison-only actual primary Gamma bank and linear-twisted
RV completion. FOL-08 unconditionally deletes polynomial
adaptive well-conditioned dictionary sectors of the actual
CNC-07 high-primary global-ridge receiver, then uses the
original Gamma centered rank sieve (no commute). Compensated
locks with the primary inverse survive typed controls; signed
FOL-10 / CNC-20 / RNU-16 / CFN-12 / RP-14 / CAP-13 / PV-C /
G0/TARGET PS remain OPEN. Next: selected cross-primary
compensation with full original marks.
[Local ledger](FOLIORUM_CLAIMS.md).

## Addendum: Bernoulli source–vacuum and compensation depth barrier

[OB-01–03](OLEI.md) derive the signed four-pole distributional
boundary current of the positive inverse-square source density,
and Green intertwiner in the original normalized circle. Sharp
odd parity four-lane coercivity and exact rational energies
retain all Fourier modes; the odd feature squared point distance
is the exact circle geodesic metric (unwrapped integer winding
separate). The analytic leading mass, future marked age aperture
norm and antipodal Bernoulli gap independently specified in this
construction agree exactly at −3ζ(−1)=1/4. The actual finite mass
transport and normalized conic curvature produce the paired
1/4−γ ledger with finite-A correction, not a claim of universal
normality or physical identity. OB-04 gives the exact four dyadic
parity rails with original chronological endpoint term and odd-grid
floor; all four saturations equivalent to normality, one rail
fails even for a base-16 invariant law.
OB-05 advances FOL-07 beyond the uncompensated atlas: allow
arbitrary history-adaptive INTEGER inverse multipliers on actual
born primary charges, arbitrary quadratic twists and bounded conic
parameters. Far mismatches cancel by the inherited upper-conductor
differencing. Near the true conic, actual epoch-length linear-twist
Fourier completion (including low/constant ports) plus the original
large-product step and authentic comparison Gamma bank imply
cancellation when even ONE effective residual conductor grows,
no matter how slowly. Persistent comparator coherence forces both
primary inverse mismatches to full depth up to bounded conductors.
OB-06 deletes polynomial-size stable adaptive dictionaries with
the explicit power-rate threshold then reapplies the original
Gamma ranked response. No substitution for the selected receiver.
Next: source-specific proof that the genuine instantaneous floor/
numerator ridge cannot sustain this depth of simultaneous compensation,
or signed paired cancellation in the four parity rails. The
OB-16/FOL-10/CNC-20/RNU-16/CFN-12/RP-14/CAP-13/PV-C/
G0/TARGET PS gate remains OPEN. [Local ledger](OLEI_CLAIMS.md).

## Addendum: absolute charge exclusion and selected-embedding boundary

[CA-01–02](ABSOLUTAE.md) show the genuine rational conic
64/((16n−9)^2−73) is 5-integral, and the literal born
quinary port has a growing top-charge orbit over the
shallow complementary cyclotomic layer. The actual global
conic ridge has zero neutral grade, so after its explicit
primary inverse the homogeneous full-depth inverse grade
is absent (exact algebraic degree, not numerical distance).
[CA-03–04] use LTE return spacing WITHIN each true birth epoch,
Bernoulli odd orbit distance, common Gamma-age grade
orthogonality, and a localized Fejér majorant on the
chronological grid. The new reference average ridge estimate
beats its growing width without independent primes or
unpaid seam/carry erasure. CA-05 gives O(λ^−11/12) on the
actual CNC high-complement ridge and O(λ^−1/2) on the
distinct EN-05 full-cofactor filtered positive ridge in
EXPOSITIONIS NATIVAE (sister pin #1082), keeping their
filter orders. CA-06 proves the identity-embedding shortcut
false: a same-force rational 7-primary seed per shell
preserves 3/5 primary depths and births but asymptotically
locks the completed phase and occupies the identity ridge
despite reference exhaustion and exact grade exclusion.
Applying its same seed to both rails retains SUPPORTUS
CAUSALIS SC-01/02’s entire positive null-support and
complementary moment hierarchy (sister pin #1083). SC-05’s
origin slope is the fourth native quarter observable; CA-03
uses that normalization as the reference charge-orbit distance
saturation scale. That family is NOT the native zero-origin
source. Next lamp: control identity concentration by the authentic
zero-origin numerator/denominator birth envelope or directly
bound the signed selected trace. OB-16/CNC-20, EN-8/9,
CAP-13, PV-C and G0 remain OPEN.
[Local ledger](ABSOLUTAE_CLAIMS.md).

## Addendum: genesis audit and golden elliptic clock

[GA-01–03](GENESIS.md) replace CA-06's unbounded foreign
7-power seed by same-force restart controls entirely inside
the authentic suffix born denominator envelopes. The stricter
H_(s−1) control preserves normalized θ and new birth congruences
with a two-thirds locked prefix asymptotically, enough to
refute uniform late-envelope Weyl/ridge dispersion. The odd
absolute numerator fails even an adjacent backward lift;
the entire prefix lattice down to null origin singles out
the native anchor. The coherent label fraction is exponentially
small, not a bound at this distinguished anchor. GA-04 gives
a nonzero native newborn p-grade in a conic-integral √p
guard and growing relative Gram dispersion; GA-04b proves
liminf guard coverage ≥1/4 by PNT in progression and
Brun–Titchmarsh, retaining all overlaps.
GA-05 derives Y²=X(X²+110X+5329) from BOTH adjacent
moment-conic sheets (not the sign-forgetting product quotient).
GA-06 uniquely selects F_11 under the explicit golden-square
radix/pole-free criterion; F_121 carries all sheet choices.
GA-07 proves the golden/radix discrepancy has order 11^(k−1)
at depth k, so it must be retained as a complementary clock.
GA-08 gives the exact higher-clock genus staircase and
finite group-order obstruction to elliptic translation:
overlap is a correspondence, not a license to reset the
chronological history. GA-09 keeps the genuine selected
archimedean numerator and Gamma-interference estimate OPEN.
[Local ledger](GENESIS_CLAIMS.md).

## Addendum: golden–Gaussian correspondence and selected 5/11 mixing

[AU-01–03](AUREAE.md) distinguish the split Gaussian 5-place,
ramified golden sheet and unramified native conic. The golden
norm-one unit and the same-exponent relative clock have exact
joint order 2·5^k·11^(l−1); the native elliptic quarter-turn
transports the signed Weierstrass constant, which has valuation
one at both primes. Finite equivalence must not erase this carry.
AU-04 proves density-one actual 11-conductor ≥B/(11 log B) by
nested literal deep-arrival epochs, no uniform top-digit claim.
AU-05 extracts the additional born bank with the original ternary
and all other information in the complementary register.
AU-06 splits a common time into five residue classes before
using coprime deeper periods and proves actual selected
5/11 incomplete sums with arbitrary linear twist. AU-07
obtains selected conditional primary power on actual
birth/clock cells through the finite golden/elliptic reports
at 4·5^k·11^l log²B=o(B), common-age low deletion, and
near-conic quadratic inverse cancellation when a uniform
residual conductor grows. AU-08 refutes full-resolution
conditioning (time is then reconstructed) and strengthens GA-02:
all 3/5/11 primary marks and geometric clocks can agree on an
already-born same-force suffix even while completed phases lock.
The absolute zero-origin distinguishes; AU-09 selected
orthogonal cofactor/current remains OPEN.
[Local ledger](AUREAE_CLAIMS.md).

## Addendum: seven-adic fulcrum and witnessed normalization

[AP-01–06](APHEXI.md) give the common signed exponent lattice,
the compatible unit charts at 2,3,5,7, and the singular 11 chart
with an explicit first-order carry witness. The natural maps
on every local coefficient algebra are invertible, including
11-torsion after repair (Yoneda); global CRT/ordinal winding
restores the marked source, not a field isomorphism. The bare
reverse window has exact index-12 compatibility in its 2/3/7
unit reports but lacks the two-window principal degrees.
AP-07 applies the charts to the actual signed BBP deep 5/11
numerators and envelope births, deriving the two non-diagonal
mod-7 birth matrices. AP-08 imports AU-13 onto these growing
finite normalized reports at λ²(J+k₂+1)=o(B), paying the
binary transient. AP-09 preserves the cofactor and the
absolute zero-origin obstruction: next prove selected
cross-primary paired complementary leakage, rather than
mistaking categorical reconstruction for statistical mixing.
[Local ledger](APHEXI_CLAIMS.md).

## Addendum: native adjacent twin-prime rail and Bernoulli sieve

[GP-01–04](GEMINITATIS.md) derive the 6k±1 candidates
from consecutive literal signed offset-4 BBP deliveries at
3k,3k+1 (not same-block gap four), exact cyclotomic conjugation,
source energy 40/12+25/12, pairwise primary root towers and
CRT carry. The globally factor-free integral address is only
zero; true twin selection uses the moving square-root cutoff.
GP-05 obtains a complete-period normalized sieve Green deficit
O(p_max^−2); GP-06 independently recovers the classical upper
bound O(X/log²X) by explicit Selberg weights, retaining the
singular-series/short-interval distinction. GP-07 transports
AU/AP's selected born-primary estimates onto the actual
growing finite twin-admissible chronological cells with
normalization cost paid. GP-08 constructs simultaneous composite
controls preserving each legal finite report and separates true
twin lower-bound/parity and selected full-cofactor gates.
[Local ledger](GEMINITATIS_CLAIMS.md).

## Addendum: exact Collatz return and switched twin-rail coherence

[TG-01–05](TRANSITUS.md) decompose every positive odd Collatz
trajectory into the author's exact depth-one primary exchange
and next affine boundary return. Full valuation resonance
3C+2^e−1 has unrestricted extra ternary carry even at fixed
branch e,α; the exact inverse catalogue and compositional
binary/ternary cylinders retain actual integer winding. Binary
Haar reference words and ternary stationary law agree with
the Oily affine suffix calculus, not a selected-orbit theorem.
TG-06 derives the actual switched pair action K(k)=ceil(3k/2)
with a recorded partner attachment and all skipped BBP forces;
(47,49) refutes prime preservation. TG-07 constructs an
invertible two-sided binary shift on the joint binary future
and ternary Cantor past; finite CRT cells are realizable but
the infinite ternary past contains only signed integers 0,−1.
TG-08 pays the finite clock cell normalization in inherited
selected-primary estimates. TG-09 separates Collatz selected
gain, twin parity/lower-bound, and full BBP cofactor gates.
[Local ledger](TRANSITUS_CLAIMS.md).
