# PRINCIPIA GEOMETRIAE PISOTIANAE ADELICAE

**Research-only, non-main.** Parent SF #1158 `2723ebf04b352b906e980fb95dce0251319c27f8`.
No Collatz, normality, RH, physical geometry, or publication-priority claim.
Leah's construction is taken categorically first: find an integral realization
of a norm-six expanding/stable decomposition; then descend to the *actual*
positive accelerated Collatz action, keeping each ordered word, signed carry,
source mark, exact endpoints, and chronological observation receipts.
See [claims](CLAIMS.md), [validation](VALIDATION.md), [receipt](receipt.json).

## PA-01 — The selected norm-six completion

Let beta=(7+sqrt(73))/2, beta'=7-beta=-6/beta. These are roots of
f(t)=t^2-7t-6. 7<beta<8, -1<beta'<0, so beta is a non-unit Pisot
integer. The discriminant 73 is squarefree and 1 mod 4, hence
O=Z[beta] is the maximal order of K=Q(sqrt(73)). The degree-two
companion on coefficients (a,b) of a+b beta is

    B = [[0,6],[1,7]],  det B=-6.
    N(a+b beta)=a^2+7ab-6b^2.

At each p=2,3, f mod p has two simple roots 0 and 1 (at p=3,
7 mod 3=1). By Hensel, select alpha_p congruent to 0 mod p.
The other root 7-alpha_p is a p-unit; their product is -6, so
v_p(alpha_p)=1. These are distinct from the OTHER prime over p.
At all other primes beta is a unit. Therefore

    beta |beta'| |alpha_2|_2 |alpha_3|_3 = 1.

The projected stable space is R x Q_2 x Q_3, with multiplier
(beta', alpha_2, alpha_3); the leading real place expands by beta.
This is an exact product formula, not an identification of local
fields or a statement about the original Collatz expansion slope.

For each k>=0 the diagram of ring maps is

    O --(evaluation at alpha_2,alpha_3)--> Z/2^k x Z/3^k
    |                                             ^
    O/(beta^k)  <--- Z/(6^k) ---------------------+

The evaluation map is onto: ordinary integers already realize all
pairs by CRT. Its kernel contains beta^k O. Multiplication by beta^k
has determinant (-6)^k, so the latter ideal and kernel both have
index 6^k; they coincide. The induced unique isomorphism is
compatible with every reduction and gives O-hat_(beta) ≅ Z_2 x Z_3.
This is the universal compatible quotient in the category of these
finite rings (and its limit in topological rings). It is NOT the
completion at the ideal (6), which also contains the two other prime
ports. More generally a rectangular aperture (b,t) evaluates at
2^b and 3^t, counts 2^b 3^t cells, and has corresponding split-ideal
kernel; rectangular reductions commute.

The integer representative is the CRT value in [0,6^k).
It is distinct from a positional sextary beta-digit expansion:
the latter divides a+b beta-d by beta after d=a mod 6, yielding
(b-7(a-d)/6)+(a-d)/6 beta. Iteration yields exact digits plus the
unwrapped tail. Retaining the tail makes this reversible at every
finite depth; dropping it aliases 0 and beta^k. There is no claim
that every integer has a finite beta expansion using these digits.

For any canonical pair of residues, an arbitrary signed integer
within [-M,M] is recovered uniquely when 2^b 3^t>2M.
This interval-wide bound is sharp: if the modulus is <=2M the
interval contains two integers differing by that modulus. Smaller
precision can suffice on a particular source subset, not uniformly
on this full interval.

Why 7? For the family t^2-m t-6 with positive integral m, its
positive root has conjugate of magnitude <1 iff m>5 (m=5 gives
6,-1). To have two simple roots at both 2 and 3 requires gcd(m,6)=1.
7 is the least such m. m=6 gives a different ramified quadratic
field, not the selected split Q_2 and Q_3 ports. Norm alone does not
certify the desired places.

## PA-02 — A native injective norm-six rank substitution

Use AX1 and Oily-Macaroni, not an auxiliary parity toy.
A valuation letter a>=1 denotes T_a(x)=(3x+1)/2^a. A chronological
word w=(a_1,...,a_n) has V=sum a_i, P=2^V,H=3^n and

    C = sum_(i=0)^(n-1) 3^(n-1-i) 2^V_i,   V_0=0,
    T_w(x)=(Hx+C)/P.

Composition of positive words is
C_(wu)=H_u C_w+P_w C_u. The shortened bits are one followed by
a-1 zeros per letter, with the same C=P_word(bits,3).

On the free positive-word monoid define

    S(a) = (13, 7, ..., 7)   [a letters total].

This is the unique monoid homomorphism extending the specified letter
images, and it is injective: a 13 begins a block, each subsequent 7
extends it. Empty is preserved. The image mark is computed by
composition of full block marks

    (n_a,V_a,C_a) = (a,7a+6,
      3^(a-1)+2^13 (128^(a-1)-3^(a-1))/125).

This geometric sum is integral and also follows by direct affine
composition. It is verified independently against expanded letters,
and against the literal shortened OM polynomial. Word recovery
from (n,V,C) strips 3^(n-1), then reads v2 of the remainder as a_1,
divides by that 2-power, and recurses; the last letter is the rank
budget and final carry 1. The empty mark is unique. This supplies
the complete inverse on our substitution image, not just rank inversion.

The actual rank matrix in coordinates (V,n) is

    A = [[7,6],[1,0]], (V',n')=(7V+6n,V).
    W=V-beta' n=(V-7n)+beta n, D=V-beta n.

Then W(Sw)=beta W(w) and D(Sw)=beta' D(w). This is an explicit
intertwiner into the arithmetic order, injective on the rank lattice.
The growing rank mode expands, the common conjugate contracts, and
the selected 2- and 3-adic W ports each gain exactly one valuation
per substitution when W is nonzero. Its norm
N(W)=V^2-7Vn-6n^2 is multiplied by -6 each round. In particular a
norm-six rise is *rank/deck* evolution, not original odd-step time.

The rank map has index six and (V',n') has an integral preimage iff
V'-7n' is divisible by 6. Rank image membership does not certify word
image membership: e.g. (V',n')=(13,1) is in the image but a mere
rank check cannot test ordered delimiter structure at longer length.
At (n',V')=(2,20) both (13,7) and (7,13) have the same ranks; only
the first is in the image of (2). The latter is a hostile word control.

The construction generalizes to t^2-mt-6 by S_m(a)=(m+6,m^(a-1)),
for m>=7 coprime to six. No claim that these are all possible
Pisot substitutions. The earlier golden substitution of CA uses a
different unimodular matrix and alphabet; neither is replaced here.
Both are exact *formal* word transformations, not same-source time maps.

## PA-03 — Source-height rigidity: substitution is NOT a Collatz conjugacy

Native legal admission requires x positive odd and
3^n x+C ≡ 2^V mod 2^(V+1). AX2 proves sufficiency at every earlier
cut (odd suffix carries). Our source_cylinder chooses the least
positive representative, then performs MarkedPath.replay and a
separate literal Oily-Macaroni orbit. It checks common source/epoch,
all intermediate odd states, and the final exact carry. In particular
a source chosen from a cylinder is a moving witness, not a fixed source.

Every valuation of S(w) is at least seven. On positive odd x,

    T_a(x) <= (4/2^a)x.

If a nonempty S(w) is realized legally, its exact positive integer
endpoint y>=1 yields

    x >= 2^(V'-2n') y >= 32^n'.

For S^k(w), k>=1, n_k=V_(k-1) and V_k>=7 V_(k-1);
thus n_k grows without bound for nonempty w.
No fixed positive odd source can realize these substituted words for
unbounded k. This is a fixed-source exclusion for this newly constructed
virtual Pisot family, not arbitrary Collatz histories.

A stronger obstruction to literal unmarked equality exists even for
one original arrow: the native linear multiplier 3/2^a has valuations
(-a,+1) at (2,3); beta^j has selected valuations (j,j).
No common signed integer-clock power j realizes both, even ignoring
the carry. A local conjugacy via scalar nonzero coordinate rescaling
cannot change a scalar multiplier. This rules out the proposed
one-generator direct scalar intertwiner, not all nonlinear or
higher-rank extensions.

## PA-04 — Authentic mixed-depth carry seam and exact polarity

The full actual relation is 2^V y=3^n x+C.
The same beta-adic raw carry C has two *separately normalized* ports,

    r_2 = 3^(-n) C in Z_2,
    r_3 = 2^(-V) C in Z_3.

The two normalizers are units in their respective rings; this is an
automorphism of the chosen product for fixed rank, not division by
a common beta power. For actual positive odd source x and endpoint y,

    r_2 + x = (2^V/3^n)y,   v2(r_2+x)=V,
    r_3 - y = -(3^n/2^V)x,  v3(r_3-y)=n+v3(x).

Hence at rectangular precision (V,n) the same normalized carry
supplies (-x mod 2^V, y mod 3^n). These are distinct operational
roles, even though a norm-six carrier contains both. No independent
source or unwrapped endpoint is asserted from finite residues.

Invert the normalization on each port and apply CRT modulo
2^V 3^n. For each rank with n>=1 and V>=n,

    C <= 3^(n-1)+2^(V-n+1)(3^(n-1)-2^(n-1)) < 2^V 3^n.

Indeed C is maximal when all spare valuation is in the first letter:
each prefix V_i is <= V-n+i, giving that upper bound by a geometric
sum (i=0 fixed). Consequently the CRT representative is the unique
full integer carry. The word decoder of PA-02 recovers chronology and
validates the exact rank. This is sufficient not claimed minimal:
in particular the source binary cylinder alone already distinguishes
shortened parity tapes at full binary depth. It is a joint read on a
common source, NOT multiplication of independently compatible marginals.
The original marked source x, epoch and replay still matter: finite
endpoint cosets do not reconstruct an unbounded source.

Hostile equal-rank pair: (1,3) from 19->29->11, carry 5, and
(3,1) from 29->11->17, carry 11. Both rank (n,V)=(2,4), both
raw carries congruent mod beta (mod 6), and both normalized pairs
agree at (1,1); full (4,2) ports distinguish them. This is actual
source-specific legality, not a same-source alternative path.
For any fixed scalar depth k, the number of positive length-n words
at total V is binomial(V-1,n-1). Every word has a legal cylinder and
full carry injection; if that count exceeds 6^k, aliasing is necessary
even with the ranks known. Thus no fixed norm-six aperture is uniformly
faithful. Keep the raw finite difference and both port depths.

## PA-05 — Gamma coupling and a sharp unequal precision budget

At odd chronology i use raw C_0=0 and C_(i+1)=3 C_i+2^V_i.
The raw impulse tape is (0,1,2^V_1,...,2^V_(n-1)). Native
ascensio_observers.gamma(impulses,1,3) gives the entire raw carry
lane; gamma(lane,-1,3) returns every original impulse.
No signed lane or source carry was discarded. This is the authentic
chronological Gamma of AO-2, on the raw Collatz recurrence, not
classical Euler Gamma or a fictitious beta update.

For an arbitrary integer tape on a finite interval indexed j=0..L-1,
take equal selected output depths d_i=i+1. To certify a residue at
p^d_i, input j<=i needs d_i-v_p(3^(i-j)) digits. Max over i>=j:
binary depth L at EVERY input; ternary depth j+1 at input j.
These are sharp independent-input budgets: perturb one input by one
fewer power of p and examine the maximizing output.
The native gamma_input_depths implements this and gives
((L,...,L),(1,2,...,L)). This sharpness is on independent integer
lanes; constrained actual impulse tapes may reduce the needed
information and no such lower bound is asserted for every orbit.

The failure of naive contraction is also visible without models:
for every nonempty positive word C_i is odd and a 3-unit; for i>=2,
V_i>=2 and

    C_(i+1)-C_i = 2 C_i + 2^V_i, v2(C_(i+1)-C_i)=1.

So along any infinite positive word unnormalized C_i is NOT Cauchy
on the selected norm-six completion (even the binary port is not).
Meanwhile the dyadic normalized C_i/3^i has successive differences
2^V_i/3^(i+1) of strictly increasing v2. For a fixed actual source
the limit is exactly -x by PA-04. Its depth at prefix i is exactly V_i,
not an arbitrarily modeled stable eigenvalue. On the ternary port
C_i/2^V_i is close to the actual moving endpoint, not guaranteed
Cauchy. This locates the remaining source/control problem.

## PA-06 — Talisman admission, not a free second bank

The actual Talisman TL-01 clock is the original zero BBP conductor,
separate from Collatz time and substitution iteration. Use
ascensio_observers.masked_family(epoch,((3,k),),{"raw carry":C})
on integer operands with the same paired-turn context. It recomputes
the actual historical source and refuses requests before first_birth.
For admitted 3^k the turn difference is C/3^k mod 1:
multiply by 3^k for the exact normalized residue, then apply the
unit 2^(-V) to calculate the second PA-04 port. This is a declared
mask experiment on an actual Collatz raw carry; it is NOT an
assertion the native BBP source generates that Collatz word.
For all k>=1 the earliest admitted scaled TL tick is

    q=3^(k+1),
    b(3,k)=(q+7)/8 if k odd; (q+1)/4 if k even.

This follows from native first_birth and the residue alternation.
In particular b>=3^(k+1)/8. Cofinality is not a free finite prefix:
at any epoch the admitted ternary depth is finite, and resolving
a rank W with selected valuation e+k after k substitutions requires
at least depth e+k+1 to see its leading ternary digit (evaluated W
would be a computed integer mask, not a raw Talisman read).
The binary lane is separate: talisman_turn(C,2^b)=0 for integer C.
Actual binary residues require paid binary depth or explicit exact
arithmetic computation; in our receipt they are computed from the
authenticated source, never booked as native TL readings. Combining
a calculated binary port with paid ternary masks is not simultaneous
physical measurement. Deep full CRT receipts in PA-04 are mathematical
reconstruction, not reports of unrestricted TL access.

## PA-07 — Categorical boundary and next decisive probe

The commuting diagrams established are (i) quotient/refinement of
the selected ideals; (ii) the free word substitution and rank
intertwiner; (iii) the chronological Gamma raw-lane inverse and
rank-tagged normalized carry decoder on its realized image.
A formal image word is admitted on its own cylinder, but this
does not give a functor that fixes the actual source objects or
identifies the original Collatz map with beta multiplication.
The one fixed-source family exclusion and non-Cauchy controls
show precisely why.

A uniform native theorem would require a source-authenticated
bound on the innovation needed to realize the compensating opposite
binary/ternary slopes of *all* long no-descent histories, not just
the new image family. A candidate larger-clock model must predict
the actual next valuation, carry, and local phase concurrently;
test against fixed-source prefixes, moving-source substituted
families, concatenated words with equal rank but different carry,
and the root oscillator. Reject if it only matches rank/depth,
or if a paid aperture cannot distinguish a claimed raw carry.
No such uniform source-selected innovation bound has been proved.

### Provenance

Parent [SF #1158](https://github.com/femboy2112/SUCC/pull/1158);
[RP #1157](https://github.com/femboy2112/SUCC/pull/1157) raw carry
seams, [FR #1121](https://github.com/femboy2112/SUCC/pull/1121)
Fibonacci differential, [CA #1123](https://github.com/femboy2112/SUCC/pull/1123)
word substitution (read-only context). [AX1–2](../../../docs/ascensio/AFFINE.md),
[AO-2–3](../../../docs/ascensio/OBSERVERS.md), original
[OM core](../../2026-12-11/oily_macaroni_collatz_moonshot/om_core.py),
[marked affine](../../../observational_succ/marked_affine.py),
[native Gamma/Talisman](../../../observational_succ/ascensio_observers.py)
are the executable authorities, pinned in SOURCE_BLOBS.txt.

Classical input: Hensel's lemma and elementary quadratic integer
arithmetic; related non-unit Pisot representation spaces are studied in
V. Berthé and A. Siegel, *Purely periodic beta-expansions in the Pisot
non-unit case*, J. Number Theory 127 (2007), 153–172.
No external Rauzy tiling theorem is required by PA-01–07.
