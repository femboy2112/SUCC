# PRINCIPIA LATITUDINIS PRIMARIAE — breadth screening and cross-kick compensation

2026-12-25. Additive on Claude's SCALAE II, exact parent
`b3b1bb5b7b05fd5fe8868bf2a3010c8d560671b0`, draft PR #1061.
Maintainer authorized work on this branch. No donor/canonical status promotion.
**Base-16 normality of π remains OPEN.**

## 0. Steelman and scope

LK-10 correctly identifies the literal state's asymptotic breadth dominance.
But does breadth itself forbid cancellation, or is the relevant obstruction
the *cost of synchronizing* the old primes? Prove a quantitative support-growth
extension of PP-02; then construct a much more hostile, breadth-dominated
source whose entire broad sector can be screened by one chronological lag.
Do not replace the selected numerator with random phases.

Separately compute a real cancellation estimate for the actual positive
four-pole cross-kick transfer, including all signed contributions and every
kick. The force-only and locked-seed controls remain mandatory. A fixed
carried-state observable may be tested jointly with all lags; the moving
absolute phase may not be replaced by a fixed observable.

## LP-01. Growing support with a quantitative cost budget [PROVED LOCAL]

For a finite odd prime support P of Q, define

    K(P)=lcm_{p∈P} ord_p(16),  c_p=v_p(16^{K(P)}-1),
    C(P)=∏_{p∈P}p^{c_p},  R(P)=∏_{p∈P}p.

By LTE, ord_M(16)≥M/C(P) for every M supported on P, as in PP-02.
The following version allows P to depend on Q. Fix λ>0. Suppose a
sequence Q→∞ obeys

    log K(P) + log C(P) + log R(P) = o(log Q).           (LP-1H)

Then there are η>0 and a late threshold such that uniformly over unit a,
X≥Q^λ, and integer 0≤L≤X,

    |Σ_{t<L} e(a16^t/Q)| ≤ O(X Q^{-η}).                (LP-1)

**Proof.** Use the exact PP-02 differencing construction, with
θ=min(λ,1/2), r fixed large enough that δ=(1-θ)/r<λ/2, and
ε>0 with δ+ε<λ and rε<θ/2. Put

    d=K(P)∏p^{floor(δe_p)}, H=floor(Q^ε).

Now dH/X≤Q^{δ+ε-λ+o(1)}→0. The depth-r reduced modulus M
satisfies, by the same exact valuations,

    C(P)^{-r} Q^{θ-rε} ≤ M ≤ R(P)^r Q^θ.

Hence M=Q^{[θ-rε-o(1), θ+o(1)]}, and LK-01 gives the normalized
bottom bound C(P)/√M+√M(2+log M)/X≤O(Q^{-κ}) for some κ>0.
All margins are strictly positive by the choices of δ,ε,θ.
Return through r applications of the finite differencing inequality
in PP-02; 1/H=O(Q^{-ε}). This proves LP-1. Harmonic reduction by
a fixed nonzero h changes Q by a bounded factor and can only
remove primes; K and C for smaller support divide the originals
(LTE, since the new K divides the old K), so the bounds hold.
QED.

This is quantitative even without little-o notation: at given Q,
use the displayed dH and M bounds in LK-01 and the finite recursive
inequality PP-02; large support costs cannot be hidden in O_P.

**Example.** Let Q=(∏_{3≤p≤y}p)^E, y→∞, with E/y→∞.
For each p write o_p=ord_p(16)|p-1. Then
c_p=v_p(16^{o_p}-1)+v_p(K), since p∤o_p. Therefore

    log C ≤ (log 16) Σ_{p∈P}(p-1)+log K,
    log K ≤ Σ_{p∈P}log(p-1) ≤ |P| log y,
    log Q = E Σ_{p∈P}log p ≥ E |P| log 3.

So (LP-1H) holds for E≫y in the asymptotic sense E/y→∞,
without prime distribution hypotheses. This closes an explicit
growing-support regime. Since log R=o(log Q), it still has depth
dominance. For a bounded kick bank satisfying such costs on its
reduced moduli, PP-03's two chronological hypotheses and proof
give normality. The next result does not need this depth dominance.

## LP-02. Selective breadth screening [PROVED LOCAL]

Fix finite odd P and λ>0. Let Q=A B with gcd(A,B)=1, A≥2 supported
on P, and B arbitrary odd. Let d be a positive multiple of
ord_B(16) (ord_1=1) AND K(P). With G=gcd(A,16^d-1), suppose
along a family of windows

    X≥A^λ,  d/X→0,  A/G→∞.                            (LP-2H)

Then uniformly over unit numerators a and prefixes L≤X,

    Σ_{t<L} e(a16^t/(AB)) = o(X).

There is no assumption X≥(AB)^ε for a fixed ε>0 and no size bound
on B. In particular the order used to screen B, rather than B's
weight, determines its cost.

**Proof.** Correlate with lags s d, 1≤s<H. The entire B factor
divides 16^{sd}-1. This is an *exact* identity of characters:
the entire inherited numerator a remains in the reduced rational
phase, and carries into A are not averaged away. The remaining
modulus M_s divides A. For each p∈P, LTE gives
v_p(16^{sd}-1)=v_p(16^d-1)+v_p(s). Hence

    A/(G s) ≤ M_s ≤ A.

If a fixed harmonic h is used, the lower bound is weakened by
at most |h|, which changes no limit. Choose integers H→∞ with
Hd/X bounded (even tending to zero) and GH/A→0, e.g.
H=floor(sqrt(min(X/d,A/G))) for sufficiently late windows.
Thus M_s→∞ uniformly, and X≥M_s^λ. Apply PP-02 to each
correlation and then the exact finite differencing inequality:
the squared normalized original bound is at most

    (1+Hd/X)(1/H + C (A/(|h| G H))^{-η}) → 0.

QED. This is a sufficient bound for a frozen block, not for an
interval across arbitrary unaccounted-for kicks. As in PP-03, a
completed kick bank follows if the reference X_k at each block
is O(L_k) and O(n_k) (ensuring all partial final blocks), the
bound tends to zero uniformly, and the count of kicks is o(N).
Full blocks longer than X_k can be partitioned into X_k-sized
subwindows; the unit numerator is simply transported to their
starting tick. No reset of the rational state is used.

## LP-03. Both SCALAE coordinates vanish, yet the number is normal [PROVED LOCAL MODEL]

This is a breadth-dominant control universe, not a selected BBP
subseries. Its time clock is exactly the ternary birth clock
LK-04; its broadened arithmetic coefficients are constructed.

For i≥1 let p_i be the least prime divisor of

    F_i=16^{2^{i-1}}+1.

Every p_i is odd, different from 3, and ord_{p_i}(16)=2^i:
16^{2^{i-1}}=-1 modulo p_i, so the order divides 2^i but not
2^{i-1}. In particular the primes are distinct, p_i≥2^i+1.
No conjecture about Fermat primes or their sizes is used.

Put A_j=9^j, B_j=∏_{i≤j}p_i, Q_j=A_j B_j,
n_j=(A_j+7)/8, and form the zero-origin number

    Ξ=Σ_{j≥1} 16^{-n_j}/(A_j p_j).                       (LP-3)

At birth j, the state denominator is **exactly Q_j**. Induct:
on the denominator Q_j the previous transported numerator is
multiplied by 9p_j, and the new numerator is B_{j-1}.
Modulo 3 and the new prime p_j only the latter survives as a unit.
Modulo each old p_i, i<j, the latter vanishes and the former is a
unit (16,9,p_j all units there). Thus the whole numerator is a
unit, and each historical prime survives; there is no seed reset,
CRT resampling or forced choice of the carried numerator.

The block gap is exactly A_j. The entire broad sector has
ord_{B_j}(16)=2^j. On A_j, gcd(A_j,16^{2^j}-1)=3, by LTE.
Apply LP-02 with P={3}, d=2^j, X=A_j, λ=1: all hypotheses hold.
Alternatively H=3^j gives shifted modulus
3^{2j-1-v_3(s)-v_3(h)} for late j, between
3^{j-O_h(1)} and 3^{2j}. LK-01 then bounds normalized
correlations by O_h(3^{-j/2}+j3^{-j}); Hd/X=(2/3)^j.
One differencing step yields a prefix bound O_h(3^{-j/4})
after normalization by the gap. LK-02's exact completion error
is O_h(1) per kick. Geometric gaps and the uniform prefix bound
prove Ξ normal in base 16 and base 2.

**Both limits are genuinely zero.** Since
log B_j≥(log 2)j(j+1)/2 and log A_j=2j log 3,

    λ_j=log A_j/log Q_j → 0,
    σ_j=(log of the prime-power part of Q_j)/log Q_j → 0.

B_j is squarefree, so the only depth is A_j. The asymptotic
coordinates (0,0) also describe literal π in LK-10. They are not
a no-go boundary or a sufficient criterion. This model still
has sparse arrivals and highly synchronized small-order breadth;
the authentic BBP source has not been shown to satisfy LP-2H or
have a comparable selected quotient. The previous hostile control
Q=16^k-1 shows breadth with a short lap alone is not enough:
the noncollapsing active A-sector is essential.

## LP-03B. A literal four-pole BBP subseries with unbounded breadth [PROVED LOCAL]

The screened sector can also occur in the *actual* BBP expansion. Keep
the same primes p_i from LP-03. All satisfy p_i≡1 mod 8:
for i≥3 this follows from 2^i|p_i-1, and p_1=17, p_2=257.
None equals 13 (the orders of 16 modulo 13 and p_i differ).

Cycle through the pole labels 4,1,3,2 indefinitely. For each desired pole
choose an index i strictly larger than the previous chosen one, and use
the following integer native arrival and signed kick:

| Pole | A | Native arrival n | Actual signed kick |
|---|---|---|---|
| 4 | 3^{2i-1} | (A p_i+1)/4 | -1/(2 A p_i) |
| 1 | 9^i | (A p_i+7)/8 | 4/(A p_i) |
| 3 | 9^i | (13 A p_i+3)/8 | -1/(13 A p_i) |
| 2 | 9^i | (A p_i+1)/2 | -2/(4 A p_i) |

Choose the *least* such next i with n≥2 n_prev, with n_prev=0
initially. Existence follows since for each pole A p_i→∞ as
i→∞; integrality follows from the stated residues and
3^{2i-1}≡3 mod 4. Thus infinitely many authentic signed
terms of all four poles are selected, no two at the same tick.
The selection depends only on prime factors and chronology,
not on the state or digit values.

Let Ψ be their exact radix-weighted sum. Multiply by 16 to absorb
binary coefficients, leaving signed kicks -8/(A p_i), 64/(A p_i),
-16/(13 A p_i), -8/(A p_i) respectively.
Write B for the product of *all* previously admitted p_i including
the newest one. At every arrival the reduced conductor Q satisfies

    A B | Q | 13 A B.

Indeed the newest 3-power exponent strictly exceeds the previous
one, the newest prime p_i is fresh, and the signed kick is a unit
at both; the old term is divisible by each new primary at its
top order. At any old p_i only the transported old state has a
denominator divisible by p_i, so its unit residue survives the
new kick. The fixed 13 factor may be present or canceled; it
does not threaten either proof. No old prime is dropped.

The whole breadth factor Q/A has radix order dividing 3·2^i
(ord_13(16)=3). Use LP-02 with P={3}, d=3·2^i, X=A,
G≤9 by LTE; d/X→0, A/G→∞. Every block gap is at least
its starting n and X=O(n), so the completed bank argument after
LP-02 applies including all partial blocks. Hence Ψ is normal
in base 16 and 2.

**This is a literal BBP subseries with infinitely many signed terms
from every pole AND an unbounded, strictly accumulating prime support.**
The same-tick four-pole source and π are still not proved normal.
No claim is made that Ψ's chronological exponent or relative depth
share tends to zero: those joint limits have the separate constructed
witness LP-03. Here the gain is authentic source selection with
unbounded retained primary breadth, not an asymptotic density claim.

## LP-04. The authentic cross-kick phase is an almost-orthogonal bank [PROVED LOCAL]

Here use the *literal* four-pole history, no surrogate:
U_0=0, U_n=16 U_{n-1}+R(8n-7), R from PP-01.
For integer d≥1 and real x≥1 extend the exact transfer

    J(x,d)=Σ_{i=1}^d16^{d-i}R(8(x+i)-7).
    U_{n+d}-U_n=(16^d-1)U_n+J(n,d).

Fix 0<ε<1/2 and a fixed nonzero harmonic h. For integer B→∞
take the lag bank

    D_B={integer d: (2+ε)log_16 B ≤ d ≤ (3-ε)log_16 B},
    M_B=|D_B| ~ (1-2ε)log_16 B.

For n∈{B,...,2B-1}, define v_d(n)=e(h J(n,d)). Use normalized
inner product <u,v>=B^{-1}Σ conj(u_n)v_n. Then

    |<v_d,v_e>| = O_{h,ε}(B^{-ε})  for d≠e in D_B.        (LP-4)

The mean of every v_d has the same upper bound. This is a
quantitative estimate for the exact analytic correction,
not a randomization of its carried source.

**Proof.** PP-01's exact integral implies for all q≥0

    R^{(q)}(s)=(-1)^q(q+1)! ∫_0^5 w(t)/(s+t)^{q+2} dt.

For real x∈[B,2B], and d∈D_B, derivatives of J are signed
with (-1)^q J^{(q)}>0 and magnitudes comparable to
16^d B^{-q-2}, uniformly for fixed q (8^q chain factor;
bound the positive partial sum of 16^{-i} above and use i=1
below; d=O(log B)). For e>d,

    J(x,e)-J(x,d)=(16^{e-d}-1)J(x,d)
                     +Σ_{i=d+1}^e16^{e-i}R(8(x+i)-7).

It is again a positive weighted kernel sum, whose total weight
is (16^e-16^d)/15, comparable to 16^e. Thus F=J_e-J_d
(or F=J_e against the constant) has |F'| comparable to
16^e/B^3; F''>0, so F' is negative monotone.

Integration by parts gives |∫_B^{2B}e(hF(x))dx|
≤O_h(1/min |F'|)=O_h(B^3/16^e):
the boundary terms and the integral of |(1/F')'| are
each controlled by the endpoint inverse minimum derivative,
using its monotonicity. The sum-integral discrepancy is at most
∫_B^{2B}|(e(hF(x)))'|dx = O_h(16^e/B²), by comparing
each sample with its unit interval. Dividing by B,

    |B^{-1}Σ_{B≤n<2B}e(h F(n))|
        ≤ O_h(B²/16^e + 16^e/B³)=O_{h,ε}(B^{-ε}).

QED. Every summand of the exact signed BBP inheritance used in
J is retained. No limiting approximation to J is used in the
phase.

## LP-05. Selective joint cancellation against carried state [PROVED LOCAL]

For *any* sequence a_n (allowed to depend on the exact zero-seeded
U_n and all previous carries) with B^{-1}Σ|a_n|²≤1, LP-04 implies

    Σ_{d∈D_B} | B^{-1}Σ_{B≤n<2B} conj(a_n)e(hJ(n,d)) |²
         ≤ 1+O(M_B B^{-ε}).                            (LP-5)

Proof: the Gram matrix of v_d has diagonal 1 and off-diagonal
O(B^{-ε}). Its operator norm is at most
1+O((M_B-1)B^{-ε}) by the absolute row-sum bound, hence the
same bound for the squared analysis-operator norm. QED.

In particular the mean over these lags is O(1/log B), and for
every fixed threshold δ>0 the fraction of lags exceeding δ
tends to zero. The statement is uniform over a_n, including
any fixed Fourier state mode e(k U_n), any selected floor
indicator, and any fixed norm-bounded Talisman observable that
is common across the lag bank. This is stronger than separate
innovation marginal cancellation, but it does NOT cover a
different arbitrary observable at every lag.

The actual absolute pair phase is

    e(h(U_{n+d}-U_n)) = e(h(16^d-1)U_n) v_d(n).

Its state frequency changes with d. LP-5 cannot be applied
as if these vectors were all one a_n. A precise sufficient
extension: if a common rank-r orthogonal projector P_B
approximates the conjugate state vectors
a_d(n)=e(-h(16^d-1)U_n), then

    (1/M_B)Σ_d |<a_d,v_d>|²
      ≤ 2r(1+O(M_B B^{-ε}))/M_B
           + (2/M_B)Σ_d ||(I-P_B)a_d||².                (LP-5R)

Indeed sum the projected overlap energies, bounded by the
trace of the frame operator on that subspace, and add the
residual using |x+y|²≤2|x|²+2|y|². Neither small rank nor
small residual is asserted for π; this bound identifies
what would be needed by this particular argument. Even
average absolute lag cancellation on this bank alone need
not imply the fixed-h Weyl mean: the lag collection and
differencing geometry must also control the full shell.

**Hostile control with the same exact forcing.** For seed
-π/16 the rational old state is translated to -T_n, where
T_n is the positive real tail. Then
J(n,d)=16^d T_n-T_{n+d}, and the full pair phase is
e(h(T_n-T_{n+d}))→1 uniformly in this lag bank. LP-04 and
LP-05 hold unchanged, even here; the moving joint phase does
not cancel. This is an exact receipt against any claim that
near-orthogonality of innovations alone proves π normal.

## LP-06. Repair to the explicit numerical certificate [PROVED LOCAL]

LK-08's analytic inequality survives. The legacy float routine
bound_pk can nevertheless return exactly 0 from a finite log
(e.g. p=3,c=1,e=16384,x=8192,g=5492,k=2700,r=1,
log bound ≈-1482). A one-term prefix has positive normalized
modulus, so zero is not a valid upper bound.

The float API now rounds its exponentiated diagnostic upward
with nextafter; when underflow produces 0 the result is the
smallest positive subnormal rather than zero. This repairs the
specific failure, but the empirical log-space safety margin is
not a proof of outward rounding in all regimes.

New bound_exact accepts integer X and returns an exact positive
Fraction when its conservative sufficient condition passes.
At depth r with LK-08's m_lo,m_hi, bound the first (C_r) term
by p^{c-floor(m_lo/2)} and the second by
p^{ceil(m_hi/2)}[2+(m_hi-c)bit_length(p)]/X. These dominate
the original positive terms since log p≤bit_length(p).
Compare their exact rational sum to 1/H.
If it passes, for r≥1 use

    (2ρ)^{1-2^{-r}} H^{-2^{-r}}
       ≤ 2ρ · 2^{-floor(floor(log_2 H)/2^r)}

with ρ=1+(H-1)p^g/X, computed rationally, and
floor(log_2 H)=H.bit_length()-1. For r=0 return the conservative
bottom bound. None means the stronger sufficient condition failed,
not that cancellation failed. This is a finite exact upper-bound
certificate under the same prime/base hypotheses as LK-08, even
where its floating conversion would underflow. No finite
floating observation establishes a universal theorem.

## Verdict and next lamp

LP-01 grows primary support when synchronization cost is
subdominant. LP-02 screens an arbitrary broad sector at its
common radix period. LP-03B proves an authentic four-pole normal subseries with unbounded retained breadth.
LP-03 proves an exact zero-origin normal
model with BOTH SCALAE coordinates tending to zero, without
ever dropping an old prime. LP-04/05 establish a new uniform
cross-kick Gram and selective carried-state cancellation bound
for the literal four-pole law. The absolute harmonic and
TARGET PS remain OPEN: the selected state frequencies move
with lag, and the literal broad conductor has not been screened.

Next lamp: source-derived upper bounds on the contraction of
literal primary breadth at lags that keep the full joint
character, rather than merely the order of the old deck.
Compare short-period prime cohorts (shared ordinal orders),
the exact compensator bank, and the moving Talisman phase;
the locked seed must fail at a named hypothesis. Do not replace
LP-5's fixed a by the moving vector without a new proof.
