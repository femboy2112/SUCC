# PRINCIPIA PONTIUM PERFECTORUM
## ER=EPR moonshot: marked arithmetic erasure, exact area, inverse geometry

**Status:** a finite mathematical model with exact quantum-information and
graph theorems, native arithmetic adapters, and a decisive obstruction to
naive native realization. Not a derivation of gravitational ER=EPR. No
physical state, spacetime, black hole, or dynamical gravity claimed.

Parent: PRINCIPIA PONTIUM ENTANGLEMENTI (#1199). Read-only sister:
PRINCIPIA EXTERIORIS SOLENOIDIS (#1198), RHB/RH (#1196). The original
Riemann–Zappa (RZ) dyadic source and marked J*0 rail are preserved.
We distinguish three levels: **raw arithmetic**, **declared coherent
encoding**, and **physical geometry**. Only the first two are constructed.

### 1. Native rail and paid decks

Take O = Z[omega], omega²+omega+1=0, beta=1−omega, beta²=−3omega.
In the (1,omega) chart, the ESX chiral lift is I(B,D)=(B,B−D).
Use integral Smith coordinates (a,a+b); determinant is unchanged.
At level ell=2m or 2m+1, put q=3^m, Q=q or 3q. The finite additive
group A=O/beta^ell O is Z/q × Z/Q, d=qQ=3^ell. Indeed the odd
lattice has generators q(1,−1), q(1,2), sent to (q,0),(q,3q).
The full dual is chi_(k,l)(x,y)=exp(2πi(kx/q+ly/Q)).
The exterior descends to e(x,y)=x1*y2−x2*y1 mod q.
Its radical is {(0,kq):0≤k<Q/q}, trivial at even layers and of size
3 at odd layers. The full dual separates the radical, the exterior alone
does not. No determinant is defined on arbitrary unmarked solenoid points.

The **mandatory N rail** is the reversible length-framed Cantor address
of (source-tag, original-source-ID, absolute-clock), using the parent's
nat_address/decode_address. A mark is not a residue. Keep exact signed
coefficient lifts, Smith lifts, raw scale/conductor/quotient/remainder,
ordered pair operands, chronology and source certificates alongside all
reductions. For generated tensor configurations use a separate tag and
network ID, a natural enumeration of all free variables, and the complete
local/free payload. A label authenticates nothing by itself. Source and
artificial code registers must not be conflated.

RZ word w=(clock,D,scaled,M,Qword,R,residue):
I(D,R)=(D,D−R). For w,z the actual signed exterior is
A(w,z)=D_z R_w−D_w R_z. It equals
M(D_z scaled_w−D_w scaled_z)+D_w D_z(Qword_z−Qword_w).
The two terms must both be carried. Its binary first separation is
the original RZ determinant cut since D_w,D_z are odd. Its ternary
projection is **not** that dyadic observable. PP word chiral lift uses
B and D=C−B instead, with D−B=P−H. The ESX order seam
2 e(Z_w,Z_v)=(P_w−H_w)C_v−(P_v−H_v)C_w=C_wv−C_vw
is orientation sensitive. The chronological PP correction is retained:
2^c delta' =3 delta+K, R=2^c delta'/(3 delta),
v2(R)=recharge, v3(R)=−signed loss for live pairs. A true merge needs
raw equality, not a finite zero report. Talisman pays the ternary epoch
separately from explicit binary reads. No normalization by a nonunit
conductor is allowed on a ramified quotient.

There is an exact central-phase model on the exterior: on C[Z/q],
X|z>=|z+1>, Z|z>=zeta^z|z>, zeta=exp(2πi/q).
W(x,y)=zeta^(−xy) X^x Z^(−2y). Direct multiplication gives
W(a)W(b)=zeta^e(a,b) W(a+b). This realizes the ESX cocycle at the paid
conductor (including its radical failure), not the entire full-deck dual
or a dynamical law. For q=1 the representation is trivial.

### 2. Exact finite erasure code (PF-1)

Let A be any finite odd-order abelian group, d=|A|. Define the declared
isometry V by
```
V |s> = (1/sqrt(d)) sum_t exp(i theta(s,t)) |t, t+s, t+2s>
|T> = (1/d) sum_{s,t} exp(i theta(s,t)) |s,t,t+s,t+2s>.
```
The first port of T is a purifying reference. The remaining slopes are
0,1,2. A declared ESX exterior phase is theta=2π c e(t,s)/q, c
an explicitly supplied signed integer; any function theta also works
for perfectness. The phase is a preparation rule, not inferred from
collisions. All two-port projections of (s,t,t+s,t+2s) are bijections
by invertibility of every difference in {±1,±2}. Complementary
projection injectivity kills all off-diagonal elements in every two-port
reduction, which is exactly I/d². Thus T is a four-leg perfect tensor,
and V is a ((2,3)) threshold quantum erasure code. This is the standard
finite quantum secret-sharing construction, here equipped with native
Eisenstein coordinates and full signed marks; not a discovery of
quantum secret sharing.

Given two surviving shares i,j in slopes 0,1,2, invert s=(u_j−u_i)/(j−i),
t=u_i−i*s. Let k be the erased slope and z=t+k*s. The map
(u_i,u_j) -> (s,z) is a bijection. Multiply by exp(−i theta(s,t)) in
the recovered basis. For arbitrary input |psi>, including an external
reference, the decoded state factors as |psi> times a maximally
entangled d-dimensional pair between z and the erased share; hence
full coherence is recovered. A sole share is independent of the input.
For theta=0, logical shift by delta acts on the survivor pair by
((i−k)delta,(j−k)delta) and a logical character chi acts by the characters
(−chi/(j−i),chi/(j−i)). For a declared phased tensor conjugate through
the decoder. No unknown quantum state is copied onto the source ledger.
Keeping a classical record of an *unknown superposed secret* would
change the state and invalidate the purity assumption.

Negative controls:
- The classical dephased uniform mixture has all the same computational
  two-port populations but the decoded reference/logical Bell-projector
  overlap is 1/d instead of 1. A complementary coherent measurement
  discriminates the two. Entropy of a mixed state's subsystem is not
  automatically entanglement entropy.
- The integer-slope construction is invalid on even decks: among three
  integer slopes two have equal parity. In Z/4, ports t and t+2s have
  only 8 of 16 joint values. Alternative finite-field codes would not
  be the original cyclic dyadic filtration, and no such identification
  is made here.

### 3. Zappa as quantum-code defect, with a native no-go (PF-2, PF-3)

Let p_t be a **declared pad population**, admitting a pure encoding
with amplitudes sqrt(p_t) and the same known phase; reference uniform.
The two-port marginals are diagonal with eigenvalues p_t/d, each
repeated d times. On a finite group A, for N_t occurrences and L=sum N_t,
the complete ordered collision charge
```
C = d sum p_t² = (d/L²) sum_{a,b} 1[t_a=t_b]
```
is exactly the RZ-type normalized collision charge, with the diagonal
and both orientations included. It is not a signed long-pair spectrum
by itself. A separate chronology exclusion must be paid exactly as in
Pontium/RZ; no subtraction is hidden in the probability measure.
For the two unit-slope shares the reduced reference/share state has
marginals uniform; its chi-square departure from product is C−1,
Rényi-2 relative entropy log C, trace distance TV(p,uniform), and
mutual information log d−H(p). The slope-zero share already has no
reference leakage for every p. Every half-cut has rank d*|supp p|,
purity sum(p²)/d, and Rényi-2 deficit log C from the perfect tensor.

After erasing a unit-slope share, the same explicit decoder yields
conditional environmental vectors sum_z sqrt(p_(z−ks))|z,z>.
For a uniform entangled reference, the canonical decoded Bell
overlap is F_e=(sum sqrt p)^2/d; for slope zero F_e=1.
Holder gives (sum sqrt p)^2 sum p² ≥ 1; Cauchy gives the upper bound.
Consequently 1/C ≤ F_e ≤ |supp p|/d. This bounds **this decoder**
and its declared coherent pad, not every possible recovery algorithm.
Exact perfect recovery of arbitrary unknown inputs for a unit-slope
erasure requires the erased system's density matrix be independent
of s, hence p uniform. This is stronger than the RZ-R subpower
harmonic charge condition. Rank-full biased example p=(4,1,1)/6
has charge 3/2 and nonzero leakage 1/3 despite perfect half-cut rank.

**Native conductor obstruction (unconditional for the declared chart).**
For any fixed q=3^m>1, the original conductor tower D_n increases by
divisibility, and the existing odd_cofinal(q) gives a clock n0 with
q dividing D_n0 through the unique (8n+5) denominator lane.
Therefore every raw I(D_n,R_n) at n≥n0 has Smith coordinate x=0
mod q independently of the remainder. The pad lies in {0}×Z/Q,
so its support ≤Q, C≥q and canonical unit-slope recovery F_e≤1/q,
and **every exterior determinant vanishes modulo q**, despite the
unwrapped signed determinant and dyadic cut remaining meaningful.
Further, for any two basis secrets differing in the first coordinate,
the erased unit-slope share has disjoint support (first coordinate
reveals the secret coordinate). Perfect protection of the native
full-deck logical group is impossible for this encoding, not just
low fidelity for our chosen decoder. The q=1 level is degenerate.
The obstruction holds at each fixed layer eventually; no uniform
statement about growing diagonal layers is asserted.

This is a genuine source-native obstruction, not a fitted statistic.
The deterministic test windows confirm it. The full raw conductor
cannot simply be divided out in the 3-adic quotient. One must pay an
additional primitive chart/conditional lift with original conductor
height and winding, a lawful independent pad source, or a smaller
logical group whose erased reference leakage is demonstrably absent.
No random pad drawn from the integers is assumed. The mathematical
uniform code is available but its native spontaneous realization is
open and the most naive candidate is refuted. Keeping the natural rail
is essential to tell annihilation from actual merger.

### 4. Arithmetic area law for every finite tree (PF-4)

Build a finite tree of four-leg perfect tensors with any common finite
odd-order deck A, possibly different declared local phases. Each edge
contracts two legs with the normalized Bell bra
d^(−1/2) sum_u <u,u|. Unused ports are labeled boundary leaves. A tree
of n tensors has 2n+2 boundary leaves, d^(n+1) equally weighted
support rows, and squared postselection norm d^(−2(n−1)).
Root the tree: two free variables at root and one at each attached
tensor. A boundary row uniquely recovers these variables by pruning
leaves of the tree: a leaf tensor has three boundary legs, any two
recover its internal leg and local inputs. Repeat. At any attachment,
an individual leg of the new tensor is maximally mixed, so Bell
contraction scales squared norm by d^(−2). Phases do not affect
support size or nonzero norm. Normalized state is a coherent sum with
equal magnitudes and declared total phase.

Let R be any boundary subset; k(R) is the *minimum* number of edges
(including boundary edges) separating R from its complement, counting
unit bonds. Then for the normalized pure boundary state
```
rho_R has exactly d^k nonzero eigenvalues, all d^(−k);
S_alpha(R) = k(R) log d   (all Renyi orders, including 0,1,infinity).
```
Proof of the lower bound/saturation, not merely the usual Schmidt
upper bound: choose a minimum cut assigning each tensor vertex one of
the two sides and fixing boundary vertices. Let c_v be the number of
cut edges incident to tensor vertex v. Flipping only v would lower
the cut if c_v>2, hence c_v≤2. On each side orient the same-side
internal tensor edges toward their heads so each vertex has at most
2−c_v such heads. For any subset S of same-side vertices flipping
S shows c(S) ≤ 4|S|−2|E(S)|−c(S), where E(S) are internal edges
with both ends in S. Equivalently |E(S)|≤sum_(v in S)(2−c_v).
For an arbitrary subset of edges use its endpoints S; Hall's
capacitated matching condition holds. Assign each edge to a head
slot; the oriented forest is acyclic. Treat cut legs as inputs.
Every tensor is now a map from at most two inputs to its other
outputs, proportional to an isometry by perfectness. Compose in
topological order; cut boundary legs on the opposite side are
identity maps. Thus each side is proportional to an isometry
from exactly its k bond endpoints onto its boundary legs. Normalize;
the state is local-isometric to k Bell pairs. This also proves the
area law for arbitrary local perfect tensors on these trees, not just
the phase-decorated affine support. No cycles assumed; orientation
may fail to be acyclic on graphs with loops.

Taking all entropy orders is deliberate: a rank-only area law could
mask nonflat spectra. The reference instrument uses independent
enumeration of the uniform linear subgroup support rank
|pi_R L| |pi_notR L| / |L| at phase zero; an exact cyclotomic polynomial
calculation for 3-power phases gives purity. For a pure state of rank
≤d^k, purity d^(−k) certifies rank equality and flat spectrum.
Bell contraction is postselected, success norm explicitly priced;
the code never supplies superluminal signaling or a traversable
wormhole.

### 5. Inverse geometry, not merely an assigned area (PF-5)

Within this specified class the entire boundary entropy function
actually reconstructs the **leaf-labeled tree topology**. For a
nonempty proper subset R, k(R)=1 iff R is one side of a split made
by removing exactly one edge (connected tree); the converse is
immediate. Mark a particular boundary leaf b*. Orient each unit-cut
split to the side not containing b*. These complete sets form a
laminar family, including all remaining singleton leaves and the
full complement of b*. Each non-singleton clade is an internal
vertex of the rooted four-valent tree, with exactly three children.
Parent of each proper clade is the minimal strict superset.
Attach b* to the largest clade's vertex. Thus the split data
determine the labeled tree uniquely up to internal renaming.
Missing, nonlaminar or non-four-valent split tapes are rejected.
Completeness is part of the measured input. Internal port order,
local phases, geometric length scales, embeddings and dynamics are
not determined. Outside this tree class many networks can realize
the same spectra. A scalar RZ lag spectrum or a few pairwise
entropies are not the requisite complete boundary entropy function;
the #1199 spectral alias already refutes such a shortcut.

The moonshot has now crossed from geometry chosen from Schmidt
ranks to an exact **conditional inverse theorem**: complete entropic
boundary observations reconstruct arithmetic bridge topology when the
explicit perfect-network hypotheses are paid.

### 6. Research continuation: PRINCIPIA HORIZONTUM RECONSTRUCTIONIS

1. Native pad repair: construct a transport of marked primitive
   (3-adic and dyadic) conductors that avoids PF-3, prove descent
   and injectivity on the paid fiber. An auxiliary uniform pad is
   legitimate as a model but may not count as source realization.
2. Dynamics: a completely marked, globally coherent J*0 time
   update must preserve the correct logical algebras through Gamma,
   Ping-Pong and paid Talisman refinements. Prove an actual quantum
   channel or isometry between time slices, retaining secondary
   carry. Retain distinct boundary/exterior/system roles.
3. Derive local entropic flux and a recovery budget for a fixed
   source. Source-specific RHB-R recharge remains open: the recorded
   R=4,5,8 silent prefixes have the same paid finite aperture and
   different recharge. Uniform synthetic code fidelity is no bound
   on raw fixed-source arithmetic. Require independent coercivity.
4. Extend area equality to explicitly oriented cyclic networks,
   then test for nontrivial emergent distances with held-out topology.
   Do not import gravity through naming. A horizon dynamics, thermal
   state/KMS or Hawking-like radiation law, gravitational area scale,
   Lorentzian causal geometry and an actual ER=EPR dictionary require
   additional independently derived structure.

### Literature / scope

- Cleve, Gottesman, Lo, *How to Share a Quantum Secret*
  (1999), https://arxiv.org/abs/quant-ph/9901025 — established
  threshold code; our group/deck/source application is not a priority
  claim on the standard construction.
- Pastawski, Yoshida, Harlow, Preskill, *Holographic quantum
  error-correcting codes: Toy models for the bulk/boundary
  correspondence* (2015), https://arxiv.org/abs/1503.06237 —
  perfect tensors and holographic model context; this packet supplies
  a direct forest-orientation proof and source-specific obstruction.
- Maldacena, Susskind, *Cool horizons for entangled black holes*
  (2013), https://arxiv.org/abs/1306.0533 — ER=EPR proposal,
  not a theorem about our arithmetic.

See CLAIMS.md, VALIDATION.md, SOURCE_BLOBS.txt and exact replay receipts.
