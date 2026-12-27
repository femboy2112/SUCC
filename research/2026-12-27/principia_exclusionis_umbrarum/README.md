# PRINCIPIA EXCLUSIONIS UMBRARUM
## The carried cyclic cokernel, sharp Talisman exclusion, and the limits of finite adelic visibility

**Question (Leah, 2026-12-27).** Exclude 3-adic ghost cycles through
Gamma, Talisman and global carry rigidity, retaining every carry.
The strongest correct statement has two parts: every *specified*
noninteger ternary cycle has a finite separating odd-prime certificate;
no fixed finite Talisman bank excludes all ghost words, even with
a bounded valuation alphabet, primitivity, and an arbitrary real
floor. The distinction is load-bearing for the selected Collatz source.

**Intake.** Stack on [TRINITATIS TRIADICAE #1146](https://github.com/femboy2112/SUCC/pull/1146),
head `2dcb173b27979f085358af15ee62399107a8f3a3`, itself based on
Ascensio IV main `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
Read [TT-02–06](../principia_trinitatis_triadicae/README.md),
[AX1–2](../../../docs/ascensio/AFFINE.md),
[AO-1–5](../../../docs/ascensio/OBSERVERS.md),
[CUCC](../../../docs/CUCC.md), and the [live ledger](../../../docs/ascensio/LEDGER.md).
Core source blobs at the intake: `marked_affine.py`
`4e12a0cb2e9d629ad4bdccadd143caed407bf146`;
`cucc.py` `86186c2d0d9bc02498674f57b7ca02462954e7fa`;
`ascensio_observers.py` `015c2bc6fbae7632e07718a28c95534afbb50c6a`;
`triadic_realization.py` `9201eda29c4353b2fcf7f79c6caf32e2aeb20dbb`.
No imported or archived source changed. Exact finite probes are in
[ghost_cycles.py](../../../observational_succ/ghost_cycles.py) and
[test_ghost_cycles.py](../../../tests/test_ghost_cycles.py).
The paper arguments below are scoped PROVED LOCAL, not a kernel proof
or a claim of publication priority.

## EU-01 — The carried cyclic cokernel

**PROVED LOCAL.** Work first over the dyadic localization
R=Z[1/2] and a nonempty ordered word w=(a_0,...,a_{n-1}), a_i≥1.
Words are marked affine histories, not unordered collections of
exponents. Let V_i=Σ_{j<i}a_j, V=V_n, and put

```math
D_w=2^V-3^n,\qquad
C_w(b)=\sum_{i=0}^{n-1}3^{n-1-i}2^{V_i}b_i.
```

D_w is nonzero, odd and prime to 3. The signed RHS tape b∈R^n
is retained in its original order. Define the cyclic linear operator

```math
(B_w x)_i=2^{a_i}x_{i+1\pmod n}-3x_i.
```

The map C_w:R^n→R/(D_w) coequalizes the B_w image and zero and
induces an isomorphism

```math
\boxed{\operatorname{coker} B_w\cong R/(D_w).}
```

*Proof.* Starting with x_0, solve forward using
x_{i+1}=(3x_i+b_i)/2^{a_i}; multiplication by powers of two is
invertible in R. Induction gives
2^V x_n=3^n x_0+C_w(b). Thus the cyclic boundary is equivalent to
D_w x_0=C_w(b). If the latter is soluble in R, the recurrence
constructs every coordinate; the converse follows by elimination.
The induced map on the cokernel is injective. Its last coefficient,
2^{V_{n-1}}, is a unit, so the map is onto. Any map killing im B_w
therefore factors uniquely through this quotient. Equivalently,
B_w is equivalent by invertible row and column operations over R
to a matrix with n-1 unit diagonal entries and final entry D_w
(up to units). The same elimination works over R/mR for every
odd m, producing R/(D_w,m), and over Q_3 where D_w is a unit.
The category of presentations includes the actual marked order;
this is a cokernel of a specified linear operator, not an
identification of distinct signed chronological paths.

For authentic accelerated Collatz the forcing is the all-one
tape, and C=C_w(1) is precisely the AX1 affine carry, not a
leading-term surrogate. The ambient fixed point is C/D and the
order of the forcing class in this finite cokernel is

```math
\boxed{q_w=\frac{|D_w|}{\gcd(D_w,C_w)}}.
```

The equality follows since R/(D_w)≅Z/|D_w|Z: 2 is invertible
there. For general dyadic RHS b use its signed C_w(b) and clear
only a power of two (a unit of R); the order is |D_w|/gcd(D_w,c)
for the cleared numerator c. The order characterizes the least
positive scalar annihilating the forcing class, and the least
positive integer scalar making the rational cyclic solution a
dyadic tape. This is not a torsion class in the additive 3-adic
field; it is a finite integral-lattice obstruction that is
invisible after base change to Q_3 or Z_3. The cubic chart of
TT-01 inherits the scalar Q_3 solution and likewise forgets
the prime-to-three cokernel unless the marked integral lattice
is retained.

## EU-02 — Global denominator rigidity of all cyclic rotations

**PROVED LOCAL.** Rotate w one letter at a time and retain the
corresponding carries C_i, indexed so that a_i maps state i to
state i+1. Denote D=D_w. The exact law is

```math
2^{a_i}C_{i+1}=3C_i+D,\qquad C_n=C_0,\qquad x_i=C_i/D.
```

This follows by conjugating the signed affine return map by the
first generator, or by applying the same real rational
fixed-point equation at the next clock. The rank D is unchanged.
As gcd(D,6)=1, multiplication by either 2 or 3 is invertible
modulo every factor of D. Consequently

```math
\gcd(D,C_i)=g,\qquad
\operatorname{den}(x_i)=q=|D|/g
\quad\text{for every }i.
```

All rotations preserve the **same** reduced denominator; at
every p|D they preserve the clipped valuation
min(v_p(D),v_p(C_i)). If p|q then v_p(C_i)=v_p(C_0)<v_p(D)
without clipping. Let z_i=q x_i, an integer. This is a primitive
signed numerator cycle

```math
2^{a_i}z_{i+1}=3z_i+q,\qquad \gcd(z_i,q)=1.
```

The denominator q is the conserved forcing quantum of the scaled
cycle. It is not a hidden change to the original forcing 1.

**Exact classification.** All carries are positive odd. If D<0,
the rational cycle is negative and is not a positive integer
cycle, even if q=1. If D>0 and q>1, it is a positive ghost.
If D>0 and q=1, x_0 is a positive odd integer: D and C are odd,
and the cyclic equation implies the full AX2 binary cylinder
3^n x_0+C≡2^V (mod 2^{V+1}). This cylinder forces exact legal
valuation and oddness at every cut by AX2, so native replay
returns x_0. No claim is made that only the word (2)^n can
satisfy this condition. In particular this classification does
not exclude a genuine nontrivial positive integer cycle.

Simple controls: (1) gives -1, (2) gives 1, and (3) gives 1/5.
The first has no denominator witness but fails positivity.
The last is a 3-adic unit and also 2-adically integral, yet
fails the 5-adic integer lattice.

## EU-03 — Gamma cannot erase the complete carried obstruction

**PROVED LOCAL.** On an n-coordinate tape use the actual
nilpotent-shift Gamma of AO-2 and TT-03,

```math
G_s=(I-\rho L)^{-s},\qquad
s\in\mathbb Z,\qquad \rho=16\ \text{(past)},\quad
\rho=1/16\ \text{(future)}.
```

Here L is the declared *finite chronological* shift, not a
cyclic summation shift. The binomial coefficients are integral,
the scales are units of R=Z[1/2], and G_{-s} is its inverse.
Both preserve all odd-prime congruence kernels (including
nontrivial denominators, understood as Q_p/p^dZ_p cosets
at the appropriate prime). Conjugate the actual
cyclic operator and its full forcing, not just its output:

```math
B'_w=G_s B_w G_s^{-1},\qquad b'=G_s\mathbf1.
```

The induced map of cokernels is an isomorphism, carrying
[1] to [b']; hence its order q is invariant. Likewise the
denominator ideal of the complete rational state tape,

```math
\{r\in R: r x\in R^n\}=qR,
```

is invariant under G_s because applying either G_s or its inverse
preserves R^n. The exact odd part of the lcm of denominators of
G_s x is q. This is the local-to-global Gamma rigidity statement:
an invertible chronological change of frame cannot eliminate
a nontrivial carry obstruction.

To implement it in paid integer masks use the full rotated carry
vector C and form Y=G_s C. With an exact dyadic clearing scale
K=2^k (retained in the receipt), every observation operand
\(K Y_i\) is integral. For an odd aperture m put h=gcd(D,m).
The invertible map K G_s on (Z/m)^n preserves the ideal of
vectors all divisible by h. Thus

```math
h\mid C_0\quad\Longleftrightarrow\quad
h\mid K Y_i\ \text{for all }i.
```

If h∤C_0, at least one full-tape transformed coordinate
detects the same deficit. The authentic TL mask comparison
is applied to D and these supplied integer operands. This
requires a paid nonlocal carry tape with its exact order,
not the availability of all those carries on one chronological
prefix. Integer Gamma shapes were chosen because all odd
places then have a common dyadic-coefficient guarantee.
A rational nonintegral shape needs its own denominator
and inverse budget; TL-01's authentic four BBP lanes and
historical conductor are never replaced by the Collatz tape.

**Hostile scalar collapse.** w=(1,1,2,4,3) has D=1805 and
C_i=(475,1615,3325,2945,665). Every state has denominator 19
but their sum is exactly 5. A one-channel sum sees an integer
and loses the denominator. A full invertible Gamma cannot.
This is a concrete refutation of dropping chronology or
compensating carry by scalar aggregation. The test suite
mutates full tape and transforms in both directions.

## EU-04 — Sharp Talisman ghost-exclusion aperture

**PROVED LOCAL.** For an arbitrary odd modulus m, the exact
kernel condition is

```math
\exists x\in\mathbb Z:\ D x\equiv C\pmod m
\quad\Longleftrightarrow\quad
\gcd(D,m)\mid C.
```

This is the finite cyclic cokernel reduction from EU-01 and
can also be checked by elementary linear congruences. The
remaining forcing class modulo the finite bank has order
gcd(D,m)/gcd(D,C,m). When p|q, the least power p^d rejecting
the **raw** unnormalized constraint is

```math
d_p=v_p(C)+1\le v_p(D).
```

At every smaller power the raw congruence is soluble. For
p∤q there is no obstruction at any power of p. Rotation,
Gamma and retained dyadic clearing preserve this threshold
for the complete tape. Talisman's *historical* conductor from
AO-3, D_T(j)=lcm_{i≤j}den(15r_i), admits p^d at
b(p,d)=first_birth(p,d), with q'=p^{d+v_p(15)} in the formula
for τ(q'). (D_T and the return defect D are distinct symbols.)
All primes of q_w are ≥5. Therefore the earliest exact raw
exclusion epoch, **for the supplied word and the paid masks
on its complete carried operands**, is

```math
\boxed{\tau_{\rm raw}(w)
=\min_{p\mid q_w} b(p,1+v_p(C_w)).}
```

For q_w=1 the prime test never excludes; use the real sign and
legal replay condition. For q_w>1 this epoch is finite. For
a positive ghost, p^{d_p}≤D<2^V, and the TL formula gives
b(p,d_p)≤(5D+1)/4, since the only extra factor possible here
is 5 and τ(h)≤(h+1)/4 for odd h≥5 in the admitted cases.
Thus every fixed ghost is finitely rejectable, with a coarse
rank-dependent bound. This can be enormous.

An observer with the **exact unwrapped** D,C already
possesses g=gcd(D,C); if that global computation has been paid,
divide the entire tape and D by g, retain g in the receipt
and use C_i/g and D/g. These are still signed raw integers,
with gcd(D/g,C_i/g)=1. Then the first separating depth at
any p|q is one:

```math
\tau_{\rm prim}(w)=\min_{p\mid q_w} b(p,1).
```

This is not a free division of residues when the divisor is
not a unit. It is an exact preprocessing of already supplied
global carry and adds a computational/observation debt.
Factorization is also a cost; the reference implementation
uses trial division to enumerate the prime witnesses. Given
a tested historical conductor, gcd suffices for its yes/no
raw exclusion without factoring the return defect.

Concrete witness: w=(1,1,2,4,3), D=1805=5·19² and C_0=475.
Reduced q=19. Raw masks at 19 reject first at depth 2, TL
tick 46; after exact global gcd normalization, depth 1 at
tick 5 suffices. Full Gamma in either direction retains
both thresholds. `MaskReceipt` recomputes the authentic
paired TL turns, including the original-zero conductor
admission and word-tagged operands. An altered turn or early
unadmitted port is rejected. The implementation simulates
mathematical masks, not a record of actual external measurements.

## EU-05 — Every soluble finite shadow has a genuine legal replay

**PROVED LOCAL.** This is stronger than abstract local
solubility. Let m be odd and h=gcd(D,m). If h does not divide C,
no integer path with w closes modulo m. Otherwise let

```math
m'=m/h,\quad r=(C/h)(D/h)^{-1}\pmod{m'},\quad
B=2^{V+1},\quad u=\text{native positive AX2 seed representative}.
```

Use the trivial residue if m'=1. The AX2 legal cylinder is
exactly x≡u (mod B) with 0<u<B; B and m' are coprime. All
positive legal seeds whose actual endpoint y closes modulo m
are precisely

```math
\boxed{
x=x_{\min}+k Bm',\quad k\in\mathbb N_0,\qquad
x_{\min}=u+B((r-u)B^{-1}\bmod m').
}
```

Proof: 2^V(y-x)=C-Dx, and 2^V is a unit modulo m. Intersect
its solved congruence with the genuine binary word cylinder.
The displayed representative lies in (0,Bm') and is the least
positive seed. All such seeds enact the exact word by AX2,
not hypothetical nonlegal arrows. The cyclic finite report is
therefore in the realized CUCC image of paths, although it is
not necessarily in the realized image of exact returns. A
bound H on the original positive integer seed excludes all
these shadows iff the congruence is insoluble or x_min>H.
This is an exact height test, not just an average estimate.

Moreover, on any nonexact such shadow y-x is a nonzero
integer multiple of m:

```math
|x-C/D|=\frac{2^V}{|D|}|y-x|
\ge\frac{2^V m}{|D|}.
```

This is a two-place disagreement cost on one fixed word. It
explains precisely why better local closure can force the
legal source farther away in the real place. For a true bound
1≤x≤H the exact universal estimate

```math
|y-x|\le\frac{\max(|C-D|,|C-DH|)}{2^V}
```

follows by convexity of the absolute affine function.
A bank modulus larger than this upper bound forces every
eligible modular closure to be exact. It does not prove the
height bound, nor grant the bank inside a real causal budget.

Example (3): at modulus 3 the least legal shadow is 29→11,
not a cycle; at modulus 5 there are no legal shadows at all.
Example (1): negative fixed point -1 is globally invalid
and no prime bank excludes it by divisibility alone;
arbitrarily large positive legal shadows exist at each
finite modulus. The sign/height gate is essential.

## EU-06 — Repetition shielding and its exact removal

**PROVED LOCAL / REFUTED raw uniformity.** For a word repeated k
times, put A=2^V, B_0=3^n and
S_k=Σ_{j=0}^{k-1} A^{k-1-j} B_0^j. Exact affine composition,
retaining every carry, gives

```math
D_{w^k}=D_w S_k,\qquad
C_{w^k}=C_w S_k,\qquad q_{w^k}=q_w.
```

At the lattice level the map R/(D)→R/(DS_k) sends [c] to
[S_k c]; it is injective by cancellation and preserves the
order of the forcing class. It need not remain injective
after reduction modulo a fixed m. For p|q, p≥5 and p|D, we
have v_p(S_k)=v_p(k). For completeness: p∤A B_0 and
v_p(A-B_0)>0. If p∤k, geometric summation reduces to
k B_0^{k-1} modulo p. Raising two p-adically close units
to the p-th power increases valuation of their difference
by exactly one: the first binomial term has valuation
v+1 and all later terms have valuation ≥v+2 for p odd.
Decompose k into its unit part and powers of p and iterate.
Thus the precise raw rejection depth changes as

```math
d_p(w^k)=d_p(w)+v_p(k).
```

For a fixed odd bank m, all raw obstructions of w^k are
invisible iff v_p(k)≥max(0,v_p(m)-v_p(C)) for each p|q.
The least such repeat count, in divisibility and numerically,
is

```math
\boxed{
k_{\min}=\prod_{p\mid q}
p^{\max(0,v_p(m)-v_p(C))}.
}
```

Prime powers outside q cannot reject since the complete
primitive forcing class has trivial component there.
Repetition can therefore hide a fixed genuine ghost from
any finite raw bank. EU-05 provides actual legal
word-length-k shadows, not just modular residues.
Primitive word-root extraction (when the exact ordered
word is supplied) undoes the unnecessary repetition.
Exact global gcd normalization removes all repetition
shielding even when a word has no shorter root. It does
not eliminate a genuine prime support not yet admitted.

Control: w=(3) always has q=5. Its raw rejection ticks for
k=1,5,25 are 4,16,79, while the primitive certificate
always costs tick 4. This is an exact obstruction to using
cadence or repeated confirmation as independent evidence.

## EU-07 — Even bounded, primitive, high ghosts can evade any fixed bank

**PROVED LOCAL countertheorem.** For every positive odd integer
m and every real floor H≥1, there is a **primitive** positive
word over the alphabet {1,2}, with a positive noninteger
rational cycle, such that

* every rational cyclic state is >H;
* its denominator q>1 is coprime to m, so every raw and
  normalized finite mask in the bank, even after invertible
  Gamma, permits closure;
* the complete finite cyclic residues can be matched by a
  legal positive odd integer path with all states >H,
  whose final state agrees with its initial state modulo m.

This is a boundary on a uniform finite-bank method, not a
counterexample to Collatz. The proof retains a precise binary
law which excludes the rational candidate from the legal
integer source.

*Construction.* Strip the factors of 3 from m to obtain m_0.
Let L be any common positive period of multiplication by 2 and
3 in the unit group modulo m_0 (L=1 if m_0=1). Choose
n≡1 (mod L), V≡2 (mod L), with n<V<2n, and set

```math
r=2n-V,\quad s=V-n,\quad w=1^r2^s
\quad (r,s>0).
```

Then D=2^V-3^n≡1 (mod m_0), and D is prime to 3, hence
gcd(D,m)=1. The word has exactly one boundary 1→2 on the
cyclic tape, so it cannot be a proper power. The length and
the total rank have not been reduced modulo any clock.

Write α=log_2 3, irrational since 2^a≠3^b for positive
integers a,b. For a prescribed ε=1/(16(H+1)), select
arbitrarily large n,V in those progression classes with

```math
1-2\varepsilon<A=3^n/2^V<1-\varepsilon.
```

Existence uses only irrational rotation density, not
equidistribution estimates. The inequality describes a
nonempty open interval for V-α n in (0,∞). Writing
n=1+Lk, V=2+Lℓ gives V-αn=2-α+L(ℓ-αk).
The fractional parts of αk visit any open arc for arbitrarily
large k: pigeonhole gives a positive q with 0<||qα|| smaller
than the arc length, and successive additions of qα from
any chosen starting point advance by this small step in one
orientation until they sweep the circle, hitting the arc.
Choose an integer ℓ in the translated interval. This
produces the desired difference; n<V<2n eventually follows
from 1<α<2, with r,s both tending to infinity. No quantitative
hitting-time bound is assumed.

For this word, closed-form block dynamics are

```math
T_1^r(x)=(3/2)^r(x+1)-1,\qquad
T_2^s(z)=(3/4)^s(z-1)+1.
```

These are exact affine actions retaining the additive terms.
Put B=(3/4)^s, so their composite is
A(x+1)-2B+1. Its fixed point is

```math
x=\frac{A+1-2B}{1-A}=\frac{C_w/2^V}{1-A}.
```

Since the last letter is 2, the last positive contribution
to C_w/2^V is 1/4. Thus x≥1/[4(1-A)]>1/(8ε)>H.
Also x<2/ε, because A+1-2B<2 and 1-A>ε.
Along the 1-block the states strictly increase; along the
2-block they decrease toward 1, ending at x>H. Hence every
cyclic state exceeds H.

A positive integer executing r consecutive legal 1 letters
must satisfy x+1 divisible by 2^{r+1}, since its r-th state
is odd and x_r+1=(3/2)^r(x+1). For the arbitrarily large r
available above require 2^{r+1}-1≥2/ε. Our rational x is
strictly below this threshold. If it were a positive integer,
EU-02 would force legal replay, contradicting the binary
constraint. Therefore it is nonintegral, q>1, and q|D is
prime to m. This is genuine primitive denominator debt,
not repetition shielding or an unbounded valuation letter.

Finally D is a unit modulo m, so the residue of x=C/D
is unambiguous in the bank. EU-05 finds a positive legal
seed in this residue class and its replay matches every
rational state modulo m, including final return. Increasing
that seed by any multiple of the CRT stride increases every
intermediate state by a positive amount (the slope
3^i/2^{V_i}); thus we may put the legal tape above the same
real floor. We do **not** claim that its heights agree with
those of the rational ghost, or that the legal tape is an
exact return.

*Consequences.* For each fixed Talisman epoch its conductor
is finite and odd, so specialize m to that conductor.
For each fixed real floor, even a uniform cap of 2 on all
valuation letters and primitive-word filtering cannot make
the epoch a universal ghost detector. This does not defeat
the finite-word exclusion theorem EU-04, the known-word
height certificate EU-05, or a genuinely adaptive
source-paid bank. It falsifies **uniform finite-bank + lower
height + bounded alphabet + primitive word** as a sufficient
criterion by themselves. The constructive words and their
bank-evading support depend on the requested m and floor;
this is not one fixed source surviving all epochs.

The bounded exact search `floor_evader` uses no floating
logarithms: n traverses its progression, the next admissible
V is computed by integer bit lengths and congruence, and
the ratio is checked as a fraction. A search returning None
is budget exhaustion, not refutation. Positive calibration:
within the declared length budgets, it found these cases
(each is primitive, all cyclic states exceed the floor,
q>1 and gcd(D,m)=1):

| m | floor | n | r | s |
|---:|---:|---:|---:|---:|
| 1 | 10 | 94 | 39 | 55 |
| 5 | 10 | 453 | 188 | 265 |
| 7 | 10 | 1171 | 486 | 685 |
| 35 | 3 | 2689 | 1116 | 1573 |

The m=5 witness also has a complete actual integer replay
matching every rational state modulo 5. All these probes
use exact rational and integer comparisons. The existence
proof above, rather than finite search, gives the arbitrary
bank and floor quantifiers.

## Ledger / next dogfood round

| Claim | Verdict | Scope, hostile control and next test |
|---|---|---|
| EU-01 | PROVED LOCAL | Explicit cyclic cokernel isomorphism; arbitrary signed dyadic forcing; 3-adic base change kills prime-to-three forcing obstruction. Test reducing marked partial words before forming the quotient. |
| EU-02 | PROVED LOCAL | Global denominator invariant, primitive numerator equation, signed positivity and native AX2 return recognition. Test selected-source additional restrictions on q=1. |
| EU-03 | PROVED LOCAL | Full dyadic Gamma conjugation preserves cokernel and odd denominator; scalar aggregation REFUTED by sum 5 with denominator 19. Rational shape costs separate. |
| EU-04 | PROVED LOCAL | Raw and exact-gcd-normalized earliest admission; each specified positive ghost has finite paid certificate. Need a bound on when the authentic selected prefix can obtain the full carry. |
| EU-05 | PROVED LOCAL | Exact modular solubility iff genuine legal CRT shadow exists, least real seed and signed separation. A known real floor alone cannot pay the missing upper bound. |
| EU-06 | PROVED LOCAL / REFUTED | Repeating a word increases raw debt by v_p(k), primitive denominator unchanged. Raw uniformity refuted by (3)^5 and its bank-general family. |
| EU-07 | PROVED LOCAL / REFUTED | Even primitive high ghosts with letters {1,2} survive arbitrary prescribed finite banks, before binary/real legality gate. No single fixed ghost survives every paid prime. |
| EU-08 | OPEN | Selected-source theorem forcing sufficient paid bank, known signed carry, and true integer-cycle/height closure within authentic chronological budgets. Excluding q>1 is not excluding a nontrivial q=1 cycle; divergence separately open. |

**Next exact target.** Couple TT-04 and TT-05's recovered-word and
seed-depth debit to the essential prime support of q_w and the
actual earlier reserve (ASC-F6/F9). For each resistant selected
prefix, derive a bound on the *least paid* p^d whose mask
kills the cyclic forcing class, or prove that its signed
CRT height requirement exceeds an independently certified
upper height on the same source. The candidate inequality
must survive EU-07 even for exponents bounded by two;
if it uses the committed actual trajectory rather than arbitrary
word data, make that dependence explicit, and use legal
ancestors as hostile controls. Compare normalized-vs-raw
mask costs with the complete carried word and its acquisition
history. Preserve the real-seed bound, common witness and
every lane. Do not charge a future factorization or full
carry as a locally observed primitive. For q=1 a separate
nontrivial positive-cycle exclusion is required, and no
periodic calculation settles a potentially unbounded
nonperiodic orbit.

## Validation receipt

```sh
python -m unittest discover -s tests -p 'test_ascensio_observers.py'
python -m unittest discover -s tests -p 'test_triadic_realization.py'
python -m unittest discover -s tests -p 'test_ghost_cycles.py' -v
```

Pinned Ascensio: 15 tests; pinned Triadicae: 10 tests; new
focused ghost suite: 9 tests, all passed. Controls include
340 exact rotated-word classifications, 108 signed/dyadic
forcing systems, 312 direct finite modular/CRT comparisons,
full Gamma transforms in both directions and mutated
forcing/receipt controls; raw/normalized TL replay;
repeat shielding with least-factor deletion; the four
high-floor witnesses above; and negative and genuine
integer controls. Source modules and parent module/test
blobs were checked against the pinned GitHub identities.
The local environment is the connector-retrieved partial
checkout from #1146 (direct cloning failed TLS certificate
verification at intake). Full repository discovery,
provenance replay and foundation probes remain unrun.
No CI/merge-readiness claim, no main merge, no proof of Collatz,
π normality, RH, or physical realization.
