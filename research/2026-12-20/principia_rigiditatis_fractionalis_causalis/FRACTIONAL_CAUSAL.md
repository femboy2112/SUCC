# Native fractional causal rigidity — fold the rank-one history

## 1. What originates in N and what is observed (FCR-01)

Use the actual positive-sign BBP source and zero seeds from TZ-01.
In the selected/contrast axes, write
s_n=∫ t^(8n) S(t)dt, d_n=∫ t^(8n) D(t)dt,
α=s_0=π/16, β=d_0; U_n=16^n α−s_n,
V_n=16^n β−d_n. Retain both original signed lanes, their
unwrapped rational histories, winding differences, boundary
correction, cross-lane carries and marks (TZ equations (1),(2)).
Nothing below substitutes an independently generated digit
process or conditions on a fictitious jointly uniform pair.

A map from the *additive monoid* N to an arbitrary group is
necessarily n↦g^n (induction); its image is commutative. Thus
pure rank-one iteration cannot by itself produce a nontrivial
commutator. The extra structure is in a marked path of legal
increments, together with the operations of splitting and sewing
intervals of N. For any such ordered increments q_n∈G set
Q_0=1, Q_(n+1)=Q_n q_n and Q_[a,b)=Q_a^{-1}Q_b.
Then Q_[a,b) Q_[b,c)=Q_[a,c), and the two different interval
decompositions at every cut compose to the same group action.
An arbitrary group label does not prove native causal realization;
here the labels are the actual declared arithmetic phase readings.

For fixed nonzero integer h define z_n=e(hU_n), e(v)=exp(2πiv).
This is a typed projection of the marked arithmetic history,
not replacement of that history. Its two real coordinates
(Re z_n, Im z_n) have a declared phase orientation, different
from the sum/contrast source-force axes of TRI-05. The horizontal
complex coordinate in this paper is not the original pair U,V.
The unwrapped and signed original records must stay alongside
the phase path; a group signature cannot reconstruct them by itself.

Start a finite shell [N,2N) and reindex by n=0,...,N−1; extend
z by zero outside. For integer L≥1 let

    B_L(n) = (1/L) Σ_(j=0)^(L−1) z_(n+j),
    A_L(n) = (1/(2 L²)) Σ_(0≤i<j<L) Im(conj(z_(n+i)) z_(n+j)).

These are exactly the coordinates of the chronological
Heisenberg product followed by δ_(1/L), from TRI-04/CT-02.
We use all overlapping integer starts, including zero-padded
boundary windows, for temporal spectra; a disjoint dyadic tree
gives an equivalent auditable reversible interval encoding.

## 2. Lossless weighted folding (FCR-02)

Put G_L(n)=(B_L(n),A_L(n)) in complex horizontal notation,
and write b=B_L(n), c=B_L(n+L), a=A_L(n), a'=A_L(n+L).
Define p=(b+c)/2 and signed horizontal detail d=(b−c)/2.
For ω(b,c)=Im(conj b c), the weighted sewing law is

    G_(2L)(n) = δ_(1/2)(G_L(n) G_L(n+L)),
    B_(2L)=p,
    A_(2L)=(a+a')/4 + ω(b,c)/8
           =(a+a')/4 − ω(p,d)/4.

Both identities follow from exact chronological group composition
and weights (1,1,2). Keep the central detail e=(a−a')/2 in
addition to d. Reconstruction from (p,A_(2L),d,e) is exact:
b=p+d, c=p−d, a+a'=4 A_(2L)−ω(b,c)/2, and
a=(a+a')/2+e, a'=(a+a')/2−e.
This proves bijective lifting of the two group summaries
onto parent+details over R, and recursively for a dyadic word.
The raw leaf marks/carry records are retained separately;
dropping details or marks is not legal lossless compression.
Non-dyadic words can be padded with explicit mask, or split
into marked intervals; padding is not an observed source event.

The complex cross information is also explicit:
Re(b conj c)=|p|²−|d|² and Im(b conj c)=−ω(b,c).
Thus the energy transferred down a fold and the signed
interaction stored in the center come from the same pair,
not independent added observations. A constant-phase path
has zero local detail and zero central area even when its
temporal zero atom is one.

Write normalized squared ℓ² norm over all integer starts
as ||f||_N²=N^−1 Σ_n |f(n)|², and define
D_L=||B_L||_N² and E_L=||d_L||_N².
Translations are isometric on this zero-padded domain.
The parallelogram identity gives

    D_L−D_(2L)=E_L≥0,    D_1=1.

(This also holds for arbitrary complex support-N inputs with
D_1 their normalized squared norm.) No stationarity or ensemble
randomness is assumed. For each finite N,
D_L≤(N+L−1)N/L²→0 by |Σ z|≤N, so telescoping gives

    Σ_(j≥0) E_(2^j) = 1,
    Σ_(j≥m) E_(2^j) = D_(2^m).                     (A)

The dyadic energy distribution is a probability measure on
the folding scale j. This is the key rank-one origami law:
once the original history and phase projection are specified,
all coarser details arise recursively by splitting N intervals.
No extra independent numerical degrees of freedom are created.

## 3. The atom is escape of folding-scale energy (FCR-03)

Let μ_N(dt)=N^−1|Σ_(n=0)^(N−1) z_n e(−nt)|²dt,
as in LL-01b, on R/Z. By Fourier orthogonality
D_L=∫ K_L dμ_N with K_L=|L^−1 Σ_(r<L)e(rt)|².
In particular E_L=∫ K_L(t) sin²(π L t)dμ_N(t):
the difference filter multiplies the block average by
(1−e(Lt))/2. At each finite N this is an ordinary density.

For any weak cluster μ along N_i→∞, fixed-scale K_L and
the difference kernel are continuous. Pass to this subsequence
FIRST at fixed j, then send m→∞. Since 0≤K_L≤1 and along
dyadic L it tends to the indicator of {0}, dominated convergence
and telescoping give

    μ({0}) = lim_(m→∞) lim_i Σ_(j≥m) E_(2^j)(N_i)
           = 1 − Σ_(j≥0) lim_i E_(2^j)(N_i).          (B)

All clusters have no zero atom iff the finite folding-scale
probability measures are asymptotically tight:
lim_(m→∞) limsup_(N→∞) Σ_(j≥m) E_(2^j)(N)=0.
Proof: failure of tightness supplies increasing scales m_i,
N_i→∞ with a uniform tail mass lower bound; for each fixed
m eventual m_i≥m and a weakly convergent subsequence imply
D_(2^m)≥that bound in the cluster. The converse is immediate.
Thus the missing zero atom is precisely failure of energy
to stabilize at finite causal folds. The order of the two limits
cannot be exchanged: at a fixed finite N the tail always
vanishes. This is an equivalent fixed-h formulation, not
cancellation proved.

Central area alone cannot detect this escape. Put
a_L=N^−1 Σ_n |A_L(n)|. From §2 and Cauchy–Schwarz,

    a_(2L) ≤ a_L/2 + (1/4) sqrt(D_(2L) E_L).

At fixed dyadic scales along a cluster, E_L converges and
its limiting values are summable (B), hence tend to zero
whether or not an atom exists. Iterating the inequality and
using a_1=0 gives lim_m limsup_i a_(2^m)(N_i)=0.
Both constant phases and canceling phases can therefore have
vanishing normalized central area. The central detail records
oriented interaction, not an independent positive certificate
of fixed-h cancellation. It must be retained together with
horizontal energy, not substituted for it.

## 4. A temporal fractional potential of the fold (FCR-04)

For 0<γ<1/2 define the finite-shell signed fold moment

    M_(N,γ)(z) = Σ_(j≥0) 2^(2γ j) E_(2^j)(z).

The corresponding square root is a norm on the finite support
signals, since it is the ℓ² direct sum of linear fold operators
and (A) has no kernel. It is NOT the source fractional
order ρ acting on the positive moment density of CT-05.

For 0<||t||≤1/2, the Fourier weight
F_γ(t)=Σ_(j≥0) (2^j)^(2γ) K_(2^j)(t) sin²(π 2^j t)
satisfies

    c_γ ||t||^(−2γ) ≤ F_γ(t) ≤ C_γ ||t||^(−2γ).

For the upper bound split into dyadic L≤1/||t|| and larger L.
For the former use K≤1, sin²≤π²L²||t||²; for the latter
K≤1/(4L²||t||²), sin²≤1. Sum geometric series; γ<1 suffices.
For the lower bound choose dyadic L with L||t||∈[1/4,1/2]
(including L=1 at the boundary). Then sin²≥1/2, while
K_L=(sin πLt/(L sin πt))² ≥ 2/π², hence the single summand
is at least a positive constant times ||t||^(−2γ).
The value F_γ(0)=0 is critical: the comparable singular function
is only asserted OFF zero. Integrate via Tonelli at finite N:
μ_N has a density so the isolated point has zero mass. A cluster
with atom at zero cannot be substituted into that identity
as if convergence were uniform. For γ<1/2 the singular
weight is locally integrable; every finite shell has finite M.

Thus M is comparable to the authentic temporal negative
fractional-frequency energy ∫ ||t||^(−2γ)dμ_N off zero.
If M≤C_h uniformly in N, (A) yields
D_L≤C_h L^(−2γ) for dyadic L. By LL-01b,
|W_N^*(h)|²≤(1+(L−1)/N)D_L. Choose dyadic N/2<L≤N:
one obtains |W_N^*(h)|=O_h(N^(−γ)).
More generally M=o(N^(2γ)) suffices for shell bias decay,
but not for uniform no-atom tightness; bounded M gives both.
For an explicit distinction, take shells with alternating blocks
of +1 and −1 of integer length b_N→∞, b_N=o(N), with exact
complete block pairs (choose N a multiple of 2b_N). Shell mean
is zero; for each fixed lag the fraction crossing a sign seam
is O(lag/b_N), so all fixed correlations tend to one and
μ_N→δ_0. Every interval sum of the zero-padded word is ≤2b_N,
hence D_L≤min(1,4b_N²(N+L)/(NL²)); the bound D≤1 follows
from Jensen/translation isometry. Since E≤D, splitting the
weighted moment at dyadic b_N gives M=O_γ(b_N^(2γ)) =
o(N^(2γ)) for γ<1/2. Thus subcritical rate of M alone does not
exclude the atom; tightness really is a stronger fixed-h goal.
This is a sufficient quantitative regularity target, stronger
than absence of a zero atom, not alleged equivalent to it.

**Terminal aperture:** bounding only a finite number of
details, or taking N→∞ before the weighted scale sum, can
miss all the energy of a constant path. For L≥N one has the
exact law

    D_L = A/L + B/L², A=|Σ z|²/N,
    B=(Σ_(k=1)^(N−1)(|prefix_k|²+|suffix_k|²)
                −(N−1)|Σ z|²)/N.

Count L−N+1 windows containing the complete shell and the
prefix/suffix overlaps. Therefore E_L=A/(2L)+3B/(4L²).
For L≥2N, B≥−(N−1)A gives E_L≥A/(8L).
At a dyadic 2N≤L<4N this bounds below a constant multiple
of the actual shell bias squared. All those boundary details
must be included. The exact infinite weighted tail from a
dyadic L≥N, with q=2^(2γ), is

    L^(2γ)[ A/(2L)/(1−q/2) + 3B/(4L²)/(1−q/4) ].

It converges because q<2. Thus the full moment can be evaluated
from a finite dyadic computation and an exact terminal formula.
No infinite computational elapsed time is claimed.

## 5. Signed predictable carry folding, with boundary (FCR-05)

For every dyadic L, sample starts uniformly among the
M=N+2L−1 integer starts whose length-2L window meets the shell.
Use the complete mask m_j indicating whether the jth time
is in the shell; take k≥1 digits of the PURE clock at all
active positions (TZ-01). Retain the actual future digits
needed even beyond the shell. At inactive positions assign
Z_j=0; missing digits may be explicit placeholders with mask.
Let Z_j=m_j e(h × k-digit truncation), j=0,...,2L−1.
Condition on the whole mask and the digit suffix beginning at
j+1 through a window of length ≥2L+k−1, as in TZ-02; call
this sigma-field F_(j+1). Define P_j=E[Z_j|F_(j+1)],
ξ_j=Z_j−P_j. ξ_l is F_(j+1)-measurable for l>j because
the mask and suffix include it. Thus distinct ξ are orthogonal,
and E|ξ_j|²=E m_j−E|P_j|². This retains the phase of the
conditional leading-digit root, not only its modulus.

Choose signed weights a_j=+1/(2L) in the first L positions
and −1/(2L) in the last L. With the finite empirical measure,

    E_L^(k)=(M/N) E|Σ a_j Z_j|²,
    P_L^(k)=(M/N) E|Σ a_j P_j|²,
    I_L^(k)=(M/N) Σ a_j² E|ξ_j|² ≤ 1/(2L).

The last bound counts N active starts per position j, so
(M/N) E m_j=1 EXACTLY. This is why the boundary multiplier
cannot be omitted when 2L is comparable with, or exceeds, N.
Orthogonality gives I_L=(M/N) E|Σ a_j ξ_j|², and hence

    |sqrt(E_L^(k))−sqrt(P_L^(k))| ≤ sqrt(I_L^(k)).

For 0<γ<1/2 the entire weighted innovation budget is bounded:

    Σ_(j≥0) 2^(2γj) I_(2^j) ≤ 1/[2(1−2^(2γ−1))].

Apply reverse triangle inequality in the direct sum of all
the scale Hilbert spaces (no claim of cross-scale independence).
Writing P_(N,γ)^(k)=Σ_(j≥0)2^(2γj)P_(2^j)^(k),

    |sqrt(M_(N,γ)(z^(k)))−sqrt(P_(N,γ)^(k))|
        ≤ [2(1−2^(2γ−1))]^(−1/2).                   (C)

This is a global signed carry inequality, not an entropy bound.
Full conditional predictability need not inflate P when signed
drift cancels. At L≥N the boundary mask identifies each
nonempty start uniquely, hence P_L=E_L: exact terminal
formula from §4 closes the finite weighted sum without
pretending the known mask is independent.

The UNWEIGHTED tail version of (C), restricted to j≥m, has
innovation norm ≤2^(−m/2). By (A) and the linear fold
isometry, the full unweighted scale norm difference between
z (actual) and z^(k) (pure truncated) is ≤ their normalized
ℓ² distance ≤2π|h|(s_N+16^(−k)), which tends to zero if
k=k_N→∞. Therefore (B) is equivalent to asymptotic tightness
of the **signed predictable fold masses** P_(2^j)^(k_N)
(unweighted), including all boundary masks. No need for
maximal entropy, or individual conditional probabilities
near 1/16. For a power-rate target, the weighted perturbation
bound below shows k_N≥(γ+epsilon) log_16 N suffices.
Bounded P_(N,γ)^(k_N) would then imply the actual fixed-h
power-rate bound of §4. This is a concrete, calibrated
quantity to estimate on the real source, but still OPEN.
The aperture limitation of TZ-04 persists: a long suffix can
identify the start at finite sample, giving large individual
predictability. The mask and extra lanes are retained for
provenance; do not mistake a more informative prediction
projection for a proof of signed coherence.

## 6. Relative fractional source → temporal potential (FCR-06)

First a general transport lemma. If an error sequence a has
support of at most m≥1 positions (not necessarily contiguous)
and normalized energy ||a||_N², then

    sqrt(M_(N,γ)(a)) ≤ C_γ m^γ ||a||_N,
    sqrt(M_(N,γ)(a)) ≤ C'_γ ||a||_1 / sqrt(N).

The second follows by bounding its Fourier polynomial by
||a||_1 and integrating ||t||^(−2γ). For the first split
the Fourier integral at ||t||=1/m; inside use
|Σ a_n e(−nt)|²≤m Σ|a_n|² and integrate the singular
power; outside use Parseval with weight ≤m^(2γ).
For support m=1 the integral bound applies directly.
These inequalities also show M^(1/2) is Lipschitz under
phase perturbations in a controlled aperture.

The actual source tail s_n=O(n^−2) (contrast d_n=O(n^−1)).
Thus the pure-clock phase e(h16^nα) and actual z on the shell
have M^(1/2) difference O_h,γ(N^(γ−2)) (contrast O(N^(γ−1)));
the earlier LL/TZ phase removal holds even in this stronger
temporal fractional norm. The k-digit truncation error is
O_h,γ(N^γ16^(−k_N)). This proves the weighted assertion in §5.

Now compare two **specified** source kernels with signed
difference Δw_+(u) under CT-05's actual transport u=−8log t.
Write Δα=α'−α for their actual boundary seeds (or a separately
marked anchor if working with a nonzero initial state).
Let

    C_a=∫ u^(−a) |Δw_+(u)|du, a>0.

By CT-09, for the normalized fixed-depth positive radial
compiler any a<3 for sum, a<2 for contrast is allowed:
one additional integration order over the absolute source
itself. LL-04 endpoint match to L−1 instead gives Δw=O(u^(p−1+L))
and admissible a<p+L (p=2 sum/p=1 contrast).
Subtract PRE-INTEGRATION; no divergent absolute terms are used.
The exact relative tail obeys

    |Δs_n| ≤ (a/(e n))^a C_a, n>0,

because sup_(u>0) u^a e^(−nu)=(a/(en))^a.
For signed defects use total variation, not just the value of
a canceling integral. Exact zero-seed lifts satisfy

    ΔU_n = 16^n Δα − Δs_n.

For two such phase paths z,z', split the phase distance using
|e(v)−e(w)|≤min(2,2π|v−w|). All indices remain included.
The relative tail component contributes at most
C_(a,h,γ) N^(γ−a) C_a to the fractional norm, by the
support-N estimate above. With identical anchor it controls
the entire transport; if the defect is positive and the
literal zero seed is kept, identical anchors are impossible
unless the difference vanishes. Thus a small fractional
tail is not permission to change the seed or hide that choice.

For the expanding seed component set
Q=|h Δα|16^(2N), and
m=min(N, max(0, ceil(log_16^+ Q))) with log^+0=0.
On the first N−m shell points, the geometric growth bound
has ℓ¹ norm ≤ C when Q>1,m<N, and ≤ C Q for Q≤1.
On the last m points the seed-phase perturbation is bounded
by 2 on support m, regardless of the unwrapped error.
More formally split z'−z using the exact factorization
z'/z=e(h16^nΔα)e(−hΔs_n); each of the two summands has the
claimed support/envelope (unit phase factors do not affect
these support bounds). Applying the two transport estimates
gives the explicit bound

    |sqrt(M(z'))−sqrt(M(z))|
      ≤ C_(a,h,γ) [ N^(γ−a) C_a
                   +(min(1,Q)+m^(γ+1/2))/sqrt(N) ].     (D)

If m=N the first part is empty. This treats the late mismatch
as a retained error term, not a discarded time interval.
In particular even if supremum phase error fails to vanish,
M^(1/2) is transported if N^(γ−a) C_a→0 and
m=o(N^(1/(1+2γ))). The same statements hold for contrast
with its own tail and anchor. For each fixed h these are
sufficient aperture conditions, not uniform growing-h claims.

For the inherited normalized compiler M (depth, not the fold
moment), 0<Δα≤α ρ_M/(1−ρ_M) with
ρ_M=(M+2)/2^(M+1). Its relative weight is bounded by a
constant times (1−t) uniformly in M≥1 by CT-09's derivative
bound 2λ_M, λ_M=M(M+1)/[2^(M+1)(1−ρ_M)] bounded. Hence
C_a is uniformly bounded for any fixed a<3 (sum) or a<2
(contrast). Choose a>γ. Any compiler-depth schedule
M_N≥8N−o(N^(1/(1+2γ))) (integer, positive eventually) gives
the stated m=o(N^(1/(1+2γ))) for the shell [N,2N).
To justify when depth far above 8N use eventual monotonicity
of M 2^(−M) instead of bounding log M blindly.
This is a quantitative legal fractional temporal transport
aperture for growing compilers, substantially weaker than
requiring uniform phase shadowing of all 2N points.
**It does not provide a bounded M for those growing rational
compilers.** Proving that or bounding their signed predictable
fold potential is a separate source/arithmetic theorem.

A rigid anchor boundary: for two such fixed source kernels with
tails tending to zero, pointwise phase agreement at a fixed h
(e(h(U'_n−U_n))→1) holds iff hΔα∈Z[1/16].
Indeed if ||16^n hΔα||→0, choose representatives in (−δ,δ)
with δ<1/17 eventually. They satisfy b_(n+1)=16 b_n exactly
(no nonzero integer difference has magnitude <17δ).
Remaining in the bounded interval for all subsequent n forces
b_n=0. The converse is immediate. This concerns pointwise
phase agreement, not equality of Weyl averages, and cannot
replace the genuine fixed-character estimate.

## 7. Hostile all-jet and finite-order causal mimics (FCR-07)

LL-04 gives dyadic-seed rational polynomial competitors with
arbitrary prescribed finite endpoint matching order. For each
fixed L their relative transform difference is finite on
orders −p−L<ρ, and can be arbitrarily small (LL-04 uniform
monotone error bound). Hence extending the relative calculus
one or any prescribed finite number of orders, or giving all
time-ray asymptotics to fixed finite order, cannot alone imply
zero atom. Their phase tends to one and their finite-time
folding-scale mass escapes to infinity in the limit. The
pole residues that precede the first changed jet are identical.
Each finite L is chosen separately, not a single analytic
source matching every jet.

A stronger smooth-source obstruction, with precise boundary
on the retained measurements: write w=1−t or use t∈(0,1).
Consider perturbation H'(t)=H(t)(1+ε f(t)), arbitrary
f∈C_c^∞((0,1)) real. Both lanes use the same multiplier.
Let ℓ_i(f) be any finite list of linear constraints representing:
- both true signed forcing lanes at all prescribed integer times
  1,...,T (exact rational target values);
- any finite list of admissible signed fractional moment reports
  of either lane, including forcing reports, at declared times
  and orders ρ≠0; relative transforms beyond the raw domain
  may also be fixed to zero for the compactly supported defect,
  since the defect is integrable there;
- optionally other linear reports, provided the selected seed
  functional ℓ_0(f)=∫S(t) f(t)dt is NOT in their linear span.

For the first two types this nonspan condition is automatic.
To prove it, assume a relation and use arbitrary smooth compact
test functions; divide by positive H and change variables
u=−8log t. Each coefficient function is a finite sum of
terms u^ρ e^(−b u) (times common constant/Jacobian if used),
since S/H and D/H are polynomials in t, and the moment factor
and (16−t^8) are also finite exponential sums. A finite family
of distinct pairs (b,ρ) is linearly independent: order by
smallest b, then largest real ρ, divide by that dominant
term at u→∞, and remove terms inductively. Therefore the
nonzero-order contributions cannot produce the order-zero
seed polynomial. The remaining finite order-zero forcing
polynomials in w have distinct degrees 8j+1 and 8j+3
(LL-05); the seed polynomial w has degree 1. They cannot
span it. Multiplying by a common nonzero Jacobian does not
change independence. This argument covers real signed orders,
not arbitrary nonlinear derived readings. If a measurement list
contains the exact seed or combines others to recover it,
nonspan fails and the construction is not asserted.

Linear algebra on C_c^∞ now supplies f with all ℓ_i(f)=0
and ℓ_0(f)≠0: otherwise the seed functional factors through
the finite-dimensional vector of constraints and belongs to
their span. Perturbation amplitude can be chosen arbitrarily
small with positivity 1+ε f>0, while α'=α+εℓ_0(f) is exactly
a dyadic rational (dense in R). Keep the literal zero seeds.
The selected and contrast actual forcing and rational unwrapped
states coincide exactly through T; the finitely many listed
fractional measurements are exact, not numerical matches.
Other later forcing need not be rational, because this is a
smooth-source, NOT rational-polynomial, adversary.

Moreover the two weights are IDENTICAL near both endpoints;
every endpoint jet, every residue of the meromorphic fractional
transform in CT-06, and every algebraic-order time-ray
asymptotic agrees. The relative Mellin/order transform is
entire (compact u support away from 0 and infinity).
For every fixed real a, C_a is finite and O(|ε|); each
relative moment at large n decays exponentially, with a rate
controlled by the support distance from u=0. Angle field
pointwise is identical. Positivity preserves global orientation
and fractional cone within each source; monotone outward
resize is not claimed (matching positive force integrals
would contradict a nonnegative nonzero relative perturbation).

Yet the selected seed is dyadic, so
e(h U'_n)=e(−h s'_n)→1 for every fixed integer h. Every
associated temporal spectrum converges to δ_0 (all fixed
lag coefficients tend to 1). Thus even exact finite forcing,
finite nonzero-order reports, complete endpoint jet and pole
data and arbitrary small relative action on those apertures
do not imply atom exclusion for the smooth source family.
The pole data leave an entire analytic remainder that can
move the anchor. Analytic kernel classes are different: equality
of the full analytic germ fixes an analytic function on its
connected real domain; this smooth counterexample is not analytic.
Also a full fractional transform on an open interval identifies
the measure (CT-08); this finite-fiber construction cannot
survive that exact infinite information. The authenticated
actual BBP kernel is not being replaced.

## 8. Unconditional averaged logarithmic temporal regularity (FCR-08)

There is one new positive signed-spectral estimate available from
the actual refractory source, albeit on a *frequency average*.
For fixed shell and character h define the logarithmic fold moment

    T_(N,h) = Σ_(j≥0) (j+1) E_(2^j)(N,h)
            = Σ_(j≥0) D_(2^j)(N,h).

This follows by positive tail summation in (A). Its Fourier
kernel is Σ K_(2^j), comparable off zero to 1+log(1/||t||):
small dyadic L below c/||t|| contribute a uniformly positive
constant each (sin bounds); the upper bound uses K≤1 up to
1/||t|| and a geometric tail. At every finite shell the kernel
is integrable and the point at zero is null for μ_N, but its
value at zero is infinite. This gives a weaker quantitative
tightness certificate than a fixed fractional power. For each
fixed h, bounded T implies D_(2^m)≤T/(m+1) and no atom.
There is no claim here of such a bound at fixed h.

Write d=m−n>0 for a temporal displacement, and let

    g_d=Σ_(dyadic L>d)(L−d)/L²,   g_0=2.

The series is explicit: for the first dyadic L0>d,
g_d=2/L0−4d/(3L0²)≤2/d. The phase Fourier identity gives

    T_(N,h)=2+(2/N) Σ_(n<m on shell) g_(m−n)
                               Re e(h(U_m−U_n)).

The same formula holds for the authentic contrast lift V.
Apply the signed real Dirichlet average over positive integer
characters 1≤h≤H_f (H_f is a frequency count, not the kernel):
the absolute modulus of each average is ≤min(1,1/(2H_f||ΔU||)).
From LL-02, with P=16N+10, near recurrence thresholds at
displacement d are d/P³ selected, d/(4P²) contrast, and the
count of near starts is at most 1+(N-d-1)/(J+1),
J=floor(log_16(N^p)), p=2 sum, p=1 contrast.
Bound each near-pair term by 1; other pairs by min(1,A/d)
with A=P³/(2H_f) sum or A=2P²/H_f contrast. Therefore

    (1/H_f) Σ_(h≤H_f) T_(N,h)
    ≤ 2 + 4(1/N+1/(J+1)) Σ_(d=1)^(N−1) 1/d
          + 4 Σ_(d=1)^(N−1) min(1,A/d)/d.              (E)

In particular the last sum is ≤2A, by the integral bound for
Σ1/d², and the harmonic sum ≤1+log N.
For selected H_f≥P³, or contrast H_f≥4P², (E) is uniformly
O(1) as N grows. This is an absolute **unweighted**
frequency-average bound on a logarithmic temporal potential
that sees every coarse fold, not just a final phase mean.
Markov and monotonicity yield for all integer m≥0

    (1/H_f) Σ_(h≤H_f) D_(2^m)(N,h) ≤ C/(m+1),

and the fraction of these h with D_(2^m)>η is ≤C/(η(m+1)).
Thus averaged fold escape is uniformly controlled at polynomial
frequency apertures. The proof uses actual source refractory
intervals and a new harmonic summation, no random digits,
continuous-frequency smearing or theorem about π normality.

This is genuine source-level dephasing but in the WRONG
frequency aperture for the target: H_f of order N³ (selected)
or N² (contrast), compared with the inverse-transport apertures
of SS-04 of o(N²) and o(N). No passage from a sparse selected
fixed h to this average is justified. Inherited M=1's dyadic
selected seed also satisfies the same refractory lemma and
hence the averaged estimate, despite atom one at each fixed h.
This explicitly falsifies any universal extrapolation of (E)
to a fixed-character statement. Future work needs a
source-selected exception-budget/character bound rather than a
larger averaged aperture.

## 9. Verdict and next attack

The authenticated source contact is still the fixed rational
BBP forcing, not a fitted digit distribution. Equations (A)–(C)
give an exact lossless fold projection, the scale-energy defect
whose tightness is the desired zero-atom statement, and a
weighted signed predictable drift estimate with universally
summable innovation error. Eq. (D) genuinely transports
source-relative fractional defects into that stronger temporal
norm, while exposing the independent exponential anchor term.
The smooth counterfeit identifies a precise blind region:
even all endpoint singular data and a finite list of exact
fractional readings leave the entire source remainder, unless
a legal anchor or equivalent full source is retained.

This is a rigorous reduction and new transport/coercivity
step, plus an unconditional high-frequency averaged logarithmic
regularity estimate (E), not closure of TZ-X. The next probe must bound the
ACTUAL signed predictable detail tails including the terminal
mass, or the stronger all-scale moment, from arithmetic
source-sensitive information (e.g. joint signed carry/prime
denominator certificates at widening but controlled resolution).
It must reject both LL-04/05 and §7 adversaries, not merely
estimate their radial difference or invoke a full transform
that restates source identity. No finite observations promote
an asymptotic spectral claim. No RH, Collatz, gravity or
physical carrier equivalence is asserted.

TLICA diagnostics: κ actual marked source and digit/carry
replay; σ exact anchor/kernel and projection pinned, smooth
adversary scope explicit; φ fold isometry and signed transport
resolved, zero atom unresolved; μ finite calibrated probes
available, asymptotic carry mechanism missing. Independence:
mathematical derivation and finite replay use the same
literal source; not independent source measurements.
