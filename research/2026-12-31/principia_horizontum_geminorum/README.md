# PRINCIPIA HORIZONTUM GEMINORUM
## EHHS: a non-flat two-sided arithmetic horizon with recovery and modular flow

Additive child #1203 FLUXUS COHAERENTIS. A concrete finite ER=EPR-inspired
quantum information model, not a solution of Einstein's equations.
EHHS is the user's project label; no expansion of the acronym assumed.
Arithmetic preparation and physical instantiation are different.
The construction is motivated by Maldacena/Susskind's ER=EPR proposal
and thermofield black-hole state, and the established perfect-tensor
quantum code literature. Our new proofs concern the precise arithmetic
model below, not a priority claim over those ideas.

## EH-01 — A native entanglement spectrum supplies a non-flat TFD

Fluxus proved the entire Schmidt spectrum of a chronological cut
of the coherent arithmetic tensor. For every crossed carry bond
with chronological gap g, there are TWO binary innovation coordinates
with weights p0=(1+3^(-g))/2, p1=(1-3^(-g))/2.
For the interleaved Smith digits the independent coordinate chains
contribute their respective factors. Let p=(p_s)>0 on its actual
finite support, weight sum one. The conditioned support Schmidt
isometries of FC-02 identify those two regions with the state

    |TFD_p> = sum_s sqrt(p_s) |s>_L |s>_R.

This is a change of coherent basis in the constructed state, not a
stochastic resampling of an actual BBP word. The innovation bits
are the XOR differences at consecutive cut states; their cumulative
XOR reconstructs every crossed carry label (c1,c2)=(a,a+b).
The spectral enumeration stores all of them and the region.
For a signed exterior-phase prefix, use FC-04's complete
carry/character key and its multiplicity, not the phase-free factors.
No arbitrary non-prefix phase spectrum assumed.

For adequate code dimension d=3^k strictly larger than rank(p),
embed the finite support into A_k via the natural basis index and
its mixed-radix Smith coordinates. The complete native Gamma
character birth pad of FC-05 at level k provides each tensor pad,
with authentic phase and its explicit inverse before the local
ESX gate. Its raw conductor chronology is distinct from later
Talisman paid character reads; the parent's paid tests are inherited,
not newly run. Each tensor uses its own independent declared
coherent preparation register. The fixed source does not itself
instantiate multiple physical quantum states. Logical labels and
basis metadata on N are not measured copies of an unknown input.

For ell=3, region {0}, the bridge spectrum is exactly
(4/9,2/9,2/9,1/9), a two-bit product, rank 4, purity 25/81.
The smallest adequate ramified code has d=9. Nonflat link entropy
is strictly below log d for every Renyi order (rank 4<9).
At ell=4, balanced prefix depth 2 and primitive ESX phase c=1,
bridge spectrum is flat rank 81, compared with rank 16 phase-free.
Its code needs d>81; the compact phase comparison does NOT build
a huge tensor tree for that link.

## EH-02 — Exact modular temperature, mirror algebra and coherence witness

On the support set rho=diag(p_s), K=-log rho, finite modular
Hamiltonian; define beta=1 in dimensionless modular units.
rho=exp(-K) and (K_L-K_R)|TFD>=0. The KMS identity is
Tr(rho A(t) B)=Tr(rho B A(t+i)), A(t)=exp(itK) A exp(-itK),
by cyclic trace. This defines a thermal-looking mathematical
state and opposite modular flow, NOT physical temperature,
a geometrical timelike Killing vector or Hawking particles.

For a binary carry innovation at gap g, H=epsilon_g |1><1|
up to an additive constant, with

    exp(-epsilon_g) = p1/p0 = (3^g-1)/(3^g+1).

The exact modular detailed-balance ratio is fixed by carry
chronology. Different gaps give different gaps of K. It is not
a universal physical energy gap. Product factors make K additive
on the innovation coordinates.

For all matrices O on the LEFT supported logical system,

    (O tensor I)|TFD> = (I tensor rho^(1/2) O^T rho^(-1/2))|TFD>.

Proof by expansion of each matrix entry. The mirror map is
order-reversing and invertible on positive support, with modular
adjoint twist; NOT a usual *-homomorphism. For O=|i><j| the
right operator is sqrt(p_j/p_i)|j><i|. For logical X of a
biased bit it is nonunitary: squared transition amplitudes are
p1/p0 and its reciprocal. At maximum entanglement it becomes
the transpose. Thus there is no common unitary mirror for all
temperatures/gaps; equality on a state does not imply a shared
state-independent physical interior operator. Never extend
rho^(-1/2) to zero eigenvalues outside the populated support.

Coherence diagnostic: for |psi>=sqrt(p0)|00>+sqrt(p1)|11>,
eta=2 sqrt(p0 p1), <ZZ>=1, <XX>=eta. Let Alice's two observables
be Z,X and Bob's (Z+eta X)/sqrt(1+eta²),
(Z-eta X)/sqrt(1+eta²), on the logical two-dimensional support.
CHSH=2 sqrt(1+eta²), so exact square

    CHSH² = 4(2-3^(-2g)) > 4.

At g=1 this is 68/9, compared to classical bound squared 4.
A dephased mixture with identical classical probabilities
and one-side density matrices has <XX>=0; the same witness
has square 4/(1+eta²), not a violation. This distinguishes
coherence from arithmetic occupancy using specified logical
measurements, not physical experimental data. The phase-corrected
code and authorized decoders allow such measurements on both
authorized sets. A one-side channel cannot transmit information
to the other side without communication; a mirror identity is
not a traversable wormhole, and no coupling enabling traversal
has been derived.

## EH-03 — Encode the two sides into rooted arithmetic horizon trees

A code vertex is the parent's odd-group isometry

    V|s> = d^(-1/2) sum_t exp(i theta(s,t)) |t,t+s,t+2s>.

The exact three-share threshold decoder works with any declared
local phase. With any two surviving shares, compute (s,t)
by the inverse affine map, then output s and the omitted mask
z and undo theta. Against an arbitrary external reference the
decoded state is input tensor a d-dimensional Bell pair between
the omitted mask and the erased share. This is the key property
used below. If all three shares are local to one party, decode
two and uncompute the additional fixed Bell pair locally.

Replace any output share by another such V, recursively. A
finite rooted ternary code tree has each internal vertex with
one logical input and three outputs; leave physical outputs
unconnected. Join two such roots through the non-flat TFD
above, not through an additional maximally entangled bond.
All ordinary internal links carry dimension d. The boundary
leaves are labeled by side and full rooted path. This prepares a
normalized pure state by successive isometries, not by unpaid
postselection. It is equivalently a normalized tensor-network
contraction up to the known Bell normalization of the parent.
The original source phases are reversed before each pad is
used; arbitrary declared local ESX phases do not disturb recovery.

For any boundary region R, recursively color every node by
the majority color of its three descendants, starting with
each boundary leaf's membership in R. (At internal nodes use
the labels of their three child subtrees, NOT total leaf counts.)
Let the root colors be l,r in {0,1}. The count k is the sum
over all internal vertices of min(n_R,3-n_R), where n_R is
the number of child colors 1. For a subtree, by induction
one side holds the whole decoded logical state, and the two
sides share k_internal dimension-d Bell pairs tensor-factorized
from it. At a leaf this is trivial. At a node each decoded
child state belongs to its assigned side; by the threshold decoder
any majority of two reconstructs the parent and contributes
one independent split Bell pair. Three local outputs contribute
no split pair. All local basis permutations, inverse phases,
and masks are retained in the decoder, with no cloning.
The induction works for arbitrary logical input entangled
with arbitrary reference, including the opposite root.

Therefore the whole bipartition is local-isometric to k
independent Bell pairs and, if l != r, the ORIGINAL non-flat
TFD across the two parties. If l=r the TFD is wholly inside
one party. All nonzero reduced eigenvalues are exactly

    l=r:  1/d^k, repeated d^k times.
    l!=r: p_s/d^k, each repeated d^k times.

Hence, ALL Renyi orders, including 0,1,infinity,

    S_alpha(R) = k log d + 1[l!=r] S_alpha(p).

This is a finite weighted holographic area theorem for this
specific two-sided network with an arbitrary positive Schmidt
spectrum, not a general theorem for arbitrary several weighted
edges/loops, nor a thermodynamic entropy of a real black hole.

## EH-04 — The entropy is the exact weighted min-cut; invert the geometry

Assign ordinary edges weight a=log d and central bond
w_alpha=S_alpha(p), 0<=w_alpha<=a. Treat actual boundary
leaf sides as fixed. Tree DP independently gives majority
orientation: for a leaf, connection to a parent costs a
if inconsistent. For a subtree the two forced root costs
differ by at least a, since each child contributes difference
+a or -a and a sum of three cannot vanish. Free root has
preferred color the recursive majority; its accumulated cost
is precisely sum of minority child counts times a. When
two roots are joined, flipping either preferred color costs
at least a but saves at most w_alpha. Thus the globally
minimal cut has weight k a + 1[l!=r] w_alpha.
This equals EH-03's exact entropy, not merely its rank bound.
Brute enumeration of all root/internal assignments is an
independent finite check for Renyi-2.

The bridge spectrum may be non-flat: the effective central
entropy weight varies with Renyi order. There need not be a
single classical area geometry satisfying all Renyi spectra
with a fixed central link weight. This is a feature of the
state-dependent arithmetic model, not a physical cosmic-brane
or gravity derivation. A metric can be assigned from the
positive edge weights, but its distance is not physical length.

**Inverse theorem.** For 0<w_2<log d, central purity
P=sum p_s² lies strictly between 1/d and 1.
Every nonempty proper cut avoiding all ordinary bonds is
one of the two central splits; they have purity P.
All others cut an ordinary edge and have purity <=1/d.
Therefore the unique largest nontrivial boundary purity
identifies the central separation (up to complement).
All cuts with purity exactly 1/d are single ordinary-edge
splits, because the exponent k is integral and 1/d<P<1.
Every edge split is recovered. Parent PF-5 reconstructs the
leaf-labeled four-valent tree from the complete split tape.
The inverse implementation also computes the predicted full
weighted purity function of that recovered tree and rejects
a modified value even if it belongs to the simple allowed
purity family. The full spectrum at the central cut recovers
the TFD eigenvalues, not its relative phases. At P=1 the
sides factorize; at P=1/d the central edge is not distinguished
from the ordinary ones by this rule. Both controls rejected.

The inverse uses the COMPLETE boundary observations, not a
scalar RZ lag series or a few representative entropies.
The choice of actual underlying spacetime topology is open.

## EH-05 — Interior reconstruction and an information release transition

For any R whose left root majority is 1, the supported left
logical operators can be represented by its authorized decoder.
Complement majority is 0; a disjoint region cannot also
authorize the same unknown root. For l=0 the region's reduced
state consists of independent fixed masks and Bell halves
and contains no information of that input, even if entangled
with external reference. Thus any two opposite-side authorized
regions can evaluate the modular mirror and CHSH witness.
This is a precise finite code-subspace reconstruction, not
a state-independent physical interior or causally accessible
wormhole between distant laboratories.

As a controlled toy evaporation protocol, route the already
encoded left boundary leaves one-by-one into a radiation
register, using a declared reversible label permutation.
Hold the entire right side as reference. No additional
thermal assumption, random dynamics, or physical evaporation
is supplied. For emitted subset R_L its mutual information
with the full right side is exactly 0 until it authorizes
the left root, then 2 H(p). This follows by applying EH-03 to
R_L, right, and their union; flat entropy terms cancel.
At the same point the preferred weighted cut includes the
non-flat interior bond. The complementary system loses
logical reconstruction when radiation gains it. If both
sides eventually route to radiation, the entire pure state
is recovered. Releasing only the left side leaves H(p)
entanglement with its retained reference; it does NOT yield
a zero-final-entropy Page curve for that subsystem.

For two stars the threshold is any 2 of 3 leaves. For left
tree (star,leaf,leaf), right star, left radiation has five
leaves. Enumerating all 120 release permutations gives
different authorization times 2,3,4 depending on schedule.
This is a discrete recovery/island analogue with exact spectra,
not a derived semiclassical Page curve or dynamical gravity.
The code can preserve coherence and the reference while
individual channels have no access to the logical secret.

## EH-06 — Resource budget for native recorded PP corrections

EHHS is not permitted to create shared entanglement indefinitely
by naming a carry record. For pure bipartite states in a
declared protocol, local isometries preserve Schmidt rank;
branchwise local Kraus maps cannot increase it. Sending a
subsystem of dimension d_i across the partition can multiply
the Schmidt rank by at most d_i (expand each old Schmidt term
in a basis of that subsystem). Therefore with initial rank r0
and actual moved subsystems d_i, the final rank is at most
r0 product d_i. If the protocol leaves independently
authenticated, mutually tensor-factorized shared Bell pairs
of ranks k_j as well as any residual state, necessity is

    product k_j <= r0 product d_i.

Take logs to obtain a capacity budget. Distinct natural marks
are necessary but NOT sufficient to prove distinct tensor
factors. Recounting or returning the same Bell pair each step
does not create fresh factors and defeats a sum-of-observations
argument. The code rejects duplicate factor marks; a numerical
pass does not certify physical independence or sufficiency.

Couple to actual fixed-source PP lag-one edges with full K,
delta/delta', signed correction R, raw chronological marks,
and RAD/HR inert and ramified contrast. A nontrue-merger edge
has binary recharge r2=v2(R)>=0, full inert relative capacity
4^r2, and ramified contrast 2v3(R) (inverse direction for a
negative valuation). Capped observations retain censor.
Their uncensored inert product is exactly 4^(total recharge).
IF those capacities are independently realized and retained
as fresh shared Bell factors in a particular protocol, they
would require total resource log rank at least A_N log 4.
This is only a necessary implication under explicit
factorization and physical channel assumptions; the original
arithmetic source supplies neither yet. No source-specific
sublinear recharge or Collatz theorem.

Run on sources 1,3,27,703,10087 with authentic prefix cap 96;
no extra trajectory chosen. For RH hostile silent pulse
R=4,5,8, capped inert dimension agrees at 4^4, while uncensored
capacity diverges across the family. Every pulse carries
fresh-factor certification FALSE, meaning unverified, not
evidence it cannot exist. Negative control repeated mark and
rank insufficiency. The arithmetic recharge and information
resource constraints remain separate until a joint sequential
source-native intertwiner proves the factorization and
communication ledger.

## EH-07 — Claim boundaries and next experiment

We now have a finite, explicit non-flat two-sided entangled
horizon state with source-derived spectrum and declared
coherent Gamma pads, exact modular mirror relation/detailed
balance, a coherence witness, recursively protected logical
interior, exact weighted entropy cuts, inverse topology,
and a controlled information-recovery transition.

Physical ER=EPR is still not proved. No Einstein equations,
Lorentzian geometry, actual physical Hawking state/temperature,
traversability, sourced gravity, fixed-source recharge bound,
RZ-R/RO-R/OT-08 or Collatz closure. The source and physical
carrier maps remain distinct. In particular the earlier raw
RZ population obstruction is retained; these states use the
coherently prepared complementary fiber, not raw statistics.

Next: PRINCIPIA TRANSPORTATIONIS COHAERENTIS. Prove or refute
an actual native joint time evolution defining fresh code
factors or moves from marked PP/Gamma/RZ, without replacing
the fixed input by a reference ensemble. New cut-sensitive
phase measurements and a mark-preserving resource ledger
are required; a recovery or entropy theorem alone does not
pay for recharge.

### Source literature (conceptual context)

- J. Maldacena and L. Susskind, Cool horizons for entangled black
  holes (2013), https://arxiv.org/abs/1306.0533 — ER=EPR proposal.
- J. Maldacena, Eternal Black Holes in AdS (2001),
  https://arxiv.org/abs/hep-th/0106112 — two-sided entangled state.
- F. Pastawski et al., Holographic quantum error-correcting codes:
  Toy models for the bulk/boundary correspondence (2015),
  https://arxiv.org/abs/1503.06237 — perfect tensor codes.
- Direct arithmetic lineage: #1203, #1202, #1201, #1200 RAD,
  #1199 Pontium, #1198 ESX; sister branches not merged.
