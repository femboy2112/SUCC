# PRINCIPIA VESTIGIORUM NULLORUM — traces of constructionally erased zeros

2027-01-01. Additive successor to DIFFERENTIALIS OBSERVATORIS (DO-01–04),
REALIZATIONIS DEFECTUS (RD-01–02), TERMINORUM VIRTUALIUM (TV-01–06),
IMPLICATIONIS VIRTUALIS (IV-01–07) and DECOHERENTIAE OBSERVATORIS.
Main base 16ba82a97f33b4ef6ca92f54116008b558125583. No old result or
archive is replaced. Scope: exact observation quotients, periodic spectral
and jet refinements, and a native BBP Gamma zero-fiber example; not an
announcement of a new physical field or resolution of a flagship problem.

## VN-01. The zero-relative observation quotient

Let X be a carrier with a legal evolution T and readout P:X→Y.
A constructional zero is an observed equivalence class with distinguished
readout 0; it is NOT the assertion that each carrier representative is 0.
An omitted event is instead a missing domain point, not a measured zero.
Retain the time, source, availability and raw representative separately.

For a linear carrier V over a field, put K=ker P. The strongest faithful
version of the proposed freedom is an exact sequence

    0 → K → V → im P → 0.

Two lifts of the same observation differ by k∈K. Every linear functional
annihilating K factors uniquely through P, by the representative rule.
For a fixed zero fiber, every k in K is a possible lift in the unrestricted
linear model, not a free deformation of a fixed authenticated source.
For dynamics, the observation quotient carries an induced T iff T(K)⊂K.
Necessity follows by comparing k with 0; sufficiency by the representative
rule. For nonlinear systems replace K by the kernel pair of P and require
that equivalence be respected. The quotient is universal among readouts
constant on its fibers. If the carrier has a specified admissible set A,
use (x+K)∩A; it may be a singleton or empty.

For a horizon L define the blind space

    K_L = ⋂_{j=0}^L ker(P T^j).

With time-dependent observers use the actual marked P_j T^j instead.
For fixed P,T, K_∞ is the largest T-invariant subspace inside K.
Indeed T maps its intersection into itself and any invariant subspace
inside K is contained in every kernel. In dimension d the chain has
stabilized by step d (Cayley–Hamilton gives the same conclusion). A static
zero is NOT necessarily dynamically blind: T swapping two coordinates and
P reading the first coordinate exposes (0,1) after one step.
A genuinely blind perturbation remains so over all allowed observations.
No observer who sees only those identical reports can identify it.

The categorical object is thus the common-witness limit of the actual
observer maps; the image of the stacked map is its separating quotient.
A refinement Q contributes exactly rank(Q|K_L) new linear distinctions,
following DO-02. A duplicate or any function of the old readout adds none.

## VN-02. Periodic dynamics and spectral support

Assume T^m=I, on a finite-dimensional complex vector space (or a splitting
field with characteristic not dividing m). Set ω=exp(2πi/m) over C
and define the spectral projections with declared orientation

    E_k = (1/m) Σ_{j=0}^{m-1} ω^(-kj) T^j,
    V_k = im E_k,  k=0,…,m-1.

Character orthogonality gives E_k E_l=δ_kl E_k, ΣE_k=I and
T E_k=ω^k E_k. The Fourier transform of the full observation sequence
is P E_k v. Hence

    K_∞ = ⊕_k (V_k ∩ ker P).

Both directions follow by inversion of the finite DFT. This separates
spectral modes that are genuinely invisible from zero instantaneous
values formed by cancellation between visible modes. For a unitary T
on a complex Hilbert space of finite dimension, the energy identity is

    (1/m) Σ_j ||P T^j v||² = Σ_k ||P E_k v||².

Thus spectral cancellation at one time cannot hide a visible component
through a full cycle. A rank-deficient P on a repeated eigenspace still
has a permanently invisible subspace; phases do not fix that deficiency.

Exact hostile model: cyclic shift on eight slots, x↦(x_1,…,x_7,x_0).
P=x_0+x_4 has rank-one instantaneous readout and rank-four full-cycle
observability; odd modes are invisible because 1+ω^(4k)=0 for odd k.
Reading x_0 alone is rank one instantaneously but rank eight over a full
cycle. A second view x_0−x_4 resolves all four odd modes. The finite F_17
implementation uses ω=2 (order eight) and exact modular elimination,
separate from the theorem; it avoids approximate zero tests.

For a periodic marked scalar tape a_j, a mask that discards Z⊂Z/mZ
has a |Z|-dimensional kernel of supported edits. The complete spectrum
recovers all those edits by inversion; merely measuring retained entries
does not. With inaccessible events there is no claim that the missing
measurements exist. If z_j is supported on Z then its first h consecutive
Fourier coefficients identify it once h=|Z|, by Vandermonde on distinct
ω^(-j); with fewer than h scalar rows a nonzero kernel remains. Arbitrarily
chosen frequencies can alias (e.g. positions 0 and 4, even modes).
This is a declared *finite* cyclic spectral model, not the real BBP orbit.

A related differential is Δ=T−I in the same declared orientation.
ΔE_k=(ω^k−1)E_k; its r-th power multiplies by (ω^k−1)^r.
On the nonconstant modes Δ is invertible, but its zero eigenspace is
the entire fixed subspace. Preserve the zero mode / anchor rather than
mistaking recovery of differences for recovery of a full signal.
Higher differences can amplify numerical error; no stability guarantee
without a metric and conditioning bound.

## VN-03. Zero jets: a hierarchy of (non-)vanishing

Let a smooth local scalar readout f vanish at a point x. In a declared
chart, order-r jets are the partial derivatives through total order r;
at a hypersurface with local defining coordinate u and tangential
coordinates y, f(u,y)=u^s a(u,y) with a(0,y)≠0 has zero normal derivatives
of orders <s and ∂_u^s f(0,y)=s!a(0,y). A proof is repeated product
differentiation. The first nonzero jet is a covariant leading homogeneous
form under smooth changes of coordinates with invertible differential
(use the Taylor expansion). The coordinate value of a derivative alone
is not invariant; preserve the basis and orientation. In a 1-D chart
u↦c u+O(u²), the leading coefficient is multiplied by c^s if substituting
the new coordinate into the old expression. Odd-order signs can flip.

Two analytic scalar functions with equal jets of all orders at a point
are locally equal by convergence of their Taylor series. Finite jets do
not imply equality: 0 and u^(r+1) agree through r. Even infinite jets do
not imply smooth equality: 0 and exp(-1/u²) extended by 0 at u=0 have
identical derivatives there but differ off it (each derivative is a
polynomial in 1/u times the exponentially decaying factor). Thus zero
residual, zero derivative, absence of a probe, and genuine nullness are
distinct cases.

On a dense set of ordinary observations, a continuous scalar signal
supported only on isolated points must be identically zero by continuity.
Changing an L^p representative at finitely many points is invisible
to that equivalence class; point evaluation is not a well-defined L^p
functional. A Dirac mass is a distribution, not such an L^p modification;
it is not invisible to tests with nonzero value at its support. A separate
event fiber or a declared jet/readout is required; "always impose an
arbitrary smooth signal at zeros without affecting the original system"
is therefore REFUTED as an unconditional statement.

Finite difference analogue: for a polynomial of degree ≤d over Q,
Δ^r f(0) in the unit-step convention provides the Newton coefficient
of binomial(u,r). The forward triangular Newton expansion follows by
repeated Δ binomial(u,r)=binomial(u,r−1). The whole paid jet bank
identifies the polynomial; fewer coefficients permit a nonzero rival.
Mixed differences require all four marked corners; a zero in any
one corner alone certifies no interaction.

## VN-04. Native Gamma: exact nonzero spectral lift on a zero fiber

Use the unchanged four signed original BBP poles from RD-01/TV-01:

    a=(4,-2,-1,-1), s=(0,3,4,5), x_n=8n−7,
    g_i(n)=a_i/(x_n+s_i), r(n)=Σ_i g_i(n),
    L_i(0)=0, L_i(n)=16 L_i(n−1)+g_i(n),
    U_0=0, U_n=Σ_i L_i(n)=16 U_(n−1)+r(n).

All statements about the **original source** use this one chronology,
not reset windows, invented marks, or sampled replacements. The two
even-pole contributions separately have valuation −1; their sum has
odd denominator, as RD-01 proves. Let U_n=N_n/D_n in reduced terms
with D_n odd. At depth k retain

    R_k(n) = N_n D_n^(-1) mod 2^k  ∈ [0,2^k),
    C_k(n) = (N_n−D_n R_k(n))/2^k ∈ Z,
    U_n = R_k(n) + 2^k C_k(n)/D_n.

The carry is not presumed to be an ordinary integer winding; its
numerator C is integer and the full 2-local carry is rational. This is
an exact lift of a visible residue, with D, signed lane terms, and
integer real winding kept separately (DC-0). At the zero fiber R_k=0,
the normalized next-depth readout R_l(C_k/D_n) is generally nonzero.
The lift identity is

    R_(k+l)(n) = R_k(n) + 2^k R_l(C_k(n)/D_n).

It follows by reducing the exact rational equation, no independence or
asymptotic hypothesis. In particular the character at depth k is 1
on the zero fiber while the depth k+1 character is (−1)^(C_k/D_n mod 2).

**Native, not fabricated, alternating signal.** The previously proved
BBP source result BC-0 and its isometry (BC-3a/BC-4) state that the
2-adic extension F agrees at U_n, fixes zero and preserves the dyadic
valuation of differences. Consequently, for every positive integer n,

    R_k(n)=0 iff 2^k divides n,
    R_1(C_k(n)/D_n)= (n/2^k mod 2) at R_k(n)=0.

The second statement follows from v₂(U_n)=v₂(n); both sides are odd
exactly at valuation k. Therefore at successive zero returns n=j2^k,
the fine character alternates (−1)^j. Its co-moving oriented return
difference over consecutive j is exactly −2(−1)^j. Over any even number
of such marked returns its finite DFT lies entirely at the order-two
mode. This is a **conditional deductive corollary of the pinned BC
theorem**, confirmed on finite authentic rational states below. It
is not a new independent random signal: a reader who knows the full
return index j can predict it, and within the actual deterministic
source one cannot arbitrarily substitute this value.

If one permits surrogate U'_n with the same R_k(n), then h_n=U'_n−U_n
may lie in 2^k Z_(2). But preserving the entire original r(n), U_0 and
Gamma equation forces h_0=0 and h_n=16h_(n−1), hence h_n=0. In any
counterfactual lift the forcing discrepancy is h_n−16h_(n−1), with
all lanes and arithmetic carry accounted for. A coarse zero grants
an observer ambiguity, not a new arithmetic source.

## VN-05. Where this connects to the frontier (and where it stops)

- CUCC is the common-source stack of residue, lifted carry, raw four
  signed lanes, and frame/chronological readouts. Do not multiply
  marginal likelihoods or invent independent receipts for algebraically
  dependent views. SUCC/FUCC traversal and inversion on legal fibers
  retain the actual zero origin, orientation and carry; a quotient does
  not canonically choose a representative.
- For TV/IV completion compare a candidate z in the declared moment
  kernel via actual unwrapped force evaluations. The next lamp is
  the rank of new source-native contact restricted to that kernel,
  not the appearance of a virtual mode. The common-blind kernel
  theorem rules out any menu word that only repeats factored readouts.
- For DECOHERENTIAE, an all-zero signed lag-one difference prefix
  leaves the common valuation unknown. A paid absolute or transverse
  anchor is a distinct aperture; neither a spectral transform of all
  zeros nor a speculative coefficient recovers the hidden constant.
- Riemann–Zappa shell counts can discard signs and chronology (TV-08,
  IV-09); compute diagnostics on the same marked pair and retain both
  pre/post signed lanes and integer seam. No positivity or physical
  radiation inference follows from a new finite spectral mode.
- Talisman/RO-R/OT-08: the dyadic return character is predetermined by
  the dyadic isometry and can be shared by different real lifts.
  In particular it supplies neither selected real angular dispersion
  nor the authentic tail/conductor estimate. The next discriminating
  test is to compare *actual* R_k=0 return cylinders' joint unwrapped
  four-lane records, real winding, reduced denominator, numerator
  remainder and authenticated tail, with matched false real lifts
  having identical dyadic records. Prove a uniform selected-source
  separation rather than an average across fabricated phases.
- RH: zeros of an observation operator are not nontrivial zeta zeros;
  no zeta zero locations are construction inputs and no completed
  Weil positivity has been obtained. Collatz, pi normality, RH,
  physical interpretation and the cofinal source-specific bounds
  remain OPEN.

See [CLAIMS](CLAIMS.md), [NOUS](NOUS.md), [probe](probe.py) and [receipt](RECEIPT.json).
