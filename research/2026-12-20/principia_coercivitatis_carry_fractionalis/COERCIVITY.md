# Native signed fractional carry coercivity: Chebyshev origami and the prime wavefront

## SCC-01. The two Chebyshev ladders, with their orientations

Use the authenticated four-pole force, not a new random digit process:

    r(j) = 4/(8j−7) − 2/(8j−4) − 1/(8j−3) − 1/(8j−2),
    U_0 = 0, U_n = 16 U_(n−1) + r(n),
    U_n = 16^n α − s_n, α=π/16, 0<s_n≤1/[(8n+1)(8n+2)].

All other native lane/carry/seam data remain retained as in TZ-01
and FCR-01. For fixed integer h≠0 define W_nm=e(h(U_m−U_n)).
Its exact signed affine orientation law is

    W_(n+1,m+1) = e(h(r(m+1)−r(n+1))) W_nm^16.           (1)

Here e(t)=exp(2πit). With W=X+iY, real and imaginary coordinates
of the power are (T_16(X), Y U_15(X)), where T and U are first
and second kind Chebyshev polynomials (these U polynomials are
not the arithmetic lift U_n). Rotate through the actual signed
source angle afterwards. More generally W^(a) has coordinates
(T_a(X), Y U_(a−1)(X)) for positive integer a. Reflection of the
imaginary coordinate commutes with the power but reverses the
source-rotation orientation; cosine alone cannot carry (1).
This is the raw PL-01 affine Chebyshev law at a fixed character.
Store the unwrapped rational difference and the complete
source-derived marks; the unit-circle state alone does not
reconstruct windings nor the separate C/D lanes.

A SECOND Chebyshev ladder occurs in temporal Fourier variable t,
not the arithmetic phase angle in (1). Let x=cos(2πt),
L=2^j, C_j(t)=T_(2^j)(x). Under a dyadic temporal fold,

    C_(j+1) = 2 C_j² − 1,
    K_1=1, K_(2L)=K_L (1+C_j)/2,
    E_L = ∫ K_L (1−C_j)/2 dμ_N.                          (2)

Here μ_N is FCR's positive temporal spectral measure of the
actual phase path, K_L(t)=|L^−1 Σ_(a<L)e(at)|², D_L=∫K_L dμ_N.
Factor the length-2L geometric sum into its two consecutive
length-L sums to prove (2). Thus every detail filter is

    [(1−T_(2^j)(x))/2] Π_(i<j) [(1+T_(2^i)(x))/2].

This is a literal generalized Chebyshev recursive origami of
integer intervals, with exact split-energy conservation.
The temporal filters are even in t, so need not reconstruct
phase. The lossless triternion parent/detail lift FCR-02
carries the signed complex detail and signed central interaction
separately; keep them, and the original mark/overflow mask.
Formula (2) is the energy of that projection, not a substitute
for it. Equating the two variables x and X would confuse
temporal Fourier frequency with the arithmetic pair angle.

## SCC-02. Prime persistence before the shell and births within it

For integer N, use shell I=[N,2N), and prime bank

    B_N = {p prime: 4N<p≤16N−11, p≡1 mod4}.

Every p in B_N occurs as exactly ONE literal selected forcing
pole denominator through clock 2N−1. Indeed p≡1 or 5 mod8;
2p≡2, 3p≡3 or 7 mod8, neither is in the four pole residue
classes (1,4,5,6), and 4p>16N. No pole denominator repeats.
Let j_p be the unique time (p=8j_p−7 or 8j_p−3) and c_p its
literal numerator (4 or −1). Also p²>16N for N≥1. Define the
marked residue a_p(n)=pU_n mod p in F_p (rational denominator
after multiplication prime to p). Direct recurrence gives

    a_p(n)=0 if n<j_p,
    a_p(n)=c_p 16^(n−j_p) mod p if n≥j_p.                (3)

Thus for every n in the shell, all p in the older bank
4N<p≤8N−3, p≡1 mod4, are ALREADY ACTIVE; they remain active
through the entire shell. The younger p in a time interval
(a,b]⊂I have exactly those addresses 8a+1≤p≤8b−3,
p≡1 mod4. PL-02 uses these younger births for separated pairs;
(3) revives the older bank to handle close times.
This statement is for the selected sum forcing. Other lanes
have their own rational residues, and may possess cancelling
components at even multiples of p. We do not infer their
marks from (3) alone or discard them.

Let n_1<...<n_k in I, 1≤k≤K fixed, with integer coefficients
c_i nonzero, |c_i|≤15 (not the pole numerator c_p). Mark

    A_p = Σ_i c_i a_p(n_i) mod p, S={p∈B_N:A_p≠0}.

For the suffix beginning at b=n_l, put
P_l=Σ_(i≥l)c_i16^(n_i−b). It is a nonzero integer: its highest
nonzero digit dominates the lower coefficients in absolute
value, since 15 Σ_(a<m)16^a=16^m−1. Also

    |P_l| ≤ 15 K 16^(n_k−b).

For older p active at all n_i, A_p=c_p16^(n_1−j_p)P_1 mod p.
For young p with j_p∈(n_(l−1),n_l], the same factorization
holds with P_l and n_l. Each bad prime in the chosen register
bank divides that NONZERO integer, so the sum of its logs
is at most log |P_l|. This is exact prime coupling of a signed
multitime phase combination, not an assumption of independence.

## SCC-03. Uniform sparse prime survival, even at microscopic separations

Use solely the standard fixed-modulus PNT-AP
θ(x;4,1)=x/2+o(x), where θ sums log p over p≡1 mod4.
For an explicit unconditional source see Bennett, Martin,
O'Bryant and Rechnitzer, "Explicit bounds for primes in arithmetic
progressions", Illinois J. Math. 62 (2018), 427–532, theorem 1.2:
https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf .
This is the same classical input used in RAD-05 and PL-02.
All o(N) errors in intervals with endpoints in [4N,16N]
are uniform (bound the remainder at each endpoint by o(N));
endpoint rounding costs O(log N). All finite checks below are
exact and do not depend on where this asymptotic becomes effective.

Set δ=2^(−K−1). For a gap g=n_l−n_(l−1) let
T=n_k−n_l be the subsequent span. Two cases:

* Some gap has g≥T+δN. Select that suffix and its intervening
  young prime bank. Its log mass is 4g+o(N). Removing primes
  dividing P_l consumes at most T log 16+log(15K), leaving
  ≥(4−log16)T+4δN−o(N).
* If no gap qualifies, step backward from the last time: the
  total span obeys T_new<2 T_old+δN at each gap. Thus
  n_k−n_1<(2^(k−1)−1)δN<N/4 (for k=1 span=0).
  Use the older bank of log mass 2N+o(N); bad primes cost
  ≤(N/4)log16+log(15K), leaving a positive linear mass.

Consequently, uniformly in **all** choices of distinct times,
coefficients and their signs in this class, eventually

    Σ_(p∈S) log p ≥ 2δ N.                               (4)

No minimum temporal spacing. For K=4, δ=1/32. For k=1 the
older-bank proof applies. The constant is deliberately weak,
and the finite certificate directly computes (3), not a
claim that (4) already holds at its test sizes.

For a growing integer h with log |h|≤δN/2, remove p|h at
additional cost ≤δN/2 (fixed h automatically qualifies).
In particular (4) proves the actual raw zero-seeded phases
have NO nontrivial bounded-coefficient relation modulo 1:
h Σ_i c_i U_(n_i) is not integral. In fact its reduced
denominator contains every surviving p, an exponential product.
For K=2 this yields distinct h-phase points across every
sufficiently large shell, improving RAD-05's collision count;
for K=4 it yields exact four-time/Sidon separation: the
unordered h(U_n+U_m) mod 1 (including repeats) are distinct.
More generally use K=2r and r≤15 for relations of two multisets
of r times. These are selected arithmetic height/identity
theorems, NOT bounds on their real closeness or Weyl means.

Example scope: at coefficient 16 the polynomial nonvanishing
argument fails (16*16^0−16^1=0), so older prime marks of
16U_n−U_(n+1) cancel identically. The literal rational source
rotation r(n+1) still matters, and the full Galois law is not
an independent random walk of phases.

Corollary: take any integer multiple P of the raw shell phase
denominators (e.g. lcm(1,...,16N)). Exact finite frequency
orthogonality at sufficiently large N yields, if W(a)=
N^−1 Σ e(ahU_n),

    (1/P) Σ_(a=0)^(P−1)|W(a)|² = 1/N,
    (1/P) Σ_(a=0)^(P−1)|W(a)|⁴ = (2N²−N)/N⁴.            (5)

Expand and count identical ordered pairs, and equal
multisets of two elements. More generally the 2r-th moment
for fixed 1≤r≤15 counts equal r-multisets exactly, divided
by N^(2r). This is the full-period average, not selected h.
It depends on literal prime persistence, not normality.

## SCC-04. Fixed-character conditional prime-label cancellation

Now keep h FIXED (or in the exponential aperture of SCC-03),
and vary only the declared Galois prime registers. Let
Q=lcm(1,...,16N); p∈B_N has valuation one in Q. CRT splits
the p-primary component a_p(n)/p of U_n (mod 1) uniquely from
a complementary rational of denominator prime to p.
For u_p∈F_p^× define

    U_n(u)=U_n+Σ_(p∈B_N)(u_p−1)a_p(n)/p (mod 1),
    z_n(u)=e(hU_n(u)).                                   (6)

The literal choice u_p=1 for all p is the actual phase.
These are genuine root-of-unity conjugates, holding other
prime components fixed. Conjugate records are **not** asserted
to satisfy the original real force. All normalized counting
measures here are on these finite unit-register products, not
on arithmetic times, characters h or random BBP digits.

Freeze any subset F with Σ_(p∈F)log p≤δN/2, at arbitrary
unit values, and average other labels independently. For a
nontrivial sparse product Z=Π z_(n_i)^(c_i), exact averaging
of the p-coordinate gives 1 if p|hA_p, and −1/(p−1)
otherwise, multiplied by the retained complementary phase.
This follows from Σ_(a mod p)e(a/p)=0 and removal of the zero
residue. On every unfrozen surviving p the modulus is
1/(p−1). By (4), the log mass of unremoved primes is at least
δN after paying log|h| and the frozen budget. Furthermore
Σ_(p∈B_N) log(p/(p−1))=O(1) (there are ≤16N integers and
p>4N). Uniformly for every frozen assignment,

    |E[Π z_(n_i)^(c_i) | u_F]|
           ≤ exp(−δN+O(1)).                            (7)

Balanced combinations are identically 1, not falsely bounded
by (7). In particular distinct time pairs and nonbalanced
four-time products have exponentially small conditional means
at fixed h. This is stronger than PL-03's macroscopic
pair estimate in aperture and extends to sparse signed
interactions. It is not a pointwise selected-character
upper bound. The finite uniform measures are not the empirical
conditional digit laws of TZ; both projection types retain
their own labels.

## SCC-05. The all-scale fractional Green coefficient

Fix 0<γ<1/2, q=2^(2γ)∈(1,2). Extend a shell signal z by zero.
FCR-04 gives M=Σ_(j≥0) q^j (D_(2^j)−D_(2^(j+1))).
Since D_L=O(N/L) at L≥N for unit inputs and q<2,
summation by parts across the full infinite tail gives

    M = D_1 + (1−q^−1) Σ_(j≥1) q^j D_(2^j)
      = (1/N) Σ_(n,m∈I) g_(|n−m|) z_n conjugate(z_m),   (8)
    g_d = 1_(d=0) +(1−q^−1) Σ_(j≥1,2^j>d)
                      q^j (2^−j−d 4^−j).

The coefficient originates from the exact number of padded
windows containing the two times. No overflow term omitted.
For d≥0 choose j0≥1 minimal with 2^j0>d. Then

    g_d=1_(d=0)+(1−q^−1)[
          (q/2)^j0/(1−q/2)−d(q/4)^j0/(1−q/4)].
    g_0=1/(2−q)=:κ_γ, g_d≥0,
    g_d ≤ C_γ(1+d)^(2γ−1).

For d≥1 the two geometric series come from actual positive
kernel coefficients, so no subtraction sign ambiguity.
The row-sum bounds are Σ_(d<N)g_d=O_γ(N^(2γ)) and
Σ_(1≤d<N)g_d²=O_γ(1), O(log N), or O_γ(N^(4γ−1))
according as γ<1/4, γ=1/4, γ>1/4. This exhibits the genuine
long-range temporal kernel in the weighted Chebyshev fold
basis. It is not the source fractional Mellin transform of CT.

## SCC-06. Conditional all-scale fractional concentration theorem

Use (6) with unit labels, fixed h and the hypotheses of
(7) for K=4; choose δ=1/32 and call ε_N=exp(−δN+O(1)).
Let R=M−κ_γ; by (8) it consists exactly of off-diagonal terms.
For every admissible frozen assignment (including none),

    |E[R|u_F]| ≤ C_γ N^(2γ) ε_N.                        (9)

For the second moment expand |R|². The product for two
ordered off-diagonal pairs (n,m),(a,b) is
z_n conj(z_m) conj(z_a) z_b. After collecting repeated
time labels, coefficients have magnitude ≤2. It is balanced
iff (n,m)=(a,b) (n≠m,a≠b). Thus by (7) the diagonal
in this quadratic pair index contributes exactly
2/N² Σ_(d=1)^(N−1)(N−d)g_d², and every other term is
exponentially small in modulus. The result is

    E[|M−κ_γ|²|u_F]
        ≤ 2/N Σ_(1≤d<N) g_d² + C_γ N^(4γ) ε_N
        = O_γ(v_γ(N)),                                  (10)

    v_γ(N)=N^−1,             0<γ<1/4;
           (log N)/N,        γ=1/4;
           N^(4γ−2),         1/4<γ<1/2.

Constants and asymptotic threshold may depend on h and γ;
uniform in all admissible frozen labels. In particular,
even after paying the permitted low-order selection
information, the entire infinite fractional potential
concentrates around the white-temporal-noise value κ_γ.
The conditional probability (fraction of label choices)
of |M−κ_γ|>a is at most C_γ v_γ(N)/a². For a fixed
threshold bigger than κ_γ, almost every label at this aperture
has bounded M, hence the finite weighted coarse-tail law
D_L≤M L^(−2γ), and |W_N^*(h;u)|≤C N^−γ.
No infinite random sequence across N has been specified.

This is a genuine all-scale fixed-h **ensemble** coercivity
and a conditional concentration result, rather than FCR-08's
growing-h average. The arbitrary frozen assignments are
stronger than an unconditioned mean. It still is not
M(N,h;1)≤C. The chosen prime labels are not sampled from
this conditional law by any theorem about the actual orbit.

FCR-06's source-relative transport applies at the actual
label if one derives a comparable estimate there. FCR-05's
reverse-martingale comparison also applies to actual truncated
pure digit paths, with its mask and summable innovation.
It cannot be applied to conjugated raw rational phases as
if these were pure digits of the same globally anchored
BBP recurrence. Thus (10) is a bound on the fractional
signed fold itself, and conditional selected carry closure
is precisely still needed.

## SCC-07. Pointwise elimination of low prime interactions

Use the finite commuting coordinate averages P_p of PL-04
on B_N. For A⊂B_N let

    R_A = Π_(p∈A)(I−P_p) Π_(p∉A)P_p R.
    R = Σ_A R_A.                                       (11)

All equalities are exact pointwise. If log Π_(p∈A)p≤δN/2,
then (9) bounds the second product uniformly at every
assignment of the remaining labels, including literal 1.
Apply ||I−P_p||_∞≤2. Summing over such A costs at most
Σ_A2^|A|=3^|B_N|. The PNT-AP also gives
|B_N|=O(N/log N) (or divide the log-mass upper bound by
log(4N)). It follows that

    ||Σ_(A:log Π p≤δN/2) R_A||_∞
         ≤ C_γ N^(2γ) exp(−δN+o(N)).                   (12)

This is a pointwise statement including the selected zero
origin, for the entire fractional kernel including terminal
overflow. It uses a single common prime bank across all
pair scales, unlike per-pair macroscopic PL-04. For example
all |A|≤ floor(δN/[2 log(16N)]) are eliminated.
The log-product threshold, not a generic feature rank,
defines which components are included. The high-order
complement retains signed phases and need not be positive.
Orthogonality in the ensemble and (10) give small aggregate
L² norm of R_A's, but evaluation at one selected label is not
a bounded dimension-free operation. A large high-order
value at the selected label is compatible with (12).
No discard of this complement is licensed.

**The exact weaker tail, not just the stronger fractional moment.**
Apply the same argument to D_L−1/L before summing any scales.
Its off-diagonal quadratic coefficients are
g_d^(L)=(L−d)_+/L² for d>0. Their normalized double sum is
at most 2 Σ_(d≥1) (L−d)_+/L² <1, including overflow.
Thus uniformly in EVERY integer L≥1,
    
    |E[D_L−1/L | u_F]| ≤ ε_N,
    E[|D_L−1/L|²|u_F] ≤ 2/(NL)+ε_N.

For the variance, Σ_(d≥1)(g_d^(L))²≤1/L, and off-pair terms
use (7). The pointwise low-interaction sum of D_L−1/L
has supremum ≤exp(−δN+o(N)), uniformly in L. Define
H_(N,L) to be its complementary high-order sum evaluated at
the authentic labels 1, with the SAME global bank/threshold
as (12). Therefore

    D_L(N,h) = 1/L + H_(N,L) + O(exp(−δN+o(N)))          (13)

uniformly in L. H_(N,L) is real but signed, not an energy by
itself. In every time-first cluster along N_i,
    
    μ({0}) = lim_(m→∞) lim_(i→∞) H_(N_i,2^m).

The inner limits exist along the cluster by (13) and the
continuous K_L. This explicitly eliminates all low-order
prime interactions from the exact weakest zero-atom target,
not only from the stronger weighted moment. For all clusters
the equivalent open selected condition is
lim_(m→∞) limsup_N H_(N,2^m)=0. The shadow below has inner
limit 1−1/L for every fixed L. Even a logarithmically slow
decay of the authentic high-order tail would suffice for
TZ-X without requiring a fractional power rate.

## SCC-08. Origin-selection crucible, and the exact remaining arrow

For every N use the *same* four-pole force but a rational
changed seed σ_N. This is a hostile experiment, not an
alternative solution with U_0=0. Let M0=4N+8, X=16^(-M0)U_M0,
and let g be the least multiple of 16^-N at least X.
From the exact tail bound α=X+16^-M0 s_M0.
Take Q0=1+16^(M0) lcm(1,...,16N), coprime to each bank prime,
and σ_N=ceil(Q0(g−X))/Q0. Then

    0≤σ_N≤16^-N+1/Q0,
    |α+σ_N−g| ≤16^-M0 s_M0+1/Q0.

The shadow U'_n=U_n+16^n σ_N has the original forcing,
full ordered affine Chebyshev law, and **identical bank
residues** pU'_n mod p=pU_n mod p for all n. In fact all
bank-sparse tests (4), conditional prime-trace (7) and
moment bounds (9)–(12) apply unchanged to the shifted
record: the complement phase changes but the local factors
do not. Use the lcm enlarged by Q0 for the shadow's rational
conjugates. Both lanes can be retained with the selected seed
shift (add σ_N/2 to each original lift, leave contrast
unchanged); this is a marked altered initial condition,
not a fictitious zero-origin source.

On n∈I, 16^n g is integral, so distance of U'_n to that
integer is O(N^-2+16^(2N−M0)). Therefore the literal shifted
fixed-h phases are uniformly 1+O_h(N^-2), and
|W_N^*(h;1,shadow)|→1. All temporal correlations at fixed
lag tend to 1, and in this triangular shell family μ→δ_0.
By FCR-04's terminal bound E_L≥A/(8L) for L≥2N,
A=|Σ z|²/N=N(1+o(1)), choose dyadic 2N≤L<4N:

    M(N,h;1,shadow) ≥ c_γ N^(2γ).

Upper support estimate gives matching O_γ(N^(2γ)).
Hence a selected atom-size large fractional energy is
compatible with exponentially small conditional low-order
prime terms and concentrated ensemble energy. The missing
high-order contribution in (12) is at least c_γ N^(2γ)
at these distinguished shadow labels. A full-period
identity or exact prime relation exclusion also survives.

Shadow seeds depend on N and violate literal zero initial
authentication; no fixed changed rational seed normality
claim. They separate origin-sensitive selection from
source-force/prime-support invariants. FCR-07's fixed smooth
rival changes the force, a different obstruction.

For the authentic origin, the exact, stronger sufficient
next lamp is a uniform bound on the selected high-order
sum in (11), or its positive part, since the constant
κ_γ and low-order portion are bounded. This is a reduction,
not a proved inequality: in fact for this M it is equivalent
to bounded selected M once (12) is known. The weakest
prior goal remains time-first tight signed detail tails.
## SCC-09. Full active-support dominance and the endpoint origami ledger

One can sharpen the remaining high-order sum without assuming
the origin is equidistributed. Let Z_nm=z_m conjugate(z_n) at
the Galois labels, n<m, fixed h. Define
S_nm={p in B_N : h(a_p(m)−a_p(n)) !=0 mod p}.
For p in this set put
χ_p(u)=e(h u_p (a_p(m)−a_p(n))/p). There is a complementary
unit phase C_nm, independent of all these labels, such that
Z_nm=C_nm Π_(p∈S_nm) χ_p. Every inactive label acts trivially.
The component of this product indexed by its ENTIRE active
support in (11) is exactly

    Z_nm^top = C_nm Π_(p∈S_nm)(χ_p+1/(p−1))
             = Z_nm Π_(p∈S_nm)(1+conj(χ_p)/(p−1)).       (14)

This is the product of centered prime characters, with the
complementary signed phase intact. It is not a product of
positive moduli. Bound the difference by expansion of the
product and triangle inequality:

    ||Z_nm^top−Z_nm||_∞
      ≤ exp(Σ_(p∈B_N)1/(p−1))−1 = O(1/log N).          (15)

The final rate follows from |B_N|=O(N/log N), p>4N.
In fact the sum of the supremum bounds of EVERY non-top
component of this particular pair is ≤
Π_p(1+2/(p−1))−Π_p(1+1/(p−1))=O(1/log N):
one factor is an averaged modulus 1/(p−1), the other is
a centered-factor norm ≤1+1/(p−1). This stronger
pointwise absolute remainder includes high-order but
non-top terms; it is not just the low-order projection.
Every top component lies above the threshold of (12)
for sufficiently large N, by (4) (for K=4).

For D_L the normalized absolute off-diagonal coefficient
mass is <1 for ALL L. Hence uniformly in L, at literal labels,

    D_L = 1/L + (2/N) Re Σ_(N≤n<m<2N)
                      (L−(m−n))_+/L² Z_nm^top(1)
                + O(1/log N).                           (16)

For M the corresponding error is O_γ(N^(2γ)/log N),
not asserted to vanish. The unweighted zero-atom criterion
requires only (16). Crucially, a pair's full active support
in the microscopic/logarithmic aperture has a triangular
description. For Δ=m−n and p with birth≤n, the marked
difference is c_p16^(n−j_p)(16^Δ−1) mod p. For birth in
(n,m], it is c_p16^(m−j_p); for later birth it vanishes.
If 16^Δ−1<4N and |h|<4N, *all* primes active by m are
nonzero. Thus in particular for fixed L once N is large,
or 16^(L−1)≤4N, the active support for EVERY term of
(16) is exactly the birth prefix B_(≤m), regardless of n.
Group the signed sums by endpoint:

    S_m(L,h) = Σ_(1≤d<L, m−d≥N)
                  (L−d)/L² Z_(m−d,m)^top(1),
    D_L = 1/L + (2/N) Re Σ_(m∈I) S_m(L,h)
                 + O(1/log N).                          (17)

Each group lies entirely in the single prime interaction
space B_(≤m); endpoints with identical activated banks
are in the same space, and a new pole birth changes it.
For the DECLARED ensemble these different support spaces
are orthogonal. This is an exact chronological filtration
of the highest-order contribution, not an independence
statement across chronological increments. The actual
orientation in each term is propagated by (1); digit and
central seam details, and the marked zero-origin identity,
remain in the underlying history. A sign-free sum of
|S_m| would erase precisely the cancellation at issue.

For time-first clusters the weakest missing bound is now
on the signed real endpoint sum (17), then L→∞ dyadically.
For a chosen moving L in the logarithmic aperture, (17)
also gives a finite selected shell-bias bound through
LL-01b; decay along one moving L does NOT itself exclude
the time-first atom (FCR-04 coherent blocks). Full-support
dominance (15) proves a limitation as well: simply
eliminating non-top components cannot resolve the selected
phase, which lives almost entirely in the centered product
of active prime registers. The wrong-origin shadow of SCC-08
keeps these supports and still forces D_L→1 for fixed L.
A new estimate must use the global zero-seed boundary and
the actual signed Chebyshev-carried endpoint interaction,
not the mere size of the prime product.

## Verdict

Any claim that ensemble probability, exact noncollision,
Chebyshev recurrence, or low-order projection alone solves
this is refuted by the shadow. A genuine new source-sensitive
estimate would control high-order interaction before the
selected label evaluation using the literal global origin
and full signed arithmetic history. An equivalent rewording
of normality or merely recovering the exact source is not
a bound. No mathematical impossibility claimed.

Novelty tax: classical Chebyshev and finite group projections,
PNT-AP and dyadic energy identity are acknowledged. The new
local derivations are uniform old/young sparse denominator
survival, its fixed-character four-time conditional trace,
all-scale fractional quadratic coefficient and conditional
variance, and their exact high-order/anchor firewall. Actual
zero atom, pi normality, RH, Collatz and physical metric
identification remain OPEN; no such result is announced.
