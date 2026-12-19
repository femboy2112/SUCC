# PRINCIPIA TEXTURAE ARITHMETICAE
## The source-induced arithmetic worldsheet, its curvature, and marked sewing

2026-12-17. Additive continuation of #935 TRIADIS ADJUNCTAE at
c3f81402d2437de63b585dc2be0e98fddba901b7 (tree d68d385f00ce714724b474790d7625812af0daea);
read-only #934 AR-01–08 at 3e93efce9b06fd03ceb5d8179cef8b2bb653b6df.
No imported originals or physical model modified. RH_PROVED by SUCC: NO.
Pi normality and universal Collatz OPEN. No nontrivial zeta zero positions
used as construction inputs.

Maintainer's hypothesis: the virtual field is a two-dimensional relational
sheet, actualized by compatible SUCC and FUCC contacts on the real carrier.
Strongest faithful test: identify a particular marked-state realization
using the existing prime spectrum and completed amplitude, prove real rank,
compute metric and curvature from source coefficients, derive orientation /
sewing maps rather than insert a drawing, and formulate the strongest exact
variational meaning of actualization. Neither the existence of two reports
nor a unitary loop implies a two-dimensional manifold or a physical string.

Read-only dependencies:
[UC-01–02](../../2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md),
[PX-01–06](../../2026-12-14/principia_pontis_ex_cucc/THEOREMS.md),
[NM-03–08](../../2026-12-14/principia_nummi/THEOREMS.md),
[FS-01–05](../../2026-12-16/principia_frobenii_scaling_site/MANUSCRIPT.md),
[AR-01–08](../principia_rigiditatis_adjunctae/MANUSCRIPT.md),
[TA-01–07](../principia_triadis_adjunctae/MANUSCRIPT.md).
CUCC is the realized same-source refinement, not a product of independent
samples. All curvature conventions below are those of the unscaled
Fubini–Study metric g=Re(Q); changing metric normalization changes curvature.
The term worldsheet here names a two-dimensional information geometry, not
a conformal string action, Lorentzian worldsheet, or physical virtual field.

## TEX-01 — A native two-direction realization and the inverse-clock crucible
(PROVED LOCAL for this marked preparation)

Let H=ell²(N_+) with the genuine address basis |n>, L=log n on its
multiplication domain, X=-L. This spectrum is fixed by unique prime
factorization L(n)=sum_p v_p(n) log p (NM-03, FS-01, TA-04). Let
U_t=e^(itX) and H_b=e^(bX/2), b>1. The first is unitary and the second
is a positive contraction. At a finite aperture N use the exact marked
pairing e_n↦e_n⊗e_n (same address, not independently sampled labels):

    Omega_N=sum_(1<=n<=N) |n,n>,
    psi_(b,t;N)=(U_t⊗H_b) Omega_N / sqrt(Z_N(b)),
    Z_N(b)=sum_(n<=N) n^-b.

The unnormalized paired precursor is not a normalized quantum state; this
formula specifies a preparation and its normalization, not a free physical
process. The actual pair after normalization has marginal weights n^-b/Z_N.
The same-address subspace is isometric to H through the diagonal pairing.
As N→∞, b>1, the state and its finite derivatives converge uniformly
in H on compact parameter sets to

    psi_(b,t)=Z(b)^(-1/2) sum_n n^(-b/2-it)|n,n>, Z(b)=zeta(b).

Dominated convergence holds for any fixed derivative order by
sum_n n^-b0 (1+log n)^k<∞ for b0>1. The two controls are phase transport
and information/likelihood tilt; SUCC chronology can act at the first
endpoint, FUCC retained reciprocal amplitude at the other, on the same
integer mark. This is an explicit representation choice, not a theorem
that every SUCC/FUCC pair implements these controls. Both endpoints are
needed for this marked sewing, but ordinary state geometry alone cannot
recover which lab implemented which control (PX-01).

**Crucible.** If the two controls are only forward and inverse phase
clocks, (U_t⊗U_u*) psi_(b,0)=psi_(b,t-u), exactly, for every t,u.
The induced metric is rank at most one. Likewise a carrier supported
on one mark gives only a ray. Two observers, commutative adjoints, or two
loop coordinates do not by themselves imply real dimension two.
The second independent direction here is the nonunitary tilt. The
actual distinct controls commute as operators on the marked pair; the
projective geometric curvature derived below is NOT their commutator.

## TEX-02 — Exact induced metric, maximal local metric–curvature coupling
(PROVED LOCAL; general exponential state and genuine prime specialization)

Generalize to a real marked measure nu(dx) with Z(a)=int exp(ax) nu(dx)
finite, strictly positive, with all required derivatives on an open real
interval A. Use H=L²(nu), normalized exponential ray

    psi_(a,t)(x)=exp((a/2+it)x)/sqrt(Z(a)).
    f(a)=log Z(a), mu=f'(a), V=f''(a)=Var_a(x)>0.

Here P_a(dx)=exp(ax)nu(dx)/Z(a). Strict positivity is equivalent to
non-singleton support, and all subsequent formulae apply to the genuine
exterior case x=-log n with counting measure. The ray derivative removes
its vertical phase using P=|psi><psi|. With inner product conjugate-linear
first,

    D_a psi=(I-P)partial_a psi=(x-mu)psi/2,
    D_t psi=(I-P)partial_t psi=i(x-mu)psi.

Thus the projected quantum geometric tensor is

    Q = V [[1/4, i/2], [-i/2, 1]].
    g = V (da²/4+dt²),       det g=V²/4.

The phase connection convention is A=-i<psi,dpsi>=mu dt, hence

    F=dA=V da∧dt,            |F_at|=2 sqrt(det g).

This is saturation of the general inequality
|2 Im Q_at|<=2 sqrt(det Re Q) (det Q>=0 by Cauchy–Schwarz).
Q has complex rank one, whereas g has real rank two. Both statements
are essential: the two real tangent directions are actually a single
complex horizontal fluctuation transported in quadrature. This is
a precise maximal local coherence relation in the specified pure-state
metric. It does not define a truth probability, nor prove that a
physical history attained a maximal probability. The compatible
complex coordinate is a/2+it. The equality is generic for such an
exponential state, not special proof of arithmetic constraints.

Prime specialization (a=b>1):

    mu = zeta'(b)/zeta(b) = -sum_(p,k>=1) (log p) p^-kb,
    V  = sum_(p,k>=1) k (log p)^2 p^-kb.

Derive by differentiating the absolutely convergent logarithm of the
Euler product, log zeta(b)=sum p^-kb/k. The source mark at lag k log p
is visible through its genuine coefficient k(log p)^2; not a free
composite clock. No zeros and no analytic continuation of Euler
positivity inside the strip.

For a positively oriented parameter rectangle [a0,a1]×[t0,t1],
line integration yields the exact geometric holonomy with declared
connection sign

    integral_boundary A=(t1-t0)(mu(a1)-mu(a0))=int_rectangle F.

If one chooses parallel transport with covariant derivative d+iA, its
phase factor is exp(-i integral A); opposite convention reverses the
sign. Shared oriented interior edges cancel. This is a projective
connection loop, NOT an arithmetic shift-commutator or a spacetime
connection. The eigenvalue phases in each individual rail remain
unitary under U_t. Tilt changes the state law: in the exterior,
d<E L>/db=-V, and the ordinary entropy S=log Z+b<E L> has
dS/db=-b V. These are exact dimensionless information/response
ledgers; without a physical energy Hamiltonian and apparatus budget
they cannot authorize energy extraction from a null-information state.

## TEX-03 — Curvature is a source-sensitive prime-power variance
(PROVED LOCAL for the exterior; no physical curvature units)

Put u=a/2; the metric is conformal, g=V(2u)(du²+dt²).
For a conformal metric e^(2h)(du²+dt²), K=-e^(-2h) Δh.
Since h=log V/2 depends only on u,

    K(a) = -2 (log V(a))'' / V(a)
         = -2 [V''(a)V(a)-V'(a)^2] / V(a)^3.

The same formula is valid on the completed sheet below. For the
genuine exterior define probability q_(p,k)=k(log p)^2 p^-ka/V(a)
on actual log-lags ell_(p,k)=k log p. Differentiating again gives

    (log V)'' = Var_q(ell),
    K = -2 Var_q(ell)/V < 0.

The strict inequality holds because at least two distinct primitive
or repeated prime-power lags have positive mass. This is the exact
induced Gaussian curvature of the arithmetic parameter surface;
it is not postulated curvature of real spacetime or the signed Weil
form. In particular phase translation itself is flat on the torus
of independent unitary clocks; it is the phase/tilt ray chart, not
flat clock coordinates alone, that carries this geometry.

At a single prime p, geometric law P(k)=(1-p^-a)p^-ak gives
V_p=(log p)^2 p^-a/(1-p^-a)^2 and (log V_p)''=2V_p, hence
K_p=-4 EXACTLY. Equivalently let lambda=p^(-a/2-it);
the normalized state sqrt(1-|lambda|²)sum_(k>=0) lambda^k |p^k,p^k>
has metric |d lambda|²/(1-|lambda|²)^2 on its disk.
The genuine integer chart is isometrically the common-parameter
pullback of the product of these prime charts: the geometric law
factors by unique factorization, and independent score variances add.
For any nonempty finite prime set, and in the whole convergent
exterior by absolute derivative convergence, write

    V=sum_p V_p, w_p=V_p/V, d_p=(log V_p)',
    (log V)''=2 sum_p w_p V_p + Var_w(d_p),
    K=-4 sum_p w_p² - (2/V) Var_w(d_p).

Proof: differentiation of weights w_p'=w_p(d_p-sum_q w_q d_q),
followed by the preceding one-prime identity. This is a quantified
nonlinearity of shared-clock curvature, rather than simple averaging
of the individual hyperbolic disks. All terms are measured in the
declared log clock. Product-state Berry connections similarly add.

As b↓1, write zeta(b)=1/(b-1)+analytic part, so
V=(b-1)^-2+O(1) with differentiated analytic remainder. Therefore
K(b)→-4. This singular distance to the cutoff of the positive Euler
chart (radial line length diverges logarithmically) is not a
singularity of the entire completed source below.

**Source discrimination.** A fake composite primitive q=6 retains
local disk curvature -4 and all the formal stitching formulas, so
the geometric sign alone cannot authenticate the source. But the
entire metric function V(b), b>1, identifies the original partition
function within positive marked log-Dirichlet models with Z(b)→1 as
b→∞: equality of V integrates twice to log Z1-log Z2=A b+B;
the limit makes A=B=0. Dirichlet coefficient uniqueness follows by
isolating the least differing positive integer n and taking b→∞
after multiplication by n^b (dominated convergence using any fixed
exterior b0). Equivalently the primitive log coefficient list
is recovered by the exact triangular AR-04 inverse.
This is a source-sensitive full observable, not identification
from a local sign, a finite jet or a numerical fit. The normalization
and actual marks are indispensable.

For finite native apertures, termwise derivative tails admit explicit
bounds: if b>=b0>1 and N>=exp(j/b0), j nonnegative integer, then

    sum_(n>N) n^-b (log n)^j
    <= int_N^infty x^-b0 (log x)^j dx
    = N^(1-b0) sum_(m=0)^j j!/(j-m)! (log N)^(j-m)/(b0-1)^(m+1).

This proves cofinal uniform convergence on compact exterior charts
of the finite moments, metric, connection and curvature (up to order
four, since V is positive locally). It does not transport positivity
to the critical strip.

## TEX-04 — Full completion regularizes the pole and reverses curvature sign
(PROVED LOCAL; strict center sign rigorously enclosed)

AR-05 / NM-04 construct the actual completed source, by the genuine
integer theta/Poisson identity, including both boundary charges.
Write Xi(a)=xi(1/2+a)=int_R exp(ax) Phi(x) dx, where Phi is even,
strictly positive, and superexponentially decaying. For x>=0,

    Phi(x)=sum_(n>=1) (4 y_n²-6 y_n) exp(x/2-y_n),
    y_n=pi n² exp(2x).

This is AR-05's exact full completed kernel, including the cancellation
of the pole-normalization contact. On H=L²(Phi(x) dx) apply TEX-02
with real a and t arbitrary. It yields

    <psi_(a,t0),psi_(a,t1)>=Xi(a+i(t1-t0))/Xi(a),
    V_Xi(a)=(log Xi(a))''>0,
    g_Xi=V_Xi(a)(da²/4+dt²),
    F_Xi=V_Xi(a) da∧dt,
    K_Xi=-2 (log V_Xi)''/V_Xi.

The even positive kernel means this metric is smooth and nondegenerate
for all finite real a, including a=0 and a=±1/2. This is a genuine
source-completed second state geometry, not the positive Euler product
continued into the strip, and not an isometry from the integer
Gibbs state to the theta space. A real line a has no zeros of its
partition function Xi(a) because it integrates a positive measure.
Off-axis zeros of its complex matrix element are another question.

The three-frame compatibility now acts on the whole sheet by
R(a,t)=(-a,-t), C(a,t)=(a,-t), J(a,t)=(-a,t).
Reflection parity and ordinary complex conjugation implement these
on the Hilbert chart. Even V_Xi makes them all metric isometries;
R preserves orientation and F, while C and J reverse them.
J's fixed locus a=0 is the centered critical line. No claim that
the zeros must be fixed points. The even positive measure with
off-axis transform zeros in AR-05 remains a countermodel. These
isometries and the metric do not imply that they fix every zero of the
complex matrix element.

In exterior coordinates b=a+1/2>1, differentiate the *whole*
classically completed xi formula twice (real b). This yields an
exact correction relative to TEX-03:

    V_Xi(b-1/2)=V_zeta(b) + psi_1(b/2)/4 - 1/b² - 1/(b-1)²
              = V_zeta(b) + sum_(n>=1) (b+2n)^(-2) - (b-1)^(-2).

psi_1 is trigamma. In particular the Euler divergence (b-1)^-2
is canceled, not hidden in a normalization, by the pole correction.
It is incorrect to infer the full geometry by adding positive
independent Gamma and Euler variances alone; the polynomial boundary
normalization participates with its exact negative second derivative.

**Center curvature sign.** Let M_j=int_R x^j Phi(x) dx. By evenness
V=M_2/M_0, V'=0, V''=M_4/M_0-3(M_2/M_0)^2=kappa_4 at a=0.
Thus K_Xi(0)=-2 kappa_4/V². We certify kappa_4<0, with no zero inputs.
The integer-only interval certificate uses positive theta terms,
a 96-bit dyadic outward enclosure of pi (Machin formula and
alternating rational arctan bounds), arithmetic with outward floor/ceil,
and exp of nonnegative reduced argument via positive Taylor terms
through degree 32, tail <=2/33!, followed by interval squaring.
exp(-y) uses reciprocal or the sound bound exp(-y)<=2^-96 for y>=96.
On [0,2] enclose all first five theta terms on each subinterval;
4y²-6y is increasing for y>=3. Multiply by x^j, sum rectangle
enclosures and double for evenness.

**Explicit analytic tails.** For y>=0, 4y²e^-y <=64e^-y/2
(the maximum of 4y²e^-y/2 is 64e^-2). Pi>3, e>2, e<3.
For x=2+u>=2, e^(2x)>50(1+2u); e^4>50 follows from
its finite Taylor sum. Hence y_n/2>=75n+150u.
Summing the geometric bound in n and using e^(x/2)<3e^(u/2)
shows Phi(x)<=384*2^-75 e^-149u. For j=0,2,4 the
even tail contribution is at most

    2*384*2^-75 sum_(h=0)^j C(j,h) 2^(j-h) h! /149^(h+1).

On 0<=x<=2 omitted n>=6 satisfy y_n/2>=54+18(n-6).
Their even moment contribution is at most
2*2*64*3*2^j*2^-54/(1-2^-18). Both bounds are rational
and added outward to every upper moment. No quadrature error
is estimated from a prior numerical answer.

Executed certificate at subdivision 1/1024 and fresh refinement
1/4096. The latter yields the outward rational K interval

    0.324814329 <= K_Xi(0) <= 0.5129845767.

The sign is disclosed by the integer-directed enclosure;
the width is intentionally retained. The separate mpmath numerical
diagnostic is not a proof certificate.

**A finite negative-curvature certificate, and sign transition.**
The same integer-directed code evaluates the exact exterior correction
without evaluating zeta numerically at b=14 (centered a=27/2).
For j=2,3,4, write W_j=sum_n Lambda(n)(log n)^(j-1)n^-b.
For integer b>j+1, Lambda(n)<=log n<=n/2 for n>=2 (the latter
by monotonicity of x/2-log x and its positive value at 2), hence

    0<=W_j<=2^-j sum_(n>=2)n^(-b+j)
       <=2^-b [1+2/(b-j-1)].

Enclose S_j=sum_(n>=1)(b+2n)^(-j) by 1024 exact rational
terms plus lower/upper integrals from N+1 and N. Insert in
V=W_2+S_2-1/(b-1)^2,
V'=-W_3-2S_3+2/(b-1)^3,
V''=W_4+6S_4-6/(b-1)^4.
Directed interval evaluation certifies V>0 and VV''-V'^2>0,
so K_Xi(27/2)<0. This gives an explicit finite bracket
0<a<27/2 containing a zero of Gaussian curvature; the symmetric
one is in -27/2<a<0. This concerns curvature zeros, not zeta zeros.

**The tails stay negative eventually.**
As b→∞ the Euler V and its first two derivatives decay exponentially:
for b>=2, sum over n=p^k of absolute lag-power coefficients
is bounded by a fixed convergent exponent-2 sum times 2^(-(b-2)).
For j>1, S_j(b)=sum_(n>=1)(b+2n)^(-j)
is asymptotic to b^(1-j)/(2(j-1)) by upper/lower monotone
integrals. The exact correction above gives

    V_Xi ~ 1/(2b), V_Xi' ~ -1/(2b²), V_Xi'' ~ 1/b³,
    K_Xi ~ -4/b.

Derivatives use S_j'=-j S_(j+1) and the elementary rational
pole terms, not differentiation of an uncontrolled asymptotic.
Consequently K_Xi is eventually strictly negative in both
tails by evenness, and strictly positive at its center.
Continuity proves at least one curvature zero at positive a and
its mirror at negative a. No uniqueness, precise transition
position or global sign classification is asserted. This is a
new geometric distinction of the completed source versus the
negative-curvature exterior Euler sheet. It is NOT a criterion
for RH, an actual Hodge signature, or a spacetime curvature.

## TEX-05 — Actual marked sewing, conditional fusion and unitary loop accounting
(PROVED LOCAL; finite TQFT skeleton and infinite boundary)

On genuine integer Hilbert labels define the exact matching map

    m: H⊗H→H, m|n,r>=delta_(n,r)|n>,
    Delta=m*, Delta|n>=|n,n>.

This is the same-address CUCC pullback represented on amplitudes
(UC-01, not independent sampling disguised as shared source).
m is a coisometry: m Delta=I. Delta is an isometry; Delta m
is the equality projector, not I on the full tensor product.
Copying these distinguished classical labels is not cloning
arbitrary unknown quantum states. For normalized exterior states,
after identifying the paired subspace with H,

    m(psi_(b,t)⊗psi_(c,u))
      = sqrt[Z(b+c)/(Z(b)Z(c))] psi_(b+c,t+u).

Taking a reciprocal phase sets u to the signed FUCC phase,
so orientations determine whether the sum cancels. The squared
norm r=Z(b+c)/(Z(b)Z(c)) equals the equality probability for
two draws with the declared product trial, not the probability
of a general correlated experiment. The resulting conditional
law is exactly n^(-b-c)/Z(b+c), and retaining the complement
I-Delta m records the discarded labels. Loss in the visible
return is paid by an orthogonal output branch: no norm appears
from nowhere. Actual matched witnesses in the CUCC architecture
already come paired; no postselection independence assumption
is imposed on them. The fusion is a declared test with complete
marked interfaces.

Associativity is exact, both orders accept precisely n=r=s,
and successive conditional success factors telescope to
Z(b+c+d)/(Z(b)Z(c)Z(d)). More generally any finite binary-tree
sewing of normalized inputs has total amplitude
sqrt[Z(sum b_i)/prod Z(b_i)] and total phase sum t_i with the
declared orientation signs. Thus no invisible normalization factor
is lost under reassociation. A seam tracing or summing away
the mark can create false cross terms; matching only projected
endpoint values does not earn this law.

At a finite cutoff N, put eta(1)=sum_(n<=N)|n>, epsilon=eta*.
The maps m,Delta,eta,epsilon obey associativity, commutativity,
unit/counit, coassociativity and the Frobenius relation

    (m⊗I)(I⊗Delta) = Delta m = (I⊗m)(Delta⊗I).

Check on |n,r>: all three are zero unless n=r, when output
|n,n>. The remaining relations follow from literal equality of
labels. This is a special commutative dagger Frobenius algebra
and hence, by the classical presentation of oriented 2Cob by
these relations, a finite-dimensional 2D topological sewing
skeleton. The algebra is a model of *marked same-event matching*.
It contains no conformal or string action, no quantization of
worldsheet embeddings, no Virasoro constraints, no physical
dynamics. It is not a proof that the information metric is the
metric of a physical worldsheet. On the full infinite counting
carrier m and Delta remain bounded, but eta is not a vector:
||eta_N||²=N. The unregularized closed genus-one partition
function is the trace of identity=N at finite N and diverges
as N→∞. No finite global TQFT follows from bounded two-seam fusion.

Independently, exact overlap sewing across an arbitrary declared
complete orthonormal intermediate basis uses the resolution of
identity. The exterior overlap equals
Z((b+c)/2+i(u-t))/sqrt[Z(b)Z(c)] with phase sign adjusted
to X=-log n (indeed each term n^(-(b+c)/2-i(u-t))).
In the unified measure notation the overlap is
Z((a+c)/2+i(u-t))/sqrt[Z(a)Z(c)].
A single intermediate rank-one state generally gives only a
projected amplitude, not the full sewn overlap. The missing
term is the orthogonal completion, as in NM-01 and UC-02.
In theta space complex arguments are legitimate entire transforms;
in the exterior their real part must stay >1.

## TEX-06 — The virtual-field prior is load-bearing for continuous sewing
(PROVED LOCAL; bounded continuum matching obstruction)

In the completed measure realization H=L²(nu) with nu=Phi dx, the
same-source one-point multiplication on the exponential-ray domain
satisfies

    psi_(a,t) psi_(c,u)
       = sqrt[Xi(a+c)/(Xi(a)Xi(c))] psi_(a+c,t+u).

Here functions are represented with respect to ONE common measure nu.
This identity is associative on the defined span and its products
because all real exponential moments exist. The scalar is not
automatically <=1: at a=c=t=u=0 its square is 1/Xi(0)>1,
using the rigorous M_0<1 enclosure. Multiplication in L²(nu) is not a contraction
or even a bounded linear map H⊗H→H. In a diffuse measure choose
a set E of positive mass w as small as desired; normalized
indicator e_E=1_E/sqrt(w) has ||e_E²||_2=1/sqrt(w)→∞.
The uncountable equality diagonal has zero product measure.

On a finite partition of nu into nonzero weights w_j, use
normalized cell indicators e_j. Pointwise product has
m_w(e_i⊗e_j)=delta_ij w_i^(-1/2)e_i, and Delta_w=m_w*.
With eta_w=sum sqrt(w_i)e_i the unit, counit and Frobenius
laws hold on each cell; the handle operator m_w Delta_w
is diag(1/w_i). Its norm and ||m_w|| grow when the minimum
positive weight goes to zero. Closed genus g sewing gives
epsilon_w (m_w Delta_w)^g eta_w=sum_i w_i^(1-g)
(g=0,1,...). Refining to infinitely many cells makes genus-one
trace diverge; genus g>=2 also diverges on a finite measure
as small cells proliferate. These are exact positive costs in
this declared model, not chosen arbitrary renormalizations.
No uniform bounded completed continuum pair-of-pants is obtained
by simply taking the finite cutoff away.

If instead cell probabilities P_j and Q_j are drawn independently
and accepted when the cells match, the conditional law is
proportional to P_j Q_j, i.e. it doubles the common base-measure
weights for two tilted states. A correct *shared-prior* fusion
would divide by the cell prior w_j (or its normalized version);
its normalized amplitudes are exactly the weighted multiplication
above. This correction is essential and cannot be a free
physical operation. For an actual bounded Kraus implementation
on a finite partition use sqrt(w_min) m_w, norm<=1, and
retain the failure branch; this multiplies the squared success
norm by w_min. No claim of a canonical cutoff-independent
unitary dilation of the whole continuous surface.

These are precisely the seams that a virtual-field interpretation
must pay: the common field measure is a real part of the
construction, not unmarked null information or free energy.

## TEX-07 — A precise variational actualization theorem, and its limits
(PROVED LOCAL conditional on the declared field measure and constraint)

Let a in the interior of the domain and P_a=e^(ax)nu/Z(a).
For any rival probability Q absolutely continuous with respect to
nu, with E_Q x=mu(a) and finite relevant entropy/expectation, define
relative entropy functional S_nu(Q)=-int log(dQ/dnu) dQ
(the reference nu need not have mass one). Then

    D(Q||P_a)
      = -S_nu(Q)-a E_Q x+log Z(a)
      = S_nu(P_a)-S_nu(Q)>=0.

Equality iff Q=P_a. This is the exact maximum-relative-entropy
actualization under the given reference field and matched moment.
For the integer case it is the Shannon maximum-entropy theorem
at fixed E log n. For theta nu finite it is equivalent to minimizing
KL from the normalized reference Phi dx. Since dmu/da=V>0, the
match selects one tilt where the target moment is in range.
For two exponential states,

    D(P_a||P_c)=(a-c)mu(a)-log Z(a)+log Z(c),

so the local classical Fisher metric V da² is four times the
tilt part of the Fubini–Study metric. If a genuinely iid sample
with sufficient statistic x were declared, its log likelihood
is a sum of x-values times a minus N log Z(a) plus base terms;
strict concavity selects the same tilt at an interior matching
sample mean. No independence of actual observer contacts is
inferred from this statistical comparator.

The optimum concerns the probability law, not the most probable
integer; the modal exterior label is n=1 for all b>1. Nor does
relative entropy determine phase: multiplying amplitudes by
arbitrary address-dependent phases preserves P_a.
In the present phase chart two normalized rays coincide iff
their parameter points coincide (for exterior: moduli force tilts
equal, then n=1 fixes global phase, and n=2,3 exclude a nonzero
common phase period by TA-03; for the completed diffuse full
support, continuity forces tilt/phase differences zero).
The usual Cauchy–Schwarz bound shows the overlap is maximal
exactly at that compatible ray. This is a precise operational
sense of exact same-source actualization, conditional on the
instrument and ray family. It does not establish that reality
globally samples the most likely virtual field, which state it
prepares, or that the two observers together maximize a physical
action. Those require new independently calibrated selection
dynamics, time/energy budgets and falsifiable comparisons.

## Verdict and next arrows

SURVIVES (TEX-01–03): an arithmetic two-dimensional induced information
geometry exists on an explicit authentic carrier, not from inverse
clocks alone. Its strict negative exterior curvature is an actual
prime-power law, with individual hyperbolic prime disks.
SURVIVES (TEX-04): completed Gamma/pole geometry is genuinely different:
smooth centered reflection, exact correction, certified positive
Gaussian curvature at the center and eventual negative tails.
SURVIVES (TEX-05–06): exact marked same-source sewing, conditional
probability cost, finite Frobenius algebra; continuum closed sewing
requires more than a loop-kernel and the unboundedness obstruction
is explicit. SURVIVES (TEX-07): uniquely selected Gibbs/relative-entropy
law at prescribed source moment; no universal actualization theorem.
PRODUCTIVE FAILURE: identifying generic reverse clocks with a
nondegenerate surface, positivity with authenticated arithmetic,
or naive continuous glue with a norm-preserving global map.
HYPOTHESIS: physical virtual field = this surface. Next verdict-changing
probe: construct a source-faithful dynamical selection law that predicts
an independently observable trajectory on the sheet; induce a
controlled seam metric on actual BBP/Collatz marked histories and
test its relation against the completed signed Weil form. Do not
substitute the positive QGT for the signed Weil test or use true
zeta zero positions as fitted geometry.

General mathematical antecedents:
- J. P. Provost and G. Vallee, *Riemannian structure on manifolds of
  quantum states*, Commun. Math. Phys. 76 (1980), 289–301,
  https://doi.org/10.1007/BF02193559 (induced projective metric).
- J. Kock, *Frobenius algebras and 2D topological quantum field theories*,
  https://mat.uab.es/~kock/TQFT/FS.pdf (classical sewing presentation).
- NIST DLMF §§25.2, 25.4, 5.15,
  https://dlmf.nist.gov/25.2, https://dlmf.nist.gov/25.4,
  https://dlmf.nist.gov/5.15 (Euler product, pole, reflection, trigamma).
All local marked-carrier derivations and the finite dyadic curvature
certificate are supplied here. No priority is claimed for classical
quantum geometry, information geometry, or Frobenius algebras.
