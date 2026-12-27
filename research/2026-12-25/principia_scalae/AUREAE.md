# PRINCIPIA CORRESPONDENTIAE AUREAE
## Golden–Gaussian ramification, two-place clock transport, and selected birth-conditioned primary cancellation

2026-12-25. Research-only continuation of [GENESIS ARITHMETICAE](GENESIS.md),
exact parent f13df9a4c6edce7d5d6512b28961cf0a3447dc4c,
tree f72132e420087e7e87e3b299c49ff6d9bd6edb99, draft PR #1061.
**Base-16 π normality remains OPEN.**

### 0. Hole contract

Retain the actual zero-source U_0=0, b=16, α=π/16,
U_n=bU_(n−1)+r_n, G_n=b^nα=U_n+T_n, four signed literal
BBP lanes, actual absolute numerator, H,θ,k,m,c and every birth,
winding, complement, P/Q Talisman and Gamma age. GA-05 supplies
the full adjacent-clock conic correspondence, not a replacement
for the analytic Stieltjes mixture. Its rational comparison phase
is S_C(n)=64/((16n−9)^2−73) with the inherited CNC-12 error.
Use only the same literal arithmetic state; a new chart may
extract more primary fractions but may erase none of the old ones.

Rivals: (i) golden and Gaussian clock identifications persist to
all depths; (ii) they split into a finite torsion part and a growing
relative clock, while actual selected primary characters disperse
against finite clock reports; (iii) such dispersion already implies
full selected cofactor cancellation. AU-01–03 refute (i) and
derive an exact carry-preserving chart. AU-04–07 prove (ii),
including a new density-one 11-primary depth theorem and selected
(not reference-averaged) 5/11 Fourier and conditional estimates.
AU-08 gives an exact critical-resolution obstruction and a stronger
born-envelope countermodel to (iii). AU-09 identifies the remaining
signed residual. We do NOT assert π normality.

Read-only inputs: [GA-01–09](GENESIS.md), [CA-01–07](ABSOLUTAE.md),
[OB-02–05](OLEI.md), [RP-01–04](RESIDUI.md),
[CNC-01–07](CONICAE.md), [CFN-01](COFACTORIS.md);
RV-04–06, [JOINT_PRIMARY](../../2026-12-09/principia_relativitatis/JOINT_PRIMARY.md)
(pinned at exact parent; quinary depth and 3/5 incomplete-sum
method). The independent 11-depth proof and shared-period correction
below are necessary; RV-05's coprime periods cannot just be copied.
No imported papers or claims changed. Classical PNT used only for
the hostile born-envelope control as in GA-02. All local geometric,
group and exponential-sum claims below have elementary derivations.

## AU-01. Five and the ramified golden–Gaussian sheet [PROVED LOCAL]

The user's identities 5=1−(2i)^2=2²+1=2·3−1 give, in F_5,

    2²=3²=−1, 2·3=1,
    g²−g−1=(g−3)².

The roots of the golden polynomial coalesce at g=3=−i for
the orientation i=2; g^(-1)=g−1=2=i.
This is a finite-place identity, not a relation between the
complex number i and the real golden ratio.

In Q(i) the factorization 5=(1+2i)(1−2i) is nontrivial;
the two factors have norm 5, and the two roots ±2 of i²+1
modulo 5 lift uniquely to Z_5 by the simple-root digit
recurrence. In Q(sqrt(5)), 5 instead ramifies: the local
extension K=Q_5(τ), τ²=5, has uniformizer τ, ring
Z_5[τ], residue F_5, valuation v_τ(τ)=1, v_τ(5)=2.
Indeed a+bτ has valuation min(2v_5(a),1+2v_5(b)),
as the two finite terms have opposite parity. In the native
conic extension sqrt(73), 73≡3 mod5 is nonsquare, which
gives the opposite (unramified quadratic) local behavior.
Thus the real/complex interpretations are distinct windows.

Choose i∈Z_5 with i≡2 and i²=−1. The actual selected
algebraic golden sheet φ=(1+τ)/2 factors exactly as

    φ=(−i) ε,   ε=iφ,
    ε≡1 mod τ,  N_(K/Q5)(ε)=1.                 (AU-1)

The norm statement uses φ·φ'=−1, i fixed by conjugation,
i²=−1; conjugation τ→−τ sends ε→ε^(-1).
Also v_τ(ε−1)=1: the scalar i/2−1 has even valuation
at least 2 while the τ coefficient is a unit.
Thus φ cannot equal the Gaussian root at higher precision.
There is a genuinely ramified norm-one unit carry, not
merely a root label. A detector that stores the F_5
identification alone loses this entire conjugate sheet.

## AU-02. Exact same-exponent 5/11 clock transduction [PROVED LOCAL]

At 11 retain GA-06's selected golden root g∈Z_11 with
g≡4, g²=g+1 and the independent radix 16. At 5 use AU-1
without identifying φ with a rational 5-adic scalar.
Compare the SAME operation at both places: two golden
ticks per radix tick. Define

    ρ_5=φ²/16 in K,   ρ_11=g²/16 in Q_11.

Here ρ_5≡−1 mod τ, while ρ_11≡1 mod11. Its square
ρ_5²=φ⁴/256 has v_τ(ρ_5²−1)=1 since
φ⁴=(7+3τ)/2 and the τ term cannot cancel the scalar.
By the binomial expansion for a unit of depth v_τ≥1,
raising to the fifth power raises the depth by exactly two:
the linear term has v+2, all other intermediate terms
have at least 2v+2, the fifth term has 5v>v+2.
A prime-to-5 power leaves depth unchanged; inverses have
the same valuation rule. Consequently

    v_τ(ρ_5^j−1)=0             (j odd),
    v_τ(ρ_5^j−1)=1+2v_5(j)    (j even, j≠0).
    ord_(τ^(2k))(ρ_5)=2·5^k, k≥1.               (AU-2)

At 11 GA-07 gives v_11(ρ_11^j−1)=1+v_11(j),
ord_(11^l)(ρ_11)=11^(l−1). The product two-place
relative clock therefore has exact return

    ord(ρ_5,ρ_11)=2·5^k·11^(l−1).              (AU-3)

We used Chinese remaindering of **chronological exponents**
(the two orders are coprime), not a field homomorphism
between completions of different residue characteristic.
Each allowed pair of relative clock labels has a unique
common exponent modulo AU-3. Retain j, sign parity, the
norm-one ε-sheet, the golden conjugate, the separate radix
states, and their two complementary ratios; this is a
marked two-place correspondence. The modulo-two component
is essential even at quinary depth one. The reduction of
the 5-clock does not have the same golden-square calibration
as 11; the relative carry explicitly corrects it.

Additional finite clock periods: φ has order 4·5^k
modulo τ^(2k) by AU-1 and the same binomial argument;
g mod 11^l has order 5·11^(l−1) (g^5=5g+3,
v_11(g^5−1)=1). Their conjugates have periods dividing
these periods times two. The radix orders are 5^(k−1)
and 5·11^(l−1), respectively. Consequently

    J(k,l)=4·5^k·11^l                          (AU-4)

is a valid common period for these marked local clock
reports and the base chronological residue n mod5^k11^l.
This is a typed finite report; it does not read the
original real analytic completion.

## AU-03. Golden–Gaussian elliptic carry is a signed correspondence [PROVED LOCAL]

GA-05 gives E: Y²=X³+110X²+5329X. Use the short chart
x=X+110/3, y=Y, defined over Z[1/3]:

    E_C: y²=x³+A x+C,
    A=3887/3, C=−2613710/27.

Both v_5(C)=1 and v_11(C)=1, exactly. The primes are
good (GA-05), and A is a unit at both. Modulo 5 and 11
the original short chart specializes to j=1728.
For the 11-place take the unramified quadratic field
with i²=−1; −1 is nonsquare in F_11, whereas i∈Z_5
on the chosen split sheet.

The Gaussian quarter-turn R(x,y)=(−x,iy) is an exact
isomorphism E_C→E_(−C), not generally E_C→E_C.
It carries infinity to infinity, and R²(x,y)=(x,−y),
R⁴=id when the alternating C-sign is retained. Directly,

    y'²−(x'³+A x'+C)=−2C                       (AU-5)

for every affine point of E_C. Thus it is an automorphism
of the respective **special fibers** modulo 5 and 11,
but at p² the SAME equation fails at every affine point
by an exact order-one defect. The marked target with
−C has zero defect at all depths. This proves the
specific lifted quarter-turn obstruction, not a claim
that no other automorphism is possible in a different
coordinate gauge. It does not promote the analytic BBP
remainder into an algebraic curve.

There is a second, exact local identification at 11.
Since −73≡4 modulo 11, the simple root a≡2 lifts
uniquely to a∈Z_11 with a²=−73. Thus sqrt(73)=ia
in the Gaussian unramified quadratic extension: the
conic discriminant sheet and Gaussian sheet are the
SAME quadratic extension there, with nontrivial
conjugation reversing both i and sqrt(73). The golden
quadratic, by contrast, is split at 11. At five the
Gaussian root is already scalar, the golden sheet
ramified and the conic sheet unramified; the latter
two extensions are distinct (opposite ramification)
and their compositum has degree four. These are
explicit local field identities, not transport of a
number between inequicharacteristic residue fields.

All conic square-root sets remain étale in the two places,
since 73 is nonsquare modulo both 5 and 11. For fixed
n modulo p^k the two neighboring conic radicands are fixed
units; lift all their sign possibilities in the unramified
quadratic residue extension by the simple-root recurrence.
The legal set of next-sheet edges depends only on n modulo
p^k. No preferred sign of a real square root is assigned
a modular reduction. The sign choice, previous edges,
actual U_n and Gamma masks remain separate data. Thus
AU-4 is also a period of the **set-valued legal conic
reports** coupled to the golden/Gaussian clock; arbitrary
history-dependent selections need not be periodic.

## AU-04. Density-one actual 11-primary depth [PROVED LOCAL]

We need a native 11-depth estimate, not an artificial
power bank. For p=11, write a_p(n)=v_p(den U_n).
The literal odd denominator envelope gives p^a_p(n)≤8n.
RV-04 supplies 5^a5(n)≈n at every large n.
The 11 analogue of all-row top depth is FALSE (e.g. exact
modular receipts exhibit a vanishing highest digit).
The following elementary nested-birth proof supplies
a strong enough density-one result, independent of
any uniform top digit hypothesis.

Let R=11^d≥55. A depth≥d birth is any clock n with
R|(8n−i) for i∈{7,4,3,2}; four literal lanes, no
coincident births since R>5. A lane of depth≥d
has p-primary character of order≥R because its
weight is one of 4,−2,−1,−1, all p-units. All
other terms are p-shallower. Thus on an epoch between
successive depth≥d events the truth value of
a_11(n)<d (“bad at depth d”) is constant: in the
quotient by p-primary torsion of order <R, recurrence
is multiplication by b, a unit. At an interior birth,
two consecutive adjacent epochs cannot both be bad,
because the nonzero primary jump cannot be cancelled
by a zero incoming value in that quotient. Exact
force and opposite complementary jump are retained.

More precisely, R≡1 or3 mod8. The four arrival
positions in each R-period are n=(mR+i)/8 with m
residue 1,4,5,6 (R≡1) or 2,3,4,7 (R≡3).
The cyclic differences in m are 1,1,3,3 in some
order, and i differs by at most 5. Hence full epoch
lengths lie in [(R−5)/8,(3R+5)/8]. At R≥55 their
max/min ratio is <4. Every full depth d+1 parent
epoch has length≥(11R−5)/8, spans at least three
complete child epochs of depth d, and has endpoints
which are child endpoints. No two interior adjacent
children can both be bad at d. If the parent is
bad at depth d+1, at least floor(N_child/2) of its
children are nonbad at d, and hence at least 1/12
of its length is nonbad at d by the ratio bound.
A good parent is good at every lower depth.

On any shell of B successive clocks within n≈B
let E_d be the count bad at d. The at most two
clipped depth d+1 parent epochs cost ≤22R. Thus

    E_d ≤ (11/12) E_(d+1) + 22·11^d.           (AU-6)

Let λ=log(2+B),
d0=floor(log_11(B/λ^(1/4))),
d1=floor(log_11(B/λ)).
Iterate AU-6 from d0−1 down to d1, using E_d0≤B.
The sum of boundary costs divided by B is
O(λ^(-1/4)), and the retained initial fraction is
(11/12)^(d0−d1).
Put η=−(3/4)log(11/12)/log11>0 (approximately .0272).
Then

    #{n in shell: 11^a11(n)<11^d1}/B
          = O(λ^(-η)+λ^(-1/4)).               (AU-7)

In particular on a density-one set, the exact 11
conductor is ≥B/(11λ) and ≤CB. This is native,
deterministic and quantitative. It is a depth
prevalence result, not equidistribution. The proof in
fact uses only the literal four-lane schedule at
this odd prime, not random numerator independence.
Finite streaming checks use modular p^A U, with
an independent exact Fraction history on short
prefixes, and explicitly retain nonzero bad counts.

## AU-05. Native born 5/11 port and common-age transport [PROVED LOCAL]

Use RP-01's literal lane lift l_(p,v,i) on p=5,11.
Set D5=5^floor(log_5(B/λ)),
D11=11^floor(log_11(B/λ²)) on sufficiently large
shells, with legal finite thresholds otherwise. Define
δ_p(v), P_p^*(n) exactly by RP-01 for these banks.
The cofactor

    C^*=U−P5^*−P11^*

is the ENTIRE remainder, including the original 3-primary
rail, every other prime, low 5/11 degrees, signed force
and integer winding. Its complementary recursion subtracts
both literal deliveries. One may keep the prior ternary
bank separately INSIDE this cofactor, with its opposite
transfer; no 3-information is erased.

Take a CA/CNC high lift q=h·16^d of order B^4,
and actual queried raw clock n=t−J_receiver−d−1≈B.
For the two-port character permit separate integers
h5,h11 with 0<|h_p|≤λ^.01 (or either zero), taking
common unscaled 16-lift and b factor; the physical q
case has h5=h11=h. Write X_p=q b P_p^*(n) for that
physical case. Same-force exact equality

    e(qb U_n)=e(X_5)e(X_11)e(qb C^*(n))

holds at every row. Write P_p=e(X_p) for the born phase (distinguished
from the rational lift P_p^*), and Z_(5,11)=P_5 P_11.
The conic D=e(q S_C(n+1)) is
both 5- and 11-integral, since 73 is a nonsquare at
both places. The complementary depth at p is at
most D_p/p. By RV-04 and AU-7, on good rows actual
deep port orders (after h reduction) satisfy

    Q5 ≳ B/5^v5(h5),
    Q11 ≳ B/(λ·11^v11(h11)),    Qp≤CB.         (AU-8)

Exception fraction is ε_B=O(λ^(-η)+λ^(-1/4)); it is
charged with original weights. There are O(λ²)
union deep birth epochs since each lane visits
D_p multiples O(B/D_p+1) times. A good or bad depth
label is constant on each such epoch (d1>D11 exponent).
Within each epoch the two reduced primary charges
are exactly b^j times their initial value modulo
the respective conductor. At a seam use the original
RP-1 signed delivery, not the previous epoch's charge.

For completeness, the full-degree relative charge
rotation of CA-01 works now in both places. With
A_p=max depth, s_p=max(ceil(A_p/2),log_p(D_p)−1,1),
N_p=p^(A_p−s_p), label ℓ_p=N_p{p^s_p X_p}.
The joint top-grade orbit is the product of the two
finite label groups; it is an actual relative
cyclotomic action when the time grid and other frozen
coefficient orders have their p-parts ≤p^s_p, otherwise
the marked formal action only. Conic and complement
fixed. The 5-grade is nonzero on all sufficiently
large shell rows and 11-grade on the good rows;
the corresponding homogeneous inverse coefficients
vanish by CA-02 separately and jointly on their
support (mask bad 11 cells explicitly). On a good
row each relative phase factor runs through a grid
of odd order N_(p,t)=p^max(0,v_p(Q_p)−s_p).
The joint relative phase sum is uniform on the
N_(5,t)N_(11,t)-grid by CRT, hence its odd Bernoulli
mean-square distance is exactly (N²−1)/(4N²) and
odd Green energy 1/(8N²), per CA-03.
The *same* pair of labels is used across time.

The joint within-epoch grade return is not the product
of the two local periods without a shared factor:
it is lcm(N5/5,5N11/11) when both orders exceed their
small floors. For large good rows N5≳λ/5^v5(h5),
N11≳λ/11^v11(h11), so the return is ≳λ^(2−.02).
CA-04's localized Fejér proof applies by matching
joint grade equality, with O(λ²) birth seams, bad
rows paid and the product return period on good
rows. This is a sharper same-grade collision scale,
not a selected embedding proof. We now obtain a
different, selected cancellation theorem directly.

## AU-06. Selected incomplete 5/11 Fourier cancellation [PROVED LOCAL]

For reduced p-powers Q5,Q11≤C B and respective units
c5,c11 (a trivial conductor 1 contributes constant),
consider on any integer interval I of length L≤B

    f(t)=e(c5 b^t/Q5+c11 b^t/Q11).

Negative chronological direction is identical using
b^(-1) as a unit. At 5 the multiplicative period
is Q5/5 (if a5≥1); at 11 it is 5 Q11/11 (if a11≥1).
The periods share a factor of 5 whenever a5≥2 and
a11≥1. **Naive CRT of the two original periods fails.**

Split the ONE actual time t=5j+r for r=0..4.
Then β=b^5 has v5(β−1)=2, v11(β−1)=1.
For p=5,11 put c_p^depth=2,1 respectively;
write this small depth as c (different from the
unit numerator). On each residue coset the period
at p is T_p=p^max(0,a_p−c). The orbit of β^j is
exactly the additive unit coset 1+p^c Z mod p^a
when a>c: LTE gives its order, equal to this coset's
size, and inclusion is obvious. For a≤c it is
constant. Its normalized cyclic autocorrelation at
lag s is a complete character sum over that coset,
zero unless v_p(β^s−1)≥a−c, i.e. unless
v_p(s)≥a−2c (inequality vacuous for a≤2c).
The number of nonzero autocorrelations in a full
period is ≤p^c. Fourier inversion therefore bounds
every unnormalized DFT magnitude by sqrt(Q_p):
squared magnitude ≤T_p p^c≤Q_p if a>c, and
the constant one-point case is trivial. The mean
is zero if a>c.

On a residue coset, the two periods are now coprime
(5-power and 11-power), so CRT factors the complete
DFT, with a unit relabeling of Fourier modes. Set
Q=Q5 Q11; coset period T=T5 T11 has Q/275≤T≤Q.
The max DFT is ≤sqrt Q and the DC is zero if
Q5>25 or Q11>11. In the zero-DC case remove complete
periods and bound the remaining geometric sums
by standard Fourier completion, yielding for ANY
interval, after joining the five residue classes,

    |Σ_I f| ≤ C sqrt Q log(2Q).                 (AU-9)

For ANY real linear twist e(θt), keep the nearest
Fourier mode of each coset with a geometric-sum cost L
rather than falsely deleting complete periods:
all other modes have cost O(T/j), summing to
O(T log(2T)). Thus uniformly even in shallow cases

    |Σ_I f(t)e(θt)| ≤ C[L/sqrt Q + sqrt Q log(2Q)].
                                                       (AU-10)

Here and below constant factors include the five
cosets. Formula AU-10 retains the exact potential
constant sector when both ports are shallow.

For Q≤B^(5/3), AU-10 gives L/sqrt Q+O(B^(5/6)λ).
If Q>B^(5/3), both Q_p≫B^(2/3). Use the RV-05
single averaged van der Corput step on the
zero-extended interval with stride L5=5^floor((2/3)log_5 B)
and H=floor(B^(1/3)). Its outer support is ≤2B+O(1).
A nontrivial lag jL5, 1≤j<H, differences θt into
a constant and yields again a 5/11 chirp with
Q'_5=5^max(0,a5−1−v5(jL5))=O(B^(1/3)).
Since 5|L5, Q'_11=11^max(0,a11−1−v11(j)),
at least Q11/(11 j)≫B^(1/3) and at most C B.
Thus Q'_11>11 for large B, product Q'≤C B^(4/3).
The AU-9 complete-average-zero estimate is
O(B^(2/3)λ) for each overlap; the averaged
Cauchy diagonal is O(B/H). The square bound
is O(B^(5/3)λ). Hence uniformly,

    |Σ_I f(t)e(θt)|
       ≪ L/sqrt Q+B^(5/6)λ.                   (AU-11)
    |Σ_I f(t)| ≪ B^(5/6)λ
       if Q5>25 or Q11>11.                     (AU-12)

The second holds by AU-9 in the small-product
branch and the same large-product estimate.
This is an estimate at the actual complex embedding
for ALL unit initial charges, not an average over
relative Galois labels. No sampling, independence,
global periodic completion of a high-conductor
incomplete interval or shifted birth seams assumed.

## AU-07. Selected conditional native mixing at growing correspondence resolution [PROVED LOCAL]

Use AU-05's actual forward ports on the B-row
chronological shell. For both harmonics nonzero
in the stated range on a good epoch, consider
the lag derivative at a positive integer Δ<B.
If its two reduced conductors are BOTH shallow
(≤25,≤11), then by LTE and the order of b modulo 11,
for all sufficiently large B the lag must be
divisible by both 5^(a5−3) and 11^(a11−2)
(and by 5 when the 11 part really reduces).
Their product is ≳ B²/λ^(1+.02), greater than B.
Thus EVERY such lag is nontrivial for AU-12.
The same-epoch derivative sum is O(B^(5/6)λ).
We never apply this formula across a birth.

Let P be the orthogonal conditional expectation on
cells specified by the entire birth-epoch label
and chronological residue modulo any integer J_c≥1.
For a good epoch of length m≥2J_c, each cell has
≥m/(2J_c) entries. With normalized B-row norm,
expand its squared cell sums by lags Δ=J_c,2J_c,...
The diagonal costs ≤2J_c/B per epoch. Offdiagonal
cost ≤C B^(-1/6)λ per epoch by AU-12, as there
are ≤m/J_c positive lags. For m<2J_c use the
original mass m/B≤2J_c/B. Bad epochs retain their
mass. Summing O(λ²) epochs proves

    ||P [e(X5+X11)]||₂²
        ≪ λ² J_c/B + B^(-1/6)λ³ + ε_B.         (AU-13)

Here X_p may use separate nonzero harmonics, including
negative and unit-divisible values in range. Axis
characters obey the same bound with an additional
O(J_c/Q_min) term: for a single p the shallow
lag is divisible by p^max(0,a−3) at 5 or
p^max(0,a−2) at 11. In a cell the count of
such positive lags≤m/lcm(J_c,p^max(...)); with
the trivial bound m this contributes at most
C(m/B)·J_c/Q_min on that epoch. All other
lags use AU-12 with the other conductor 1.
Here Q_min≳B/λ^(1+.01) so this extra tends to zero
whenever λ² J_c/B→0. The zero character is not
claimed to cancel.

Take the finite golden/Gaussian/elliptic joint clock
report AU-4, and the actual birth-epoch partition.
That report is a function of the chronological
residue modulo J(k,l), with all legal sheet choices
kept as a set. Any coarsening of the (epoch,residue)
partition has smaller conditional projection norm.
Consequently, for ANY increasing depth schedule with

    4·5^k·11^l λ²/B → 0,                       (AU-14)

all its nonzero fixed two-port Fourier harmonics
have asymptotically zero selected conditional power,
including the axes. By finite approximation of
continuous torus tests by trigonometric polynomials,
this gives a conditional two-primary Haar law
in the averaged-cell L² sense; the actual
conditional law of the completed phase is a
different question. A selected sign path may carry
more information than the set of legal edges, so
we do not condition on it without further analysis.

**Gamma and actual low-band consequence.** The same
selected lag bound applies globally to short common
ages after deleting only boundary-crossing pairs
with original cost O(M λ²/B) for ages <M and
charging bad-depth rows plus their O(Mλ²/B)
seams. With any common nonnegative actual
normalized Gamma weights w_j supported on M,
sum weights=1, this gives

    ||Σ_j w_j S^j Z_(5,11)||₂²
      ≤ Σ_j w_j²+C[B^(-1/6)λ³+ε_B+Mλ²/B],    (AU-15)

where Z_(5,11)=e(X5+X11) is the joint phase vector,
S the diagnostic cyclic shift; retain the missing Gamma
tail separately (RP-03). For RP's normalized
fleet with M→∞ and Σw²=O(1/M), the RHS tends to zero
for polylogarithmic M. Alternatively use uniform
short ages for a low-band deletion: if Π_K is
supported in |k|≤2K, on that support
||S^j Π_K−Π_K||≤4πjK/B. Thus for any K=o(B) choose
M→∞ slowly with M K/B→0 and Mλ²/B→0.
The selected pure two-port low Fourier mass tends
to zero. This does NOT bound the ridge on the
full product Z_(5,11) C or D Z_(5,11) C with adaptive C.

**Partial inverse test with matched conic.** To
make the selected result useful at the actual
quadratic jet, take arbitrary constant integer
inverse multipliers k5,k11, quadratic p_2(t) with
real coefficients, and the near-conic comparison
from OB-05 (|a−μ|<B^(-1/4), bounded d).
The residual coefficients h(1−k_p) may be zero;
do not drop their valuations. Uniform good-row
lower bound for the largest surviving effective
conductor is, up to a fixed constant,
R=max(1,B/5^v5(h(1−k5)), B/(λ·11^v11(h(1−k11)))).
As usual division by the infinite power gives zero.
Suppose R→∞. On same-epoch distinct age lags
1≤Δ<M=min(floor(sqrt R),floor(B^(1/12)))
the derivative product Q' is at least c R/M:
v_p(b^Δ−1)≤1+v_p(Δ) at both primes (at 11
if 5∤Δ the valuation is zero). The quadratic
derivative is a linear twist. AU-11 yields an
epoch sum bounded by C[L sqrt(M/R)+B^(5/6)λ].
After summing O(λ²) epochs, with bad and seam
costs explicitly paid, the common-age averaged
Cauchy argument of OB-05 gives on the FULL shell

    |E e(q(S−S_c)+p_2) P_5^(1−k5) P_11^(1−k11)|
      ≪ (1/M+sqrt(M/R)+B^(-1/6)λ³+ε_B
          +Mλ²/B)^(1/2)+M B^(-1/4)+M/B
          + exp.error.                         (AU-16)

The analytic S and S_c are evaluated at n+1, with n
the raw cofactor clock. The mismatch bound
|(q(S−S_c))'|≤C B^(-1/4)
is FOL-07b/OB-05 on the stated near-conic region;
discard only the paid phase shift and endpoint error.
When using an exact rational S_C instead of analytic
S, the inherited CNC-12 O(1/B) error must also be
paid. For R bounded use trivial bound; the estimate
does not cover a far-conic arbitrary comparison.
Thus actual selected coherence against this comparison
class requires simultaneous full-depth compensation
up to the stated 11-density loss: it cannot be
generated by a surviving arbitrarily slowly growing
uniform residual conductor. It is NOT a theorem
that the instantaneous cofactor receiver belongs to
this comparison class.

## AU-08. The two necessary boundaries [PROVED COUNTERTHEOREMS]

**Full-resolution conditioning.** AU-3's pair of
relative clock reports has exact joint period
P=2·5^k·11^(l−1). If P≥B, these labels are
injective on B successive absolute query indices.
Conditioning on that exact pair alone then has
singleton fibers and every unit-modulus vector,
including the authentic phases, has conditional
L² power exactly one. So no theorem of the form
AU-13 can hold uniformly through full depths.
AU-14 is an explicit report-resolution condition,
not a license to discard deeper information. Store
the entire carry; do not give an alleged low-
complexity predictor a time-reconstructing encoding.
This is a categorical distinction between a marked
state and the fiber quotient a predictor uses.

**Same-force born-envelope obstruction with 11.**
Strengthen GA-02 by taking its Q=M_s stripped of
3,5 AND 11 (all powers). The PNT capacity estimate
is unchanged since this removes O(log B) logarithmic
height. The same exact odd-floor restart at the
first raw shell clock has δ_n=b^(n−s)δ_s, U'_n=U_n+δ_n.
All suffix raw envelopes and forces match, including
every 3/5/11 primary component (the difference is
unit-integral at those places), the elliptic and
golden clock reports are identical, and taking the
same difference on both Talisman rails from the cut
preserves their original null differences there.
The entire shell locks to completed phase zero
within O(B^−2), even though its actual primary
characters obey precisely the same selected
AU-13/15/16 tests. Every one of our three prime
banks and all clock geometries can therefore coexist
with full identity concentration. The absolute
odd-numerator predecessor audit GA-01 rejects it
exactly at the previous clock; it is NOT an
alternative true zero-origin history. This refutes
deducing full selected normality from the above
primary cancellation and local geometric reports,
even with authentic suffix denominator envelopes.

## AU-09. The remaining signed selected receiver [OPEN]

The real advance is an intrinsic 5/11 **selected**
cross-primary cancellation theorem on the literal
born carrier, with finite-depth golden/elliptic
conditional reports, joint Gamma age support and
arbitrary near-conic quadratic inverse tests.
It uses the actual initial primary charges and
chronological birth masks, not ensemble independence.

For instance, for W=e(qb U_n)D=Z_(5,11) C_h D
let P be the clock/epoch projector in AU-13.
By Cauchy the pairing of Z_(5,11) with the projected
conjugate of C_h D has modulus o(1) at AU-14
because C_h D has unit norm. The EXACT unpaid
piece is its pairing with the orthogonal complement
of that predictable report, including every remaining
prime and the actual absolute numerator. The same
warning applies to CAP and EN's distinct high
filtered receivers: their order cannot be swapped
or reduced to the pure-primary low band. No
selected cancellation of this remaining cofactor
has been proved. AU-08 shows why treating it as an
independent local phase is wrong.

Next lamp: characterize the actual zero-origin
cofactor's orthogonal component against the native
5/11 mixed innovation over adjacent elliptic
correspondences, with all 3/5/11 primary memory,
Gamma correlations and winding retained. In
particular exploit the absolute predecessor audit,
not simply larger golden-clock resolution.
CA-07/GA-09/OB-16/CNC-20/EN-8/9/CAP-13/PV-C/G0
remain OPEN.

[Claim ledger](AUREAE_CLAIMS.md) · [Exact and finite receipts](AUREAE_RESULTS.json).
