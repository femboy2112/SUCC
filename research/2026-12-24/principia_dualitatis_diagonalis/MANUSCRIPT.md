# PRINCIPIA DUALITATIS DIAGONALIS — the address of the obstruction

## Scope and provenance

The proposal is a witness-level reversal, rather than a proof of a known
cardinal inequality by a different name. The base is pinned to main
`08c107e1c8d963841d947a23213c4764640798c1` (PR #1014); no dependency on
unmerged sister branches. The marked reciprocal contract is in
[CUCC](../../../docs/CUCC.md); the older
[EODCS_CausalDescent.lean](../../../formal/EODCS_CausalDescent.lean)
(source_transport_iff_fiber_compatible, observation_pair_universal)
already establishes the classical factorization criterion. The finite
pigeonhole theorem is already in
[EODCS_PositiveCarrierII.lean](../../../formal/EODCS_PositiveCarrierII.lean).
We do not claim those results as new.

Cantor's power-set theorem and F. W. Lawvere,
*Diagonal arguments and cartesian closed categories* (1969, reprinted
2006, [primary reprint](https://tac.mta.ca/tac/reprints/articles/15/tr15abs.html))
are classical antecedents. We rederive the set-level obstruction below
rather than invoke a categorical theorem outside its hypotheses. Novelty
here is the SUCC witness interface and the scope of its carry accounting;
no claim of mathematical priority.

## DDI-01 · Decoder obstruction (CLASSICAL)

Let A be addresses, X realized objects, B a nonempty value alphabet, and
E:X×A→B a total declared evaluation. Let τ:B→B be fixed-point-free.
For a decoder d:A→X, its diagonal target is

    h_d(a) = τ(E(d(a),a)).

Assume the target is realized: D∈X with E(D,a)=h_d(a) for every a∈A.
Then D≠d(a) for every a, with explicit distinguishing coordinate a:
E(D,a)≠E(d(a),a). This is constructive given D, τ and d, with no choice
of distinguishing coordinate. For X=B^A with evaluation, D=h_d;
for arbitrary X realization is a separate axiom, not a consequence of
cardinality or point separation. On A empty, the conclusion is vacuous
as a universal inequality, but D is still outside the empty image.

This is the fixed-point-free special case of Lawvere; no claim here that
all uses of the word diagonalization factor through this interface.

## DDI-02 · Encoder obstruction (PROVED LOCAL, classical set-level logic)

Let p:X→A be an arbitrary total encoder. For each a∈A retain the
entire marked fiber F_a=p^{-1}(a) and its self-coordinate value profile

    V_a = { E(x,a) : x∈F_a } ⊆ B.

Fix b₀∈B and τ as above. Define the explicit anti-singleton selector

    α(V) = τ(b) if V={b}; b₀ otherwise.

It is a set-theoretic function in classical ZF, with no global selection
of an element from each fiber. The weaker required law is simply
α({b})≠b for each b; its behavior on empty or mixed profiles is arbitrary
but declared. Assume the profile diagonal h_p(a)=α(V_a) is realized by
D∈X. At the native address c=p(D), let v=E(D,c). Then

    v = α(V_c) ∈ V_c.

Thus V_c cannot be a singleton. Since v belongs to V_c and V_c is not
{v}, there exists S∈F_c with E(S,c)≠v. In particular

    p(S)=p(D)=c,  S≠D,  E(S,c)≠E(D,c).             (1)

The witness is localized to **its own assigned address** c. This is
strictly more informative than a global non-injectivity statement.
No fiberwise choice function or cardinal inequality entered the proof.
The output may retain the whole nonempty relation of admissible S rather
than choose one; a unique S is neither asserted nor required. Classical
case analysis and existential extraction are used. A finite presented
carrier with decidable evaluations permits executable enumeration; ZF
existence on an arbitrary infinite fiber does not give a terminating
algorithm. If A is empty and p exists, X is empty: realization fails.

**Boolean specialization.** On B={0,1} choose α(V)=1 iff 1∉V, else 0
(the complement of the union bit). Then h_p is exactly

    D = {a∈A : ∀S⊆A, p(S)=a ⇒ a∉S},              (2)

when X=P(A). At c=p(D), if c∈D then D itself refutes membership.
Hence c∉D, while 1∈V_c, and c∈S for a member S of F_c.
The ordered witness has orientations D(c)=0 and S(c)=1, not merely
inequality. An intuitionistic reading of the predicate (2) alone yields
a negative contradiction to injectivity but not the positive existential
witness by double-negation elimination; our positive conclusion is
classical unless decision access is supplied. The general selector also
uses classical decisions about singleton profiles. No countable axiom of
choice is used.

**Closure condition, not hidden cardinality.** For X=B^A all proposed
h_p are realized by definition. For restricted X we demand only the one
specific target for the given p, not closure under arbitrary functions.
An equivalent *local sufficient condition* for (1) is existence of
D with E(D,p(D))=α(V_{p(D)}); global diagonal realization implies it but
is not necessary. The latter condition is not proposed as an independently
proved source theorem. For an injective p, every occupied profile is a
singleton and this local condition is impossible. The source closure
debt is therefore explicit.

## DDI-02b · Quantifier orientation and the signed vacancy seam (PROVED LOCAL)

For Boolean E define the self-test e(x)=E(x,p(x)). Its fiberwise direct
images are q_exists(a)=OR_{x∈F_a} e(x) and
q_forall(a)=AND_{x∈F_a} e(x), using OR(empty)=0 and AND(empty)=1.
These are the classical left and right adjoints to pullback of predicates
along p: q_exists(e)≤u iff e≤u∘p, and u∘p≤e iff u≤q_forall(e),
as follows by applying each inequality to every member of each fiber.

There are therefore **two** anti-singleton diagonals:

    h_minus = 1 − q_exists,    h_plus = 1 − q_forall.

Each independently yields DDI-02 if realized. At their own occupied
addresses the minus witness has bit 0 and a partner with 1, and the plus
witness has bit 1 and a partner with 0. Retain the pair and its signed seam:

| V_a | h_minus | h_plus | h_plus − h_minus |
|---|---:|---:|---:|
| empty | 1 | 0 | −1 |
| {0} | 1 | 1 | 0 |
| {1} | 0 | 0 | 0 |
| {0,1} | 0 | 1 | +1 |

The two bits distinguish all four profiles; the difference alone forgets
the homogeneous value. The full incidence relation is still needed to
recover source multiplicities and identities. At occupied addresses
the seam is exactly the indicator of a locally heterogeneous fiber;
at unoccupied addresses it is a negative vacancy. This is a precise
signed address defect, not a topological hole count.

For finite X,A let P be the incidence map of DDI-04. Its rank is the
number of occupied addresses; dim ker P = sum_{occupied a}(|F_a|−1)
and dim coker P = number of empty addresses. Consequently

    dim ker P − dim coker P = |X|−|A|.

This elementary finite rank identity retains multiplicity, unlike the
Boolean seam which detects only a mixed value profile. If |X|=|A|, each
vacancy is balanced by an excess source count, not necessarily by one
mixed fiber. E constant yields no mixed fibers despite collisions.
This is not a Fredholm claim on an arbitrary infinite carrier.

## DDI-03 · Exact witness reversal with a marked decoder (PROVED LOCAL)

Fix p:X→A and a supplied section s:I→X of p over I=p(X), so p(s(a))=a
on I. No existence of arbitrary sections is assumed. Mark a collision by
the orientation (x,y) with y=s(p(x)), x≠y. There is an exact bijection

    X \ s(I)  ↔  {(a,x,y): p(x)=p(y)=a, y=s(a), x≠y}
    x         ↦  (p(x),x,s(p(x)))
              ←  x.

Proof: if x is omitted then x≠s(p(x)). Conversely, if x=s(b) then
p(x)=b, hence b=a and x=s(a)=y, contradiction. Both composites are
identities. With E, restrict both sides to
E(x,p(x))≠E(s(p(x)),p(x)); they still correspond exactly, retaining the
particular self-coordinate and both values. This restriction is essential:
point inequality alone does not imply a mismatch at that specific coordinate.

For an arbitrary total d:A→X (not necessarily a section), take the
DDI-01 diagonal D and c=p(D). Then the full round-trip receipt is

    (D, c, d(c), p(d(c)), E(D,c), E(d(c),c)).

The last two values differ; either p(d(c))=c (a distinguished collision)
or p(d(c))≠c (address drift). If d is a section over I, the drift is
excluded; if not, an omission need not be a collision with its decoded
representative. This is a local disjunction, not an assumed global inverse.

The bijection is relative to the section. For |F_a|≥2 different sections
give different lists of omitted objects. There is no canonical individual
identification in the absence of a marked section; DDI-02 supplies a
choice-free collision *relation*, not such an identification. In finite
fibers the number of omitted objects is Σ_a(|F_a|-1), over occupied a;
it is not the number Σ_a binom(|F_a|,2) of unordered collision pairs.
For a three-element fiber those counts are 2 and 3. Counting all collisions
as if they were omitted objects is refuted.

## DDI-04 · Native observer descent and signed loss (PROVED LOCAL)

Use actual realized X, chronology or source report p (SUCC), inverse
relation a↦F_a with all marks (FUCC), and the realized incidence
(x,p(x),E(x,a)) (CUCC, with a declared test coordinate).
DDI-02 exhibits a failure of descent at the *coordinate chosen by the
actual encoded datum*: there cannot be a function v:A→B such that
v(p(x))=E(x,c) for every x, since two members of F_c have different values.
This is a witness to the existing kernel-pair criterion, not a new
quotient theorem. The refined report (p(x),E(x,c)) separates this pair;
it is the least common refinement of those two tests, not necessarily
fully separating. Whether the new test is lawful and accessible is owed.

For finite X use the counting vector space with basis e_x and the
unweighted incidence pushforward P e_x=e_{p(x)} (not generally an
isometry). The signed dipole δ=e_D−e_S lies in ker P. The test
φ_c(x)=E(x,c), for Boolean E, pairs with δ as −1 for the orientation
(2). Thus cancellation at the report does not cancel the source witness.
All signed differences in a fiber span the full kernel (choose a local
pivot in each finite fiber, subtract the corresponding sum); its dimension
is |X|−|p(X)|. The transpose P* recovers the whole incidence profile,
not an inverse of P. This preserves the unknown carry as a kernel space,
not as a scalar witness alone.

For a finite probability law μ with each state positive, write
m_a=Σ_{x∈F_a}μ_x and z_x=φ_c(x) real. The exact conditional-variance ledger

    Σ_a Σ_{x∈F_a} μ_x (z_x−mean_a)^2
      = Σ_a (1/m_a) Σ_{x<y∈F_a} μ_x μ_y (z_x−z_y)^2

follows by expanding both sides (sum over any ordering). In particular
one diagonal pair certifies loss ≥ μ_D μ_S/m_c for Boolean 0/1.
This is sharp when the only nonconstant fiber contains exactly the two
witnesses and all other fibers are constant. With no uniform lower mass
bound on these states no uniform positive lower loss follows. There is
no identification with Weil positivity, a physical stress, or spectral
decay of the actual BBP orbit.

## DDI-05 · The zero-origin clock and its completion seam (PROVED LOCAL)

For m≥1 take the actual finite successor clock n=0,…,2^m−1, with
A={0,…,m−1}, E(n,a)=floor(n/2^a) mod 2. Every Boolean word of length m
is realized, uniquely, by n=Σ_a E(n,a)2^a. Any total observer p on this
finite clock into A therefore admits (2). In probe.py the declared
observer is p(n)=n mod m, a coarse chronology report. It retains the
full native index, both distinguishing bits, full profiles, local fiber,
and unwrapped BBP rational states U_n for the two actual indices via
observational_succ.duck_bbp.lifted_orbit. That latter mark is on the
actual source; it is not used to force the collision, nor does this
establish diagonal closure of BBP digit words. Full source chronology
can distinguish points even when a proposed report cannot.

Now take n∈N₀ with the full infinite coordinate domain N₀, p(n)=n,
same E. For each a, bit_a(a)=0 (a<2^a), so (2) gives h_p(a)=1 for all a.
Every finite truncation is realized by n=2^m−1, but no natural number
has that full binary profile. This is the precise counterexample to
unrestricted transfer from finite diagonal closure to infinite source
realization. The full diagonal belongs to the inverse limit of binary
residue reports (the 2-adic integer −1), not the source N₀. No ordinary
collision exists for p=id. This is the same completion seam described
by the objective-observer discussion in CUCC, now with an explicit
diagonal target. Uniform per-coordinate construction does not imply
finite elapsed realization, decidability of a whole fiber, or access to
the infinite completion.

## DDI-06 · Boundary, no-go controls and next dependency cut

- Singleton alphabet (no τ): A=X=B={0}, p=d=id, profile value 0.
  Both maps are bijective; no obstruction. Anti-singleton is load-bearing.
- Identity on the eventually-zero binary words (identified with N₀):
  DDI-05 gives the all-ones missing realization. Cardinal countability
  alone is insufficient and the infinite generalized pigeonhole claim
  cannot be applied to arbitrary enumerable objects.
- DDI-03 drift: A={0,1}, X={00,01,10,11}, E bits in address order,
  d(0)=d(1)=00, D=11, p(11)=0 and p(00)=1. The diagonal omission is
  valid, but its paired decoded object is at a different address.
  The full encoder still has other collisions by DDI-02.
- A finite collision x≠y can be invisible to a declared E (constant
  evaluation), so point inequality does not grant a separating probe.
- With a fixed p and δ, DDI-03 addresses a related decoder, not every
  possible proof or arbitrary algorithm. Generalized pigeonhole is not
  the ordinary finite PHP on an infinite set. A theorem about Set-level
  witnesses is not a proof transformation in a fixed formal calculus.

**Next lamp:** specify a restricted admissible family X, a lawful
p and E, and a realizability or obstruction certificate for the single
profile diagonal h_p (or its local self-coordinate condition), with
source provenance. Either construct a realized mark with a lawful finite
distinguishing test, or produce a finite obstruction to its realization.
Separately investigate continuity/computability of the anti-fiber
operation. For arbitrary infinite p the profile predicate can conceal
an unbounded existential search; no uniform algorithm is claimed.
No arbitrary finite-query procedure can compute h_minus(0) for all
infinite encoders even with constant E=1: on p₀(n)=n+1 it must eventually
stop if total. Modify p₀ at one unqueried index k by p₁(k)=0. All queries
are unchanged but h_minus(0) changes from 1 to 0. Both encoders are
computable; their finite observed transcript is identical. This is a
contact/probe boundary for black-box finite observation, not a theorem
about all symbolic descriptions of p. Equivalently a uniform algorithm
given arbitrary total programs for such p would decide halting by
letting p_M(n)=0 if M has halted within n steps and n+1 otherwise.
The classical halting obstruction is distinct from failed realizability.

Full category-level and proof-calculus dualization remains OPEN; no
implication for the four flagship open problems is asserted.
