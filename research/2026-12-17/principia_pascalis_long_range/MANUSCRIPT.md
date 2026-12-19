# PRINCIPIA PASCALIS LONGI — long-range Pascal rigidity

2026-12-17. Additive continuation of [PA #947](../principia_pascalis/README.md)
at e6bb70a34468538bd6ebaaa4ace7622b3c03fb39. No modifications to
core, archived proofs or existing tests. All headline claims remain open.

**Steelman.** The four binary cuts of the same authenticated
hexadecimal winding should have a common phase-preserving history.
Chronological activation, reciprocal prime transport and the
Chebyshev recurrence might jointly constrain its macroscopic action.
We establish an exponential exclusion of low-order prime interactions
from the long-range kernel, an actual selected narrow-contact decay
bound across all sixteen cut pairs, and a strong selection control.
The full selected macroscopic cancellation is OPEN.

## PL-01 — Exact orientation-preserving action on one carrier

(PROVED LOCAL.) Retain literal P with seed zero,
U_n=16U_(n-1)+r(n), where

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).
    x_n={U_n}, H_n=lcm(3,1,3,...,2n-1),
    a_n={H_n U_n}/H_n, C_n=U_n-a_n, v_n={C_n}.

The PA corrected inverse chart is exactly

    z_n={C_(n+1)/16}={U_n+r(n+1)/16-a_(n+1)/16}.

This formula includes integer winds. Its spatial four-cut coordinates
are the four points {s z_n}, s in E={1,2,4,8}; these are the
binary positions indexed in reverse order by PA's bits. Let

    L(t)=2[G(t)-G(2t)/4]=1/4-||t||_circle.

The identity follows by substituting the Bernoulli polynomial on
[0,1/2], then reflection. Its Fourier weights are
1/(pi²h²) for odd signed h, zero otherwise; absolutely summable,
total 1/4. In particular the kernel is 1-Lipschitz.

For u=(b+y)/2, v=(d+w)/2 with b,d in {0,1} and y,w in [0,1),
the PA signed step functions have inner product

    (-1)^(b+d)(1/4-|y-w|/2)=L(u-v).

Check b=d and b!=d separately; the identity includes seams.
Thus the full historical action including every inter-bit term is

    A_B/B³ = B^-3 Σ_(n,m in I_B) (2B-max(n,m))
                           Σ_(s,t in E) L(s z_n-t z_m).       (PL-A)

No independence or positivity of individual summands is presumed.
For any lag mask, including a restriction to n<m, and any fixed
choice of cut pairs, replacing z by x in PL-A costs at most
120 max||z_n-x_n||=O(B^-2) (s,t are positive and sum_{s,t}(s+t)=120).
Hence the full raw source can be used for long-range estimates.
In the cyclotomic ensemble below this is a comparison of the
LITERAL values only; it does not identify the rounded cofactor
of a Galois conjugate with its raw phase.

For any fixed s,t in E use the circle difference
theta_(n,m)=s z_n-t z_m mod 1 and W=e^(2pi i theta).
The two-clock transport is

    W_(n+1,m+1) = e^(2pi i delta_(n,m)) W_(n,m)^16,
    delta_(n,m)= (s q_(n+2)-t q_(m+2))/16,
    q_j=C_j-16 C_(j-1)=r(j)+16a_(j-1)-a_j.

On the raw carrier replace delta by s r(n+1)-t r(m+1). In real
coordinates (X,Y)=(cos theta',sin theta'), theta'=2pi theta,
the unrotated step is

    (T_16(X), Y U_15(X)),

where T and U are first and second kind Chebyshev polynomials
defined by cos(16u) and sin(16u)/sin(u), with continuous endpoint
values. Rotate by 2pi delta afterwards. Iterating implements the
general affine Chebyshev phase law, including its orientation.
The squared deficit 2(1-X) alone cannot retain the signed path.
The primitive odd harmonics of L are T_|h|(X) in this chart;
the signed kernel sum is the real Chebyshev observable of the
same W, not a separate independent prime field.

This implements the phase-sensitive mechanism of
[CH-02](../../2026-12-14/principia_chebyshevi/THEOREMS.md)
on BBP's actual chronological pair, not on the completed Weil
operator or Collatz's different dynamical phase. The activation
discipline follows [DG-111](../../2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md):
an event appears only when its source address is reached.

## PL-02 — Literal pole birth and macroscopic relative conductor

(PROVED LOCAL; standard PNT in fixed progression 1 mod4.)
Use D=lcm(1,...,16B) for all raw clocks in I_B=[B,2B).
For n<m, mark every prime p equal to one of 8j-7,8j-3 for
n<j<=m. Call the set P_(n,m). Such p>8B, p<16B and
v_p(D)=1. Of all four pole denominators through 2B-1, only that
one is a multiple of p, since all addresses are distinct and
<2p. Let j_p be its exact first clock, c_p=4 or -1 respectively.
In the p-integral ring,

    p U_l mod p = 0                 (l<j_p)
                  c_p 16^(l-j_p)    (l>=j_p).

Hence for raw theta=s x_n-t x_m,

    alpha_p=p theta mod p=-t c_p 16^(m-j_p) !=0 mod p.       (PL-PULSE)

This is a triangular first-birth wavefront across the pair.
It uses actual nonzero source numerators, even when one polarity
would give the opposite geometric orientation. Neither the
shared history conductor H nor the full raw denominator D is
introduced as a new source. In particular the raw pair's reduced
denominator contains the product of all P_(n,m).

Let h=m-n>=epsilon B for fixed epsilon>0. Up to a bounded
endpoint correction, the chosen primes are all p=1 mod4 in
an interval of length 8h in [8B,16B]. The prime number theorem
in this fixed progression gives

    Σ_(p in P_(n,m)) log p = 4h+o_epsilon(B),
    |P_(n,m)| = O(B/log B),

uniformly over these pairs. Indeed the weighted prime counting
function equals X/2+o(X) and its remainder divided by B is
uniformly o(1) on [8B,16B]; endpoint errors O(log B) suffice.
Thus any fixed positive macroscopic lag has exponentially large
relative denominator, and cannot equal a fixed rational center
whose denominator omits one of these primes. This is a height
statement, not a fixed-width real equidistribution estimate.
Contrast [BC-02](../../2026-12-03/curvatura_prime_birth_cancellation/CANCELLATION.md),
which treats first births of a FIXED lag return source. Here the
entire moving macroscopic lag and all four cut orders are retained.

## PL-03 — Conditional multi-prime cancellation of each long-range pair

(PROVED LOCAL, Galois projection with exact marks.)
For p in P_(n,m), split the p-primary part alpha_p/p of theta
from its p-integral complement. Prescribe units u_p mod p and
leave every other primary component fixed. CRT lifts these to
unit automorphisms of the D-th roots of unity, so the phase

    theta(u)=theta+Σ_p (u_p-1)alpha_p/p mod 1

is an actual conjugate phase of the raw pair. This does not make
the conjugate a trajectory of the same prescribed forcing.
The origin u_p=1 for every p is literal. Let P_p average over
the p-1 units of that register, P_S=prod_(p in S) P_p for any
S subset of P_(n,m). Freeze all other registers, possibly at
the literal value.

For each odd h, its character after P_p has absolute factor
1 if p|h, otherwise 1/(p-1), by the finite geometric sum over
the nonzero residues and PL-PULSE. With b_p=1/(p-1), expand
the product of b_p+(1-b_p)1_(p|h). In the odd harmonic bank the
sum of weights of the multiples of an odd integer M is exactly
(1/4)/M². Therefore uniformly in EVERY frozen unit label,

    ||P_S L(theta(u))||_infty
      <= (1/4) Π_(p in S) [1/(p-1)+(1-1/(p-1))/p²]
       = (1/4) Π_(p in S) (p+2)/p².                       (PL-PROJ)

In particular for the whole intervening bank, and h>=epsilon B,

    |P_P L(theta)| <= (1/4) exp(-4h+o_epsilon(B)).

This is an exponential bound per pair, stronger in that regime
than an integrated shell-mean estimate; it uses all relevant
intervening activations jointly. The averaged macroscopic raw
action, with this same Galois averaging over the union of eligible
primes for the shell, obeys the same uniform exponential bound
up to an absolute constant. Averaging the additional primes cannot
increase the bound. It is a signed expectation, not an expectation
of absolute kernel values, and not a bound on the selected action.

### Exact reflected arithmetic quadrature

For the exact rational verification, set theta_R=theta-
Σ_(p in R) alpha_p/p, and M_S=prod_(p in S)p. For S0 an active
bank, expanding the product of unit sums as (all residues minus
zero) gives

    P_(S0) L(theta) =
     [Σ_(S subset S0) (-1)^(|S0|-|S|)
          L(M_S theta_(S0\S))/M_S] / Π_(p in S0)(p-1).

To see this, average over all residues in S by CRT:
mean_{j mod M} L(y+j/M)=M^-2 L(My) by the odd harmonic
multiplication law, then multiply by M for the unnormalized sum.
The other p's are frozen at zero for this term, explaining the
subtraction from theta. This formula uses exact fractions and
does not require a trigonometric approximation.

## PL-04 — Pascal/Binomial exclusion of low interaction orders

(PROVED LOCAL, pointwise even at selected labels.)
This is the stronger direct link to the proposed Pascal rigidity.
The independent finite projections P_p in the declared Galois
label product commute. For P=P_(n,m), write the exact Boolean
interaction decomposition

    f(u)=L(theta(u))=Σ_(A subset P) f_A(u),
    f_A=prod_(p in A)(I-P_p) prod_(p notin A) P_p f.

These are ordinary orthogonal L² components with respect to the
finite counting measure; all are also well-defined pointwise.
The binomial expansion is the common Pascal lattice of interactions,
and the same subset sums govern the exact quadrature above. This
Pascal lattice of PRIME labels is distinct from the four-bit Pascal
flag in PA2; their concrete joint map is PL-A and PL-PULSE.

Let m=|P| and d<m. By PL-PROJ and ||I-P_p||_infty<=2,

    ||Σ_(|A|<=d) f_A||_infty
       <= (1/4) Σ_(|A|<=d) 2^|A| Π_(p notin A) (p+2)/p². (PL-LOW)

The sum is the first d+1 coefficients of
Π_p ((p+2)/p² + 2X), divided by four.
For fixed eta in (0,1) and d=floor((1-eta)m), bound each
unused factor by (1+O(1/B))/(8B). Since m=O(B/log B),
the entire low-order bound is <=(1/4) 3^m
((1+O(1/B))/(8B))^(eta m). Uniformly for h>=epsilon B,
m log B=4h+o_epsilon(B), because log p=log B+O(1).
Thus

    ||Σ_(|A|<=d) f_A||_infty <= exp(-4 eta h+o_epsilon,eta(B)).

This bound holds at all labels INCLUDING the actual one. Summing
the same low-order parts of the sixteen cut kernels and all
macroscopic pairs with the true exposure in PL-A proves their
selected contribution is exponentially small on the raw carrier.
The raw-to-cofactor O(B^-2) comparison concerns the entire action;
no assertion of exact cofactor ANOVA components is required.

This is actual elimination of every interaction that omits a fixed
positive fraction of the intervening births. What survives is an
almost-full-order coherence across the prime wavefront, with real
phase, not a missing diagonal or a small set of bad local primes.
PL-LOW does not bound the complementary high-order sum. It uses
Galois projection at finite aperture and requires no statistical
assumption about the actual selected unit. Galois label covariance
and causal time covariance are different notions.

## PL-05 — Selected mixed-cut refractory theorem

(PROVED LOCAL, literal selected marked phases, no ensemble.)
We separately control near contacts of the actual folded field
without averaging its phases. Let F_B contain ALL rationals in R/Z
of reduced denominator at most floor(B^(1/3)). There exists an
absolute c>0 such that

    B^-2 # {(n,m,s,t): n,m in I_B, s,t in E,
            ||s z_n-t z_m-f|| <= c B^(-9/4)
            for at least one f in F_B}
      = O(1/log B + B^(-1/4)).                         (PL-CONTACT)

The estimate also holds under any lag restriction. It pays the
absolute contribution of these contacts to normalized PA action
by |L|<=1/4. It is solely a shrinking-contact estimate.

Proof. Write kappa=15/64; the literal positive star split
r(u)=6/[(8u-7)(8u-4)]+4/[(8u-7)(8u-3)]
     +5/[(8u-7)(8u-2)]
gives r(u)=kappa/u²+O(u^-3). LC-04 gives exponential H growth,
so q(u)=r(u)+O(exp(-c1 u)) for some c1>0. In PL-01,

    delta_(n,m)= (kappa/16) (s/(n+2)²-t/(m+2)²)+O(B^-3)
               = O(B^-2).

Put R=s(m+2)²-t(n+2)². Exclude |R|<=B^(7/4).
For each n,s,t, varying m, the derivative of the first term
is >=2B throughout the shell, so at most O(B^(3/4)+1)
integers m are excluded. The ridge is the mixed-scale relation
m+2≈sqrt(t/s)(n+2); dropping it would be invalid even at
macroscopic lag. Excluded ordered pairs total O(B^(7/4)).
On the diagonal advance (n+j,m+j) with 0<=j<=L0=floor(log_16 B),
R changes by O(B log B)=o(B^(7/4)), uniformly. Starting at a
nonexcluded pair and remaining in the shell, every delta on
that segment has the same sign and absolute value >=c0 B^(-9/4)
for some absolute c0>0 (e.g. 1/100000 eventually), because the
denominator is <=(3B)^4 and the O(B^-3) error is smaller.

Choose c=c0/64. At a hit near f, write theta=f+e0 with
|e0|<=c B^(-9/4). After j advances the exact wrapped expression is

    theta_j = 16^j f + 16^j e0
                       +Σ_(l=0)^(j-1)16^(j-1-l) delta_l mod1.

For 1<=j<=L0 the combined latter terms are O(B^-1),
hence no ambiguity in their small circular lift. The rational 16^j f has denominator at most B^(1/3). Any distinct
center f' in F_B differs from it by circular distance at least
B^(-2/3), larger than the O(B^-1) lift even after paying the hit
radius. Hence a second hit to ANY center must have f'=16^j f.
In that case the drift terms have
one sign and the first has magnitude >=16^(j-1)c0 B^(-9/4).
Subtract the amplified e0, bounded by 16^j c B^(-9/4);
the remainder exceeds c B^(-9/4). Thus no second hit to
ANY center within L0 advances. For every fixed lag (including
either orientation) and cut choice, count at most 1+B/(L0+1)
nonexcluded hits to the entire rational bank; then sum the O(B)
lags and add the excluded ridge count. There is no union-bound
debt for the growing set of rational centers. This proves PL-CONTACT.

This generalized Chebyshev phase-lock test controls the growing bank of rational centers for every mixed aperture. It
extends the same-cut narrow-tip refractory argument of
[SP1](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md), with
the mixed resonance ridge explicitly paid. It neither proves
a fixed-width tent bound nor prevents shadowing a center at
distances of order B^-2 just outside this smaller aperture.
The finite rational control below is such a shadow.

## PL-06 — Crucible: preserve the signed transport and pole births

(PROVED LOCAL, horizon-dependent changed seed.)
The precise selection gap matters even for PL-04. A rival seed
can retain the ENTIRE original four-pole force and all its
p-primary jets in a finite horizon while making the high-order
interference macroscopic. This adapts the earlier
[BC-09](../../2026-12-03/curvatura_prime_birth_cancellation/SHADOWS.md)
wrong-seed construction to the native PA historical action.

For each B use X=pi/16=Σ_(j>=1)16^-j r(j), N=3B+8 and
X_N=16^-N U_N. The positive tail is O(16^-N/N²) directly
from r(j)=O(j^-2). Choose the first 16^-B grid point strictly
above X_N. Let s0 be that point minus X_N. With
D=lcm(1,...,16B), M=2^16 3^4 and Q=1+MD 16^N set

    s_B = M ceil(s0 Q/M)/Q.

Then 0<s_B<2*16^-B, |s_B-s0|<=M/Q,
and gcd(Q,MD)=1. For all n in I_B,
16^n(X+s_B) lies within O(16^(2B-N)) of an integer.
The true BBP recurrence with U_0=s_B is unchanged at every
injection. Since p|D implies Q coprime p, no negative
p-primary component of U_n is altered by the additive
16^n s_B. In particular all PL-PULSE marks persist. Its rounded
cofactor uses the same H and the same q=r+16a_prev-a law,
so PL-CONTACT and PL-01 remain valid. The observed shifted
phase z_n is within O(B^-2) of zero by the tail formula.
Then each of the sixteen terms of PL-A equals 1/4+O(B^-2).

For every fixed 0<epsilon<1, restricting to |n-m|>=ceil(epsilon B)
gives in this control

    A_far/B³ -> (4/3)(1-epsilon)^3.

Indeed with n<m, m-B has scaled coordinate v in [epsilon,1],
and the double Riemann sum of the exposure is
2 integral_epsilon^1 (v-epsilon)(1-v) dv=(1-epsilon)^3/3.
There are sixteen terms of height 1/4. But its intervening
prime Galois projection and every PL-LOW bound are unchanged
in validity; the same high-order residual must carry this
positive macroscopic action.

The shadows are DIFFERENT rational seeds for different B and
fail exact zero-origin authentication, so are not a counterexample
to the actual pi claim. For an infinite fixed common-null envelope
mutant use [TR-06](../principia_rigiditatis_transversae/MANUSCRIPT.md);
that mutant changes the original force. These cases test distinct
relaxations. We do not infer from either that a source-faithful
zero-seeded alternate orbit exists. The proof of PL-06 also shows
why merely deriving source-sensitive local drift, prime-support
identities, phase-sensitive Chebyshev geometry and pointwise
low-interaction decay cannot close a bound without using the
exact global selected origin in a quantitative estimate.

## PL-07 — Remaining arrow (OPEN)

In PL-A the normalized absolute contribution from |n-m|<epsilon B
is at most 8 epsilon+O(1/B) by PA4. Consequently it suffices to
prove for each positive epsilon a nonpositive limsup of the
selected macroscopic high-interaction residual

    B^-3 Σ_(|n-m|>=epsilon B) (2B-max(n,m))
         Σ_(s,t in E) Σ_(|A|>floor((1-eta)|P_(min,max)|))
                         f_A(1)

on the actual raw zero-seeded four-pole history. For reverse
orientation use its conjugate/cut transpose; f is real.
Take limsup, then epsilon down to zero, using nonnegative
whole action and PA4. Conversely PA4 whole-action decay on all integer shells gives
uniform o(B) raw signed feature sums on every subshell, by its
prefix argument and the O(B^-2) kernel comparison (or the
feature distance O(B^-1)). For each fixed row n the far region
is a union of at most two intervals. The weighted sums on
each are o(B²) by summation by parts, since the exposure is
bounded by B with total variation at most B. Pair with the
uniformly bounded row feature and sum O(B) rows to obtain
A_far=o(B³) for every fixed epsilon. Thus the family of
selected high-order bounds is equivalent to the whole-action
criterion when required for all fixed positive epsilon. No proof of the
displayed sufficient inequality is supplied. A stronger
next attack is a source-height or selected anchor estimate
on that increasing-order component before summing pairs;
any uniform candidate must separate PL-06 from the true seed
without discarding the arithmetic phase.

**Ledger.** PL-01, PL-02, PL-03, PL-04 and PL-05 are proved
local (PL-02/03/04 asymptotic rates use classical fixed-modulus
PNT-AP as in BC-02). PL-06 is a proved local hostile family
and refutes source-origin-free selection of the high-order
sector. PL-07 and base-16 normality remain OPEN.
No RH, Collatz or physical result. No claim of academic priority.
Exact finite checks and scope in VALIDATION.md.
