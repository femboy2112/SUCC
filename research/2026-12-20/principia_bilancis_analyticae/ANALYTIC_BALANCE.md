# Principia Bilancis Analyticae — native analytic counter-balance
Round VII, 2026-12-20, exact parent a800f6ad369fd8271312065989b2827be7cf0d79.

The author's direction is that the primitive invariant mode acts as
a counter-balance from the analytic place. We make that a typed
arithmetic statement, not a physical conservation postulate. The
whole literal four-pole rational source, both observer lanes, signed
CRT marks and binary seam remain available. PB-01–05 are direct
parents; nothing is rewritten. All spectral assertions below concern
the SAME time-first joint stationary limit as PB-02.

## AB-01. Real analytic place and exact signed counter-balance (PROVED)

Use U_n, alpha=pi/16, s_n, r(n), e(t), h!=0 and Q_a=16^a
from PB. Put x_n=e(h16^n alpha) (n may also be negative),
z_n=e(h U_n), w_a(n)=e(h R_a(U_n)), and
c_a(n)=e(-h b_Q(n)/Q). The global place identity is

    e(h U_n/Q) = e(h b_Q(n)/Q) w_a(n),
    w_a(n+a) = c_a(n+a) x_n e(-h s_(n+a)/Q).       (AB1)

The first is the rational additive-character product formula:
the real phase is exactly the product of the binary fractional
part e(h b_Q/Q) and ALL odd-primary phases in PB1. No statistical
independence of these places is assumed. Alignment at n+a makes
the analytic orbit x_n the SAME at every depth. Consequently

    |w_a(n+a)-c_a(n+a)x_n|
       <= 2pi|h|/[Q(8(n+a)+1)(8(n+a)+2)].

This is the improved aligned radial error, smaller by Q than
using the original z_n as common phase. Since H<=1 and
1-x^(8l)<=8l(1-x), also

    0<s_t-s_(t+l)<=16l/[(8t+1)(8t+2)(8t+3)].

Let q=Q/gcd(Q,|h|)>=2 and l=j q/2, j a nonnegative integer.
By the native isometry, c_a(t+l)=(-1)^j c_a(t). Hence for n>=N,

    |w_a(n+a+l) conj(w_a(n+a))
          - (-1)^j x_(n+l) conj(x_n)|
      <= 2pi|h| (s_(n+a)-s_(n+a+l))/Q
      <= 16pi |h| j (q/Q)/
                   [(8(N+a)+1)(8(N+a)+2)(8(N+a)+3)]. (AB2)

The bound follows by difference of two source-tail phases;
constant rotations cancel in the signed pair. The q increase
in the temporal lag is compensated by 1/Q from the real analytic
division. For any finite signed lag kernel supported on multiples
of q/2, multiplying by (-1)^j and summing gives error bounded by
the last coefficient of j in AB2 times the absolute first moment
of the kernel (for both orientations use absolute lag).
This includes the parent signed fractional stencils with their
actual overflow terms; no kernel is silently averaged across
prime labels. It is a uniform-in-depth estimate on this folded
lag lattice, NOT an upper bound on either separate energy.

A further exact characteristic equation on the (n,a) half lattice
is obtained with Y(n,a)=e(h U_n/16^a):

    Y(n+1,a+1)=Y(n,a)e(h r(n+1)/16^(a+1)).

Therefore the signed work on a diagonal n-a is summable:
sum_(n>=0,a>=0) |Y(n+1,a+1)-Y(n,a)|²
 <= (2pi h)²/(16²-1) sum_(n>=1) r(n)² < infinity.

The finiteness follows from r(n)=16s_(n-1)-s_n
and the positive moment tail, O(n^-2). Along a fixed
diagonal k=n-a, Y(n,a)->e(h16^k alpha). The work operator
has a kernel consisting of profiles constant along diagonals.
Thus finite analytic seam work does not itself control
the limiting analytic invariant component. This is not a
physical dissipation or Einstein equation.

## AB-02. All-frequency rotation, not merely an atom exchange (PROVED)

In the stationary limit write C_a=c_a shifted by a, and let
K be the unitary time shift and M_C multiplication by C_a.
AB1 gives K^a w_a=M_C x and x=z in L². Since
C_a(T^(q/2) omega)=-C_a(omega),

    K^(q/2) M_C = - M_C K^(q/2).

Consequently for EVERY bounded Borel function F on the circle,

    F(K^(q/2)) M_C = M_C F(-K^(q/2)).

Proof first for Laurent polynomials by the intertwining relation,
then continuous functions by approximation and Borel functions
by spectral projections (or unitary equivalence). In terms of
spectral measures mu_z and mu_(w_a), the pushforward by
t -> (q/2)t mod 1 of the root spectrum is the pushforward of
mu_z rotated by one half. K^a does not change a spectral
measure. In particular for gamma>0, allowing +infinity,

    int |cos(pi(q/2)t)|^(-2gamma) dmu_(w_a)(t)
      = int |sin(pi(q/2)t)|^(-2gamma) dmu_z(t).       (AB3)

Apply the bounded equivalence to increasing truncations.
Thus the *whole* aliased analytic fractional singularity is
moved to the binary primitive grid, including arbitrarily near
the grid and not just the atoms. Since |sin(m t)|<=m|sin(t)|
for integer m=q/2, the right side dominates
(q/2)^(-2gamma) int |sin(pi t)|^(-2gamma) dmu_z.
A finite primitive-root fractional potential at even one
fixed depth would exclude the original zero atom. It remains OPEN
for the literal time-first history. The identity does not
credit the bounded root correction as signed cancellation.

## AB-03. Authentic binary curvature and paired spectral flatness (PROVED)

This uses the actual native analytic Z_2 clock F_2 of VC-01,
not an arbitrary binary permutation. For t,u in Z_2 expand

    F_2(t+u)=sum_(j>=0) A_j(t) u^j,
    F_2(t)=sum_(m>=0)16^m r(t-m).

For j>=1 the four original fractions give Taylor coefficients
with valuations respectively 2+3j,  j-1, 3j, 2j-1.
Indeed the second and fourth terms are
-1/[2(2t-1)] and -1/[2(4t-1)] and all linear
denominators here are odd. The second has uniquely smallest
valuation. The outer terms m>=1 have an additional factor
16^m, so

    v2(A_j(t))=j-1  (j>=1),  F_2'(t)=3 mod 8.      (AB4)

For the derivative mod 8, differentiate r:
-32/(8t-7)^2+8/(8t-3)^2+1/(2t-1)^2+2/(4t-1)^2
is 3 mod 8; terms m>=1 disappear. The expansions converge
uniformly on Z_2, since the coefficient valuations grow,
so differentiating and translating are valid.
For u even and nonzero the j=2 contribution to
F_2'(t+u)-F_2'(t) has valuation 2+v2(u); every j>=3
has strictly greater valuation. Thus

    v2(F_2'(t+u)-F_2'(t))=2+v2(u)  (u even).        (AB5)

Translation of the Taylor coefficients also gives
v2(A_j(t+u)-A_j(t))>=j+v2(u) for j>=1 and even u,
by expanding A_(j+k) binom(j+k,j) u^k for k>=1.
In fact the latter bound holds for all nonzero u in Z_2.

ALL these conclusions also hold for the shifted difference

    G(t)=F_2(t+a)-16^(a-b) F_2(t+b), a>b,

because the subtracted term has at least four extra binary
valuation units. In particular this covers the ratio of two
ALIGNED binary carriers C_a conj(C_b).

Let q=2^B, B>=5, h0 odd, and G be either F_2(t+a) or
the shifted difference above. Define f(n)=e(-h0 G(n)/q).
Let beta_k=(1/q)sum_(n mod q) f(n)e(-kn/q).
The Taylor expansion and (AB4), with u=q/8, show
G(n+q/8)-G(n)=3q/8 mod q, since the quadratic and
higher terms have valuation >=1+2(B-3)>=B.
Therefore beta_k vanishes unless k=-3h0 mod 8.

Define the cyclic autocorrelation C(l)=(1/q)sum f(n+l)conj(f(n)).
For every EVEN l not divisible by q/8, v=v2(l) satisfies
1<=v<=B-4. Put u=2^(B-v-3). For the difference
D_l(n)=G(n+l)-G(n), its derivative has exact valuation
v+2 by AB5. Its j>=2 Taylor coefficient has valuation
>=j+v by the translated coefficient bound above. Hence

    D_l(n+u)-D_l(n) = q/2 mod q,

since the linear term has valuation B-1 and the j>=2 terms
have valuation at least 2+v+2(B-v-3)>=B.
Translation by u permutes the full binary period and
negates the character (h0 odd). Thus C(l)=0 exactly.
For l divisible by q/8, C(l)=e(-3h0 l/q) exactly.
Fourier inversion on the EVEN lag subgroup gives the
sharp paired-energy law, for 0<=k<q/2,

    |beta_k|²+|beta_(k+q/2)|² =
       16/q  if k=-3h0 mod8, and 0 otherwise.        (AB6)

Here q/2 is divisible by 8. There are q/16 allowed pairs,
so the total energy remains one. In particular every
Fourier coefficient has modulus at most 4/sqrt(q).
This is exact deterministic paired flatness of the actual
binary carrier and of the ratios of distinct aligned
carriers, not a random-phase approximation.

For h possibly even, use h0=h/2^v2(h) and
q_a=16^a/2^v2(h) when q_a>=32. Both C_a and the ratio
C_a conj(C_b) then have precisely the G form used above,
at conductor q_a (a>b). This follows from binary
compatibility, res(U_n,q)=F_2(n) mod q and the fact that
q_a/q_b=16^(a-b). Negative h is allowed throughout.

## AB-04. Native inverse-depth atomic Bessel bound (PROVED)

For a real frequency lambda modulo 1, denote by P_lambda
the projection onto the time-shift eigenspace at e(lambda);
if absent it is zero. These are full eigenspaces, not just
single clock characters. The joint stationary model has
the profinite time coordinate, so multiplication by
chi_k(n)=e(k n/q) sends the lambda eigenspace unitarily
onto the lambda+k/q eigenspace. Fix any frequency sets
Lambda_a of finite cardinal K_a. They can be chosen
adversarially AFTER the cluster is specified. Let

    V_a = M_(conj C_a) P_(Lambda_a) M_(C_a),

where P_(Lambda_a) is the orthogonal sum of the indicated
eigenspace projections. Since K^a w_a=C_a z,

    ||V_a z||² = mu_(w_a)(Lambda_a).

For a>b, expand the ratio C_a conj(C_b) in its q_a-point
Fourier series. Between any two specified eigenspaces
only ONE rational shift can survive: the coefficient
has modulus <=4/sqrt(q_a) by AB6. Applying Cauchy-Schwarz
to the matrix of K_a by K_b blocks gives

    ||V_a V_b|| <= min(1, 4 sqrt(K_a K_b)/sqrt(q_a)). (AB7)

For any finite collection of depths, let
T z=(V_a z)_a, a map into the direct sum of ranges.
TT* has diagonal projection blocks of norm <=1 and the
cross-block bounds AB7. The scalar symmetric matrix
of these bounds controls its norm via the row-sum
Schur estimate (apply scalar Cauchy-Schwarz to block norms).
In particular for ONE arbitrary frequency per depth
K_a=1, for consecutive a>=a0 with q0=q_(a0)>=32,

    sum_(a>=a0) sup_lambda mu_(w_a)({lambda})
        <= 1+4/(3 sqrt(q0)).                       (AB8)

Indeed the off-diagonal row at a=a0+i is bounded by
(4/sqrt(q0)) (i+1/3)/4^i <= 4/(3 sqrt(q0)).
First prove the finite bound with freely chosen lambda_a,
then take approximate maximizers and monotone exhaustion.
The bound is uniform in the joint stationary cluster;
even if z has an invariant atom, the root maximum-atom
masses are summable across a for that same cluster.
It is NOT claimed that sup across DIFFERENT clusters
can be summed.

More generally if K_a <= C sqrt(q_a) for a fixed C,
AB7 is <=4 C 2^(-|a-b|); hence

    sum_(a>=a0) mu_(w_a)(Lambda_a) <= 1+8 C.         (AB9)

The analytic counterbalance thus yields genuine native
atomic coercivity for ANY sparse family of at most
square-root-many frequency lines per inverse depth. In
particular its average per depth goes to zero uniformly
over choices in a single cluster. This uses the authentic
globally coupled odd-prime root w, not just c or an
ensemble of independent prime residues. The actual
curvature of the original rational source enters AB6,
not the unsupported assumption of white binary noise.

## AB-05. Analytic invariant signature, exact coherent reconstruction

For fixed a, write chi(n)=e(n/q), and let
g_j=chi^(-j) P_(j/q) z in the invariant Hilbert space.
Absorb the alignment shift in the binary coefficients
beta of C_a. Then for the aligned root define
g'_l=chi^(-l) P_(l/q) K^a w_a. Multiplication gives

    g'_l = sum_(j mod q) beta_(l-j) g_j,
    g_0 = sum_(l mod q) conj(beta_l) g'_l.           (AB10)

The circulant matrix is unitary: Fourier diagonalization
gives the entries C_a(n) of modulus one. This formula
preserves signed interference, with no independence or
diagonal energy replacement. One can carry other dyadic
eigenmodes in the g_j rather than pretending they vanish.

The invariant analytic contribution g_0 alone has a
distinct paired energy signature:

    ||beta_k g_0||²+||beta_(k+q/2)g_0||² =
          (16/q) mu_z({0}) on every allowed pair,
          0 on the other pairs.                    (AB11)

This is a statement about the *transported contribution*,
not a lower bound on each observed line (other g_j can
interfere). Sum over all q/16 pairs to recover the full
original invariant mass exactly. At most a fraction
16 K/q of that contribution can be captured by ANY
K individual lines. In particular all the AB8–9 sparse
atomic budgets can hold when the original invariant mass
is ONE. The dense coherent projection, not a sparse
sampling or absolute energy at one frequency, is needed
to exclude it. The sign-corrected row in AB10 is the
exact remaining discriminator.

Hostile control: in the stationary binary odometer take
z=1 and aligned root=C_a, with the ACTUAL curved
F_2 masks. AB6–11 apply. Each root line is at most 16/q,
and yet the root has full primitive-shell energy one and
g_0=1. This is a formal countermodel to the proposed
spectral implication, not a second realization of literal
BBP forcing. A linear clock F(t)=t preserves binary
isometry but has a one-line spectrum, violating the
paired-flat law when q>16: genuine nonlinear native
curvature is load-bearing.

**Analytic aperture boundary:** in ES-03 the amplified
source slip at harmonic 16^a h becomes dephasing on
the shell [N,2N) when 16^a/N² grows (and the step
bound is satisfied). For a fixed h, the period q_a
is then much GREATER than N; no full temporal period
of its primitive shell fits in that same shell.
Conversely q_a=o(N) leaves amplified analytic slip
subcritical. Thus ES-03 cannot be coupled blindly to
AB8–11 by using a moving depth at the same aperture.
The exact root correction AB2 is small at every depth;
it is the persistent analytic orbit, not this fading
tail correction, carrying g_0. All diagonal work,
pairwise flatness, sparse Bessel bounds and full CRT
root divisibility can coexist with the analytic invariant
mode. A genuine selected-time bound on the dense
signed row AB10, or PB-X, remains OPEN.

## AB-06. Full weak spectral flattening by native lag-mask Bessel
(PROVED, inverse-depth limit, not original zero-atom exclusion)

For any fixed integer l!=0 put v=v2(l) and
D_l(t)=F_2(t+l)-F_2(t). Its Taylor coefficients B_j(t)
for j>=1 satisfy v2(B_j(t))>=j+v by the coefficient
translation in AB-03. For j=2 the leading k=1 term is
3 A_3(t) l of valuation 2+v; all higher k terms have
strictly higher valuation (A_(2+k) has valuation k+1).
Thus v2(B_2(t))=2+v, for ODD as well as even l. It
follows, for every nonzero even u, that

    v2(D_l'(t+u)-D_l'(t))=3+v+v2(u).               (AB12)

The j=2 term has this valuation and higher terms
are strictly more divisible. The same argument applies
to G(t)=D_l(t+a)-16^(a-b) D_l(t+b), a>b:
identical coefficient lower bounds, exact B_2 valuation,
and scaled derivative isometry on each parity class.

For q=2^B, m=ceil(B/2), L=B-m, h0 odd, assume
L>v+3. Split a full period into t=x+2^m y. Higher
Taylor terms vanish mod q since v2(B_j)>=j+v. Summing
the linear character in y is zero unless
G'(x)=0 mod 2^L. By derivative isometry on each parity,
all such x in one parity class agree mod 2^(L-v-3),
so at most 2^(m-L+v+3) survive per parity. Consequently

    |q^(-1) sum_(t mod q) e(-h0 G(t)/q)|
       <= min(1, 2^(v+4-floor(B/2))).               (AB13)

This elementary stationary-phase estimate applies equally
to D_l(t+a). It is genuinely a real-temporal-lag
difference of the native binary clock, valid also for
odd l where the exact zero autocorrelation of AB6 was
not asserted. No optimized constant claimed.

In the same time-first cluster let m_a=C_a(T^l) conj(C_a).
Its modulus is one. For a>b its ratio with m_b is the
character of G just estimated at q_a. The exact time
coordinate has Haar law mod each q_a (time runs through
each residue with the same limiting frequency), so

    |<m_b|m_a>| <= min(1, 2^(v+4-floor(log2(q_a)/2))).

Choose a0 with floor(log2 q0/2)>v+3. The geometric
factor between consecutive depths is 1/4. The scalar Gram
matrix of these lag masks therefore has operator norm
<=1+2^(v+4-floor(log2 q0/2))/3 by the same row sum as
AB8. Let the common analytic lag payload be H_l=(K^l z)
conj(z), of norm one. AB1 makes the actual root lag
moment exactly int H_l m_a in this cluster. By Bessel
(applied to the conjugated lag masks),

    sum_(a>=a0) | int e(l t) dmu_(w_a)(t) |²
       <= 1+2^(v+4-floor(log2 q0/2))/3.             (AB14)

This holds for ANY fixed nonzero lag, uniformly for
each common cluster, even when the original mu has
point spectrum. It proves for each cluster the entire
root spectrum mu_(w_a) converges WEAKLY to uniform
Haar in the inverse-depth limit, by density of
trigonometric polynomials. It also bounds the average
squared nonzero lag moment across depth uniformly
over clusters. It does not assert pointwise depth decay
uniformly over distinct clusters.

This strengthening makes the noncommutation of limits
more explicit: all fixed lag diagnostics of the root
can approach Haar even with an original invariant mass
of one. In that formal countermodel z=1 the root
spectra are the native curved-mask spectra themselves,
which flatten weakly while their entire mass remains on
the discrete primitive grid at every depth. Weak
spectral flattening is not an upper bound on a shrinking
or moving grid neighborhood and cannot close PB-X.

## Provenance and status
- Parent a800f6ad369fd8271312065989b2827be7cf0d79, Round VI PB1–PB11.
- VC-01 #963 at 903d8468c8cb60d8a70e1a307774f1ceeee81634
  supplies exact F_2(0)=0 and U_n=F_2(n).
- ES-01/03 and FCR/SCC in the same draft supply the analytic
  moment and signed fractional probe; no selected estimate assumed.
- AB4–11 use elementary 2-adic Taylor calculus, finite Fourier
  orthogonality and Hilbert-space projection estimates. Proofs
  above are new source-specialized derivations, not a claim of
  historical priority for these techniques.
- No pi-normality, RH, Collatz, physical action, or global selected
  zero-atom proof. Exact local finite tests and hostile controls
  supplement derivations; they cannot certify asymptotic transfer.
