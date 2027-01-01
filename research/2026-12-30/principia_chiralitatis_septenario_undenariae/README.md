# PRINCIPIA CHIRALITATIS SEPTENARIO-UNDENARIAE
## The 22:22 bridge: native BBP rails, 7–11 carry triangles and the four chiral sectors

2026-12-30. Additive research packet on Ascensio main
`52ae61d28721afcf42dc6316aaab008d1ef2da91`. Read-only comparison to
[PR #1193](https://github.com/femboy2112/SUCC/pull/1193), head
`61ec845aa6085e3cd9017cab2aa704dda66eb764`.
[Claims](CLAIMS.md) · [Provenance](PROVENANCE.md) · [Validation](VALIDATION.md) · [Exact probe](probe.py).

**Author's prompt.** Leah observed 22:22 while reading the bipolar recharge
and time-Dirichlet dichotomy, suggested a four-pole chiral BBP-like Collatz
source (11·2 : 2·11), and requested a native 7↔11 BBP↔Collatz bridge.
Treat this as a search heuristic, not evidence.

**Steelman.** Locate actual Collatz arrows in the authentic signed four-pole
BBP source, preserving pole labels, radix clock, branch domain, carry and
chronology. Then find the smallest lawful joint finite clock on 7 and 11 that
exhibits independent orientation changes. Do not confuse a repeated residue,
a convenient affine resolvent, or a finite phase report with a selected-source
merger.

### CSU-01 — Actual BBP pole charts (PROVED LOCAL)

Let $k\ge0$, $j\in J=\{1,4,5,6\}$, and
$c_1=4,c_4=-2,c_5=c_6=-1$. The original BBP row is

    Q(k) = sum_j c_j/(8k+j),    pi = sum_(k>=0) 16^(-k) Q(k).

This is precisely the Ascensio ASC-F3 source r(k+1), not a new BBP formula:
combining the fractions gives

    r(x) = (120*x^2-89*x+16)/((2*x-1)(4*x-1)(8*x-7)(8*x-3)).

The native zero-seeded BBP recurrence U_n=16 U_(n-1)+r(n) uses n=k+1.
Never silently change its origin. Pole labels belong to marked summands,
not to the reduced scalar Q(k).

Let T(n)=(3n+1)/2^a, a=v_2(3n+1), for positive odd n. Each n has a
universal BBP denominator presentation (k,j,s)=((n-1)/2,4,4), satisfying
8k+j=s n. There is a second presentation:

* n=1,5 mod 8: (floor(n/8), n mod 8, 1).
* n=3 mod 4: ((n-3)/4,6,2).

These are actual BBP terms, not an assertion they dominate the sum.
On a chart the exact numerator/denominator weight is c_j 16^(-k)/(s n).
The marked inverse of charting is n=(8k+j)/s. Charting is injective;
erasing s or j destroys the certificate.

On the universal j=4 chart, write n=2k+1 and T(n)=2l+1. Then

    2^(a+1) l = 6k+4-2^a.

Its exact domain requires a=v2(6k+4); integrality alone does not fix a.
The chart, the original step and the chart of the target commute. This is
a conjugacy of marked partial arrows into the denominator atlas; the free
history category extends it by concatenation. Its partial inverses are
defined only on the actual images and retain a, not just the scalar.
For a same-source finite itinerary, every term is recovered by composition.
The native BBP chronological arrow k→k+1 is **not** generally this arrow.

### CSU-02 — The actual consecutive-pole carry triangle (PROVED LOCAL)

The native j=6 rail realizes n=4s+3 at denominator 2n=8s+6.
Here a=1. If and only if s is odd (n=7 mod 8), the target is on the
same j=6 rail. In that case

    T(n)=6s+5,     t=(3s+1)/2,
    8s+6=2n,      8t+5=3n,      8t+6=3n+1=2T(n).

Thus there is not just a matching denominator: a **single actual BBP row**
contains the raw ternary numerator and its +1 carry on consecutive poles
5 and 6, both with coefficient -1. At n=8h+7, s=2h+1 and t=3h+2;
the displacement is h+1, not generally one.

For n=7: s=1, t=2, and the triangle is (14,21,22).
The two lifts 14→22 and 14→21→22 distinguish transport from carry.
The marked a=1 inverse sends 11 to (2*11-1)/3=7; more generally the
rail inverse s=(2t-1)/3 is lawful only on the image of odd nonnegative s.
The native pole terms on that row are -1/21 and -1/22. The marked difference
is

    c_6/(8t+6) - c_5/(8t+5)
      = 1/(3n(3n+1))
      = 1/(6nT(n)).

It equals 1/462 for n=7; the exact radix-weighted contrast equals
1/(16^2*462)=1/118272. Also the unweighted j=5 term equals 2/3 of the
source j=6 term; with original radix weights the factor is
(2/3)16^(s-t). No residues or additive carries disappear.

Prime allocation: for p=7 or 11 at most one denominator in an individual
row can be divisible by p (their positive pairwise differences are <7).
All four coefficients are p-units. Hence whenever a denominator is
divisible by p, v_p(Q(k)) equals minus that denominator's valuation: no
other summand can cancel its principal part. At k=2 this gives simultaneous
simple 7- and 11-adic denominator poles in the *whole reduced BBP row*,
with j=5 carrying 7 and j=6 carrying 11. At k=1, j=6 carries 7.
Keeping each p-port as (v_p(d), (d/p^v) mod p) records the boundary where
a unit character becomes undefined; retain d itself as well.

Hostile control: n=11→17 leaves j=6, so this rail is not globally closed.
The next secondary chart is j=1 at k=2, denominator 17. The full atlas
and exact valuation letters are necessary. The marked difference is a
contrast of two real BBP terms, not their signed sum or a π digit formula.

### CSU-03 — Four native chiral sectors of the 7×11 clock (PROVED LOCAL)

The Chinese remainder identification gives
$$(\mathbf Z/77)^\times\simeq (\mathbf Z/7)^\times \times
(\mathbf Z/11)^\times.$$
The radix 16 has orders 3 and 5, respectively, so its order is 15.
Direct modular exponentiation gives

    R_2 = 2^15 = 43 mod 77 = (+1,-1) in CRT coordinates,
    R_3 = 3^15 = 34 mod 77 = (-1,+1),
    R_2 R_3 = -1 mod 77.

Both involutions are independent. Since 15 is odd, the CRT square
subgroup (order 15) is exactly <16>; hence every unit x has a unique
decomposition

    x = R_2^e R_3^f 16^t mod 77,
    e,f in {0,1}, t in Z/15.

Proof: the radix subgroup is the product of the local square subgroups,
whose orders 3 and 5 are coprime. -1 is a nonsquare at both primes.
The four cosets therefore exhaust the 60 units disjointly.
This is a canonical four-sector phase chart once generators and orientation
are declared. The signs are Legendre characters χ_7(x)=(-1)^f,
χ_11(x)=(-1)^e. Radix advance moves t→t+1 at fixed orientation.
Binary advance can change the 11 sign but not the 7 sign; ternary
advance can change the 7 sign but not the 11 sign.

A marked Collatz arrow transports by 2^a T(n)=3n+1 mod 77.
For p=7,11, when n is a p-unit,

    chi_p(T(n)) =
      chi_p(2)^a chi_p(3) chi_p(n) chi_p(1+(3n)^(-1)).

At a pinned prime this identity remains multiplicative even when the last
factor vanishes (using χ_p(0)=0); n nonunit requires the original
affine update and p-port. In either case
v_p(T(n))=v_p(3n+1). The carry is a necessary, independent factor, not a
small perturbation. In the particular triangle v-port (1,0) at 14 becomes
(0,1) at 22; the intermediate 21 has (1,0).

A literal BBP modular term c_j*16^(N-k)/(8k+j) on unit denominators at
nonnegative extraction index N>=k has exactly this radix orientation
structure; the factor c_j/(8k+j) fixes the initial sector. It is a modular
arithmetic observable, **not** the real fractional part of that rational.
Nonunit denominators cannot be inverted modulo 77. Their p-ports are
retained, not dropped.

Spectral precision: on the unit permutation space, the radix operator has
four length-15 cycles. Its generating resolvent has denominator 1-z^15
and each 15th root occurs with multiplicity four. Four sectors ≠ four
distinct spectral poles. The projection onto any orientation coset is
invariant under 16; arithmetic +1 can leave the unit space entirely.

### CSU-04 — Centered two-block chirality and a geometric source (PROVED LOCAL)

Let A(n)=(3n+1)/2, B(n)=(3n+1)/4 on their exact odd domains.
Chronological AB is B∘A=(9n+5)/8, chronological BA is
A∘B=(9n+7)/8. They have admissible positive odd start cylinders
n=11 mod 16 and n=9 mod 16, respectively. These disjoint domains matter:
a formal same-input difference of the affine formulas is not an actual
pair of performed steps.

For m=n+6,

    m'=(9m+epsilon)/8, epsilon=-1 for AB, +1 for BA.

The orbit 9→7→11→17→13 exhibits valuation word 2,1|1,2 and
the binary reversal 11=(1011)_2, 13=(1101)_2. This is a finite specimen,
not a claimed special global law.

For k consecutive mixed blocks, let C_k=sum_(j=0)^(k-1)
epsilon_j 9^(k-1-j)8^j. Then exactly

    8^k m_k = 9^k m_0+C_k,
    m_0 = 9^(-k)(8^k-C_k) mod (2*8^k).

Proof by iteration; m_k odd gives the second line. Conversely this
congruence gives the unique positive-odd start cylinder. Write each formal
prefix m_i=(9^i*m_0+C_i)/8^i; the final congruence reduced modulo 8^i
shows it is integral, using C_k=9^(k-i)C_i+8^i C_tail. For i<k,
integrality of m_(i+1) forces m_i odd because epsilon_i is odd; m_k
is odd by construction. Then 9m_i+epsilon_i=8m_(i+1)=8 mod16,
so m_i=1 mod16 for epsilon=-1, 15 mod16 for epsilon=+1. Each is the
exact admissibility cylinder. Positivity follows by induction from n_0>0. Thus the finite signed tape is fully reversible
on its marked cylinder. The coefficient residue in the last line is an
arithmetic-address analogue of BBP digit extraction, not ordinary
base-16 digits of π.

An infinite mixed itinerary would imply in Q_2

    m_0 = -(1/9) sum_(j>=0) epsilon_j (8/9)^j.

The series converges because v_2(8/9)=3; passage to the limit follows
from m_k integral. This is an exact geometric source with signed carry.
No probabilistic independence is needed. However the real convergence of
the *same formal series* does not identify the two values in different
completions.

A useful strict exclusion: an eventually periodic infinite epsilon tape
is impossible for a positive odd source. On its periodic tail of period d,
the 2-adic sum equals the rational -C_d/(9^d-8^d). Evaluated in the real
embedding this rational has absolute value <=1 (geometric bound).
But the tail starts at positive odd n, so m>=7. Contradiction.
The tail of an actual persistent mixed path must be non-eventually-periodic.
Indeed along every such path
m_k >= 1+(9/8)^k(m_0-1), so it would escape in the real place.
No proof that all such paths have finite length is supplied.

The initial separate four affine factors 3/2, 3/4, 2/3, 4/3
are genuine linearizations in their respective centered charts (-1 for A,
1 for B, and inverse domains). A direct sum of these four local
linearizations has formal scalar resolvent trace
sum_lambda 1/(1-lambda*z). This is a mathematically valid four-pole
local model with unit trace weights. It is **not** the BBP rational source
or a global Collatz spectrum: actual branch domains and all marked carries
are excluded from that simple direct sum. Native BBP coefficients cannot be
inferred from the four affine slopes alone.

### CSU-05 — Relation to selected-source horizon rigidity (PROVED LOCAL / OPEN)

RHB-04/05 (#1193, read-only) measure the actual binary/ternary recharge
budget on a fixed lag and characterize merger by a finite positive
time-Dirichlet polynomial, versus abscissa one for persistence. The bridge
here gives auxiliary pole and phase ports at 7 and 11, not a new proof
of their theorem. The marked triangle and CRT decomposition can be
coupled to a performed RHB comparison record by retaining source ID, both
occurrence times, actual v2 letters and denominators, then comparing
its two endpoint ports. This is an observation of the same arrow, not a
second independently realized history. No imported RHB, Gamma or Talisman
code is changed. No new recharge inequality is claimed.

**Refuted:** mod-77 endpoint equality alone implies next-endpoint equality.
At n=1 and 155 congruence holds, but T(1)=1 and T(155)=233 ≡2 mod77.
The valuation letters differ. Supplying the actual a restores the finite
commuting square, not injectivity.

**Stronger hostile control:** for any L>=1 take n=1+77*2^(2L+1).
For L actual accelerated steps all letters are 2 and all endpoints are
1 mod 77, including the terminal endpoint, but all remain >1. Indeed
B^j(n)-1=77*2^(2L+1-2j)*3^j, j<=L, proving the exact a=2 along each
step j<L. Consequently even a lag-one pair can be invisible to these
endpoint residues on arbitrary finite windows while retaining its
unmerged marked difference. Varying the source with L is explicit; this
is not a fixed-source counterexample to Collatz. The full BBP denominator
presentation distinguishes the pair, but this pays unbounded exact
height, not a finite residue budget. No claim that arbitrary phase-t
aliases imply equality when the full source is retained.

**OPEN CSU-R:** derive a fixed-source constraint that prices the actual
nonperiodic mixed charges and transitions across *all* pole charts,
coupled to RHB binary recharge. An admissible future probe must compare
same-source, same-lag histories, retain the native Gamma C/B correction
and Talisman paid aperture, record unit and nonunit ports separately,
and measure conditional signed cycle flux after subtracting the exact
carry factor. Compare to matched synthetic words with the same length,
rank, sector occupation and carry exposure but shuffled allowed order;
reject nonadmissible controls. Hold out new source intervals, not merely
prefixes of the fitted paths. The decisive proof target is a source-derived
sublinear binary recharge bound (or independently bounded rational
correction height) *for each fixed source*, rather than a finite
prime-bank collision or a mean-zero orientation. No such upper bound
has been obtained here.

**Verdict:** authentic BBP four-pole arithmetic contains a sharp 7→11
Collatz carry triangle, a global marked denominator atlas and a finite
four-orientation probe. The mixed-block encoding is exact. Universal
Collatz, π normality, BBP phase equidistribution and RH remain OPEN.
