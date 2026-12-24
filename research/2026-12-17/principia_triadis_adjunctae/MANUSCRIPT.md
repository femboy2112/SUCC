# PRINCIPIA TRIADIS ADJUNCTAE
## Three arithmetic involutions, marked-character rigidity and the limits of loop closure

2026-12-17. Additive continuation of PRINCIPIA RIGIDITATIS ADJUNCTAE (AR-01–08),
authenticated donor #934 at 3e93efce9b06fd03ceb5d8179cef8b2bb653b6df
(tree a7238e517d6b89d809cfbfa5298953a0339293bb), Main XXXI
58fc90ef24ef75d0dd070b023979db06a1524b5d. No imported originals changed.
RH_PROVED (SUCC): NO. Pi normality, universal Collatz, physical ER=EPR OPEN.

Maintainer's refinement: do not conflate s↔1-s, s↔conjugate(s), and
1-conjugate(s)↔conjugate(s); investigate whether the twist
1-conjugate(s)↔s occurs naturally on the authentic arithmetic rails.
Pass: construct the commuting involutions on the same carrier, distinguish
their fixed locus from a mere shared observable, quantify failure of adjoint
matching without using zeros, and give a hostile trace-identical counterfeit.
Ultimate pass, NOT achieved: prove that the common zero divisor of the
completed source lies on the coincidence locus.

Read-only dependencies: [AR-01–08](../principia_rigiditatis_adjunctae/MANUSCRIPT.md),
[FS-01–05](../../2026-12-16/principia_frobenii_scaling_site/MANUSCRIPT.md),
[AF-02–05](../../2026-12-16/principia_assimilatio_frobenii/MANUSCRIPT.md),
[RR-06](../../2026-12-16/principia_routing_rigidity/MANUSCRIPT.md),
[NM-04–08](../../2026-12-14/principia_nummi/THEOREMS.md).
No nontrivial zeta zero positions enter the construction or probes.
Notation: Hilbert inner product conjugate-linear first; adjoint is not the
same operation as commutation. Classical identities recovered, no priority
claim.

## TA-01 — A commuting square, three nonidentity transports (PROVED LOCAL)

Write z=s-1/2. On centered complex parameters let R(z)=-z,
C(z)=conj(z), J(z)=-conj(z). In uncentered notation:

    R(s)=1-s, C(s)=conj(s), J(s)=1-conj(s).
    R²=C²=J²=1; RC=CR=J; RJ=JR=C; CJ=JC=R.

The four vertices are s, R(s), C(s), J(s). In particular the
maintainer's edge J(s)↔C(s) is R applied to the conjugate chart,
and the edge J(s)↔s is the composite J itself, not an extra independent
arithmetic operation. The parameter group is the Klein four group; a
generic orbit has four vertices, not three independent coordinates.

On the critical line J fixes s, R(s)=C(s), and the orbit has two vertices
unless s=1/2. On the real axis C fixes s, R(s)=J(s), and the orbit has two
vertices unless s=1/2. R alone fixes only 1/2. The center is the only
point fixed by all three maps. These statements follow directly by
writing z=x+iy and tracking the signs of x,y.

Hence there are three nontrivial *relations*, not three independent
spatial axes. The specific critical-line condition is R(s)=C(s), or
equivalently J(s)=s. This is kinematic. Invariance of a scalar under the
group implies its zero set is a union of group orbits with preserved
multiplicities; it does NOT imply that its zeros have two-element orbits.

## TA-02 — Actual arithmetic character and three-frame defect (PROVED LOCAL)

For each genuinely marked prime p and positive winding k put
a=k log p, r=p^(-k/2), w_a(s)=exp(-a(s-1/2)). The authentic one-sided
coefficient/character product is

    r w_a(s)=p^(-ks),       r w_a(R(s))=p^(-k(1-s)).

Its three transport laws are EXACT, at every complex s:

    w_a(R(s))=w_a(s)^(-1)
    w_a(C(s))=conj(w_a(s))
    w_a(J(s))=conj(w_a(s))^(-1).

Thus the twist is already the inverse-adjoint operation on a scalar
character; no new clock or extra coupling is introduced. This is the
character transport underlying AR-01, not a derivation of the zero divisor.
In the right half-plane exterior germ the primitive contribution to
negative log derivative is (log p) r w_a(s); the reverse uses the same
marked half-density, coefficient log p, and true lag a. Do not sum both
infinite orientations naively (AR-07).

Define the *kinematic*, not Weil, mismatch at a genuine mark:

    d_a(s) = w_a(R(s))-w_a(C(s)).
    |d_a(s)|² = |w_a(J(s))-w_a(s)|²
              = 4 sinh²(a (Re(s)-1/2)).

Proof: z=x+iy, w_R=e^(ax+iay), w_C=e^(-ax+iay).
The difference is 2 sinh(ax)e^(iay). The other difference is its
conjugate. Every single nonzero genuine mark has zero mismatch iff
Re(s)=1/2. The mismatch retains the phase in d_a and its squared
norm is independent of the phase. Equality of reverse and adjoint,
not equality of commuting scalar products, selects the locus.

For any nonempty finite bank B of genuine marked (p,k), with positive
weights c_a=(log p)p^(-k/2), let

    D_B(s)=sum_B c_a |d_a(s)|².

Then D_B is strictly positive off the critical line,
D_B>=4(Re(s)-1/2)^2 sum_B c_a a² (|sinh u|>=|u|),
and it is strictly increasing in |Re(s)-1/2| away from zero.
Its exact transverse Hessian at the line is 8 sum_B c_a a².
This is a local, zero-independent quantitative witness: if an
independent argument bounds D_B(s) by eta, the distance to the line
is at most sqrt(eta/(4 sum_B c_a a²)).
No such bound on the actual zero divisor is known. The finite positive
defect cannot be inserted into the signed Weil form by definition.

Chebyshev closure: define X_a=(w_a+w_a^-1)/2. For m>=1,
X_(ma)=T_m(X_a), from the Laurent-polynomial recurrence. The odd
part Y_a=(w_a-w_a^-1)/2 obeys Y_(ma)=Y_a U_(m-1)(X_a);
Y_a²=X_a²-1. These identities are exact in the complex chart;
on Re(s)=1/2 they specialize to trigonometric harmonics; away from it
they retain the hyperbolic amplitude. Keeping only X loses the sign
of the orientation, so the marked Y or the original pair is required.
This recovers AR-02's phase ordering without changing the clock.
No relationship between BBP carries and zeta zeros is presumed.

## TA-03 — Two genuinely incommensurate clocks separate the frames (PROVED LOCAL)

A single prime clock is periodic in Im(s). But the map
s↦(w_log2(s),w_log3(s)) is injective on C. Equal characters force equal
real parts by moduli. If the difference in imaginary parts is t,
then t log2=2 pi m and t log3=2 pi n. For t≠0, nonzero integers
m,n would give 3^m=2^n, impossible by unique factorization.
Thus two authentic clocks separate every distinct vertex of TA-01;
one clock can alias a reflection or conjugate at isolated phases.

A deliberately weak explicit finite-window stability bound is available.
For real epsilon,T with 0<epsilon<=T, T>=1 and epsilon<=|t|<=T,
let M=ceil(T+1), a=log2, b=log3. Define d=max of the two
distances of at,bt to 2 pi Z (in [0,pi]). Choose nearest m,n
to at/(2 pi),bt/(2 pi); by changing t's sign assume t>=0.
Both m,n are nonnegative and <=M. If both are zero then d>=a epsilon.
Otherwise 3^m and 2^n are unequal, and

    |bm-an| = |log(3^m/2^n)| >= 1/max(3^m,2^n) >= 3^(-M),
    |bm-an| <= (a+b)d/(2 pi).

The first inequality is the integral of 1/x between distinct positive
integers. Also |exp(i theta)-1|>=2 dist(theta,2 pi Z)/pi.
Combining,

    max(|exp(-iat)-1|,|exp(-ibt)-1|)
    >= min(2 a epsilon/pi, 4/((a+b) 3^M)).

No effective uniform bound on the full unbounded imaginary axis is asserted;
indeed near-aliases arise from simultaneous approximation. This is a
finite-window phase discriminator, not a zero detector. It uses the actual
two primes, not independent arbitrary phase controls or rounded common mesh.

## TA-04 — Native half-density metric is rigid on a reversible arithmetic lift
(PROVED LOCAL under declared representation)

A concrete arithmetic lift uses the positive rational multiplicative
group G=Q_{>0}, not the positive integer semigroup alone. Each vertex
is marked by its finitely supported vector of integer prime valuations.
Let H_W=ell²(G,W) with diagonal weight W(q)>0, and define on finite support

    D_p f(q)=sqrt(p) f(p q).

For all primes simultaneously, D_p extends unitarily iff W(q)=W(1) q.
Indeed ||D_p f||²=sum_q p W(q/p)|f(q)|². For equality on delta functions
one needs W(p q)=p W(q). Unique factorization and inverse steps give
the asserted weight for every rational q. Conversely that weight
gives norm preservation and D_(1/p) is the inverse. This is uniqueness
within diagonal metrics with the stated positive multiplier; not a
uniqueness theorem for all possible observer inner products.

In that metric define

    I f(q)=q^-1 f(1/q),      K f(q)=conj(f(q)).

I is a unitary involution by changing q↔1/q, K an antiunitary involution,
and IK=KI. Direct substitution gives I D_p I=D_(1/p)=D_p* and
K D_p K=D_p (the arithmetic shift is real). On the formal
generalized characters f_s(q)=q^-s (not vectors in H_W),

    D_p f_s=w_logp(s) f_s,
    I f_s=f_(1-s),        K f_s=f_conj(s),     IK f_s=f_(1-conj(s)).

The phase twist is now a concrete arithmetic operator identity
on one lift, not a relabeling of independently generated frames.
The unitarity condition on formal scalar eigencharacters agrees with
TA-02, but f_s is never in H_W: already q=p^j, j in Z, contributes
W(1) p^{j(1-2 Re(s))}, whose two-sided series diverges for every s.
No eigenvalue of this lift has thereby been identified with a zeta zero.

The real-place analogue is L²(R_+,dq), D_a f(q)=sqrt(a) f(a q),
I f(q)=q^-1 f(1/q); q=e^u and f↦e^(u/2) f(e^u) is the unitary log
chart, I becomes u↔-u. This is the same half-density convention entering
AR-05's theta completion, not a new assumption about physical space.

Compress to the integer subspace H_N. In the orthonormal basis
e_n=delta_n/sqrt(W(n)), D_p sends e_n to e_(n/p) if divisible, otherwise
outside H_N. Let A_p=P_N D_p P_N. Then A_p*=forward multiplication
e_n↦e_(pn), A_p A_p*=1, and A_p* A_p=P_(pN). The forward step
is isometric but not surjective; the reverse loses precisely
the nondivisible boundary. A local arithmetic semigroup is not
automatically unitary because its reversible completion is unitary.
The ordered prime-power source in AR/FS still requires positive
integer labels and the log-derivative coefficients; the full Q lift
is a representation of valuation transport, not a replacement Euler bank.

## TA-05 — Completed reflection is compatibility, not a zero confinement theorem
(CLASSICAL recovery / PROVED LOCAL operator interpretation)

AR-05 derives the actual completion with theta inversion and both pole
charges from the same marked prime bank. Recall, for Re(s)>1,
Lambda(s)=pi^(-s/2) Gamma(s/2) prod_p (1-p^-s)^(-1).
Let theta(t)=sum_(n in Z) exp(-pi*n²*t). Poisson summation gives
theta(1/t)=sqrt(t)theta(t). Splitting the Mellin integral at t=1,
one obtains meromorphically

    Lambda(s)=1/[s(s-1)] +
       1/2 int_1^infty (theta(t)-1)
                 [t^(s/2)+t^((1-s)/2)] dt/t.

The correction is exactly 1/(s-1)-1/s. Both Gamma and poles are
load-bearing. The integral is entire by rapid decay and explicitly
R-invariant. Define xi(s)=s(s-1)Lambda(s)/2. Then

    xi(R(s))=xi(s),
    xi(C(s))=conj(xi(s)),
    xi(J(s))=conj(xi(s)).

The distinct arithmetic transport and conjugate transport have a
shared *output* even off the critical line when composed accordingly.
Equality of completed amplitudes therefore does not imply equality
of characters: the observation has forgotten the mismatch. On the
line J fixes s so xi(s) is real. Away from zeros,
xi'/xi(R(s))=-xi'/xi(s);
xi'/xi(J(s))=-conj(xi'/xi(s)), giving purely imaginary log derivative
on the critical line away from zeros. This is classical reflection, not
derived from loop closure alone. Reference: NIST DLMF 25.4, 25.5;
AR-05 has the positive completed theta matrix-element representation.

The exact mathematical next target is to prove, using the completed
signed source and not its symmetry alone, that every zero rho has
D_B(rho)=0 for one nonempty genuine bank (or an equivalent positive
Weil certificate). This is an equivalent target, not proof progress.
Reflection maps possible off-axis zeros into quartets with the same
multiplicity. The entirely symmetric polynomial in z
(z²-(1/4+i)^2)(z²-(1/4-i)^2) gives an exact off-axis quartet control;
AR-05 and NM-07 supply much stronger positive-kernel countermodels.

## TA-06 — Loop traces, stationary Gram and a nilpotent ghost (PROVED LOCAL)

For a complex sequence k_n on integers, k_-n=conj(k_n), the
following are equivalent:
(a) every finite Toeplitz form (k_(j-i)) indexed by finite
integer sets is positive semidefinite;
(b) there is a Hilbert space H, a cyclic vector v, and a unitary U
such that k_n=<v,U^n v> for all integers.

(b) implies (a) by the squared norm of sum c_j U^j v.
For (a), take finitely supported formal linear combinations of
symbols e_j (j in Z), quotient the null space of the Gram and
complete. The shift e_j↦e_(j+1) preserves the Gram and its null
space, has inverse e_j↦e_(j-1), and so extends to a unitary.
v=e_0 is cyclic. This is the standard positive-definite/GNS
construction, with no novelty claim. A *stationary positive*
loop kernel — with compatible off-diagonal contacts — gives
unitarity; a closed diagram or trace of each loop is insufficient.

More specifically, even the COMPLETE return trace (all signed
windings) and determinant cannot distinguish a nilpotent ghost.
Compare A=I_2 and B=[[1,1],[0,1]]. For every n in Z,
B^n=[[1,n],[0,1]], so Tr A^n=Tr B^n=2.
Their characteristic polynomial and det(I-uA)=det(I-uB) agree.
A is unitary, whereas B is not unitary for ANY positive definite
Hermitian metric: if B* G B=G then the norm of B^n e_2 must remain
constant, but B^n e_2=n e_1+e_2 has quadratic norm with strictly
positive leading coefficient G_11. Contradiction. Equivalently a
unitary has no nontrivial Jordan block. Even compatible trace
data on every single winding cannot certify unitarity of an
actual state transport without positive Gram contacts. This is
a stronger trace-only non-identifiability control than a badly
normalized local loop. It does not posit a second authentic zeta.

In FS-01 the cyclic shifts are explicitly permutation unitary, so
this control does not refute them; it refutes attempts to derive
that property from the loop trace alone. For their de-wound
signed deficit K_p-I, AR-02 already shows both signs. At the
global level the signed Weil aperture needs Gamma, both pole
charges and genuine prime coefficient marks. A Hilbert dilation
of a different positive bank cannot pay that debt.

## TA-07 — What a causal-string interpretation would actually require
(CONJECTURAL research direction; no physical string-theory claim)

A rail is a marked one-dimensional transport. Taking a trace closes
a time/transport history into a loop; taking an adjoint reverses
the oriented history with the declared metric. These structures
are appropriate ingredients for a dagger category of marked rails.
Prime circles are independent connected primitive returns in
FS-01; products of Euler factors glue multiplicative integer
addresses, but the logarithmic derivative retains only primitive
connected prime-power returns, not mixed composite lengths.
AR-04's matched non-Euler control tests exactly this distinction.

The closest Witten analogy at this stage is instead his Chern–Simons
Wilson-loop observable, the trace of holonomy around an oriented
closed curve (E. Witten, 1989, equation (1.5)): conjugating a finite
rail return by an invertible change of frame likewise leaves its
trace invariant. His observable belongs to a gauge theory on a
three-manifold with a specified path integral, neither of which our
prime-cycle trace constructs.

A two-dimensional string worldsheet, a sewing/factorization law for
surfaces, conformal structure, anomaly control and a dynamics with a
physical interpretation are *additional* mathematical objects.
A repeated rail, a trace, a Klein four symmetry, or the phrase
SUCC x FUCC ~ CUCC does not derive string theory, Witten's work,
3+1 spacetime, or a physical dimensionality. A rigorous next step is
to construct a source-marked oriented bordism/rail model, declare
its object Hilbert spaces, composition, dagger, tensor and trace,
prove the sewing identities under two decompositions, and check
that composite primitive aliases are excluded. Compare to standard
worldsheet/TQFT constructions only after those maps exist.
Connes–Consani scaling-site prime circles and finite-field Hodge
graph methods remain closer mathematical antecedents for this
arithmetic problem than an unconstructed physical string model.

## Ledger and next discrimination

- TA-01–04: PROVED LOCAL for the explicitly typed arithmetic character
  and metrics; TA-03 finite bound, not infinite-scale discrimination.
- TA-05: CLASSICAL reflection and operator chart; zero confinement OPEN.
- TA-06: PROVED LOCAL Hilbert criterion; trace-only carrier inference
  REFUTED by an exact Jordan control.
- TA-07: CONJECTURED model direction; no physical theorem.
- Native RH proof obligation: extend source-complete signed Weil
  positivity to cofinal apertures (FS-04/FS-05, AM-05, AR-06/08);
  demonstrate genuine positivity, not an equivalent restatement or
  a replacement of signed coefficients by D_B.
- Phi (path) resolved locally for the involutions and adjoint. Sigma
  (source) authenticated for the marked coefficients from AR/FS and
  integer valuation law; the map from zero divisor to the positive
  fixed-locus mismatch is absent. No scalar truth score.
- Probe uses exact Gaussian-rational characters and rational valuation
  weights, independent integer factorization, Chebyshev recurrences,
  stationary Gram factorization, counterfeit trace controls, plus a
  finite nonrigorous actual-clock stability diagnostic. See receipt.

Primary mathematical references: NIST DLMF §25.4
https://dlmf.nist.gov/25.4 and §25.5 https://dlmf.nist.gov/25.5;
AR-05 explicit derivation and source bibliography. Classical
GNS/positive definite sequences and Hilbert adjoints are used with
proof above. No external proof of RH replayed.

Physical analogies: E. Witten, *Quantum Field Theory and the Jones
Polynomial*, Commun. Math. Phys. 121 (1989) 351–399,
https://doi.org/10.1007/BF01217730 ; D. Tong, *Lectures on String Theory*,
https://www.damtp.cam.ac.uk/user/dt281/string.html .
