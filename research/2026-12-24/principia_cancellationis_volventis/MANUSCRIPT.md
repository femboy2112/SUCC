# PRINCIPIA CANCELLATIONIS VOLVENTIS
## Signed winding, prime-resolved transport and the collision-entropy rigidity class

Additive research child of [APERTURAE CAUSALIS #1034](https://github.com/femboy2112/SUCC/pull/1034),
head 4374c901719ab8378125527739c5d16a0dd3c172, tree
d0aba044c4d91c2a7293b7b2e132db24c7f32102.
Read-only sisters: [DG #1035](https://github.com/femboy2112/SUCC/blob/3839429e4260b0a33558f48c88aa74e55fa53d93/research/2026-12-24/principia_decorrelationis_gammae/README.md),
[CS #1033](https://github.com/femboy2112/SUCC/pull/1033) at d801a782,
[VS #1028](https://github.com/femboy2112/SUCC/blob/8916c5144af764b545a80af71546ced086bc4a7d/research/2026-12-24/principia_vacui_selectivi/README.md),
VA and IU at their pinned branches. No sister merge or change of
canonical source; no claim of π normality.

## 0. Object, prior audit and hole contract

The user's hypothesis: BBP is not the trivial object; the carrier
contains the kernel that is. Recover a tractable classification
of carriers for which signed winding transport forces
base-16 normality. The important test is not whether a kernel
can transport arbitrary data, but whether source-authenticated
prime-resolved forcing yields the requisite empirical cancellation
at the selected real embedding.

| Existing proof | What is inherited, not claimed new |
|---|---|
| [AP](../principia_aperturae_causalis/MANUSCRIPT.md) | lawful marked quotient emissions, native odd/deck aperture, exact later rational pair bank |
| [DM-03](../../2026-12-10/principia_demonis/ENTROPY.md) | maximal growing empirical digit-block entropy iff normality; fixed-word transfer |
| [XB-02/03/05](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) | fixed rational translations harmless, shell-dependent rational locks, finite-prefix and anti-lock no-go controls |
| [Main XXXII frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md), [claim audit](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md) | normality open, selected Riesz-bank inequality NOT on the canonical normality spine |
| GI/CS/IU | selected two-moment, oriented collision and log-charge gates; finite contact/trace not selected density |
| DG-03/04 | true unique odd-pole packet on common source cuts and algebraic trace separation, not identity-embedding decay |

Novel additions: explicit signed-winding/block collision comparison
with constant factor regardless of seam frequency; a one-dimensional
near-collision criterion with subexponential tolerance in the
block length and finite harmonic coercivity; quantitative
rational-anchor collision transport (period factor, not a claim
of new rational-translation theory); protected native winding
difference conductor through a macroscopic relative shell;
strong hostile extra-denominator extension preserving ALL genuine
current odd primaries, finite binary marks, exact plateau schedule
and arbitrarily close Gamma force while remaining locked.
The last control changes the literal source and is quarantined.

The desired actual bound is a source-only mesoscopic near-collision
estimate on the one-dimensional winding stream. Its proof is OPEN.
All results below are exact identities or stated conditional
classification theorems with finite checks, not a replacement for
that estimate. No literature-priority claim for classical entropy
or normality facts and no physical EHHS identification.

## CV-01 — Exact signed shadow of the simple transport kernel

Let b=16. First work with a declared affine carrier

    Ω_(j+1)=b Ω_j−f_j,  f_j∈R, f_j→0,
    W_j=floor Ω_j, γ_j={Ω_j},
    w_j=W_(j+1)−b W_j=floor(b γ_j−f_j).

No random law on f or time is assumed. The homogeneous recurrence
and inverse tail kernel are elementary:

    α=Ω_0−Σ_(t≥0) b^(−t−1) f_t,
    ε_j=Ω_j−b^j α=Σ_(r≥0) b^(−r−1) f_(j+r).

The sums converge absolutely since f is bounded, and
|ε_j|≤sup_(t≥j)|f_t|/(b−1)→0. If f_j≥0, ε_j≥0.
All signed forcing and raw seed remain in α; a truncation is
not an actual equality unless its residual is retained.
Consequently γ_j and y_j={b^j α} are o(1) apart on the circle.
For every fixed ordinary harmonic h their empirical character
means differ by at most 2π|h| times the averaged |ε_j|.
Thus uniformity/cancellation of the winding phase is EXACTLY
normality of the completed shadow α in base b (Weyl's criterion).
This classification by itself is an invariant, not a usable
proof that α is normal. With fixed f, arbitrary real Ω_0
can select *any* shadow; f→0 and even exact knowledge of f
do not force normality without an authenticated seed or
further information. A real-seed lock is not a rational
literal BBP history.

**Native substitution (no source change):** use AP/VS/VA with

    A=π/b, m=b^k−1 (k≥1 fixed), J=D_j, P_j=j−J,
    Ω_j=ω_j=(b−1)m b^j B_J, α=(b−1)m A,
    f_j=(b−1)m b^(j−J) G_j≥0.

The exact completion upper residual is

    ε_j=(b−1)m b^j(B_J−A)>0.

The inherited VA upper-gap bound and critical cut inequality
(a=8J+1) give ε_j≤b*16*(1+8/a)^2/a; for mature j≥2,
J≥floor(j/2), hence ε_j≤1024/j is a convenient conservative
late bound. This uses the actual same four poles, not an
assumed distribution; small exceptional initial rows are
retained. The native f_j=b ε_j−ε_(j+1) tends to zero and
f_j=0 exactly on plateaus. Therefore the authenticated
winding γ_j is equidistributed iff α is base-b normal.
For the latter equivalence to π normality, integer
multiplication by (b−1)m and a radix shift preserve
normality in both directions (DM-03 / VA/SA). For clarity:
subsequential empirical measures of T_b(x)=b x mod 1
are T_b-invariant. If the pushforward by a nonzero
integer multiplication is Haar, the measure is
absolutely continuous (a Lebesgue-null set has null image
under this finite covering). Invariance and the
Riemann–Lebesgue lemma force all its nonzero Fourier
coefficients to vanish. The converse follows from Haar
pushforward. This proof also covers the late blocks
used below when they tend to infinite length.

The other kernel, on an actual marked row, is AP's

    p_(i,j)=Ω_j S_n/b^n, n=j−i, S_n=(b^n−1)/(b−1).

So G(n)=S_n/b^n=(1−b^(−n))/(b−1) is the simple
cumulative geometric response (G(0)=0,
G(n+1)=(1+G(n))/b). It is not the Bernoulli
discrepancy kernel K_b used by GI/VS. Simple linear
response, source-selected forcing and signed nonlinear
measurement are different objects.

## CV-02 — Signed winding words: constant collision debt WITHOUT seam density

For a chronological window of starts I (|I|=N) and block
length L≥1, Q=b^L, let the actual deck word and aggregate be

    Z_(j,L)=Σ_(r=0)^(L−1) b^(L−1−r) w_(j+r)
           =W_(j+L)−Q W_j,
    z_(j,L)=[Z_(j,L)]_Q=[W_(j+L)]_Q.

Retain the full signed word (including negative digits), raw
Z, all f_j and endpoints. AP-04 showed aggregate-only prefixes
need not nest. No "digits" are synthesized from missing
marks. The ordinary base-b block of the completed shadow is

    T_(j,L)=[floor(b^(j+L) α)]_Q.

Define the boundary carry c_j=W_j−floor(b^j α).
On late native rows where 0≤ε_j<1, c_j∈{0,1} even if
the orbit hits seams with positive density. For general
signed vanishing f, late |ε|<1 gives c∈{−1,0,1}.
Exact identity

    Z_(j,L)=T_(j,L)+c_(j+L)−Q c_j,
    z_(j,L)=[T_(j,L)+c_(j+L)]_Q.               (CV-2)

The ordinary-block formula uses canonical floor digits,
also for negative α. No assumption of rarity of c≠0.
When α is normal, seam density does vanish, but that is
a CONSEQUENCE, not an input.

For any finite empirical distribution of labels let

    Col(X)=Σ_a (count(X=a)/N)^2,

the ordered collision probability including diagonal.
If each value of X splits into at most s possible Y
values and each Y into at most t possible X, then

    Col(X)≤s Col(Y),  Col(Y)≤t Col(X).

Proof: use joint counts n_(x,y); per X,
(Σ_y n_(x,y))²≤s Σ_y n_(x,y)².
Sum and use Σ_(x,y)n_(x,y)²≤Σ_y n_y²; reverse
symmetrically. No probability assumption beyond empirical
counting. By CV-2 both split multiplicities are at most two
in the native case (three for general signed vanishing f):

    (1/2) Col(T) ≤ Col(z) ≤ 2 Col(T).           (CV-3)

This is independent of N and L. The factor is best
possible for the general two-shift relation (split a
two-point equal block or merge adjacent blocks).
It pays all endpoint seam carry at *constant logarithmic
cost* even at growing L. It is stronger than assuming
c_j density zero and does not require ordinary digits
to be accessible to the observer. Exact rational
probe checks CV-2 and CV-3 on native late windows
against independent common-source interval floors,
and on signed synthetic shadow controls.

For any fixed L, normal α implies the completed block
frequencies are uniform. Since ε→0, the exceptional
one-sided c_j=1 (or both signed seams) then has zero
density: bound by time spent in an arbitrary sufficiently
small fixed arc about the seam; let its width decrease.
Consequently actual native winding aggregates at fixed L
have uniform frequencies as well. Conversely, one can
recover normality by the growing-scale criterion below
without assuming this seam argument a priori.

## CV-03 — Collision-entropy classification and finite coercivity

Use late chronological windows I_N=[N,2N) (all positive
integers N tending to infinity), so the small source
residual has the stated uniform bound. All L-step
winding outputs through 2N+L−1 must be retained.
Define the single-stream winding collision amplification

    C_(N,L)=Col(z_(j,L): j∈I_N),
    Λ_(N,L)=b^L C_(N,L) ≥1.

This is a histogram of the actual native deck words, NOT
a complete CRT ensemble or algebraic trace.
The sample-capacity inequality C≥1/N gives
Λ≥b^L/N. One cannot demand near-maximal entropy at
L≫log_b N using N samples.

**Sufficient class (rigidity theorem).** For ANY vanishing
affine carrier of CV-01 (native positive or signed),
suppose there are integers L_N→∞, L_N=o(N), such that

    log Λ_(N,L_N) = o(L_N).                   (CV-4)

Then the completed shadow is base-b normal. For the
native authenticated carrier this forces π base-16
normality. Conversely normality implies the existence
of some sufficiently slowly growing L_N with CV-4.
This is a new native signed-winding realization of the
classical DM-03 digit entropy principle, not priority over it.

Proof with a finite coercivity bound: put H(X) equal to
Shannon entropy in nats of the empirical block label,
and Δ_L=L log b−H(T). By Jensen,
H(T)≥−log Col(T), so using CV-3

    Δ_L ≤ log(s Λ),    s=2 native, s=3 signed.

Split each ordinary L-block into M=floor(L/k) disjoint
k-blocks plus at most k−1 remaining digits for any
fixed k≤L. Entropy subadditivity gives Δ_L≥Σ_(q<M)
D(p_q||Unif_(b^k)), where p_q is the k-block
distribution on starts I_N+q k. The shift changes at
most q k starts at each end, so its L1 difference from
p_0 is ≤2 q k/N≤2L/N. Choose q with deficit ≤Δ_L/M
and apply finite Pinsker:

    ||p_0−Unif||_1 ≤ 2L/N + sqrt(2 log(sΛ)/floor(L/k)).
                                                        (CV-5)

Unlike cyclic stationarity this uses the actual
overlapping chronological data, pays the boundary
shift explicitly and needs no synthetic wrap.
Under CV-4 the right side tends to zero for fixed k.
For fixed h≠0 choose b^k>|h| so the uniform k-grid
character sum is zero. Approximating y_j by its
first k digits and γ_j by y_j gives

    |N^(-1) Σ_(j∈I_N) e(hγ_j)|
    ≤ 2L/N + sqrt(2 log(sΛ)/floor(L/k))
      + 2π|h|(b^(−k)+sup_(j∈I_N)|ε_j|).        (CV-6)

Take N→∞, then k→∞. For general initial prefixes
[0,M), decompose into late shells by repeatedly
halving the endpoint (integer rounding contributes
O(log M) points); for any fixed number of shells their
empirical means vanish, remaining initial fraction can
be made arbitrarily small. Weyl gives normality. It
suffices instead to prove the criterion on all windows
[B,B+floor(B/2)) by the analogous geometric decomposition
with ratio 3/2. If more convenient, use the two half
cohorts of [N,2N): combined collision probability is
at most the weighted mean of their collision
probabilities by convexity of the squared norm.

Conversely if shadow normal, ordinary fixed L
frequencies on late windows are uniform by subtracting
prefix counts (or native z uniform by the seam argument).
Choose L_N→∞ sufficiently slowly by diagonal selection,
e.g. ensuring b^L C_T≤2 and L=o(N). CV-3 yields
Λ≤4 in native case on the selected scale. This is an
existence statement, not a rate. No fixed logarithmic
scale is claimed necessary.

**Hostile scale control:** even a normal number need
not pass CV-4 at a preassigned L_N=⌊θ log_b N⌋,
θ>0. Construct a normal digit stream by concatenating
long stages repeating a b-ary cyclic de Bruijn word
of order m (a cyclic word of length b^m containing
every m-word once; exists by Euler circuits on the
(k−1)-word graph). Let cumulative stage endpoints be
S_m=b^(m²), cutting repeat cycles at those endpoints.
For each fixed k and all late stages m≥k, cyclic
k-block frequencies are exactly uniform. For arbitrary
prefixes the incomplete cycles and stage seams have
total error O(k m+Σ_(r≤m)b^r), negligible against
S_(m−1) as m→∞. The concatenation is normal. But
for N≈S_m/3, the whole [N,2N+L) lies within stage m,
and there are at most b^m distinct L-blocks by periodicity.
Col≥b^(−m); (log Λ)/L ≥ (1−m/L)log b→log b
on that subsequence. Take f=0 and that shadow in
the abstract carrier model. Thus requiring a prescribed
mesoscopic scale is a genuinely stronger sufficient
probe, not a disguised proven consequence of normality.
This is not the native BBP trajectory.

## CV-04 — Native one-stream near-collision reduction

Set

    a_(j,L)=Σ_(r=0)^(L−1) b^(−r−1) f_(j+r)
           =ε_j−b^(−L) ε_(j+L).

Exact transport gives
    γ_j = Z_(j,L)/Q + a_(j,L) + γ_(j+L)/Q.
The selected γ_j are not uniformly sampled lifts;
the actual signed Z, a and terminal fraction remain.
Let A=max_(j∈I) a_j−min_(j∈I) a_j, and define
C_near(I,δ)=N^(-2) # ordered (j,k) with
||γ_j−γ_k||_T≤δ (include diagonal and circle seam).

If z_j=z_k then their γ difference mod1 is
a_j−a_k+(γ_(j+L)−γ_(k+L))/Q, so

    Col(z) ≤ C_near(I,Q^(-1)+A).               (CV-7)

Conversely a pair with γ-circle distance≤δ
has z distance in Z/Q bounded by Q(δ+A)+1, by
the same exact identity. If n_t are word counts,
Σ_t n_t n_(t+u) ≤ Σ n_t² by Cauchy–Schwarz.
Therefore

    C_near(I,δ) ≤ min(Q,2ceil(Q(δ+A)+1)+1) Col(z).
                                                        (CV-8)

These are deterministic two-sided finite bridges,
no density of boundary/seam events assumed. For late
native positive f, 0≤a≤ε_j≤1024/N, hence A≤1024/N.
For Q=b^L=N^θ up to radix rounding with 0<θ<1,
Q A→0. In particular eventually Q^(-1)+A≤2/Q
and C_near(I,2/Q) is within a bounded constant
factor of Col(z). Thus a sufficient native estimate
on the *one-dimensional* actual winding trajectory is

    # {(j,k)∈[N,2N)² : ||γ_j−γ_k||_T≤2/b^L}
        ≤ N² b^(−L+o(L)),
    L=⌊θ log_b N⌋, 0<θ<1.                    (CV-9 OPEN)

No elimination of every anomaly required; the permitted
relative collision inflation is b^o(L), and diagonal
cost N fits the scale. By CV-3–6 this bound forces
normality. The same works on relative half-shells
and for an admissible cofinal slowly growing L with
Q A=O(1). The exact necessary-and-sufficient version
is existence of a sufficiently slow cofinal scale
satisfying collision classification CV-4, with the
one-stream near radius above. CV-9 at fixed θ is
not claimed necessary (CV-03 control). Unlike IU's
triangle pair-energy collision criterion, this uses N
winding labels, not N² pair phases, and explicitly
permits subexponential loss. This is a reduction/new
proof target, not an estimate of the true collisions.

## CV-05 — Rational-anchor classes and finite-prime changes

Fix an entire exact forcing word and shift only raw anchor
by rational q (a counterfactual coherent carrier, not a
permission to alter the native origin). Then Ω'_j=Ω_j+b^j q
exactly. Write reduced denominator of q as b-smooth factor
times a factor d coprime to b; after finite transient T,
η_j={b^j q} is periodic with period dividing
P=ord_d(b) (P=1 if d=1). The period can be computed from
the local prime-power periods and CRT; keep q, T and P.

For any I whose starts j≥T, use the exact integer deck
at the end j+L. Floor addition gives

    z'_(j,L)=[z_(j,L)+floor(Q η_j)+κ_(j,L)]_Q,
    κ_(j,L)∈{0,1}.

Each z value therefore splits into at most 2P outputs and
vice versa (partition by j mod P and the carry). The general
joint-count inequality proves

    (2P)^(-1) Λ_(N,L) ≤ Λ'_(N,L) ≤ 2P Λ_(N,L).
                                                        (CV-10)

This is an exact uniform finite collision-energy transport
bound for identical forcing, all N,L after the transient.
For fixed rational q, log amplification changes at most
log(2P), independent of block length. Therefore the
normality class of CV-4 is invariant under every fixed
rational anchor shift. This strengthens/expresses the
already known XB rational invariance in deck-word
collision language rather than asserting new classical
normality invariance. It does not change or erase actual
odd primes: for p not dividing q's denominator the
added b^j q is p-integral, so those exact primary
marks are unchanged. On the finite altered prime support
the marks shift coherently with the same q.

For window-dependent q_N the same inequality suffices
only if the entire window is past its dyadic transient
and log(2P_N)=o(L_N). A growing odd period or not-yet-cleared
dyadic transient invalidates this guarantee. This diagnoses
why CS/XB's shell-dependent near-lock seeds refute a
seed-uniform finite argument, not a fixed rational-seed
asymptotic class.

More generally two vanishing forced carriers whose shadows
differ by a rational have the same normality status.
This follows from CV-01 and the classical rational-translation
fact (also from the block collision argument applied to the
unforced shadows and constant carry cost both sides).
If f is changed at finitely many indices by rational amounts
and the rational initial anchor retained or rationally
shifted, the change in α is rational by its exact weighted
sum. Thus finite rational source modifications lie in the
same normality class; literal source equality is still
a different condition. For an infinite perturbation
δf_j=b v_j−v_(j+1) with v_j→0 and v_0 rational,
the weighted sum telescopes to v_0, yielding the same
class for rational anchor shift. Without rational total
shift (or another justified normality-preserving
transformation), local smallness alone is insufficient.
All rational translations and finite modifications here
are comparison controls, never changes to authenticated
odd CRT phases in the actual selected trajectory.

A useful classification interpretation: for the exact
native f word, among rational winding anchors normality
is an ALL-OR-NONE property. It does not show which side
the authentic rational anchor occupies. The canonical
zero-origin BBP source is fixed; it is not an arbitrary
free seed to be fitted.

## CV-06 — Exact prime-resolved winding lag separation, including macroscopic lags

DG-03 supplies a stronger native check than "high
conductor": for cuts J≤J'=J+r, protect the disjoint
sets of primes p>5

    P1: p≡1 mod4, 2(J'+1)<p≤8J;
    P3: p≡3 mod4, (8J'+6)/3<p≤4J.

At p in P1 only the literal denominator p is hit before
cut J; in P3 only 2p is hit. No other denominator
among the later four signed lanes through J'+1
contains p. The exact marked source residue at both
upper references is

    ρ_p = w_p a_p^(-1) b^(-n_p) mod p ≠0,

where w_p is its actual signed pole coefficient and
a_p=1 or2 is the multiplier of p. In particular p B_J
and p B_J' are congruent to ρ_p modulo p, and
B_J'−B_J is p-integral. We reproduce the pole hits
independently in the finite receipt (not a PNT proof).
This is DG's packet, not a new prime theorem.

For chronological j<j', t=j'−j, actual scalar windings
Ω_j=(b−1)m b^j B_J and Ω_j' likewise, their
fractional lag difference has exact p-primary component

    [ (b−1)m b^j(b^t−1) ρ_p ]_p / p.          (CV-11)

The co-transported defect Ω_j'−b^t Ω_j instead is
p-integral for EVERY protected p: their old residue
has canceled under transport. The signed Gamma edge
integral is the retained complement. No odd phase is
varied: both statements concern the actual same source.

For the protected squarefree product Ptot, all lost
factors divide |(b−1)m(b^t−1)|; the surviving
product divides the exact reduced denominator of
γ_j'−γ_j. This finite certificate is unconditional.
For fixed lag t, all packet primes eventually survive,
a stronger exponent than DG's triangle phase denominator
loss because b^j is a unit at every odd p and the
multiplier has only t, not j−i, in its growth.

More importantly on a *macroscopic* relative shell
j,j'∈[N,N+floor(N/2)), t≤N/2, J=j−O(log j) and
r=J'−J≤t (e in {0,1}). Use P1 alone. The classical
fixed-modulus PNT-AP invoked in DG-03 gives uniformly
for these compact relative intervals

    log Π_(p∈P1) p = 3J−r+o(N),
    log surviving product ≥ 3J−r−t log b−O_k(1)+o(N)
                           ≥ (5/2−(log b)/2−o(1))N.

At b=16 the positive constant exceeds 1.11.
The P3 marks remain in the exact finite bound; not
needed for this lower bound. Status of the asymptotic
conductor claim inherits the cited classical PNT-AP
(DG's source, not a numerical fit). The finite result
does not need prime asymptotics. Thus actual native
winding fractional phases in a late half-shell are
distinct exact rationals, with exponentially large
odd conductor of EVERY pair difference. This extends
DG's fixed/o(cut)-lag triangle packet on a simpler
one-stream object. It still gives no upper bound on
how many of these differences are small at scale
N^(−θ). A lower bound on order is not a lower
bound on attainable circle separation. Even exponential
conductor can support phase 1/P arbitrarily close to 0.

The AP aperture solves observation. CV-06 now protects
odd-primary distinctions on all relative-shell pairs.
CV-9 asks PREVALENCE of near-collisions in the identity
embedding, not distinctness or conditional algebraic
trace. No derivation of that estimate is claimed.

## CV-07 — Hostile classification: all old place marks are not full grammar

A particularly sharp obstruction, useful for testing
proposals weakened to "the prime marks are all right":

**Coprime extra-denominator approximation lemma.**
Given a rational odd-denominator Ω=W+γ and prescribed
finite binary precision 2^A, let M=den(γ).
Let K be any finite odd denominator list to protect,
including M. Choose odd Q coprime to their LCM,
arbitrarily large (powers of 2 lcm(K)+1 suffice).
For desired real target v and tolerance η>0, consider

    Ω'=γ+u/Q,  u≡W Q mod 2^A.

Then Ω'−Ω has no genuine p-primary component for every
p dividing M (difference denominator divides Q),
and is zero mod 2^A. Values of Ω' with this congruence
form an arithmetic grid of mesh 2^A/Q. Choose Q large
enough and the corresponding u to approximate v from
below within η. No actual primary of Ω is rephased.
Extra denominator support, however, is introduced
and may be arbitrary. This is not a literal source
extension. If NO new denominator is permitted and all
actual primary components are fixed, the fractional
phase is fixed by CRT: the complement cannot be used
as an arbitrary gauge.

**Coherent wrong-source locked carrier.** At sufficiently
late native j, true residual ε_j=Ω_j−b^j α lies
in (0,1) and tends to 0, and obeys the SAME native
affine f. It is irrational when α is irrational.
Partition the authentic future into maximal finite
plateau runs (cut J constant); all runs finite since
D_j→∞. For each run root a prescribe any finite
binary precisions at its rows. Choose root precision
at least the maximum requested across that run.
Use the lemma to choose rational Ω'_a arbitrarily
close to ε_a, and enforce Ω'_(a+r)=b^r Ω'_a through
that entire run. This retains actual old odd-primary
marks (multiplication by b is an odd automorphism),
and all stipulated finite binary precisions throughout
the run; the untouched native Ω likewise multiplies
by b there. Protect also the odd denominator lists
of the rows adjacent to the run at BOTH ends.
This ensures that the extra denominator complement is
coprime to the actual genuine force denominators on
run boundaries (they divide the LCM of adjacent raw
denominators). Arbitrary per-run Q is allowed ONLY
in this hostile comparison, not as an admitted source.

Choose each approximation error so small that at all
its rows 0<Ω'_j<1 and Ω'_j→0, and such that at
each adjacent strict cut |b(Ω'_j−ε_j)−(Ω'_(j+1)−ε_(j+1))|
is less than the positive f_j times any chosen positive
relative tolerance (e.g. <f_j/2) and an arbitrary
prescribed absolute tolerance. This is possible because
each finite run has finitely many rows and only
two positive strict-cut boundary forces. Set

    f'_j=b Ω'_j−Ω'_(j+1).

Then f'=0 on precisely the same plateau edges, is
positive on strict cuts, f'→0, and can approximate the
genuine real f to arbitrarily prescribed positive
precision. Its genuine current force p-primary
marks also agree: f'_j−f_j has denominators coprime
to all actual primes of f_j and the chosen finite
binary congruences are preserved at the minimum
adjacent precision. In particular native valuation
v2(f_j)=4P_j at strict cuts can be preserved by
requesting sufficiently many bits. Yet W'_j=0,
w'_j=0 for all sufficiently late j, its shadow is
zero, and Λ'=b^L. It is locked, not normal.

This is NOT a counterexample to an implication using
the **complete authentic signed Γ force** and
zero-origin BBP grammar. It has rational raw states
and rational force, but changes exact force by adding
extra odd denominators and does not authenticate the
literal origin. It shows concretely:
- preserving every genuine current odd coordinate,
  any prescribed finite binary aperture, exact plateau
  word, positive signed total scale and arbitrarily
  accurate real Γ forces is not enough if an extra
  denominator complement is allowed;
- no near numerical match, high conductor or correct
  finite-primary marks alone can justify the selected
  cancellation. Exact source-support completeness
  and coherently missing prime history are load-bearing.
The infinite construction is proof by choices of
rational approximants in explicit grids; no online
finite probe proves its infinite existence. The exact
finite control uses the common certified source lower
bound to approximate ε, preserves all actual row and
force prime marks, 96/127 dyadic bits, real force
within 17·2^-80, and zero raw deck/winding on late
windows, including actual plateaus in tests. Early
rows where residual may exceed 1 are explicitly not
claimed locked by this construction. No authentic
source data or prime phases are edited.

## CV-08 — Verdict and next falsifier

Classification has now been reduced to the **signed
winding collision-entropy class** CV-4 and its native
one-stream realization CV-9. This is exact for the
marked arithmetic observer and pays any late one-sided
seam carry without a density hypothesis. Full source
marks plus exact prime lag separation identify distinct
arithmetic alternatives, but the missing asymptotic
inequality is precisely the selected near-collision
PREVALENCE.

The decisive lamp is to bound the *actual* count in
CV-9 (a sufficient fixed-scale target) or show CV-4 on
some cofinal slow aperture via literal prime-birth and
signed Γ histories, with all long-lag, seam, plateau,
integer-deck and common future carries retained. A
proof can discard rare pairs with a rigorously counted
o(b^(−L+o(L))) budget; it cannot replace the actual
zero-origin orbit by Galois conjugacies, protected
denominator multiplicity, or the extra-denominator
comparison. Selected near-collision density remains
unproved. Complete source authentication alone can
identify the unique selected point without proving
typicality.

Carry ledger: raw Ω,W,γ,w and ordered word; all
four pole signs, signed Γ f and cumulative a; actual
cuts and plateau word; certified common α interval and
boundary c (unknown c handled by CV-3, not set to 0);
both CRT limbs, exact protected primary residues and
lost/survived factors, unselected raw winding from AP;
coherent fixed rational anchor controls vs window-dependent
seeds; no extra prime complement admitted to the actual
source. Out-of-model information stays outside claims.
No π normality, RH, Collatz or physical EHHS promotion.
