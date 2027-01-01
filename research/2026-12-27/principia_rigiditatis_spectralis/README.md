# PRINCIPIA RIGIDITATIS SPECTRALIS
## Universal wrappings, the integral chronological augmentation subgroup, and spectral closure

Source-pinned continuation of PRINCIPIA VALENTIAE YONEDANAE, #1138, parent
`a180432fc47ae9717bb13a14548ac7999f5316d4`. Native main:
`52ae61d28721afcf42dc6316aaab008d1ef2da91`. All claims below are on their
declared domains. No claim of Collatz proof, research priority, independent
audit or canonical promotion. See CLAIMS.md and VALIDATION.md.

## 1. Category first: the wrapping precedes the object

Let O be the positive odd integers, T(x)=(3x+1)/2^a(x),
a(x)=v2(3x+1). Lawful generators are marked edges x→T(x), with their
positive valuations, and directed concatenation only on matching lifted
endpoints. The uncut root selfloop contributes zero to the boundary map;
cut it for first-hit chronological replay. Formal inverse arrows belong to
the action groupoid, not to forward chronology.

On the homogeneous real plane the projective matrix

    M_a = [[3,1],[0,2^a]]

gives y=(3x+1)/2^a. Before x is specified the entire ordered product is

    M_w = M_(a_n)...M_(a_1) = [[H,C],[0,P]],
    H=3^n, P=2^V, V=sum a_i.

Appending an a gives C'=3C+P; the carry is retained. These are the native
Affine23 coordinates. On the affine rational chart Z[1/6] the simultaneous
2- and 3-adic integrality condition recovers Z, since the only allowed
denominator primes are 2,3. Positivity and oddness are further conditions.
This is an intersection of preimages under the diagonal embeddings, not
an identification of the full real, adelic and integer spaces.

For a positive finite word, Hx+C≡P (mod 2P) determines one binary
source cylinder; reverse legality follows by peeling the last inverse
as in VY-01. Its least positive representative x_0 gives y_0=(Hx_0+C)/P.
All realizations are

    x=x_0+2Pt, y=y_0+2Ht, t≥0.

For every prefix i the displacement is 2^(V−V_i+1) 3^i t, even.
So every valuation in the ordered word remains exact. These are
different lawful realizations, not one marked history. The 2-adic
and 3-adic displacements are coupled before choosing any realization.
On the three local places the homogeneous Haar factors multiply to 1:
|(H/P)|_∞ |(H/P)|_2 |(H/P)|_3=(H/P)P/H=1. Thus alternating
wrappings alone do not imply irreversible net information loss.

Four small actual pins T1(3)=5,T1(7)=11,T2(1)=1,T2(9)=7 determine
the affine T1,T2. Define D=T2 T1^(-1)=x/2 and G=D^(-1) T1=3x+1,
composition right-to-left. Then T_a=D^(a−1)T1.
D G D^(-1) G^(-1) is translation by −1/2. Conjugating by D^(-1)
gives translation by −1. Together with G this gives dilation by 3,
and with D all 2^u 3^v dilations. Conjugating unit translations by those
dilations and adding gives all Z[1/6] translations. Conversely all
generators lie in that affine group, proving generation exactly:

    Z[1/6] ⋊ (2^Z 3^Z).

This is finite generator rigidity **within the declared affine model**.
Neither finite pins nor the formal translation arrows authenticate a
positive-integer forward cospan.

## 2. Coequalizer and signed root charge

Let F=Z^(O), the free Abelian group on the arithmetic objects. The
edge chain group is free Abelian on actual labelled edges with boundary
∂(x→y)=[x]−[y]. Set J=im ∂. Equivalently F/J is the coequalizer of
the two edge endpoint maps under free Abelianization. It is free Abelian
on the connected components of the underlying graph: component sums
annihilate each boundary, and for any two vertices of one component
a finite signed edge path provides their difference. In a deterministic
functional graph, common future is an equivalence relation containing
each edge, and conversely a common future gives such a path. Thus
root membership is exactly the class of 1. This proof does not require
every component to have a cycle.

Choose the odd address k=(x−1)/2. Identify [2k+1] with z^k, so
F=Z[z] ADDITIVELY. The augmentation ε is evaluation at 1, and

    I=ker ε=(z−1)Z[z],       J⊆I,
    Obstruction = I/J.

Every positive odd seed reaches 1 iff J=I. Even seeds reduce to odd
ones, so this is equivalent to classical Collatz.
The raw labelled histories remain in the chain group/native marked
carrier; Abelianization does NOT claim that their order is recoverable
from the boundary polynomial.

At the small pins 3→5→1, boundary sum is z−1. Hence the *ideal closure*
of J is exactly I, not necessarily J itself. Multiplication by z
corresponds to translating an odd integer by 2. It need not descend
to F/J. The precise translation obstruction is the additive map

    δ: J → I/J,  j ↦ [z j].

δ=0 iff J stable under z iff J=I (use z−1∈J, and multiply repeatedly).
An ideal construction that freely closes J under z proves the ideal
closure, not the missing chronological stability.

### The user's -1 mod z

Put u=z−1. The root-coordinate evaluation z=0 is u=−1, so
u≡−1 mod z. For f=u q∈I,

    f(0)=−q(0),   f'(1)=q(1).

For polynomial f=Σ c_i z^i with Σ c_i=0, the unique quotient q has
coefficient q_k=−Σ_(i≤k)c_i. Thus the coefficients in the basis
z^k(z−1) are the signed flux through adjacent arithmetic cuts.
In particular q_0 is the opposite of the root coefficient.
For an anchored boundary z^k−1, q=1+z+...+z^(k−1): root weight −1,
and each intermediate cut contributes +1. For general f, the constant
coefficient need not be −1; it is −q(0).

Integral Taylor coefficients at u=0 are j_r=f^(r)(1)/r!∈Z
(the binomial transform), j_0=0. Exactly, for finite polynomials,

    f(0)=Σ_(r≥1) (−1)^r j_r.

This gives the requested alternating root evaluation of the full jet.
For a formal infinite u-adic series, substituting u=−1 is NOT generally
defined. Recovering the root charge from truncated derivatives without
a degree/support bound is therefore not legitimate. The ideals (z)
and (u) are comaximal; they are distinct observers, not identical places.

### Dilation operators

For any canonical positive word occurrence with indices k,l above,
the exact ordered history relates all parallel lifts:

    L_w f = z^k f(z^P) − z^l f(z^H),   f∈Z[z].

For monomials f=z^t this is the boundary of the corresponding actual
marked history; telescoping the edges puts it in J. By additivity
all L_w images are in J. Conversely length-one words generate J.
This presents the complete boundary subgroup by weighted polynomial
dilation differences while their affine lifts retain carry. No
unpermitted multiplication by z has been introduced.

## 3. All finite cyclic address quotients are connected (even in the tail)

**Theorem.** For every m≥1 and floor N≥0, take the graph on residues of
k mod m, using all legal edges whose two original indices are ≥N.
This finite projected undirected graph is connected.

**Proof.** Work with odd x mod 2m=2^b q, b≥1, q odd. Let
h=−3^(-1) mod 2^b, the binary hub. For any actual edge x→y, y is
a ternary unit. One may choose a≥b of the parity making 2^a y≡1 mod 3.
The legal inverse s=(2^a y−1)/3 is positive odd and lies in the hub.
Thus x and s share the actual next state y. Every residue is connected
to a hub residue by a projected two-edge cospan.

At the hub, each a≥b realizes all odd-factor maps
F_a(r)=(3r+1)/2^a mod q, with no restriction on r∈Z/qZ. Indeed choose
x by CRT from x≡r mod q and
3x+1≡2^a h mod 2^(a+b). The latter forces exact valuation a and
both x and its actual T(x) in the binary hub. Choose a positive lift.
In particular F_b,F_(b+1) are available on the hub.

Factor q=3^c q_0 with gcd(q_0,6)=1. F_b iterated c times collapses
the 3^c factor (difference multiplied by 3^c / 2^(bc)) and is a
permutation on the q_0 factor. Therefore hub residues with the same
q_0 component are connected. The two induced maps on q_0 are
permutations. Their formal group contains D=F_(b+1) F_b^(-1)
and G=D^(-b) F_b=3r+1. The commutator from §1 and conjugation
give unit translation, which is transitive on Z/q_0Z. When q_0=1
there is only one class. Hence the hub is connected, and so is the
whole finite graph.

Finally any edge x→y of label a admits the simultaneous lift

    x'=x+2^(a+1) m t, y'=y+6m t.

Both indices preserve their modulus m and become arbitrarily large;
a remains exact. Thus *each* projected edge used in the proof can be
paid above any specified N. The two-edge cospans used initially
can also be projected from these lifted edges, even though the lifts
chosen for the two edges may differ. This proves the tail theorem. ∎

Equivalently the image of J_N (generated by edges with both indices ≥N)
under the quotient by z^m−1 is the entire augmentation lattice of the
cyclic group ring, over Z. This follows by signed paths in the connected
finite graph. There is no requirement that consecutive projected edges
have equal original integer lifts. Indeed 3→5 and a sufficiently high
parallel lift of 5→1 can be sewn mod 7 but not on their actual lifted
endpoints. Code retains witnesses and checks native path sewing rejects it.
This is finite quotient connectivity, NOT all-positive rooted density.

## 4. Integral spectral completeness of every monic-polynomial window

**Theorem.** For every monic g∈Z[z],

    J+(g) = I+(g)         as additive subgroups of Z[z].

This includes mixed nilpotent/periodic windows, all integral Taylor
orders, and arbitrary finite-rank monic shift windows. It is NOT the
assertion J=I.

**Proof of the finite-field layer.** First suppose g(1)=0. Reduce mod
a prime p. The monic polynomial remains monic and divisible by z−1.
Factor bar(g)=z^e h where h(0)≠0. In the finite ring R=F_p[z]/h,
z is a unit, so has some finite order m (if h=1 use m=1).
The two factors z^e and h are comaximal. For low coefficient slot
0≤k<e, its actual same-successor rail gives k'≥e and a boundary
z^k−z^k'∈J. Hence any prescribed low coefficients can be matched.

For the remaining augmentation-compatible target modulo h, the tail
theorem §3 says J_e projects onto the augmentation lattice modulo z^m−1.
Since h divides z^m−1 over F_p, this maps onto the augmentation subspace
in R (h(1)=0). In particular it corrects the h component after the low
coefficient matching. Every J_e element has zero coefficients below e,
so the correction does not disturb the low component. CRT gives full
augmentation image in F_p[z]/bar(g). This pays both simultaneous
windows on actual edges, not by assuming independent quotient images
can be joined without a witness.

**Integral lift.** Because g is monic divisible by u=z−1,
A=I/(g)≅Z[z]/(g/u) is finite free Abelian by division by u.
Reduction of A mod p is precisely the corresponding augmentation
subspace (the augmentation splitting of Z[z]/g preserves integrality).
Let L be the image of J in A. The finite-field layer proves
A=L+pA for every prime p. The finitely generated Abelian quotient
A/L is therefore zero: any nonzero free summand or finite primary
summand would give a nonzero quotient by some p. Thus L=A.
For arbitrary monic g apply the result to ug, and project farther
mod g. ∎

### Consequences

- Every integral Taylor window I/u^(d+1) is fully generated, not merely
  its rational span. The older rational Vandermonde proof still works:
  the d×d matrix of orders 1..d at d distinct nonzero rooted indices
  has determinant (product of indices) times the Vandermonde.
  Integral generation requires the stronger tail/finite-field argument.
- In every joint window mod z^e u^(d+1), one may prescribe the low
  coefficients and integral Taylor orders independently, subject to
  augmentation zero. No truncation of carry in the underlying witnesses.
- Every finite-rank shift observer on a finitely generated Abelian
  group sees precisely the augmentation image. More explicitly, any
  additive observation f↦f(S)v where S is an endomorphism of such a
  group has a monic annihilator of S (lift S to an integer matrix on
  finitely many generators, use its characteristic polynomial). The
  theorem applies to that monic quotient.
- Giving Z[z] the additive linear topology with all monic ideals as
  basic neighborhoods of zero, J is dense in I, which is closed since
  I itself is one such ideal. The topology is Hausdorff on Z[z]
  (z^N ideals already separate polynomials), but I/J with the
  quotient topology is indiscrete. Collatz is equivalent to J being
  closed in I. This is a genuine no-go for proving that closedness
  by additional finite monic windows alone.

## 5. Full finite-dimensional complex spectral rigidity

**Theorem.** Let S be any finite-dimensional complex linear operator,
v a vector, and ℓ a linear functional. If the sequence
s_k=ℓ(S^k v) is invariant on every legal Collatz edge (in odd addresses),
then s_k is constant. This does not assume Collatz.

**Proof.** On a sufficiently late tail, Jordan decomposition gives
s_k=Σ_(λ∈Λ) P_λ(k) λ^k with distinct nonzero active eigenvalues and
nonzero polynomials; zero eigenvalues contribute only a finite transient.
Distinct exponential-polynomial sequences are linearly independent
on a tail: applying powers of the shift minus one eigenvalue kills
its polynomial block while acting invertibly on each other block,
so induction isolates them.

Same-successor rail invariance gives s_k=s_(4k+2), since R(2k+1)
has address 4k+2. The right-side nonzero frequencies belong to
{λ^4:λ∈Λ}. Equality of active frequency sets requires this power map
to be bijective on the finite set Λ: a collision would strictly
reduce its size. Every λ therefore satisfies λ^(4^r−1)=1 for some r.
On a cycle of eigenvalues, degrees of P_λ are preserved, and the
leading magnitude gains factor 4^d at every substitution k↦4k+2,
since |λ^2|=1. Traversing the cycle forces 4^(dr)=1, so d=0.
Thus s is eventually periodic (the empty active set means an
eventually zero sequence). Apply the tail finite-cyclic theorem to
its period, using actual edges beyond the transient. It forces all
period values equal. Finally R^j sends every k arbitrarily far into
the tail while preserving s, giving the same constant for every k. ∎

For any finite-dimensional S,v the spans of {f(S)v:f∈J} and
{f(S)v:f∈I} over C are equal, since a separating linear functional
would give a nonconstant invariant sequence. In particular
J_C+(g)=I_C+(g) for EVERY monic complex polynomial g, including
arbitrary complex spectral points and Jordan derivative orders.
The finite-dimensional spectral gap of an observer is not evidence
of exact chronological closure. Infinite-dimensional observers or
additional source-sensitive non-shift-linear operations can behave
differently; no theorem about them follows from this result.

## 6. Retrospective source-height rigidity and hostile controls

For a fixed finite target f∈I, let H_N(f) be the least possible largest
odd address among actual-edge witnesses j∈J with j≡f mod z^N.
(Include both endpoints; use signed integer edge combinations; empty
witness has height zero.) The theorem ensures a finite witness for
every N. These minima are nondecreasing. Then exactly

    f∈J  iff  sup_N H_N(f)<∞.

Indeed a finite exact witness supplies a bound, and if bounded by H,
for N>max(H,deg f) both f and j have degree<N, so congruence is exact.
If f∉J, every such witness for N>deg f must use at least one address
≥N. This restates the global source-height/properness obstruction at
the relation level, not an additional proof of it.

For f=z^k−1, a coefficient-truncation witness uses **at most four
actual edges** regardless of N: move the original x and root 1
laterally along their respective R rails to addresses ≥N. Subtract
the two same-successor cospan differences. Its error is precisely
the difference of the two remote monomials. Thus bounded certificate
length, even uniformly four, is no substitute for bounded original
height. A present observation can ratify a finite marked history via
exact replay; a sequence of coarse witnesses can still move to infinity
and never ratify one fixed source. This is a discriminating lamp.

**Countermodel (not Collatz).** Split nonnegative addresses into two
components, assigning 0..15 to component 0 and then assigning dyadic
blocks [2^j,2^(j+1)) by parity of j. Let each address map to the
previous address of its component, or to itself if least. Components
have roots 0 and 32; each has arbitrarily long consecutive blocks
at arbitrarily large heights. Hence projection of tail edges connects
every finite cyclic quotient, and low coefficients are matched by
paths within components to high addresses. The same proof of §4
gives all integral monic windows, yet the obstruction subgroup is
proper (component difference survives). Any finite initial set can
be kept in the root component by taking a larger initial block. This
explicitly disproves **general** inference of exact closure from
finite windows and finite pins. It does not refute special arithmetic
closure for Collatz, nor does it satisfy the exact Collatz affine law.

## 7. Native Gamma/Talisman port and next theorem

The probes use native Affine23 and MarkedPath to replay selected
original lifts, retain C and chronological exponents, and use native
gamma with orders +3/2 and −3/2 at rho=16 on the exact independent
lanes (source, endpoint, valuation, carry, first integral jet, debt).
This is reversible finite-lane chronology, not a Markov or spectral
closure assumption. The raw ordered word and original marked source
remain separate from the boundary value.

Native Talisman first_birth admits the 3^2 and 7 aperture at epoch 7.
The paired source masks of two actual parallel lifts that differ
by a multiple of 63 agree. Native JointFamily descends the residue
target and rejects the unwrapped target; premature admission rejects.
No unknown value oracle, no merge of source lifts, no assumed infinite
limit of paid apertures. The joint finite quotient certificate is not a
witness that all its edges sew at those original lifts.

**Next actual advance:** an authentic global compensation/reserve
estimate forcing bounded H_N(z^k−1) for every fixed k, or equivalently
a proof that the translation defect δ vanishes in I/J. Use the
mixed-orientation reserve and native Gamma/Talisman to constrain
witness support, not merely its finite polynomial images. Test any
proposed proof against the four-edge escaping witnesses, the alias
mutation, the two-component countermodel and growth-chain controls
of VY-02. No construction of that bound is supplied here.
