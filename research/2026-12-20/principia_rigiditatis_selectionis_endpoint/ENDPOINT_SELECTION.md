# Native Chebyshev endpoint-selection rigidity

## ES-01 — Exact signed transport of the entire fold

The original source remains unchanged. With e(t)=exp(2πit),
write the selected lift and the contrast lift as X_n, with

    X_n=16 X_(n−1)+r(n), X_0=0,
    X_n=16^n α−s_n,
    s_n=∫_0^1 x^(8n) w_p(x) dx.

In the selected channel p=2, w_2=S=(1−x)H; in the contrast
p=1, w_1=D=gH, with H=1/[(2−x²)(x²−2x+2)],
g=1−x²+x³/2. These are the TZ/RAD/LL source axes,
not arbitrary tilted weights. Both lanes, original C/D lifts,
winding and cross-lane carries are retained. We will also use
the same tail formula with altered seed ONLY as a marked control.
At the actual endpoint x=1, w_p(x)=(1−x)^(p−1)
(c_p+O(1−x)), c_2=1, c_1=1/2; globally the quotient
w_p/(1−x)^(p−1) is bounded above and below by positive constants.
In particular s_n≤C n^−p and

    0<s_n−s_(n+1)≤C n^(−p−1).

The latter follows by inserting 1−x^8≤8(1−x) and evaluating
a beta integral. Consequently 0<s_n−s_(n+d)≤C d n^(-p-1).
These bounds hold for n≥1, d≥1. All constants below may depend
on fixed p and fixed h≠0, not on N.

On I=[N,2N), use z_n(h)=e(hX_n) and zero padding; D_L and
M_(N,γ) are FCR/SCC's window and fractional energies. A
general positive even quadratic coefficient kernel k_d has

    Q(N,h;k)=(1/N) Σ_(n,m∈I) k_|m−n| z_m(h)conj(z_n(h)).

For D_L, k_d=(L−d)_+/L². For M, k_d=g_d of SCC-05,
including its exact terminal overflow. The orientation in
these complex products is retained; only pairs (n,m) and
(m,n) are conjugate and combine in the real self-energy.

For integer a≥0 the true signed Chebyshev power satisfies

    X_(n+a)−16^a X_n=16^a s_n−s_(n+a).
    
The difference of this correction at n and n+d has modulus
≤16^a(s_n−s_(n+d)), since the tail increment after shift
is positive and no larger. Thus for n,m in the shell

    |z_m(16^a h)conj(z_n(16^a h))
          −z_(m+a)(h)conj(z_(n+a)(h))|
      ≤ C|h|16^a |m−n| N^(−p−1).                     (E1)

The common arithmetic orientation is the PL/SCC
(T_16(X), Y U_15(X)) followed by source rotation, not
a cosine-only substitution. The signed sum (E1) is
the Chebyshev coboundary between two harmonics.

For shift a, each fixed d has at most 2 min(a,N−d)
boundary terms in comparing the lag correlation of
the shell and its shift. Pair diagonals agree exactly.
Combining with (E1) bounds the signed difference of Q:

    |Q(N,16^a h;k)−Q(N,h;k)|
      ≤ (4a/N) Σ_(1≤d<N) k_d
            + C |h|16^a N^(−p−1) Σ_(1≤d<N) d k_d.    (E2)

All coefficients here are nonnegative; for real signed
kernels use absolute values of k_d. For D_L,
Σ k_d≤1/2 and Σ d k_d≤C min(L,N), hence uniformly in L

    |D_L(N,16^a h)−D_L(N,h)|
       ≤ 2a/N+C|h|16^a min(L,N) N^(−p−1).             (E3)

For M, use SCC-05's g_d≲(1+d)^(2γ−1). For fixed
0<γ<1/2 obtain

    |M_(N,γ)(16^a h)−M_(N,γ)(h)|
       ≤ C_γ [a N^(2γ−1)+|h|16^a N^(2γ−p)].          (E4)

This is an unconditional actual selected signed cancellation
of the entire Chebyshev difference, including all scales.
For a≤(p−2γ−ε)log_16 N the absolute difference goes to zero,
even if either potential is unbounded. No use of the
Galois ensemble, stationary digit independence, or missing
selected estimate. The same transport holds for any
homogeneous change of the seed: therefore it is not yet
origin selection. Linear combinations of harmonics whose
coefficient sums vanish on each radix-power chain cancel
by these bounds; an isolated primitive character is not
such a combination. In particular this does not assert
M(h) is bounded or the endpoint sum at one h is small.

## ES-02 — A discrete nonstationary phase lemma with explicit orientation

Let f(n) be any real function on consecutive integers of
a window J and one additional endpoint. Suppose its
increments (or their negatives) a_n have one sign, are
monotone, and 0<b≤a_n≤1/2. Then

    |Σ_(n∈J) e(f(n))| ≤ C/b.                           (E5)

Proof: for positive increments put
u_n=1/(1−e(a_n)); e(f(n))=u_n(e(f(n))−e(f(n+1))).
Summation by parts bounds the sum by two endpoint values
and total variation of u_n. Since
u_n=1/2+(i/2)cot(πa_n), its imaginary part is monotone
and its norm and variation are O(1/b) by |sin(πa)|≥2a.
Negative increments are handled by complex conjugation.
No unverified exponential sum theorem is imported.
In normalized form also use the trivial bound 1.

For fixed k≥0 and integer ℓ≥1, write
R_k(n)=∫x^(8n)(1−x^(8ℓ))^k w_p(x)dx.
Its reflected difference R_k(n)−R_k(n+1)>0 is decreasing
and comparable to n^(−p−k−1) on n≥1 (constants may depend
on p,k,ℓ). The comparability follows from global positive
bounds on w_p/(1−x)^(p−1), 1−x^a between 1−x and a(1−x)
for fixed positive integer a, and exact beta integrals.
The asymptotic is

    R_k(n) = b_(p,k) n^(−p−k)+O(n^(−p−k−1)),
    b_(p,k)=c_p (8ℓ)^k (p+k−1)! /8^(p+k).

Indeed the integrand weight is
(1−x)^(p+k−1)[c_p(8ℓ)^k+O(1−x)] uniformly, so use
∫x^(8n)(1−x)^(v−1) dx=(v−1)!/Π_(j=1)^v(8n+j).
For k=0 the constants are b_(2,0)=1/64, b_(1,0)=1/16.

## ES-03 — Selected source-slip cancellation (no prime averaging)

Define the actual Chebyshev source-slip word with a
k-th signed finite difference and radial gap d≥1:

    A_(n,d,k)=Σ_(j=0)^k (−1)^j binom(k,j)
                  (X_(n+d+jℓ)−16^d X_(n+jℓ))
              =16^d R_k(n)−R_k(n+d).

This is EXACT, by the true recurrence and the binomial
factor under the moment integral. The homogeneous anchor
term cancels. The phase is a product of actual oriented
integer-power characters, never a separately fitted path.

Put v=p+k and λ=16^d/N^v. All the positive increments
A_n−A_(n+1) decrease in n, since their integral has the
nonnegative factor 16^d−x^(8d); across I they are
comparable to λ/N uniformly in d≥1 (bounded ratio
15/16≤(16^d−x^(8d))/16^d≤1). Thus for fixed h and
λ=o(N), (E5) gives

    |(1/N) Σ_(n∈I) e(h A_(n,d,k))| ≤ C min(1,1/(|h| λ)).
                                                               (E6)

In particular d in the polynomial supercritical aperture
N^ε≤16^d/N^v≤N^(1−ε), 0<ε<1/2, gives O(N^−ε).
For λ→λ0≥0 finite, the uniform asymptotic of R_k gives
the Riemann limit

    (1/N) Σ e(h A_(n,d,k))
           → ∫_1^2 e(h b_(p,k) λ0 t^(−v)) dt.         (E7)

When λ0=0 this limit is 1 (no dephasing); λ0>0 requires
d→∞, and the second R_k term is o(1). For λ→∞ with
λ=o(N), the deterministic source oscillation gives
cancellation by (E6), not a density-of-decimal assumption.
The derivative-crossing regime λ≈N or more is NOT covered.
This is a newly derived fixed BASE character cancellation
of a signed two-rate mixed endpoint word, not the original
single-character pair z_m(h)conj(z_n(h)). The moving
power 16^d is load-bearing. It is shared by wrong seeds
because its homogeneous part cancels.

## ES-04 — Aligned Chebyshev forecasts: sparse selected-time Gram law

Fix 0<ε<1/2 and fixed h≠0. In the p-channel declare the
integer aperture

    A_N={a≥1: N^ε≤16^a/N^p≤N^(1−ε)}.
    
Its cardinal M is (1−2ε)log_16 N+O(1) and tends to infinity.
Let B=max A_N, for N sufficiently large, and align every
forecast at the SAME endpoint n+B:

    v_a(n)=e(h16^a X_(n+B−a)),     a∈A_N∪{0}.
    v_0(n)=e(h X_(n+B)).
    
The same construction is available for a wider growing
aperture with λ_min→∞, λ_max=o(N) and card A times
λ_min^−1→0. We state the polynomial version to fix rates.

In v_b conj(v_a), a>b, the common homogeneous endpoint
phase cancels exactly, leaving the signed source-only
phase with magnitude given by
L_ab(n)=16^a s_(n+B−a)−16^b s_(n+B−b).
Its negative discrete increment is positive in the sense
L_ab(n)−L_ab(n+1)>0, strictly decreasing, and comparable
to 16^a N^(−p−1), uniformly throughout I. To see this,
factor in the integral x^(8(n+B−a)) times
(16^a−16^b x^(8(a−b))) w_p(x) (and 1−x^8 for the
increment). The bracket is between (15/16)16^a and 16^a,
n+B−a∈[N,2N+B] with B=O(log N). Thus (E5) yields on
every consecutive subwindow J⊂I of m≥1 indices

    |Σ_(n∈J) v_a(n) conj(v_b(n))| ≤ min(m,C N^(1−ε)).
                                                               (E8)

For a=b norm squared is m exactly. The bound even includes
b=0 (a>0). Hence on the whole shell the normalized Gram
matrix of these oriented forecasts has diagonal 1 and
offdiagonal O(N^−ε). By expansion, for arbitrary complex
coefficients the quadratic offdiag term is at most
C M N^−ε Σ |c_a|² (Cauchy and triangle).
Bessel's upper bound, or the same matrix estimate on the
synthesis operator and its adjoint, gives for ANY
complex test vector f on the literal N time samples

    Σ_(a∈A_N∪{0}) |N^−1 Σ_n v_a(n)conj(f_n)|²
      ≤ (1+C M N^−ε) (N^−1Σ_n|f_n|²).                (E9)

This is pointwise in the original time history: NO
frequency distribution, Galois label average, random
digits or independent prime inputs. With f=1 and shifting
each window back at cost 2B/N per mean,

    |W_N(h)|² + Σ_(a∈A_N)|W_N(16^a h)|²
       ≤ 1+O(log N N^−ε+log²N/N).                   (E10)

Each W_N is the *actual* shell mean. Thus the unweighted
mean square on the SPARSE Chebyshev ladder in the
supercritical aperture is O(1/log N). This is narrower
than LL-03's growing contiguous character average and
holds separately on the actual zero-origin trajectory
and contrast. It controls only frequencies ABOVE N^p.
A test f_n=z_n(h) also includes actual lag B correlation
at a=0 and the moving ladder (16^B−1)h at a=B together
with their aligned mixed forecasts. Equation (E9)
does not bound that one correlation without an additional
constraint. Other f choices retain the original complex
phases and give the same orthogonal budget.

## ES-05 — All-padded-window sparse dephasing, including overflow

The preceding Gram argument applies on every window
intersection J=[s,s+L)∩I, m=|J|, including truncated
windows at both ends. From (E8) the Gram on J normalized
by m has operator norm ≤1+C M N^(1−ε)/m. Apply its
adjoint to the constant 1 on J, multiply by m²/L², and
divide by M (using a∈A_N alone):

    (1/M) Σ_a |L^−1 Σ_(n∈J) v_a(n)|²
       ≤ m²/(M L²)+ C N^(1−ε) m/L².

For all integer starts, Σ m=NL exactly and Σ m²≤NL²;
empty J contributes zero. Divide the sum by N to obtain
the actual sparse fold bound

    (1/M) Σ_a D_L(v_a) ≤ 1/M + C N^(1−ε)/L.
    
Reindexing v_a gives a shifted shell at harmonic 16^a h.
Comparing shifted and original shells costs O(B/N) in
D_L, uniformly in L: same pair weights, ∑_(d>0) k_d≤1/2,
each lag correlation changes by ≤2B/N; diagonal unchanged.
Consequently

    (1/M) Σ_a D_L(N,16^a h)
      ≤ 1/M + C N^(1−ε)/L + O(log N/N)                (E11)

for EVERY integer L≥1 (cap at 1 if bound trivial).
For example L≥N^(1−ε/2) yields O(1/log N) mean
coarse-energy cancellation in this sparse character bank.
No sample or prime-label ensemble beyond this explicit
sparse-harmonic mean; (E8) is a selected-time bound.

This is genuinely stronger than a whole-shell average
because every padded window can be included before
summing. But the moving scale L must be large relative to
N^(1−ε), not fixed L before N→∞. This is not the iterated
tightness of FCR-03; next result shows the explicit
obstruction on the SAME authentic history.

## ES-06 — Slow radial modulation preserves the zero-atom target

At a∈A_N, v_a(n)=v_0(n)e(−h[16^a s_(n+B−a)−s_(n+B)]).
The correction per fixed lag j has absolute difference
≤C |h| j16^a N^(−p−1), by the positive moment increment
law. Equation (E3) (or direct transport of correlations)
therefore gives, uniformly in a∈A_N,

    |D_L(N,16^a h)−D_L(N,h)|
       ≤ 2B/N+C L N^−ε                              (E12)

for every fixed or sufficiently small growing L. The
modulation is highly oscillatory over the WHOLE shell but
its step size tends to zero. For each fixed temporal lag
j, normalized correlation coefficients differ by
O(B/N+j N^−ε), by (E1) and shifting the endpoints.
For any sequence a_N∈A_N the temporal spectral measures
at 16^(a_N)h and h consequently have the SAME weak
subsequential limits along the SAME subsequences:
trigonometric polynomials test all their fixed correlations,
and are uniformly dense in continuous circle functions.
This includes the same temporal zero atom, if one exists.
No such atom has been proved to be present or absent for
the actual pi source.

This is a rigorous obstruction to using (E10)/(E11)
to bound a fixed-h temporal atom: moving-character mean
dephasing and identical time-first local spectra coexist
on the very same source. The orders of temporal scales
in (E11) and (E12) do not overlap in a way that implies
fixed-h tightness. For any hostile resonant seed,
whole-shell mean on most moving harmonics goes to zero
while their temporal spectra converge to delta_0.
The same logic holds for the contrast and for wrong-origin
paths with the same positive tails. No loss of legal
history is involved: it is the aperture and the slow
radial drift, not a trace over prime registers.

## ES-07 — Critical radial profile, with honest limit order

In the selected or contrast channel take D_N=O(log N),
a_N≤D_N with 16^(a_N)/N^p→λ≥0.
On n∈I, the aligned phase tilt is uniformly

    v_(a_N)(n)/v_0(n)
       = e(−h b_(p,0) λ (n/N)^(-p)) + o(1).

This follows from R_0 asymptotics, the O(log N) shift,
and the vanishing unscaled tail. For λ=0 it holds even
without growing a_N. Regard v_0(n) as a step function on
[1,2], with mesh 1/N and norm 1 in L². Every subsequence
has a further weak L² cluster F(t), ||F||_2≤1, by weak
compactness of the unit ball of a Hilbert space. Tests
by the continuous phase above and convergence of the
Riemann step approximation imply exactly

    W_N(16^(a_N) h) → ∫_1^2 F(t)e(−h b_(p,0) λ t^(-p)) dt
                                                               (E13)

along such a subsequence with the stated λ; shifted
windows differ by O(log N/N). With λ=0 the RHS is the
fixed-character shell mean cluster, not assumed zero.
For λ>0 accessible from integer a_N for that subsequence,
E13 describes a Fourier profile of the SAME signed
macroscopic time density under t ↦ t^(-p). It does not
supply all continuous λ from a discrete radix orbit;
on a further subsequence the log-radix mantissa has a
limit and accessible scaled λ form a geometric grid.
The profile tends to zero as λ→∞ (elementary
Riemann–Lebesgue: approximate its integrable pushforward
density on [2^-p,1] by step functions). This holds for
every F, not only mean-zero F. It is consistent with
the high-aperture Bessel result and shows why dephasing
far from λ=0 is not an origin selector. The weak limit
F is not a replacement for temporal μ; local clusters
can carry coherent blocks even if ∫F=0. This limitation
must stay visible throughout.

## ES-08 — Stronger zero-origin crucible: all odd primary histories

SCC-08 used a different rational starting seed per shell.
We now retain literal zero start and construct ONE
infinite rational force perturbation with arbitrary
prescribed exact prefix and arbitrarily sparse changes.
It has a terminating pure anchor; the same construction
realizes any sufficiently close real anchor, including
a nearby normal number. The changes need not and will
not be a fixed analytic moment kernel.

Let n_1<n_2<... be any strictly increasing unbounded
sequence of ODD positive force addresses above an
arbitrary protected prefix. Let ε_j>0 be arbitrary,
for example ε_j=2^(-n_j²). It can additionally be chosen
<r(n_j)/2 so all perturbed forces remain positive.
Fix actual source α=Σ_(n≥1)16^-n r(n).
For any target β with |β−α|< ε_1 16^(-n_1)/2,
we construct dyadic rational changes δ_j at addresses
n_j and zero changes elsewhere such that

    |δ_j|≤ε_j,  Σ_j 16^(-n_j) δ_j=β−α.                (E14)

Start with residual B_0=β−α. Inductively choose dyadic
δ_j (density of dyadic rationals), approximating
16^(n_j) B_(j−1) sufficiently closely so that
|δ_j|≤ε_j and the remaining error

    |B_j|=|B_(j−1)−16^(-n_j)δ_j|
          < min(2^-j, ε_(j+1)16^(-n_(j+1))/2).

The previous residual bound ensures open slack for
this choice; the first input bound starts the induction.
One may also choose accuracy arbitrarily stronger or
enforce δ_j nonzero unless it is deliberately zero;
density gives infinitely many choices. Residual tends
to zero. This is a single sequence at all times,
not a horizon-dependent reinitialization. For target
dyadic β close to α (there are infinitely many), and
given the exact source rational tail enclosure,
choices can be made constructively by sufficiently
deep rational intervals; no digit oracle.

Set X'_0=X_0=0 and r'(n)=r(n)+δ_j at n=n_j.
Then for ALL finite clocks n,

    X'_n−X_n=Σ_(j:n_j≤n)16^(n−n_j)δ_j ∈ Z[1/2].

Hence for every odd prime p, the full p-primary fractional
part in Q/Z of X'_n equals that of X_n, including every
odd prime-power register, not just the large bank of SCC.
Every old/new pole residue, every prime mark identity on
the odd bank, and all sparse congruence combinations from
them are unchanged literally at all n. The exact real
unwrapped states and binary history DO change. Keep both
original lanes by adding δ_j/2 to each original forcing
at changed addresses, contrast unchanged; their odd
primary histories are unchanged too. The forcing prefix,
positivity of selected force and even force values are
exact. Any fixed-order large-n asymptotic of the source
force is preserved if ε_j is superpolynomially small;
the exact rational recurrence and real signed orientation
holds for the explicitly changed force. No assumption
that the original radial/angular moment ratio is unchanged.

The perturbed forcing has convergent series and tail
s'_n=Σ_(l>n)16^(n−l) r'(l), with s'_n→0 (uniform decay
of forcing). If ε_j superpolynomially small then tail
difference is also superpolynomially small, by geometric
sum. X'_n=16^n β−s'_n. For terminating dyadic β the
literal selected phases e(hX'_n)→1, so every fixed
temporal spectral measure converges weakly to delta_0,
and M_(N,γ)≳N^(2γ) by FCR's terminal bound.
Full trace, sparse prime congruences and every odd-place
primary component of the ORIGINAL force are therefore
insufficient, even under the exact zero start and
arbitrarily small sparse real source perturbations.
This is not a counterfeit with the literal force.

For a normal β within the same open interval, the small
tail yields normal Weyl means for all h. Dense normal
β exist: by circle orthogonality the prefix mean square
integrated over β is 1/N for nonzero h. Along N=j² these
integrals sum finitely, so Markov and the elementary
Borel–Cantelli inequality give almost sure convergence
of the prefix means to zero at squares. Adjacent squares
differ by O(1/j) in their normalized means, so all N
follow; intersect countably many h. Weyl then gives
base-16 normality and density (not needed for the
resonant obstruction). Thus this
class contains opposite selected spectral behaviors with
the identical odd-primary history. We need not construct
an oracle for normal digits to prove the dyadic case.

## ES-09 — What authenticates the native source against this surgery?

**Two-place height debt.** A nonzero dyadic rational
δ=a/2^b in reduced form with |δ|<1 requires b≥1,
a odd, and |δ|≥2^(-b). Thus b≥log_2(1/|δ|).
If additionally v_2(δ)≥−A, then |δ|≥2^(-A).
So vanishing real perturbation of arbitrarily high
precision while retaining every odd-primary part
cannot stay within a fixed binary conductor bound.
For δ_j with |δ_j|≤2^(-n_j²), nonzero changes
require new binary depth at least n_j² (in the force
difference, not silently claimed for the state after
carry cancellation). In particular the combination
of all odd-place parts plus a controlled 2-adic force
difference and a strictly smaller real error forces
δ=0 exactly. This is the actual resource paid by ES-08.
It does not prove any real statistical estimate of the
authentic path.

The selected source has an especially sharp native binary
contract: its two even-pole terms combine exactly as

    −2/(8n−4)−1/(8n−2)
        =−(3n−1)/[(2n−1)(4n−1)].

All denominators of the resulting three-term selected
force are odd. Thus r(n) and the literal X_n are 2-integral
(rational reduced denominator odd), by induction from
zero. If another raw selected state retains this binary
contract AND every odd-primary component at time n, its
difference from X_n is dyadic AND 2-integral, hence an
integer. All integer-character phases then agree exactly.
This is a precise no-information-loss clause: retaining
every odd-primary register but allowing new binary
fractional depth is NOT retaining the complete native
phase. More generally, if an altered selected state has
binary valuation ≥−B, its dyadic difference has denominator
dividing 2^B and e(hX'_n)=e(hX_n) for h divisible by 2^B.
A uniform state binary-depth bound B plus vanishing real
dyadic force defects forces those defects to be identically
zero eventually, since the difference recurrence has
v2(Δr_n)≥−B. The sharp force-height debt therefore comes
directly from native arithmetic, not an assumed probability.
This clause concerns selected sum; the separate C, D and
contrast lifts have their own even denominators, which
must not be overwritten by the selected simplification.
Again phase authentication is not statistical cancellation.

**Even-progression source selector.** Let two finite
signed Borel measures on [0,1], with no atom at zero,
generate forces by the native moment form
r(n)=∫ x^(8(n−1))(16−x^8)dν(x).
If their exact forces agree for n=2,4,6,..., then
they are the same measure (and hence same α and force
at every n). Proof: take difference dσ and multiply
by x^8(16−x^8), which is continuous and strictly
positive on (0,1]. Push it forward by y=x^16.
The even force equations are ALL polynomial moments
∫ y^k dτ=0 for k≥0, including k=0. By Weierstrass
and uniqueness of finite measures tested by continuous
functions, τ=0. The map x↦x^16 is bijective; the
weight is nonzero away from zero, so σ is supported
at zero. The no-atom hypothesis gives σ=0. With atoms
allowed, the only ambiguity is c δ_0, which affects the
n=1 force and anchor; report this degenerate boundary.
Similarly ANY infinite full arithmetic progression
n=n0+d k, n0≥1,d≥1, gives weight
x^(8(n0−1))(16−x^8) and map x^8d; if n0=1 the
ambiguity at zero is removed even without the no-atom
hypothesis. This is classical moment determinacy with
a concrete native selector. No analytic smoothness
is needed beyond the finite measure class.

The actual w_p(x)dx obeys this class. ES-08 preserves
every even force and nonzero changes at some odd force,
so it CANNOT be an alternate measure in that class
(no atom at zero; even with one, matching n=1 eliminates
it if protected). Our new hostile construction isolates
the exact extra global information that prevents it:
analytic/moment source structure across arithmetic
progressions and binary depth, not the zero anchor
or odd-prime labels alone. Discrete sparse changes with
tiny L¹ or fractional temporal error are not automatically
admissible source kernel perturbations.

## ES-10 — Odd-primary origin selection in the rational-force class

There is a stronger source discriminator that does not
need exact even-progression force readouts. A "rational
force" here means a single rational FUNCTION R(t)∈Q(t)
evaluated on the positive integer clock with no poles
there, and R(n)→0 (not merely a sequence of rational
values). The literal BBP r is of this type.

**Lemma (elementary Schur prime witness).** If a nonzero
rational function F=P/Q tends to zero at positive
infinity, express it in reduced form using integer
polynomials P,Q coprime over Q. Then Q is nonconstant.
Choose integer polynomials A,B and integer C!=0 with
AP+BQ=C (Euclidean algorithm over Q and clearing
denominators). Every prime p dividing Q(n) with
p not dividing C is a genuine denominator prime of F(n).
There is an odd such prime p at some positive n0.

For completeness, a nonconstant integer polynomial
Q has infinitely many prime divisors among nonzero
values at positive integers. If there were a finite
bank S, take n0 positive with b=Q(n0)!=0 and
M=|b| Π_(p∈S) p. For n=n0+Mt, Q(n)/b is an integer
congruent to 1 at every p∈S: the polynomial difference
is divisible by Mt, and M/b is integral and divisible
by the whole bank. For arbitrarily large positive t
the quotient has magnitude >1, so has a prime divisor
outside S, contradicting the bank. This argument also
constructs a witness outside any GIVEN finite bank
containing the factors of b: take t until magnitude >1.
Include 2 and all factors of C. A prime of the quotient
outside S divides Q(n); by Bezout it cannot divide P(n).
No PNT or conjecture used. Once a witness (p,n0) is
found, ALL positive integers n≡n0 mod p have p|Q(n),
p not dividing P(n). Thus the set of n at which F(n)
is not dyadic has lower density at least 1/p.

**Theorem (structural selection with a density witness).**
Let two rational-function decaying forces r,R have
recurrences with radix 16 and rational seeds. Write
D_n=X'_n−X_n, D_n=16D_(n−1)+(R−r)(n).
Equality of every odd-primary fractional component
of the states at a given n is equivalent to
D_n∈Z[1/2] (unique Q/Z primary decomposition).
If the forces differ, apply the lemma to F=R−r.
For every n in the witness progression at least one
of D_(n−1),D_n is NOT dyadic, since otherwise their
difference F(n) is dyadic. Each failed state can
account for at most two force failures. Therefore

    lower density{n: an odd-primary state differs} ≥ 1/(2p).

In fact the single witness prime p suffices for the
progression argument: if the p-primary components
of D_(n−1),D_n vanish, both are p-integral and so F(n)
is p-integral, contradiction. Consequently density-one
agreement of the entire odd-primary state history
forces R=r as rational functions. In fact agreement
on a density-one set separately at EACH fixed odd
prime suffices; the witness prime is fixed once the
competitor is fixed, so no simultaneous intersection
of infinitely many density-one sets is required. With literal zero
initial seeds their full unwrapped states agree at
every clock, and the phase paths are identical.
Even if the seeds differ, agreement at some clock
then implies the homogeneous seed difference is dyadic,
and after a finite radix depth their unit phases agree
exactly for every integer h. This is an authentic
origin-selector theorem using a prescribed source
class, not a statistical statement about the chosen
zero anchor. It is stronger than the ES-09 arithmetic
progression selector in this rational-function setting
as it needs only density-one primary state agreement,
not exact force values. Neither class subsumes the
other in general.

Finite discrimination: for any proposed rational-function
competitor one can compute C, a prime witness and the
arithmetic progression without knowing pi's expansion.
A rival with a long exact prefix can hide the first
mismatch far out, but if it truly differs it cannot
retain the odd-primary history on a density-one set.
The ES-08 construction instead retains every odd-primary
state at every n while changing forces on a density-zero
set: it is necessarily NOT a single decaying rational
function. This pins down a sharp model-class firewall.
It does not infer an upper bound on selected signed
endpoint coherence from the uniqueness of the actual
force.

## Verdict and remaining arrow

We proved actual signed all-scale Chebyshev coboundary
cancellation (E4), a fixed base-character source-slip
theorem (E6), a selected-time sparse moving-character
and all-window Gram/Bessel bound (E10/11), and matching
weak-temporal transport (E12). This is a new direct
source-time arithmetic cancellation mechanism, not
an average over the prime-label ensemble. The exact
same history shows why the result does not transfer
to the original fixed h: endpoint atom invariance
survives the supercritical dephasing. ES-08 additionally
shows that authentic zero start and the entire odd-prime
record do not solve the selector problem on a larger
rational-force class. ES-09 excludes that control under
an actual global source property and a binary aperture,
while not mislabeling source reconstruction as cancellation. ES-10
proves density-one odd-primary origin authentication within the
single rational-function forcing class with a concrete prime
witness and mismatch-density lower bound.

The actual SCC-09 endpoint criterion remains OPEN:
time first N→∞ at each fixed L, then L→∞. A next
lamp is a quantitative signed estimate on the
locally invariant/critical profile and top-support
endpoint interaction, exploiting global moment-source
identification together with actual binary/odd carry
registration. Merely forcing the moment sequence to
be the correct one, or invoking a fixed-h Chebyshev
difference, does not prove that estimate. No normality,
RH, Collatz or physical result is claimed. No novelty
claim for classical moment determinacy or Bessel;
the source-specific two-rate estimates, all-padded
sparse/transport pair and stronger origin crucible are
the new local results.
