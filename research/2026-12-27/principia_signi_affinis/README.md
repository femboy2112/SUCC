# PRINCIPIA SIGNI AFFINIS
## The root-centered signal, complementary carry and two-place chronological renormalization

Parent: PRINCIPIA CLAUSURAE CHRONOLOGICAE, draft #1138,
`33d6e92d2602227dc24f8488ade5451547027849`.
Native Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
All statements below are about actual marked positive odd paths unless explicitly
labeled formal. The integer in the ball stays fixed during any limiting argument.
Neither complex spectral saturation nor separate local completion is a
termination certificate.

## SA-01. The third renormalizer reveals a bipolar affine convolution

Let O be positive odd integers, T the accelerated map, a=v2(3x+1).
Use k=(x−1)/2, so the ground state is k=0 and the formal negative
fixed point x=−1 is k=−1. For every positive valuation a the full
native law is

    2^a k'       = 3k       + b_a,     b_a = 2 − 2^(a−1),
    2^a (k'+1)   = 3(k+1)   + d_a,     d_a = 2^(a−1) − 1.

Thus b_a+d_a=1. The additive input is not lost but resolved into two
complementary signed lanes. At a=2 the ground lane has no forcing;
at a=1 the growth lane has no forcing. No partition into multiples
of three is required. The signed forcing can be negative; it is not
a positive probability distribution.

A word w=(a_1,...,a_n) has P=2^V, H=3^n and full chronological
carry C, satisfying P x_n=H x_0+C. Define B and D_+ by

    B=(H+C−P)/2,      D_+=(P+C−H)/2,
    P k_n=H k_0+B,   P(k_n+1)=H(k_0+1)+D_+.

The change of frame is invertible on this marked affine carrier:

    B+D_+=C,         D_+−B=P−H.

Inductively, with P_0=1 and all carries initially zero,

    C_i=3 C_(i−1)+P_(i−1),
    B_i=3 B_(i−1)+P_(i−1)b_(a_i),
    D_i=3 D_(i−1)+P_(i−1)d_(a_i).

These are exactly the native causal Gamma convolution
gamma(lane,1,3) of the three indicated input sequences (not an
unrelated gamma function). Its inverse gamma(lane,−1,3)
recovers each input. The seed-marked Affine23 and MarkedPath
realizations commute with these coordinates. The native rho=16
orders ±3/2 preserve the lanes by their reversible convolution,
but fractional order is not itself a legal Collatz word.

Because positivity makes all d_a nonnegative, D_+=0 iff every
a_i=1. B=0 iff every a_i=2: B=0 implies the word is legal at
k=0 by the cylinder proof below, and the only legal word from
the root is repeated 2. Both include the empty word.

For chronologically concatenated words w,v,

    B_(wv) = H_v B_w + P_w B_v

and the same identity holds for C,D_+. Set xi_w=−B_w/H_w. Then

    xi_(wv)=xi_w+(P_w/H_w)xi_v,
    xi_n=−Σ_(i=1)^n P_(i−1)b_(a_i)/3^i,
    k_0−xi_n=(P_n/H_n)k_n.

This is a crossed affine cocycle, not an ordinary additive
valuation statistic. In categorical terms, take the positive
valuation-word monoid with chronological multiplication, acting
by partial maps on O on its legal cylinders. The marked path
category maps functorially into affine maps over S=Z[1/6],
using the above cocycle for the inverse centered maps. On each
nonempty legal cylinder the map retains P,H and the full C.
It need not be faithful on bare words after discarding the
chronological sequence; keep that sequence and source marks.
Translations act in the formal affine group, not automatically
as legal chronology. This is exactly the warning of CC-02.

The third normalization, 3→5→1, corresponds to w=(1,4),
P=32,H=9,C=5,B=−9,D_+=14,xi=1. In k the map is
k↦(9/32)(k−1). Translating the formal source by 1 leaves a
pure dilation of 9/32. Alongside the root loop slope 3/4,
this generates the binary scale in CC-02, with the carry
origin fixed by xi. The actual parallel deck relation in
that packet remains the lawful realization, not unrestricted
integer translation.

## SA-02. Canonical two-place address theorem

For every finite word of positive valuations, define

    U = (−B H^(−1)) mod P,   W = (P^(−1) B) mod H

using least nonnegative residues (zero for modulus 1).
Then all positive odd instances of that word are exactly

    k_0=U+Pq,   k_n=W+Hq,   q∈Z_(>=0),
    PW−HU=B,
    xi=U−(P/H)W.

Proof: H is coprime to P, so the terminal congruence picks
U uniquely. A nonnegative k with that congruence realizes every
prefix: reduce the terminal numerator modulo P_(n−1) using
B_n=3B_(n−1)+P_(n−1)b_a, and invert 3. Iterate. Each prefix
is an integer centered address and its positive odd coordinate
is obtained by dividing a positive numerator 3x+1 by the
specified power of 2. Being odd makes the required valuation
exact. Thus U gives a legal path and an endpoint W'≥0.
If W'≥H, subtracting H from the endpoint reverses the same
word to U−P: the reverse divisibilities follow by subtracting
the homogeneous deck increments 2^(V_i) and 3^i at each stage,
or by the explicit rational formulas. Starting from a positive
odd endpoint, any reverse step (2^a y−1)/3 that is integral
is positive. The resulting contradiction U−P<0 gives W'<H,
so W'=W. Adding q adds exactly the homogeneous deck increments.
Necessity follows from the terminal congruence and positivity.

Equivalently, the positive instances are a free N torsor-like
deck with minimum pair (U,W) (a free transitive translation
action from that minimum, not a group torsor). The universal
property here is the unique least nonnegative lift of the pair
of local congruences with the affine equation; no additional
address coordinates may be selected independently.
The first coordinate says where the legal cylinder starts;
the second says which endpoint cylinder it lands in.

Consequences:

* A word possesses a positive root preimage iff H divides B,
  equivalently xi is integral or W=0. The preimage is then
  unique and its address is xi=U.
* For a fixed actual seed, once P>k_0 the deck index is q=0.
  The remaining endpoint is W, not necessarily zero.
* Appending a=2 leaves xi unchanged; ground padding alone
  cannot convert a nonintegral center into an integral one.
* With P>k_0, an integral center certifies actual root contact,
  not merely existence of a different seed.

Negative control: x=3, w=(1) has k_0=1, P=2, U=1,W=2,
xi=−1/3. Its binary deck is already exhausted but x_n=5.
A second step a=4 restores xi=1 and W=0.

## SA-03. Binary convergence and quantized ternary escape for the SAME orbit

Fix k_0∈N_0 and its actual uncut orbit; let e_n=k_0−xi_n.
The binary observer always has

    |e_n|_2 = 2^(−V_n)|k_n|_2 ≤ 2^(−V_n) ≤ 2^(−n).

Thus xi_n converges to k_0 in Q_2 no matter what the orbit does.
This is not randomness or averaging, and no orbit assumption
is needed. The nonroot alternative has an unavoidable and
opposite ternary cost:

    2^n/(k_0+1) < |e_n|_3 = 3^(n−v3(k_n)) ≤ 3^n,
    e_n ≥ (2k_0+1)/3.

Proof: the largest legal one-step value is a=1, so
k_n+1≤(3/2)^n(k_0+1). If k_n>0,
3^v3(k_n)≤k_n<(3/2)^n(k_0+1).
The exact e_n formula yields the ternary bounds.
Also P x_n=H x_0+C and C≥0. If x_n≥3 then k_n≥x_n/3,
giving the real bound. If root is ever hit, subsequent
k_n=0 and xi_n=k_0 exactly. Once the lower ternary bound
exceeds 1, ultrametricity gives |xi_n|_3=|e_n|_3 because
k_0 is integral. Hence reduced ternary denominators of
the centers grow exponentially on any surviving orbit.

For every nonzero error, full scalar compensation is also
quantized by a product formula:

    |e_n|_infty |e_n|_2 |e_n|_3
       = k_n / (2^v2(k_n) 3^v3(k_n)) ∈ Z_(>=1).

The other-prime part is retained. The homogeneous slope P/H
has mixed product 1, but the affine error generally does not.

**Equivalence theorem (fixed seed):** the following are equivalent.

1. The trajectory hits 1.
2. There is an infinite subsequence of xi_n bounded in Q_3.
3. There is simultaneous binary and ternary convergence of the
   centers along an infinite subsequence (necessarily to k_0).
4. liminf_n 2^(−n)|e_n|_3=0.

Proof: root contact makes all future errors zero; otherwise
the lower bound proves each of 2–4 impossible. This works
against cycles AND escape, without postulating an empirical
distribution of the valuations. It does NOT prove that the
bounded or subcritical subsequence exists.

The all-one formal control has
B_n=3^n−2^n, xi_n=−1+(2/3)^n, and binary limit −1.
The ternary absolute value of these centers is 3^n.
For a positive fixed seed, the maximal consecutive all-one
run has length r=v2(k_0+1) (each such step multiplies k+1 by
3/2). Thus an infinite all-one word is a formal Q_2 address,
not a positive integer counterexample.

## SA-04. Local ternary phase changes in the centered signal

The following is a valuation of centered addresses, not
a classification of starting states as multiples of three.

If a is odd, b_a≠0 modulo 3, so k' is a ternary unit.
If a=2(d+1), d≥0, put t_d=2(4^d−1)/3. Then

    b_a=−3t_d,   2^a k'=3(k−t_d).

The t_d are exactly the root-rail centered addresses.
If k=t_d, the step hits the root. Otherwise

    v3(k')=1+v3(k−t_d).

The even valuation probes an exact distance from the root rail;
the odd valuation resets this particular ternary contact.
The dual growth lane for a=1 increases v3(k+1) by one.
These are causal diagnostics, not independent random samples.
No uniform bound on the chronological lengths of even-contact
chains follows from these formulas alone.

## SA-05. Integral compensation gap in the joint 2/3 observer

Recall J⊆I=(z−1)Z[z], generated additively by actual edge
boundaries, not their formal shifts. S=Z[1/6] is the
localization generated by the affine coefficients, not C.
Take any finitely supported residual r=Σ c_k z^k over S
with augmentation zero. Let

    m_p(r)=max_k |c_k|_p, p=2,3,
    L=m_2 m_3,  E(r)=L² Σ_k |c_k|².

For r≠0 both maxima are powers of their respective primes.
Multiplying by L clears the residual coefficient valuations
at both places; at all other primes the coefficients were
integral already. L may be fractional if coefficients share
integral content. Therefore Lr has exact integer coefficients,
and their sum remains zero. If r≠0 at least one positive
and one negative integer coefficient occur; hence

    E(r)=0 iff r=0; otherwise E(r)∈Z_(>=2).

Define E(0)=0. This is a joint renormalized energy, not a norm
or a triangle-inequality claim. Coefficient normalization is
not division of marked chronological witness costs. Retain
the raw rational chain and its true Gamma/Talisman charges.
The two maxima can be attained at different lanes; requiring
a single lane to realize both is unnecessary.

For fixed integral f∈I, let c be an actual finite S-linear
edge chain and r=f−∂c. E(r)<2 certifies exact equality f=∂c.
To recover integral membership, I/J is torsion-free:
component sums on the actual graph identify Z[z]/J with the
free abelian group on weak components (any two vertices in
one component have a finite signed edge path). Its augmentation
kernel is I/J. Localization is exact and the map I/J→
(I/J)⊗S is injective by torsion-freeness. Consequently
(J⊗S)∩I=J within I⊗S; a zero residual certifies f∈J.
This is a statement about the integer lift, not a claim that
an arbitrary rational chain with zero residual is already
integral coefficient by coefficient. An integral witness can
be extracted via finite component paths on the support graph,
whose exact sums are zero.

**Conditional closure:** if a sequence of actual S-linear
chains has residual archimedean energy tending to zero and
bounded joint m_2m_3, eventual E<2 gives exact membership.
More generally it suffices that the mixed energy have liminf
less than 2. Applied universally to fixed root differences,
this would prove J=I and therefore Collatz. Existence of those
chains remains open.

Adversarial control from CC-01: rational splitting among N
distinct co-terminal copies of k=1 and 0 leaves exactly 2N
coefficients ±1/N. For N=2^u3^v,

    arch energy = 2/N, m_2=2^u, m_3=3^v, E=2N.

Complex compensation tends to zero while exact joint energy
grows. Over unrestricted rationals the two-place claim fails:
(1/5,−1/5) has m_2=m_3=1, E=2/25. Thus the localization is
load-bearing; arbitrary complex division cannot be permitted,
nor can the bound be inferred merely from a finite set of primes.

## SA-06. Native charge admission, tests, and next proof gate

The probe attaches the original Affine23 / MarkedPath history
to the three carry lanes; it runs Gamma orders ±1, rho=3
and the authentic fractional ±3/2 round trip at rho=16.
For the rational splitting controls it keeps the raw signed
edge chain, checks native edge marks and pays a Talisman
bank ((3,2),(7,1)) at epoch 7 to reconstruct each normalized
coefficient under its declared signed bound. This certifies
the finite coefficient read, not a hypothetical global budget.

The same bank reconstructs B=−9 for (1,4), −24 for (2,4),
and 5 for (1,1), under signed bound 24 and modulus 63.
The first two have 3-contact; only the first has 9-contact.
This is a deliberate shallow-aperture mutation control.
No assertion is made that every future 3^n aperture is
admitted at an affordable epoch. Retain all underlying source
marks and the actual bank/exposure costs.

The proof target is now sharply localized: the same marked
binary-convergent centers cannot evade the exponential ternary
escape bound unless the ground state is hit. Find a native
fixed-source Gamma/Talisman estimate giving, along a cofinal
subsequence, ternary cost o(2^n), or a mixed compensation
chain achieving E<2. These are distinct sufficient gates;
no identification of their required cost bounds is presumed.
The root-loop alone, pure shift closure, separate 2-adic
convergence, finite tests, and unrestricted rational averaging
all fail as proofs. The finite adversarial controls in
receipt.json distinguish these failures from legitimate
local contact. No remaining claim is promoted by analogy.
