# PRINCIPIA NEXUS VACUI
## Native multiscale causal entanglement, carry holonomy and finite information geometry

Research-only child of [CURVATURAE ARITHMETICAE #1052](https://github.com/femboy2112/SUCC/pull/1052),
exact remote parent 44106b34a526a6c0e4792221e7c3d0a76af1e9a4,
tree 7a4bf8a3aee097fea749ef5facc01b30f42fcd99.
Author's hypothesis: vacuum connectivity manifests reversible
causal transport on simultaneous scales and in both orientations.
We prove finite arithmetic quantum-lift theorems, conditional
inter-prime entanglement, a section-invariant obstruction to
flattening the nested carry, and a finite derived geometry.
**Not** an ER=EPR proof, a physical vacuum identification,
a Lorentzian continuum, an Einstein equation, a Bell experiment,
or a π normality theorem. No imported source modified.

## 0. Provenance and typed contract

Authentic: AP #1034 exact literal BBP signed four lanes, cut,
plateaus, Ω_j=W_j+γ_j, f_j≥0, signed w_j,
Ω_(j+1)=bΩ_j-f_j, W_(j+1)=bW_j+w_j, γ_(j+1)=bγ_j-f_j-w_j,
b=16 and fixed K≥1, m=b^K−1. The raw zero-origin history
is inherited; no artificial seed substitution. CV #1038,
DLG #1041, RTP #1047, HA #1049 and AC #1052 are preserved.
See [AC](../../2026-12-24/principia_curvaturae_arithmeticae/MANUSCRIPT.md)
and [HA](../../2026-12-24/principia_holonomiae_arithmeticae/MANUSCRIPT.md).
The DLG fresh packet and HA common old bank are actual
native rational primaries, not independently sampled clocks.

Critical prior SUCC work, not new priority claims:
[Arithmetic ER=EPR foundations A1–A5](../../2026-10-22/ARITHMETIC_ER_EPR_FOUNDATIONS.md)
already constructs faithful type-I Gibbs purification at β>1,
explicit modular observables, prime factorization and the
absence of cross-prime connectivity in the free prime product.
[Prime Bridge PBR-11–19](../../../docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md)
already distinguishes real lattice/BT metric data, coherent
residue lifts, partial trace, recovery and geometric obstructions.
[QG-01–03](../../2026-11-13/ym_quantum_graph_duality/CLAIMS.md)
already distinguishes internal gauge subdivision from new
independent cycles and entanglement in an extended-link chart.
[CJ-07](../../2026-12-09/principia_coniunctionis/QUANTUM.md)
has exact additive-solenoid Koopman unitarity and the
continuous native affine-clock obstruction. [NG](../../2026-12-23/principia_nexus_geometrici/NEXUS.md)
derived a local classical comparison and quantum readout,
not their physical identification. [EHHS frontier](../../../docs/EHHS_PONTIS_FRONTIER.md)
continues to require a calibrated source/local-field intertwiner.
No conflation of these different arithmetic and physical Hilbert spaces.

Classical mathematical ingredients: finite Choi–Jamiołkowski
state/operator correspondence, Schmidt decomposition,
finite FFT/CRT, elementary affine group cocycles, entropy
identities, connection Laplacian and Feynman–Kitaev-style
history-state Hamiltonian. Derivations below are self-contained
where used. No assertion of priority for these general tools.
Physical motivation: [Maldacena–Susskind, 2013](https://arxiv.org/abs/1306.0533)
proposes ER=EPR; [Van Raamsdonk, 2010](https://arxiv.org/abs/1005.3035)
relates connectivity and entanglement in gravity duals;
[Ryu–Takayanagi, 2006](https://arxiv.org/abs/hep-th/0603001)
relates entropy and minimal area in the stated AdS/CFT context.
None identifies these arithmetic state registers with local
spacetime algebras or proves a universal geometric formula here.

Model choices, explicit: computational-basis Hilbert spaces of
finite deck labels; chosen coherent preparation; specified
factorization and source reference; a declared history clock;
uniform finite counting unless otherwise specified; logarithms
natural (divide by log 2 for bits). These are mathematical
constructions, not physical experimental premises. A classical
record of a source is not a coherent quantum state. Distinct
pre/post clock slots are not assumed to be spacelike subsystems.
All unknown history is a retained reference/boundary or an
unproved completion, never presumed to be a quantum amplitude.

## NV-01 — Native deck isometries, Choi gluing and no-signalling

For odd q≥1, at a *fixed* fractional base γ_j the integer
deck update T_(q,j)(d)=bd+w_j mod q is a permutation.
On H_q=C^q let U_(q,j)|d>=|T_(q,j)(d)>.
This is a unitary representation of the actual edge, not
of arbitrary changes of γ_j. Its inverse needs the actual
signed w_j and b^-1 mod q. The raw cleared-coordinate
version, used later, replaces w_j by −D f_j. Keep these typed.
For any isometry U:H_in→H_out, d=dim H_in finite,

    |U>=(1/sqrt(d)) Σ_x |x> ⊗ U|x>,
    rho_in=I/d, rho_out=UU*/d.

This follows by partial trace; equal positive Schmidt weights
1/d. For U,V square unitaries of size d, contraction of
|U>_(AB)|V>_(CD) with <Φ|_(BC), Φ=d^-1/2 Σ|x,x>,
gives d^-1 |VU>_(AD), success probability d^-2 under
normalized postselection, not deterministic transmission.
Swapping input/output and complex conjugating gives |U*>.
The identity (U⊗bar U)|Φ>=|Φ> follows from matrix unitarity.
This is a two-slot invariant, not a physical advanced signal.
For any local trace-preserving channel on either slot the
other marginal is unchanged, by cyclic partial trace and
Σ K_a* K_a=I. Conditional preparation needs the measurement
outcome and its probability.

On dyadic deck q=2^a the base map b d+w mod q is generally
not one-to-one. Keep the expanded endpoint q'=16q:
d↦b d+w mod q' is injective (difference divisible by q'
iff d difference divisible by q). Its image is the coset
of w mod b; inverse subtracts the signed w and divides
by b, modulo q. It defines an isometry, not a q'-dimensional
unitary; Choi rank q, with outgoing projection of rank q in dimension q'.
CRT joins this to any odd deck, keeping base and higher
binary branch. Unknown initial high deck is not reconstructed
from a reduced endpoint; no deleting the isometry complement.

For coprime odd q,r, CRT basis sewing makes U_(qr,j) the
tensor product U_q⊗U_r and the corresponding Choi state
a product of two prime-pair states (up to leg permutation).
There is entanglement input↔output, but zero entanglement
between complete coprime prime-pair systems. The same fixed
signed w_j in two gates is not itself quantum coupling.
Need a new joint coherent degree of freedom or nested carry.

## NV-02 — Nested prime-power carry is a controlled quantum gate

Let q,m positive odd integers, b coprime to qm; use the
real digit section x=d+qk, 0≤d<q, 0≤k<m. No assumption
of q,m coprime. Native signed w fixed at an edge.
Euclidean division (including negative w) gives

    d'=(bd+w) mod q,
    c(d)=floor((bd+w)/q) mod m,
    k'=bk+c(d) mod m.                          (NV-1)

Thus U_(qm) is NOT generally U_q⊗U_m in this nested
digit split. The fine unitary V_c|k>=|bk+c mod m> is
controlled by the coarse input d. Its Choi vector v_c has
< v_c,v_c' >=δ_(c,c'): distinct translations have no
matching permutations. Reorder Choi legs to form
coarse pair (d,d') and fine pair (k,k'):

    |U_(qm)> = q^-1/2 Σ_d |d,d'> ⊗ |V_(c(d))>.

With n_c=# {d:c(d)=c}, group by orthogonal c. This is
an exact Schmidt decomposition, eigenvalues n_c/q on
the support, zeros otherwise. Entropy is the Shannon
entropy of carry residues; purity Σ n_c²/q² is exact.
This is not simply the input↔output entanglement log(qm);
it is a different bipartition. Entanglement across nested
scales iff c is nonconstant. Given q≥b and m≥2, consecutive
floors differ by 0 or 1 (q≥b) and the total range is at
least b−1; hence nonconstant modulo m. Number of possible
floor values is at most b+1, so S≤log min(m,b+1).
If q<m or q<b, the unconditional lower bound need not hold;
use the actual histogram. The same formula works q or m
even only when b coprime, excluded here.

At fixed signed w, q→∞, fixed odd m, the empirical floor
law of c(d) tends to the residue histogram of 0,...,b−1
mod m: the mesh d/q and shift w/q give b intervals of
length 1/b, with O_b((1+|w|)/q) error in total variation
for sufficiently large q (endpoint displacements plus
at most two point-rounding errors per interval).
For m>b this limiting entropy is log b, four bits at b=16.
It is a section-dependent upper and limit in a specified
digit chart, not a physical area law.

Trace out fine pair: off-diagonal |d,d'><e,e'| survives
iff c(d)=c(e). It gives the pure coarse Choi state iff
carry constant. Fidelity with |U_q> is Σ n_c²/q².
Trace is not a lossless coherent refinement. A controlled
inverse translation on the fine output by c(d) would
restore the product, but uses the coarse reference and
is nonlocal with respect to the declared split. It changes
the comparison embedding, not an allowed local-unitary
proof of absent entanglement.

## NV-03 — Section obstruction from lifted arithmetic monodromy

Change digit representatives to s(d)=d+q u(d), u(d)∈Z/m.
The new fine coordinate has carry cocycle

    c_u(d)=c(d)+b u(d)-u(T_q d) mod m.

A constant carry C, equivalently a factorizing Choi in this
class of sections, exists iff for every base cycle
d_0,...,d_(L−1), define

    A=Σ_(i=0)^(L−1) b^(L−1−i)c(d_i),
    G=Σ_(i=0)^(L−1) b^i,
    gcd(1-b^L,m) divides A-G C.                (NV-2)

Proof: recurrence u(d_(i+1))=b u(d_i)+c(d_i)-C
closes iff (1-b^L)u(d_0)=A-G C mod m, a single linear
congruence. Different cycles independently solve once
the same C is chosen. This is a complete finite criterion,
not a necessary-only test. Coprime q,m give a flattening
section: choose s(d)≡0 mod m, possible by CRT; then
c_u(d)≡w/q mod m independent of d. This reconciles NV-01.

Rigidity theorem: let p>5 be prime, q=p^a, a≥1,
m=p. Assume ord_(p^(a+1))(b)=p ord_(p^a)(b),
with b=16. For **every** integer w, no such section
has constant carry. Proof: p∤b−1, so the affine map has
a fixed point x_* mod qp, and translates to multiplication
by b about it. Take any base residue d-x_* unit mod p;
its base cycle has length L=ord_q b. Every lift has
return difference

    T_(qp)^L(x)-x=(b^L−1)(x-x_*) mod qp.

Its valuation is exactly a because v_p(b^L−1)=a and
x−x_* unit. The lift therefore has a nonzero residual
translation by q times a unit after the L-turn loop.
But constant carry C would have fine return
k↦b^L k+C G=k mod p, since b^L=1 mod p and
G=(b^L−1)/(b−1)=0 mod p. Contradiction.
This compares every section preserving the base residue,
not arbitrary changes of quantum tensor factorization.

Independently, number of affine unit cycles is
N_unit=φ(q)/L. For any section and any proposed modal C,
each such cycle contains at least one distinct carry value.
Therefore max_c n_c≤q−N_unit and the min-entropy is
at least −log(1−N_unit/q)>0 on each such finite chart.
This is a nonzero entanglement certificate for *all*
digit sections in the declared class. It does not give a
scale-uniform entanglement lower bound.

## NV-04 — Gauge thinning: topological obstruction is not quantitative area

On every finite base cycle choose u recursively to kill
carry on every edge except the final closing edge. Then
at most one nonzero residue per cycle. Thus there exists
a section with ε≤#cycles/q mass off carry zero; its entropy
is ≤h(ε)+ε log(m−1), where h is binary entropy in nats,
by applying maximal entropy to the conditional nonzero
law. If needed use ε actual rather than a nonmonotone
upper substitute.

For p>5 with v_p(b^ord_p(b)−1)=1, elementary binomial
lifting gives ord_(p^a)b=ord_p(b) p^(a−1): if z=1+p^r u,
r≥1, p∤u, odd p, then z^p−1 has valuation r+1 by
binomial expansion; exponents not divisible by p preserve
r. Partition the residues about the affine fixed point
by their p-adic valuation. Each nonzero shell of precision
s=1..a has φ(p^s)/ord_(p^s)b=(p−1)/ord_p b cycles,
plus one fixed point. Thus #cycles=1+a(p−1)/ord_p b.
For m=p fixed, as a→∞ the thinned entropy→0, since
ε=O_p(a/p^a), while NV-03 prohibits exact flattening at
every finite level. The obstruction survives but its
quantitative entanglement can be made arbitrarily small
by change of section. No gauge-invariant positive area
density follows from order growth alone. The digit
section is a chosen subsystem split; its change can be
an inter-scale controlled unitary, not a local basis
change across that split. A physical geometry needs an
independent preferred local algebra/gauge contract.

## NV-05 — Coherent history of genuine birth: exact multiscale spectrum

Let a native finite interval contain T=t+1 actual states.
AC-10 fresh packet p has demodulated three-valued
c_p(r)=b^(j+t-r)[pΩ_r]_p with ordered stages 0,1,2,
and β, true two boundary ticks, full primary values kept.
For S any subset of these primes let C_S(r) be the vector
of stages or, equivalently, the CRT address of c_p marks
under their recorded bijections. Equality of C_S labels
partitions the chronological interval at the union of
those marked boundary ticks, with positive cell lengths
ℓ_1,...,ℓ_M, Σℓ=T. M≤min(T,2|S|+1), empty packet one cell.

Declare an orthonormal history reference |R_r>; it records
the actual tick, Ω,W,γ,w,f,literal lanes, denominator,
all other labels and boundary conditions, or an injective
address into a retained finite lookup table containing them.
Known future/unknown completion are not manufactured.
On HA's injective common old address, |R_r> may be encoded
in that reference chart by a basis isometry on the selected
support; extending it requires a declared full register.
It is not legitimate to drop independent uncomputed carry.
Define for any real phases θ_r the pure model state

    |Ψ_S(θ)> = T^-1/2 Σ_r exp(iθ_r) |R_r> |C_S(r)>.

Below e(x)=exp(2πix). Equivalently use arbitrary |z_r|=1.
Take z_r=e(hΩ_r) for the selected Fourier diagnostic, or
z_r=1 for uniform coherent preparation. These choices
are declared quantum preparations, not a consequence of
f_j alone. The reference is part of the bipartition and
is retained. For each cell a define
|χ_a>=ℓ_a^-1/2 Σ_(r in a) z_r |R_r>. Then

    |Ψ_S>=Σ_a sqrt(ℓ_a/T) |χ_a> |a>.

Distinct cells have orthogonal references. Schmidt spectrum
λ_a=ℓ_a/T; entropy H(C_S)=−Σλ log λ, Renyi2
S2=−log Σλ², exactly the AC-10 diagonal Gram mass.
For M>1 the state is entangled between reference and
that aggregate register; for M=1 product. It is independent
of all z_r. The bounds

    log(T/ℓ_max) ≤ S2 ≤ S ≤ log M ≤ log min(T,2|S|+1)

follow from Σλ²≤max λ, Jensen and uniform entropy.
This capacity is controlled by number of chronological
birth boundaries rather than product of prime sizes.
Within support, modular Hamiltonians −log ρ have spectrum
−log(ℓ/T); the relative modular flow generated by
ρ_ref⊗ρ_S^(-1) fixes the paired vector. This is a finite
type-I analogue of the earlier TFD mirror, not a KMS
temperature or a type-III local field vacuum.

## NV-06 — Entropy filtration, derived chronological geometry

Add a prime to S: each of its two actual ticks can split a
cell, hence new partition refines old. Entropy increment

    ΔH=H(C_p|C_S)
      =(1/T) Σ_parents (ℓ log ℓ − Σ_children ℓ' log ℓ')
      ∈[0,log 3].

It is >0 iff at least one genuinely new interior boundary
is added. The bound follows since a parent has at most
three subcells. The set function H(S) is monotone and
submodular:
H(S)+H(U)−H(S∪U)−H(S∩U)=I(C_(S\U);C_(U\S)|C_(S∩U))≥0.
The nonnegative conditional mutual information is the
average relative entropy of conditional joint vs product;
elementary Gibbs inequality follows from log x≤x−1.
No independent per-prime distribution assumed. This gives
exact entropy accounting, order-dependent increments but
order-independent final entropy. A new prime hitting only
existing boundaries adds no independent history entropy.

Two finite intrinsic geometries are induced by the birth
data, on appropriate quotients:
1. On partitions of the same uniform finite row set,
d_VI(S,U)=H(C_S|C_U)+H(C_U|C_S) is a metric modulo
identical partitions (nonnegative/symmetric, zero iff
each determines the other). Triangle follows
H(A|C)≤H(A,B|C)≤H(B|C)+H(A|B), and reverse.
For nested S⊂U, d_VI=H(U)−H(S), additive along a
nested chain. This is an information distance in nats.
2. Give each marked prime chronological stage s_p(r)∈{0,1,2}.
Define d_path(r,r')=Σ_p |s_p(r)−s_p(r')|,
d_H(r,r')=# p with s_p(r)≠s_p(r'). On the joint birth-cell
quotient both are metrics, with d_H≤d_path≤2d_H.
The path metric is additive along chronological order
(monotonic stages), literally distance between positions
Σ_p s_p(r), which differ by the number of activated
boundaries. It is a finite ordered interval geometry;
the Hamming metric keeps the set of changed primes, not
the numeric representatives of the residues. No arbitrary
prime size weight inserted, though other specified
positive weights are possible. The old injective address
can resolve within-cell rows; no hidden fine geometry inferred.

These are genuinely sourced metric spaces but not a
spacetime metric: positive distances, no physical lengths,
signature, field action, dimension selection, or continuum
limit. Entropy alone cannot reconstruct the local geometry
(PBR-11/16 already showed marked contacts matter).
The two distances are declared observables, not unique.

## NV-07 — Coherence witness, coarse trace obstruction and exact recovery

For |Ψ_S> in NV-05, the dephased cell state

    ρ_sep=Σ_a λ_a |χ_a><χ_a|⊗|a><a|

is separable with exactly the same two marginals, same
cell statistics and same entropy of either subsystem as
the pure vector. It has overlap <Ψ|ρ_sep|Ψ>=Σλ².
For any separable state σ, <Ψ|σ|Ψ>≤λ_max: for product
unit vectors apply Cauchy-Schwarz to Schmidt coefficients,
then convexity. The projector witness λ_max I−|Ψ><Ψ|
is negative on the pure vector if M>1. Partial transpose
on an a,b off-diagonal Schmidt pair has eigenvalues
±sqrt(λ_a λ_b), giving a second exact entanglement proof.
Thus matching marginals or arithmetic counting is not
a witness of quantum coherence. Realizing the preparation
and measuring this off-diagonal observable remains a
physical probe requirement. No-signalling as in NV-01.

For S⊂U, take Ψ_U with the full history reference and
new labels retained. Tracing the newly added register
suppresses each old off-diagonal reference term r,r'
unless C_(U\S)(r)=C_(U\S)(r'). Its overlap with the
pure Ψ_S is Σ_b (n_b/T)^2, n_b counts of the newly added
joint label, for every θ. Thus pure history vectors do
not generally form a projective family by ordinary
partial trace, even when new coordinates are determined
by old ones. Coarse pure state equals the trace only
if the added label is constant on the support.
A controlled reversible uncompute using the reference
(which encodes exact row) can reset the added auxiliary
label before trace, with no information erasure because
the full reference remains. Without the reference,
within-cell varying labels cannot be removed by an
operation controlled only by coarse cell. Conditional
entropy of the added label is the exact debt. Changing
unknown phase or missing raw row is not licensed by this
finite reference-isometry construction.

A related limit obstruction: for odd q|r and a compatible
deck permutation, Haar-normalized refinement
J|d>=sqrt(q/r) Σ_(x mod r:x mod q=d)|x> intertwines the
permutations. Yet full maximally entangled Choi vectors
obey

    <U_r | (J⊗J) U_q> = sqrt(q/r).

Proof by matching lifted pairs: for each d there are r/q
matched output lifts out of (r/q)^2 pairs. Thus along
ever growing q the vectors embedded through J⊗J are not
Cauchy over arbitrary refinement ratios. Even identity
fold has this obstruction. This is not a no-go for
algebraic/projective states with a different reference
completion; it excludes a naive normalizable all-prime
uniform purification in this Hilbert inductive limit.
PBR A4 explicitly selected a summable Gibbs reference
and is not contradicted. No infinite norm created by
analytic continuation or presuming tensor factors.

## NV-08 — Heralded entanglement BETWEEN fresh prime groups

Prior NV-05 split was history↔fresh, not entanglement
between fresh primes themselves. In fact tracing the
orthogonal history reference gives a mixture of product
basis states on fresh primes, always separable. New
coupling is possible if that reference is coherent.

Take two disjoint nonempty subsets A,B of the fresh
packet, each with at least two chronological cells.
Choose the positive coherent history
T^-1/2 Σ_r |R_r>|C_A(r)>|C_B(r)> with reference retaining
all other data, not independent external records.
Project the reference onto |+_R>=T^-1/2 Σ_r |R_r>.
The unnormalized heralded state is

    (1/T) Σ_(a,b) N_ab |a,b>,
    N_ab=# rows in intersection of the two cells a,b.
    success = Z/T², Z=Σ N_ab².

Proof of entanglement without numerics: cells in each
partition are disjoint ordered nonempty intervals. First
cells overlap at the first row, last cells at the last
row. Both off-corner intersections (first A,last B) and
(last A,first B) cannot be nonempty: that would force
first A to extend past the start of last B and first B
to extend past the start of last A, contradicting the
ordered disjoint intervals. Hence the first/last 2×2
minor is strictly positive. Rank≥2 ⇒ entangled normalized
pure heralded state. This works for every pair of actual
distinct fresh primes (each with three nonempty cells),
even overlapping activation boundaries. No quantum
coherence is asserted for the underlying classical carrier.

The exact nonzero entanglement certificate is

    L_ent=1−tr[(NN^T/Z)^2]
         =2 Σ_(a<a',b<b') det N_[a,a';b,b']²/Z² >0.

Expand the square or use the 2×2 Cauchy–Binet identity:
Tr G²=(Tr G)²−2 Σ principal 2×2 minors of G=NN^T;
each principal minor is a sum of squared minors of N.
Thus it is a rational exact witness, bounded below by
twice the squared corner minor/Z². No numerical SVD.
For complex phases z_r replace N by Σ intersection z_r,
conjugate transpose and absolute squared minors; they can
cancel, so the positive-coefficient theorem does not
automatically give entanglement for h≠0 selected phases.
The heralding is a measurement, not deterministic local
transport; success probability and failed outcome must
be retained. Reference traced without coherent projection
or independent environment carrying orthogonal copies
destroys these off-diagonals (separable control).
No illicit erasure of unknown carry; the proof explicitly
requires the stated preparation and coherent readout.

## NV-09 — Selected-phase interference is not entropy or negativity

With z_r=e(hΩ_r) insert a uniform reference projection in
NV-05. The unnormalized fresh amplitude is
v_a=(1/T)Σ_(r in a) z_r with probability Σ |v_a|²,
the weighted AC-10 frame form. Project also onto uniform
sum of M occupied fresh addresses; joint probability
|Σ_a v_a|²/M=|S_h|²/M. Cauchy bounds |S_h|²≤M Σ|v_a|²;
if all cells singleton, RHS=1 for every phase. This
exposes the selected mode as a specific coherent phase
measurement, not entropy. For any phases θ the Schmidt
spectrum is identical, including all z=1 (fully locked)
and e(r/T) (zero mean when T>1). The finite exact wrong
origin DLG-08 preserves all normalized fresh marks,
all force moments, and the entire fresh Schmidt spectrum
with zero winding: a p-integral homogeneous source
shift has zero marked primary. It is not authentic AP.

There is nonetheless an actual origin-sensitive finite
observable if the signed winding maps are supplied:
for odd q, Choi overlap of U_w and U_w' is
q^-1 Tr(U_w* U_w')=1_(w=w' mod q), since the relative
permutation is a translation. Thus nonzero actual w vs
zero in the lock are perfectly distinguishable on a
large enough odd deck, given the actual edge and coherent
gate access. This is a finite witness, not asymptotic
selected cancellation; it uses the very retained signed
history. No claim that entropy, witness count or a
hypothetical quantum computer solves BBP.

## NV-10 — Fresh holonomy invariant subspace of the joint connection

Now use actual cleared RAW Ω (not the winding map).
On a full finite t-edge window [j,j+t] let D=lcm all raw
denominators, q an HA old protected common bank,
P=product of DLG actual fresh primes, gcd(q,P)=1.
Let Q=qP, a_r=D f_r integers, native raw affine
F_r(x)=b x−a_r mod Q. All a_r≡0 mod q (old chart).
Define the closed counterfactual adjacent commutator

    L_r=(F_r F_(r+1))^(-1) (F_(r+1) F_r)
       : x↦x+δ_r,
    δ_r=(b−1)(a_(r+1)−a_r)/b² mod Q.

The inverse is valid because Q odd. Every δ≡0 mod q.
For any p|P, v_p(D)=1 and [pf] has precisely two
nonzero marks (DLG-05, b^k units), scaled by D/p a unit.
With t≥3 there is at least one zero entry, so a_r mod p
not constant; at least one adjacent difference nonzero.
Since p>5, b(b−1) unit, some δ nonzero mod p. Thus

    gcd(Q, δ_j,...,δ_(j+t−2))=q,
    <δ_r> = q Z/Q ≅ Z/P.                        (NV-3)

Proof uses subgroup of a cyclic group and CRT, not
independently adjustable prime clocks. For empty P, old
invariance only; t=2 must test difference separately
and is not covered by the fresh nonconstancy assertion.
All loops are algebraic composition paths; no native
chronological claim that the real orbit traversed them.

Let V_δ be the corresponding permutation translation
unitary. On the full finite raw deck define positive
connection-loop operator

    H_loop=(1/2) Σ_r (I−V_δr)* (I−V_δr).

Its common kernel consists of functions invariant under
the subgroup qZ/Q, hence dimension exactly q:
under CRT it is H_q⊗span{|+>_P}. Explicit projector is
(1/P)Σ_(l=0)^(P−1) V_(ql). Fourier at character h
has eigenvalue Σ_r [1−cos(2π h δ_r/Q)], vanishing
iff P|h. For nonzero residual eigenvalues at least one
phase is a nonzero P-th angle, giving gap ≥1−cos(2π/P)
when P>1; this is tiny, not a physical mass gap.
A pure product |x>_q⊗|+>_P lies in the vacuum sector,
so even genuine fresh holonomy does not force quantum
cross-prime entanglement of invariant states. This is an
exact finite connection geometry, not Einstein curvature.

General graph analogy: directed edge U_e and inverse on
reverse, connection energy (1/2)Σ_edges ||ψ_v−U_e ψ_u||².
On a connected finite graph, choose a spanning tree;
zero-energy assignments are parallel fixed along tree
and remaining constraints are precisely invariance under
transported loop holonomies. The dimension is the
intersection of fixed subspaces of those loops, not
merely count of edges. On a tree every connection can
be gauged away by parallel frames. This is the
source-relevant mechanism behind the distinction between
a causal suspension path and a curvature-carrying
extension. No claim the chosen graph is a physical
spacetime; the actual chronology alone is a path.

## NV-11 — Exact finite causal history Hamiltonian with seed pin

For a declared finite odd-deck history U_0,...,U_(T−2)
from NV-01, clock Hilbert C^T, define propagation energy

    <ψ,H_prop ψ>=(1/2) Σ_(r=0)^(T−2)
                            ||ψ_(r+1)−U_r ψ_r||².

Let V_0=I, V_(r+1)=U_r V_r. Conjugating by block
diag(V_r) reduces H_prop to one-half of the ordinary
path-graph Laplacian tensored with I. Its eigenvalues
are 1−cos(kπ/T), k=0,...,T−1, from discrete cosine
eigenvectors cos((r+1/2)kπ/T) (direct substitution
at both ends). Kernel dimension d, consisting of
T^-1/2 Σ |r>V_r|x> for arbitrary seed. Add
H_in=|0><0|⊗(I−|x0><x0|) for the authenticated
initial deck state. It selects the unique zero-energy
coherent history. The authentic raw mark, cut, Γ,
higher precision, source and boundary are additional
reference registers; pinning a deck alone does not
identify the full origin on all charts.

For T≥2 the pinned finite gap is ≥1/(4T²):
in the correct seed sector gap=1−cos(π/T)≥2/T²;
in its orthogonal complement for vector sequence η,
||η_r||²≤2||η_0||²+2T Σ_i||η_(i+1)−η_i||²,
so Σ_r||η_r||²≤4T² (||η_0||²+(1/2)Σ||Δη||²).
For T=1 pin selects seed and gap 1 when d>1.
This is an exact mathematical history-state Hamiltonian,
not a derived physical energy scale. Its propagation
spectrum is source-blind (moving frames erase all edge
unitaries); even the pinned spectrum depends on T and d
rather than actual w. The readout and initial state
contain the source. No mass gap in physical units;
the constructed lower bound shrinks with duration.

Continuous actuation itself can be implemented on the
clock suspension of AC-02; no continuous same-carrier
affine interpolation asserted. CJ-07 already isolates
the noncanonical Hilbert-space logarithm. Hamiltonian
above is clock-history constraint energy, not that log
nor actual vacuum time evolution. Full geometry needs
a source-derived local stress law and covariant metric
rather than just a chosen positive sum of squares.

## NV-12 — What is and is not an emergent vacuum; next lamp

We have three sharply different rigorously defined
notions of a finite vacuum:
- a paired unitary invariant Φ on a declared deck;
- a zero-energy connection/clock-history vector (different
  graph and boundary terms, fixed seed where specified);
- a coherent multiscale history state with explicit
  entropy/metric and conditional inter-prime entanglement.

They are not proven equal, canonical, physical or
stable under ordinary coarse partial traces. A product
prime-pair Choi state, a section-thinned nested carry,
a classical dephased history, a nonphysical wrong seed,
and a flat uniform connection mode are all discriminators.
These controls show why maximally entangled boundary pairs
or an abstract reversible transport do not alone give
ER=EPR, uniquely select a local tensor factorization,
or imply gravity. Distinct sections may change the
entanglement entropy even when the monodromy obstruction
persists. No physical superposition of unknown histories
is inferred from a classical source; no retrocausal signal.

Next precise target: find an origin-authenticated
coarse/fine quantum channel or observable algebra
intertwiner on the same physical carrier, retaining
the nontrivial cycle return and actual signed response.
It must specify a preferred local algebra (or gauge
invariants), causal commutators and a compatible
reference completion, not just choose a Schmidt basis.
Then test whether its gauge-invariant entropy/relative
entropy and metric obey a cutoff-stable area/covariance
law and recover conserved stress and field dynamics
on the same geometry. The PBR entropy/cut controls,
QG quotient and continuum obligations, NG/EHHS
intertwiner, and AC selected-mode origin coupling
remain load-bearing constraints, not automatically sewn.
For π, the selected S_h (NV-09) still needs a nontrivial
signed cross-origin estimate. For GR/QM, a physical
vacuum identification (ER=EPR or otherwise), continuum
and renormalization, no-signalling in the relevant
local algebras, and dynamics are OPEN.

Carry ledger: literal BBP Γ force, signed lanes, plateau,
Ω/W/γ/w and actual zero origin, common denominator and
prime exponents, full high binary branch and odd CRT
complement, Choi leg ordering, tensor split and section
gauge, actual signed cocycle and all cycles, physical
coherence assumption separate, retained reference
and unobserved histories, heralding and failed outcomes,
relative phases, trace and refinement failure, finite
state normalization/no infinite uniform state,
boundary clock, seed pin, loop counterfactuality,
metric definition and units not assigned, untested
primes and cutoff. No unknown-unknown carry closed by
notation; no normality or physics status promoted.

## NV-13 — Birth-cell resistance geometry and an exact comparison vacuum

We can go beyond assigning an entropy distance and construct
one explicit positive geometric operator from the same
authentic history. This is a *comparison* metric/energy:
the rule choosing conductances is declared, not forced by
the BBP equation. Work on the chronological M-cell quotient
of NV-06 with λ_a=ℓ_a/T. For M≥2, let v_a=Σ_p s_p(r)
on cell a; v_1<...<v_M. Each consecutive difference
d_a=v_(a+1)−v_a>0 is exactly the number of simultaneous
marked birth boundaries separating those cells. On the
path graph put conductance g_a=1/d_a. Define L by

    u* L u = Σ_(a=1)^(M−1) |u_(a+1)−u_a|²/d_a,
    Λ=diag(λ),   H_geo=Λ^(-1/2) L Λ^(-1/2).

L is the ordinary weighted graph Laplacian, no continuum
differential operator presumed. H_geo is positive and its
kernel is exactly span{sqrt(λ)}, by connectivity and
Σλ=1. In the declared coherent Schmidt subspace, send
|a>↦|χ_a>|a> by isometry J from NV-05, and extend with
any positive penalty μ:

    H_pair=J H_geo J* + μ(I−JJ*).

It has unique zero state |Ψ_S>. This produces a finite
comparison vacuum Hamiltonian and entangled history
vector from the *same* marks, not from an independently
fitted entropy field. However μ and J are declared
(nonlocal relative to primitive sites); the reduced
density diag λ is not the single-system pure ground state
|sqrt λ>. The construction does not derive a physical
preferred action or locality. M=1 has trivial geometry.

**Exact Green/metric recovery.** For two cells a<b,
solve L u=e_a−e_b with Σλ_i u_i=0.
Take u_i constant to the left of a, decreasing by d_i
each edge between a and b, constant to the right of b,
and subtract its λ-weighted mean. Its edge current is
one on the interval and zero outside; substitution
gives exactly the source equation, voltage difference

    u_a−u_b=Σ_(i=a)^(b−1)d_i=v_b−v_a=d_path(a,b).

Let η=Λ^(-1/2)(e_a−e_b), orthogonal to sqrt λ. Then
H_geo (sqrt Λ u)=η, with solution orthogonal to the
ground state. Consequently

    <η,H_geo^+ η> = d_path(a,b).

This is an exact finite inverse-Hamiltonian Dirac dipole
response, recovering the native chronological distance
from the declared Green operator. The choice g=1/d
means the distance was encoded in conductances; this
is consistency/reconstruction, not a derivation of
metric units from entanglement alone. It is distinct
from the native circle Bernoulli Hamiltonian; an
isometric/covariant identification with that operator
has not been shown.

For arbitrary complex u, normalized weighted variance is
(1/2)Σ_ij λ_i λ_j |u_i−u_j|². By weighted Cauchy-Schwarz
on the unique path, |u_i−u_j|²≤d_path(i,j) u* L u.
Hence the spectral gap on the orthogonal complement of
sqrt λ obeys

    gap(H_geo) ≥ 2/(Σ_ij λ_i λ_j d_path(i,j))
              ≥ 2/(v_M−v_1),

when M≥2. No numerical eigenvalue or physical units
required. After adding the complement penalty the gap
is at least min(μ, displayed bound), when complement
nonempty. The bound reflects finite marked chronology;
does not imply uniform physical mass in a scaling limit.
Different conductances give the same zero vector and
Schmidt probabilities but different resistances and
stiffness. This is a direct counterexample to uniquely
recovering dynamics from the entanglement spectrum.

Native loop energies in NV-10 live on a different
declared deck; treating them as local edges of this
cell geometry or tensoring and calling the product a
physical vacuum would be an additional modelling choice.
The needed local-algebra and stress intertwiner remains
OPEN. This theorem provides one explicit discrete
comparison target for joining the earlier SUCC
Hamiltonian (Green response), PBR marked geometry and
NG/EHHS constraint work without conflating them.
