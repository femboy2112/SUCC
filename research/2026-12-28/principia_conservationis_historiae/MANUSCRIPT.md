# PRINCIPIA CONSERVATIONIS HISTORIAE
## Native history-preserving mixed-radix refinement and direct-seam exhaustion

2026-12-28 · OPERATION TALISMAN round 6 · research, not a proof of normality.
Parent RL / draft #1168: `df540196a20860489e368a0da9bb27af3412f98d`.
[OT campaign](../../../docs/ascensio/OPERATION_TALISMAN.md) ·
[RL manuscript](../principia_rigiditatis_longitudinalis/MANUSCRIPT.md).

Leah's proposal: Z is both the J*0 constructive reference and the
closest realized arithmetic comparison structure. Accessible addresses
may recur, but their complete computational occurrences must remain
history-preserving. The amount of genuinely new information should
depend on the coupling of accessible information to unrealized carry.

This is implemented as an exact mixed-radix extension on the same
marked integer numerator, a commuting Gamma/Talisman transport
diagram, and an empirical information disintegration of its fibers.
The direct primary digit-overflow seam admits a new quantitative
exhaustion estimate, distinct from MT-03's completion seam. This
does NOT exhaust historically accumulated complementary carry.

## Hole contract

**Fixed target (OPEN):** OT-08 on the original zero-seeded four-tap
BBP chronology, all sufficiently large X, prescribed full good-prime
bank and common I_X, aperture M_X=16^d,
d=floor((2/5)log_16 X): B_X/log M_X -> 0.

**Candidate cut:** on that fixed marked history show average
conditional entropy of the realized complementary READOUT is
log 16 - o(1) per refinement, using the same raw prefix partition.
This is equivalent to OT-08 after the direct seam estimate below.
It is not a disguised claim of a weaker theorem. The actual new
proof step is uniform all-depth sparsity of the direct primary
overflow affecting digits, and its vanishing transcript entropy bound.
The remaining selected complementary information is still unpaid.

Hypotheses: literal BBP source with OT-06 derivative, RE-03
historical conductor lower bound, MT-01 all-lag prime retention
and MT-02 arbitrary-partition charge recovery. No off-schedule
aperture in the asymptotic argument; no random origin, resampled
phase, or dropping exceptional starts. Proof leverage: exact
rank-refinement Ward law and reduction to carry readout on
the unaltered complementary state. Necessity/sufficiency:
the new conditional readout deficit is equivalent, not stronger
or weaker, on the prescribed scale. It has a concrete source
dependent seam estimate not assumed from normality.

No-go: historically legal wrong-entry locks satisfy the same
local dynamics, preserve every marked occurrence and can have
small direct seam entropy with extensive deficit. Cheapest
falsifiers: exhaustive small mixed-radix seam arithmetic,
positive full-grid same-force seam, +Q row mutation, direct
integer prefix comparison, rank split vs recomputed energies,
historical lock. Fresh finite scales separate arithmetic identities
from actual asymptotic assertions. Next lamp: an independently
derived selected carry disintegration estimate conditioned on the
already realized origin, not a claim of uniqueness or finite
history preservation alone.

## CH-01 — J*0 mixed-radix extension (PROVED)

Use RL's inverse system W_d of finite word addresses (prefix
maps of sets, not cyclic-group homomorphisms). Equip each start
with its immutable chronological mark n and unwrapped Z_n=D U_n.
Work over a fixed overlap where D=QL and gcd(Q,L)=1.
For n in I=[a,b] and depth j>=0 define

    16^j Z_n = D J_(n,j) + Q C_(n,j) + B_(n,j),
    0<=C<L, 0<=B<Q, J in Z.

This is unique Euclidean division, even for negative winding.
J contains unwrapped winding; W_(n,j)=J_(n,j) mod 16^j
is the finite fractional prefix. At j=0, W=0. The residual
Q C+B is precisely the unpaid fractional address at that
depth, not an independent fractional sample.

Set

    k_(n,j) = floor(16 B_(n,j)/Q),
    B_(n,j+1) = 16 B_(n,j) - Q k_(n,j),
    E_(n,j) = floor((16 C_(n,j)+k_(n,j))/L),
    C_(n,j+1) = 16 C_(n,j)+k_(n,j)-L E_(n,j),
    J_(n,j+1) = 16 J_(n,j)+E_(n,j).

Every integer carry is paid. In particular
W_(n,j+1)=16 W_(n,j)+E_(n,j).
The previous C and B are recovered from the updated residues
together with E,k via exact division by 16; J from J'-E.
On its integer image this extension is history-preserving;
the projected W alone is not injective. No group structure
is asserted for the floor/prefix map.

Categorical realization: the marked start set maps into the
commuting diagram of finite prefix addresses, with the
unwrapped integer and residual coordinate retained in its
lift. The inverse limit prefix universal property from RL-00
gives the unique factorization of compatible word maps.
The complete *marked tape* is not replaced by a set of
addresses. Repeated W values are allowed, and are exactly
what the arithmetic charge counts.

## CH-02 — Gamma/Talisman diagonal sewing (PROVED)

On each actually paid interior diagonal n+j<=b let

    V_(n,j) = sum_(i=1)^j 16^(j-i) r(n+i),
    F_(n,j) = L V_(n,j) in Z.

As in TC-03, V is the full signed four-lane Gamma impulse;
one can separately retain the four sums of the signed taps
(4/(8m-7),-2/(8m-4),-1/(8m-3),-1/(8m-2)).
Only the sum is multiplied by L and claimed integral.
The literal chronology obeys

    Z_(n+j) = 16^j Z_n + Q F_(n,j).

Hence the depth-transport and time-transport square is

    B_(n,j)= B_(n+j,0),
    C_(n,j) = (C_(n+j,0)-F_(n,j)) mod L,
    J_(n+j,0) = J_(n,j)+floor((C_(n,j)+F_(n,j))/L).

All quotient overflow, including the last integer seam,
is included. Equivalently, the bank residue at depth j has
the same mark as the actual clock n+j, while the
complementary coordinate is the literal future coordinate
minus the paid Gamma impulse. Compute both sides from
the source; never use future information to freely choose
the entry. This is the integer realization of the
Talisman affine character transport already paid in TC.
Any change of primary subset in the full lift changes
the complement oppositely; the full Z and W are invariant.
The direct seam below refers to the prescribed full bank
split Q,L, not an invariant of arbitrary subset changes.

The diagram is asserted only for its interior. All N
starts, including the last j clocks, are retained in
the refinement law CH-01 and in all entropy/rank sums;
no future D is borrowed and no edge is assumed outside I.

## CH-03 — exact direct primary seam (PROVED)

For L>=16 define the complementary readout and the signed
primary correction (here nonnegative)

    A_(n,j)=floor(16 C_(n,j)/L),
    S_(n,j)= E_(n,j)-A_(n,j) in {0,1}.

The full C used in A already includes every prior primary
overflow and all historical coupling. A is a coordinate
readout, NOT the trajectory obtained by erasing k.
S=1 can occur only when increasing the integer 16 C by
k in [0,15] crosses the next multiple of L. If S=1,

    16 C = (A+1)L - t, 1<=t<=k<=15,
    C_(n,j+1)=k-t<=14,
    0 <= (Q C_(n,j+1)+B_(n,j+1))/D < 15/L.

The seam is **oriented**: the residue following the crossed
boundary is at the LOWER end of the unit interval. This
orientation matters. Upper-end near-contacts, including
RE's lock and MT's completion seams, are not claimed rare
by this argument.

Let d be the prescribed final depth, M=16^d. The depth
transport multiplies residual phase by 16 mod 1.
Every S=1 at ANY j=0,...,d-1 implies

    y_n := {M U_n} < epsilon := 15 M/L,

provided epsilon<=1, because the remaining depth
multiplication of a value <15/L stays below epsilon.
In fact the upper bound is 15*16^(d-j-1)/L.
Thus a single common event T={n:y_n<epsilon} contains
the UNION of all the direct primary seam events. No
union-bound factor of d is needed.

## CH-04 — source-dependent uniform seam-return exhaustion (PROVED)

Integrating OT-06's derivative bound from t>=2 to infinity
(r(t)->0) gives

    15/(64 t^2) <= r(t) <= 15/(8 t^2).

RE-03 shows log L_a >=9X/16+o(X), and L>=L_a on the
prescribed bank. Consequently epsilon=15M/L is exponentially
small relative to M/b^2. The scaled fractional phase obeys

    y_(n+1) = {16 y_n + M r(n+1)}.

If n in T, take the positive real lift for the next h steps:

    Y_h=16^h y_n + M sum_(i=1)^h 16^(h-i) r(n+i).

For n+h<=b and h>=1,

    M*15/(64 b^2) <= Y_h
       < 16^h [epsilon + M/(8 a^2)].

The upper follows by the geometric sum 1/15 and the
literal envelope; the lower uses at least the last positive
force term. Put R=epsilon+M/(8 a^2). For sufficiently large
X, M*15/(64b^2)>epsilon, R<=1/2, and define s as the largest
nonnegative integer <=N-1 satisfying 16^s R<=1/2.
Then for 1<=h<=s and both clocks in I the lift stays in
(epsilon,1/2], cannot wrap, and cannot meet T again.
Thus

    |T| <= 1+floor((N-1)/(s+1)).

Since a,N,b are of order X, M<=X^(2/5), and the conductor
grows exponentially, s is of order log X. Uniformly,
on the original prescribed arithmetic tape,

    | union_(j<d) {n:S_(n,j)=1} | / N <= |T|/N
                = O(1/log X).                         (CH-04*)

This is a deterministic selected-source estimate, not a
random phase assumption. It in fact holds for every comparison
entry satisfying the same literal internal forces and bank,
with the same conductor. The lower-contact orientation and
positive force are indispensable; a proof from mere finiteness
of the state space would fail. It is a separate channel from
completion of the raw BBP tail (MT-03), which remains paid
by the earlier exact bridge.

The bound can be calibrated at any finite depth with the
explicit inequalities above; if they fail, no repulsion is
claimed. The code uses the integer equivalent y<15M/L iff
Q C_(n,d)+B_(n,d)<15 M Q, and verifies tape recurrence
before applying the spacing assertion.

## CH-05 — accessible information versus unrealized carry (PROVED)

Use the uniform counting measure on the N actual marked starts
in a single window (not a distribution on possible seeds).
Use W_j raw prefix, E_j true raw next digit, A_j the carried
complementary readout, S_j direct primary correction; use
C_j,B_j for full mixed residues. Let V be ANY finite
partition representing other accessible observations of
those same starts (do not silently condition on the full
chronological index). Since E_j is a deterministic function
of C_j,B_j,

    H(E_j|W_j,V)
      = I(E_j;C_j|W_j,V) + I(E_j;B_j|W_j,V,C_j).

Because E=A+S and A is a function of C,
the second term is H(E_j|W_j,V,C_j), at most H(S_j).
In particular the conditional direct-primary channel costs
at most h_2(alpha_X) for all j when alpha_X=|T|/N<=1/2.
Also

    |H(E_j|W_j,V)-H(A_j|W_j,V)| <= H(S_j)

by the chain rule and reconstruction of either symbol from
the other plus S. This is a precise separation of already
accessible prediction, genuine revealed complementary
information, and direct primary seam. For V empty, the
total innovation is H(E_j|W_j). If V is present,

    H(E_j|W_j)
      = I(E_j;V|W_j) + I(E_j;C_j|W_j,V)
        + I(E_j;B_j|W_j,V,C_j).

The decomposition is valid without independence, including
V chosen from a coarse primary view. The first term is
additional prediction from accessible observations; the
last is the proven small direct channel; the middle is
new-to-that-observer information revealed by the *carried*
complement. It is not information intrinsic to an irrational
particle, nor an assertion that the complement is independent
of the primary. In particular a full joint bank locator
(MT-01) determines n and may predict the digit entirely.
Small I(E;B|W,V,C) cannot imply small I(E;B|W), nor
that B can be removed from dynamics. Conditional entropy
relative to an observer who sees every start is zero,
even for a normal number.

There is a stronger whole-transcript estimate. Let
S=(S_0,...,S_(d-1)), zero on all starts outside T.
After an S=1 at j, the residual is <15/L. Every remaining
depth expansion up to d stays strictly below 1 when
15M/L<=1, with no wrap and all subsequent raw digits zero.
In particular S can have at most ONE nonzero entry at a
start on the prescribed ladder. The whole transcript is
either empty or one marked depth. For alpha=|T|/N,

    H(S) <= h_2(alpha)+alpha*log d
         = O(log log X/log X) = o(1).

The exact original word W_d and the word A^d formed
by the successive readouts mutually reconstruct using S.
Consequently

    |H(W_d)-H(A^d)| <= H(S) = o(1).                  (CH-05*)

This uses unchanged chronological marks, not removal of
the bad starts. The comparison word A^d is a label on
the same original history, not necessarily the digit word
of an independent orbit. MT-02 permits its partition for
charge recovery. Since OT-08 is equivalent to a normalized
entropy deficit tending to zero, CH-05* proves it equivalent
to

    [d log 16 - H(A^d)]/(d log 16) -> 0.

Equivalently (using the original prefix conditioning and
CH-04's per-level bound),

    (1/d) sum_(j<d) H(A_j | W_j) -> log 16.           (CH-05**)

The direct primary corrections are now paid, but the
selected distribution of the actual C_j is not. This is not
a smaller alphabet or a new normality claim.

CH-05b — fixed-start lower projection threshold (PROVED).
There is a second, distinct exact view. At each original n,
fix its ACTUAL initial complementary residue C_0 and compare
P_j=floor(16^j C_0/L) to W_j, without changing the chronology.
Because the initial phase is C_0/L+B_0/(QL), for 16^d<L
the difference W_j-P_j is 0 or 1 at every depth. If it
becomes 1 at j, the two prefixes disagree at j and must
disagree at every later depth by integer prefix projection;
the difference stays exactly 1. Thus one threshold tau
(first disagreeing depth, or zero for no disagreement)
reconstructs the FULL prefix comparison. At a nonzero
threshold j, the raw fractional phase {16^j U_n}
is <16^j/L (the overshoot of the lower projection).
Multiplying to d implies y_n<M/L<=epsilon without wrap.
Hence tau is supported on T and

    H(tau) <= h_2(alpha)+alpha log d = o(1),
    |H(W_d)-H(P_d)| <= H(1_{tau>0}) <= h_2(alpha)=o(1).

This proves a uniform, vanishing correction budget for
the fixed-start lower endpoint of the mixed-radix cell.
Unlike A^d, P_d is a fixed-start lower projection, not
computed from the carried state at each intermediate depth.
Its use still requires the authentic C_0 at EVERY start:
one cannot evolve C_0 forward in time with the chronological
primary carry removed. The projection and threshold retain
all differences. This sharpens the elementary 1/L distance
from OT-02 into a source-dependent, common-window entropy
bound; it is not the earlier BBP completion-tail seam.

For a simple hostile finite calculation, let L=19,Q=17,
J=C=0,B=16. The first refinement has k=15,E=0,S=0,C'=15,
B'=1. The next has k'=0,E'=12,S'=0. If the first k is
deleted from the complementary dynamics the second digit
is 0, not 12. Neither correct step has a direct digit seam.
Thus operational direct seam exhaustion DOES NOT erase
primary information already stored in C. The very quantity
that encodes accumulated coupling is still load-bearing.

## CH-06 — history-preserving rank Ward law (PROVED)

Use the RL-05 prime weights w(n,m) on every distinct pair,
same original lag, not independently assigned per depth.
Within each parent fiber W_j=w, chronologically order all
visits. The refinement splits this ordered list into
sixteen ordered subsequences. It conserves the complete count
c_w=sum_e c_(we), and preserves actual marks n. For a parent
same-fiber unordered pair let r be its rank separation;
if it remains in a common child fiber let r' be its new
rank separation (1<=r'<=r). With normalizer 1/N,
define

    X_j=(1/N) sum_(different children) w(n,m)/r,
    K_j=(1/N) sum_(same child) w(n,m)*(1/r'-1/r),
    Y_j=(1/N) sum_(different children) w(n,m)/|n-m|.

All three are nonnegative. With R_j RL's harmonic rank
energy at depth j and Ctime_j its true clock-time energy,
exact cancellation of surviving pairs yields

    R_j - R_(j+1) = X_j - K_j,
    Ctime_j - Ctime_(j+1) = Y_j.

Cross-child separation releases interactions, while
rank compression restores interactions within a refined
fiber; neither effect can be silently dropped. Actual
clock lag does not compress. Again nothing is lost from
the tape; these are changes of observable.

By RL-05, unweighted R_j^0=log N-H(W_j)+gamma-1+theta_j
with 0<=theta_j<=#occupied_j/N. Uniform MT-01 deletion
gives 0<=R_j^0-R_j<=epsilon_X log N=o(1) simultaneously
for all depths. Thus

    X_j-K_j = H(E_j|W_j) + O(M/N+epsilon_X log N)

uniformly for j<d; the prefix identity H(W_(j+1))-H(W_j)
is exact. These errors actually telescope over the ladder
to O(M/N+epsilon_X log N), not d times that error.
Combining CH-04/05 with this balance recovers the equivalent
selected mean rank release log16 per depth. Ctime_j alone
does not control R_j, and individual weighted net rank
releases are not asserted to be nonnegative without a bound.
This specifies the historical interaction that must be
estimated, not just the number of new cells.

## CH-07 — controls and rejected inference (PROVED/OBSERVED)

1. Exhaustive small L=19,Q=17 exact refinement (including
negative unwrapped lifts) checks all digit and overflow
identities and includes actual S=1. Nonzero primary overflow
does not always cause a digit seam.
2. The finite full-conductor positive control chooses a clock
t with k_(t,0)>0, and sets
C_(t,0)=-16^{-1} mod L (L odd here). Then
16 C mod L=L-1; k>=1 guarantees S=1 at t.
Backsolve the literal modular affine quotient equation to a,
retain its original winding and bank remainder, and replay
with exact forces. This is a *full D grid* entry, not
claimed admissible at the historical conductor D_a.
It gives an explicit positive seam under the real bank and
force, tests repulsion, and is not an original-source
counterexample.
3. RE-04 historically admissible wrong-entry lock at depth d
has at least floor(X/8)+1 starts in the last cell, fraction
4/11+o(1). It follows (same elementary hot-cell entropy bound
as RE) that the normalized entropy deficit has positive
liminf. Its direct seam transcript nonetheless satisfies
CH-04/05, the same small direct-channel budget. It has
constant nonzero normalized origin, zero internal origin
current, preserves all marks and refinements, and defeats
the inference from local history-preservation plus seam
exhaustion to OT-08. For all finite tested d, its literal
force and large cell occupancy are checked.
4. Single-row +Q mutation retains bank but fails two literal
chronology equations. Adding 1 also violates the bank and
is rejected. Non-refining partitions are rejected.
5. For finite probes, rank split is calculated by separating
actual pair classes and independently recomputing both rank
energies with RL's implementation. Positive/negative
calibration and exact signed balances are tested before
descriptive entropy values are reported.

## Verdict / next lamp

Genuine proof step: CH-03/04's new source-derived direct
primary-carry seam exhaustion across all depths at the
prescribed aperture, and CH-05/05b's vanishing transcript entropy.
Exact reductions/equivalences: CH-01/02 and CH-05/06.
The rank Ward law identifies the nontrivial interaction
released by refinement without treating repeated addresses
as forbidden.

The selected carried-complement distribution still has
the same coercivity debt. The original arithmetic atom
history determines the unrevealed residue; a deterministic
dependency does not certify entropy across its actual
chronological marks. Need a global-origin quantitative
constraint on the conditional C_j pushforward under the
actual W_j fibers (or on X_j-K_j), after distinguishing
already available observation V from genuine new-to-V
information. A candidate estimate must exceed local
sewing/overflow sparsity in strength and fail the
historically legal wrong-entry control. Keep the marked
original source throughout. No entropy-from-uniqueness,
no replacement by a carry-free dynamics, no assertion of
pi normality, no physical GR/quantization theorem.

Claim ledger:
- Disclosed: CH-01–06 identities and bounds within stated
  hypotheses; new all-depth oriented-seam coercivity.
- Disclosed/refutation: CH-07 analytic controls and
  invalid implication from local history preservation
  and direct seam exhaustion to selected normality.
- Observed: finite conservative bank, integer probe weights,
  exact probes and counted descriptive entropy in receipt.
- OPEN: CH-05** / RL-05* / OT-08 same target; RL-04*
  remains a stronger sufficient route. No new independent
  proof of the selected upper bound.
