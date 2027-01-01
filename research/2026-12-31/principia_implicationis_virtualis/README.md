# PRINCIPIA IMPLICATIONIS VIRTUALIS (IV)
## Commutator coupling, pivot support rigidity and native marked order currents

2026-12-31. Additive sequel to TERMINORUM VIRTUALIUM #1227.
**Scope:** exact finite fixed-support arithmetic and marked RZ. The
interaction is between declared lossy completion operators, not a
measurement of quantum entanglement, physical holonomy, or a new
independent source. OT-08, RO-R and pi normality remain open.

### 1. Native virtual complements and orientation (IV-01)

Use TV's four-pole basis s=(0,3,4,5), authentic a=(4,-2,-1,-1),
force r_z(n)=sum_i z_i/(8n-7+s_i), moment map
$$
B_qz=(\sum_i z_i s_i^j)_{0\le j<q},\quad 0\le q\le4.
$$
The same algebra works on d distinct fixed rational offsets with
positive force evaluation denominators; all probes specialize to
the four authentic BBP slots. A chart A chooses hidden set H_A,
q distinct pivot slots T_A subset H_A, free set F_A=H_A\\T_A.
The visible coordinates stay unchanged, the free coordinates are
set to zero in the report, and the pivots absorb the moment
difference of the discarded coordinates. Define on rational
coefficient space
$$
K_A e_j=
\begin{cases}
e_j-\sum_{t\in T_A}\ell_t^A(s_j)e_t,& j\in F_A,\\
0,& j\notin F_A ,
\end{cases}
\quad
\ell_t^A(u)=\prod_{p\in T_A,p\ne t}\frac{u-s_p}{s_t-s_p},
\quad P_A=I-K_A.
$$
The empty pivot family q=0 simply erases free coordinates.
Lagrange evaluation of monomials degree<q proves B_q K_A=0.
The free coordinates of each K column equal the corresponding
unit coordinate, so K_A and P_A are idempotent, P_A K_A=K_A P_A=0.
Their kernel/image relation is
$$
\ker P_A=\operatorname{im}K_A
=\{z:\operatorname{supp}z\subseteq H_A,\ B_qz=0\}.
$$
Equality follows because the free coordinates determine the pivot
coefficients by an invertible Vandermonde matrix. The dimension
is |H_A|-q. The linear operator P_A preserves B_q on every input.
On the authentic a it is precisely the TV section using these pivots,
not an actual change of the source. The code independently verifies
every Lagrange column by TV's exact elimination (set free coordinates
to zero and solve on pivots).

**Orientation:** AB means A after B. Write P=P_A,Q=P_B,K=I-P,L=I-Q,
and C=[P,Q]=PQ-QP. Direct expansion gives
$$
\boxed{C=[K,L]=KL-LK.}
$$
Both terms are typed ordered interactions on the same original
coefficient vector, and neither must be the transpose of the other.
A nonzero C says order matters; it does not imply mutual information,
symmetric exchange, or that both mixed terms are nonzero.

On the authentic a the two reports are P Q a and Q P a. Preserve
their dropped coefficients:
$$
a=PQa+KQa+La=QPa+LPa+Ka .
$$
Their order difference equals the difference of accumulated carry
in reverse orientation:
$$
Ca=(Ka+LPa)-(La+KQa).
$$
Thus complete retention of the two journals restores **the same a**.
The order commutator is an observable of a lossy composition, not
a generated degree of freedom in the fixed source.

### 2. Pivot support and sharp rank theorem (IV-02)

This is stronger than the hidden-union support bound. Put
T=T_A union T_B. Outside T the i-th row of K_A is precisely
1_{i in F_A} e_i^T; likewise for L. Hence outside T the i-th row
of KL and LK is identical: 1_{i in F_A intersection F_B} e_i^T.
Their difference vanishes. Both products already land in ker B_q.
Therefore
$$
\boxed{\operatorname{im}C\subseteq
\{z:\operatorname{supp}z\subseteq T,\ B_qz=0\},\qquad
\operatorname{rank}C\le |T|-q=q-|T_A\cap T_B|.}
$$
The expression includes q=0, when C=0. Equal pivot sets imply
commutation irrespective of the two free/hidden sets.

**Sharpness for any fixed pivot overlap.** Choose both hidden sets
equal to any H containing T. Then ker P=ker Q=N_H. Both maps
are retractions with this kernel, so PQ=P, QP=Q and C=P-Q.
On the H-coordinate space, the P and Q outputs are the two
right-inverse placements of B_q|H on their respective pivot sets.
The difference of right inverses is zero precisely on the moment
columns spanned by their common pivot set: if the outputs coincide,
the common coefficient vector is supported on the intersection;
conversely those shared columns have identical lifts. Distinct
Vandermonde columns are independent. Since B_q|H is onto,
rank(P-Q)=q-|T_A intersection T_B|. The upper bound is attained,
including its zero case. This is an operator rank theorem, not a
guarantee that every specific source a activates the rank.

For q=1, all nonzero commutator outputs are multiples of a single
two-pivot difference e_r-e_p. In particular every such nonzero
difference has zero moment 0 and nonzero moment 1. No second
independent output can occur. For q=2 the native rank is at most 2,
q=3 at most 1 because T has size<=4, q=4 exactly zero.

A second exact operator algebra: D=P-Q, S=P+Q-I. Then DS=C,
SD=-C, S^2=I-D^2 and
$$
C^2=D^4-D^2,\qquad [P,C^2]=[Q,C^2]=0 .
$$
The last identity also follows from C off-diagonal in either
projection's image/kernel splitting. Also tr(C)=0 by cyclic trace.
Whenever rank(C)<=1, C^2=0: a nonzero rank-one C=u v^T has
C^2=(v^T u)C=tr(C)C. Thus all single-boundary interactions are
square-zero on the coefficient carrier, as are all rank-at-most-one
shared-pivot cases. This does not say iterating P or Q is equivalent
to iterating C. The identity is not a positive energy
identity; the maps are generally oblique. Relative to P,
$$
PC=P Q K,\qquad QC=-Q P L.
$$
These give signed readouts of the directional effects. For a fixed
a the two mixed coefficients KLa and LKa need not both be nonzero,
nor do two nonzero terms imply a nonzero difference.

### 3. The jointly hidden output paradox and contact (IV-03/04)

Let Jx=(Px,Qx) denote the actual joint **full rational** reports
on the same input x. Its kernel N is
$$
N=\ker P\cap\ker Q
=\{z:\operatorname{supp}z\subseteq H_A\cap H_B,\ B_qz=0\},\quad
\dim N=\max(0,|H_A\cap H_B|-q).
$$
Every nonempty word in P and Q annihilates N. Every word in K,L
acts as the identity on N; every commutator of such words
annihilates N. Therefore C cannot create knowledge of an arbitrary
jointly hidden **input**. Indeed
$$
Cx=P(Qx)-Q(Px)
$$
is uniquely determined by the joint reports and known operations.
It factors through the joint-image quotient. This is a direct
finite instance of the operational Yoneda/kernel-pair descent
criterion from ASC AO-1. It requires full unwrapped reports,
not marginal, wrapped, rounded or estimated ones. Future words
using only the same menu cannot distinguish input fibers.

But Cx itself can lie in N, even when Cx is nonzero. The **output**
can be jointly invisible if tested again by P,Q. These are distinct
questions: one can compute a difference from two exact reports yet
be unable to discriminate it using the same two projections on that
difference. If im C subset N, then C^2=0, although C may be nonzero.
Same hidden set with different pivots realizes precisely such an
operator by the preceding sharpness proof.

Let E=im C intersect N. Then from TV-02 and IV-02,
$$
\dim E\le \max(0, |Z|-q),\qquad
Z=(T_A\cup T_B)\cap H_A\cap H_B .
$$
This is a stronger output bound than |H_A intersection H_B|-q.
For the **fixed boundary fiber** x in a+V, V=ker B_q, possible
commutator variations lie in C(V), not necessarily full im C.
After secondary observations J(Cx), remaining output ambiguity
is E_b=C(V) intersect N, an affine fiber of dimension d_b=dim E_b.
The baseline affine offset Ca need not lie in C(V). In particular
if d_b=0, no additional information is needed on that fiber even
when the actual Ca itself is invisible under J. No source reset.

By TV-02 any bank of max(0,|Z|-q) distinct unwrapped force contacts
on the output separates N restricted to Z and hence E_b. Choose a
basis for E_b; the contact matrix on this finite bank has rank d_b.
Greedily retain independent rows: exactly d_b contacts suffice,
and fewer arbitrary scalar linear contacts cannot identify E_b.
The full basis construction and the null vector for the proper
prefix of chosen contacts (with its preimage in V) are archived.
These are chronological contact **functionals on the derived
candidate output**, computable from a paid exact report when
available; they are not a claim of additional unknown BBP positions
or an externally available instrument. If the full initial Jx is
already available, Cx is calculable without any of these probes.
If only secondary reports are accessible, the rank is the
remaining discriminator. Availability from the actual source
must be justified separately. Treat fixed affine offset and
variation separately in the census.

Explicit calibrations in the original four-pole carrier:
- A hidden (0,1) pivot 0, B hidden (1,2) pivot 1:
  Ca=(-1,1,0,0) in AB-minus-BA orientation (lag previous
  narrative used BA-minus-AB). One directional mixed interaction
  is zero, the other is nonzero. It passes moment neutrality,
  but is visible to secondary reports.
- A and B both hide (2,3), with pivots 2 and 3 respectively:
  Ca=(0,0,-2,2), invisible to both secondary reports. C^2=0.
  The common kernel consists of multiples of (0,0,1,-1).
  A single exact positive force contact resolves this direction.
  Both routes restore the same a after adding their own carries.
- Both hide all four with q=3, pivots (0,1,2) and (0,1,3):
  nonzero jointly hidden Ca but C(V)=0. It is a known affine
  boundary effect, not an extra unidentified dimension.

### 4. Native spectral contact rigidity and critical horizon (IV-05)

For any nonzero output z=Cx, its support lies in T, with q zero
moments. On that support its rational force is a numerator of
degree <=|T|-q-1 divided by the distinct prescribed denominators
(TV-02). Thus it can vanish at **at most |T|-q-1 distinct positive
force clocks**. Consequently |T|-q distinct marked force contacts
separate every nonzero commutator in the declared image. When q=1
and T has two slots, a single positive contact always detects it.
This exact statement does not transfer to wrapped phases or
modulo-word equality.

The first nonzero moment j of z satisfies q<=j<=|T|-1.
Apply TV-05 to the fixed rational z: force order n^(-j-1)
and, for nonzero integer mode k in the TV domain and comparable
large chronological shell B, the signed unwrapped relative
Gamma echo at least/at most constant multiples of |m-n|/B
when H is the least positive integer with |k|16^H>=B^(j+1):
$$
H_{\rm crit}(z)\simeq\log_{16}(B^{j+1}/|k|).
$$
All constants depend on fixed z, C_shell and mode domain as in TV.
There is no general no-wrap claim. For fixed q=1 nonzero outputs
have j=1, so neutrality commutator horizon is B^2/|k|. When q=2
and pivot union has four slots, j may be 2 or 3. In fact for A
hidden (0,1,2), pivots (0,2), B hidden (1,2,3), pivots (1,3),
the authentic output is (-1/8,5/4,-15/8,3/4), whose first
three moments vanish, fourth is nonzero. It is a genuine
B^4/|k| unwrapped critical amplification after only two imposed
moment constraints. This is an accidental additional moment
cancellation in this source/operator combination, not a generic
rank-2 guarantee. It is recorded with all original coefficients.
The fixed unknown tail of pi is not modeled by this finite residual.

### 5. J*0, Gamma and exact ordered carry pushforward (IV-06)

Let U_n(x) be the original-zero Gamma of the marked BBP rail,
with force r_x and radix 16. For any fixed rational vector x,
TV's J*0 finite rail evaluation and inverse Gamma are linear.
In particular U_n(Ca)=U_n(KLa)-U_n(LKa)=U_n(PQa)-U_n(QPa).
The local displacement G_{n,H} and the whole prefix both obey
this identity; code preserves per-clock per-pole product
journals and the full original tower, not reset trajectories.
A and B act on coefficient slots, not on changing time-local
operators; no commutation with a time-dependent frame is assumed.

At declared native aperture M=16^m let s_n=U_n(QPa),
d_n=U_n(Ca), t_n=U_n(PQa)=s_n+d_n. For any signed component
use floor, not truncation. Exact integer order seam:
$$
w^{AB}_n-w^{BA}_n=w^C_n+\eta_n,\quad
w^X_n=\lfloor M U_n(Xa)\rfloor,\quad
\eta_n=\lfloor\{Ms_n\}+\{Md_n\}\rfloor\in\{0,1\}.
$$
Here X=C means its already-signed coefficient image. Thus at
actual common pair marks n,m,
$$
\Delta w^{AB}-\Delta w^{BA}=\Delta w^C+\Delta\eta.
$$
Binned character phase is multiplicative under this law,
including the seam. Its primitive dyadic sum is not a linear
operator on coefficient differences. Likewise route restoration
pays the floor of the sum of the three fractional remainders of
(route,drop2,drop1), in {0,1,2}. Both restored words exactly
equal raw_word from the verified original-zero conductor tower.

### 6. Native Riemann-Zappa order current (IV-07)

Use the original marked RZ pair domain and low-bit filtration at
depth j<=4m. Each route has the same clock/lag/cell marks. For
each route X and pair set I_j^X=1_{2^j divides Delta w^X},
I_0=1. Define shell S_j^X=2^j I_j^X-2^(j-1) I_(j-1)^X.
This is RD's exact primitive dyadic character sum. The native
frame_current gives D_j^{BA->AB}=I_j^{AB}-I_j^{BA}; therefore
$$
S_j^{AB}-S_j^{BA}=
2^jD_j^{BA\to AB}-2^{j-1}D_{j-1}^{BA\to AB}.
$$
The RZ shell order current is the difference of the signed
two-step stage currents along source->B->AB and source->A->BA.
This is an exact finite square-comparison identity, not the
commutator of two arbitrary nonlinear RZ maps. Preserve each
edge, cut, lag and full ordered winding. After restoration the
closed endpoint signed change telescopes, while path variation
can persist. The same identity holds under the native 2/(N L)
normalization and finite signed lag weighting on the same marks.
Absolute variation is retained separately, with no assumption
that order-current shell difference detects every nonzero exact C.
Equal equality partitions can hide different words or gaps.
A finite control exhibits zero shell order current despite
different unwrapped integer gaps. Thus RZ current provides
a discriminating *observable*, not a faithful map on commutators.

A CUCC sheet couples BA residue and (full signed C quotient, eta)
at each actual clock to reconstruct AB residue. These are derived
chart reports sharing one authenticated source, not independently
realized alternate trajectories, nor a Cartesian product of
marginals. The output cannot be inferred by arbitrary marginal
mixing.

### 7. Remaining frontier

We now have exact complement-coupling algebra, sharp pivot rank and
source-native chronological discrimination bounds, including a
genuine "jointly invisible output" of a computed interaction.
This is finite operational information coupling; there is no
physical or quantum entanglement inference. A static jointly hidden
input stays hidden under the menu-generated operations. Enlarging
contact or changing the menu can separate the remaining fiber,
but availability of such independent source contacts is a separate
requirement. The actual BBP infinite continuation tail can cancel
raw echo (RD-07). Neither a local commutator nor its RZ current
controls the selected infinite numerator bank without further
estimates. OT-08 and RD-10 stay Dark; the next lamp is a native
bound on compensation lifetime of actual selected phases, not
counting counterfactual observer compositions as source innovations.
