# PRINCIPIA TRINITATIS TRIADICAE
## A cubic 3-adic realization, exact word admission and Gamma precision rigidity

**Question (Leah, 2026-12-27).** Can SUCC × FUCC ∼ CUCC be realized natively
in 3-adic arithmetic, with Gamma, Talisman and every carry retained? Here
"native" means a local arithmetic module with genuine addition, scalar
multiplication, congruence and continuous lifted operations, not a claim
that the full marked adelic category is isomorphic to the scalar Z_3.

**Intake.** Main pin `52ae61d28721afcf42dc6316aaab008d1ef2da91` (Ascensio IV,
merge #1137). Read [AG-1](../../../docs/ascensio/README.md),
[AX1–2](../../../docs/ascensio/AFFINE.md),
[AO-1–5](../../../docs/ascensio/OBSERVERS.md),
[CUCC](../../../docs/CUCC.md) and the
[live ledger](../../../docs/ascensio/LEDGER.md).
The current queue explicitly requests partial-word Gamma descent.
The proof below addresses a bounded-word regime, not the unbounded selected
exceptional source. Provenance: OBSERVERS.md blob
`4d1e52360c4d79381cfe283a89f69de72e8d4026`, AFFINE.md
`c6bbc5bf15dfe685499a7d5e683eba3ebd828e15`, CUCC.md
`e4dd620712b2258e421bbe94d6a4be4567d27196`,
ascensio_observers.py `015c2bc6fbae7632e07718a28c95534afbb50c6a`,
cucc.py `86186c2d0d9bc02498674f57b7ca02462954e7fa`, all at the pin.
No archival source or imported assertion was altered. Exact rational
implementations and hostile controls are in
[triadic_realization.py](../../../observational_succ/triadic_realization.py)
and [test_triadic_realization.py](../../../tests/test_triadic_realization.py).

### TT-01 — the arithmetic carrier and its categorical rigidity

**CLASSICAL construction; PROVED LOCAL application.** Let

```math
O=\mathbb Z_3[t]/(t^3-t-1),\qquad
K=\mathbb Q_3[t]/(t^3-t-1).
```

The polynomial has no root in F_3 (at each residue its value is -1).
Thus the cubic reduction is irreducible, and the reduction O/3O is F_27.
By monic division every element has unique coordinates a+bt+ct². The
coordinate module is complete. Every element outside 3O is a unit:
lift its inverse in F_27, then invert the remaining 1+3u by the convergent
geometric series. Each nonzero element is 3^k times a unit, with
k=min(v_3(a),v_3(b),v_3(c)), so O is a discrete valuation ring with
uniformizer 3, fraction field K, and residue degree three. This proves
the desired unramified model without a field oracle.

The coordinate map I:Z_3³→O is a Z_3-linear topological isomorphism and an
isometry for the maximum coordinate norm. At depth d it is an additive
bijection (Z/3^d)³→O/3^dO. Ring multiplication is **not** componentwise:
t³=t+1, t⁴=t²+t. The universal property is that a Z_3-algebra map out of O
is exactly a choice of a root of t³-t-1 in the target. For an arbitrary
Z_3-linear operation on the triples, transport by I and I⁻¹; the result
belongs to End_{Z_3}(O), which is not just multiplication by an O-element.
It is continuous, preserves identities and composition, and has the
same residue-kernel test as its original coordinate matrix. Over K
the same claims hold for Q_3-linear operations.

On marked source categories, preserve the mark and restrict maps to
their realized domains. Conjugation by I on each chart induces a fully
faithful equivalence onto the **transported** chart category, including
witness spans and their pullbacks: forward/backward conjugations are
inverse, and pointwise pairing respects the retained common witness.
This is not fullness into arbitrary K-maps and does not imply a global
topological equivalence of the original three-place carrier.

Three unconstrained scalar rails at depth d have 3^{3d} possibilities.
A scalar ternary stream of depth D can represent all of them injectively
only if D≥3d (pigeonhole); interleaving achieves equality. There is no
additive topological group isomorphism Z_3³→Z_3: any additive isomorphism
induces an isomorphism after quotienting by multiplication by 3, but the
orders would be 27 and 3. O also is not the product ring Z_3³: O has no
nontrivial idempotents while the product has three coordinate ones.
This is the repair of the pure scalar claim. A correlated CUCC subimage
can need fewer digits; its actual cardinality, not a free product,
determines the count.

### TT-02 — realized CUCC and signed carry

**PROVED LOCAL.** On the AX2 positive odd legal path domain with source
and epoch held fixed, the authentic two reports are

```math
S=(L,U,q),\quad F=(L',W,q),\quad
V=2L'-3L,\quad n=5L-3L',
```

with x=2(2^V q+U)+1, y=2(3^n q+W)+1. Keep the common payload, and use the
native `MarkedPath.from_reports` partial inverse on the realized support.
Embed S and F each into K using I. Add the redundant affine element
I(n,V,C), with C=2^V y-3^n x. The witness path is recovered by native
replay from S,F. Compare its independently evaluated C and its ranks
against the redundant element before accepting. Thus this is a
bijection onto the image of the **marked mathematical paths**, not all
triples in K³ and not an authentication protocol for external events.
CUCC remains the common image with its witness, rather than a third
independent state. Realized-image factorization is inherited from AO-1.

For a signed affine action use I(n,V,C) with n,V integers and
C∈Z[1/6], not necessarily integral in O. AX1 composition transports as

```math
(n,V,C)\star(n',V',C')=(n+n',V+V',3^{n'}C+2^V C').
```

The marked raw signed tape remains external when different signed
words induce the same affine action. The positive word is recovered
from exact ranks and carry by AX1 or the native replay. No assertion
that `star` is field multiplication, or that it extends continuously
to arbitrary completed ranks, is made. For instance 3^n cannot be
extended continuously in n∈Z_3 from nonnegative integers: 3^k→0 as
a sequence of ranks, but 3^{3^k}→0 as values, not 3^0=1.
The exact rank, valuation, order and sign thus stay in the journal.

### TT-03 — authentic Gamma conjugation and no free precision

**PROVED LOCAL.** On a finite nilpotent history shift L, AO-2 uses
G_s(ρ,L)=Σ binom(s+k-1,k)ρ^k L^k. For a common direction, shape and scalar
ρ on each of three lanes, linearity gives

```math
I^{\times N}(G_s u,G_s v,G_s w)=G_s I^{\times N}(u,v,w).
```

The group law and inverse follow by conjugating the native identity.
For mixed directions or frame gauges transport the actual coordinate
operators, not a single blind scalar Gamma. This applies to Q_3-vector
histories and, for integral coefficients, O-lanes. The finite rational
probe compares the independently assembled packed convolution against
native Gamma. The authentic zero-origin four-pole forces are

```math
r_j=4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2),\quad
U_j=16U_{j-1}+r_j,\quad
V_j=U_j+r_{j+1}/15.
```

Keep the four signed difference lanes, both endpoint references, and
the past and future operands from AO-2. Pack the three coordinates
(past_i,future_i,V_i) and retain the four signed lanes as a separate
tape. The two native order-one diagrams are checked independently;
mutating two lanes by opposite amounts leaves the sum invariant but
fails the source check. An exact common positive denominator clears
a supplied tape, but it is part of the receipt and may charge the
whole window; it is not known at earlier clocks by fiat. At 3, 16 and
1/16 are units, so infinite operator norm contraction cannot be
inferred from the finite nilpotent proof. A constant infinite future
lane already defeats termwise convergence of order one.

Uniform depth e_i on each packed integral element is exactly that
depth on each scalar coordinate. AO-4's independent-column criterion
and sharp past-shape subgroup 3^B Z_3 therefore survive unchanged
on the full independent integral module. The actual TL depths through
tick 3 are (0,0,1,1); order 3 fails and order 9 passes. The packed
column mutation tests cover each of the three coordinates. Retaining
a fourth signed lane externally and paying its precision costs is
necessary; an alleged four-to-three linear lossless packing contradicts
the analogous rank argument. All results here are finite-window or
one-sided past prefix statements, not proof of a selected infinite
tail estimate.

### TT-04 — Talisman's sharp asymmetric valuation-word aperture

**PROVED LOCAL, bounded-source synthesis of AO-4/AO-5.**
Use the true integer accelerated map y=(3x+1)/2^a, x positive odd,
a=v_2(3x+1)≥1. The endpoint is a ternary unit. Let the reports
be x modulo 3^e and y modulo 3^f, with e,f≥0. Write

```math
d=\min(e+1,f),\qquad
P(d)=\begin{cases}1&d=0,\\2\cdot3^{d-1}&d\ge1.\end{cases}
```

Then these adjacent reports determine precisely a modulo P(d), in the
following uniform sense: the congruence is always recoverable, and every
such report aperture admits legal counterpairs with exponents differing
by P(d). At d=0 there is no nontrivial congruence claimed.

*Proof of recovery.* At d≥1, the left depth suffices to compute 3x+1
modulo 3^d; the right depth supplies the invertible y. Thus 2^a is
known in (Z/3^d)^×. The order is exactly 2·3^{d-1}: modulo 3 it is
two, and v_3(4^{3^j}-1)=1+j by induction using
(1+u)^3-1=3u+3u²+u³ for v_3(u)≥1. The order cannot have a larger
factor since the unit group has 2·3^{d-1} members, and cannot be smaller
by the displayed valuation. The unique discrete-log residue is found
by successive three-way lifting, rather than enumerating the full
period. At d=0 use the trivial residue.

*Sharp legal counterpair.* Compare a and a+P(d), a≥1. If f=d,
use the same seed residue to depth max(e,f,1); the endpoints agree
at the requested depth (also when f=0). If f>d, then e=d-1;
choose integer residue x and set x'=2^{P(d)}x+(2^{P(d)}-1)/3.
This is integral, with difference divisible by 3^e, and
3x'+1=2^{P(d)}(3x+1), so the two next states coincide modulo the
entire right depth. The true seeds can separately be chosen positive
odd with these residues and the native exact-word binary cylinders
modulo 2^{a+1} and 2^{a+P(d)+1}, by CRT (AX2). These are actual
legal tapes, not illegal ambient exponents. They have indistinguishable
inputs, not the same marked occurrence. For uniform equal mask
depths d the comparison also extends by any common legal suffix,
using the full native word cylinder for each word.

Hence for a public bound 1≤a≤A, the sharp worst-case recovery criterion
is A≤P(d). When A=1 the exponent is already known. For A≥2 the least
right depth is d=1+ceil(log_3(A/2)) with d≥1, and the least associated
left depth is d-1. It is sharp since A>P(d) permits a=1 and 1+P(d).
In exact TL-01 notation D_j=lcm_{i≤j} den(15r_i); the earliest
admission of 3^d is the authenticated b(3,d)=τ(3^{d+1}) of AO-3.
In TL-02 an admitted paid mask supplies
p_{3^d}(iota(R_j+x))-p_{3^d}(iota(R_j))=x/3^d mod 1.
At an epoch admitting depth d, query the adjacent state operands
at these two depths, keeping the marks. Exact grid turns decode
the residues. No equation identifies TL's BBP epoch with the Collatz
clock or grants retrospective mask access for free.

| max exponent A | right depth d | first TL epoch |
|---:|---:|---:|
| 1 | 0 (known) | 0 |
| 2 | 1 | 2 |
| 6 | 2 | 7 |
| 18 | 3 | 11 |
| 54 | 4 | 61 |
| 162 | 5 | 92 |

For A≥2, the worst-case cost in TL epochs is Θ(A): the next admissible
P(d) lies in [A,3A) and τ(3^{d+1}) lies between (3^{d+1})/8 and
(3^{d+1}+7)/4. The receipt of both state operands, the bound, turns,
calibration, and source identity are still separate acquisition costs.
This improves AO-4's hidden-exponent congruence by proving the exact
asymmetric price and its sharpness on the legal source.

### TT-05 — word-conditioned Gamma rigidity at the ternary place

**PROVED LOCAL.** Fix a complete positive valuation word w=(a_1,...,a_N)
(or empty word) and consider all legal positive odd seeds with that word.
The reports keep w or recover it via TT-04 with a genuine bound on
each letter. Let e_j be supplied ternary depths, b_i be required
output depths, arbitrary nonnegative integers. Write V_j=Σ_{l≤j}a_l,
u_j=3^j/2^{V_j}. By AX1 the state tape is x_j=u_j x_0+c_j, with c_j
the exact affine offset, and for pairs on the same word
Δx_j=u_j Δx_0. Thus the entire input kernel within the fixed word is
exactly the condition

```math
v_3(\Delta x_0)\ge E=\max(0,\max_j(e_j-j)).
```

For any Q_3-linear matrix A on this tape respecting the declared basis
(in particular the native past or future G_s), define λ_i=Σ_j A_ij u_j.
The output is a well-defined function of the report on the realized
fixed-word source **iff**

```math
E\ge E_* = \max(0,\max_{i:\lambda_i\ne0}(b_i-v_3(\lambda_i))).
```

The output report is equality modulo 3^{b_i} Z_3 in Q_3 (ordinary
residues when locally integral). This convention covers rational shapes
with denominators. If absolute output coordinates are nonintegral,
retain their denominator or report the indicated cosets explicitly.

*Proof.* The above slope identity proves sufficiency. For necessity
take the native least positive cylinder representative and another
seed differing by 2^{V_N+1}3^E. Both are legal by AX2 and their
initial difference has exactly valuation E. The input residues all
agree; a failed row has valuation E+v_3(λ_i)<b_i. No independent
column variation or hypothetical world is needed. The carry cancels
in this same-word **difference**, not in the source tape or its
reconstruction. Source membership and exact outputs still retain it.
For additional finite odd-prime masks, the counterpair can be adjusted
by a product of prime-to-three powers without changing v_3(Δx_0).

This is the rank-one realized-kernel counterpart of AO-4: the folded
slope can cancel, so charging independent columns can overestimate
the input needed. For a native schedule e_i≤i (AO-3, at most one new
ternary digit per tick starting from zero), E=0 and the ternary report
for a known word leaks no seed digit. For past order one with ρ=16,
λ_i=Σ_{j≤i}16^{i-j}u_j is a unit, since only j=0 is a unit. Thus
E_*=max_i b_i: any new output seed digit needs a paid earlier seed
digit even with the word public. For future Gamma at ρ=1/16 and integral
3-adic shape, λ_i has valuation i: coefficients integral and the j=i
term has precisely valuation i. Therefore E_* = max(0,max_i(b_i-i)),
which equals E for the same schedule. A recovered word is not a
recovered seed. This gives an exact dichotomy distinct from the
independent-product shape threshold. Retrospective full-depth masks
can supply the missing seed precision, but cannot be billed as local
chronological reads.

### TT-06 — completion ghosts and global obstruction

**PROVED LOCAL / REFUTED scalar-global identification.** On a fixed
positive word length n and total rank V, the ambient branch composition
is a 3-adic contraction with factor 3^{-n}:

```math
v_3(T_w(x)-T_w(y))=n+v_3(x-y),
\qquad T_w(x)=\frac{3^n x+C_w}{2^V}.
```

It has one fixed point x_w=C_w/(2^V-3^n) in Z_3, since the denominator
is a ternary unit. It belongs to the actual positive odd integer
cycle source **iff** that rational is a positive integer. In that
case denominator and carry are odd, so x_w is odd; the fixed point
equation implies the AX2 terminal cylinder, giving a legal replay
and actual return. Thus the criterion is exact without dropping C_w.
For (a)=(1),(2),(3) the three fixed points are -1,1,1/5 respectively.
Every word closes in the ternary ambient carrier; most such closures
are not thereby integer cycles. On a general fixed word a real
difference scales by 3^n/2^V, which may grow while its ternary norm
shrinks. This refutes the proposal that ternary contraction alone
establishes integer descent or universal capture.

At any ternary depth d and fixed legal word w, the seeds x and
x+2^{V+1}3^d have the same full ternary state report at uniform
depth d but different residues at every prime p≥5 at time zero.
They satisfy the same exact word. Consequently no finite native
3-adic precision can replace an admitted prime-to-three Talisman
mask on the unrestricted integer source, and the residue map mod p
has no continuous extension Z_3→Z/p: take these differences for
arbitrarily large d, for which the residues never agree. A fortiori
the original real coordinate cannot be continuously reconstructed on
this unrestricted ternary chart. A full exact rational code with
declared global provenance can reconstruct all places, but its
ordinary height, denominators and locality are not properties of the
ambient 3-adic completion. Bounded heights repair this: if a signed
integer C lies in [-H,H], depth d gives unique C exactly when 3^d>2H
by the difference/pigeonhole test (AO-5 specialized). For positive
words use the actual AX1 bound C≤2^V(3^n-1)/2 if desired, retain V and
n, and charge the resulting growing depth. That is not a uniform
bound on an unobserved counterexample.

### Claim ledger and next falsification

| ID | Verdict | Receipt and precise remaining debt |
|---|---|---|
| TT-01 | CLASSICAL / PROVED LOCAL | Cubic field reduction proof and all 26² nonzero residue products; coordinate equality and scalar capacity obstruction. Global category equivalence REFUTED in claimed unrestricted topology. |
| TT-02 | PROVED LOCAL | AX2 image, native partial inverse, signed affine carry law; 700 exact finite path roundtrips, independent mutations of payload and carry. External authentication remains open. |
| TT-03 | PROVED LOCAL | Linear conjugation, explicit source and anchor checks, independent coordinate and column controls. Odd-prime infinite reverse Gamma contraction REFUTED on constant tape. |
| TT-04 | PROVED LOCAL | Unit lifting and constructive legal CRT counterpairs for asymmetric apertures. No bound for every selected Collatz exponent is obtained; depth and cost at the required live clock are open. |
| TT-05 | PROVED LOCAL | Exact realized fixed-word kernel and slope-row collision. Bounded word can be recovered at paid apertures; unrestricted hidden words and selected source at causal budget remain OPEN. |
| TT-06 | PROVED LOCAL / REFUTED | All ambient word fixed points exist; (3) gives positive noninteger 1/5. Other-prime alias family at every finite depth; ternary contraction does not imply real descent. |
| TT-07 | OPEN | A native selected-history inequality forcing affordable masks, bounded exact exponent ambiguity, and archimedean carry payment along every remaining exceptional source. |

**Next dogfood round (do not declare closure from TT-01–06).**
Start with ASC-F6/F9's resistant 602 words and their actual ancestor
constraints. For each live prefix, retain the real height and raw
ordered valuations. Compare (A) the ternary completion model allowing
every ambient word, with (B) the globally realized positive-integer
source with the historical Talisman menu and lawful mask acquisition.
Use TT-04 to enumerate exact exponent ambiguity classes before spending
new prime digits. Use TT-05 after a word is genuinely resolved.
Reject if a required output differs within a lawful input fiber;
an unresolved fiber is not an impossible history. Seek a uniform,
source-paid inequality relating the outstanding seed depth E_*-E,
future exponent caps, and signed archimedean carry, or produce two
legal histories defeating that candidate. Preserve the least witness,
its prior visibility, and the exact unwrapped carry. The required
inequality must hold on one selected exceptional source, not on
families resampled at each aperture. π normality, Collatz, the SUCC
RH route and physical realization remain OPEN.

### Reproduction and validation scope

```sh
python -m unittest discover -s tests -p 'test_ascensio_observers.py' -v
python -m unittest discover -s tests -p 'test_triadic_realization.py' -v
```

Source baseline: 15 tests passed; addition: 10 tests passed (including
700 path roundtrips, 340 positive words of lengths 1–4 for fixed-point
replay, 36 asymmetric aperture pairs, and independent exact row
coefficient and collision tests). These are finite checks of paper
theorems, not kernel-checked proofs. Direct Git clone failed TLS
certificate verification in this environment. Pinned source and
dependency modules were retrieved through GitHub's connector, using a
partial local namespace-package checkout for these tests. Full
repository discovery, provenance replay and both foundation probes could
not be run on that partial checkout; no CI pass or merge readiness is
asserted. Run AGENTS.md's four gates on a full checkout before promotion.
