# PRINCIPIA RESIDUI CUCC — the recursive attractor and critical residual stress

2026-12-15. OBJECTIVITATIS VI, parent 60ac29a29290c68153a832fe141e72a296a8093c
on draft PR #933, Main XXXI 58fc90ef24ef75d0dd070b023979db06a1524b5d.
Research continuation of [RAMIFICATIONIS](RENORMALIZATION.md),
[MATERIALIS](MATERIAL.md), [EHHS](EHHS.md), [VARIATIONAL](VARIATIONAL.md),
and the [proof spine](../../../docs/principia/PROOF_SPINE.md).

Maintainer hypothesis: finite observer frames cohere through an
unending productive computation of the complete causal carrier;
authentic arithmetic occupies a recursively maintained stable stress
sector, and persistent selected-frame bias excites an incompatible
residual stress. We distinguish two exact operators: the strictly
contractive reciprocal tail and the critically renormalized phase-band
translation. They are NOT the same sector. A positive tail Hessian is
not a normality proof. No literal physical EHHS dynamics asserted.

## Hole contract and preregistration

Given the literal r_n, U_0=0 and retained phase/carry history, construct
a single authenticated observer whose tail is the unique bounded
coherent completion, and whose renormalized phase-stress reservoir
satisfies

    S_(B,d_B)/d_B -> 0  for a source-defined d_B -> infinity, d_B<=B,

where S is defined in OB-44, with the weaker fixed positive middle-half
R1 target allowed. In particular a uniform O(1) reservoir on d_B=B
would close the full shell target. The first part (tail completion,
exact reciprocal susceptibility) is proved for the declared operator
geometry. Bias forcing extensive critical-band stress is proved. The
independent reservoir bound for the actual selected source is OPEN.
The strictly stronger claim that every authentic tail with bounded
quadratic action has unbiased digits is not justified.

Novelty tax: the completed-tail Green kernel, rank-one boundary
commutator, finite-frame terminal-aperture limit, renormalized primitive
band stress, exact finite-reference stress mean, and rooted soft-action
countermodel each have source-independent mathematical derivations.
The vanishing average S criterion is equivalent to normality on the
literal orbit, not a weaker theorem or a proof of the reservoir budget.
The reduction provides a particular critical spectral mode that a
future boundary-sensitive coupling must control. Tail attraction,
arithmetic pole positivity, or stiffness conditioning cannot be
used as an independent bound on S; OB-10, OB-11, OB-36 and OB-48
provide adversarial witnesses.

Probe domains fixed before execution: tail indices 1,2,8,64,257,4096,
16384 at depth 18 with rigorous rational remainder; weighted/unweighted
Hessians at sizes 3,9,13; constant/periodic rational orbit and equal
finite grid controls; full early history, actual raw phase tower and
one-tap dyadic injection at shell B=8,16,32,64,97, depths B;
finite-origin reference enumeration with B=2,d=2, 4096 origins and
arbitrary rational offsets. Reject a claimed source-derived selection
if the nonnormal stable-tail source survives, or if the rooted
small-action injection sustains the phase tower. B=97 is an
extrapolation check, not a blinded holdout. Exact rational probes
test local identities and inequalities; no finite test certifies a
universal selected asymptotic. Next lamp: a native *non-soft* causal
coupling enforcing true pole/carry contact and bounding the critical
spectral sector, not merely a continuous cost for boundary mismatch.

## OB-40 — rooted inverse limit of finite causal apertures [PROVED LOCAL]

Let b=16, r_n the literal signed four-pole tap, U_0=0,
U_n=b U_(n-1)+r_n. Put C_n=(8n+1)^(-2), n>=0. The proof
spine's positive split gives 0<r_(n+1)<=15 C_n and C_(n+1)<C_n.
At finite frame M retain all U_0,...,U_M and the completion
variables t_0,...,t_M with

    b t_n-t_(n+1)=r_(n+1), 0<=t_n<=C_n.

The affine backward map sends [0,C_(n+1)] into [0,C_n]:
its upper bound is (15 C_n+C_(n+1))/16<C_n and lower
bound is positive. Thus every allowed terminal t_M determines
one finite history obeying every earlier aperture. Restricting
from M+1 to M gives a compatible subset, not necessarily a
surjective restriction map. At fixed clock n, the nested
permitted intervals have exact diameter b^(-(M-n)) C_M,
tending to zero. Their common point is

    T_n=sum_(j>=1) b^-j r_(n+j).

This defines a unique thread (the inverse limit of the
nonempty compact restricted histories), simultaneously at all
finite clocks. Its positive apertures follow from the same
bound. Completion Z_n=U_n+T_n obeys Z_(n+1)=b Z_n;
Z_0=T_0 because U_0=0. The BBP evaluation in the proof spine
identifies T_0=pi/16. No digit-statistical hypothesis enters.

In particular the finite histories can be extended to
increasing depths without waiting for an actual infinite
computation to finish. This is a guarded productive recursion
in the mathematical sense that each bounded aperture is
uniquely resolved in the limit. It is not a literal lambda
calculus beta-normal form or proof of termination of arbitrary
programs. The compatibility relation and shrinking ambiguity
are the precise observer geometry used here.

Without the tail aperture, the finite-compatible infinite
solutions include T_n+b^n delta for arbitrary real delta.
The stable future boundary is load-bearing. Retaining the
root and all recurrence relations is not by itself a bound
on the completed phase readout.

## OB-41 — attractor and four-stage normalized cycle [PROVED LOCAL]

On the Banach space ||t||_(2,infty)=sup_(n>=0)(n+1)^2 |t_n|,
define F(t)_n=(r_(n+1)+t_(n+1))/b. F maps this space to
itself and has Lipschitz constant <=1/b, since the
shift weight ratio ((n+1)/(n+2))²<=1. Iterating from zero
gives the successive finite geometric tail sums. From any
initial element, ||F^j(t)-T||<=b^-j||t-T||. Existence and
uniqueness also follow directly by summing the series and
subtracting fixed point equations. The normalized coordinate
s_n=(n+1)^2 t_n obeys

    s_n=(n+1)^2 r_(n+1)/b
         + ((n+1)/(n+2))² s_(n+1)/b.

For n>=2 the positive dipole split proves

    0<=r_n-c/n²<=2/n³, c=15/64.

Indeed all three denominator products have factors
8n-a with 0<=a<=7; their leading coefficients sum to c.
The excess relative factor is bounded by
(1-7/(8n))^-2-1 <= 2(7/(8n))(16/9)^2.
This times c is <2/n. For the tail, use
|n²/(n+j)²-1|<=2j/n and the geometric sums:

    |n² T_n-1/64|
      <= [2/(b-1)+2 c b/(b-1)^2]/n.

This elementary estimate proves n² T_n ->1/64.
For each step, apply the actual r_(n+1) injection, then
factor backward division by 16 into four divisions by 2:

    L_(n,j)=n²(r_(n+1)+T_(n+1))/2^j, j=0,...,4.

These are declared intermediate coordinates of the exact
backward arithmetic, with L_(n,4)=n² T_n. Their limits are

    1/64 --(+15/64)--> 1/4 --> 1/8 --> 1/16 --> 1/32 --> 1/64,

where the four arrows after injection each halve. The
first input is n² T_(n+1)->1/64. This is the actual limiting
normalized affine cycle under this factorization, not
four independently derived physical forces, nor a proof
that the pole prefix tree equals the phase tree.

In forward homogeneous coordinates the error is
d_n=b^n d_0, unstable except at d_0=0. In backward
completion coordinates the error contracts. The reciprocal
attractor is thus a boundary-selected solution of a
hyperbolic scalar recurrence; the word attractor refers to
backward iteration, not stability under a forward perturbation.

## OB-42 — EHHS reciprocal Hessian and rooted Green kernel [PROVED LOCAL MODEL]

Use the full clock Hilbert space ell²(N_0). Let L denote
the left shift (Lt)_n=t_(n+1), A=b I-L, f_n=r_(n+1).
Since ||L||=1 and b>1,

    A^-1=sum_(j>=0)b^(-j-1)L^j,  T=A^-1 f.

The literal f is square summable. Choose W diagonal with
w_n=(n+1)k_(n+1), the extensive positive material cell of
OB-23/24. The derived bounds give 1<=w_n<=3 (n=0:
208/73<3; for n>=1 use the s bound). In this specified
constitutive coordinate, the squared residual action and
stress are

    S_tail(t)=1/2 ||W^1/2(At-f)||²,
    e=At-f,
    grad S_tail=A* W e,
    H_tail=A* W A.

The unique minimizer is T (zero mismatch). The second
variation is H_tail, uniformly coercive:

    (b-1)² I <= H_tail <= 3(b+1)² I.

Derivation uses (b-1)||d||<=||Ad||<=(b+1)||d||.
The choice W is a declared pole-derived material
normalization from OB-23, not a proved unique CUCC metric.
This is a least mismatch action on the exact reciprocal
constraint, not a variational selection among different
BBP digit histories or a physical geodesic theorem.

The exact Green susceptibility is

    G=H_tail^-1=A^-1 W^-1 (A*)^-1,
    G_(nm)=sum_(k>=max(n,m)) b^(-(2k-n-m+2))/w_k.

The product expression follows by multiplying the
triangular inverse entries, with absolutely convergent
geometric kernel. In the unweighted case,

    G_(nm)=b^(-|n-m|)/(b²-1).

Hence the source-normalized kernel lies between one-third
of this expression and the expression itself entrywise
(as well as the operator comparison). Memory in this
reciprocal sector has an exact exponential Green decay.
Since w_n=1+(41/64)/(n+1)+O((n+1)^-2), expanding the
reciprocal term in the geometrically summable diagonal
kernel yields

    G_(nn)=(1/(b²-1))[1-(41/64)/(n+1)+O((n+1)^-2)].

For the unweighted half-line, L L*=I and L*L=I-P_0,
P_0 projects onto the rooted clock. Therefore

    A*A-AA*=-P_0.

This is an exact rank-one ordering defect caused by the
boundary, not a canonical physical commutator. A finite
cutoff has additionally the opposite rank-one terminal
defect. It clarifies why retaining both incoming and
outgoing causal clocks is not equivalent to forgetting the
root in a translation-invariant infinite line model.

A declared conservative linear dynamics ddot d+H_tail d=0
has conserved 1/2(||dot d||²+<d,H_tail d>), obtained by
differentiation, and is stable in this energy norm. It is
an optional mathematical realization of reciprocal mode
dynamics; the actual BBP clock recurrence is not this ODE.

## OB-43 — rooted mismatch work and boundary layer [PROVED LOCAL MODEL]

For a perturbation d=t-T and residual e=A d,

    d_0=sum_(k>=0)b^(-k-1)e_k

on the stable ell² space. Define a unit displacement
constraint d_0=delta, with no restriction that e vanish.
Cauchy-Schwarz in weighted residual coordinates gives

    S_tail(T+d) >= delta²/(2 G_00).

Equality holds for e_k proportional to b^(-k-1)/w_k,
or equivalently d_n=delta G_(n0)/G_00. This follows
also by minimizing H_tail quadratic energy with a fixed
boundary coordinate. In the unweighted case the minimizer
is d_n=delta b^-n and the work is (b²-1)delta²/2.
Contrast with the homogeneous forward constraint e=0:
there the only stable solution is delta=0. A boundary
layer with a small nonzero residual is quite different
from a forbidden homogeneous mode.

For finite depth N with terminal d_N=z, the exact
identity is d_0-b^-N z=sum_(k<N)b^(-k-1)e_k. The minimum
work is (delta-b^-N z)²/[2 sum_(k<N)b^(-2k-2)/w_k],
attained by the same weighted Cauchy-Schwarz optimizer.
This is the operational boundary-work law. In particular
there is no positive shell-independent energy barrier
from an exponentially small root displacement. The
phase readout has derivative b^n with respect to endpoint
and is not uniformly Lipschitz in this mismatch norm.

## OB-44 — Chebyshev-renormalized phase stress and critical tower [PROVED LOCAL]

This is a DIFFERENT Hilbert geometry from ell² tail
coordinates. Use J and R from OB-14/34:
H0=-1/2 partial_x² on the circle, constants removed;
||eta||_J²=sum_(h!=0)|hat eta(h)|²/(2 pi² h²) for
zero-mass eta. Let T(x)=b x mod1, P=R T_*, Q=I-P.
P is the orthogonal projection onto b-divisible modes.
R is a 1/b contraction in norm; bR is an isometry on
zero-mass measures. Q selects primitive modes.

For a cloud of completed phases at clocks B,...,2B-1,
write mu=mu_B, mu_j=T_*^j mu, eta_j=mu_j-m, and
v_j=Q eta_j in the primitive Green sector. Exact scale
orthogonality gives

    eta_0=sum_(j<d) R^j v_j + R^d eta_d,
    J(mu)=sum_(j<d) b^-2j ||v_j||_J²+b^-2d J(mu_d).

The actual Chebyshev resolution correction is to compare
each band in its own angular units rather than attenuate
by b^-2j. Thus define the normalized stress ledger

    S_(B,d)=sum_(j<d)||v_j||_J²
           =sum_(j<d)b^(2j)||R^j v_j||_J².

The factor comes from the exact Green norm of R^j;
the sum is a new declared choice of equal-scale work
rather than a derivation of physical energy units.
Equivalently it is a truncated weighted Fourier norm:
frequency h with b-adic exponent j<d has weight
b^(2j)/(2 pi² h²). Each band has disjoint support.
Do not conflate Haar phase variance with tail mismatch.

A useful exact telescoping identity is

    S_(B,d)=(1-b^-2) sum_(j<d) J(mu_j)
                  + b^-2 [J(mu_0)-J(mu_d)].

This follows from ||v_j||²=J(mu_j)-b^-2 J(mu_(j+1)).
Every finite uniform-weight cloud of B points has
J>=1/(6B²) by OB-31, including collisions. Hence at
fixed B this equal-scale infinite sum diverges at
least linearly in d, up to the bounded endpoint.
Even an equal-grid cloud can alias into coincidence
at high scale. The correct limit regime must increase
the observation aperture B too; demanding finite
unregularized stress for any fixed finite observer is
inconsistent. The order and normalization of limits
are part of the observer definition.

## OB-45 — persistent selected bias necessarily excites a critical stress mode [PROVED LOCAL; incompatibility conditional]

For the completed literal orbit z_n={b^n pi/16},
mu_j is exactly the length-B window starting at B+j.
If 0<=j<=B, replace at most j points at either endpoint.
A point vector has norm 1/sqrt(6), so

    ||eta_j-eta_0||_J <= 2j/(sqrt(6) B),
    ||v_j-v_0||_J <= 2j/(sqrt(6) B),
    | ||v_j||²-||v_0||² | <= 2j/(3B).

The last line uses both norms <=1/sqrt(6).
Similarly from the one-step window change,

    p_0=||v_0||² >= (1-b^-2) J(mu_0)-2/(3 b² B).

Consequently, for 1<=d<=B,

    S_(B,d) >= d[(1-b^-2)J(mu_0)-2/(3 b² B)]
                    - d(d-1)/(3B),
    |S_(B,d)/d-(1-b^-2)J(mu_0)|
            <= 2/(3 b² B)+(d-1)/(3B).

Suppose along an unbounded sequence of B,
J(mu_0)>=epsilon>0. Put c=(1-b^-2)epsilon/2.
For large B, p_0>=c. For
0<=j<=floor(3cB/4), p_j>=c/2. Thus S_(B,B)
>= (c/2)(floor(3cB/4)+1) = Omega_epsilon(B).
This is an unconditional incompatibility with a
sublinear renormalized phase-stress reservoir on
depth B. It is NOT yet incompatibility with the actual
tail minimum of OB-42: the reservoir bound does not
follow from that minimum. For d_B=o(B), the average
stress is asymptotically exactly (1-b^-2)J(mu_B);
a reservoir upper bound per depth tending to zero
is sufficient and, in that regime, equivalent to
normality.

In a weak subsequential limit of persistent-biased
clouds, compactness of the circle gives invariant
probability nu (one endpoint shift costs 2/B in
total variation). The Green kernel is continuous so
J(nu)>=epsilon, and

    v=Q(nu-m), ||v||_J²=(1-b^-2)J(nu)>0.

At every renormalized depth the same nonzero v
returns. It is a neutral (eigenvalue one) mode of
the shift on the constant primitive-band sequence
in ell-infinity, not a vector of ell². The Abel
regularized energy for 0<a<1 is exactly

    sum_(j>=0) a^(2j)||v||² = ||v||²/(1-a²).

This divergence is a precise incompatible stress
mode for the finite-energy equal-scale sector.
It is critical rather than exponentially growing;
the exponential homogeneous instability of OB-41
is a separate scalar tail phenomenon. No assertion
that every actual rooted history must occupy the
finite-energy phase sector. The remaining work is
to derive that occupation from arithmetic contact,
not to impose it as a new axiom.

For the completed two-step R1 return q b^(n-1)alpha,
q=b²-1, the same shift identity holds. OB-15 gives
J>1/1024 for failure of its 3/16 target; hence those
failures also force an extensive critical tower.
A normality-strength bound is unnecessary for a
fixed positive middle-half fraction.

## OB-46 — authenticated raw transport without resolution blowup [PROVED LOCAL]

Naively applying T^j to the early raw cloud multiplies
its tail error by b^j. The full retained arithmetic
instead supplies the later raw clocks U_(n+j)
directly, with error bounded by C_(n+j). Define
mu_raw,j as the genuine length-B raw window starting
at B+j. For the circle kernel K=B_2, Lipschitz
constant 1 gives, with tau=(8B+1)^-2,

    |J(mu_raw,j)-J(mu_j)| <=2 tau,
    |J(T_*mu_raw,j)-J(T_*mu_j)| <=2b tau.

Therefore if p_raw,j is computed by the exact
primitive difference of that rational cloud,

    |p_raw,j-p_j| <=2(1+1/b) tau,
    |sum_(j<d)p_raw,j-S_(B,d)| <=2d(1+1/b) tau.

This holds uniformly for every j>=0, even j proportional
to B or larger. It is a source-side computational
renormalization theorem: retain the next authentic
clock rather than phase-exponentiate a prematurely
truncated observation. The approximation is certified
by the positive literal tail, not a floating-point pi
evaluation. Full correct arithmetic access preserves
the distinction, but also lets one observe the
selected stress rather than prove it small.

For the raw two-step return the tails yield the same
bound with tau/b (use positivity of T_n and T_(n+2),
both <=tau). This is independent of the rational
odd-primary lift issue: use actual rational return,
not division of an isolated fractional cofactor.

## OB-47 — exact renormalized reference mean and extensive coordination [PROVED LOCAL reference; selected OPEN]

Use the actual same-forcing origin reference of OB-16/17.
Choose independently uniform radix digits of
s=k/b^(B+L), 0<=k<b^L, L>=B+d-1, so that the
window at shift j<d has phase offsets a_i and
shift b^(j+i) k/b^L for 0<=i<B. This includes
literal raw or completed offsets. Define p_j by
the primitive measure projection on each window.

The primitive pair kernel is K_prim(t)=K(t)-b^-2 K(bt).
Its Fourier modes are precisely b-nondivisible, and
K_prim(0)=(1-b^-2)/6. For distinct clocks the
difference over a uniform origin grid is uniform on a
translate of a mesh M^-1 with M=b^(L-j-i) for the
smaller i. This is divisible by b; average every
primitive Fourier mode over that grid to zero. The
same follows by the exact Bernoulli multiplication
identity of OB-16 (alias terms cancel), without an
infinite-frequency truncation. Hence exactly

    E_ref p_j=(1-b^-2)/(6B),
    E_ref S_raw=(1-b^-2)d/(6B).

Here S_raw=sum_j p_j on the raw shifted reference;
on completed offset windows this is S_(B,d).
The mean at depth d=B is (1-b^-2)/6, while the
persistent-biased completed phase tower has stress
Omega(B). This is an exact reference-sector scale,
not an energy bound at zero origin.

Moreover condition on any trailing digits after a
window's B active seed digits; the leading j digits
vanish mod one, and OB-17 applies with arbitrary
fixed offsets to those B uniform digits. Its
exponential moment with lambda=3/20 implies for each j

    E_ref exp(lambda B p_j) <= E_ref exp(lambda B J(mu_j))
                            <= C0=2 exp(3/50).

No independence between windows is required. By convexity,

    E_ref exp(lambda B S_raw/d) <= C0,
    Pr_ref(S_raw/d>=epsilon) <= C0 exp(-lambda B epsilon).

For any probability Q on this same finite origin
register, the exponential tilt/KL inequality gives

    E_Q S_raw/d <= [D(Q||ref)+log C0]/(lambda B).

This makes an extensive tower load exponentially rare
on the declared admissible-origin reference and quantifies
the origin precision coordination. It generalizes the
single-window ledger without assuming independent
branch histories. It does not upper-bound a prescribed
zero origin. A Dirac leaf costs L log b, and selecting a
law using the desired phase stress as input is circular.
A source-derived Q with subextensive KL and protected
selected stress, or an independent conserved reservoir,
remains an open arithmetic coupling. This is an
explicit candidate falsifiable by OB-48 and OB-36.

## OB-48 — hard-root soft-action crucible [PROVED LOCAL countermodel]

First an infinite coherent counterexample in a relaxed
source class: take t'_n=1/[64(n+1)²] and taps
a_n=b t'_(n-1)-t'_n, origin U'_0=0. They are positive
rational, with a_n~15/(64n²) and t'_n~1/(64n²).
The exact completed phase is b^n t'_0=b^n/64,
an integer for n>=2. Its raw circle cloud approaches
coincidence and p_j approaches (1-b^-2)/6 in late
windows. The same inverse recursion, contraction,
squared-scale cycle and zero mismatch work relative
to its own forcing all hold; its phase sector is
maximally biased. OB-10 supplies much stronger
rational-tail controls matching arbitrary fixed
asymptotic orders and an arbitrarily long literal
prefix. This refutes a source-independent implication
from stable reciprocal tail to stable phase stress.

Now retain the exact zero origin, exact early prefix,
and every odd-prime component, with a single late
dyadic source defect. Use the OB-11 terminal lock
on the enlarged interval [B,3B-2], a dyadic
s in [0,b^-B), whose terminal phase is within b^-4
of zero. Pick m=floor(B/2), and change ONLY tap
r_m into r_m+e_m, e_m=b^m s. Then

    U'_n=U_n (n<m), U'_n=U_n+b^n s (n>=m),
    alpha'=alpha+s.

All histories still start at U'_0=0; all odd-primary
residues agree since the difference is dyadic.
The new bounded complementary tail T'_n is precisely
T_n for n>=m, and T_n+b^(n-m)e_m for n<m. With
respect to the nominal literal material action,

    S_tail(T')=w_(m-1)e_m²/2
             <=(3/2)b^(-2(B-m)).

This bound is exponentially small in B, the tail
exactly rejoins the authentic attractor before the
measured shell, and the actual phase stress on every
length-B window starting at B+j, 0<=j<B, remains
large. Indeed the backward unwrapped lock coordinate
from the terminal clock has magnitude bounded by
b^-4+C_B on the whole enlarged interval, from the
positive tail sum. All points lie within that distance
of zero, giving J>=1/6-2(b^-4+C_B) and primitive
p>=J-b^-2/6. For large B, this is greater than 1/8,
so S_raw>B/8. The exact dyadic lock construction
does not depend on computing unknown pi digits.
Odd-primary preservation is universal, with explicit
finite extraction controls in the receipt.

This adversarial family has the exact zero origin
and converges to the exact source in the soft mismatch
norm, while its late-window stress grows at least
linearly. The tap's dyadic correction violates the
hard local pole law; it is NOT an authentic BBP
trajectory. It also does not exhibit a single fixed
dyadic source with perpetual bias (the aperture-adaptive
mutation varies with B). It refutes the stronger
shortcut of deriving a shell-uniform phase reservoir
bound from rootedness, tail mismatch magnitude,
asymptotic cycle, and unchanged odd-prime network.
A hard arithmetic contact discriminator is required.
As in OB-11, precision and magnitude are distinct
costs; full causal retention records both, but
neither is automatically the required selected bound.

## OB-49 — precision stiffness: hard rational contact gap [PROVED LOCAL]

The small-action mutation in OB-48 pays a concrete arithmetic
price. If e_m is nonzero and |e_m|<b^(m-B), its reduced
denominator D(e_m) is greater than b^(B-m). Since a
difference of rationals has denominator at most the
product of their denominators and D(r_m)<=(8m)^4,

    D(r_m+e_m)>b^(B-m)/(8m)^4.

Thus log D(r_m+e_m)>(B-m)log b-4 log(8m): an extensive
precision contribution for an early clock m comparable to
B/2. This is a lower bound on the height of this nonzero
edit, not on the program length of the lock algorithm.
If the nominal orbit were itself locked and no edit
needed, the lower bound would not apply.

A more general exact finite contact gate: impose rational
tap alternatives a_n of reduced denominator <=D on clocks
1,...,M, and use nominal weights w_(n-1)>=1. For any
nonzero difference a_n-r_n the rational spacing bound is

    |a_n-r_n| >=1/[D (8M)^4].

Consequently any altered tap in the aperture costs at
least 1/[2 D²(8M)^8] in nominal residual work. A total
budget strictly below that forces every tap in that
aperture to coincide exactly with the source. For
D polynomial in M the work threshold is polynomial,
so the exponentially small early edit in OB-48 cannot
pass the joint bounded-height and small-action test.
If local height is prescribed as O(n^a), the same
statement follows by bounding it by O(M^a) on the
aperture. This is a genuine discrete contact/elastic
gap, extending the height-spacing principle of OB-10
to the rooted residual action. It authenticates
the finite source within the specified error/height
class; it says nothing about the digit statistics of
the authenticated source itself. In particular the
authentic trajectory has exactly zero mismatch and
passes the test whether or not it has persistent bias.

The next coupling may exploit the actual arithmetic
limits on hidden relations' height or precision;
one cannot charge an artificial energy cost merely
because a digit block is statistically rare.

## EHHS ledger and verdict

The Hilbert structure specifies two distinct stable
sectors and their measured norms; the Heisenberg-like
ordering defect is the exact rooted rank-one boundary
term; reciprocal transport defines the guarded
completion and its Green inverse; the Einstein-like
question is whether the actual material curvature/
metric couples that completion to the critical phase
sector without injecting an independently unbounded
reservoir. These are explicit mathematical analogues,
not a claim of physical field equations or of
quantum effects in BBP.

| ID | Status | Scope / next lamp |
|---|---|---|
| OB-40 | PROVED LOCAL | rooted finite aperture inverse limit, true tail forced by future bound |
| OB-41 | PROVED LOCAL | weighted reciprocal contraction and literal asymptotic four-halving cycle |
| OB-42 | PROVED LOCAL MODEL | material residual Hessian, Green kernel, boundary commutator |
| OB-43 | PROVED LOCAL MODEL | exact minimum boundary mismatch work, magnitude firewall |
| OB-44 | PROVED LOCAL | equal-scale phase stress, orthogonal bands, finite-aperture floor |
| OB-45 | PROVED LOCAL / conditional incompatibility | persistent bias forces extensive tower and nonnormalizable neutral mode; selected reservoir OPEN |
| OB-46 | PROVED LOCAL | authenticated rational later-clock transport with uniform approximation |
| OB-47 | PROVED LOCAL reference | exact mean, exponential tower rarity, KL transfer; zero-origin selection OPEN |
| OB-48 | PROVED LOCAL countermodel / REFUTED shortcut | stable tail and soft rooted action do not control phase stress without hard source contact |
| OB-49 | PROVED LOCAL | exponential height debt for nonzero early injection; hard finite contact threshold, no selection implication |

**Precise next dependency cut:** derive a source-conditioned
reservoir or log-Jacobian/precision transport that couples the
coercive tail geometry to the critical normalized phase
sector, with an independent sublinear stress bound at d=B
(or the weaker R1 signed gate). Its mechanism must see the
literal pole law rather than only its limit or small
magnitude errors, and survive root-anchored, odd-primary-
preserving dyadic mutations. The stable reciprocal
attractor has been derived; the phase instability
conditional on persistent bias has been derived. Authentic
occupation of the stable-renormalized phase sector is
not proved. Pi normality, R1/R0, RH, Collatz and native
physical EHHS remain OPEN.
