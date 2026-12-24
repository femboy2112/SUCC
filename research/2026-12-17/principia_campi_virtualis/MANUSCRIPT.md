# PRINCIPIA CAMPI VIRTUALIS
## Fixed-point field, arithmetic amplitude resolutions, seam-phase rigidity and holographic reconstruction

**2026-12-17 — additive donor for draft #934, parent
`29efa42334e409fd31c1618836e9ffd95c04cd29`.** No main merge, no
physical holography, RH, pi normality or Collatz proof. No zeros
entered. "Holographic" below means exact encoding, marginalization
and reconstruction from a compatible family of finite observations,
not a gravitational bulk/boundary duality or reconstruction from one
finite boundary alone.

### Setup: what has already been paid

AC-01/02 supplies the marked integer fan and Gamma mirror, not a
carrier-neutral physical vacuum. DG-111 supplies the authentic
divisor pulses. PC-01/02 reconstructs the period L_D=lcm(1..D)
with translated report closure, b=L_D/L_{D-1}=p at authentic prime
power births and 1 otherwise. PC-03–05b supplies the exact discrete
cycle Green operators, chronological pullbacks, differently
normalized continuum limit, reciprocal energy boosts and deck-phase
stress packets. NC recovers an arithmetic geometry *conditional*
on a rank-one closed seam; PC distinguishes the chronological
profinite/solenoid from the normalized circle. Do not collapse
these limits.

Steelman: the virtual field may be a rank-one renormalization fixed
point whose finite resolutions are activated by the actual b's.
Can its amplitude, phases and local least-disturbance law be recovered
from the existing source geometry, and is that enough to select
alignment? We reconstruct the complete answer in the normalized
circle model and compare two different finite observer maps, with
an explicitly marked chronological seam. The topology and the
normalization and chosen impulse response are assumptions already
localized or earned conditionally by PC. The objective observer
of CUCC is still the quotient relative to declared legal reports;
none of these analytic functions is presumed to be a physical
instrument or universe-wide state.

Throughout use x in T=R/Z, Haar probability, e_n(x)=exp(2pi i n x),
integer n, Fourier coefficient fhat(n)=integral f(x)e_-n(x) dx.
All translated sources are relative to the declared oriented seam.
The zero mode is removed for inverse operators, not declared
absence of physical information.

### CVF-01. Fixed point selection in the complete arithmetic transfer algebra
**PROVED CONDITIONAL**, with classical periodic Bernoulli ingredients.

For integer b>=1 let S_b f(x)=f(bx), T_b=S_b* under Haar
so that T_b f(x)=b^-1 sum_{by=x} f(y). On characters T_b e_n
is zero when b does not divide n, and e_{n/b} otherwise.
S_b is isometric and P_b=S_b T_b projects onto frequencies
b Z, equivalently the average of translates by j/b. Thus
T_b fhat at n equals fhat(b n), P_b P_c=P_lcm(b,c).

For exponent alpha>1/2, the simultaneous nonzero mean-zero
L2 solutions of the renormalization equations
    b^alpha T_b f=f for every prime b
are exactly
    fhat(n)=c_+/n^alpha (n>0),
    fhat(-n)=c_-/n^alpha (n>0).
Proof: induction through the prime factorization of n transfers
every Fourier coefficient to the appropriate coefficient at +/-1.
Conversely those sequences are square-summable and obey all transfers.
At alpha<=1/2 the only such L2 solution is zero because the real
power square sum diverges. Under a real even requirement c_-=c_+
is real; a positive convolution operator forces c_+>=0. For alpha=2
one scalar normalization now determines the Green field. Fixedness
under only a proper subset of primes does NOT establish this
classification: for instance for prime 2 alone set coefficients
on negative and positive powers of 2 to 1/n^2, and every other
coefficient to zero; this real even positive nonzero f obeys
2^2 T_2 f=f but is not the all-prime fixed point. More generally
seed coefficients on integers not divisible by any enforced prime
remain free, subject to summability. For the two-prime bank 2,3
use smooth support of 2^a3^b in the same way. Thus complete
source coverage, not a finite sample of prime equations, matters.

The native normalized Green fixed point at an oriented origin is
    r(x)=B_2({x})/2=1/12-x(1-x)/2     (0<=x<=1).
It is the unique mean-zero distribution solution
    -r''=delta_0-1,
because on nonzero n the Fourier equation is
(2pi n)^2 rhat(n)=1, while the constant is fixed at zero.
The value 1/12 at x=0 can also be obtained directly by integrating
the quadratic to zero and checking the derivative jump -1.
Thus rhat(n)=1/(4pi^2 n^2), n!=0. The eigenrelation
b^2 T_b r=r follows from those coefficients (classical
Bernoulli multiplication). The fixed point has positive
convolution spectrum and positive zero-time stress but r is a
signed function of displacement; e.g. r(1/2)=-1/24.
Do not call every value positive or every phase in-phase.

There is also a pointwise refinement equation:
    r=P_b r+(I-P_b)r,
    P_b r=b^-2 S_b r.
The newborn kernel is orthogonal to b-divisible frequencies.
Its average along each b-sheeted fiber vanishes. Consequently
the two pieces are resolvable projections of a single field,
not unrelated terms that happen to sum to 1/12. For nested L|M,
P_M is a subprojection of P_L, and all differences P_L-P_M
are mutually orthogonal along any increasing divisibility chain.
No additional sign condition on Weil's completed functional is
proved.

Next: test fixed-point equations on actual selected source
amplitudes on a phase-authenticated domain, not just the kernel
we chose to invert the normalized circle Laplacian.

### CVF-02. Oriented amplitude, native phase anchoring and all-pass no-go
**PROVED LOCAL** in the normalized circle with a marked seam source.

From PC's difference operator take its continuum orientation
D=partial_x, and prescribe the mean-zero impulse delta_theta-1,
the continuum analogue of the marked cyclic difference source
(see CVF-03). The unique mean-zero L2 primitive is
    g_theta(x)=1/2-{x-theta}.
Indeed it has slope -1 away from theta and jump +1 there,
and its integral is zero. Two solutions differ by a constant
in the distribution sense (or by zero nonconstant Fourier
coefficients). Hence
    ghat_theta(n)=exp(-2pi i n theta)/(2pi i n), n!=0,
    r(x)=integral g_theta(t) g_theta(t+x) dt.
The autocorrelation equality follows by Fourier products, or
integrating the two piecewise-linear portions directly; it is
independent of theta because both channels are translated
together. With theta=0, g=-r' and T_b g=b^-1 g, so amplitude
and Green field have the respective scale exponents -1,-2
and the Green scale is the squared amplitude scale. With
theta arbitrary use the translated projectors and transfers
about that seam.

The oriented primitive is derived by **source-constrained
minimal norm** in the sense that all solutions of Dg=delta_theta-1
differ by a constant; the zero mean is the unique minimal L2
response. The sign/quadrature of the Fourier modes is not a
choice once the oriented source and seam are fixed:
    arg ghat_theta(n) = -2pi n theta -(pi/2)sgn(n) mod 2pi.
Source translation controls the common linear phase. This is
an exact relative phase law on signed n; it is NOT the claim
that positive and negative frequencies share an identical
complex phase (they are conjugate for real g).

**Countermodel to mere Gram or fixed-point phase locking.**
For any unitary Fourier multiplier u_n with |u_n|=1 and
u_-n=conj(u_n), the modified primitive coefficients
u_n ghat_0(n) have precisely the same autocorrelation r.
For example put the real even coefficients 1/(2pi |n|)
instead: they are square-summable, satisfy T_b f=b^-1 f
at every prime and have the same r, yet f is not the marked
oriented primitive. Its derivative coefficients are i sgn(n),
not the coefficients of delta_theta-1 for ANY theta:
at n=1 and n=2 they cannot both match a common translated
unit impulse (the second should be the square of the first).
For any multiplier to realize the same translated oriented
source, the derivative equation forces u_n=e^{-2pi i n theta}.
Thus even all-prime renormalization and covariance do not
fix the amplitude phase; the co-source orientation and anchor
are the missing information. In particular the absolute seam
position is still a translation gauge without a declared
reference event.

Next: authenticate the observed source and direction of D,
rather than inferring phases from trace or energy alone.

### CVF-03. Exact native finite amplitude and the hidden dual observer cuts
**PROVED LOCAL** on C_L=Z/LZ with uniform counting and oriented seam.

Take the chronological sample u_L(a) at residues 0<=a<L:
    u_L(a)=(L-1-2a)/(2L).
Use the orientation U_L f(a)=f(a-1). Then
    (I-U_L)u_L=1_{a=0}-1/L,
and mean zero. This is uniquely forced by the marked difference
equation: any two solutions differ by a cycle-invariant constant.
The scaled derivative L(I-U_L) instead has source L1_{a=0}-1,
the normalized delta at 0 minus Haar uniform density. Thus u_L
is the exact native finite inverse-derivative response. No
continuous approximation or assumed digit distribution is
needed in this finite chart; PC-01 supplied the unique stationary
law, not arbitrary selected histories.

Normalized DFT gives for k!=0 mod L
    uhat_L(k)=1/[L(1-exp(-2pi i k/L))].
This includes the finite phase shift of the discrete oriented
difference. For 0<k<L, since 1-e^-i phi=2i e^-i phi/2 sin(phi/2),
its phase is -pi/2+pi k/L. Hence in midpoint coordinates
(a+1/2)/L the Fourier coefficient acquires exp(-pi i k/L)
and has phase -pi/2 (for centered negative labels it is +pi/2).
This resolves the apparent discretization phase drift: it is
a precisely known half-cell convention, not a spontaneous
alignment. A translated residue seam contributes the expected
exp(-2pi i k a0/L). The centered label convention must specify
the even Nyquist mode; signed representatives are conjugate
in the original sample convention, whereas at a midpoint the
Nyquist representation changes sign under adding L. Do not
identify ±Nyquist as independent modes.

Autocorrelation:
    L^-1 sum_a u_L(a) u_L(a+t)
      = r_L(t)=r(t/L)-1/(12L^2).
Proof: its spectrum is |uhat_L(k)|^2=1/[4L^2 sin^2(pi k/L)],
exactly PC-05's normalized Green convolution kernel; the zero
mode vanishes. The quadratic form trace equals variance
(L^2-1)/(12L^2). One can instead confirm by direct polynomial
summation, which is what the exact probe does. The kernel
comes from an amplitude solving the native finite oriented
seam equation, not a fitted square-root of an arbitrary trace.

For M=bL, **two exact reshapes of the same finite amplitude**:
write a=bq+r (0<=q<L, 0<=r<b), or a=Lq'+r'
(0<=q'<b, 0<=r'<L). Then respectively
    u_M(a)=u_L(q)+L^-1 u_b(r),
    u_M(a)=b^-1 u_L(r')+u_b(q').
Both follow by expanding the affine ramps. Each is orthogonal
because under uniform finite sampling the two digit coordinates
are independent and centered. But they are not the same map.
- First is the angular-cell refinement (old position floor(a/b)),
  preserving normalized circumference and adding lower-order digits.
  Inherited variance is v_L, born variance L^-2 v_b.
- Second is the chronology-preserving reduction (old residue a mod L),
  preserving old successor phases through J. Inherited variance is
  b^-2 v_L, born variance v_b=(1-b^-2)/12. The high digit q' is
  deck information. This recovers PC-05b's normalized stress law
  from the literal inverse-difference amplitude, with phases
  fixed through the original marked seam. The new amplitude
  u_b(floor(a/L)) has zero conditional mean over all fibers of
  reduction. Its autocorrelation on displacement L t is exactly
  r_b(t); for arbitrary displacement a the new kernel is
  r_M(a)-b^-2 r_L(a mod L) by orthogonal Fourier support,
  reproducing the earlier full phase packet.

In the angular cut, the old term is stepwise constant in cells
of the finer normalized chart; the chronological cut remains
periodic with period L in the original address. Compare e.g.
a=1,L=2,b=3: floor(a/b)=0, a mod L=1; they are distinct.
The common complete amplitude allows reconstruction either way
from both digits, not recovery of both histories from just one
marginal. No identification of positive Hilbert projection
with Lorentzian dynamics in physical time is made.

Next: carry both maps explicitly in any joint observer compiler;
use the fixed seam equation rather than choose the square-root
phase freely. Prove actual phase readout legality at the source.

### CVF-04. Successive arithmetic resolutions of the virtual field
**PROVED LOCAL** in the normalized angular circle, and exact
for every finite divisor bank record with the angular cut.

For any increasing chain L_0=1, L_j=b_j L_{j-1} with b_j>=2,
put
    P_L f(x)=L^-1 sum_{a=0}^{L-1} f(x+a/L).
For the anchored ramp and Green field,
    P_L g=L^-1 g(Lx),    P_L r=L^-2 r(Lx).
For b define
    d_b(x)=g(x)-b^-1 g(bx)
          = (b-1-2 floor(b x))/(2b), 0<=x<1.
This is exactly the centered digit u_b(floor(bx)).
The j-th amplitude detail is
    h_j=(P_{L_{j-1}}-P_{L_j})g
       =L_{j-1}^-1 d_{b_j}(L_{j-1}x).
Its Fourier support is the band
    L_{j-1}|n and L_j does not divide n,
and within the band its coefficients are those of g,
INCLUDING their oriented source phase. The bands are disjoint.
The partial sum is exactly
    sum_{j<=m} h_j = g-L_m^-1 g(L_m x)
      = u_{L_m}(floor(L_m x)).
It is simultaneously the conditional mean of g on the L_m
equal angular cells: integrate the affine ramp over each cell,
which yields its midpoint value. This coincidence between
a frequency complement and a spatial-cell average is an exact
property of the ramp, NOT equality of the two projection
operators on arbitrary functions. A cosine at frequency 1
for L=2 furnishes a simple counterexample: P_2 kills it, so
(I-P_2)cos=cos, but the cell averages over each half vanish.
The residual norm is
    ||g-PARTIAL_m||_infty <= 1/(2 L_m),
    ||g-PARTIAL_m||_2^2=1/(12 L_m^2).
With the right-continuous value for the ramp, the L-infinity
bound holds even at grid endpoints. As L_m->infty, every
nonzero signed integer frequency belongs to one unique first
failing-divisibility band. The amplitude series converges in
uniform error and L2, without claiming infinite elapsed
physical computation.

The corresponding Green kernel details are
    k_j(x)=L_{j-1}^-2 r(L_{j-1} x)-L_j^-2 r(L_j x).
They are autocorrelations of h_j, since all retained
Fourier coefficients have exact squared magnitude rhat(n).
Cross autocorrelations of different h's vanish identically
by disjoint Fourier support, not just at time zero. Thus
    r=sum_{j<=m} k_j + L_m^-2 r(L_m x),
with uniform kernel error <=1/(12 L_m^2) (max |r|=1/12).
Its trace/band energies are
    ||h_j||^2=(L_{j-1}^-2-L_j^-2)/12.
For an actual b_j=p activation this gives a source-resolved
spectral energy birth (1-p^-2)/(12 L_{j-1}^2). This is the
*angular resolution of a fixed complete field*. In contrast
the chronological observer normalizes its present aperture
afresh and its new Green sector has weight (1-p^-2)/12
(CVF-03/PC-05b). They are not contradictory: one preserves a
fixed physical phase label, the other an old time unit under
rescaling. Discarding the factor L_{j-1}^-2 silently changes
the question.

The literal digits of a Haar-uniform x in that mixed-radix
chain are independent (given finite digits, a cylinder cell
has length 1/L_m=product b_j^-1). This is a precise stochastic
reference law for the virtual angular field, not normality of
an individual point such as pi or digits selected by BBP.
E.g. x=0 is compatible with all the refinement maps and
has all digits zero. The zero source value and stationary
sampling are distinct assumptions. Chronological source h
with uniform residues mod L_m has the same finite grid law,
but the inverse-limit order is profinite rather than angular
subdivision. Both frames and the choice of legal probe are
therefore retained.

Next: use the explicit phase masks on the *actual* selected
BBP carry source, show it approaches these reference weights
or produce a countermodel. The existence of all possible
digit cylinders is not such a bound.

### CVF-05. Phase-locked source combs and a quantitative mismatch action
**PROVED LOCAL**, including adversarial countermodels and an
exact variational phase-selection criterion.

For L>=1 and anchor theta mod 1 define the uniform seam comb
    mu_{L,theta}=L^-1 sum_{a=0}^{L-1} delta_{theta+a/L}.
Its nonzero-frequency Fourier coefficients are
    muhat_{L,theta}(n)=1_{L|n} exp(-2pi i n theta).
Define f_{L,theta}=L^-1 g(L(x-theta)); it uniquely solves
    D f_{L,theta}=mu_{L,theta}-1
with zero mean. At chronological aperture L the angular
grid is authenticated at theta=0 by the marked origin;
moving it is a countermodel unless a source transport says
how the origin itself moved.

Let M=bL, and allow the next comb a different anchor phi.
The unique zero-mean response to the relative comb source is
    h=f_{L,theta}-f_{M,phi},
    D h=mu_{L,theta}-mu_{M,phi}.
Its Fourier decomposition has two orthogonal pieces:
1. a new band L|n, M does not divide n, with amplitude
   exp(-2pi i n theta)/(2pi i n);
2. a persistent tail M|n, n!=0, with amplitude
   [exp(-2pi i n theta)-exp(-2pi i n phi)]/(2pi i n).
There are no other frequencies. Hence the following are
equivalent for an actual refinement M=bL:
  (i) no leakage into the persistent tail (P_M h=0);
  (ii) M(phi-theta) is an integer;
  (iii) the coarse seam grid is contained in the refined grid;
  (iv) the new response has only the intended new-band phase
       mask and is orthogonal to the still-unrealized tail.
The equivalence (i)<->(ii) already follows by looking at
n=M; (ii) means phi and theta differ by a fine-grid
translation, which leaves mu_{M,phi}=mu_{M,theta};
this is equivalent to (iii) since L|M. (iv) includes the
specified mask and full-sector orthogonality; orthogonality
to just one arbitrary test vector does not suffice.

Thus **phase locking is forced by authenticated nested seam
preservation**, or equivalently no modification of inherited
persistent source phases. It is a relative law modulo the
fine seam spacing, not an unexplained physical synchronization
of independent oscillators. The initial marked point theta
chooses the common gauge; induction gives every nested grid
the same anchor up to its own grid equivalence.

The exact cost of deviating from this law is computable.
Set t={M(phi-theta)}. Parseval on the persistent tail gives
    ||P_M h||_2^2
      = M^-2 sum_{q!=0} |1-exp(-2pi i q t)|^2/(4pi^2 q^2)
      = 2 M^-2 [r(0)-r(t)]
      = t(1-t)/M^2.
The middle identity uses CVF-01's Green Fourier series;
alternatively integrate the difference of two sawtooths
on [0,1): on one interval of length t it has value +/- (1-t)
and on the remaining interval of length 1-t it has value
-/+ t, giving variance t(1-t). No floating phase test is
required. The full response cost is
    ||h||_2^2 = (L^-2-M^-2)/12 + t(1-t)/M^2.
The first term is the genuine new-band stress (CVF-04);
the nonnegative surplus is exactly the old phase leakage.
This is a native **conditional phase-variational law**:
among seam translations of the target fine comb, when
we fix the coarse source and the admissible refinement size,
minimizing the complete zero-mean inverse-derivative response
forces t=0, exactly the authenticated nesting criterion.
It does not prove that arbitrary physical dynamics minimizes
this cost. A common overall factor (e.g. 1/2 in an action)
does not change its minimizers. The unscaled reference
permutation of digital samples is not fitted to this objective.

Let dist(t,Z)=d<=1/2. Since t(1-t)=d(1-d)>=d/2,
requiring leakage <=epsilon/M^2 gives d<=2epsilon.
At half-cell displacement t=1/2 the surplus reaches
1/(4M^2), equal to the native new-band stress at b=2.
This is a calibrated falsifiable stress observable: absolute
leakage shrinks at large M, but phase-relative M^2 leakage
remains finite at a fixed fractional displacement. A naive
absolute near-zero tolerance at large aperture cannot prove
locking. At b=1 there is no actual new band; translating
the seam still costs this strictly positive leakage unless
the grid is unchanged.

Along arbitrary shifted seams theta_j, the responses telescope
    sum_j (f_{L_{j-1},theta_{j-1}}-f_{L_j,theta_j})
      = f_{1,theta_0}-f_{L_m,theta_m}.
Since the final tail norm is O(1/L_m), all such histories
can converge to the SAME final oriented fixed point even
when they have substantial stagewise leakage. Thus the
terminal fixed point or Green autocorrelation cannot certify
the activating path. In contrast cumulative sum of local
squared response costs equals baseline telescoping
(1-L_m^-2)/12 plus sum of nonnegative phase-leakage costs.
It is minimized iff every stage is locked; this uses the
declared cumulative action (sum of step costs), not the
square of the final sum (which would miss intermediate
mismatches). A shifted middle seam then restored at a later
stage is an explicit hostile history: final endpoint and
fixed point unchanged, action larger. This is a rigorous
separation of full causal memory from endpoint equivalence.

Next: authenticate that the actual forward/reciprocal source
laws restrict seam motions to this competing family and that
the local inverse-response action is the variational functional
they obey. Absent this, it is a sharp conditional theorem,
not unconditional physical phase locking.

### CVF-05b. Exact finite seam compiler for the mismatch law
**PROVED LOCAL** on a finer genuine cyclic observation bank.

A finite future aperture can test the phase action without
assuming continuum measurement. Let L|M|K with K a genuine
later return length from PC-01 (or any allowed common
multiple); take trial seam anchors theta=s/K and phi=t/K
for integer s,t. At each midpoint x_a=(a+1/2)/K define
    F_{L,s;K}(a)=L^-1 u_{K/L}(a-s),
which equals f_{L,theta}(x_a). Its zero mean follows from
periodicity of u_{K/L}, and its exact normalized difference
equation on C_K is
    K(I-U_K) F_{L,s;K}
      = (K/L) 1_{a=s mod K/L} -1.
The source is the actual equally weighted lifted grid:
only labels congruent to the marked residue s occur. The
normalized discrete impulse is K at a=0, as required to
integrate to one with counting probability. The same statement
holds for M,t, including M=K (the resulting full comb is
uniform, its zero-mean amplitude is zero). These are declared
rival integer anchor sources, not fictitious primes.

The Fourier coefficient of this normalized grid density at
k mod K is exp(-2pi i k s/K) for L|k, else zero; subtracting
1 removes the k=0 coefficient. This follows directly by
the finite root sum over a=s+j K/L. On all nonzero k, the
zero-mean response h=F_{L,s;K}-F_{M,t;K} has coefficients
    hhat(k) =
    [1_{L|k} e^{-2pi i k s/K} -
     1_{M|k} e^{-2pi i k t/K}]
      /[K(1-e^{-2pi i k/K})].
The projector onto M-divisible discrete phases is the average
of translates by K/M. A finite measurement therefore retains
every genuine packet phase, including the discrete half-cell
correction of CVF-03. If K>M, zero leakage into nonconstant
multiples of M is equivalent to the single persistent
character test at k=M; if K=M, all anchors on that final
grid are equivalent and the criterion is vacuous but still
true. There is no silently double-counted Nyquist phase.

Moreover the continuum relative response h(x) is constant
on every K-cell: both f's have identical slope -1 away from
seams, and both grids meet cell boundaries by hypothesis.
Its midpoint samples equal the discrete h on that cell.
The same is true of its projected tail: the action of
averaging over translates by 1/M permutes K-cells. Thus
the exact normalized counting norm and tail projection norm
are the continuum integrals, with no quadrature error:
    ||h||_{K}^2=(L^-2-M^-2)/12 +
        {M(t-s)/K}(1-{M(t-s)/K})/M^2,
    ||P_M^K h||_{K}^2=
        {M(t-s)/K}(1-{M(t-s)/K})/M^2.
This is the finite observable phase-mismatch compiler:
the authentic cofinal bank eventually contains every
rational seam displacement denominator, so homologous
rational rival anchors can be tested if the observer can
prepare/compare those marked grid sources. In the actual
chronological journal the canonical source anchor is zero;
no permission to shift physical histories or arbitrary
BBP digits follows. A finer observation grid is needed for
off-grid phases; tests restricted to K=M are blind to
these rivals. The exact discrete source equation and
projection norm are tested independently of the continuous
quadratic argument in the probe.

Next: use this finite observable and positive/negative
anchor controls on whatever real continuation or phase
instrument is available, and report its actual accessible
phase closure. This is an implementable exact rational
benchmark (integer addresses and source weights), not an
assertion that the user's physical carrier realizes it.

### CVF-06. Exact holographic finite spectral resolution and the null bucket
**PROVED LOCAL**. This is a distinct (angular restriction)
diagram from the chronology-preserving pullbacks of PC-01.

Define a positive finite measure on signed nonzero harmonic
labels of the normalized virtual field:
    nu(n)=1/(4pi^2 n^2), n!=0; nu(0)=0.
Its total mass r(0)=1/12. Absolute convergence permits evaluation
of r on every finite angular subgroup. Let the L-resolution
record be obtained by restricting the phase character to the
subgroup of points a/L. Thus labels are aliased by n mod L,
and the finite nonnegative spectral weights are
    sigma_L(k)=sum_{n!=0, n=k mod L} nu(n).
Fourier transform on C_L:
    sum_k sigma_L(k) e^{2pi i k a/L}=r(a/L).
The finite oriented amplitude of CVF-03 instead has Fourier
weights |uhat_L(k)|^2, transform r_L(a)=r(a/L)-1/(12L^2).
Finite inversion therefore proves the exact relation
    sigma_L(k)=|uhat_L(k)|^2 for k!=0,
    sigma_L(0)=1/(12L^2).
Equivalently for nonzero residue, the classical partial fraction
identity sum_{n=k mod L} (4pi^2 n^2)^-1 =
[4 L^2 sin^2(pi k/L)]^-1. The proof above uses the
native resolvent and exact Fourier aliasing, not an external
partial fraction formula. The zero bucket is a real nonzero
unresolved contribution from all nonzero multiples of L:
a null finite report is not absence of arithmetic information.
This is the precise "zero-normalized" detail needed if one
wants a full probability/trace-preserving resolution map.

For L|M, reduction of the spectral label k mod M to mod L
gives exactly sigma_L by partitioning the same infinite sum.
If the zero bucket is thrown away at every stage, consistency
fails: at M> L the lost mass is 1/(12)(L^-2-M^-2) in the
coarse zero bucket. Here and below reductions of *spectral
labels* are Fourier-dual to angular subgroup inclusion
a->b a, not the chronology-preserving pullback whose Fourier
map since PC-01 is k->b k. The projective marginals do NOT
intertwine that pullback, even though the finite weights
for all nonzero labels coincide. For each fixed L one cannot
recover nu from aliases; e.g. two distinct labels congruent
mod L with the same mass are indistinguishable at that level.
All cofinal marginals plus the actual embedding of the signed
integer spectrum determine the measure: on the profinite
label space cylinder sets generate the Borel sigma algebra
of this countable inverse system, and our probability is the
pushforward of nu by the injective diagonal integer map.
Equivalently for each integer n, nested congruence events
shrink to that point in the embedded support and measure
continuity from above gives its weight. On the full Borel
inverse limit the cylinder law is unique, supported on this
countable embedded set in this model. It does not follow
that every compatible family of records is a finite integer.

Normalize by 12. The probability on signed labels has
    Prob(N=n)=3/(pi^2 n^2), n!=0.
For |N| this is precisely the n^-2/zeta(2) fixed-point
Gibbs state of NC-05/07 (classical identity zeta(2)=pi^2/6).
The unresolved bucket probability is L^-2, and the
conditional law of N/L given L|N equals that of N:
    Prob(N=L n)=L^-2 Prob(N=n).
Thus prime refinement releases a fraction 1-p^-2 of the
remaining unresolved information mass, and authentic
L_D refinement leaves exactly exp(-2 psi(D))=L_D^-2.
The zero-bucket quantity is not a claim that the integer zero
was observed. The spectral probability weights are not a
BBP source law.

A canonical isometric record encoder on the signed label
Hilbert space is
    W_L |n> = |n mod L> tensor |floor(n/L)>.
It is bijective on integer labels (including 0 if one extends
the domain), so encodes without destruction provided the
quotient register is kept. Applied to the normalized
amplitude with coefficients sqrt(12) ghat(n), tracing out the
quotient register alone generally retains residue coherences.
To obtain the *classical spectral marginal* sigma_L one
reads/dephases the residue label as an orthogonal measurement,
or retains an orthogonal source mark (e.g. the entangled
pair |n,n>). No unwarranted assertion of diagonality from
W_L alone. Quotient erasure is exactly the aliasing ambiguity;
the complete amplitude phases are not recoverable from the
single diagonal marginal. The canonical phase additionally
comes from CVF-02's oriented source. This is an operational
finite readout algebra, not physical ER=EPR or quantum advantage.

Next: discriminate a phase-authenticated BBP or Weil source
against this n^-2 fixed-point ensemble; positive residue
marginals and mixed-radix laws alone only establish the
reference geometry.

### CVF-07. Verdict, scope and the next missing arrow

Within the selected rank-one normalized circle and the
authentic finite return-bank model we have a fixed field,
canonical oriented amplitude, exact arithmetic resolutions,
phase-mask and local-action theorem, and a convergent
compatible finite spectral encoding including its null bucket.
The original causal source is not a continuum phase generator
by definition; PC demonstrated the distinction between
chronological profinite/solenoid and angular limits. The new
construction gives an explicit energy-seam attachment in the
latter, with a finite counterpart in the native marked bank.
It does not prove that the objective observer chooses a
physical circle or the proposed action. In particular arbitrary
all-pass phase twists share the same Green field and can even
obey the all-prime amplitude fixed point; endpoint equivalence
does not imply phase history legality.

The decisive new research target is to authenticate the
local inverse-response action and channel orientation under
the actual SUCC/FUCC continuation protocol, including selected
BBP phases and the completed signed Weil test. The exact
comb mismatch cost predicts a different observable from
fixed-point covariance fit: test deliberate phase-shift
perturbations, measure scale-normalized leakage, and compare
to the t(1-t) law. A matched covariance counterpart with a
different all-pass phase must fail the source test, while
a pure global translation with co-translated source should
pass. A source-sensitive proof for actual digits or Collatz
legal affine paths would need their own distribution,
phase/gating and uniform aperture bound. No positivity or
phase transfer to complete Weil is justified without its
proper test domain, half-density, authentic prime powers,
Gamma/poles and signed form. No claim about RH -> pi normality.

### Provenance

- Parent PC-01–08 (including PC-05b):
  [MANUSCRIPT](../principia_periodi_causalis/MANUSCRIPT.md).
- [NC](../principia_numerorum_causalium/MANUSCRIPT.md),
  [CRST](../principia_filorum_causalium/MANUSCRIPT.md).
- AC-01/02:
  [WAVEFRONT](../../2026-12-09/principia_activationis/WAVEFRONT.md),
  blob a03413fbe30b85c3f15b33eaa9d58eb3e2626f51;
  DG-111:
  [THREE_ACTIVATION_WAVEFRONTS](../../2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md),
  blob a43fb90727d1f888e9d3e4a35d945255126af0cc.
- Classical Bernoulli multiplication and Fourier series:
  DLMF 24.4, 24.8, https://dlmf.nist.gov/24.4 and
  https://dlmf.nist.gov/24.8. The basic ramp and Green kernel,
  Bernoulli multiplication, Fourier and Gibbs identities are
  established mathematical objects, not priority claims.
- Exact local proofs, countermodels and scope above; adjacent
  exact finite probes are regression receipts, not universal
  computation certificates. No previous status upgraded.
