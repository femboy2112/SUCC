# PRINCIPIA HOROLOGIORUM CONIUGATORUM
## Native 17/19 conjugate clocks, the 2×5 sign-carry, anomalous return, and five-primary compensation

Research-only continuation of PRINCIPIA COMPENSATIONIS TRIPLICIS #1088,
exact commit `37a6c44ff7ea60264baa56984d6ef5d9e1c897a0`. Retain CC-01–09,
CT-01–06 and the literal Talisman P/Q, Euler births, chronological Gamma,
absolute signed carry and completion. No merge or proof of normality.

Question: is 17 more than another auxiliary prime, and does 19 couple
naturally to 2×5? Yes, locally, through a split/nonsplit norm-clock
correspondence; the actual golden point simultaneously reveals a
19-adic precision defect, which prevents naive normalization.
The remaining global compensation is not removed merely by adding ports.

## HC-01. Two native finite-field norm clocks and their exact missing sign

In F_17 use D=−3 (Eisenstein); in F_19 use D=−1 (Gaussian).
Both D are nonsquares, by enumerating nonzero squares. Define
K_p=F_p[i_D], i_D²=D, bar(a+bi_D)=a−bi_D,
N(w)=w bar(w). The entire K_p^* has order p²−1; the scalar
group S=F_p^* has order p−1, and the norm-one torus T=ker N
has order p+1 by cyclicity of finite field units. The two
groups intersect exactly {+1,−1} (scalar norm is the square).
Thus the product S T is the index-two subgroup of square norms.

    p       scalar S      norm-one T     T/{±1}        full K*
    17      C16           C18           C9             288
    19      C18           C20           C10            360

So the author's 19 coupled to 2×5 is exactly the order-ten
quotient C20/{±1}. In the quotient, C10 ≅ C2 × C5 via CRT.
But the original C20 is not C2×C5 by itself: the discarded
sign is an additional binary carry, not a free erased label.
At 17, C18/{±1}=C9, giving the complementary ternary² clock.
The 18-fold norm-one clock at 17 and split scalar clock at 19
are canonically cyclic of the same order (after declared
generator choices, not a unique arithmetic field identification).
The 16 clock is the original hexadecimal radix cardinality.
Also 16≡−1 mod17 (order 2), while 16 has order 9 mod19
(16³≡11, 16⁹≡1 mod19; order divides 9 but not 3).
No arbitrary time-axis equality is implied by matching cardinalities.

**Exact sign-carry reconstruction.** Choose scalar generator s,
norm-one generator g, and η with nonsquare norm. Let q=(p+1)/2.
Every nonzero element uniquely equals

    w = η^a s^j g^k,
    a∈{0,1}, j∈Z/(p−1), 0≤k<q.

Indeed a is forced by the norm square class; after division,
the element is in S T. The kernel of S×T→ST consists of the
two diagonal signs and choosing k in [0,q) selects one of
each pair. Counts 2(p−1)q=p²−1 certify full coverage.
When k+l≥q reduce the norm clock by q and deposit
(p−1)/2 in the scalar clock because g^q=s^((p−1)/2)=−1.
The seam carry η²∈ST is unique, write η²=s^u g^v.
For multiplication of two addresses, define
c=floor((a+b)/2), k0=k+l+cv; then

    a' = (a+b) mod 2,
    k' = k0 mod q,
    j' = j+j_other+cu+((p−1)/2) floor(k0/q) mod (p−1).

(Here j_other is the scalar exponent of the second input.)
This is an exact group law with all carry, not a direct
product assertion. Chosen generators and receipts:

    17: s=3, g=2+4 i_D, η=i_D, η²=s^9;
    19: s=2, g=3+7 i, η=1+i, η²=s g^5.

The proof uses norm and kernel, independently of exhaustive
multiplication checks of all 288² and 360² element pairs.
At 19 a step through the quotient's tenfold boundary changes
the scalar sign; at 17 the analogous boundary is ninefold.

This is genuine local 17/19 twin-centered geometry: the center
18 participates as opposite norm/split clock. It neither
creates future twin primes nor predicts primality by counting
clock degrees. The 2×5 identification is a property of this
declared norm group only.

## HC-02. The authentic golden return and the anomalous 19 lift

Use the inherited rational golden curve E_G:y²=x³−4, point
P=(5,11), and Talisman curve E_T:y²=x³+110x²+5329x.
Both have good reduction at 17 and 19 (cubic discriminants
nonzero; E_T's cubic discriminant is −96²·73⁴).
The exact point counts and return orders are

    p       #E_G(Fp)      #E_T(Fp)    ord(P mod p)    v_p(t([ord]P))
    17      18            24          9               1
    19      19            24          19              2

For 17 x↦x³ is a permutation of F17 so #E_G=18
(count one x for every y, plus infinity); [9]P is infinity,
[3]P=(0,9), so order nine. At 19 direct root counts give
#E_G=19; P is nonidentity hence order 19. The rational
chord/tangent computation of [9]P and [19]P is repeated by
independent chronological addition rather than binary
doubling; the exact parameter t=−X/Y gives residues

    t([9]P) mod 17³ = 4284;  t/17 mod17 = 14,
    t([19]P) mod 19³ = 4693 = 13·19²; t/19² mod19 = 13.

These are exact fraction reductions; full rational parameter
in receipt. No digit fitting. The 19 anomalous order (group order
p) is not the 10-fold norm quotient nor the radix order 9.
Neither curve is identified with the norm torus by order.

On the formal kernel at odd good primes, the invariant
differential log is additive and an isometric bijection
p Z_p→p Z_p (HG-02, coefficient estimate as below).
Since v_p(t(R))=v_p(log R), and P's reduction has exact order m,
for every k≥1

    ord_(17^k)(P)=9·17^(k−1),
    ord_(19^k)(P)=19·19^max(0,k−2).

The second order remains 19 at precision 19². This is a real
missing formal direction compared to the primitive-depth
return at 17. More precisely put R=[19]P, choose the unique
Q∈E_1(Z19) with log Q=log R/19∈19Z19. This exists by
isometry; [19]Q=R. Then T0=P−Q has exact order 19 (its
reduction is P), and its 19 multiples split the reduction
sequence. Thus E_G(Z19) ≅ C19 × 19Z19, with explicit section
T0. The closure of integer multiples of P has coordinates
(a,u)=(n mod19,n) if the second coordinate is log()/log Q
(a unit rescaling of 19Z19). Its closure is the closed
congruence graph a≡u mod19, an index-19 subgroup. Indeed any
19-adic n is the limit of ordinary integers. The defect map
(a,u)↦u−a mod19 is surjective, zero on the chronological P
subgroup. At 19² the whole group is C19×C19 and P generates
only one of the lines. This result is exact local arithmetic,
not an identification of the missing coordinate with the BBP
complementary numerator, which remains open.

## HC-03. Branch seams and normalized native charts

Keep authentic adjacent radicands A_j(n)=(16n−9+16j)²−73,
j=0,1. At 17, 73≡5 is nonsquare and −73/3≡4 is square.
The simple square root c of −73/3 lifts from 2 and
sqrt(73)=c sqrt(−3) in the same unramified quadratic field
used in HC-01. All A_j are units. At 19, 73≡16 is square:
A_0 vanishes mod19 at n=2,11 and A_1 at n=1,10. These four
disjoint residue disks are genuine branch seams, not
arithmetic noise. The lane event n=10 mod19 overlaps one
of these seams (8n−4 multiple of 19); never drop it.

Let ρ_±=(9±sqrt(73))/16 in Z19, with simple Hensel roots.
A_0=16²(n−ρ_+)(n−ρ_−); on either root disk the other
factor is a unit. Thus exactly v19(A_0)=v19(n−ρ_±)
and similarly for A_1 with root ρ_±−1.
For nonzero A=p^v u, keep v, u mod p, square class and both
root signs. If v even and u square the root is scalar; if
v even and u nonsquare unramified quadratic; if v odd
ramified (the two unit square classes distinguish ramified
extensions). No single unit inverse-sqrt chart spans all
four disks. For integer n none of A_j is literally zero
since 73 is not an integer square. The code retains these
exact radicands and signs, and explicitly marks the branch
native chart unavailable; it does not invent a uniform
ramified normalization.

On regular disks the inherited differential series f_m has
v_p(f_m)≥m, since the substitutions n+p z yield factors
1+p·unit·z+p²·unit·z² and binomial coefficients at odd primes
are integral. Its anchored integral coefficients f_m/(m+1)
have valuation at least m−v_p(m+1)≥1 for m≥1, tending to
infinity. The normalized map is a bijective isometry Z_p
by digit lifting; coefficients after 2e terms vanish mod p^e.
For GOLD define the normalized log using t=p^v u and anchor
log([m]P), v=1 at 17, v=2 at 19. The same argument gives
isometry on the specified line: the linear coefficient is
unit and every higher coefficient lies in pZ_p. At 19 this
only maps into the return-depth subdisk p²Z_p, not the
entire pZ_p. The index-p missing return direction is kept
explicitly; do not claim that the native regular chart
recovers it without an extra anchor.

## HC-04. Exact added primary registers with all carry

Use the same actual pair of Talisman rail vertices U_n^W,
W∈{P,Q}, and signed forces r_n^W=U_n^W−16U_(n−1)^W.
For p=17,19 let D be the running maximum denominator depth
of those forces, a the previous primary charge, f the
literal primary numerator at the new depth. Then

    raw=16 p^(D−Dold) a_old + f,
    a=raw mod p^D,
    raw=a+p^D c.

Retain raw, c, f, D,Dold, original signed forces, old charge,
radicand valuations and signs, clock48, clock10, golden
return marks, and n winding. For every row subtract a/p^D
from the parent complementary rail, once per added prime.
The exact new complement is integral at all five primary
places, and reconstructs the complete original rational rails.
The parent 5/11/13 fields, null and birth records are nested
unchanged. This ledger exists even on 19 branch seams; only
the optional unit chart is withheld. For selected estimates
use CT-01's independent signed *lane* deliveries, including
all deep births of 5,11,13,17,19, not the full rail's normalized
coordinate as if it were an additive source phase.

## HC-05. Sharper actual 4/5-primary cancellation

Apply CT-01–03 to S4=(5,11,13,17) and S5=S4∪{19}.
One common chronology modulo L=lcm(48,20,ord_p16) suffices
for all declared phase marks, L=240 for S4 and 720 for S5.
LTE gives s=(2,1,1,1) or (2,1,1,1,1). The exact reduced
conductors Q_p and complete DFT estimates are those of CT-02.

Improve the conservative general exponent for these specific
banks. Low product Q=∏Q_p≤B^(7/4) is CT-02 completion
O(m/√Q+B^(7/8)log B), omit m/√Q on nonshallow untwisted sectors.
For high product preserve the largest conductor, ≥B^(7/(4r)).
Choose H≈B^δ and strides p^floor((1−δ)log_p B) in every
other prime, δ=1/8 for r=4, δ=1/12 for r=5. Each step costs
the exact overlap Cauchy inequality CT-02. At its own step
a designated conductor ≤C B^δ, while the survivor loses
at most C B^δ per foreign step. Hence after r−1 steps survivor
≥c B^(7/(4r)−(r−1)δ), with exponent 1/16 or 1/60,
respectively; zero DC holds. Residual product ≤C B^(1+(r−1)δ)
and completion cost ≤C B^(11/16)log B for r=4 or
C B^(2/3)log B for r=5. Backward Cauchy propagates
a power saving min(δ,previous saving)/2, paying the diagonal.
Thus CT-02 holds with ε4=1/64 and ε5=1/192, uniformly in
actual units and linear twist. (For the constant sector
keep the original term m/√Q.) Tests certify all successive
modular exponent reductions; proof supplies the rate.

The entire literal selected joint conditional product
law CT-03 follows substituting these exponents (including
axis exceptions and actual birth density). One fixed bank,
not growing prime uniformity. CT-04b applies to either bank
using L_B=floor(B^(1−ε_r/2)), width M satisfying
B^(1−ε_r/4)≤M=o(B), and fixed legal time/report periods.
At 19 the pure primary proof is unaffected by the native
chart's branch seam; no invalid dense branch chart is imposed.

## HC-06. Higher-order susceptibility, exact promotion, and the ceiling

For S fixed define Z_S=∏_(p∈S) e(hx_p), where x_p is
the same literal deep source port as before, and V_S by
the exact completed phase z=Z_S V_S. For S⊂T the
cutoffs and lift at shared ports must be identical, so

    V_S = (∏_(p∈T\S) e(hx_p)) V_T.        (HC-1)

This is exact even on seams: the cofactor moves when we
promote more ports. The conditional bin proof CT-04 works
at any fixed rank r, with
D_S=∏_(p∈S)(I−A_p), phase discretization error ≤2π r|h|/K,
and exact conditional product mass discrepancy Δ.
All bounded additive proper-subset interactions cancel
on the comparison measure. Under CT-04b's width/equal-cell
conditions the actual energy H_B obeys

    H_B ≤ (√H_B+η_B)||D_S g_(V_S)||₂
          +η_B+2πr|h|/K+Δ_(B,K,S).       (HC-2)

If H_B→a>0, the rank-r interaction must approach norm
at least √a as K→∞ after the shell limit. In particular
at both r=4 and r=5. This is necessary, not a proof of
energy decay. It excludes all uniformly bounded additive
proper-subset compensation of rank <r under the valid
report partition.

**Exact promotion contrast.** On the ideal product comparison
space, let g_T be the same actual cell conditional mean,
and define C_{T\S} g_T by multiplying each promoted coordinate
by its grid character then averaging over those coordinates.
It is a contraction on L² and annihilates constant terms
in every promoted coordinate. Thus

    D_S C_{T\S} g_T = C_{T\S} D_T g_T,
    ||D_S C_{T\S} g_T||₂ ≤ ||D_T g_T||₂.

The proof is commuting coordinate averages, zero-mean
characters and Cauchy for the averaging operator. For actual
cells one must use the same full product comparison, pay
the bin approximation to HC-1 and Δ; one cannot replace
actual conditional averaging by uniform averaging without
error. This means the old triple response is not erased
by revealing 17 or 19: it is transported to the corresponding
higher-order coefficient. The tests use exact Gaussian
rational grid contrasts (K=2 or 4), preserve empty cells,
and record total mass discrepancy.

**Crucial hostile projective control.** Let countably many
independent uniform port phases X_p and an independent sign
ξ with mean 1/2. For every finite S simultaneously set
Z_S=∏ e(hX_p), V_S=ξ conjugate(Z_S). This is a single
projectively consistent family, not separately optimized
adversaries at each rank; HC-1 holds identically. Every
proper-subset conditional cofactor mean vanishes. Yet
E[Z_S V_S]=1/2, and the pure rank-r contrast norm²=1/4
on the binary grid for every r. Even all fixed-bank product
laws plus exact promotion consistency fail to force
cancellation. No infinite phase product is needed. This is
an abstract countermodel, NOT an alternative BBP source.
It refutes exhaustion merely by recruiting more ports.
Likewise GA-02/CT-05B allows different illegal suffix
restarts for any fixed finite palette, not one legal
zero-origin restart for all primes.

## HC-07. Oriented binary/ternary transport and the 2×5 carry

The author's reading is "binary: is/is not; ternary: was/is/will be."
This can be realized as a finite relative-clock operator, not a
canonical temporal order on either p-adic field. Z_2 and Z_3 do
not have interchangeable digit topology: any continuous group
homomorphism Z_2→Z_3 is zero (the continuous image of a pro-2
group in a pro-3 group is trivial; equivalently its reduction
mod 3^k factors through a finite 2-power group).
The reverse likewise. The legitimate coupled object is the
product of clocks and a *common oriented chronological lift*.

Let Δ=t−n be event clock relative to observer n. Finite binary
address u=Δ mod2^a records a binary state of the clock (not a
physical occupancy theorem). The balanced ternary address is

    Δ = sum_(j=0..b−1) d_j 3^j + 3^b w3,
    d_j∈{−1,0,+1}.

Each trit unique: choose d=(Δ+1 mod3)−1 and divide (Δ−d)/3
repeatedly. The ternary centered representative v has
|v|≤(3^b−1)/2. In that aperture, sign(Δ)=sign(v) and the
leading nonzero trit gives a true orientation (the smaller
trits sum to at most (3^j−1)/2). Outside, the winding w3
is indispensable: e.g. Δ=−5 at depth b=2 has v=+4.
Thus trits can label was/is/will be only relative to the
observer and an unaliased aperture, or with full winding.
Advancing the observer decrements Δ by one, with exact
balanced ternary and ordinary binary borrow; it does not
make the future observed. The joint CRT reconstructs Δ
mod Q=2^a3^b:

    c = u + 2^a ((v−u)(2^a)^(-1) mod3^b) mod Q,
    Δ = centered(c) + Q w.

Only after retaining w, or imposing the centered aperture
−Q/2≤Δ<Q/2, does sign give the full relative chronology.
This is an exact coupled ordinal operator, not a map Q2≅Q3.

**Native carry bridge.** In HC-01, orient the generator g17
of its Eisenstein norm-one group. The quotient order nine
is exactly b=2 balanced ternary; the separate sign is the
twofold layer. The isomorphism of declared cyclic clocks

    g17^k ↦ s19^k

preserves the sign g17^9=−1↦s19^9=−1. In the 19 scalar
CRT address (j mod2,j mod9), adding nine flips the parity
bit while leaving all ternary digits modulo nine unchanged.
At 17 the analogous sign increments the scalar exponent
mod16 by eight, changing its high binary digit without
changing the low three. If t=k mod9 is recentered to v=t−9w3 for balanced ternary,
then g17^k=g17^v (−1)^(floor(k/9)+w3); the centering itself
must pay its sign carry. These are different encodings of
the SAME norm-clock boundary, not separate time advances.

In the 19 Gaussian norm quotient, k∈Z/10 has CRT
coordinates (k mod2,k mod5). A full ten-step wrap contributes
g19^10=−1=s19^9. Therefore a wrap of the 2×5 clock flips
the parity of the scalar 18 clock *without* changing its
ternary² residue. Two such wraps return the sign, the full
period 20. If k is an integer lifted count, the quotient
address k mod10 AND floor(k/10) mod2 must be preserved;
for full chronology keep the complete winding as well.
The parity update, in these declared generators, is exactly
XOR of the old parity with the wrap bit. The same scalar
parity can carry the sign transferred from 17. This is a
precise local 2/3/5 bridge with explicit carry, independent
of any speculative physical interpretation.

The source's actual chronological n supplies a permissible
clock origin; no future information is decoded from residues.
The p-adic completion by itself does not supply a 'was/is/will'
order, and this finite arithmetic bridge does not establish
normality or source-selected temporal independence.

## HC-08. Verdict and next instrument

The 17/19 extension has two genuinely different gains:
(1) exact 16/18 and 18/20 norm-clock geometry, with explicit
2×5 quotient sign carry; (2) the 19-adic anomalous depth-two
return and index-19 missing direction, plus singular 19
Talisman seam marks. The second is a potential discriminator
for absolute ancestry, but no map identifying that defect
with the true selected numerator ridge has been proved.
HC-06 narrows the remaining gate to the five-way signed
cofactor and demonstrates why even unbounded rank alone
is not a solution. To move forward, derive an actual
numerator-to-defect coupling on the predecessor cone and
then bound its signed high-order response, retaining both
the branch seams and analytic continuation. A model forcing
that defect to vanish without a calibrated relation to the
literal numerator would not advance the proof.

TLICA: source contact verified at finite literal rows;
exact arithmetic source map and local clock pathway
resolved; global selected-ancestry pathway remains open;
commitment does not supply evidence. Tools: exact rational
rail replay, finite field enumeration, independent
chord order, modular differencing, mixed contrast controls.
No independent source observations, no growing-bank
uniformity, no global isogeny or physical mechanism inferred.
Base-16 π normality and twin-prime infinitude remain OPEN.
