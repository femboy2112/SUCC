# PRINCIPIA COMPLETIONIS ORDINALIS
## Native ordinal prime-clock energy, squarefree windows and the factorial blindness obstruction

2026-12-23. Additive research child of DEFORMATIONIS ELLIPTICAE #1005,
head e40766d7e9ea0ba68f8796db301ad66aa0b55260,
tree 190954ddcc26c693774e708bd76b53640d9ab568.
Independent SUCC route, not a proof of RH. The external-status convention
in [RH_HANDOFF](../../../docs/RH_HANDOFF.md) is retained; this packet
does not replay or use any reported external proof. No nontrivial zero
positions, empirical zero fits, or oracle for primes beyond the cutoff.

### Contract and provenance

The steelman is that early failure of a native completion should be
observable as excess energy in an ordinal walk, not that an off-line
zero requires an additional prime or that analytic continuation of
zeta itself halts at a zero. The common marks are N and its actual
integer successor, not independently sampled phases. The finite
observer obtains the minimal joint period of the clocks 1,...,N.
This is a new arithmetic observable on the existing integer carrier,
not an identification of BBP's four-pole clock with zeta.

- [CUCC](../../../docs/CUCC.md): common marked event, lawful paired
  reports and explicit unobserved complement.
- [TORI TA-05/07](../principia_tori_arithmetici/TORI.md): global
  rational deck sewing and non-discarded marked source; the present
  LCM clock is not that finite elliptic torsion group.
- [DEFORMATION](../principia_deformationis_ellipticae/DEFORMATION.md):
  complete residual and sheet carry retained; no equivalence between
  elliptic periods and zeta is assumed.
- [CHEBYSHEVI CH-02/05/06](../../2026-12-14/principia_chebyshevi/THEOREMS.md):
  prime-power translation recursions and one-pin growth criterion.
  The present route changes to the cumulative common-period history,
  directly integrated without compact Weil pins; the signed completed
  Weil form is NOT identified with a positive clock energy.
- [UMBRA](../../2026-12-22/principia_umbrae/UMBRA.md) and [VACUI](../principia_vacui_cofinalis/VACUUM.md):
  raw paths and complementary information remain typed separately.
  No new assertion about BBP normality.

Classical analytic inputs (not novelty claims): NIST DLMF
[25.2](https://dlmf.nist.gov/25.2), [25.4](https://dlmf.nist.gov/25.4),
[25.10](https://dlmf.nist.gov/25.10), [25.16](https://dlmf.nist.gov/25.16)
(E1--E4 prime count and RH error criterion);
Apostol, *Introduction to Analytic Number Theory*, Ch. 13;
Noam Elkies, [Math 259 PNT notes](https://people.math.harvard.edu/~elkies/M259.02/pnt.pdf);
Andrew Fiori, Habiba Kadiri, Joshua Swidinsky, [*Sharper bounds for
the Chebyshev function*](https://arxiv.org/abs/2204.02588) (Theorem 3.1,
half-odd-integer truncated Perron bound); Andreas Strömbergsson, [analytic number theory notes, §13](https://www2.math.uu.se/~ast10761/analtalt08/www_notes.pdf).
Only the standard symbolic zero-count and explicit formula, functional
equation, and analytic identities are used, not numerical zeros.

## CO-01. Minimal common clock and squarefree pigeon windows [PROVED]

Let L_0=L_1=1, L_N=lcm(1,...,N), N nonnegative integer.
Each valuation v_p(L_N)=max({k>=1:p^k<=N} union {0}).
Thus the actual transition L_N/L_(N-1) is p at N=p^k, otherwise
1. This uniquely marks the integer p and the depth k; retain both.
Set psi(x)=log L_floor(x), R(x)=psi(x)-x on x>=1, extend R(x)=0
on 0<x<1. This is the classical Chebyshev psi. On real x>=2:

    Q(x)=L_floor(x)/L_floor(x/2)
        = product_{x/2 < p^k <= x} p.

Each prime occurs at most once: p^(k+1)>=2 p^k, and the lower
endpoint is open. Therefore Q(x) is squarefree, including p=2.
Given x and a prime dividing Q(x), its depth is uniquely determined
by this half-open window. This is an exact ordinal pigeonhole fact,
not a random independence claim. No non-prime primitive label can
occur, but a collective cancellation deficit can occur without
new labels. Higher powers are not lost.

Define the local window discrepancy B(x)=R(x)-R(x/2). For x>=2,

    B(x)=log Q(x)-x/2,

while B(x)=-x on 1<=x<2 (the zero-origin boundary is necessary).
Reconstruction R(x)=sum_{j>=0} B(x/2^j) is literally finite at
each x, because below 1 the extension is zero. This provides exact
cofinal compatibility, not an omega-rule. The raw L_N states and
prime-depth marks, origin and cutoff are still kept; finite energy
is a report, not lossless tomography.

The Boolean-window intuition does NOT imply small discrepancy:
absolute weights are log p, not identical pigeon weights; treating
squarefree as a bound on their signed sum is refuted by CO-06.

## CO-02. Finite energy and invertible multiplicative window [PROVED]

For sigma>0 and finite X>=1 define

    E_sigma(X)= integral_1^X |R(x)|² x^(-2sigma) dx/x,
    V_sigma(X)= integral_1^X |B(x)|² x^(-2sigma) dx/x.

In logarithmic time t=log x use the exact half-density
f(t)=exp(-sigma*t) R(exp t), zero for t<0. With h=log 2, let
S_h f(t)=f(t-h) on [0,log X] with zero extension. It is a contraction
on this finite L² space; a=2^(-sigma)<1. The weighted window is
(I-a S_h)f. Triangle and reverse triangle give, for EVERY finite X,

    (1-a)^2 E_sigma(X) <= V_sigma(X) <= (1+a)^2 E_sigma(X).   (1)

The inverse sum of a^j S_h^j is finite on every finite window
and bounded in operator norm by 1/(1-a) uniformly in X.
No unresolved tail is set to zero at the moving upper boundary:
the causal shift reads only past source. The only zero extension
is the declared pre-origin. Any h>0 gives same estimates with
a=exp(-sigma*h), but h=log 2 supplies the squarefree arithmetic.
This is a stable inverse transport of actual histories, unlike
a projection keeping only one torus phase.

For integer n>=2, B(x)=b_n-(x-n)/2 on [n,n+1),
where b_n=log(L_n/L_floor(n/2))-n/2. Thus for sigma>0,

    V_sigma(infinity)<infinity
      iff sum_{n>=2} |b_n|² / n^(1+2sigma) <infinity.         (2)

Indeed the difference between B(x) and the step b_floor(x)
has absolute value <=1/2 at x>=2 and belongs to the weighted L²
space. On a unit cell the weight lies between (n+1)^(-1-2sigma)
and n^(-1-2sigma), uniformly comparable; the origin contributes
a finite positive amount. Finite cutoffs use these same inequalities
and retain the endpoint interpolation, not a sampled phase alias.

Next target: prove a source bound on the positive series (2)
for all sigma>1/2. Squarefree, causal invertibility and local
norm positivity alone cannot supply it.

## CO-03. Entire finite transform and exact completed pole charge [PROVED]

For finite X>=1 the observer computes the entire function

    W_X(s)= integral_1^X R(x) x^(-s-1) dx
          =(sum_{n<=X} Lambda(n)n^(-s)-psi(X)X^(-s))/s
             -(X^(1-s)-1)/(1-s).

Apparent s=0,1 singularities are removable at finite X; use the
integral there. The boundary psi(X)X^(-s) is mandatory even
at integer jumps (Stieltjes plus summation by parts). The missing
carry is the exact integral on (X,infinity) in any convergent
region, or an explicitly unresolved continuation elsewhere. For
Re s>1, unfolding the actual prime powers yields

    W(s)=-zeta'(s)/(s*zeta(s))-1/(s-1).

Use conductor one xi(s)=s(s-1)pi^(-s/2)Gamma(s/2)zeta(s)/2.
Writing digamma as Psi_G, the EXACT Gamma and pole completion is

    W(s)=-xi'(s)/(s*xi(s)) + 1/s² - 1/s
         - log(pi)/(2s) + Psi_G(s/2)/(2s).                   (3)

The apparent pole at 1 cancels, and the analytic side is not
discarded. The formula has a simple pole of residue -m/rho at
every nontrivial zero rho of multiplicity m. No zero position
is needed in the finite construction. The completion is a
meromorphic *logarithmic response*, not zeta itself.

Finite energy E_sigma(infinity) implies absolute integral
convergence and holomorphy on Re s>sigma by Cauchy--Schwarz:

    |W(s)| <= sqrt(E_sigma(infinity)/(2(Re s-sigma))).       (4)

The same inequality bounds the finite-tail transform with
sqrt(E_sigma(infinity)-E_sigma(X)) times
X^(-(Re s-sigma))/sqrt(2(Re s-sigma)).
Uniform compact convergence and the identity theorem recover (3).
In particular any rho with beta=Re rho>sigma is impossible.
Even a pole on the boundary beta=sigma is impossible with
finite energy: along s=rho+u, u>0, (4) is O(u^-1/2),
but the Laurent principal part is -m/(rho*u). Contradiction.

Hence E_beta(infinity)=infinity for every nontrivial zero.
When E_(beta+eps)(infinity) is finite, evaluate (4) at
rho+2eps (for sufficiently small eps>0 in an isolated
neighborhood); obtain the quantitative bound

    E_(beta+eps)(infinity) >= 2eps |W(rho+2eps)|²
                         = (m²/(2|rho|²)+o(1))/eps.          (5)

Interpret this as a lower bound in the extended reals even if
energy is infinite. In particular even if all zeros lie on the
critical line, the critical energy is not globally finite.
The correct target is EVERY sigma>1/2, not sigma=1/2, and
not a uniform bound as sigma decreases to 1/2.

On lines sigma where E_sigma is finite, Plancherel gives the
L² boundary Fourier transform of f. For tau>sigma, the entire
vertical integral satisfies E_tau(infinity)=(1/(2pi))
integral_R |W(tau+it)|² dt. This is the ordinary scalar Hardy
energy of a cumulative prime history, NOT Weil positivity.

## CO-04. Exact critical growth exponent, no maximal zero needed [PROVED]

Let Theta=sup{Re rho: rho is a nontrivial zero}, in [1/2,1]
by existence of zeros and functional symmetry. No assumption that
the supremum is attained. Then

    limsup_(X->infinity) log(1+E_sigma(X))/log X
         = 2 max(Theta-sigma,0),                            (6)

and the same holds for V_sigma by (1).

Upper: the classical truncated explicit formula at half-odd
integers x, take T comparable to x (e.g. x/2), gives
R(x)=-sum_(|Im rho|<T) x^rho/rho + O(log² x) in the standard
truncated formulation (or the corresponding absolute bound,
Fiori--Kadiri--Swidinsky, Thm 3.1). The standard zero count
N(T)=O(T log T) gives sum_(|Im rho|<T) 1/|rho|=O(log² T)
by partial summation, since only finitely many bounded heights
occur. Thus R(x)=O(x^Theta log² x) at half-odd integers; in each
integer cell psi is constant and R changes by at most 1, so
the bound holds everywhere. Insert it in E_sigma. At equal
exponents a logarithmic polynomial suffices, hence (6)'s upper.
This uses the classical explicit formula, not a SUCC proof of
the PNT or an evaluation at known zeros.

Lower: if Theta>sigma and the limsup were smaller than
2(Theta-sigma), take a real b strictly between the limsup and
2(Theta-sigma). Then E_sigma(X)=O(X^b) for large X. There
exists sigma+b/2<tau<Theta. Dyadic partition yields

    E_tau(infinity)
       <= sum_{j>=0} 2^(-2j(tau-sigma)) E_sigma(2^(j+1))
       < infinity.

But some zero has Re rho>tau by definition of supremum,
contradicting CO-03. If Theta<=sigma, nonnegative limsup
already provides the lower bound. This is a limsup, not
pointwise exponential growth or a finite verdict on RH.
At the critical line the exponent is exactly 2Theta-1.
It can be zero while the energy diverges (and under RH it
must diverge by CO-03).

Combining (1)--(4) with the classical von Koch bound gives

    RH iff for every sigma>1/2, E_sigma(infinity)<infinity
       iff for every sigma>1/2, V_sigma(infinity)<infinity
       iff for every sigma>1/2, the discrete squarefree-window
                              series (2) converges.

These are equivalent criteria, not a solved inequality.
A cofinal subsequence of uniform finite energy bounds for each
sigma suffices by monotonicity; bounded growth of just a finite
list does not suffice. For sigma>Theta energy is finite;
sigma<Theta forces divergence. At sigma=Theta, divergence
follows if the supremum is attained, not merely from (6).

## CO-05. Exactly why factorial completion can hide the residual [PROVED]

Let A(x)=log(floor(x)!) for x>=1, zero before; define the
factorial response C(x)=A(x)-2A(x/2), so at even integer 2m
it is log binomial(2m,m), and at odd integers the exact extra
factor is kept. Using the divisor identity sum_(d|n)Lambda(d)=log n,

    C(x)=sum_{d<=x} Lambda(d) (floor(x/d) mod 2)
        =sum_{j<=x} (-1)^(j+1) psi(x/j)
        =log Q(x) + sum_{j>=1}
          [psi(x/(2j+1))-psi(x/(2j+2))].                    (7)

The last sum is finite, a positive lower-window carry (NOT noise).
The first window is squarefree; the additional disjoint
intervals can capture multiple depths of the same prime.

The exact finite inverse is

    psi(x)=sum_{d<=x} b_d C(x/d),
    b_d=sum_(2^j|d) 2^j mu(d/2^j).

Here b is the Dirichlet inverse of (-1)^(d+1), since
eta(s)=(1-2^(1-s)) zeta(s) and 1/eta has these coefficients
in a sufficiently right half-plane. Equivalently finite
Dirichlet convolution proves it without convergence assumptions.
For d=2^a m with m odd, b_d=mu(m) for a=0, and
2^(a-1) mu(m) for a>=1. The named b_d is unrelated to the
window discrepancy b_n in CO-02. In particular the unconditional
inverse bounds cannot be inferred from positivity of C.

Stirling with the floor errors retained gives C(x)=x log 2+O(log(2x)).
Its renormalized Mellin response C_0(s)=integral_1^infinity
[C(x)-x log 2]x^(-s-1)dx is holomorphic on Re s>0.
For Re s>1, absolute interchange in (7) yields the EXACT

    C_0(s)=eta(s) W(s) + [eta(s)-log 2]/(s-1).               (8)

The last term is holomorphic at s=1 (eta(1)=log 2).
At every hypothetical nontrivial zero, eta vanishes at least
to the multiplicity of zeta and erases W's pole. Thus the
beautiful Stirling-scale factorial completion is intrinsically
blind to the very pole that would obstruct ordinal energy.
The prime-power labels have not vanished; the convolution has
a transfer zero. Equation (8) is a concrete source-faithful
counterexample to the inference from smooth analytic completion
of the factorial clock to smooth completion of its inverse.
The finite inverse is exact but a cofinal uniformly controlled
inverse at the needed half-density is NOT proved. This is an
explicit missing coupling, not a paradox about infinity.

## CO-06. Adversarial source boundaries [PROVED / REFUTED inference]

1. Fake composite mark at 6, weight log 6: changes R by the
   step log 6 on [6,infinity). Its squared energy is finite
   for every sigma>0, so convergence is invariant under this
   alteration. Raw prime marks and finite energy certificates
   detect the source change; boundedness alone cannot identify it.
2. Primitive-only projection removes H(x)=sum_{k>=2,p^k<=x} log p.
   Trivially H=O(sqrt(x) log²(2x)); hence H is in weighted L²
   for sigma>1/2. The cofinal criterion is equivalent with
   primitive-only count at those weights, but H is retained
   as a deterministic complementary vector. At sigma=1/2
   this bound does NOT permit dropping it. Cross terms are
   signed, and the raw decomposition is not an independent
   probability law. A binomial smooth residual cannot justify
   dropping (7)'s lower terms.
3. Prime-only signed weight controls: fix alpha in (1/2,1).
   Modify only primitive marks at p>P by +/- c p^(alpha-1) log p,
   0<c<1; weights remain positive. By PNT for theta and partial
   summation the cumulative difference has asymptotic
   2c x^alpha/alpha. Both variants have identical finite prefix
   and genuine prime support, yet their difference has infinite
   energy for sigma<=alpha, so at least one fails the desired
   bound. This tests support-based inference, not authentic
   arithmetic; exact LCM labels distinguish the weights.
4. Matched non-Euler controls: choose p>P prime and c,d in
   (1,p), cd=p, c!=d. For F(s)=(1-c p^-s)(1-d p^-s),
   p^(s-1/2)F(s) is invariant under s->1-s. The alternative
   c=d=sqrt(p) puts the multiplier zeros on the line; with
   c!=d they are at real parts log_p c and log_p d.
   Both multipliers use only p and its powers, match the
   original initial log-derivative source through N<p, and
   have same added conductor p² and same Gamma factor AS EACH
   OTHER when multiplying xi. They do not match genuine
   conductor one; retain that difference explicitly. Their
   functional symmetry and finite-support prime harmonics
   do not enforce the line. The perturbed Dirichlet function
   is zeta times F, not an Euler product with authentic factors.
   No nontrivial zero positions enter construction.
5. Wrong half-density: for sigma>1 the energy is finite
   unconditionally already from R=O(x log(2x)); (6) locates
   the scale that actually matters. Local squarefree windows
   or critical-energy numerics do not distinguish every
   possible off-line tail; quantitative global bound needed.

These adversaries refute support-only, finite-prefix-only,
factorial-smoothness-only and positive-norm-only proof routes.
No countermodel is represented as actual zeta. Preserve full
integer history, phase/conductor and archimedean terms, all
window orientations and omitted future; finite reports can
never certify an unbounded unobserved tail on their own.

## CO-07. Rigidity frontier and discriminating ladder [OPEN]

Primary object: authentic signed common-period history R.
Observable: all critical-plus-epsilon weighted squarefree
window discrepancies, with exact invertible transport.
Success: uniform bound on E_sigma(X) for all X for each
sigma>1/2; equivalently (2). Residual: collective signed
prime cancellations, NOT missing prime-coordinate labels.
Closure wall: pointwise local structure and factorial
normalization both survive the hostile controls. The
factorial inverse's multiplier contains the very spectral
zeros whose absence to the right is the desired result.

Dependency cuts ranked by mathematical leverage (qualitative,
not probabilities): (1) squarefree causal window + discrete
energy (chosen: exact reversible transport, direct hostile
probe); (2) factorial normalization inverse (orthogonal
observable, exact blindness receipt, no uniform inverse yet);
(3) Hardy pole-charge transport (different scale and analytic
domain, exact growth and lower bounds, not a source inequality);
(4) original Weil pin route (independent signed form, requires
a separate source-derived positivity proof). These are
complementary; no inferred equality of forms.

Predeclared finite probes: direct integer LCM vs sieve prime
marks must agree at each tick; factorial parity and inversion
must recover the complete clock and nontrivial lower carry;
analytic cell energy must lie within independently integrated
positive rational boxes; lag energy must satisfy (1); fake-six
mutation must leave prefix and alter future. Fail = any
identity/enclosure violation; ambiguous = overlapping energy
intervals for comparative numerical claims, not evidence of
equal energies. Finite probes check local implementation,
not global convergence. Stronger next probe: develop a
source-derived cross-window cancellation estimate on b_n in
(2), with a proved uniform tail bound or obstruction beyond
all the prefix/prime-support controls. Test the same bound
against finite-factor reflection controls and positive
prime-reweighting before promotion. No zero coordinates are
permitted as inputs.

The stable-window frame dominates naive finite pigeon counting
for reconstructing and measuring the signed cumulative
discrepancy; it recovers the original criterion and exposes
the factorial-transfer blind spot. It is not a proof of the
remaining analytic bound. Truth states and receipts: CLAIMS.md.
RH PROVED BY THIS PACKET: NO.
