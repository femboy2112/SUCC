# PRINCIPIA EVAPORATIONIS ARITHMETICAE
## Marked arithmetic radiation, fixed-source residual strain and the evaporation gap

2026-12-28. Additive research child of PI #1162
(`b119836f8e6c7b883ba055cfc390c3f83e6f2c95`), no main merge.
Recover [PP #1108](https://github.com/femboy2112/SUCC/blob/651438874de5af551cd3b7093b4218c50f4515c7/research/2026-12-26/principia_pingpong_arithmetici/README.md)
from this parent's identical native blobs. Use Ascensio AX1–2/AO2–3, RC
#1133, RP #1157 and the present Pisot innovation stack as complementary
constraints; do not identify their different correction budgets.
[Claims](CLAIMS.md) · [Validation](VALIDATION.md) · [Receipt](receipt.json) ·
[Exact implementation](evaporation.py) · [Pinned ancestry](SOURCE_BLOBS.txt).

**Steelman.** Leah's integer is a self-rewriting machine: the binary
observer removes a real address, the ternary observer rewrites it, and
a marked chronological record retains what the active state forgets.
The strongest honest reading of an arithmetic evaporation analogy is
a lossless marked map with a possibly lossy projection, followed by
a separate theorem about the residual's survival.

**Crucible.** Exhaustion of the original quotient, entropy exhaustion,
vanishing state, normalization and exhaustion of a smaller-source
correction budget are FIVE different assertions. Keep the exact signed
half-carry, original positive affine carry, all addresses, and actual
chronological marks. Do not turn a formal inverse/virtual pole into a
performed edge, a finite Haar statement into source selection, or
arithmetic labels into physical Hawking quanta.

**Verdict.** Exact information factorization, a uniform positive
normalized strain gap, a limit trichotomy (using ASC-F1 on injective
paths), compulsory secondary activity, direct paid residual decoding,
and a finite fixed-source co-terminal correction budget. Still OPEN:
why a persistent fixed source cannot support the nonzero strain by
secondary wrapping alone. This is a precise obstruction, not a global
Collatz proof.

## EA-01 — Marked radiation and exact information conservation

Use the actual accelerated positive odd map T(x)=(3x+1)/2^a with
a=v2(3x+1). In native odd-index coordinates x=2m+1,
m>=0, PP-01 gives

    d_a = 2 if a odd, 0 if a even,
    u_a = (2^(a-1)(2d_a+1)-2)/3,
    m=2^a q+u_a,   m'=3q+d_a.

The map m -> (a,q) is bijective onto the disjoint union of the
nonnegative quotient rays, one per a>=1: legality follows directly
from 6u_a+4=2^a(2d_a+1). The map (a,q)->(a,m') is a bijection onto the
marked ternary cylinders. Thus m -> (m',a) is reversible on its image;
the reverse is q=(m'-d_a)/3, m=2^a q+u_a with exact trit gate.
The two quotient legs commute to the SAME q. Adding both marginal
losses double-counts the shared payload.

The chronological category has source-tagged executed prefixes and
extension arrows; retain epoch, source and all native marks. Finite
prefix evaluation and composition give a functor to marked endpoint
and ordered word. Forgetting the word is a projection. Given an
original finite source family, form all reports as images of that
same family. Equal report fibres give kernel pairs and the joint
report is the realized image, not an arbitrary product of marginal
reports (AO-1). The inverse of a marked endpoint is unique on this
image; forgetting all but endpoint is not faithful. For example,
actual odd inputs 3 and 13 both reach 5, with respective a=1,3;
even the emitted parity/trit agrees. Full a separates the sources.

For any probability measure on a finite source family, let X_j be
the actual odd index at cut j, R_j=(a_1,...,a_j) its emitted record.
Use Shannon entropy of declared random variables, not an entropy
attributed to a singleton integer without a measure. Determinism
and the marked converse give

    H(X_0)=H(X_j,R_j)
          =H(X_j)+H(R_j | X_j)
          =H(R_j)+H(X_j | R_j).
    H(X_j)-H(X_(j+1))=H(a_(j+1) | X_(j+1)).

The last identity uses (X_(j+1),a_(j+1)) as an injective code of X_j.
State entropy cannot increase on this declared ensemble; record entropy
cannot decrease, and neither conditional term is the sum of independent
place entropies. If every source of the ensemble has reached root,
H(X_j)=0 and H(R_j)=H(X_0). Conversely a state-entropy zero can mean
merger anywhere (3,13 -> 5), not vacuum. A deterministic singleton's
entropy is already zero. No algorithmic complexity monotone follows.

The executable verifies these identities without floating logarithms:
for positive integer masses c_l, N=sum c_l, the exact rational
E(Y)=N^N/prod_l c_l^c_l is exp(N H_nats(Y)). Conditional terms are
ratios E(Y,Z)/E(Z). This covers rational laws by common scaling,
with the usual chain rule extending to real probability weights.
The finite partition and all labels remain accessible. The 3/13
equiprobable merger has state-power 4->1, record-power 1->4.

## EA-02 — Original payload exhaustion is not active evaporation

Use the authentic PP-02 canonical rectangle of each performed prefix:

    P_j=2^V_j, H_j=3^j,
    m_0=P_j q_j+U_j, m_j=H_j q_j+W_j,
    0<=U_j<P_j, 0<=W_j<H_j,
    C_j=P_j(2W_j+1)-H_j(2U_j+1),
    C_(j+1)=3C_j+P_j.

Here P and H are powers; H(X) in EA-01 is entropy instead.
For a cap M on nonnegative original indices, a legal word contains
exactly max(0,1+floor((M-U_j)/P_j)) sources in [0,M]. This is an
exact cylinder cardinality (not a trajectory probability unless a
corresponding source law is explicitly chosen). At P_j>M, any
realized word selects one source U_j and q_j=0. The record entropy
has become full for the entire capped ensemble by j>=bit_length(M).
For one source the first exhaustion may be earlier. After exhaustion,
all future binary births P_j k_j=U_(j+1)-U_j vanish, and m_j=W_j.
Local wraps from W_j may still reconstitute nonzero W_(j+1).

Hostile actual moving-source family m=2^r-1: the first r labels are 1,
the original payload exhausts at r, W_r=3^r-1, strictly larger than
m. Arbitrarily long recycling in such finite words is not an
infinite fixed-positive-source counterexample. A fixed seed can
also have a long post-exhaustion nonvacuum interval (EA-07).
No finite information/description budget prohibits deterministic
unbounded computation in general. Do not call the cessation of
primary births a cessation of secondary wrapping.

## EA-03 — Signed carry radiation and the non-dissipating gap

Let x_j=2m_j+1, x_0=2m_0+1 and define the signed half-coordinate
carry B_j=(C_j+H_j-P_j)/2. (It is not the BBP base or the positive
affine carry C_j.) Then

    P_j m_j=H_j m_0+B_j,
    B_(j+1)=3B_j+e_j, e_j=P_j(2-2^(a_(j+1)-1)).
    rho_j=P_j/H_j,
    Z_j=rho_j m_j=m_0+B_j/H_j,
    Z_(j+1)-Z_j=e_j/H_(j+1)=f_j.

e is positive at a=1, zero at a=2, negative at a>=3.
The signed flux f is a rational arithmetic coordinate, not a physical
energy. Retain raw signed e and C impulses P separately; Gamma at order
one and rho=3 on the zero-anchored streams reconstructs B and C and
inverse order recovers each impulse. Gamma at order one and rho=1 on
f^+=max(0,f) and f^-=max(0,-f) gives both cumulative sums; their
difference plus m_0 exactly equals Z. Native PP.gamma_channels is
independently checked against AO2's lifted Gamma on every original
lane (including k,h,q,birth,ternary change) with nonintegral rational
shape and signed rate. No phase-only recovery or collapsed carry.

Write A_j=prod_(i<j)(1+1/(3x_i))=1+C_j/(H_j x_0).
The exact positive affine identity is rho_j x_j=x_0 A_j. Therefore

    Z_j=(x_0 A_j/2)(1-1/x_j).

A_j>=1; x_j=1 iff Z_j=0. At any non-root cut x_j>=3,

    Z_j >= x_0/3.

At j>=1, x_j is a ternary unit and a non-root positive odd, hence
x_j>=5 and **Z_j>=2x_0/5**. This is a uniform fixed-source gap even
when rho_j is tiny. After primary exhaustion it applies to rho_j W_j.
Neither observing a small rho_j nor exhausting the original bits can
erase the positive live defect. If Z_j falls strictly below the
applicable gap, the state is exactly root. Reaching root does NOT
delete the raw carry: afterward B_j=-H_j m_0, even when it grows in
absolute magnitude; the normalized active strain vanishes.

## EA-04 — Limit trichotomy and a signed radiation obstruction

For each actual positive odd source, determinism gives either eventual
periodicity or distinct states throughout. If root is ever hit,
Z_j=0 thereafter and B_j/H_j=-m_0. For any hypothetical non-root
period of length l with rank V, the exact product along that period
gives lambda=2^V/3^l=prod_cycle(1+1/(3x))>1. The positive residual at
each repeated phase is multiplied by lambda, so Z_j -> +infinity
on any such tail. This is a conditional statement about a putative
cycle, not a claim one exists.

For the distinct case invoke the inherited, explicitly scoped
[ASC-F1](../../../docs/ascensio/FRONTIERS.md#asc-f1-several-shifts-of-the-same-collatz-segment)
uniform reciprocal bound for consecutive distinct odd states above
2^70. Distinct positive integer states tend to infinity, so some
tail lies entirely above that fixed floor. The finite prefix plus
ASC-F1 for every finite tail cut proves sum 1/x_i<infinity.
Consequently A_j increases to finite A_inf>=1, and
rho_j=x_0 A_j/x_j ->0. It follows that

    Z_j -> (x_0/2) A_inf > 0,
    S=sum_(i>=0) rho_i/3 < infinity,
    C_j/H_j -> S,
    B_j/H_j -> (1+S)/2 > 1/2.

The last identity follows from B=(C+H-P)/2. It tolerates arbitrarily
large raw carry and uses its exact affine recursion. The binary-adic
series sum rho_i/3 converges separately to -x_0 in Q2 by the affine
identity and V_j>=j; do NOT identify the different place limits.
In the real distinct-state branch S is positive, in Q2 the value
is negative. They are not generally one diagonal rational/rational
limit.

The positive flux total is at most S because positive pulses occur
only at a=1 and equal rho_i/3. Since Z_j>=0, the negative flux total
is at most m_0 plus the positive total. Both are finite in this
branch, and their signed difference is (1+S)/2. On a captured path
the signed difference is instead -m_0, each subsequent a=2 pulse
being zero. On a hypothetical nontrivial periodic path the
difference diverges to +infinity. Thus the signed flux limit
classifies these three regimes, without asserting which branch an
arbitrary source takes. The finite gap in EA-03 does not need ASC-F1;
the finite positive limit for an injective path does.

## EA-05 — Compulsory secondary non-NOP activity

On any actual non-root segment of n turns from x_s to x_(s+n), put
L=min of its n+1 positive odd states, V=sum letters, D=2n-V,
N_1=count of letters 1, F=sum_(a>=3)(a-2). Then D=N_1-F exactly,
and the full correction product gives the integer/rational inequality

    2^D >= (4L/(3L+1))^n * x_(s+n)/x_s.

Proof: x_(s+n)/x_s=2^-V prod_(i=s)^(s+n-1)(3+1/x_i).
Every factor is at most 3+1/L. If there is no descent below a fixed
start x_s>=3, L=x_s, and (6/5)^4>2 proves D>n/4 for n>0.
For any persistent non-root path, take s>=1, L>=5 and
x_(s+n)>=5, hence

    N_1 >= D >= n log_2(5/4)-log_2(x_s/5).

Asymptotically at least log_2(5/4) (~0.322) a=1 events per turn
on a non-root path, including post-primary exhaustion. Under the
injective ASC-F1 branch, bounded A_j sharpens the asymptotic lower
density to 2-log_2(3) (~0.415), since
2^V=3^n x_s A/x_(s+n) with x_(s+n)>=5. These are selected-history
necessary rates, not an independent probabilistic law.

There is no infinite one-pole homogeneous rail at a fixed nonzero
index: the maximal a=1 run from a positive m is exactly v2(m+1),
because m'+1=(3/2)(m+1) on its legal gate; the maximal a=2 run is
floor(v2(m)/2), because m'=3m/4 there. Thus fixed positive residual
cannot be an infinite all-1 or all-2 tail. The root is exceptional
and its a=2 loop continues forever. Finite long rails can occur.

This proves unbounded compulsory secondary **event count** if a
residual persists, even when primary births and source discrimination
are zero. EA-04 shows why equating event count with a positive lower
bound on expenditure per event is illegitimate: weighted positive
flux would be summable on an injective counterexample. The missing
upper budget on secondary activity is not supplied by primary bits,
the asymptotic rate, or the existing Pisot rank innovation flags.

## EA-06 — Direct paid residual reconstruction after exhaustion

Fix original cap M, known n,V with P=2^V>M. Then q=0,
0<=m_0<=M and W=m_n<3^n. Also
m_(i+1)+1 <= (3/2)(m_i+1), with equality on a=1. Thus

    b=bit_length(M)
    K=min(3^n-1, floor(3^n (M+1)/2^n)-1)
    d=min {j>=0 : 3^j>K}.

The direct decoder needs B modulo 2^b and modulo 3^d. These recover

    m_0=(-H^-1 B) mod 2^b;
    W=(P^-1 B) mod 3^d;
    B=P W-H m_0; C=2B-H+P.

The inverses exist (coprime moduli), with modulo one the trivial
port. Both indices are uniquely recovered by their canonical caps.
Check caps, reconstruct the full ordered word from n,V,C using AX1
(first differing carry is read by the 2-valuation of
C-3^(n-1); recurse, final letter from V) and replay PP at q=0.
The sufficient ternary aperture is clipped below n when the real
upper bound permits. This is not a minimal information lower bound
for all algorithms: knowing the source already permits forward
replay. Nor do these finite ports authenticate an arbitrary raw
operand outside the promised domain.

Native AO3 first_birth(3,d) supplies the scaled historical Talisman
admission epoch for d>0; native masked_family replays the actual
BBP original-zero source and paid paired comparisons on the signed
B integer operand. The binary read is expressly external: it is
NOT granted by odd Talisman admission. For d=0 the ternary port
is trivial and no source clock is presumed. The decoded word, raw
C,B, source/receiver, rank, masks and admission context are preserved.
Admission minus one must reject. A mutant B+2^b 3^d aliases both
finite ports: the promised canonical lift selects B, not a proof of
raw external provenance. Native PP word replay tests consistency
with the admitted marks. No assumption that BBP and Collatz share
chronological clocks or that a large theoretical port was measured.

## EA-07 — Fixed-source bounded co-terminal correction and coherent witness

For one fixed original index m (not an adaptively moved seed bank),
define at cut n

    r_n = min { z in [0,m] : T_index^j(z)=m_n for some 0<=j<=n }.
    E_n=m-r_n.

The set is nonempty (z=m, j=n). Extending a witness by the actual
next edge proves r_(n+1)<=r_n. Hence E_n is nonnegative, integer,
nondecreasing and bounded by m. Each strict innovation
r_n-r_(n+1)>=1 consumes this exact budget. On odd integer scale
the cost is twice this, bounded by x_0-1. After stabilization,
choose one realized minimum witness and its arrival clock; extending
it forever gives a coherent rival with fixed source AND fixed lag,
not an infinitely changing sequence of sources.

Use all actual co-terminal arrivals at clocks <=n in the capped bank,
not just equal clock ranks as in RP-04 (which is preserved as a
different refinement). At any cut the exact PP seam has
q'=3^(n-j)q+floor(W/3^j),
B_seam=U-P' floor(W/3^j)-U', A_seam=P-P'3^(n-j).
The source comparison is A_seam q+B_seam. At q=0 it reduces to the
actual signed B_seam, without a uniform-for-all-q assumption.
The smaller source need not be a new performed outgoing edge;
this is a common terminal proof with both words and quotients.
The finite decoder enumerates all smaller positive odd seeds,
the root included, with legal arrivals through the cut; all
rival words and raw marks are reproducible via the native transducer.
A separate literal forward census checks the entire capped bank.

r_n=0 iff m_n=0, since the root only reaches itself. For a hypothetical
least positive counterexample r_n=m at every cut: any strictly
smaller co-terminal source belongs to the basin by minimality, which
would force capture of m. Thus any strict correction eliminates a
least counterexample. The proof does NOT establish a correction has
to arise: every trajectory with eventual coherent minimum is
consistent with the finite budget alone.

Examples of actual delayed secondary corrections (odd seed, first
q=0 cut, first strict correction): 27 (3,37), 703 (7,51), 10087
(11,46). For 10087 at cut 46 a smaller source index 4207 (odd 8415)
reaches the same residual index 9467 in two turns, before the
original first strict descent at 66. This is an actual finite
co-terminal source witness, not a uniform nor universal estimate.
Complete marks in the receipt; 79/59 odd source comparison from PP
is improved at cut 4 by actual odd source 39 via the broader bank.

**EA-08 OPEN.** A target stronger than yet more event counts is to
show that any positive stabilized U with W always nonzero necessarily
admits a strict smaller compatible co-terminal source at some cut
after stabilization (or otherwise violates the positive strain
gap via an independently derived decay bound). The first formulation
must be applied to the eventual minimum representative, not to every
already-corrected source. A least counterexample has no corrections
at all; proving at least one suffices by induction. No such theorem
comes from the finite budget, entropy transfer, positive gap,
weighted signed flux, paid Talisman decoder or finite-cohort checks
alone. Any attempt to combine RP/PI mandatory rank innovation with
E_n must prove a source-specific coupling, with full carry and unequal
clock gates, rather than identify different counters.

Next hostile probe: track the actual minimum co-terminal bank at
increasing depth after primary exhaustion and compare each exact
strict correction against the complementary Pascal/Pisot innovation
tape. Look for an inequality charging a *necessary* secondary flux
event to the finite source-decrease budget, or exhibit why it cannot
descend to that budget. Preserve all-one moving sources, late-release
finite roots, arbitrary synthetic words, wrong source epoch, and
raw/canonical mask aliases as mandatory controls. No Collatz, RH,
pi-normality, physical radiation, or claimed quantum-information
result.
