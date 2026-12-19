# PRINCIPIA DUALITATIS CAUSALIS
## Oily–Pascal dual reconstruction, virtual flux decoding and signed historical tensor rigidity

2026-12-17. Additive child of HR #954 at
4e0a3d0553a725521ca3ab331bd72e6bb65fd425.
Uses WC-01/02, PL-01, HI-01/02, AR-01, AS-01, HR-03/04.
The positive Oily source, rather than an imposed independent
noise observer, is used throughout. No core or archival changes.

**Steelman.** Geometry compression should have a dual reconstruction
on the actual source. We give an exact Pascal inverse from the
native virtual reservoir, a polynomial-precision lattice decoder
of the literal finite force passport, and recover the entire signed
folded historical Gram tensor and phase ports using causal sewing.
The reconstruction requires absolute mass, initial anchor and any
extra chronology marks. It is not an inverse of a single scalar,
a metric-only reconstruction, or a proof of stress decay.

## DU-01 — Source and virtual Oily–Pascal rows (PROVED)

Write b=16 and P(t)=4-2t^3-t^4-t^5. Direct integration gives

    r(n)=integral_0^1 t^(8(n-1)) P(t) dt,  n>=1.

P(t)=(1-t)(4+4t+4t^2+2t^3+t^4)>0 on (0,1).
Let mu be the pushforward of P(t)dt under x=t^8; no
renormalization or random source is introduced. The moment
m_j=int x^j dmu=r(j+1). WC-01 gives the virtual reservoir

    T_n=sum_(j>=1) b^-j r(n+j)=int x^n dnu,
    dnu=dmu/(b-x).

The equality follows by summing the positive geometric series.
This is the Oily future Green source in its native moment variable
(cf. CX-03, WC-02). With v=-log t, x=exp(-8v), the same
reservoir has the previously derived Gamma limit. We retain
the exact unnormalized measure, not just its asymptotic Gamma shape.

For L>=0, 0<=k<=L, B_(L,k)(x)=binom(L,k)x^k(1-x)^(L-k),
define source and virtual Pascal rows

    A_(L,k)=int B_(L,k) dmu
           =binom(L,k) sum_(j=0)^(L-k) (-1)^j binom(L-k,j) r(k+j+1),
    V_(L,k)=int B_(L,k) dnu
           =binom(L,k) sum_(j=0)^(L-k) (-1)^j binom(L-k,j) T_(k+j).

These are positive, and sum respectively to r(1)=47/15 and
T_0=pi/16. (Here r(1)=4-2/4-1/5-1/6=47/15.)
The lags are genuine eight-address differences. They are the
same finite-difference instrument as the Oily lag family, now
all grades in one row. For either measure the exact degree
coarsening uses

    B_(L,k) = ((L+1-k)/(L+1)) B_(L+1,k)
                     + ((k+1)/(L+1)) B_(L+1,k+1).

In particular the actual complementary flux, not an assigned
independent distribution, pays the source row:

    A_(L,k) = 16 (L+1-k)/(L+1) V_(L+1,k)
                  +15 (k+1)/(L+1) V_(L+1,k+1).          (DU-FLUX)

Proof: multiply the degree coarsening formula by 16 and
subtract x B_(L,k)=(k+1)/(L+1) B_(L+1,k+1).
Integrate against nu, using (16-x)dnu=dmu.
This is positive term by term. Summing across k gives the exact
mass identity 16 T_0-T_1=r(1). It is not a probability
evolution on independently reselected histories. In particular,
positive source and reservoir rows cannot imply cancellation
of signed two-clock currents.

## DU-02 — Dual factorial decoder and continuous reconstruction (PROVED)

Use f_(L,j)(k)=(k)_j/(L)_j for 0<=j<=L (falling
factorials, f_0=1, f_j(k)=0 for k<j). These weights are in [0,1].
The binomial identity

    sum_(k=0)^L f_(L,j)(k) B_(L,k)(x)=x^j

follows from binom(L,k)binom(k,j)=binom(L,j)binom(L-j,k-j).
Thus, on either row, the entire degree-L moment vector is
recovered EXACTLY by a bounded inverse:

    m_j=sum_k f_(L,j)(k) A_(L,k),
    T_j=sum_k f_(L,j)(k) V_(L,k).                       (DU-INV)

These formulas are linear inverses of the displayed signed
Pascal difference map on ALL real or complex finite rows:
the polynomial bases span degree <=L and the coefficient
identities hold before integration. For row errors use the
l1 norm on entries, and sup norm on moments: inverse
operator norm is exactly 1 (j=0 attains it). Forward
operator need not be well-conditioned on signed inputs.

For the actual positive source, the resolved atomic measure
mu_L=sum_k A_(L,k) delta_(k/L) converges weakly to mu.
Indeed conditional on x its Bernstein law is Binomial(L,x);
E(k/L)=x, Var(k/L)=x(1-x)/L. For every Lipschitz probe f and L>=1,

    |int f dmu_L-int f dmu| <= Lip(f) mu([0,1])/(2 sqrt L).

The same holds for nu with its actual mass. Polynomial density
and finite mass identify the unique measure from the complete
moments. More directly, uniform convergence for continuous f
follows from uniform continuity, splitting at |k/L-x|<=eps
and using the variance bound on its complement. No measure
inversion of the selected phase itself is assumed.

Crucially the factorial decoder is EXACT at finite L, while
plugging (k/L)^j into the row is only ordinary Bernstein
approximation, and is not a valid exact source reconstruction.
A single normalized row also discards mass; all formulas assume
unnormalized weights (or the mass supplied separately).

## DU-02b — An exact chart-metric inverse, with paid boundary data (PROVED CONDITIONAL)

To distinguish reconstruction from a mere change of basis, consider
the exact continuum Oily chart belonging to the WC virtual measure,
not an assertion identifying every older Oily lag preparation.
Write u=-log x=-8 log t and

    Z(s)=int exp(-s u) dnu = int x^s dnu,  s>=0,
    A(s)=(log Z)''(s)=Var_s(u).

The last equality follows by differentiating the normalized
source density; it is the clock-clock coefficient of the
normalized-action Hessian in the specified affine chart (cf.
CA-09, which uses clock 8s and coordinate u/8).
Our density decays exponentially at large u and has positive
mass arbitrarily close to u=0. More generally assume a finite
positive measure on [0,infinity) with finite first moment and
infimum of support zero. For s>0 all tilted moments needed
exist. The tilted mean (log Z)'(s) tends to zero: for eps>0,
a fixed positive amount of mass lies in [0,eps/2], while the
tilted first moment on u>=eps is bounded by its original
first moment times exp(-s eps); divide by the denominator
lower bound. Thus, integrating twice,

    log(Z(s)/Z(0)) =
        -int_0^s [int_v^infinity A(w) dw] dv.           (DU-METRIC)

The improper integrals converge, since the inner one equals
the finite tilted mean at v, including the limit at zero.
Given the WHOLE exact clock component A on the declared
continuum chart, the support endpoint calibration and the
absolute mass Z(0), this formula reconstructs Z(s), every
T_n=Z(n), and every exact virtual Pascal row. Coupled with
DU-03/04 and the supplied causal anchor, it yields the
whole signed stress in the literal source class. This is
a nonlocal conditional inverse of a chart metric coefficient,
not a proof that a local metric patch, its curvature scalar,
a Gamma approximation, or an arbitrary Lorentz metric
determines an arithmetic source.

Without the boundary data, uniqueness fails. If two positive
Laplace transforms have the same A(s) on (0,infinity), their
ratio is C exp(a s); the constant C reflects absolute mass
and a reflects translation of the u support. Both transformations
preserve the Hessian, but change the moments. Support endpoint
zero fixes a by lim_(s->infinity) log Z(s)/s=0 (bound the
integral above by total mass and below by its mass on [0,eps]
times exp(-s eps)); fixing the mass then fixes C. Even that
does not determine a missing arithmetic seed/mark. For the
actual virtual source, DU-03 is the certified finite input
alternative; no finite/noisy second-derivative inversion
stability claim is made here.

## DU-03 — Native lattice decoding: polynomial precision, exact history
(PROVED selected on the stated domain)

At terminal clock N>=1 let L>=N, D_n=lcm(8n-7,8n-4,8n-3,8n-2)
and D_*=(8N)^4. The force belongs to D_n^-1 Z and D_n<=D_*.
We intentionally use an unreduced denominator certificate, not
a guessed exact reduced denominator. Combining DU-INV with
WC's authentic flux r(n)=16 T_(n-1)-T_n yields

    r(n)=sum_k [16 f_(L,n-1)(k)-f_(L,n)(k)] V_(L,k).
                                                              (DU-SOURCE)

All coefficients lie in [0,16]: f_n<=f_(n-1), also at the
endpoints. Hence if the supplied row Vtilde has certified
l1 error epsilon<1/(32 D_*), every decoded force value
before rounding has error <=16 epsilon<1/(2D_n).
The nearest point on D_n^-1 Z is UNIQUE and is the exact force.
No knowledge of its actual numerator is required by the decoder.

Start at the literal zero seed. Reconstruct the real unwrapped
U_n=16 U_(n-1)+r(n) from exact decoded rationals. Also reconstruct

    H_n=lcm(3,1,3,...,2n-1),
    C_n=floor(H_n U_n)/H_n, a_n=U_n-C_n,
    z_n={C_(n+1)/16}.

These are precisely WC/PL's carry, canonical cofactor and
folded phase. For terminal N=2B they supply EVERY z in [B,2B),
including its one-clock boundary. Integer winding is retained
before taking fractional coordinates. No accumulated real
error in the expanding radix map: the lattice rounding takes
place at each force, BEFORE causal propagation.

The actual source supplies such rows with a rigorous finite
certificate. Expand the exact resolvent

    1/(16-x)=sum_(j=0)^(J-1) 16^(-j-1)x^j
                                     + 16^-J x^J/(16-x).

Call the finite row V^J. Its entries undercount V and their
total deficit is <= 16^-J r(1)/15. Every V^J entry is
rational, by integrating a polynomial in t. Choose J so this
bound <=1/(128 D_*), and round each entry DOWN to the grid

    Q^-1 Z, Q=128 (L+1) D_*.

The l1 error is <=1/(64 D_*), so DU-SOURCE uniquely
recovers the exact literal rational force at all N clocks.
With L=N, J=O(log N); each rounded bin has O(log N) bits
since total mass <=r(1)/15. This is a finite positive
reservoir transcript with polynomial precision, O(N log N)
bits for the full row (plus known schema and terminal clock).
Generation from the known analytic source, rather than from an
independent measurement, is the instrument in the receipt.
There is no assertion of compression below the size of the
original force list. The exact row has N+1 coordinates, not
one real number hiding infinitely many measured phases.

Comparison: without the lattice, uniform force error eps can
accumulate as eps(16^N-1)/15. DU-SOURCE plus lattice rounding
avoids that amplification on this authenticated arithmetic
domain, not for arbitrary real force perturbations. A bad
error budget may round to a wrong force and still produce
a perfectly lawful arithmetic history.

## DU-04 — The signed historical tensor (PROVED exact recovery)

In the genuine folded Hilbert feature space of HR/PL,
use |g_n>=sum_(s in E)|phi(s z_n)>, E={1,2,4,8},
<phi(x)|phi(y)>=L(x-y)=1/4-||x-y||_circle.
Keep the complete real signed pair Gram

    K_nm=sum_(s,t in E) L(s z_n-t z_m).

Its entries may be negative, although K is positive semidefinite.
The decoder gives the exact rational K at all clocks in [B,2B);
it does not replace it with its modulus, a diagonal, or a
positive Oily covariance. It also reconstructs all oriented
complex phase ports e(h(s z_n-t z_m)), h in Z, as exact
root-of-unity labels on the common finite lifted conductor.
Conjugating them reverses the phase orientation and need not
change K: signed real stress alone is not the full complex record.

At a cut j=0,...,B, define normalized accumulated and future
feature records S_j=B^-1 sum_(i<=j) g_i,
F_j=B^-1 sum_(i>j) g_i, using consecutive n=B+i-1.
This is the complementary (positive-suffix) convention, not
HR's negative suffix primitive. The stress tensor in this
declared historical frame is

    T_j = [[<S_j|S_j>, Re<S_j|F_j>],
           [Re<F_j|S_j>, <F_j|F_j>]]
        = B^-2 [[sum_(i,k<=j) K_ik, sum_(i<=j<k) K_ik],
                [sum_(k<=j<i) K_ik, sum_(i,k>j) K_ik]]. (DU-TENSOR)

It is exactly recovered at every cut, including its SIGNED
mixed stress, without inserting a measured tensor entry into
the reservoir row. Define E=(T11+T22)/2, P=(T11-T22)/2,
C=T12. Then

    E+C=||S+F||²/2,
    Delta E=Re<S-F|h>+||h||²,
    Delta P=Re<S+F|h>, Delta C=-Delta E,

for h=g_(j+1)/B, because S->S+h, F->F-h.
This exact Ward-style transport follows by expansion, no
independence assumption. For the literal source its conserved
report may be nonzero. The case S+F=0 allows E=-C>0 but is
not asserted to hold identically on the actual source.

The unfiltered historical action of PL/HR is recovered as
B^-1 sum_(j=1)^B T_j,11. At the midpoint the recursive
defect of HR-DEFECT is exactly 2T_j,12 (with block size
fractions in the mean convention). Thus both the root and
the previously unresolved signed common coupling are exposed
by the same input, not reconstructed from a norm bound.

Using HI's finite aperture K0, the complete signed dark
contribution L(theta)(1-Phi_(K0)(theta)) is also evaluable
EXACTLY from the recovered phase port by the finite Fourier
polynomial for Phi. At finite N all phases are rational with
a common denominator D. Store the polynomial at a formal
D-th root of unity, coefficients rational, exponents modulo D.
This is an exact representation (not necessarily unique
as a cyclotomic polynomial modulo its minimal relation).
Summation with the original prefix weights recovers the
unfiltered selected dark screen with its true sign terms.
This is evaluation/reconstruction, NOT an asymptotic bound
on the recovered scalar. No physical energy–momentum tensor,
metric variation, Lorentz signature, or gravitational equation
follows from the Gram representation by itself.

## DU-05 — Marked inverse and sharp obstruction to forgetting history

(PROVED.) A fixed positive Oily reservoir is unchanged when
the expanding recurrence's seed is changed. With same forcing,
U'_n-U_n=16^n delta. Thus DU-03 is a decoder of the source
passport and the specified initial anchor separately; a
metric or reservoir row without that anchor cannot be an
injective map of selected histories. A hostile finite moving
seed can lock near zero on [B,2B) (CX-02); the same row
then reconstructs different stress given a different seed.
The moving lock is NOT an alternate valid zero-seeded BBP.

An AR common force mark e_n in g_n^-1 Z, g_n=lcm(3,2n-1),
is a separate signed chronology variable. Supplying only the
literal future reservoir and zero seed does not encode edits
that actually occurred before the shell. With a marked stream
e_1,...,e_N, retain the exact finite signed Pascal row of its
moment-coordinate vector (e_1,...,e_N,0) at L=N, defined by
the same linear difference map DU-01, now with no positivity
assertion. Apply DU-INV to recover these entries, with
l1 error <1/(2 max g_n) sufficient for rounding to their
own lattice. Or, equivalently, keep the exact primitive
mark register instead of this potentially expensive signed row.
The reconstructed actual force history is r(n)+e_n, preserving
the full P-Q null and canonical H_n anchors from AR. The
literal mark is all zero; any nonzero edit is not the literal
force passport. DU-04 applies to every such reconstructed history.

Why can't the altered chronology simply be absorbed into
one positive Oily distribution? For a single pulse e_(j+1)=a!=0,
j>=1, with all other entries of the infinite sequence zero,
there is NO finite signed measure eta on [0,1] having these
moments. All moments of x^(j+1)eta would vanish, so by
polynomial density it is zero; eta is supported at x=0,
contradicting its nonzero j-th moment. (j=0 is the endpoint
atom exception.) Thus even finite signed-measure completion
does not absorb a general birth mark into the original Oily
positive moment geometry. The finite signed row is a chart
of chronology, not a new positive Gamma reservoir.

Indeed the mark row for one pulse at j<=L is

    M_(L,k)=a (-1)^(j-k) binom(L,j) binom(j,k),  k<=j,

zero otherwise, with exact l1 norm |a| binom(L,j) 2^j.
This follows by evaluating the two binomial factors in the
Pascal difference. It explicitly exposes the condition cost
of forward signed encoding (potentially exponential); the
bounded inverse alone says nothing about that cost. Positive
mass/geometry, phase labels and signed history are not
interchangeable compression contracts.

## DU-06 — Verdict and next discrimination

SURVIVES, PROVED: positive source/virtual Pascal coupling;
exact dual factorial inverse and weak reconstruction;
polynomial-resolution exact finite force decoding with the
known lattice and mass; causal reconstruction of signed
historical stress and real/complex phase ports. The
literal selected information is retained all the way from
native virtual moments to winding and the tensor.
For marked histories the same conclusion uses the explicit
additional mark stream.

REFUTED: reconstruction solely from normalized positive
geometry without boundary/mass/edits; interpreting arbitrary
signed birth histories as a positive or even finite signed
Oily moment measure; inferring stress decay from decoder
stability. The moving seed control and marked shadow preserve
the relevant unmarked inputs and change the decoded outputs.

PROVED CONDITIONAL: the entire exact affine clock-metric
component plus support endpoint and mass recovers the virtual
row by DU-METRIC. OPEN: source-sensitive asymptotic cancellation
of the signed coarse tensor; finite/noisy metric inversion;
variation of a genuine metric to derive
physical stress; ER=EPR, pi normality. The next target is a
native inequality for the decoded mixed tensor, exploiting
the exact reservoir row and the correlated winding rather
than erasing the phase. Polynomial precision permits faithful
recovery; it does not constrain the recovered arithmetic
coherence. This packet deliberately stops at that boundary.
