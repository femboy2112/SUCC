# PRINCIPIA DIFFERENTIALIS OBSERVATORIS

## The differential of an applied frame as the observer's first-order field

2026-12-30 · New additive research packet, base
[52ae61d28721](https://github.com/femboy2112/SUCC/commit/52ae61d28721afcf42dc6316aaab008d1ef2da91).
**No promotion of Collatz, base-16 π normality (including RO-R / OT-08),
RH on the SUCC route, physical ontology, or autonomous-learning claims.**

Leah's proposal: when the observer applies its frame of reference, the
differential of that very frame constitutes its first-order observables.
The virtual field is the support of possible responses, not an independent
substance painted onto the carrier. Multiple genuinely complementary
frames allow a single observer to learn directions it could not previously
resolve. This manuscript gives that thought an exact categorical, smooth,
discrete-arithmetic and computational reading.

### Source passport and scope

The controlling contracts are [AG-1–3](../../../docs/ascensio/README.md),
[AO-1–5](../../../docs/ascensio/OBSERVERS.md),
[CUCC](../../../docs/CUCC.md), and the
[operational architecture](../../../docs/ARCHITECTURE.md), at the pinned
base above. In particular AO-1 forms a joint image of ONE marked source,
not a freely assembled product; AO-2 retains four lanes, anchors, shifts
and precision; AO-3–5 give lawful historical admission and descent tests.
Reuse the operational Yoneda spine: a detector family distinguishes
arrows only as far as legal precompositions and outcomes distinguish
them. A program, its possible inputs and an actual executed occurrence
are different objects.

Related draft donors, **not merged into this packet** and not used as
unverified premises: [CO #1185](https://github.com/femboy2112/SUCC/pull/1185)
at 384dd11f8fe6f9187e9b7d3ea4b54ae0cf0747d5 (character algebra generated
by lawful relations and historical admission), [CC #1186](https://github.com/femboy2112/SUCC/pull/1186)
at cc3b639b14de62000f94d9256a1cef50d7d36992 (marked affine chronology
versus reveal clock), [CS #1191](https://github.com/femboy2112/SUCC/pull/1191)
at f1bcf0c01db73cfce814f8a2478cc1d9a63408fd (circular rank-volume).
These are bridges for future source-specific work; no alignment of
conductor conventions is assumed. The standalone proofs below need
neither their selected-source bounds nor an external physical model.

## DO-01 — The applied frame and its first jet

**CLASSICAL linear/differential facts; PROVED LOCAL interpretation.**
Let X be a finite-dimensional smooth real manifold of admissible states
at a fixed preparation, and let Φ:X→Y be a C¹ observation map.
A literal invertible coordinate chart is a special case; in this packet
"frame" generally means a possibly partial/lossy observation interface.
At x in its open domain the first-order response to v∈T_xX is

    J_x = dΦ_x : T_xX → T_Φ(x)Y,
    Φ(x+εv) = Φ(x) + ε J_x v + o(ε)

in compatible local charts. A realized observation keeps x's source mark,
the reading Φ(x), the legal perturbation and its receipt. The derivative
alone measures the response and does not recover the anchor. The
coordinate-free first-order object is the first jet (x, Φ(x), dΦ_x).
Covectors pull back by J_x^*: T*_{Φ(x)}Y→T*_xX.

Define the **first-order invisible distribution** K=ker J, the
**observable covector space** W=im J^*=K^ann, and the **virtual response
support** V=im J⊂T_Φ(x)Y. Distinguish W, V and the quotient T_xX/K;
the last maps isomorphically onto V by [v]↦Jv. The quotient has the
universal property that every linear response L with K⊂ker L
factors uniquely through it. The proof is by representatives, with
exactly the same logic as AO-1, now in vector spaces. If rank is
locally constant these spaces form subbundles on that open patch.
If rank changes they are pointwise spaces, not necessarily a vector
bundle. A legal perturbation cone may be smaller than the tangent
space; then the attained support is J(C), not all of im J.
Finite changes, curvature, global fibers and physical fields require
additional hypotheses. For x↦x³ at zero, J=0 yet the map is injective;
for θ↦(cosθ,sinθ), J is injective but global points 2π apart agree.
A chart diffeomorphism has zero first-order kernel, but may represent
the same distinctions at a different scale.

This is the strongest faithful version of the proposal: the differential
of the applied observation frame gives ALL first-order responses to its
specified legal variations; it is not all knowledge of the source.

## DO-02 — Complementary frames: joint differential, innovation and stability

**PROVED LOCAL.** At a common marked x take J_A,J_B with the SAME
tangent domain E and possibly different ranges. The actual joint map
is Φ_AB=(Φ_A,Φ_B); its differential is the stacked map J=(J_A,J_B).
On E of dimension n,

    K_AB = K_A ∩ K_B,
    W_AB = W_A + W_B,
    rank J = rank J_A + rank J_B − dim(W_A ∩ W_B),
    rank J − rank J_A = rank(J_B|K_A).

The first identity is componentwise equality, the second follows by
dualizing the stack, the rank formula is the dimension formula, and
the final equality is rank-nullity on K_A. Thus a new frame's exact
first-order innovation is what it can resolve ON the former blind
directions; nonparallel appearance is not evidence of new information.
Iterating gives a flag of invisible kernels and additive rank increments
in any declared order. The total rank is order independent, individual
credits need not be. (A finite number of rank increases on a fixed E
does not imply a bound on a growing computational carrier.)

If E has a declared positive inner product and ranges have calibrated
positive forms, identify W with row spaces in E. Call A and B *strictly
observationally orthogonal* when W_A⊥W_B, equivalently
J_A J_B^†=0 for metric adjoints. Then ranks add and the new frame
vanishes on the earlier visible directions. More generally,
complementarity (W_A∩W_B=0) needs no metric; oblique frames can recover
as much as orthogonal ones. A duplicate, even in unrelated units,
has no innovation. Orthogonality of marginal random variables,
disjoint prime labels, and provenance independence are different
properties. Do not use any of them as a substitute.

The pullback quadratic form G=J^†J=J_A^†J_A+J_B^†J_B satisfies

    <v,Gv> = ||J_A v||²+||J_B v||²,    ker G=K_AB.

On K_AB^⊥ in finite dimensions the positive eigenvalue minimum λ
gives ||Jv||²≥λ||v||². Existence follows by compactness of the unit
sphere there (vacuous at rank zero). It controls stable inversion on
that space for calibrated additive readout errors; rank alone does
not control λ. For two unit row vectors forming angle α, the nonzero
eigenvalues on the spanned plane are 1±|cos α| if independent.
A nearly duplicate row therefore adds rank but can add almost no
robust resolution. Rescaling changes λ; use declared noise/units and
report the raw ranks as well as scaled conditioning.

For orthogonal row-space projections P_i, the new resolved energy is
||P_i v||²; for oblique rows use the projection onto the incremental
subspace W_AB∩W_A^⊥, not an arbitrary output subtraction. If the
metrics/noise law make joint covariance non-block-diagonal, a
whitened joint quadratic form has cross terms; additive independent
noise is a special case, not implied by CUCC.

A linear target L:E→Z is identifiable from J iff K_AB⊂ker L,
even if the whole carrier is not identifiable. Hence useful
complementarity is target-relative, not indiscriminate rank maximization.

**Categorical receipt.** E/(K_A∩K_B) is canonically isomorphic to the realized joint image,
not necessarily (E/K_A)×(E/K_B). Its map to the product is injective,
and is onto iff W_A∩W_B=0 (finite-dimensional dimension test).
For smooth Φ, the jointly realized image may be singular; one must
not identify its tangent cone with im dΦ unless regularity is proved.

## DO-03 — Discrete differential without fictitious smoothness

**PROVED LOCAL.** On a set R of marked realizations use AO-1:
q_I=(f_i)_i, C_I=im q_I, E_I=Eq(q_I). Each f_i has a declared
codomain. For an oriented lawful witnessed edge e:x→y, an abelian
group-valued frame has exact discrete differential

    Δ_i(e)=f_i(y)−f_i(x).

For arbitrary outputs keep the pair (f_i(x), f_i(y)) and an
availability mark instead of inventing subtraction. On concatenable
edges of a fixed frame Δ satisfies the telescoping cocycle
Δ(g∘e)=Δ(g)+Δ(e), Δ(id)=0. Every finite path to y has net
f(y)−f(x); the individual signed increments and occurrence marks
may differ and must be retained. On a graph where only an edge
cochain is supplied, vanishing sums on all cycles in the formal
signed graph is necessary and sufficient for integrating it to
a vertex potential, independently in each connected component:
choose a base vertex, integrate along a signed path, use the
cycle condition for path independence; an anchor fixes the
additive constant. Formal reversed edges are not automatically
executable operations. A zero net change is not a null history.

The pair differential on a rival (x,y) is zero exactly when
(x,y)∈E_I. For group codomains the zero tests intersect under
stacking; for general codomains equality plays the same role.
This recovers AO-1's common refinement/coequalizer without
a tangent manifold. It also handles marked arrows: compare
their complete observable responses under lawful probes,
not only their final endpoints. Distinguishing endpoints
is not faithfulness on parallel arrows.

Declare a finite set P of unordered, task-disagreeing pairs
and nonnegative weights w (not necessarily probabilistic).
For a frame family I let

    U(I) = {p∈P : all frames in I agree on p},
    M(I) = Σ_{p∈U(I)} w(p),
    gain(B|I) = M(I) − M(I∪{B})
              = Σ_{p∈U(I), B splits p} w(p).

This is an exact finite analogue of rank innovation, independent
of arbitrary feature scaling. M decreases; adding a duplicate or
any deterministic function of the full existing report gains zero.
On a FIXED candidate-pair universe with fixed weights, removed
pair mass is a coverage function: gain decreases with I because
the remaining set shrinks. This gives a submodular static menu
score, not a guarantee for adaptive paid policies that change the
posterior, target, carrier or legal menu. Record both target
disagreement and total rival mass; the former requires authorized
task truth or a declared hypothesis model, not secret labels.

Under a specified joint probability law on finite R, another
distinct construction is the real L² space of reports and
conditional expectations P_I onto functions of q_I. For I⊂J,
P_J−P_I is an orthogonal projection and
||P_J h||²−||P_I h||²=||(P_J−P_I)h||² for a square-integrable target h,
by nested orthogonal decomposition. This is expected prediction
innovation, not a pointwise sign claim. The algebra generated by
the joint reports can contain interactions absent in the linear
sum of marginal spaces. For independent uniform bits x,y the XOR
target has no variation in conditional mean on either alone
but is recovered jointly; exact disagreement masses are 4→2→0.
Changing the distribution changes this notion of orthogonality.
Neither this L² construction nor the finite pair metric certifies
external physical/source independence.

## DO-04 — Frame motion versus carrier motion; lawful transport

**PROVED LOCAL.** On differentiable families Φ_θ(x), let θ be an
observer control and x a carrier state. Total first-order motion is

    d(Φ_θ(x)) = D_xΦ_θ dx + D_θΦ_θ dθ.

A change in the observer's calibration can mimic carrier motion.
Separate the terms by holding one axis fixed or acquiring all
four cells of a matched experiment. At finite scale in a common
abelian output space, the exact square has signed interaction

    I = Φ_η(y)−Φ_η(x)−Φ_θ(y)+Φ_θ(x).

The joint increment decomposes either way:

    Φ_η(y)−Φ_θ(x)
      = [Φ_θ(y)−Φ_θ(x)] + [Φ_η(y)−Φ_θ(y)]
      = [Φ_η(x)−Φ_θ(x)] + [Φ_η(y)−Φ_η(x)].

The difference in state increments between the frames equals
the difference in frame increments between the states, namely I.
For Φ_θ(x)=θx, I=(η−θ)(y−x); neither axis residual alone
identifies the cross term. With fixed metric these may be compared
quantitatively, but the four cells are mandatory, including signs.
In changing output spaces first supply a lawful common transport.
For smooth a:X→X', b:Y→Y', if Φ'∘a=b∘Φ on the declared domain,
then J'_{a(x)} da_x=db_{Φ(x)} J_x by the chain rule. A declared
conjugacy by isomorphisms preserves ranks and the transported
blind spaces; metric orthogonality needs compatible metrics.
For general maps the descent condition is the AO-1 kernel-pair
inclusion. Its pointwise linearization is necessary for smooth
descent, not sufficient for global descent. E.g. Φ(x)=x² and
a(x)=x on R with target x: tangent descent away from 0 does not
identify opposite signs. On R without zero, every local J is invertible,
yet global descent fails. Thus even ubiquitous first-order
identifiability is weaker than compatible global gluing.

## DO-05 — Native integer frames, mixed radix, and retained winding

**PROVED LOCAL; exact for all declared integers.** At one marked
integer n, use the additive homomorphisms π_2:Z→Z/2^u Z,
π_3:Z→Z/3^v Z (u,v≥1). Their exact differentials on h=y−x
are π_2(h), π_3(h). Their invisible subgroups intersect in
M Z with M=2^u3^v. The product of the two residue maps
is surjective by coprimality (CRT), so the induced Z/M Z
map is an isomorphism. A shared source remains a requirement;
pasting a residue from a different marked event changes the
question. On the bounded aperture [0,M) the joined coordinate
identifies n, but over Z it cannot distinguish n and n+M.

Retain the Euclidean division n=M q+r, 0≤r<M. On an edge,

    h=M Δq+Δr.

Here Δr is the signed difference of canonical representatives,
not merely h modulo M. For M=6, 5→6 has Δr=−5 and Δq=1:
discarding the carry reads the wrong signed displacement.
CRT recovers both canonical residues from the two place reads;
the additional Δq is the exact winding debt. In the native
integer carrier the same statement for one modulus gives
Δq=floor((r+h)/M); the integer residual of the divided step
is explicit. Keeping the two full endpoint quotients also
keeps the anchor. Enlarging a bounded prime bank does not erase
past winding receipts. There is no canonical Euclidean inner
product on these finite or p-adic modules, so call the coprime
kernels complementary, not Euclidean orthogonal.

A useful continuous/discrete warning: the locally constant
residue map on Z_p can have zero real leafwise differential
where a finite difference across residue classes is nonzero.
The p-adic differential must use its own domain and calculus;
a finite character ratio or residue increment is often the
right probe, not a real derivative on a profinite fiber.

**Character form (finite Talisman bank).** On the common additive
group G=Z/DZ, for m∈Z let χ_m(z)=exp(2πimz/D).
The multiplicative differential χ_m(z+h)/χ_m(z)=χ_m(h) sees
h modulo q_m=D/gcd(D,m). For frames χ_a,χ_b the joint kernel
is lcm(q_a,q_b)Z/DZ, of size gcd(D,a,b). Proof: each kernel
is precisely q_m Z/DZ and their intersection uses lcm.
This agrees with the basic character-conductor calculation
in the CO draft, without asserting any selected-source estimate.
Characters χ_1 and χ_2 on G=Z/15Z are orthogonal under uniform
counting (geometric sum of a nontrivial character), yet both
have the SAME trivial kernel; neither adds distinguishing
directions after the other. Conversely the product of two
characters can reveal a cheap relation without either absolute
phase, e.g. indices 1 and 11 at D=15 have difference conductor
3. It is a different observable, not a reconstruction of
both operands. Real lifts keep the integer turn and the phase
orientation; character algebra alone loses them.

## DO-06 — Native Collatz differential: fixed word and seam correction

**PROVED LOCAL.** On positive odd n define T(n)=(3n+1)/2^a,
a=v₂(3n+1)≥1. On two marked trajectories sharing a length-k
valuation word (a_0,...,a_{k−1}), put S_i=Σ_{j<i}a_j and
C_w=Σ_{i=0}^{k−1}3^{k−1−i}2^{S_i}. Repeated substitution gives

    2^{S_k} T^k(n) = 3^k n + C_w,
    2^{S_k}(T^k(y)−T^k(x)) = 3^k(y−x).

The word, branch domains, origin and additive constants are
not erased by the differential. On this fixed chart it is a
rational linear response. A concrete legal neighborhood of
the word: if y>0 and y≡x mod 2^{S_k+1}, induction gives
each intermediate difference divisible by 2^{S_k−S_i+1}.
The next numerator difference is then divisible by
2^{a_i+1}; valuation a_i is unchanged, and division gives
the next difference. This is sufficient, not a maximal
cylinder claim. The fixed word can also be recovered/replayed
using the exact ternary inverse congruence with its marks;
no arbitrary reversed odd step is assumed legal.

Across different one-step branch values a for x, b for y,
the exact transported differential is instead

    2^b (T(y)−T(x)) = 3(y−x) + (2^a−2^b)T(x).

The second term is the branch-induced change of frame, with
sign and base reading. It is not a small Taylor remainder.
For (x,y)=(1,3), a=2,b=1, T(x)=1,T(y)=5, so the left is 8,
and right 6+2. A frozen a=2 derivative predicts 3/2, not 4.
This is a native instance of DO-04: the arithmetic frame
switch contributes exactly the previously unaccounted response.
For a word of length k with different words w_x,w_y the same
subtraction, using the two affine lifts, gives

    2^{S_y}(T^k(y)−T^k(x))
    = 3^k(y−x)+(C_y−C_x)+(2^{S_x}−2^{S_y})T^k(x).

All terms are signed; record both full ordered words, not
only cumulative valuations. For fixed k an edge can be
tested exactly by forward iteration and separately by the
affine formula. This supplies an observable branch-defect
ledger for two charts. It neither bounds its lifetime nor
proves progress/capture for a fixed infinite Collatz source.

## DO-07 — Gamma transport on the authentic four-lane BBP source

**PROVED LOCAL.** Adopt AO-2's literal zero-origin U recurrence
and keep each signed lane

    r_n=(4/(8n−7), −2/(8n−4), −1/(8n−3), −1/(8n−2)),
    L_0=0, L_n=16 L_{n−1}+r_n (componentwise), U_n=Σ L_n.

For the chronological frame n↦L_n, the discrete derivative is

    Δ L_n = 15 L_{n−1}+r_n.

On any fixed window the history operator G_1=(I−16S)^−1
acts on the initial anchor followed by the forces, where S
is the zero-padded past shift. Its variation at a fixed
window and fixed S is G_1 times the variation in those
inputs. For delimited blocks a<b define signed vector
F_ba=Σ_{a<j≤b}16^{b−j}r_j and get

    L_b=16^{b−a}L_a+F_ba,
    F_ca=16^{c−b}F_ba+F_cb.

This is an exact affine transport of differences and
boundary data, compatible with AG-1's concatenation. Signed
projection, summation of lanes and residue reduction may
be lawful maps at their admitted precision; they are not
in general invertible. In particular a sum of four lanes
does not recover four independently perturbed lanes.
The original literal lane sequence is fixed, not a family
of randomized forcing terms. When changing the actual
historical conductor, transport the old numerator by the
conductor ratio before subtracting; a residue-only difference
needs the whole-turn winding. The reverse Gamma input needs
its own real anchor and precision as in AO-2/4. No future
force or tail is free evidence.

For a rational observation on a finite window with declared
conductor D and a residue read, DO-05's character differential
detects offsets in that finite bank, NOT the sign/size of a
real centered merger charge. An admitted prime tests selected
congruences only; comparison across cuts requires lawful
common witnesses, correct transport and full carry (AO-3–5).
A proof of source rigidity would need an additional uniform
selected-history inequality; the frame calculus provides
a detector and residual decomposition, not that inequality.
RO-R and OT-08 remain OPEN.

## DO-08 — Learning a geometry of mathematical motion

**HYPOTHESIS / implementation contract.** See [NOUS.md](NOUS.md)
for the engineering and falsifiable acquisition plan. The same
observer can own several lawful frames: an operation-history
view (SUCC-like), a reciprocal/constraint view (FUCC-like),
and a common-witness joint view (CUCC). No equality of distinct
objects follows from feature similarity. An internal model of
motion predicts responses of a lawful operation across frames,
including its blind directions and branch boundaries. Learning
is not simply learning more values of Φ: it can learn to change
the family Φ, generate a lawful operation, or learn a useful
coarse/fine chart and its transport. The separate truth checker
still verifies the claim itself.

A task-specific new frame is valuable if it splits live rivals
at acceptable cost, improves prediction of fresh legal
increments, or reduces verified computation cost while
preserving prior truth. Those are distinct benefits; a
deterministic derived view of existing data can compress or
accelerate but cannot add source information. Cross-observer
interpolation is allowed only with matching source, domain,
orientation, units/transport, availability and retained carry.
For model parameters θ, the geometry of D_θ is not the same
as the carrier's D_x geometry; training need not be gradient
descent and successful gradients do not certify acquisition.

**Goal-directed probe.** Given rival lawful maps F and G, the
observer may compare ΔΦ under both on an admissible edge,
then ask the next purchased question that best distinguishes
their predictions. An anchor plus all lawful edge differences
can reconstruct frame values on a connected component, but
not an operation on another component or an unvisited domain.
A candidate map agreeing on a fitting window is provisional
until replay and fresh holdouts. This connects learning,
operational Yoneda and compositional acquisition in a way
that can fail under independent checking.

## Crucible and verdict

See [CLAIMS.md](CLAIMS.md), [probe.py](probe.py) and
[RECEIPT.json](RECEIPT.json). The laws of joint kernels, signed
edge transport, CRT winding, fixed- and changed-word Collatz
and four-lane BBP transport have proofs at their declared
domains. Orthogonality of values does not guarantee
complementarity of observations; a new frame may be redundant;
first-order access can miss higher-order/global distinctions;
frame geometry does not provide source rigidity for free.
These counterexamples are deliberate falsifiers, not quirks
to remove.

**Next verdict-changing tests:** (i) fit a frame-selection policy
on one lawful finite action family, freeze it, then compare on
unseen gauges and operation families against exact-cost
selection and duplicated/rotated controls; (ii) derive a
source-paid lower bound for genuine innovation on a FIXED
Collatz history, without replacing it with favorable
cylinders; (iii) test whether the signed BBP differential
survives a growing jointly admitted atlas with uniform
conditioning and does not merely redescribe the unproved
selected-source bound.
