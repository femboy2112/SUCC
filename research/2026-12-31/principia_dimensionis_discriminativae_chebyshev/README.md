# PRINCIPIA DIMENSIONIS DISCRIMINATIVAE II
## Continuous causal Chebyshev: the virtual orientation operator
2026-12-31 · direct continuation of [#1222, DD-01–08](https://github.com/femboy2112/SUCC/tree/59b9f1f2f36d211bc78f52de5df2a16572bd0a0c/research/2026-12-31/principia_dimensionis_discriminativae).

Leah's refinement: the finite distinction between four chiral
forms and ten one-step Collatz transition classes is a crayon
drawing of continuous generalized causal Chebyshev. The
virtual fourth pole is the dynamic relation between visible
construction and the hidden distinction released by its
causal transformation. We recover the exact existing native
signed fold, rather than replacing it with a generic
Chebyshev analogy. A finite state-cardinality, scalar
measurement rank, intrinsic manifold dimension, inverse
covering degree, and operator singular spectrum are
different dimension contracts.

The native ancestry is [RTP-01](https://github.com/femboy2112/SUCC/blob/d7baa592b6966e5e7798fcfb468d1681fd777482/research/2026-12-24/principia_radicum_perturbatarum/MANUSCRIPT.md)
(#1047) and [ES-01](https://github.com/femboy2112/SUCC/blob/02483afecd05226a0f98a581b34824718a6135b5/research/2026-12-20/principia_rigiditatis_selectionis_endpoint/ENDPOINT_SELECTION.md)
(#977). Their signed transport and source-selection obstructions
stay intact. RTP uses negative force f_j on its distinct
indexed root clock; ES and original-zero literal BBP use
their own directed forces. The proofs here apply to any
specified real-turn twist, then specialize independently to
literal BBP. No identification of two different Gamma clocks,
or of Collatz sectors with BBP pole indices, is assumed.

## DDC-01 — Native circle, visible fold, hidden orientation

**PROVED LOCAL.** Let e(t)=exp(2πit), b a positive integer,
typically 16, and fix an authenticated sequence of turns τ_j.
The marked full circle action is

    z_(j+1)=e(τ_j) z_j^b.

With z=X+iY, a=cos(2πτ), c=sin(2πτ), the exact RTP-01
formula at each step is

    X' = a T_b(X) - c Y U_(b-1)(X),
    Y' = c T_b(X) + a Y U_(b-1)(X).

Here T and U are the classical first and second kind
Chebyshev polynomials. This follows from z^b=T_b(X)+
iY U_(b-1)(X) on X²+Y²=1. Retain the sign of Y.
For RTP take τ=-f_j; for the literal ascending BBP take
τ=r(j+1), keeping the actual four signed lanes.

The observer q(z)=Re z sees exactly the two mirror sheets
z and conjugate(z) at an interior X∈(-1,1); at endpoints
there is only one point. In exact contrast,

    q(F(z)) - q(F(conjugate(z)))
      = -2 sin(2πτ) Y U_(b-1)(X)
      = -2 sin(2πτ) sin(2πbθ),  z=e(θ).

This is DD-02's canonical same-report defect, no arbitrary
choice of section. The real fold alone descends iff
sin(2πτ)=0 (choose any θ with sin(2πbθ)≠0 for necessity).
Where c U_(b-1)(X)≠0 the signed hidden coordinate is
recoverable from the next observation:

    Y = (a T_b(X)-X') / (c U_(b-1)(X)).

For a nonreal twist the point-and-next-observation quotient
resolves both sheets except where the actual fold has made
them identical on the circle. At the endpoints they were already identical.
For generic points one additional bit within the original
cosine fibre suffices to reconstruct z, but a *continuous*
globally signed report Y is an extra real coordinate subject
to X²+Y²=1. Thus the carrier is still intrinsically
one-dimensional. It is not a second independent continuous
state variable. This is the precise continuous analogue of
the finite D± chirality refinement, not a claim that either
Collatz or BBP is physically a circle embedding of the other.

If d(t)=dist(t,(1/2)Z) then 4d(t)≤|sin(2πt)|≤8d(t),
by the sine chord bound on [0,π/2] and π<4. Consequently
the exact separation gap G of the two cosine targets obeys

    32 d(τ)d(bθ) ≤ G ≤ min(2,128 d(τ)d(bθ)).

At a known initial exact X, observation error radius below
G/2 suffices for unique sheet decoding; if ≥G/2, the
midpoint is ambiguous in the worst case. This is conditional
on known X and τ (errors in these require additional
polynomial stability bounds). Full rank alone does not
supply a paid measurement precision.

## DDC-02 — Chronological Gamma and the continuous cave quotient

For k successive folds let

    B=b^k,  T_(j,k)=sum_{i=0}^{k-1} b^(k-1-i) τ_(j+i).

The complete map on the initial point is
F_(j,k)(z)=e(T_(j,k)) z^B. Direct substitution proves
T_(j,k+l)=b^l T_(j,k)+T_(j+k,l). This is the same
ordered affine Gamma cocycle as RTP-01 at its actual
composition order and DD-06 on its separate affine carrier.
No deformation parameter s≠1 is assumed to compose as the
native clock.

An unwrapped phase Θ retains W=floor Θ and γ=Θ-W,
with raw Θ'=bΘ+τ, W'=bW+w and w=floor(bγ+τ).
Keep signed τ, every tap, raw prefix and W,w.
For two mirror phases ±θ their lag k visible gap is

    -2 sin(2π T_(j,k)) sin(2π b^k θ).

The two mirror trajectories are indistinguishable at all
observed clocks precisely if this product vanishes at every
paid k. If 2b^k θ is integral, the two *circle* images
have coalesced from that time forward, under all subsequent
common twists. They can still have distinct unwrapped
integer windings. If all cumulative twists through a
given clock are half-turns, visibility can be delayed.
If one cumulative twist is nonreal and the two points
have not already coalesced, it splits the initial fibre.
This proves the continuation quotient of DD-03 on this
explicit nonautonomous family (include clock as part of state).

For the literal BBP r(n), 2r(n) is never an integer:
n=1,2 give 47/15,106/819; n≥3 obey
0<r(n)≤47/(15n²)<1/2 from duck_bbp. Hence on each such
known source turn the two-observation quotient is already
the final forward behavioral quotient for the cosine
observer: all remaining same-report pairs immediately
coalesce as circle states and therefore share every later
shadow. Not so for the coarse Collatz partition of DD-05,
whose strict refinements can continue arbitrarily long
on varying origins. The same universal non-descent
principle has different recursion depths.

Controls: θ=1/7 with twists (0,0,1/9) first splits at
clock three; θ=1/32 is killed by the radix-16 fold
regardless of following rotations. Two individually nonreal
turns (1/5,-16/5) can have real cumulative turn at lag two,
so a previous split is not licensed to remain visible in
each later scalar observation. Keep the entire observed
history and raw deck; don't erase earlier distinctions.

## DDC-03 — The inverse covering budget: growing dimensions without new coordinates

The continuum construction may have one independent angle
while inverse discrimination increases with chronological
depth. Given exact endpoint cosine cos(2πβ), known cumulative
turn T and degree B=b^k, all circle antecedents are

    θ = (±β-T+j)/B mod 1,  j=0,...,B-1.

For β not a half-integer the two signs give disjoint
sets (otherwise their difference would imply 2β is an
integer); each sign has B distinct roots. At a cosine
endpoint the signs coincide. Thus there are exactly 2B
generic antecedents and B at the boundary. Pigeonhole
and enumeration give sharp auxiliary binary label costs
ceil(log2(2B)) and ceil(log2 B), respectively, for known
endpoint and paid cumulative twist. At b=16 these are
4k+1 and 4k. The signed orientation bit couples to the
k-fold deck branch budget, not another independent circle
coordinate. Unwrapped winding adds a separate unbounded
integer ambiguity unless a seed/height bound is supplied.
Do not conflate this *inverse* cost with DDC-01's forward
one-bit orientation cost. Exact rational enumerations retain
the two signs and each deck index, including boundaries.

## DDC-04 — The virtual pole is an operator, not one coordinate

Take the real Hilbert space L²(T,m) of functions on the
circle with Haar probability, and use pullback
K_τf=f∘F_τ for F_τ(z)=e(τ) z^b. It is an isometry
since integer circle multiplication and translation preserve
Haar. On the original marked J*0 source evaluations use
the same formulas without replacing its selected empirical
measure by Haar. Haar here only specifies the ambient
function-space norm.

Reflection Jf(z)=f(conjugate(z)) gives even and odd
orthogonal projections E=(I+J)/2, O=(I-J)/2. The
observable cosine chart sees even functions. The canonical
pullback obstruction is

    V_τ = O K_τ E.

This is dual to DD-02's pushforward hidden-kernel
restriction: for a signed measure μ with q_*μ=0,
integral K_τf dμ=integral O K_τ E f dμ for each even f,
since μ annihilates every even function. Pairing with
δ_z−δ_conjugate(z) recovers DDC-01.

Use normalized real harmonics
C_h=√2 cos(2πhθ), S_h=√2 sin(2πhθ), h≥1; constant
has no coupling. Actual Chebyshev power/rotation yields

    K_τ C_h = cos(2πhτ) C_(bh) - sin(2πhτ) S_(bh),
    K_τ S_h = sin(2πhτ) C_(bh) + cos(2πhτ) S_(bh).

Therefore the even-to-odd virtual operator acts by

    V_τ C_h = -sin(2πhτ) S_(bh).

The distinct S_(bh) are orthonormal, so on span(C_1,...,C_H)
the singular values are exactly |sin(2πhτ)|. For a rational
twist τ=p/q in lowest terms, zero modes are precisely
multiples of m=q/gcd(q,2). Hence

    rank_H V_τ = H - floor(H/m).

For irrational τ all modes are active. For any non-half-turn
τ, the full virtual operator has infinite rank (infinitely
many active h). For a half-turn it vanishes identically.
This is the continuous generalization of the finite
rank-difference theorem. A single fibre-level hidden bit
can induce an *infinite-dimensional space of independent
discriminating functions*, although the underlying circle
has intrinsic dimension one. Rank depends on the task
family, not a mysterious extra spatial axis.

**Dynamic coupling.** Write two successive source maps
F1, F2 with twists τ1,τ2; pullback order is K1 K2.
The compressed product is E K1 E K2 E. The exact
composition defect is E K1 O K2 E, just as DD-03's
K_U L_V in pushforward convention. On mode C_h, its
coefficient at C_(b²h) is

    -sin(2π b h τ1) sin(2π h τ2).

Proof: apply K2 to C_h, isolate S_(bh), apply K1 and
retain its even component. Equivalently the exact total
cosine coefficient cos(2πh(bτ1+τ2)) differs from the
product cos(2πh bτ1) cos(2πhτ2) by the displayed term.
This is a literal causal rug intertwining the two
orientations. A nonreal individual twist does NOT
guarantee a nonzero seam on each mode: τ1=1/4, b=16
kills the first factor for every integer h. A formal
two-variable Laurent-polynomial test verifies the identity
without relying on numerical phase evaluations. This
also exhibits why the operator, not just count of poles,
carries the relevant order and resonance.

## DDC-05 — Literal source critical scale: full rank can become weak

For the positive original-zero BBP recurrence

    U_n=16 U_(n-1)+r(n), U_0=0,
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),

the source gives the exact rational

    r(n)=(120n²-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)].

Hence n²r(n)→120/512=15/64=:c0.
For n≥4, 31/(512 n²)≤r(n)≤47/(15 n²)<1/4:
the lower bound follows from numerator≥31n² and
denominator≤512n⁴; the upper is the authenticated
duck_bbp bound. Thus the finite point separation gap
can be arbitrarily weak even while all noncoalesced
sheets are distinguishable in exact arithmetic. For
nonintegral actual rational U_(n-1) of odd reduced
denominator D, 2bU_(n-1) is not integral,
d(bU_(n-1))≥1/(2D), yielding a conditional exact
gap lower bound 16r(n)/D at n≥4. Odd denominator
follows from combining the two even-denominator taps
as -(3n-1)/[(2n-1)(4n-1)]. No claim all raw U_n are
nonintegral is needed.

Let H_n be a positive integer harmonic aperture as clock n→∞. For fixed H or H_n=o(n²), the singular
values satisfy max_{h≤H_n}|sin(2πh r(n))| ≤
2π H_n r(n)→0. Nevertheless all H_n modes are nonzero
for sufficiently large n if 2H_n r(n)<1, because the
arguments lie strictly between zero and π. The finite
virtual rank can therefore equal H_n while the
corresponding operator norm vanishes in this restricted
aperture. Perfect symbolic discrimination, weak observed
contact: rank and precision are mathematically separate.

At the critical aperture H_n/n²→L∈(0,∞), for sequences
h_n/n²→λ,

    |sin(2π h_n r(n))| → |sin(2π c0 λ)|.

The normalized squared singular-value energy has a
continuous profile:

    (1/H_n) sum_{h=1..H_n} sin²(2π h r(n))
      → ∫_0^1 sin²(2π c0 L t) dt
       = 1/2 - sin(4π c0 L)/(8π c0 L).

Proof: uniform convergence of the continuous function
sin²(2π H_n r(n)t) on [0,1], then Riemann sums. The
zero-aperture limiting profile is zero. For H_n/n²→∞
the average tends to 1/2: expand sin²=(1-cos(4πhr))/2.
The normalized geometric sum is bounded by
2/[H_n |1-e(2r(n))|]; r(n)→0 and the denominator
factor is bounded below by a positive constant times
r(n). Since H_n r(n)→∞, the oscillatory average tends
to zero. These are rigorous ambient operator-spectrum
statements, not averages over the actual source's
time samples or selected Fourier values.

This is a continuous discriminative scale emerging
from the literal native four-pole Gamma forcing. In the
weak regime the hidden coupling fades for every fixed
harmonic; zooming along h/n² gives a genuine nontrivial
limit operator profile. It is not an extra physical
dimension and it does not purchase new source data.
The previous DD-07 literal four-lane coefficient-rank
theorem is a different, compatible contract: the
original signed tap vector generates τ; the virtual
orientation operator governs how that τ manifests in
causal observations. No literal BBP tap is declared
identical to the abstract sine channel.

## DDC-06 — Fixed-origin firewall and next probe

All twists and all the operator ranks just derived are
independent of the homogeneous seed, whereas the selected
orbit is not. Write α=sum_{n≥1}16^-n r(n)=π/16
(using the classical BBP identity) and the positive
tail T_n=sum_{j≥1}16^-j r(n+j). Then
U_n=16^n α-T_n. The *wrong* fixed seed s=-α produces
U_n(s)=-T_n, tending to zero. Its every fixed harmonic
has limiting mean 1, not 0, while ALL the causal fold
operators and critical aperture singular spectra above
are identical. Thus nonzero virtual pole, infinite
operator rank, and the critical continuum profile do not
imply original-zero Weyl decay. Even the *same* twists
and full signed Gamma action do not select an origin
without the entry anchor.

The runnable hostile control uses the finite rational
seed cancelling the terminal state at clock N,
s_N=-sum_{j=1..N}16^-j r(j). Its exact prefix is the
negative finite tail, bounded by the native tail_interval.
These seeds vary with N (explicitly not the fixed real
seed proof). The original-zero states and taps are
preserved separately in the receipt, as are full
unwrapped states and windings. No nontrivial zeta-zero
data or imported pi digits are used.

For Collatz the corresponding hard task is to identify
a source-authenticated continuous representation of the
adaptive odd word, not to claim its three/four-point
labels already form a circle fold. A conjugacy or
intertwining realization must preserve actual domains,
source identity, noncommuting valuation-word carry and
primitive compensation. The finite DD-04/05 rank
contrasts are crayon versions of DDC-04's change of
visible function-space rank, not an identification of
the two systems by rhetoric. Try a compatible tower of
marked J*0 quotient observations with actual Gamma
transport, compute the spectrum of the hidden-to-visible
cocycle and its conditioning on a fixed origin. For
BBP/Talisman, compute the **selected** signed pairing of
the hidden operator with actual root currents while
retaining all CRT/deck/lag and tail terms. ES's
near-orthogonal moving-frequency forecasts and fixed-
harmonic temporal-atom obstruction still hold; a
fixed-origin estimate is necessary to close RO-R/OT-08.
No Collatz convergence, RH, or π normality promotion.

[Claims](CLAIMS.md) · [Validation](VALIDATION.md) ·
[Source pins](SOURCE_BLOBS.txt) · [Exact receipt](RECEIPT.json).
