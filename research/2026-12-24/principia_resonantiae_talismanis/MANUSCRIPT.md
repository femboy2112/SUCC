# PRINCIPIA RESONANTIAE TALISMANIS
## Sharp two-path observation aperture, origin-resonance scattering and the conductor critical scale

2026-12-24. Research child of FIBRAE ORIGINIS #1050, remote
751d9c7f4edb4da75146e6ac6d6ffba8e7393c44, local 01cb5c8b,
common tree c1e0f0822666440ea3a001c756110a458f5e5b63.
No archival source modified.

### Hole contract

* Target: control the remaining age-invariant absolute harmonic of the
  original BBP carrier via the true Talisman's coupled P/Q history, not a
  new seed or an independent copy of the completion.
* Actual cuts: prove a sharp finite mixed-jet aperture for the two literal
  paths; selected joint virtual/anchor and null-conductor cancellation at
  specified ages; an explicit two-clock coherent interference identity
  separating diagonal resonance, scattering and unresolved complement;
  determine exactly why the local force-scale constraint matters.
* Novelty tax: a nontrivial positive Hankel proof bounds and attains
  maximal cancellation order 2L−1 for L chronological reports of BOTH
  paths. This yields the sharp moving-age exponent 2L, not a mere
  restatement of normality. The scattering identity detects the absolute
  mode without bounding it. A new rational critical-scale shadow retains
  full signed null history, reduced denominator supports, positivity and
  arbitrary finite prefix; it refutes dropping the authentic force scale.
* Tests: identical-path mutation, highest confluent jet, local CRT
  mutation, mismatched endpoints, diagonal lock, changed force envelope,
  arbitrary-prefix rational completion; fresh exact Fraction and
  independent literal source checks, directed finite phases.
* Tool closure: literal polynomials, null-derived lattice, elementary
  Cauchy integral/positive moment argument, derivative and differencing
  bounds. No external digit input and no probabilistic seed assignment.
* Remaining lamp: bound actual origin-specific coherent diagonal
  (or show scattering plus leakage exhausts its energy) by signed
  conductor/carry products. Unproved. The true source is not a rival
  in the explicitly changed-source control.

Read-only [PF-01](../../2026-12-06/interferentia_path_first/PATHS.md),
[CC-03/05](../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md),
[LC-01–04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md),
[LC-05–08](../../2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md),
[HNR](../../2026-12-17/principia_fibri_nullius/MANUSCRIPT.md),
[GO](../principia_genesis_observatoris/MANUSCRIPT.md),
[MO](../principia_memoriae_originis/MANUSCRIPT.md),
[FO](../principia_fibrae_originis/MANUSCRIPT.md).
Classical Cauchy integral formula, positive moment matrices, Fourier
approximation and finite-dimensional Hilbert identities are ingredients.
No academic priority, physical quantum evidence or cosmology claimed.

## RT-01 — Literal two-path split and native size-bias law

Let b=16, e(x)=exp(2πix). The original paths (NOT a pair of
independent carriers) are

    P(x)=4−2x³−x⁴−x⁵,
    Q(x)=4x+2x²+2x³−x⁶/2,  D(x)=16−x⁸.

For W=P,Q,

    r_W(j)=∫_0^1 x^(8(j−1)) W(x) dx,
    U^W_0=0, U^W_(j+1)=b U^W_j+r_W(j+1),
    T^W_N=∫_0^1 x^(8N) W(x)/D(x) dx.

The literal P denominators 8j−7,8j−4,8j−3,8j−2 and
Q denominators 8j−6,8j−5,8j−4,8j−1 are retained with their
original signed coefficients. In particular the last Q tap
is −1/2; do not replace it by −1. Write R_W=W/D. PF-01 gives
I(P)=I(Q)=A=π/16; for clarity, their common endpoint also
follows from

    R_P−R_Q=(1/4)(f'_1/f_1−f'_3/f_3),
    f_1=2−x², f_3=x²−2x+2,

whose integrated log-ratio is zero since f_1/f_3=1 at both
endpoints. Thus U^W_N+T^W_N=b^N A and the exact signed null is
Δ_N=U^P_N−U^Q_N=T^Q_N−T^P_N (it is NOT zero at finite N).

Factoring the actual tap polynomials gives

    P=(1−x)(x²+2)(x²+2x+2),
    Q=x(2−x)(x²+2)(x²+2x+2)/2,

hence both kernels are positive on (0,1), and

    R_P=(1−x)/[(2−x²)(x²−2x+2)],
    R_Q=x(2−x)/[2(2−x²)(x²−2x+2)],
    R_P/R_Q=1/x−1/(2−x).                              (RT-1)

The endpoint Taylor values are R_P(1)=0, R'_P(1)=−1,
R_Q(1)=1/2, R'_Q(1)=1. Applying x=e^(−w), one explicit
Laplace expansion, with an exponentially small far-end
remainder, gives

    T^P_N=1/(64 N²)+O(N^-3),
    T^Q_N=1/(16 N)+O(N^-2),
    T^P_N/T^Q_N~1/(4N).                              (RT-2)

The first is GO; MP already supplied the positive-scale
null clock. We now use the different orders jointly.

### The entire complementary Q field gives Oily-Macaroni

Normalize each positive kernel by T^W_N, and set a=8N+1,
X=a(−log x). In the Q measure the density in X is proportional
to e^(−X) R_Q(exp(−X/a)). Its expansion at fixed X is
R_Q(exp(−X/a))=1/2−X/a+O(X²/a²). R_Q is bounded;
on X>ε a the discarded integrals against log X or fixed
Laplace transforms are exponentially small. On the other
region the Taylor remainder is bounded by constant times
X²/a². Thus the normalized density converges to Exp(1),
and for integrals against log X and e^(−sX) (uniformly for
s in compact nonnegative intervals) its first correction is
2(1−X)e^(−X)/a, with integrated O(a^-2) error. The same
argument works for any fixed polynomial moment.

The P law is EXACTLY the Q law tilted by RT-1 and normalized
by T^P_N/T^Q_N. Since RT-1 ~ 2X/a for fixed X, T^P_N/T^Q_N~2/a,
the P limit is the size-biased Exp(1), namely Gamma(2,1).
This is a genuine same-carrier Radon–Nikodym change, not a
claim of independent statistical prime sources.

For the Q field itself (no split into auxiliary exponential
legs needed), L_Q(s)=E_Q exp(−sX) and λ_{N,Q} solves
L_Q(s)=s uniquely on (0,1). The density expansion yields

    E_Q log X = −γ−2/a+O(a^-2),
    L_Q(s)=1/(1+s)+2s/[a(1+s)^2]+O(a^-2).

Here E_(Exp1)log X=−γ and E_(Exp1)(X log X)=1−γ
by the Gamma integral and recurrence (classical identities
already used in GO/MO). For λ=(sqrt(5)−1)/2, implicit
first-order expansion of L_Q(s)−s at λ gives

    Ω_(N,Q)=λ_(N,Q)+E_Q log X,
    Ω_(N,Q) -> λ−γ,
    a(Ω_(N,Q)−(λ−γ)) -> 2[λ³/(1+λ²)−1].             (RT-3)

The fixed-point/log observable and scale a are declared,
as in GO. This is the WHOLE Q virtual-field coordinate,
not a freely chosen factor of the P measure. The Oily
milestone in MO remains historically distinct. No transfer
from this positive law to signed absolute Weyl cancellation.

## RT-02 — A sharp positive Hankel bound on mixed P/Q jets

At a real y near 1 define the exact analytic ratio
with principal eighth root

    J(y)=R_P(y^(1/8))/R_Q(y^(1/8))
        = y^(-1/8)−1/(2−y^(1/8)).

Write J(1+z)=Σ_{m>=0} c_m z^m (rational Taylor
coefficients). The following hinge uses the exact literal
kernel ratio, not merely its leading two terms.

For z in the plane slit along (−∞,0], excluding z=256,
J(z) has the Cauchy representation

    J(z)=1024/(z−256)+∫_0^∞ ρ(t)/(z+t) dt,            (RT-4)
    ρ(t)=(sin(π/8)/π)
          [ t^(-1/8)+t^(1/8)/|2−t^(1/8)e^(iπ/8)|² ]>0.

Proof: the sole pole off the cut is z=2^8, with residue
1/((1/8)256^(-7/8))=1024. On the upper lip of the negative
real axis the imaginary part is −πρ(t); the lower lip is
its conjugate. The Cauchy formula on a slit annulus for
J(w)/(w−z), with the simple pole included, gives RT-4
on taking outer radius→∞ and inner radius→0: J(w)=O(|w|^-1/8)
on sufficiently large circles and O(|w|^-1/8) near 0.
Both circular error integrals vanish; the lip integral
converges (ρ~O(t^-1/8) at both ends). Equivalently subtract
the pole before applying the keyhole formula. Signs agree
with the negative imaginary part of 1/(z+t) in the upper
half plane. In particular the positive pole at 256 is NOT
discarded as an error term.

Let μ be the positive measure consisting of density ρ(t)dt
at real points s=−t and mass 1024 at s=256. Set u=1/(1−s).
Then by differentiating the absolutely convergent transform
near 1,

    c_m = (−1)^m ∫ u^(m+1) dμ(s),
    H_(i,j)=(−1)^(i+j+1)c_(i+j+1)
           =∫ u^(i+j+2) dμ(s), i,j>=0.               (RT-5)

Every finite H_L is strictly positive definite:
for a nonzero real polynomial F of degree <L the quadratic
form is ∫u² F(u)² dμ>0. The continuous measure has full
support u∈(0,1), so a nonzero polynomial cannot vanish
there almost everywhere. The negative u=−1/255 atom
contributes a POSITIVE square with the u² factor. Thus
no unsigned cancellation or omitted pole is used.
All entries are rational, verified by the binomial
Taylor recurrence; positivity is an analytic paper proof.

Let A_0(y),B_0(y) be polynomials of degree <=L−1, not
both zero. Claim: the order s of A_0(y)J(y)+B_0(y)
at y=1 is at most 2L−1. To prove, expand A_0(1+z)
as Σ_{j=0}^{L−1} a_j z^j. If coefficients through order
2L−1 vanish, the L equations at orders L,...,2L−1 read

    Σ_j a_j c_(L+r−j)=0, 0<=r<L.

Reverse the column indices j=L−1−k; multiply rows and
columns by alternating signs. This is H_L acting on
a signed reversal of the vector a. Since H_L is positive
definite, a=0. Then B_0=0, contradiction.
The upper bound is attained by a nonzero rational pair:
impose vanishing of the FIRST 2L−1 Taylor coefficients
on the 2L rational unknowns. Homogeneous rational linear
algebra gives a nonzero solution, and the proved bound
prevents any further vanishing. Clear denominators to
obtain a fixed integer witness. This also proves
independence of the entire 2L-dimensional jet map.

    max order of A_0 J+B_0 = 2L−1.                    (RT-6)

In particular numerator-degree bounds alone would pay
roughly 8L orders. The literal two-track ratio gives
the sharp 2L aperture. Replacing Q by P destroys this
rank theorem: (A_0,B_0)=(1,−1) then vanishes identically.

## RT-03 — Actual mixed-tail cancellation and sharp chronological aperture

For a polynomial pair from RT-02 let
f(n)=A_0(E)T^P_n+B_0(E)T^Q_n, E the unit successor.
Its integral has integrand x^(8n) R_Q(x)
[A_0(x^8)J(x^8)+B_0(x^8)]. If the bracket at y=1 has
first Taylor coefficient c at order s, RT-6 shows
0<=s<=2L−1 and c≠0. At x=e^(−w), the bracket is
c(-8w)^s+O(w^(s+1)), and R_Q(exp(−w))exp(−w)→1/2.
For every fixed k>=0, differentiation gives

    f^(k)(n)=(-1)^(s+k)c(s+k)!/(16 n^(s+k+1))
                         +O(n^(-s-k-2)).             (RT-7)

Proof as in MO/FO: integrate the first term against
e^(−8nw), use the integer Gamma integral, bound the
Taylor error, and use exponentially small contribution
away from w=0. The continuous parameter is only a
derivative instrument for actual integer clocks.

For endpoint n in I_B=[B,2B), age t>=0, define
N=n−t, Y^W_(n,t,j)=b^t T^W_(N+j),
Z^W_(n,t,j)=b^t U^W_(N+j), j>=0. Then

    Z^W_(n,t,j)+Y^W_(n,t,j)=b^j G_n, G_n=b^n A.

Choose fixed 0<α<1 and common age

    t_B=floor((2L+α)log_b B).                         (RT-8)

Every nonzero integer character of the 2L-vector of
virtual phases (Y^P_j,Y^Q_j)_(0<=j<L) cancels at this
PREDECLARED age. Here is the estimate:
put d=2L−1, k=d−s and C=b^t/B^(d+1)=B^(α+o(1)).
For s=d the first and second derivatives of the rescaled
phase have magnitude ≍C and O(C); integration by parts
and Riemann summation give O(1/C+C/B).
For s<d apply k rounds of fixed positive lag differencing;
each difference supplies one derivative order by the
integral mean formula. The same base estimate applies
at order d with coefficient multiplied by the fixed
lags. A finite shift-average Cauchy–Schwarz bound followed
by increasing that finite lag bank lifts back to the
original character, with no independent digit assumption.
This is exactly the MO-02 argument with initial exponent
s+1 rather than s+2; all shifted n remain within O(log B)
of the same shell.

Therefore the actual 2L-vector of virtual phases tends
jointly to Haar on T^(2L) by trigonometric approximation.
At any ages satisfying b^t/B^(2L)→0, the sharp integer
witness in RT-6 has phase tending uniformly to zero by
RT-7. Full Haar of the 2L-vector is then IMPOSSIBLE.
At critical bounded nonzero C the top mode has the
deterministic pushed-forward profile c' C/x^(2L),
x uniform in [1,2]. No normality of the shared endpoint
is needed for either result. This proves a sharp
logarithmic order threshold (not a uniform growing-L
theorem).

For a sublog age bank starting at RT-8 with
M=floor((log_b B)^(2/3)) (or any growing sublog M),
the endpoint-aligned age Gram also has uniform power
saving for every fixed nonzero pair. Indeed for t>u
the difference b^t f(n−t)−b^u f(n−u) has derivative
leading coefficient (b^t−b^u) times RT-7, error
O(b^t log B n^(-s-k-2)). The relative error is O(log B/B).
Repeat the proof of FO-6a: H=floor(B^θ) with
θ=(1−α)/(4 max(1,d)); k differences of lags 1..H
multiply the leading derivative by their product,
and shift arguments by O(dH+log B)=o(B). At order d
the rescaled amplitude lies between c B^α and
B^(α+kθ+o(1)), all strictly sublinear; Riemann/integral
bounds and k Cauchy–Schwarz lifts give ε_B=O(B^-κ)
for some κ>0 (e.g. min(θ,α/2,(1−α)/2)/2^k).
The derivation uses the same zero padded boundary
O(H/B) per lift. Thus for any bounded COMMON endpoint
weight w,

    mean_t |B^-1 Σ_n w(n)e(b^t f(n−t))|²
                 <= (1/M+ε_B) B^-1 Σ_n |w(n)|².     (RT-9)

For arbitrary integer polynomials of length L on the
inherited windows, their character is

    [A_0(b)+B_0(b)]G_n
                − b^t[A_0(E)T^P_N+B_0(E)T^Q_N].

The first term is common to all ages. Thus their joint
2L-vector of actual raw inherited phases is Haar in
tested density over the age bank, even relative to each
specified common-endpoint weight. If A_0(b)+B_0(b)=0
the corresponding character cancels already at the
predeclared single age RT-8 by the unweighted proof.

With additional integer characters on both virtual
windows the remaining tail polynomial pair is the
difference of virtual and inherited coefficients.
RT-6 says it vanishes as an analytic germ iff BOTH
polynomial differences are zero. The exact resonant
sector is therefore the shared completed harmonic
[A_0(b)+B_0(b)]G_n; when its coefficient is zero the
character is identically 1. All other characters
cancel by RT-9 in the specified age-selection regime.
No inference that the absolute harmonic vanishes.
The entire analytic path and both chronological marks
are synchronized, not drawn independently.

## RT-04 — The Talisman conductor carries the actual orientation

Use LC-01–04 with d_j=r_P(j)−r_Q(j), E_P,E_Q as their
literal odd instantaneous envelopes, g_j=gcd(E_P,E_Q)
=lcm(3,2j−1) and E=lcm(E_P,E_Q), A'=E_P/g_j,
B'=E_Q/g_j. Null-derived forcing phase

    γ_j=[E d_j (B')^(-1)]_(A')/E_P

with residue 0 if A'=1. LC-02 proves γ_j=r_P(j)
for j>=2 and r_P(1)=γ_1+3. Retain that integer.
V_0=0,V_j=bV_(j−1)+γ_j; U^P_j=V_j+3b^(j−1).
Common HISTORY conductor H_j=lcm(g_1,...,g_j)
and anchor a_j=frac(H_j V_j)/H_j, k_j=floor(H_j frac V_j),
so frac U^P_j=a_j+k_j/H_j. Preserve integer carry

    c_j=H_j(b a_(j−1)+γ_j−a_j),
    k_j=[b(H_j/H_(j−1))k_(j−1)+c_j]_(H_j).

v_j=k_j/H_j. The Q raw history is U^Q_j=U^P_j−Δ_j,
not an independent cofactor draw. For all W the phase
of the inherited window can be read from v_N or
v_N−Δ_N (for Q), with a_N and the common integer
lift restored for exact raw equality. At polynomial age
multipliers b^t with t=O(log B), the circle error of
omitting only the small a_N is <=b^t/H_N. It is
superpolynomially small: for any fixed R choose R
distinct odd primes p_i; H_N contains their maximal
powers <=2N−1, each >=(2N−1)/p_i, so H_N≫_R N^R.
No prime number asymptotic needed for this fact.

Consequently RT-03 also holds for the joint selected
Talisman cofactor/compensated null chart, with total
signed character error O(B^-C) for any fixed C.
Any fixed finite window retains all shifts and integer
carries. The actual Γ field, q-primary marks and raw
null forcing generate the same entire cofactor chart;
no use of the actual P phase as an input to γ_j.
For each original unreduced rational tap keep the
primary decomposition and its integer residual as in
UMBRAE (Q's half coefficient uses denominator 2d_7).
The marks and the null-derived exact raw integers
are part of the returned object even when only the
cofactor is used for a bounded phase readout.

## RT-05 — Two natural ages, one interference operator

A separate useful bank minimizes the age needed for
the individual rail's field to resolve: for fixed
0<α<1 choose

    t^P_0=floor((2+α)log_b B),
    t^Q_0=floor((1+α)log_b B),
    M=floor((log_b B)^(2/3)).

For each rail take the M successive ages starting there.
Index i=(W,t) and put v_i(n)=e(hY^W_(n,t,0)) for fixed
nonzero integer h. Use the normalized finite Hilbert
space on I_B. Each rail's pairwise age Gram off-diagonal
is O(B^-α+B^(α−1+o(1))) by RT-7/FO. For cross rails,
write x=n/B and C_P=b^t/B², C_Q=b^u/B, both
B^(α+o(1)). The cross phase is uniformly approximated
by h[C_P/(64x²)−C_Q/(16x)] with error
O_h(max(C_P,C_Q) log B/B). The shifts at n−t,n−u
are O(log B); RT-2 supplies the approximation.

For positive coefficients A'=C_P/64, B'=C_Q/16,
C=max(A',B'), derivative of leading phase without h
is (−2A'+B'x)/x³. If B'<A'/2 it has magnitude ≍C
on [1,2]. Otherwise B'≍C and, outside the interval
|x−2A'/B'|<C^-1/2, it has magnitude ≳C^1/2.
The excluded interval has length O(C^-1/2).
The derivative is monotone on at most two pieces
(second derivative (6A'−2B'x)/x⁴). Integration by
parts on each component with monotone derivative
bounds its integral by O_h(C^-1/2); this follows
also by bounding variation of its reciprocal by
twice the largest absolute reciprocal. Riemann error
O_h(C/B) and phase replacement error above yield the
uniform cross-Gram bound O_h(B^(-α/2)+B^(α−1+o(1))).
This treats a genuine stationary point instead of
asserting unequal phases are automatically orthogonal.

Let V be the B-by-R phase column map, R=2M, and Γ=V*V
in the normalized endpoint inner product. Then
δ=||Γ−I||≤(R−1) max off-diagonal=o(1), indeed with
power saving up to subpower changes. For large B Γ>0
and Π=V Γ^-1 V* is the orthogonal projection onto
the span of the age/rail references. Put w(n)=e(hG_n),
D_w the unitary multiplication operator, and

    C=V*D_w V,
    C_(i,j)=B^-1 Σ_n e(h(Z^W_(n,t,0)+Y^V_(n,u,0))).

Every diagonal entry equals μ_B=B^-1 Σ e(hG_n).
The diagonal is exact and not randomized by age.
The Talisman approximation w'(n)=e(h v_n) is finite
and uses only the actual null transducer; it is unitary
and differs uniformly from w by O_h(B^-2+1/H_B),
so any entry can be computed with that certified error.
The same trace identities apply to w' and converge
to those for w. Alternatively retain all tail intervals
with common cutoff and use signed circle bounds.

The coherent energy balance is EXACT:

    tr(C* Γ^-1 C)+||(I−Π)D_w V||_HS²=R.

Indeed the left is ||ΠD_w V||_HS² plus its orthogonal
complement; unitarity gives ||V||_HS²=R. Since
||Γ^-1−I||<=δ/(1−δ) and ||C||_HS²<=||V||² R
<= (1+δ)R, dividing by R yields

    |μ_B|²+ (1/R)Σ_(i≠j)|C_(i,j)|²
          + (1/R)||(I−Π)D_w V||_HS² = 1+O(δ).       (RT-10)

All three terms are nonnegative. The second is
coherent scattering inside the declared oriented
frame, the third escapes to its orthogonal complement
(the information missing from that instrument).
No statistical or physical quantum interpretation is
required. In particular observable off-diagonal
energy alone gives an upper bound on |μ_B|².
A density/RMS over pairs can erase the diagonal
because it comprises only 1/R of the matrix; RT-10
charges O(1) normalized energy to it. This trace
instrument explicitly retains the common origin.

RT-10 is a rigorous decomposition, not a new bound
forcing μ_B→0. Exhaustion of scattering plus leakage
would be equivalent to μ_B→0, and remains open. If
the source uses forbidden common seed −A then G_n=0
and D_w=I; C=Γ, the leakage is 0, diagonal=1 and
all the same age Gram estimates hold. This directly
refutes any argument using only the positive Gram
or assuming nontrivial scattering from its rank.
The next attack must bound actual carry-dependent
matrix products, not the Gram of the reference columns.

## RT-06 — Exact critical-scale positive common-null shadow

This is a sharp source-selection boundary, not an
alternate solution of literal P/Q. LC-03 excludes late
nonzero common offset e_j=o(1/j) under shared local
supports and exact null. We now show the critical
scale O(1/j) really can admit a COMPLETELY locked
completion even with both forces positive, both
reduced denominator supports, exact null at all clocks
AND any prescribed finite authentic prefix.

Let M>=0 be any fixed prefix horizon; leave r_P,r_Q
unchanged through M. Let g'_j=gcd(den r_P(j),den r_Q(j)),
the actual reduced common conductor of LC-01:
g'_j=g_j/3 at j=8 mod9, g'_j=g_j otherwise.
At J=M+1 set
    m=ceil(b U^P_M+r_P(J)+2/g'_J), A*=m/b^J.
Define d_M=b^M A*−U^P_M. For j>=J set

    e_j=[floor(g'_j (b d_(j−1)−r_P(j)))−1]/g'_j,
    r'_P(j)=r_P(j)+e_j, r'_Q(j)=r_Q(j)+e_j,
    d_j=b d_(j−1)−r_P(j)−e_j.                         (RT-11)

Thus d_j∈[1/g'_j,2/g'_j), exactly by the floor
identity. At j=J the expression in parentheses
is >=2/g'_J by m's definition; hence e_J>=0.
For j>J show e_j>=0. Since g'_j>= (2j−1)/3
and g'_(j−1)<=3(2j−3),
b g'_j d_(j−1)>= b g'_j/g'_(j−1)>16/9.
If j≠8 mod9, g'_j>=2j−1, ratio >16/3, and
r_P(j)g'_j<1 by LC-02 (j>=2).
If j=8 mod9, then j>=8, g'_j=(2j−1)/3 and
r_P(j)g'_j<=5(2j−1)/(8j−7)^2 < 1/2.
In both cases g'_j(b d_(j−1)−r_P(j))>=1,
so e_j>=0. Both authentic forces are positive
(Q has positive kernel RT-1), and remain positive.
The shared e_j denominator divides g'_j, so each
new force denominator divides its own ORIGINAL
reduced denominator (not just the original envelopes).
The supports theorem is divisibility, not an assertion
the literal individual pole coefficients are preserved.
For all j>J, e_j=O(1/j) by the residual range,
and e_J is finite; e_j≠o(1/j) unless eventually zero
by LC-03. We do not need to prove it is nonzero
infinitely often to refute normality through the larger
class: the constructed completion is rational. In fact
if it vanishes eventually, the rational prefix
difference makes A rational since A*=m/b^J, contrary
to irrationality of π (already imported in PF).
Therefore infinitely many critical changes occur.

Both new recurrences start at zero. Their difference
is still the exact authentic Δ_j, because common
corrections cancel at every step. Induction gives
U'^P_j=b^j A*−d_j. Since d_j→0, the completed period
is precisely A*. Q has the same completed period
since Δ_j=O(j^-1). All completed b^j A* integers for
j>=J: absolute carrier is LOCKED at 0 despite
authenticated-null history, actual reduced supports,
positivity and arbitrary finite preserved prefix.
The P force has critical order O(1/j) eventually.
It violates small-force selection at the nonzero offset
clocks; LC-02 gives r_P<1/g_j, while e_j>=1/g'_j>=1/g_j.
It also changes the original four signed lane source.
This is not an admissible rival to actual BBP within
its literal grammar; it is a decisive obstruction
to any proof discarding that grammar or force scale.

This countermodel is different from RT-05's forbidden
seed: here the true zero initial condition, null tape
and reduced local denominator support really survive.
The two controls independently test the smooth-frame
instrument and the source-authentication hypotheses.

### Verdict and next dependency cut

PROVED sharp two-track aperture and coherent
origin-resonance instrument, exact transfer to the
null-derived chronological cofactor, and sharp obstruction
at critical common-force scale. The positive Q field
also recovers Oily-Macaroni without splitting a
Gamma(2) field into auxiliary legs. Absolute π Weyl
cancellation is NOT proved. In particular the same
exact shared completion is the diagonal that no
choice of age can remove. Seek an arithmetic bound
on RT-10's actual cofactor scattering/leakage, using
the c_j,k_j chronologies and LC-07/10 distant-block
signed products. A lower exhaustion estimate cannot
be inferred from Gram positivity or source uniqueness.
A result surviving the critical shadow and forbidden
seed without distinguishing their violated hypotheses
has not addressed actual π. RH, Collatz and physical
interpretations remain open.
