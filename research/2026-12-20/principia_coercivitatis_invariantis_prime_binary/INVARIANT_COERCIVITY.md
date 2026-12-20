# Native prime-binary invariant-mode coercivity (PB)

Round VI, exact parent 3a392a92a851f439593622b6a3cedf50b2d0dbe7.
All claims concern the literal zero-origin selected U, not a randomized
prime ensemble. The contrast, cross-lane carry and full source packet
remain available in the parent; the following projections are readouts
of that packet, not replacements for it.

## PB-01. Native inverse-radix root: full prime product and binary seam

Retain the original r(n) and U_0=0, U_n=16U_(n-1)+r(n).
As in ES and SCC,

    r(n)=4/(8n-7)-1/(8n-3)-(3n-1)/[(2n-1)(4n-1)],
    U_n=16^n alpha-s_n, alpha=pi/16,
    s_n=int_0^1 x^(8n)(1-x)H(x) dx,
    H(x)=1/[(2-x²)(x²-2x+2)].

In particular U_n belongs to Z_(2), and 0<s_n<=
1/[(8n+1)(8n+2)] because both denominator factors of H
are at least one. The full binary isometry of VC-01 (#963, pinned
below) gives U_n=F_2(n), F_2(0)=0 and
v_2(U_n-U_m)=v_2(n-m). For the late-time congruence laws
used below one can also avoid the cyclotomic origin lemma:
r(x) is a Z_2 isometry (difference quotient is odd by the
displayed reduced expression), and the convergent contraction
F_2(x)=sum_(j>=0)16^j r(x-j) has the same isometry.
U_n=F_2(n)-16^n F_2(0) then agrees mod any fixed binary
conductor for all sufficiently large n. VC-01 is stronger: there
is no initial correction at any n. Neither argument identifies
the binary and real measures.

For Q=16^a, a>=1, write b_Q(n)=U_n mod Q in [0,Q).
The unique inverse-Q in the odd torsion of Q/Z is

    R_a(U_n)=[(U_n-b_Q(n))/Q] mod 1.                (PB1)

Indeed the numerator lies in Q Z_(2), division is integral at
2, and multiplying by Q restores [U_n]. Multiplication by Q
is invertible at every odd denominator. If U_n=A/D in reduced
form, D odd, then with D=prod_p p^v its full primary angle is

    [U_n] = sum_(p^v||D) [A (D/p^v)^(-1) / p^v],
    R_a(U_n) = sum_(p^v||D) [Q^(-1) A (D/p^v)^(-1) / p^v].

Each inverse in the second sum is mod p^v. Every sign and every
active prime power is retained; the CRT is an identity, not a
prime average. Also retain b_Q and the integer winding of the
unwrapped U if reconstructing U itself, not just its angle.
This is not real division on an arbitrarily reduced representative.

Let e(t)=exp(2pi i t), h a fixed nonzero integer and put

    z_n=e(h U_n), w_(a,n)=e(h R_a(U_n)),
    c_(a,n)=e(-h b_Q(n)/Q), d=Q/gcd(Q,|h|).

Choose a with d>=2. By isometry b_Q(n) mod d is a bijective
binary address in each period d, and
b_Q(n+d/2)-b_Q(n)=d/2 mod d. Hence c is d-periodic and
c_(a,n+d/2)=-c_(a,n). Its discrete Fourier support is
EXACT-conductor d (odd indices mod d), not necessarily a single
frequency. The inverse root is thus a selected signed interaction
of all odd-primary registers with the binary clock:

    w_(a,n) = c_(a,n) z_(n-a) exp(2pi i h delta_(a,n)),
    delta_(a,n)=U_n/Q-U_(n-a)=s_(n-a)-s_n/Q.         (PB2)

For n>=a, 0<delta<=s_(n-a). In contrast with forward
Chebyshev transport, the bound does not grow with Q: for
n>=N>a, |w-cz_shift|<=2pi|h|/[(8(N-a)+1)(8(N-a)+2)].
This is actual selected global history, not independent clocks.
It follows by exact algebra before any limit.

## PB-02. Signed primitive-shell exchange and finite coercivity (PROVED)

Define the forward temporal shift S f(n)=f(n+1),
the two-point signed seam A_d^-=(I-S^(d/2))/2, and
B_(d,L)=L^(-1)sum_(j=0)^(L-1) S^(jd), L>=1.
Let A_d^+=(I+S^(d/2))/2. For any complex sequence f,

    B_(d,L) A_d^- (c_a f)
      = c_a B_(d,L) A_d^+ f
      = c_a B_(d/2,2L) f.                          (PB3)

The first equality uses the negative half-period of c and
positive full period; the second interlaces the even/odd
terms exactly. Conversely B A^+(c f)=c B A^- f.
There is no loss in this signed split.

Apply (PB3) with f(n)=z_(n-a). Let ||.||_I be the normalized
l2 norm over n in [N,2N); actual forward observations for
every term (including beyond 2N) are used. The weights have
absolute sum one, so the reverse triangle inequality yields

    | ||B_(d,L) A_d^- w_a||_I
        - ||B_(d/2,2L) z_(.-a)||_I |
      <= epsilon_(N,a,h)
      = 2pi|h|/[(8(N-a)+1)(8(N-a)+2)].              (PB4)

This holds for EVERY L, d and 1<=a<N with d>=2, without a
prime-distribution hypothesis. It compares amplitudes rather
than merely bounding a positive marginal. In particular the
inverse-root primitive temporal shell cannot become small
unless the original low-conductor block mean becomes small.
It is essential that the sheet b_Q is transported with its sign.

To express the exact time-first spectral conclusion, choose ANY
sequence N_j->infty along which the periodograms of z on
[N_j,2N_j) converge weakly to mu. Pass to a further subsequence
with joint stationary two-sided history laws of z and all roots
and all binary addresses (compact product; boundary translations
change normalized finite-window averages by O(1/N_j)). Add
negative indices by arbitrary bounded padding before n=0; these
do not affect fixed cylinders. The shift T on the limit has a
unitary Koopman operator K, and the spectral measure of the
coordinate z_0 equals mu: both have lag moments given by
N_j^(-1)sum z_(n+k) conjugate(z_n) up to O(|k|/N_j).
For fixed a, PB2 becomes w_a=c_a K^(-a) z exactly in L².
Let P_d be projection onto ker(K^d-I), including P_1.
Let E_d=P_d-P_(d/2) for a dyadic d>=2. This is precisely
the spectral projection on odd multiples of 1/d mod 1.
The mean ergodic theorem (or geometric sums and dominated
convergence in the spectral theorem) gives
B_(d,L)->P_d strongly as L->infty. Thus (PB3) proves

    E_d w_a = c_a K^(-a) P_(d/2) z,
    P_(d/2) w_a = c_a K^(-a) E_d z.                 (PB5)

The identity holds in the SAME time-first cluster, not a
comparison of independently selected limsups. In particular

    ||E_d w_a||² = mu({k/(d/2):0<=k<d/2})
                  >= mu({0}),
    ||P_(d/2) w_a||² = sum_(k odd mod d) mu({k/d}).  (PB6)

As a increases, d=2^(4a-v2(h)) after it exceeds one.
The primitive shells on the RHS of the second identity are
pairwise disjoint. Consequently

    sum_(a:d>=2) ||P_(d/2) w_a||² <= 1.             (PB7)

So the low-conductor energy of the native inverse roots
decays along depth, with summable energy, in every cluster.
This is an unconditional exclusion of the inverse-root low
modes IN THE DEPTH LIMIT, not of the original zero atom.
The primitive-shell energy need not decay; it tends to
the total dyadic-rational atomic mass of mu, by monotone
convergence. The original primitive invariant component
is transferred into the subspace c_a ker(K-I) of E_d,
without attenuation:

    projection_(c_a ker(K-I)) w_a = c_a P_1 z,
    ||projection_(c_a ker(K-I)) w_a||²=mu({0}).      (PB8)

Here multiplication by c_a is unitary, so (PB8) is also
an exact identification of the invariant-mode obstruction,
distinct from other dyadic aliases.

## PB-03. Native zero-atom coercivity criterion and multi-depth budget

For every finite set A of admissible depths and every
time-first cluster, (PB6) gives

    |A| mu({0}) <= sum_(a in A) ||E_(d_a) w_a||²
                  <= |A|.                          (PB9)

The middle term equals the sum of mu-masses of nested
dyadic grids. More explicitly each atom at exact conductor
2^b is charged once for each depth with 2^b <= d_a/2.
For all a in the first J admissible depths, the divided
energy converges to the dyadic-rational atomic mass. Thus
a sublinear universal upper bound for the actual signed
prime-binary shell budget would eliminate the primitive
zero atom (and all dyadic aliases). The sharper PB8 bound
would eliminate just the invariant atom. A *finite-time*
sufficient version, with all actual roots formed from the
full odd-primary source, is

    liminf_(J->infty) (1/J) lim_(L->infty)
       limsup_(N->infty) sum_(first J a)
       || B_(d_a,L) A_(d_a)^- w_a ||_[N,2N)² = 0.   (PB-X)

If the middle limit does not exist use liminf in L;
for fixed J and any chosen cluster its own limit exists
by PB5. This order is load-bearing. PB-X implies SCC-X and
FCR-X for the fixed h; a proof for all h gives base-16
normality. Conversely normality gives no dyadic atoms by
the Lebesgue invariant orbit law and lag orthogonality
int e(h(16^k-1)x) dx=0 for k!=0, so PB-X for all h
(using the usual time-first shell characterization).
For a single h, PB-X is possibly stronger than zero-atom
exclusion and should not be called equivalent to it.
PB-X still OPEN. Counting prime births, zero root means,
binary Haar or PB7 alone cannot provide its upper bound.

## PB-04. Exact restricted inverse-depth cancellation on an authentic
odd-primary difference (PROVED)

We can exploit actual binary inverse powers without replacing them
by independent Galois unit averages. Let X=h(U_n-U_m) mod 1
or any signed rational combination of native U's, reduced
denominator D=p^v M odd, gcd(p,M)=1. Let

    B=ord_M(16) (B=1 for M=1), m_p=ord_p(16),
    l=lcm(B,m_p), c=v_p(16^l-1).

If v>c, then for every starting inverse-radix depth a_0 the
actual powers a=a_0+j l, j=0,...,p^(v-c)-1 satisfy

    (1/p^(v-c)) sum_j e(R_(a_0+j l)(X)) = 0.         (PB10)

R_0 is the identity. Proof: multiplication by 16^(-l) is
identity modulo M and modulo p^c. Its order modulo p^v is
p^(v-c): the binomial expansion at an odd prime gives
v_p((1+p^c u)^p-1)=c+1, u a unit, and iteration yields
the order (an exponent prime to p leaves valuation c).
Thus the orbit runs through ALL 1+p^c t mod p^v once.
Under CRT the M component stays fixed and the primitive
p^v component walks the complete p^(v-c)-th root grid,
up to a unit permutation and an initial phase. Its signed
sum vanishes. This also gives zero over the full
ord_D(16) inverse-depth orbit, by splitting it into cosets.
No uniformity over units outside this actual cyclic group.

For a finite weighted history (weights t_n arbitrary complex)
take P=ord_(lcm denominators of hU_n)(16), and let G be
the set of ordered off-diagonal pairs whose reduced signed
difference has a witness v>c. Expanding the square exactly,
then bounding only the NOT-yet-disclosed terms, gives

    (1/P) sum_(a=0)^(P-1) |sum_n t_n w_(a,n)|²
      <= sum_((n,m) not in G) |t_n| |t_m|.           (PB11)

Keep the n=m terms; the bound is valid with all resonant
same-phase pairs charged. This is a restricted native
prime-binary upper bound, not the full unit-group ensemble.
It applies to actual signed complex coefficients before
taking the residual absolute values. The receipt exposes
every fixed test pair (15 successes, 31 without this
witness), including the negative cases. In particular the
literal pair (11,10) has p=3, v=4, c=3, l=45045;
its three actual inverse-depth phases form a rotated cube
root grid, cancelling EXACTLY.

**Noncommutation of limits.** PB11 averages inverse depths
over huge periods determined by a FINITE time horizon.
PB-X first fixes depth, takes N->infty and L->infty,
then increases depth. The temporal step d_a also varies
exponentially with a. PB11 must NOT be fed into PB9 after
interchanging these limits. Nor is witness v>c necessary
for cancellation: a failed witness is inconclusive, not
a certified resonance. The next actual analytic task is
a selected-time bound for the signed half-period defect
of the full CRT product at fixed depth, uniform enough
as depth increases. A valid bound would have to beat the
remaining correlations in (PB11) in a temporal aperture
compatible with (PB4), or bypass depth averaging.

## PB-05. Origin firewall and hostile controls

(1) An integer clock U_n=n is an exact binary isometry with
zero origin, z_n=1 for integer h and w_a=1. The latter
does NOT obey PB2's small-source-slip law: the binary phase
is cancelled by its large real forcing. A closer resonant
model on the stationary history is f=1, c=e(-n/d),
w=c. It obeys PB3, PB5, PB7 with zero root mean, but
||E_d w||²=1 and mu({0})=1. This independently kills an
inference from root mean cancellation or low-shell leakage.
It is a typed model of the limiting transport, not a second
literal BBP history. If U_n=n is used in the finite filter without
source correction the signed shell is zero even though z=1.
This falsifies any shortcut that discards PB2's radial slip.

(2) Exact full binary continuity eliminates a broad class of
previous finite polynomial moment rivals. Suppose a rational
function s(t) is finite at t=0 and all nonnegative integers,
alpha=s(0) nonzero rational, and U'_n=16^n alpha-s(n)
is a zero-origin competitor. If U' extends continuously to
Z_2, then U'_(2^k)->U'_0=0 in Q_2. But rational-function
continuity at 0 gives s(2^k)->s(0); 16^(2^k) alpha->0 in Q_2.
Therefore U'_(2^k)->-alpha!=0, contradiction. Any nonzero
positive polynomial moment source has such a tail s(t)
(a finite sum of rational reciprocal linear terms) and
nonzero alpha; hence it cannot share VC-ORIGIN, even if it
matches arbitrarily many prefix terms and real endpoint jets.
This is an actual source-class no-go, not an irrationality
or normality proof for general analytic kernels. Rational
alpha alone does not force s(t) rational. A concrete 2-integral
negative control is w(x)=2(1-x), alpha=1,
s(n)=1/[(8n+1)(4n+1)]. Its real phase tends to one, but
U'_(2^k)=-1 mod 2^k for each k>=1 while U'_0=0.
The binary discontinuity is exactly detectable without
evaluating the large homogeneous real term.

(3) ES08's sparse odd-primary-preserving dyadic edits are
ruled out if BOTH paths are 2-integral for all times:
same full odd-torsion component and 2-integrality imply
equal circle phase, since the difference is an integer.
Thus retaining the complete two-place record is rigid,
but uniqueness of the selected orbit is not equidistribution.

## Verdict and provenance

PB1 uses exact r and ES01 moment source, inherited VC-01
zero-seed isometry; PB2–3 are new derived signed projection
identities (standard spectral methods); PB4 restricted-power
selector is an elementary cyclic principal-unit proof with
the actual fraction oracle; PB5(2) is a continuity obstruction
for an explicit source class. No assertion of historical
priority over classical CRT, spectral or p-adic algebra.
Donors and dependency boundaries:

- Parent #977 Round V at 3a392a92a851f439593622b6a3cedf50b2d0dbe7,
  ES01, ES08–10; SCC-X, FCR-X.
- #963 VC-01 at 903d8468c8cb60d8a70e1a307774f1ceeee81634:
  actual F_2(0)=0 via 2-adic cyclotomic logarithms, read-only.
- #768 CV-01/02 at 39e5a17aa13c943d0f03e0e8dff5b29d3efba8d0:
  finite-depth rotor and clock, read-only.
- #821 TL at bf9ab2675a7b0e3288a117328b7de50430cb2634:
  cofinal adelic carrier and hidden binary repair, read-only.
- #739 BF at 77f7f11a5c38d697d1b44409bfb8c81d3dc6d272 and
  #743 HB at fbd24ff4b18521be2f2f8c6ec78e021a56909555:
  branch conditional collision/entropy obstructions, read-only.
  Their missing selected estimate is not assumed here.

The full primitive signed zero atom, pi normality, RH and
Collatz termination remain OPEN. No physical interpretation is
promoted by this arithmetic result. The hole is now a
specific quantitative source-time upper bound on the
PRIMITIVE, not low-conductor, inverse-root shell, respecting
the order of limits. Zero mean of any number of binary-rotated
observers can coexist with a maximal invariant component.
