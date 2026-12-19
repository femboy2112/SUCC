# PRINCIPIA RIGIDITATIS ADJUNCTAE
## Authentic prime loops, adjoint compatibility and a completed signed wavefront

2026-12-17. Base authenticated commit 4f62ae9ad383c928924b9ca51712321da417b1b0,
tree 9be466545b6871df70a7b9f32cbf39e53bd81837, draft #934.
Read-only donors [RR-01–08](../../2026-12-16/principia_routing_rigidity/MANUSCRIPT.md),
[UZ-1–2](../../2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md),
[RH handoff](../../../docs/RH_HANDOFF.md). No imported originals altered.
Conductor one, untwisted Riemann zeta, genuine positive integers, no
nontrivial zero locations used as inputs. RH_PROVED (by SUCC): NO.

Steelman: a forward arithmetic character and its reciprocal observer
become adjoint-compatible on the critical line; a feedback loop should
supply the authentic prime-power coefficients, not a fitted spectral
model. Pass: explicit lossless loop, exact source and aperture law,
completed reflection with its boundary terms, and hostile arithmetic
and non-Euler controls. Ultimate pass would be a source-derived
positive completed Weil form or a self-adjoint spectral identification;
neither is asserted. A cyclic diagram is not itself an isometry.

## AR-01. Loop colligation and local adjoint rigidity (PROVED LOCAL)

Put z=s-1/2, a_p=log p, r_p=p^-1/2, w_p=exp(-a_p z).
Use the actual real prime p, with no free fit of the half-density.
The log translation U_a on L²(R,dx), (U_a f)(x)=f(x-a),
is unitary with U_a*=U_-a; with Fourier convention exp(-itx)
its multiplier is exp(-ita). Inverse and conjugate of w_p
coincide iff Re z=0. The centered arithmetic character is the
matrix multiplier of this translation on the imaginary axis,
not an L² vector when treated as a plane wave.

Let t_p=sqrt(1-r_p²). Couple an incident scalar i and an internal
return v to outgoing scalar o and internal launch q:

    [o]   [-r_p  t_p] [i]
    [q] = [ t_p  r_p] [v],      v=w_p q.

The real orthogonal 2x2 matrix is its own adjoint and inverse.
Solving for q gives

    q=t_p i/(1-r_p w_p),
    o=B_p(w_p)i,    B_p(w)=(w-r_p)/(1-r_p w).

Thus, away from poles,

    1-|B_p(w)|² = (1-r_p²)(1-|w|²)/|1-r_p w|²,
    |i|²-|o|² = (1-|w|²)|q|².                         (1)

The loop is lossless when |w|=1, not from closure alone.
Moreover

    B_p(1/w)=1/B_p(w),
    B_p(1/conj(w))=1/conj(B_p(w)).

Consequently the meromorphic scattering has
B_p(w_p(1-conj(s)))=1/conj(B_p(w_p(s))).
It is strictly contractive in Re s>1/2, lossless on the line
and expansive in Re s<1/2 away from poles. This is an exact
local adjoint compatibility law in a genuine arithmetic loop.
The label p matters to its delay and coupling; unitarity alone
does not force that label. A loop with a nonunitary propagation
factor, e.g. w=0, has reflection but not losslessness.

**Minimal-feedback rigidity.** Fix 0<r<1 and require a scalar
degree-at-most-one transfer H(w)=(alpha+beta w)/(1-rw) that
is lossless at every |w|=1, nonconstant (no cancellation), and
H(1)=1. Comparing the constant and first Fourier coefficients
of |alpha+beta w|²=|1-rw|² gives
    |alpha|²+|beta|²=1+r², conj(alpha) beta=-r.
Thus the unordered squared magnitudes are {1,r²}. If
|alpha|=1, H is constant by cancellation. Otherwise
alpha=-r beta, |beta|=1, and H(1)=1 forces beta=1.
Hence H=B_r uniquely. The authentic resolvent denominator
and minimality plus boundary flux conservation fix the
local feedback; arbitrary additional all-pass cycles are
excluded by the degree constraint, not by losslessness alone.

The Cayley response in the right half-plane is
    (1+B_p)/(1-B_p)=(1-r_p)/(1+r_p) coth(a_p z/2).
It has strictly positive real part there by (1) and
Re((1+B)/(1-B))=(1-|B|²)/|1-B|².
It is pure imaginary on the unitary axis away from
singularities. This is a finite passive-response certificate
in the correct normalized loop chart, not the completed
xi logarithmic derivative.

For a finite nonempty bank P, product scattering B_P=prod B_p
has the same strict interior / exterior modulus dichotomy.
Its zeros, however, are at Re s=1 (w_p=r_p), poles at Re s=0
(w_p=1/r_p), and not on the unitary axis. Hence even the exact
unitary feedback kernel must NOT be identified with xi as a
spectral determinant. The reflection interchanges zeros with
poles here, rather than confining zeros to its fixed line.

Remove the one bare traversal (de-wind):

    S_p(s)=w_p^-1 B_p(w_p)
          =(1-p^{-(1-s)})/(1-p^{-s})
          =zeta_p(s)/zeta_p(1-s), zeta_p(s)=(1-p^-s)^-1. (2)

This is a ratio of two Euler factors, not the Euler factor itself.
Dewinding no longer implies interior contractivity.
For genuine p the forward resolvent is (1-r_p w_p)^-1;
the two orientations retain the same return coefficient r_p.
Each loop is a classical scalar Blaschke/Schur realization.
The source-specific use and wavefront statements below are local
derivations, not a claim of priority for the classical machinery.

## AR-02. Phase derivative = exact prime-power bank (PROVED LOCAL)

On s=1/2+it, w=e^-ita. A continuous local phase of B has
derivative

    -d/dt arg B_p(e^-ita)
      = a_p (1-r_p²)/|1-r_p e^-ita|²
      = a_p [1+2 sum_(k>=1) r_p^k cos(k a_p t)].        (3)

Proof: logarithmically differentiate B and use the geometric
series (or differentiate the real and imaginary parts).
All series are absolutely convergent for each p; no analytic
continuation or zero input here. The bare delay is a_p.
For de-wound S_p,

    -d/dt arg S_p = 2 sum_(k>=1) (log p) p^-k/2 cos(t log p^k).

In particular the phase ordering is the actual Chebyshev
process: put X_p=cos(a_p t), then cos(k a_p t)=T_k(X_p),
T_0=1, T_1=X_p, T_(k+1)=2 X_p T_k-T_(k-1).
The return kernel is the exact Chebyshev resolvent
    1+2 sum_(k>=1) r_p^k T_k(X_p)
         =(1-r_p²)/(1-2 r_p X_p+r_p²).
The chronological truncation after K returns has uniform
error at most 2 a_p r_p^(K+1)/(1-r_p) in the delay (3).
The prime scale sets the delay and attenuation, Chebyshev
transport fixes every higher return; changing the initial
phase rotates the source and odd/even returns change.
This is a direct local bridge to generalized Chebyshev
phase routing, without assuming RR's BBP observer is
the same as the prime-power Weil observer.

The same law is obtained by differentiating the convergent
log Euler series in the local half-plane Re s>0 and taking
the real part on the line. It is exactly twice the negative
real part of the local zeta log derivative. The coefficient
is log p, not log(p^k), and each return carries p^-k/2,
not p^-k or a repeated k-dependent primitive.

On L²(R,dx) define the bounded self-adjoint one-prime
Poisson loop kernel

    K_p=I+sum_(k>=1)r_p^k (U_{k a_p}+U_{-k a_p}).
    a_p K_p = i B_p(U_a)^* d_t B_p(e^-ita) (multiplier form).

The last equality is understood in the Fourier multiplier
chart, not as an operator derivative of a fixed U_a. Spectral
bounds from (3):

    (1-r_p)/(1+r_p) I <= K_p <= (1+r_p)/(1-r_p) I.

Removing the bare traversal leaves K_p-I, whose Fourier
multiplier has both signs. The signed prime-side Weil kernel
is -a_p(K_p-I). It is *not* a positive norm merely because
the originating colligation is unitary.

For a finite bank P and real even test f, Fourier inverse
pairing of the de-wound delay gives exactly

    sum_(p in P,k>=1) a_p r_p^k [f(k a_p)+f(-k a_p)].

This is the authentic Mangoldt distribution
D=sum_(n>=2) Lambda(n)/sqrt(n) (delta_(log n)+delta_(-log n))
after all primes in the aperture have activated.

## AR-03. Activating-wavefront operator and sharp stress (PROVED LOCAL)

Let I be an interval of length L>0, P_I multiplication by
its indicator, and f in L²(I) extended by zero. The new
prime-power at n=p^k, delay a=log n, coefficient c=log p/sqrt n,
contributes the exact compressed signed operator

    Delta_n(L)=-c P_I(U_a+U_-a)P_I.                  (4)

No contribution when L<=a (contacts of Lebesgue measure zero).
For L>a the norm is

    ||Delta_n(L)|| = 2c cos(pi/(m+1)), m=ceil(L/a).   (5)

This holds for every real L,a>0, including integer L/a.
Proof: translate I to [0,L). Partition almost every x as
x=y+ja, 0<=y<a, j>=0. This disintegrates L²(I) into finite
chains of lengths floor(L/a) or ceil(L/a) (empty fibers
ignored). On a chain of length d the compressed shift plus
adjoint has tridiagonal adjacency with Dirichlet endpoints.
Its eigenvectors have entries sin(pi l(j+1)/(d+1)),
eigenvalues 2 cos(pi l/(d+1)), l=1,...,d. The maximal
chain exists on a positive-measure subset; its largest
absolute eigenvalue is the stated norm. For m=1 all zero.
For m>=2 the extreme eigenvalues are opposite; (4) is
indefinite even though every local scattering is lossless.
A function on a maximal fiber with the sine or alternating
sine vector attains each extreme in L²; smooth compactly
supported approximants retain the signs by density and
boundedness of the operator.

In particular when a<L<=2a, the norm is exactly c and the
new loop supplies a paired edge with eigenvalues ±c on
a nonzero fiber, zero on any unpaired fiber. Thus a genuine
wavefront activation has a stress scale log p/sqrt(p^k),
with sign controlled by relative phase of the observer
on the two rails. Positive coupling is not automatic.
The exact arithmetic-only quadratic form on a finite aperture is

    W_prime(g)=-2 sum_(p^k<exp L) log(p)/sqrt(p^k)
                         Re <g,U_(log p^k)g>.

This is finite and the error from omitting any subset of
activated powers is at most ||g||² times the sum of (5)
over those powers. This is an operator norm certificate
for a finite aperture, NOT a uniform global stress bound.
The norm oscillatory signs need not cooperate across
incommensurate log delays; one must use the joint kernel.

## AR-04. Source authentication and non-Euler countermodels (PROVED LOCAL)

A bank of primitive integer loops q>=2 with real multiplicities
m_q (locally finite, actual bank m_q=1 for primes, 0 otherwise)
and fixed attenuation q^-1/2 produces the forward lag weights

    sqrt(n) c_n = sum_(q^k=n) m_q log q.

Triangular induction recovers the primitive multiplicities:

    m_n = [sqrt(n)c_n - sum_(q^k=n,k>=2)m_q log q]/log n.

Thus on every finite aperture the exact signed lag source
distinguishes/authenticates the integer primitive bank
within this declared model class. No inference from bare
unitarity: a fake composite loop q=6 is perfectly lossless
and creates c_6=log 6/sqrt 6 where the genuine bank has zero.
Wrong attenuation r=p^-1 or a sign phase w->-w also preserves
lossless modulus but changes every return or its odd returns.
A conductor phase cannot be inferred from losslessness.

Matched non-Euler control: choose p=5,q=7, x=p^-z,y=q^-z,
a=p^-1/2,b=q^-1/2 so a+b<1. Compare the genuine two-loop
denominator D_E=(1-ax)(1-by) with D_N=1-ax-by.
Both have no zeros in the closed bidisk (a+b<1). Both
reciprocal scattering maps

    B_D(x,y)=xy D(1/x,1/y)/D(x,y)

have unit modulus on the two-torus and reciprocal conjugate
symmetry with real coefficients (the numerator is polynomial).
The de-wound log denominator series agree on every pure
power of x or y. But -log D_N has coefficient ab on xy,
where -log D_E has none. Hence the non-Euler source gains
log(35)/sqrt(35) at log 35. This is an exact matched local
non-Euler Dirichlet-polynomial control, not a completed
Davenport–Heilbronn L-function. It violates arithmetic
multiplicativity while preserving pure-prime terms and
unitary reciprocal scattering. The mixed source, not a
norm or phase-only local symmetry, detects the defect.

## AR-05. Native Mellin adjoint completion (CLASSICAL identity, local derivation)

The preceding prime construction does not alone yield the
global reflection: the Archimedean carrier and boundary
terms must participate. Recover the integer carrier by the
fundamental theorem of arithmetic. For Re s>1 the true
prime loop resolvents multiply absolutely to the integer
Dirichlet series, and the real Gaussian Mellin integral gives

    Z(s)=pi^-s/2 Gamma(s/2) prod_p zeta_p(s)
        = (1/2) integral_0^infty (theta(u)-1) u^(s/2) du/u,
    theta(u)=sum_(n in Z) exp(-pi n² u).

Poisson summation of the Gaussian (Fourier convention
exp(-2 pi i x y)) gives theta(1/u)=sqrt(u) theta(u).
For x=log(u)/2 the half-density Theta(x)=e^(x/2)theta(e^(2x))
is even, exactly invariant under the unitary log inversion
R f(x)=f(-x). The multiplication operator X by x is
self-adjoint on its natural domain and R X R=-X.
Complex conjugation C is antiunitary, commutes with R,
and C e^(zX) C=e^(conj(z)X) on the natural domain.
For the generalized plane wave exp(zx), R and C agree
pointwise exactly on the line Re z=0; equivalently
the oriented characters are adjoint-compatible.
This is an involution of the full real/prime-completed
carrier, not a theorem from the finite Euler factors alone.

Define the even aperture kernel q(x)=Theta(x)-e^(|x|/2)
= e^(|x|/2)(theta(e^(2|x|))-1). Split the integral at u=1,
use Poisson, and integrate the two removed elementary terms.
For Re s>1, then by meromorphic continuation,

    Z(s)=1/(s(s-1))+ integral_R q(x) e^(zx) dx.         (6)

Indeed the elementary tail is 1/(s-1)-1/s.
The remaining integral is entire, since q has superexponential
tails. Thus (6) constructs Z(s)=Z(1-s) including its poles,
from primes -> integer carrier -> Gaussian adjoint inversion.
The center and its 1/2 shift are fixed by the real
Fourier half-density, not an arbitrarily chosen spectral fit.
For xi(s)=s(s-1)Z(s)/2 we get an entire reflection and reality
identity xi(s)=xi(1-s), xi(conj(s))=conj(xi(s)).
This is the classical Riemann functional equation in this
specific adjoint chart, not a new proof of RH.

There is a stronger useful kernel identity. q'(0+)=-1/2
because Theta is smooth even and the removed half-density
has derivative 1/2 at zero; q'(0-)=+1/2. Thus distributionally
q''=q''_reg-delta_0, and integration by parts yields

    xi(s)=integral_R Phi(x) e^(zx) dx,
    Phi(x)= (q''_reg(x)-q(x)/4)/2.                     (7)

For x>=0, y_n=pi n² e^(2x), this kernel is
    Phi(x)=sum_(n>=1) (4 y_n²-6 y_n)e^(x/2-y_n),
extended evenly. Each term is positive because y_n>=pi>3/2.
The singular contact cancels the 1/2 pole-normalization
constant exactly. The differentiation is justified by
locally uniform convergence of differentiated theta sums
and rapid decay at infinity. No zero locations used.

On H=L²(R,Phi(x)dx), Omega=1/sqrt(xi(1/2)), X self-adjoint
multiplication by x, we have the exact unitary matrix element

    xi(1/2+it)/xi(1/2)=<Omega| exp(it X) |Omega>.       (8)

Reflection corresponds to R X R=-X and R Omega=Omega;
conjugation to the adjoint of exp(it X).
Unitary *matrix element*, not determinant of a self-adjoint
generator with zeros as eigenvalues! The sector is genuine
but the spectral identification is a separate unknown.

Hostile control: the positive even finite measure
delta_-a+c delta_0+delta_a, a>0,c>2, has transform
2 cosh(az)+c, with zeros
z=(±arcosh(c/2)+i(2j+1)pi)/a, off the imaginary axis.
Convolving with a positive centered Gaussian makes a smooth
positive even kernel (entire bilateral Laplace transform)
and multiplies by a zero-free Gaussian transform; the
off-axis zeros persist. Hence even a positive reflection-
symmetric kernel with a genuine self-adjoint unitary group
does not by itself give a zero-line theorem.

## AR-06. Full signed completion and exact source-to-Weil map (CLASSICAL formula,
local rederivation of prime side and finite aperture interpretation)

For real even f in C_c^infty(R) set
F(s)=integral f(x)e^((s-1/2)x) dx, h(t)=F(1/2+it).
The Fourier pair uses h(t)=integral f(x)e^(itx)dx and inverse
with exp(-itx)/(2pi). In the standard Guinand–Weil formula:

    sum_(rho) F(rho)
      = F(0)+F(1)
        + (1/(2pi)) integral_R h(t)
            [Re psi(1/4+it/2)-log pi] dt
        - 2 sum_(p,k>=1) (log p)p^-k/2 f(k log p).      (9)

rho indexes zeros of xi with multiplicity, not numerical
construction inputs. For a compactly supported test, only
finitely many prime powers occur. This version follows
from the classical explicit formula (e.g. Carneiro notes
cited below); one can also see normalization by the
logarithmic derivative on Re s=c>1:

    xi'/xi=1/s+1/(s-1)+(1/2)psi(s/2)-(1/2)log pi
                         -sum_(p,k) log(p)p^-ks.
Reflection moves the second contour to c. Fourier inversion
produces the last sum with coefficient 2; the rational
boundary terms integrate to F(0)+F(1). The Gamma term
moves to Re s=1/2 without poles in between, giving (9).
The use of the classical contour/zero-counting estimates
is not a new theorem here (h decays faster than any power
in fixed horizontal strips). The series in the original
Dirichlet half-plane is absolutely convergent; do NOT
evaluate the unregularized Euler sum on the critical line.

For g in C_c^infty(I), autocorrelation f=g*reflect_conj(g),
take its real even part, equivalently
Re <g,U_x g>. By (9) the exact source-complete quadratic
form on this test is the pole contribution plus the
Archimedean term plus the signed compressed operators
Delta_n from AR-03 (equation (4)).
Indeed the prime part equals sum <g,Delta_n g>.
For complex g the symmetric real-even test suffices:
the full zero sum for f equals its even part by reflection,
and the same source formula follows. This identifies a
literal signed completed Weil test from the unitary-loop
phase delays plus classical completion. It does not show
the sign. Classical Weil positivity for all autocorrelations
is a criterion for RH; this packet derives a representation
of the test, not a new proof of the criterion or of positivity.

**A quantitative small-aperture foothold (PROVED LOCAL).**
Here is one noncircular completed (not auxiliary) lower bound.
Write A(t)=Re psi(1/4+it/2)-log pi. The digamma series gives
    A(t)-A(0)=sum_(n>=0) y²/[(n+1/4)((n+1/4)²+y²)], y=t/2.
The terms are nonnegative and increasing with |t|.
Classical reflection/duplication gives
A(0)=-EulerGamma-pi/2-3 log 2-log pi > -6, using
EulerGamma<1, pi/2<8/5, log 2<7/10, log pi<6/5.
At |t|>=48 the first 32 rational terms at y=24 already
sum to >7 (exact rational check in probe.py), hence A(t)>1.

For g supported on an interval of length L, Parseval and
Cauchy give (1/2pi) int_(|t|<48) |ghat(t)|² dt
<= (48L/pi)||g||². The Archimedean contribution for the
autocorrelation test is therefore >= (1-7*48L/pi)||g||².
The pole term is 2 Re(G(1/2) conj(G(-1/2))) with
G(z)=int g(x)e^(zx) dx; it need not be positive.
Translating I to the centered interval (the product invariant)
bounds its magnitude by 2 L exp(L/2)||g||². If L<=1/200,
no prime power fits the aperture, 48L/pi<2/25 and
2 L exp(L/2)<1/50. Thus
    W_completed(g) >= (2/5)||g||²,   0<L<=1/200.     (10)
All norms here are ordinary L² norms; this follows from
the exact completed form (9) on its compact smooth
autocorrelation domain. The constants are deliberately
coarse and the aperture precedes the first prime arrival.
It is an elementary local foothold, not a cofinal
positivity claim. The next verdict-changing test is an
effective bound surviving genuine prime arrivals and
the indefinite phase-sensitive stresses (4).

## AR-07. Infinite-product and scattering-ratio obstruction (PROVED LOCAL)

Finite complete feedback banks have unitary boundary.
However the un-dewound product B_P(s) collapses locally
uniformly to zero throughout Re s>1/2 as P exhausts primes:
on any compact with Re z>=epsilon>0, each new factor has
modulus <=(p^-epsilon+p^-1/2)/(1-p^(-epsilon-1/2)) ->0.
Each factor is contractive there, giving the claimed collapse.
The limit cannot be a nonzero inner function with unitary
boundary. A naive infinite lossless loop product therefore
does not produce a global spectral object.

The de-wound factors S_p(s) have the formal Euler ratio
(2); numerator and denominator Euler expansions have no
common region of absolute convergence (need Re s<0 and
Re s>1). At t=0 the de-wound accumulated phase derivative
diverges, since sum_p log(p)/(sqrt p-1) diverges (already
sum_p 1/p diverges). The prime lag distribution is locally
finite but not tempered: a positive tempered measure on
the positive half-line has polynomial mass growth, so
its Laplace integral with every positive damping is finite.
At damping 1/2 the present mass integral is
sum_n Lambda(n)/n=divergent, from the log derivative at
s=1+ and positivity of its terms. This is why compact
log-lag aperture tests and analytic boundary regularization
are load-bearing; no unregularized whole-line Schwartz
Fourier limit is claimed.

Define the continued ratio using the two meromorphic zeta
functions from their genuine source, not a limit of their
naive simultaneous Euler products. By (6),

    S_reg(s)=zeta(s)/zeta(1-s)
            = gamma(1-s)/gamma(s),
    gamma(s)=pi^-s/2 Gamma(s/2).

On Re s=1/2 this has unit modulus, including by removable
continuation at common zeros. The completed ratio
Z(s)/Z(1-s), or xi(s)/xi(1-s), is identically 1.
This phase relation is exact but forgets the common zero
divisor. For every real-even entire E(z) nonzero identically,
multiplication by E(s-1/2) leaves the completed ratio
unchanged wherever defined, hence meromorphically everywhere.
Take E(z)=z²-1/16; it places zeros at 1/4 and 3/4 without
changing either reflection or the ratio. This is a symmetry
countermodel, not a second authentic Euler-completed zeta.
It proves the *ratio observable* cannot locate the common
zeros without further source/amplitude data. Even exact
unitarity of the global continued ratio is insufficient.

## AR-08. Next rigidity gate

The natural object to study is not a bare product phase
but the Hermitian completed aperture form in (9).
For true integer primes, the joint stress must account
for the indefinite compressed shift contributions of
(4), the exact Archimedean generator and pole contact.
Prove a source-sensitive lower bound (or a genuinely
self-adjoint spectral determinant with the right divisor)
uniform under cofinal apertures, after validating the
domain and normalization. This is the missing global
arrow. Hodge and chronological geometry from RR-02/03
may suggest a method of decomposing the signed operators,
but no BBP rank-to-Weil identification or physical
spacetime theory is inferred.

Our local loop operator is a positive, explicitly
normalized unitary dilation. Its de-wound source is
signed. The native archimedean involution closes the
classical scalar reflection; the sign of the completed
quadratic form cannot be read from this closure alone.
That distinction is the result.

## Sources and conventions

- NIST DLMF §25.4 (reflection), https://dlmf.nist.gov/25.4
- NIST DLMF §5.5 and §5.7 (digamma relations and series),
  https://dlmf.nist.gov/5.5 and https://dlmf.nist.gov/5.7
- N. Elkies, Harvard M229 notes on the zeta function, classical
  theta/Poisson proof, https://people.math.harvard.edu/~elkies/M229.09/zeta1.pdf
- E. Carneiro, *Fourier analysis and number theory*, ICTS July
  2023 notes, explicit formula, https://www.icts.res.in/sites/default/files/seminar%20doc%20files/ICTS_India_V2.pdf
- All local feedback, aperture, reconstruction and countermodel
  algebra above is derived explicitly. Independent source
  and exact finite algebra tests: see probe.py, probe.json
  and VALIDATION.md.

## Ledger

AR-01 local lossless prime feedback and strict axis: PROVED LOCAL.
AR-02 exact phase derivative and signed prime weights: PROVED LOCAL.
AR-03 sharp finite-aperture wavefront norm and indefinite signs:
PROVED LOCAL. AR-04 primitive reconstruction and matched non-Euler
source discrimination: PROVED LOCAL. AR-05 classical theta reflection
in a unitary adjoint chart, exact positive matrix element:
CLASSICAL / PROVED LOCAL derivation. AR-06 completed explicit
formula and exact finite arithmetic piece: CLASSICAL / PROVED LOCAL
representation. AR-07 collapse and ratio information loss:
PROVED LOCAL; inference from unitary ratio to zero-line rigidity
REFUTED by countermodels. AR-08 global completed positivity and
spectral identification: OPEN (SUCC route). No change to external
RH status or other SUCC conjectures.
