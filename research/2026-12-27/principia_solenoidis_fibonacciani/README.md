# PRINCIPIA SOLENOIDIS FIBONACCIANI
## Ramified Eisenstein winding, two non-torsion Fibonacci limits, and resonant extremal innovation

2026-12-27. Research-only additive child of PRINCIPIA RETICULI
PASCALIANI (#1157, be16bfbd56c77619bb5f54def4f7f15fb6714a69).
RE-05 (#1072), FR-04–07 (#1121), CA-02–04 (#1123), SA-02
(#1093), RP-02–07 are the exact mathematical dependencies, not
rediscoveries. Source pins: SOURCE_BLOBS.txt. [Claims](CLAIMS.md) ·
[Validation](VALIDATION.md) · [Receipt](receipt.json).

Leah's proposal: wrap the Fibonacci paths in the Eisenstein solenoid,
so chronology becomes visible as a geometric winding. Strong faithful
interpretation: an inverse-limit coefficient-lattice observer together
with a full normalized affine carry cocycle, actual marked path and
source. The wrapped fibre separates genuinely compensated seams from
mere periodic rank phases. We prove exact finite innovation certificates,
a paired-limit non-torsion theorem, a backward seam relay and a
source-relative repeated-seam rigidity law. The global theorem that
every authentic fixed nonroot survivor must innovate or descend is
still OPEN. No physical interpretation or unconditional Collatz result.

## SF-01 — Native ramification and the Fibonacci coefficient clock

Let O=Z[omega], omega^2+omega+1=0, beta=1-omega. Then
beta^2=-3 omega, so beta^(2m)O=3^m O. The cofinal even tower
defines the compact additive planar solenoid

    S_E = lim_m C/(3^m O)
        = (C x O_hat_beta)/Delta O,

with the map [z,t] -> (z-t_m mod 3^m O), t_m any integral
representative of the coherent residue of t. The sign convention is
fixed in every subsequent phase. Change of t_m by 3^m O does not
change the image. For surjectivity pick a real representative z
of the base torus coordinate; compatible differences z-x_m give
coherent O residues; change z by a lattice point exactly changes t
by the same point. Kernel is the diagonal lattice. This is RE-05
specialized to the 3-primary cofinal tower, not the full all-prime
torus or the norm-one finite clock.

For the actual rank v=(V,n), use coefficient point V+n omega.
The matrix F=[[1,1],[1,0]] is a real-linear unimodular lattice
automorphism in this coefficient chart. It induces compatible
automorphisms on C/(3^m O), hence on S_E. F is not O-linear and
does not preserve the odd beta layer: beta has coefficients (1,-1);
F sends it to (0,1), which is not divisible by beta. This is why
using the cofinal even levels is essential. F^4=-I mod 3, so F^4
does preserve all the odd layers 3^m beta O.

The exact winding periods are

    ord(F mod 3^m)=8*3^(m-1)                         (m>=1),
    ord(F^4 mod beta^(2m+1))=2*3^m                 (m>=0).

Indeed F mod 3 has irreducible polynomial X^2-X-1,
F^4=-I mod 3, and F^8=I+3B, B=[[11,7],[7,4]],
det B=-5 is a 3-unit. Induction via binomial expansion gives
F^(8*3^j)=I+3^(j+1) B_j with B_j=B mod3; powers with multiplier
prime to 3 retain their first nonzero depth. This proves the
first period. Every primitive coefficient vector mod3 has the
same period: v,Fv are independent mod3 by irreducibility, and
B_j v remains nonzero mod3, so a smaller power cannot fix it.
For the odd cover, F^4 has order 2 at level beta and its square
F^8 induces a first nonzero displacement at the rational depth
1, with invertible leading B. At depth beta^(2m+1), the matrix
3^m B_(m-1) does not send the whole lattice into 3^m beta O
because B_(m-1) is invertible mod3; the next power does. This
proves the second period (m=0 directly). The claim is about the
whole odd-cover automorphism, not an individual point's period.

For integer a,b not both zero, the beta-adic depth is
2k+1_{a'+b'=0 mod3}, where k=min(v3(a),v3(b)), a'=a/3^k,
b'=b/3^k (zero coefficient has infinite valuation). Indeed
beta^2 is associated to 3 and O/(beta)=F3 with omega=1.
Tests compare independent repeated ideal division. Oscillating
integer ranks, carry and actual time are deliberately separate.

## SF-02 — The quarter-turn commutator and the three different lifts

For w, retain authentic M(w)=(V,n,C), P=2^V,H=3^n,
C=B+D,D-B=P-H. Compose w followed by u:

    C_(wu)=H_u C_w+P_w C_u;
    (H-P,C)_(wu)=H_u (H-P,C)_w+P_w (H-P,C)_u.

The chronological polynomial is f_w(x)=h_w x+c_w,
h=H/P, c=C/P. Use w_1=(1), w_2=(2),
w_(k+1)=w_k w_(k-1), k>=2, with n_k=F_k,V_k=F_(k+1).
For ordered adjacent Fibonacci blocks define
D_k=C_(w_k w_(k-1))-C_(w_(k-1) w_k).
Direct substitution in the displayed vector recurrence gives

    D_(k+1)=-P_k D_k;  D_2=2;
    D_k=(-1)^k 2^(F_(k+2)-2);
    D_k/(P_k P_(k-1))=(-1)^k/4.

This identity is an exact formal affine translation holonomy,
not a performed path with inverse Collatz at the same source.
The carry difference has ternary valuation 0; terminal cylinders
are disjoint for the reversed blocks. The identity generalizes:
for any two nonempty starting words A,B, define the same
ordered recursion. Its normalized commutator alternates the
initial value exactly and the raw commutator's v3 stays constant
when nonzero. Consequently the reversed block pair can be
co-terminal only while its combined length is at most that
fixed v3. If the commutator vanishes, the two ordered products
have equal complete marks; RP-01 injection implies the words
commute under concatenation. No spurious two different words
are created by a zero full commutator.

The quarter-turn has THREE different lifts under SF-01:

    a=[1/4,0]              archimedean lift,
    b=[0,1/4]              3-adic deck lift,
    a+b=[1/4,1/4]          paired rational carry lift.

At cover 3^m O their exact respective orders are
4*3^m, 3^m, 4. Proof: choose r_m=4^(-1) mod 3^m.
The phases are 1/4, -r_m, 1/4-r_m modulo 3^m.
The last numerator 1-4r_m is an odd integer divisible by
3^m, so the last order is exactly four. The first two have
unbounded orders and hence infinite order in S_E. The paired
lift is genuine four-torsion, not infinite-order arch winding.
This is a crucial correction to any interpretation that
identifies an archimedean quarter-turn with a full paired
arithmetic lift. We retain both coordinates before quotienting
and each signed representative. Likewise the actual finite
normalized carry c=C/P (C odd) represented diagonally has
exact order P in S_E. Bare norm-one phase orders or finite
eta characters do not recover this arithmetic tape.

In the ternary subdeck, c_w lies in Z_3 (denominator dyadic).
The chronological affine recurrence c_(i+1)=(3c_i+1)/2^a
is well-defined on this deck, with last-letter parity seen
mod3. On the *whole* 3-solenoid division by two is not an
automorphism: it has a nontrivial two-torsion kernel. If one
requires an ambient affine extension, use the 2,3-localized
tower, or keep marked rational representatives. No unstated
inversion or chronology on the rank quotient.

## SF-03 — Two parity solenoidal limits, exact separation, non-torsion

For the authentic standard Fibonacci words, the full normalized
carry recurrence is c_(k+2)=c_k+h_k c_(k+1), h_k=3^F_k/2^F_(k+1).
At the real place h_k decays summably (F_(k+1)/F_k -> phi>8/5
and 3^5<2^8), and FR-05 gives a uniform carry bound for EVERY
prefix. For completeness, a prefix decomposes into strictly
decreasing Fibonacci block indices by recursive left/right
decomposition of the nested words (k>=2). Each full block has
V-phi*n=psi^k, psi=-1/phi. Summing distinct positive/negative
geometric tails yields -1<e_i<phi-1 for each prefix. Thus a
suffix of r>=1 letters in any prefix has V>phi(r-1);
if r=5q+s, 1<=s<=5, V>=8q+floor(8(s-1)/5)+1.
The exact normalized carry sum is

    c_N=sum_(r=1)^N 3^(r-1) 2^(-V_suffix(r)) <=842/13.

This last constant follows by grouping by q,s and summing
the geometric ratio 243/256. Therefore each real parity
subsequence increases to a finite limit L_e,L_o. The exact
FR-06 brackets at k=14,15 are independently checked by
c_k < L_parity <= c_k+(842/13)h_k/(1-h_(k-1)).
In particular 15.80<L_e<15.82 and 16.05<L_o<16.06.

At the ternary place, c_(k+1) is a unit for each nonempty word.
Therefore

    v3(c_(k+2)-c_k)=F_k.

Both parity subsequences converge to t_e,t_o in Z_3. Further,
v3(t_parity-c_k)=F_k EXACTLY (later increments have strictly
higher valuation); beta-depth is exactly 2F_k. Since the
alternative reversed block has c=c_k+h_k c_(k-1), and h_k
tends to zero in both places while the carries are bounded
at their respective places, SF-02 yields

    L_o-L_e=1/4,  t_o-t_e=1/4.

Hence the two paired solenoid limits s_e=[L_e,t_e],
s_o=[L_o,t_o] are separated by exact paired four-torsion.
This refines FR-06's two real brackets and distinguishes the
two ternary leaves without averaging. They are NOT two actual
subsequential states of an observed integer orbit.

**Non-torsion theorem.** Neither s_e nor s_o is torsion.
Suppose N[L,t]=0 for a positive integer N. Then (NL,Nt)
is a diagonal O element. Since L is real, O intersect R=Z.
Thus L,t are one common rational r in Z_3, with denominator
d prime to 3. The reverse words reverse(w_k) along either
parity are compatible prefixes, since w_(k+2) ends in w_k.
Their limit is an infinite backward valuation tape, over
{1,2}. On a unit z in Z_3 the unique compatible minimal
reverse letter is 1 if z=2 mod3, 2 if z=1 mod3, and its
reverse carry map is (2^a z-1)/3. Every finite reverse cut
is compatible by the ternary convergence, and the real
coordinate after that cut is the limit of carries of
prefixes of w_k. Hence the entire real reverse orbit stays
in [0,842/13]. If r is common rational the orbit stays in
d^(-1) Z, because each division by 3 is exact on the integral
numerator (d is a 3-unit). A bounded fixed-denominator lattice
has finitely many points. The reverse map is deterministic,
so the reverse tape would be eventually periodic and its
valuation average rational. But along the nested reversed
Fibonacci prefixes the average is F_(k+1)/F_k -> phi, irrational.
Contradiction. Thus neither limit is paired torsion.
This proves non-diagonal rationality across the two places,
NOT irrationality of either single real or 3-adic coordinate.

General sufficient version: any sequence of marked words
with bounded real prefix carries and a compatible reverse
minimal-alphabet suffix limit of irrational limiting clock
density, if their real and ternary end carries converge,
has a nontorsion paired limit by the same argument. Aperiodic
alone is insufficient for the density argument (though
nonperiodicity of the actual reverse tape also contradicts
finite deterministic state). Do not apply minimal reverse
parity uniqueness when high inverse rail marks are allowed.

## SF-04 — Fixed-source obstruction and altitude cost

For an ACTUAL fixed positive odd x realizing w_k, the
endpoint satisfies y_k=h_k x+c_k. In the paired solenoid
[c_k,c_k]=[-h_k x,-h_k x], since y_k integer gives zero.
If a fixed x realizes unbounded k on either parity, h_k x
tends to zero in both places, contradicting SF-03's nontorsion
limit. This is a new proof through the paired carry
solenoid of a source obstruction already known for this
special Fibonacci forward itinerary (FR-05). The same
proof works for fixed rational odd-denominator source with
legal finite valuations: all states have denominator
dividing the fixed denominator, and for large k the output
lies in Z_3; their solenoid classes then belong to a finite
bounded-denominator torsion set. Subtracting h_k x tending
to zero cannot converge to a nontorsion point. No conclusion
for arbitrary original orbit lacking this Fibonacci prefix.

For a Fibonacci suffix beginning at a MOVING actual positive
odd source z, for k>=15 (and k=14 in even subsequence),
c_k>15 and c_k<L_parity<16.06. Odd integer endpoint y is
therefore >=17, and the actual entry altitude obeys

    z=(y-c_k)/h_k > (47/50)/h_k.

If an original source x is to stay below all states then
also z >= (x-c_k)/h_k, when that is positive. This is an exact
price for long realizable late suffixes, not proof that
the previous source-relative altitude is bounded. Prefix
compensation can supply arbitrarily much height on moving
sources (SS/FA). The distinction between fixed and moving
sources remains load-bearing.

## SF-05 — Ramified seam separation and the backward defect relay

Consider equal-rank words w,u. To compare them choose all
synchronous cuts i where the two accumulated V_i coincide
(including start/end). Between consecutive cuts i<j the two
blocks have equal local rank. Put D_i=C_(u block)-C_(w block).
Full carry difference decomposes uniquely along these finest
synchronous cuts:

    C_u-C_w = sum_i 2^V_i 3^(n-j) D_i.

This follows from the ordered composition law, and retains all
signed contributions, not merely their valuation sum. The
transported term has ternary depth n-j+v3(D_i) for D_i!=0,
and beta-depth twice that. If exactly one nonzero term has
minimal depth less than n, a co-terminal merger is impossible.
If several share that depth their signed leading residues
must sum to zero mod3 before any next carry cancellation.
The exact full sum, divided by increasing powers of three,
is the necessary and sufficient raw ternary intersection
test. It is not enough that norms or magnitudes agree.

For disjoint standard Fibonacci swaps in any common word,
each changed block has v3(D)=0, and their suffix lengths
are distinct. Consequently the *rightmost changed block*
controls the residue difference at exactly its suffix depth.
The entire binary cube of swap choices has pairwise terminal
separation at the declared clock. This proves an ultrametric
code inside the solenoid, not a source trajectory. More
general disjoint replacements with distinct transported
depths behave identically. Primitive quarter-twist swaps
alone cannot provide same-clock extremal innovations. They
must interact with a seam whose local carry is more deeply
ramified (or use a genuinely different chronology).

**Backward defect relay.** Let delta_j=x_w(j)-x_u(j) at
synchronous cuts. For common terminal delta_n=0. Working
backwards across each equal-rank block with H=3^(j-i),
P=2^(V_j-V_i),

    delta_i = (P delta_j + D_i)/H.

At each cut require exact divisibility and even integral
displacement. Starting from zero, these tests succeed iff
H_total divides C_u-C_w. Proof by clearing the final block
first: earlier differences are multiplied by H_last,
and the final block's term by a 3-unit P_prefix. If the
last gate holds, divide the total equality by H_last and
continue with the updated boundary displacement. Equivalently,
use the inverse affine laws at the common terminal, when
GB's cylinder criterion holds. Positivity of both complete
inverse replays follows from GB; an arbitrary signed relay
by itself is not a new path. The relay specifies all
synchronized differences, invariant over the common terminal
progression.

In particular the rightmost NONZERO synchronous seam must
itself be locally co-terminal: common later blocks relay
zero, so 3^(j-i)|D_i. This is a necessary structural condition
on every genuine equal-clock merger, not just a condition
on the overall ternary sum. It explains why mere disjoint
Fibonacci quarter-turn permutations cannot create one.
Earlier seams may have local depth far below their length:
a later displacement supplies the exact missing phase.

**Priced splice**: for an equal-rank replacement u of a block
w after common prefix p and before common suffix s,
the required local depth is |p|+|w|, independent of s.
If met, the original-source displacement is
2^V_p (C_u-C_w)/3^(|p|+|w|).
This follows by cancellation of the common suffix scale.
It prevents importing a fixed finite local merger at
arbitrary chronological depth without a new compensator.

## SF-06 — Source-relative fixed-point rigidity and an infinite safe relay family

Let two distinct equal-rank blocks be repeated h times with
synchronous cuts. Define H,P,D=C_u-C_w and g=H-P (nonzero).
The relay affine fixed displacement is d_*=D/g. Iterating the
exact relay gives

    delta_in-d_* = (P/H)^h (delta_out-d_*).

For integer differences write K_in=g delta_in-D and
K_out=g delta_out-D. Since gcd(P,H)=1,

    P^h divides K_in,   H^h divides K_out.

If the incoming positive-source comparison is bounded by
0<=delta_in<=x-1, then
|K_in|<=max(|D|,|g(x-1)-D|).
Hence as soon as P^h exceeds this explicit finite source
budget, K_in=0 and ALL block-cut differences equal d_*.
If d_* is not a nonnegative even integer within the source
cap, that repeated synchronous comparison is impossible.
This theorem constrains paired block histories; recurrence
of such a pairing in every orbit is not established.

For standard neighboring Fibonacci block swaps, |D|=P/4
and H-P is odd. An integral d_* requires |H-P|=1.
Here n>=2,V>=3. For n odd, 3^n-2^V=3 mod8, so neither ±1.
For n even it is 1 mod8, so only +1 is possible; then
(3^(n/2)-1)(3^(n/2)+1)=2^V, two powers of two differing by
two, hence 2,4 and n=2,V=3. Thus every later standard
Fibonacci swap has a nonintegral fixed displacement.
Arbitrarily long repetition of that paired seam at bounded
incoming source gap is impossible. The only integral
exception is the elementary (1,2)/(2,1) pair, orientation
chosen to give D=2, H=9,P=8, d_*=2. Its exact relay is

    delta_in-2 = (8/9)(delta_out-2).

This small-number pinning has a useful constructive witness.
Let the length-11 terminal blocks be

    W=(1,1,1,1,1,1,1,1,2,6,1)
    U=(3,1,1,1,1,1,2,2,1,1,3).

Both have V=17 and C_U-C_W=354294=2*3^11.
For h>=1 define w_h=(1,2)^h W and u_h=(2,1)^h U.
At prefix block cuts the two repeated words have carries
5(9^h-8^h), 7(9^h-8^h). Therefore

    C_(u_h)-C_(w_h)=2*3^(2h+11),
    n=2h+11, V=3h+17, E_F=8h+27>0.

The two words are co-terminal and every source of w_h is
exactly two larger than its u_h rival. The selected word
is safe at EVERY prefix for the entire source cylinder:
the only prefix of W with P>H is at length 10, ratio
65536/59049 <9/8, already compensated by one (1,2) block.
All other W prefix ratios <=1; repeated (1,2) prefixes
are themselves deficient. Thus every h>=1 gives an
infinite arithmetic progression of forward-no-descent
survivors excluded by a two-unit correction. This is a
constructive resonance family at arbitrarily long depths,
on changing sources.

At h=1 the first two transported seam terms are
2*3^11 and 16*3^11. Neither meets the final conductor
3^13, but their sum is 18*3^11=2*3^13. The backward
relay gives delta_13=0, delta_2=2, delta_0=2. The *leading
units add to zero in two ternary digits*, despite both
being positive real quantities. This is arithmetic phase
compensation, not destructive physical interference.

The canonical source pair h=1 is

    1759003 and 1759001 -> 2674505, n=13,V=20,
    C=2814911 and 6003557.

Full safe cylinder: x=1759003+2097152q, q>=0, with
rival x-2 and terminal 2674505+3188646q. The exact maximum
and every earlier prefix maximum are checked by RP:
the first innovation is exactly +2 at turn 13 for all
q in this cylinder, since the word and bucket are independent
of the lift. Direct bounded inverse enumeration crosschecks
the maximum. For h=1..12 same exact first-innovation property
is observed by the finite RP computation (through turn 35).
For ALL h the theorem guarantees a positive cumulative
correction by the terminal and conditional strict innovation
there if every earlier prefix remained maximal. We do NOT
assert first innovation at the final cut for all h. Tests
also replay h=32,100 with exact comparisons but no maximum
enumeration. No uniform waiting-time bound for a fixed x is inferred.

A second lawful lift of RP's 2815 block comparison uses one
common a=1 prefix (the original local carry difference has
depth 13 and length 12; two common prefix turns exceed its
depth). It gives 700927+2^21q versus 700923+2^21q
merging at 1065737+2*3^13q, with exact first innovation +4
at turn 13. Prefix safety holds for the complete cylinder.
This is a distinct, not independent, extension of RP.

## SF-07 — Paid solenoidal innovation, Gamma and exact detector boundaries

RP's extremal history has G_n=M_n-C_n=H_n e_n with nonnegative
even e_n<=x-1. Given a witnessed same-clock co-terminal
candidate u, after n turns let I_n=3 M_(n-1)+P_(n-1)
be the incumbent maximum extended by the actual letter.
Both candidates are legal from their own actual sources.
Then

    eta_n >= max(0,(C_u-I_n)/H_n).

Every positive right side is an exact mandatory innovation
at that cut. If earlier e=0, a strictly larger carry of
any legal co-terminal candidate forces eta>0. This is a
finite certificate, not an assumption that candidates must
occur. SF-05 and SF-06 decide explicit families of such
competitors and the finite scan above checks exact maxima.
Neither a formal affine swap nor a phase-only alias is
accepted as a competitor.

For matched clocks the normalized carry difference is
(c_u-c_w)=H_n delta_0/P_n; thus for nonzero integer
displacement beta-depth is 2n+2v3(delta_0). For the actual
winner e in [0,x-1], choose d with 3^d>x-1. Exact raw
normalized carry masks at depth n+d recover e by dividing
the canonical difference by 3^n then multiplying by P_n
mod 3^d. This returns the unique bounded e. Actual admitted
Talisman masks on C (with denominator P a 3-unit) give the
same normalized residues by exact modular inverse. At depth
n all such differences alias zero; extra quotient depth is
not a free observation. Distinguishing e from zero needs
only depth n+v3(e)+1, but recovering all possible positive
bounded e needs the advertised window. If the operand is
already the computed quotient, it is a different intervention
and must be declared as such.

For the new 1759003 resonance the two raw normalized carries
agree modulo 3^13 and differ at 3^14, because e=2 is a unit.
The seam leading operands 2,16 (obtained by full integer
division by 3^11) and their sum 18 are admitted at small
paid depths 1,2,3. Their sum aliases zero at the first two
depths, separates at the third. Also record actual paid
small quotient readings e=2,4 and the RP small raw
alias 54 mod 27 vs 81. Deep raw conductors in the million-
source examples are calculated exactly along with required
first-birth epochs; no enormous native history is replayed
and such raw projected phases are labelled UNPAID.
No statistical independence or free conductor claim.

Native chronological Gamma is applied to actual RP gap and
rank tapes, with inverse and graded sectors intact, using
gamma_gap on the replayed histories and exact winners.
At the *synchronous seam index* (not elapsed microtime) the
signed transported carry operands sum via native Gamma
rho=1, and its inverse recovers each operand. The defect
relay keeps the separate division/rounding-free cut values.
In the separate Fibonacci block index, native Gamma
order-one rho=3 is applied/inverted on full raw P,H,C,B,D,
V,n,c,h lanes; raw words and signs retained. This complements
FR-07's two-factor block Gamma, not a replacement.
A changing modulus does not commute freely with arbitrary
rational coefficients; every mask used is of a declared
integral operand at a paid depth. All composition laws
were checked before phase projection.

## SF-08 — Verdict and the remaining selected-source obligation

PROVED: paired Fibonacci limit leaves are nontorsion and
exactly four-torsion separated; full standard block swaps
are primitive ternary defects; disjoint primitive swaps do
not create equal-clock mergers. Every true merger needs
a locally co-terminal rightmost synchronous seam, exact
backwards relay, and appropriately phased terms at the
remaining cuts. Fixed-source repeated seam rigidity gives
an explicit integer-pinning threshold. The resonant family
provides actual necessary innovations under stated finite
conditions (and exact first innovations on the computed
families). These are not independence hypotheses.

OPEN: prove every putative fixed-positive-source least
counterexample generates a source-admitted resonant
competitor or actual descent. The maximal-word requirement
alone cannot force a specific repeated pair of histories.
Fibonacci substitution changes integer source cylinders;
real and ternary limit properties of its separate virtual
tapes do not automatically transfer to an original orbit.
A rooted always-extremal source 3 and all-one moving-source
shields (RP-04), moving suffix height (SS), and arbitrary
finite safe relay families above remain hostile controls.
No fixed finite observation or repeated phase guarantees
a positive innovation. The obstruction is a pathway gap:
the missing selected-source law, not failed source access.
Next lamp: characterize whether rightmost locally co-terminal
seams with the required backward gap relay become unavoidable
in the actual extremal tree under FR rank and exact
staircase-switching constraints. Reject any argument that
replaces this with a random independent seam model.

Reproduce from repo root:
    python research/2026-12-27/principia_solenoidis_fibonacciani/probe.py
    python -m unittest discover -s tests -p 'test_*.py'
