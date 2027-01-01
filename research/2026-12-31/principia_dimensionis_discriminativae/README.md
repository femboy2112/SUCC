# PRINCIPIA DIMENSIONIS DISCRIMINATIVAE
## The virtual fourth pole, observer descent and the causal rug
2026-12-31 · exact additive child of [#1219 MACHINAE CAUSALIS](https://github.com/femboy2112/SUCC/pull/1219), pinned head `65c4f57268de24c6a67b4e493d39aa81ac2ee457`.

Leah's intuition: construction and discrimination do not require the same
dimensions. A fourth pole may be the dynamic causal intertwiner that
makes three constructions cohere, rather than another independent item
in a list of coordinates. The author's Dude's rug is the mnemonic:
**the relation that ties the room together**. The Plato's cave refinement:
a lawful step may expose distinctions that the observer's present frame
cannot represent. This chapter makes those intuitions precise, descends
to the actual N-carrier and both native Gamma constructions, and keeps
the counterexamples. No universal dimension-four law is assumed.

### DD-01 — Three different dimension contracts

**Definition.** Specify a construction family X, a source/epoch and
a class of admissible instruments. A construction dimension is relative
to a chosen parameterization category: for example the linear dimension
of an independent coefficient module, a manifold's intrinsic dimension,
or the cardinality of a declared finite alphabet. These are not
interchangeable. A deterministic integer trajectory needs one seed but
an arbitrarily large finite window has a different representational
cost. A line in the plane is constructible from two distinct points;
these are not two independent scalar parameters, and two identical
point observations already determine the same line. A third reference
point is useful for transverse questions, not universally necessary for
line identification. A complex phase pair is a torus only with the
two circle coordinates actually specified; unit quaternions live on
S^3 and double-cover spatial rotations, not four independent rotation
parameters. We claim no identifications between those examples and
Collatz local fields.

**Definition (relative discriminative dimension).** For a report
q:X→Q, a requested target f:X→Y, and declared tests
h:X→Z, an admissible refinement is one for which
q(x)=q(y) and h(x)=h(y) imply f(x)=f(y).
The minimal extra resource needs an explicit currency: count of scalar
linear tests, alphabet size, binary labels, allowed instrument costs,
or topology. No free arbitrary infinite-precision real scalar is
counted as a finite-bit readout. The minimal quotient, without instrument
restrictions, is the realized joint image im(q,f) over im(q).
If a report r recovers q and f, the unique map from im(r) to
im(q,f) sends r(x) to (q(x),f(x)). This proves the universal
factorization; only common-source pairs occur. It is the AO-1
joint quotient, not a Cartesian product of independently invented
states.

For finite X and unrestricted labels, let
m = max over q-fibres of the number of distinct f-values in each.
Exactly m extra symbols, or ceil(log2 m) worst-case binary bits,
suffice and are necessary. Lower bound is pigeonhole; upper bound
labels the distinct f-values separately within each known q-fibre.
For a restricted menu its minimum separating cover can cost more,
or be unavailable. This is a relative cost, not a physical dimension.

### DD-02 — Virtual pole as a canonical failure of descent

**PROVED LOCAL.** Let T:X→X' be a lawful actual state transition,
q:X→Q, q':X'→Q' with realized images. Descent is possible exactly
when q'(Tx) is constant on the fibres of q. If it fails, the
coarsest one-step completion of q is the pullback report
x↦(q(x),q'(Tx)). It records the distinction required by the
actual arrow, not a new independent degree of freedom. If T is
partial, include its domain flag/unavailable outcome; absence of an
event is not the integer zero.

Lift the actual marked carrier to the free rational module on X,
V=Q^(X) (finite support), with basis e_x. In a finite occurrence
cohort use separate e_mark and retain x as payload. In the native
J*0 convention, mark=(tag,origin,absolute clock,...) is encoded
by the length-framed nat_address; amplitude is separate. Extend
q and T linearly (pushforward of finite signed atomic measures).
Let B=q_*, C=q'_* T_*. For any two same-report histories,
e_x-e_y is a neutral hidden difference and B(e_x-e_y)=0.
The canonical virtual-pole operator is

    V_(q,q',T) = C restricted to ker B.

It vanishes iff descent holds. Indeed ker B is spanned by such
differences inside each fibre, and C kills all of them iff the
target is constant there. If C kills ker B then C factors uniquely
through the surjection onto im B; if it does not, that is the
precise obstruction. Identity maps and exact/injective reports
give the null control. A mark is an address, not independent
authentication of history.

For finite-dimensional V (or finite rank B,C), put

    d_build = rank B,
    d_disc = rank [B;C],
    d_virtual = rank(C | ker B) = d_disc - d_build.

These are linear report ranks, not a count of physical dimensions.
Proof: the projection im[B;C]→im B is surjective with kernel
{(0,Cv):Bv=0}. Rank-nullity gives the equation. For linear
additional observables H allowing C to descend through (B,H),
ker B∩ker H ⊂ ker C. Restriction to ker B implies
rank H|ker B ≥ rank C|ker B; choose a basis of the dual of
ker B / (ker B∩ker C), extend linearly to V, and equality is
attained. This lower/upper bound concerns exact scalar linear
tests on arbitrary signed mixtures. A finite point alphabet can
have a different optimum. It does not assert availability of a
particular measuring instrument on one actual source.

The virtual pole is thus **an obstruction and the action of
the hidden original carrier on the requested destination**. It is
relative to a frame, operation and task. No independent new inputs
are supplied by the construction.

### DD-03 — The operational rug, exact chronological coupling

Take a common report B:V→W surjective to its image and a chosen
linear section S:W→V with BS=I; write P=I-SB. Then P is a
projection onto ker B and every v has the unique section-relative
split v=Sy+h, h=Pv. For a lawful total linearized T, write

    A_T = B T S,      K_T = B T|ker B,
    L_T = P T S,      H_T = P T|ker B.
    y' = A_T y + K_T h,
    h' = L_T y + H_T h.

The cross block K_T is precisely DD-02's virtual pole. L_T is
the complementary production of hidden state. The latter may be
nonzero even if K_T=0. In particular, not every hidden coefficient
impacts the visible dynamics. On actual marked arrows use the
appropriate source/target sections at each epoch; formulas only
compose on lawful domains.

Here is the composition failure if one discards the hidden pole.
For arrows V then U, exact identity:

    B U V S - (B U S)(B V S) = B U P V S = K_U L_V.

This is an operator equality obtained by inserting I=SB+P.
One can have zero for a particular pair of arrows while nonzero
on other pairs; do not infer general descent from one zero.
Under a basis change on the same actual report space the rank of
the canonical restriction is invariant. Numerical compressed
A_T and the seam depend on the chosen section; retain it and
the raw maps. A section is a reference, not a fabricated witness.

For a fixed T iterate the exact hidden recurrence:
h_n = H_T^n h_0 + sum_{j=0}^{n-1} H_T^{n-1-j} L_T y_j.
Hence the apparent one-step law on visible data is really

    y_(n+1) = A_T y_n + K_T H_T^n h_0
              + sum_{j<n} K_T H_T^(n-1-j) L_T y_j.

The hidden carry is a memory kernel, with ordered factors for
time-dependent maps. Removing it generally makes a correct
description noncompositional. Keeping it represents the same
carrier in split coordinates, not an extra physical source.
This is the rigorous "rug" effect. It is a discrete operator
statement, not a statement about Riemann's analytic Gamma or an
assertion of a particular causal spacetime.

**Causality / Plato's cave.** If the current shadow q(x) equals
q(y) but a lawful continuation reveals different shadows, there
is no prediction map on that quotient that is correct for both.
A new observable separating them creates a finer quotient and
invalidates the old projected law, not the underlying arithmetic.
For deterministic total T and q, put
E_k=intersection_{j=0..k} Eq(q∘T^j). These equivalence relations
decrease. E_infty=intersection_{k>=0}E_k is T-invariant:
agreement at all j gives agreement after one step at all j.
It is the largest T-invariant equivalence contained in Eq(q),
by induction on j, hence its quotient is the coarsest refinement
whose dynamics both descends and projects back to q. For partial
operations include availability along every legal continuation;
the same proof uses the compatible finite history tree. This is
relative behavioral identity, not necessarily equality of seeds.
An inverse limit of reports is not an actual infinite computation.
The next observation can split a hidden pair without automatically
making the entire original source knowable.

**Native seam witness.** Use one reference in each Collatz sector:
S(A)=3, S(V)=9, S(D)=13, S(steady)=1. Start with the A
reference. Actual two-step history is 3→5→1 (steady); the
compressed composition replaces intermediate 5, a D state,
by D's reference 13 and predicts 13→5 (D). Thus the hidden
pair PTS e_A=e_5-e_13 has B=0 and the exact two-step seam is
e_steady-e_D. The missing pole literally changes the predicted
destination. With D reference 5 this one seam vanishes, but
the real 5/13 counterpair remains; changing a chart cannot
make a nonzero canonical descent obstruction vanish. Both
sections and all original states are tested. This is an
exact arithmetic instance of the cave analogy, not an
imagined alternative history on one fixed integer: the mistaken
compression is explicitly marked as a different reference.


### DD-04 — Exactly four necessary native Collatz chiral forms

**PROVED LOCAL, sharpened MC-02 by rank and bit certificates.**
On positive odd x>1 let a=v2(3x+1), y=(3x+1)/2^a.
Use the parent's live three sectors A (a=1), V (a=2), D (a≥3).
The steady integer 1 is a separate boundary S; the raw a=2
arrow still exists there. No fake finite valuation of zero.

The target ternary orientation is epsilon=(-1)^a since
y≡(-1)^a mod 3. At y=1 use the minus zero marker, and retain the
integer congruence. Write the three indicator functions A,V,D.
Define the virtual scalar

    R(x) = D(x) (-1)^a.
    epsilon(x) = -A(x) + V(x) + R(x).

The D fibre is split into D+ for odd a (active x+1 rail,
epsilon=-1) and D- for even a (active x-1 rail, epsilon=+1).
The names follow MC-02, not the sign of the scalar R.

The exact witnesses 3→5 (A), 9→7 (V), 13→5 (D+),
69→13 (D-) exhibit every live form. In the column
basis of these four distinct source events the three
indicator readouts have rank three; adding R gives rank
four (the D rows have equal coarse entries and opposite R).
The neutral J*0 current e_13-e_69 has B=0 but epsilon=-2.
Therefore no function, linear or nonlinear, of the three
sector labels can determine orientation on every live arrow.
One extra binary label within D is necessary and sufficient,
and the corresponding signed linear channel has rank one
on ker B. There are exactly four refined live point classes.
This is a precise necessity result, not "four is a great number."
For a cohort without both D signs the extra rank is zero.
For an arbitrary marked cohort the residual unordered pair mass
is precisely n_D+ n_D-; ordered pair mass is twice this.
The code retains both original occurrence IDs of every such pair.
No empirical frequency is substituted for an arithmetic law.

### DD-05 — Four does not buy global causal closure

**PROVED LOCAL / REFUTED stronger claims.** Ask instead for
the next sector (A,V,D,S). There are ten genuinely realized
live source-to-target classes. A and V can each reach A,V,D
in one raw arrow, but neither hits S, since solving
(3x+1)/2^a=1 at a=1 or 2 yields no live starting integer.
D can reach all four.

| Source | next A | next V | next D | next S |
|---|---:|---:|---:|---:|
| A | 7→11 | 11→17 | 3→5 | impossible |
| V | 9→7 | 33→25 | 17→13 | impossible |
| D | 29→11 | 45→17 | 13→5 | 5→1 |

These witnesses exhaust the logically possible combinations
and certify each possible cell. Thus im(q,qT) has ten live
classes for this target: a four-class alphabet does not suffice
for full next-sector prediction. In particular 69 and 101 are
both D-, a=4, but 69→13 in D and 101→19 in A.
The linear report test instead gives rank 6 (three source
indicators + three independent target contrasts; source and
destination total mass agree). The D fibre alone contains all
four destinations, proving that their three independent
differences are in C(ker B); rank cannot exceed three because
all those differences sum to zero. The finite point and linear
mixture resource contracts are deliberately separate.

There is no uniformly finite chronological horizon at which the
coarse A/V/D/S partition has completed its causal refinement.
For k≥1 use genuine seeds x=2^(k+1)-1 and y=2^(k+2)-1.
By MC-01 their A-run lengths are respectively k, k+1.
They share the first k source-sector observations (times 0
through k-1), both all A, and split at clock k: x has exited
A, y remains A. They also agree in those initial chiral forms.
Therefore E_(k-1) strictly contains E_k for every k≥1.
Every claimed finite stabilization of these particular reports
is refuted by a legal history pair. Even a four-form report is
not generally a closed causal state; no finite number of
extensions of only this observation schedule suffices uniformly.
These witnesses vary the origins. They do NOT show a fixed
seed requires infinitely many fresh external observations:
given the authenticated full seed, the exact deterministic
recurrence supplies all finite future arrows by computation.

### DD-06 — Native Gamma: an order-carry cocycle, not a fourth register

For a positive-letter valuation word w, MC-03 gives
P_w=2^(sum a), H_w=3^len(w), C_w=sum_i 3^(n-1-i)2^A_i,
affine map F_w(x)=(H_w x+C_w)/P_w on its exact positive
odd cylinder. Write alpha_w=H_w/P_w, beta_w=C_w/P_w.
The ordered composition for first w then v is

    alpha_(wv)=alpha_v alpha_w,
    beta_(wv)=alpha_v beta_w + beta_v.

Proof: substitution, or multiplying the marked upper
triangular matrices with rows (alpha,beta),(0,1).
The cocycle is the operational translation linking the
clocks and state/selector—not an independently assigned fourth
matrix coordinate. Recover the two signed centered rail carries
exactly as C_w±(P_w-H_w), with the original unit boundary.
The actual full C_w and all word marks remain, even if a
chosen observation retains only three rail counts.

Native 7→11→17→13 (word 1,1,2) and 9→7→11→17 (2,1,1)
have identical counts (A,V,D)=(2,1,0), same P=16,H=27,
but respectively C=19,29. Normalized contrast -10/16.
This is a direct signed chronological failure of count descent.
The affine carry resolves the ordered valuation word once
n and total A are known, by MC-03's exact inverse and cylinder.
No free universal fourth coordinate follows: the full triple
(P,H,C) is already sufficient for this *affine-word* task,
and still does not identify a seed without its marked payload.
Also a single D arrow always has C=1 even if the exponent
differs (words (3) and (5)); three sector counts plus C alone
does not recover the word. Applying differing words on the
same seed without verifying their domains is not licensed.
All candidate words in the receipt are realized via their exact
dyadic cylinder and checked by the parent's arithmetic map.

### DD-07 — Literal BBP: a four-pole discriminative rank theorem

This is a distinct native fourfold phenomenon, not an
identification of Collatz sectors with the BBP lanes. Let
b=(7,4,3,2), s=(4,-2,-1,-1), and f_j(n)=s_j/(8n-b_j).
The literal authenticated source is r(n)=sum_j f_j(n),
U_0=0, U_n=16U_(n-1)+r(n). Consider explicitly labelled
coefficient alternatives c∈Q^4 with r_c(n)=sum_j c_j f_j(n).
The actual source has c=(1,1,1,1); alternatives are source
mutations, not permissible alterations to the literal source.
Each c induces a one-scalar affine chronological state once
the seed and forcing are fixed. The unknown coefficient family,
by contrast, is four-dimensional.

For any four distinct positive integer clocks n_i, the four
forcing rows M_ij=f_j(n_i) have rank four. Proof: a combination
sum_j c_j s_j/(z-b_j) has a numerator of degree at most 3
over the common denominator. If it vanishes at the four distinct
z=8n_i, the numerator must vanish identically. Multiplying by
z-b_j and evaluating at b_j gives c_j s_j=0, hence all zero.
The same argument for three lanes on three distinct ticks gives
rank three. Any three signed forcing readouts thus leave one
coefficient direction invisible; a fourth such clock eliminates
it. On unwrapped chronological state prefix, G_1=(I-16L)^-1
is invertible with inverse I-16L including the entry anchor.
Thus the rank transfers to consecutive four ticks of exact
states from known entry, or to adjacent state pairs for each
of four arbitrary ticks. Sparse phase-only reports are not
these readouts.

**Explicit virtual pole functional.** Let J be the three
retained lane indices and m the omitted one. Write x_i=8n_i
in increasing clock order, and construct

    u_i = ∏_{j in J}(x_i-b_j) / ∏_{k≠i}(x_k-x_i),
    w_i = u_i/u_4.

All denominators nonzero. The partial fraction identity

    ∑_i u_i/(x_i-z) = ∏_{j in J}(z-b_j)/∏_i(x_i-z)

follows after clearing denominators: both numerator polynomials
have degree at most 3 and coincide at the four x_i. Consequently
∑_i w_i f_j(n_i)=0 for every j in J, while

    ∑_i w_i f_m(n_i)
      = s_m ∏_{j in J}(b_m-b_j) /
        (u_4 ∏_i(x_i-b_m))  ≠ 0.

This is an exact *signed causal discrimination aperture*.
It uses marks and unwrapped Gamma innovations
U_n-16U_(n-1), not fitted Fourier phases. For the original
source at ticks 1,2,3,4 omitting the fourth (-1/(8n-2)),
w=(-1/1015,1053/5075,-153/145,1) and the exact response
is -32/1172325. For any choice of omitted lane the nonzero
residual is obtained. The first three taps alone give zero;
so does any fixed linear combination of them. The authentic
fourth response cannot be supplied by refitting those three
constant coefficients across all four ticks. This is a literal
three-lane span exclusion.

**Hostile alternative.** For training at three distinct ticks
x_i=8n_i, set

    d_j = ∏_{i=1..3}(b_j-x_i) /
          (s_j ∏_{l≠j}(b_j-b_l)).

Then sum_j d_j f_j(n) = ∏_{i=1..3}(8n-x_i) /
∏_j(8n-b_j), by clearing denominators and matching at b_j.
It is zero at all three training marks and nonzero at every
other positive tick. Thus c and c+t*d, t≠0 rational, give
identical three sampled forces, but differ at any fresh fourth.
For the *consecutive initial* three clocks they also yield the
same unwrapped states there; for nonconsecutive sparse clocks
that latter claim does not follow. These are controlled
coefficient-model mutations, not alternative true BBP histories.
At ticks 1,2,3, d=(-51/80,-80,1365/4,-924/5).
For a known fixed source whose coefficient vector is already
authenticated, no unknown coefficient needs identifying;
the fourth-pole theorem concerns the declared competing family.

The code clears a common denominator D for the entire paid
prefix, saves every original signed lane numerator with a
length-framed natural mark, the unwrapped states and winding,
and independently checks the aggregate rational forcing
against duck_bbp and Gamma inversion. The rational readout is
exact; there is no numerical rounding or deletion of carry.
No claim about an additional analytic Gamma pole or a new
physical dimension is made.

### DD-08 — Frontier: what the fourth pole would have to buy

The user intuition survives as a relative theorem: three
constructive sectors may not carry the information needed for
lawful outgoing observational transport, and their missing
direction can have rank exactly one. The virtual pole effect
is the canonical non-descent restriction, with the dynamic
hidden-state seam and memory kernel making it operational.
At each clock its rank and availability are separate questions;
the sign need not be coherent or positive over time.

For Collatz, the next hard problem is a **fixed-origin**
bound on the *actual cumulative* unwrapped primitive/chronological
hidden carry or a lawful adaptive reframe that excludes infinite
nontrivial survival, plus independent exclusion of cycles.
The varying-origin examples disallow cheap uniform finite
closure but do not resolve the fixed-origin budget. Exact
integer reconstruction from one known seed likewise says
nothing about convergence. The cave metaphor concerns the
observer's model error, not a proof that psychological
responses or arithmetic termination must occur.

For Talisman/OT-08, first discriminate *which* four-pole
source model produced the selected finite history (DD-07 pays
this for constant coefficient mutations). Then a separate
theorem must bound the weighted signed selected Fourier
defect on the original-zero orbit as windows grow, with
all conductor births, winding, tail and signed cancellation.
Neither rank, finite skyhook/intertwiner, nonzero residual,
nor source identification implies this long-run estimate.
A complete precisely identified nonnormal orbit is still a
countermodel to such an implication. The previously open
RO-R, OT-08, RZ-R, Collatz and RH endpoints stay open.
No claims about physical ER=EPR or spacetime dimensionality.

For Nous, the analogous hypothesis is a model-selection
criterion: observe the present quotient, execute a lawful
continuation, keep prediction error as a signed marked witness
of a missing representation, propose the least available
refinement separating the conflicting histories, and validate
on fresh continuations. Track source provenance, rank, task
cost and empirical discrimination separately. This is a useful
operational experiment specification, not a new claim of
autonomous learning or a proven cognitive model.

**Next probe.** Compare the exact primitive/chiral successor
refinements on a common fixed-origin aperture with the signed
Gamma/PP kernel from the parent (including the zero marker).
Quantify minimum rank loss and admissible chronological
precision over increasing windows. Test hostile finite
cofactor aliases, long D avoidance, raw/coarse roof mutants
and full four-lane coefficient controls. Seek an actual
fixed-origin upper bound and separate cycle obstruction.
A rank increase that buys only finite distinction is not
evidence of Fourier decay or Collatz completion.

See [claim ledger](CLAIMS.md), [provenance](PROVENANCE.md),
[validation](VALIDATION.md), [raw receipt](RECEIPT.json) and the
[exact implementation](../../../observational_succ/talisman_discriminative_dimension.py).
