# PRINCIPIA SCALARUM BIPOLARIUM
## Exact bipolar staircases, arithmetic switching and the seven-seam commutator

**Research-only.** Stacked on PRINCIPIA FLUXUS TRINITARII (#1155,
ea8a615293824ddc130e2b6c4d44bbfb312003a1), preserving CT, DV, QC, KQC and
RC. Related TR-01/02/03, LV-02, PP-01/02 and CR-03 are inherited, not
rediscovered as new theorems. [Claims](CLAIMS.md) · [Receipt](receipt.json) ·
[Validation](VALIDATION.md) · [Sources](SOURCE_BLOBS.txt) · [Diagram](stairways.svg).
No priority, universal Collatz, physical gauge theory or main merge claim.

Leah's question: can the 8k+1 integers feed into further 8k+1 integers,
analogously to a stairway? Yes. The two polar staircases consume different
binary depths and produce the same ternary depth. Their switching is an
exact core congruence calculus. The sibling operation and contraction
branch have a translation commutator, with a crucial distinction between
formal affine localization and lawful observed integer paths.

## SB-01 · Lawful maximal staircases [PROVED LOCAL]

Fix positive odd x and exact accelerated T_a(x)=(3x+1)/2^a,
a=v2(3x+1). Write A for a=1, B for a=2, H for an individual a>=3.
Domains are respectively x=3 mod4, x=1 mod8 and x=5 mod8.
Root x=1 is the infinite B tail. A finite observed root segment is
not a finite maximal block. Work in AG-1/DV-01's free marked
path category. A generator is its actual partial arrow with legal
domain; a finite block assignment extends uniquely by ordered
composition. At actual cuts retain original source, context, full
state, word, clocks and carries, distinguishing maximal completed
blocks from right-censored prefixes. No extra chronological arrow
is implied by a sibling operation.

For x>1 the two maximal rails are:

    A_r: x=2^(r+1)u-1, u odd positive, r=v2(x+1)-1>=1.
         x_i+1=2^(r+1-i)3^i u, 0<=i<=r.
         y=2·3^r u-1.  Real gain around -1: (3/2)^r.
    B_s: x=1+2^(2s+epsilon)u, u odd positive,
         s=floor((v2(x-1)-1)/2)>=1, epsilon=1 or 2.
         x_i-1=2^(2s+epsilon-2i)3^i u, 0<=i<=s.
         y=1+2^epsilon 3^s u.  Real gain around +1: (3/4)^s.

The exponent counts follow by exact division of the shifted
coordinate at each step until the next state leaves its domain.
A consumes one binary valuation and adds one ternary valuation;
B consumes two binary valuations and adds one ternary valuation.
These are transfers of coordinate valuations, not loss of full
arithmetic information. A increases the real state; B decreases it
strictly except at root. For x=8k+1, k>0, B repeats inside 8Z+1
iff k=0 mod4; length 1+floor(v2(k)/2). Examples 17→13,
33→25→19, 129→97→73→55. No nonroot infinite constant rail.
This is the native all-two floor from LV-02, now used alongside
the all-one expansion rail of TR-01.

## SB-02 · Exact switching and higher discharge marks [PROVED LOCAL]

After A_r with core u, put p=3^r u. Endpoint y=2p-1 has a>=2.
Let d=v2(p-1) (finite since r>=1). If d>=2, B starts at y and
lasts s=floor(d/2), with epsilon=1+d-2s; the transferred B core
is v=(p-1)/2^d. If d=1, next depth is exactly
a=1+v2(3p-1)>=3. This is the TR-01 complete-branch exit gate
with r shifted by one; we resolve the whole B staircase rather
than taking only one exit step.

After B_s, p=3^s u, endpoint y=1+2^epsilon p.
If epsilon=1, A begins with r=v2(1+p), next core
v=(1+p)/2^r. If epsilon=2, H has exact depth
a=2+v2(1+3p)>=3, following endpoint (1+3p)/2^v2(1+3p).
Thus the parity of the remaining two-power at the +1 pole
determines whether the next move is free expansion or a
higher collapse. H can enter any of the three modes or root:
37→7 (A), 45→17 (B), 13→5 (H), 5→1.

Retain complete switch quotient, residues and valuations, not
merely the sign of the pole. Frozen source does not permit
choosing switch lengths arbitrarily. Both poles' infinite
valuations at their virtual centers are not ordinary finite
positive trajectories; root marker is explicit.

## SB-03 · Complete pair and triple core cylinders [PROVED LOCAL]

Let r,s>=1. For maximal A_r B_s, choose final odd core v>0
and epsilon=1,2. Then

    3^r u=1+2^(2s+epsilon-1)v,
    x=2^(r+1)u-1, z=1+2^epsilon 3^s v.
    v ≡ -2^(-(2s+epsilon-1)) mod 3^r.

This residue, with oddness, is one progression mod 2·3^r.
Conversely every positive odd v in it yields positive odd
integer u and both exact maximal blocks. For maximal B_s A_r,
necessarily B has epsilon=1. Now

    3^s u=2^r v-1,
    x=1+2·4^s u, z=2·3^r v-1.
    v ≡ 2^(-r) mod 3^s.

Again exactly one odd progression; every member lifts. These
are genuine root-or-nonroot finite source cylinders (no
predetermined root membership). For AB source magnitude obeys
x+1>=2^(r+1)(1+2^(2s+epsilon-1))/3^r. For BA,
x-1>=2(4/3)^s(2^r-1): a long expansion immediately after
a long B run requires large incoming source. This follows from
v>=1, not an independent resource postulate.

For an ABA triple (next A length t>=1), require eps=1 and append

    3^s v + 1 ≡ 2^t mod 2^(t+1).

For BAB (next B length t>=1, final exit eps=1 or 2), append

    3^r v - 1 ≡ 2^(2t+eps-1) mod 2^(2t+eps).

The latter fixes exactly v2 of the final B entry minus one.
Both extra binary reports imply odd v. Sew the odd ternary
class by CRT (do not duplicate the shared parity bit): periods
2^(t+1)3^r for ABA and 2^(2t+eps)3^s for BAB. Every residue
has a positive witness, each extension literal-replay verified.
For full word tick count V, consecutive cores give source
stride 2^(V+2) (ABA), 2^(V+eps+1) (BAB) and endpoint stride
3^n times respectively 4 or 2^(eps+1). The extra depth beyond
2^(V+1) is the *maximal exit* mark, not the ordinary word
cylinder alone. Seven refinement can be appended to this
core progression via CRT since periods use only 2,3, but
the projected slope is not an independent actual state.
These formulas are exact finite transducers; an infinite
compatible tape over Z2 need not be a positive integer.

## SB-04 · Ordered carry, subcritical crossing and shortening [PROVED LOCAL]

For all literal blocks, the original matrix marks are

    A_r: H=3^r, P=2^r, C=3^r-2^r.
    B_s: H=3^s, P=4^s, C=4^s-3^s.
    C_(uv)=H_v C_u+P_u C_v.

In either order total multiplicative gain g=3^(r+s)/2^(r+2s).
The carries differ by
C_(BA)-C_(AB)=2(3^r-2^r)(4^s-3^s)>0. The chronological
order cannot be erased even though the slope commutes; (1,2)
versus (2,1) has carry 5 versus 7. Swapping is not automatically
lawful on any fixed selected source.

**AB crossing theorem.** For any actual A^r followed by B^s
(r,s>=1; B may be a prefix), the endpoint is

    z=g(x+1)+1-2(3/4)^s.
    z-x=(g-1)(x+1)+2(1-(3/4)^s).

If g>1 then z>x. If g<1 then z-x<2; since x,z odd integers,
z<=x. Equality is an actual return, not assumed impossible.
This extends TR-03's one-exit no-strict-ascent bound to a
consecutive contraction staircase, without importing a cycle
exclusion theorem. A minimal hypothetical counterexample cannot
pass the first subcritical A→B cut without returning to its
source. The first s with 2^(r+2s)>3^(r+s) is computed by exact
integers; equality of these powers never occurs for r,s>0.
Example 43→65→49→37 (A then two B) is genuinely decreasing
over the pair, though the first arrow expands.

**BA switching rigidity.** For actual B_s then A_r,

    z=g(x-1)+2(3/2)^r-1.
    z-x=(g-1)(x-1)+2((3/2)^r-1).

For g<1 and z>x, apply formal B_s to both endpoints (no
assumption B_s legal at z). The difference
(3/4)^s(z-x) equals the AB increment starting at y=B_s(x),
which is strictly <2(1-(3/4)^s). Hence

    0 < z-x < 2[(4/3)^s-1].

If a next B_t starts at z with t>=1, x-1 is divisible by
2^(2s+1) and z-1 by 2^(2t+1), so their nonzero difference
is at least 2^(2min(s,t)+1). First t>=s is impossible,
then

    4^t < (4/3)^s-1.

Thus a strictly growing subcritical BA pair would have to
leave the two-rail system at the next H or have a drastically
shorter B staircase (t<s log_4(4/3)). This is a necessary
conditional implication; the finite scan below finds NO
strictly growing subcritical BA pair, not a witness realizing
the antecedent. Root return has delta=0, treated separately.

**Exact finite-rank interval.** With gap D=2^(r+2s)-3^(r+s)>0,
nondecrease for AB requires
2^(eps-1)D v<=3^r-2^r, and for BA requires
D v<=4^s-3^s. Proof: substitute the two core identities of
SB-03 into z-x and multiply by respectively 3^r/2 or 3^s/2.
Intersect the resulting integer upper cap with the *complete*
odd ternary progression. Count equality only when v equals
the exact rational threshold, strict growth below it.
For BA even nondecrease requires the narrow rank aperture

    (3/2)^r < (4/3)^s <= (3^r-1)/(2^r-1),

since v>=1. This is a rank gate, not a Baker-type uniform
exclusion. For r,s<=80 the exact complete-core scan has
4516 subcritical AB rank/exit pairs and 2258 subcritical BA
rank pairs; zero nondecrease sources in those ranks, including
unbounded source ranges. Above this rank window, do not
claim absence of equality/BA rescue. Need either eliminate
the narrow aperture and congruence jointly or derive a
new selected-history descent bound. We do not import
Steiner as an argument for arbitrary multiple-B cycles.

## SB-05 · Exact seven-seam commutator and lawful boundary [PROVED LOCAL]

Let R(x)=4x+1 as in VP-01 and CT. Work first in rational
affine localization. For every a>=1,

    R T_a(x)=4 T_a(x)+1,
    T_a R(x)=4 T_a(x).
    [R,T_a]=R T_a R^(-1) T_a^(-1) : x→x+1.

This is not merely a mod7 coincidence. It is a formal group
identity with all translations retained. It is NEVER an
all-odd performed commutator, since x+1 is even if x is odd.
Indeed a legal x for T_a has R(x) of exact depth a+2, so
T_a∘R is not a legal same-mark odd arrow. The exact
re-gating is T_(a+2)R=T_a. For actual x→y, there is a
lawful marked comparison using co-terminal sibling R(x):
R(x)→y under a+2; from y two inverse-even shortcut arrows
to 4y. The other route x→y then sibling R(y) ends at 4y+1.
Their endpoints differ by one. The inverse-even arrows are
marked converses of 4y→2y→y, not executed future time.
Thus the formal translation is a real boundary of two
marked comparisons, not a new causal loop or free
translation operation on the odd graph. This source gate
is detector-visible and explicitly tested.

Take B=T_2 in the formal affine group modulo 7^j. R centered
at -1/3 has slope 4; B centered at +1 has slope 3/4.
Modulo 7, R has order 3, B has order 2 (x→2-x), commutator
translation has order 7. For j>=1,

    ord(R)=3·7^(j-1),
    ord(B)=2·7^(j-1),
    ord([R,B])=7^j.

Proof: 4³-1=63 has v7=1, (3/4)²-1=-7/16 has v7=1;
binomial lifting and base orders give all three. The
commutator generates every translation; slopes generate
<4,3/4>=<4,3>. Since 3 mod7 has order 6 and v7(3^6-1)=1,
3 generates every unit mod7^j. Therefore

    <R,B> = Aff(Z/7^j) = Z/7^j ⋊ (Z/7^j)^×,
    |<R,B>| = 6·7^(2j-1).

Reduction is surjective, inverse limit is the affine group
Z7 ⋊ Z7^×. These are formal slope actions, not the full
Klein quartic automorphism group PSL2(F7), not its genus-3
surface group, and not the triangle presentation (2,3,7).
In particular RB has order SIX mod7, while the COMMUTATOR
has order seven; B has nonsquare determinant class mod7
and is not a PSL2(F7) primitive-cusp symmetry. KQC/CT's
primitive 24-cusp vs projective-slope distinction retained.
The compact curve is realized by marked modular
correspondences rather than identifying this solvable
affine quotient with its nonabelian simple group.

**Joint 5/7/11 seam.** At 385, 3 itself has order
lcm(4,6,5)=60. The slopes 3 and4 are both squares mod11,
and chi5=chi7 (3 nonsquare at 5 and7, 4 square at both).
Thus the slope group is contained in a set of
4·6·5/2=60 elements, so equal, with all translations
from the commutator. Exact order 60·385=23100.
This is a subgroup of KQC's full shortcut slope action,
not three independent local rotations. At M=5·7^j·11 the
same proof works: 3 has order 60·7^(j-1), and the constrained
unit set has that size. Full group order 23100·7^(2(j-1)).
No independent arbitrary growth in 5/11 asserted here.

## SB-06 · Native bipolar Gamma and paid block aperture [PROVED LOCAL]

For actual prefix (H_i=3^i,P_i=2^V_i,C_i), keep
E_plus=C_i+H_i-P_i and E_minus=C_i-H_i+P_i. These are
cleared x-1 and x+1 translations (plus labels center +1).
The recurrences

    E_plus' = 3 E_plus + P_i(4-2^a),
    E_minus'= 3 E_minus+ P_i(2^a-2)

are the full integer version of TR/CR's normalized bipolar
Gamma. On A the minus forcing vanishes, on B the plus
forcing vanishes; H gives negative plus and positive
minus forcing. FT reserve increment is +1 on A, zero
on B, negative on H. A1/A2 only histories have no inverse
winding debt (a0 equals a), but B still contracts real
x-1 and charges the expansion frame. These are not a
single shared elapsed-time resource.

Record every microcut state, C_i, V_i, centered signed carry,
both pole depths plus a root flag (v2(0) represented by
flag, not finite depth). Record on executed edges original a,
sibling source and a+2, odd/even lift. Mark actual block
starts with kind={A=1,B=2,H=3}, length, H surplus a-3,
completion flag, zero in interior slots. Root/censored
blocks explicitly incomplete. All lanes unwrapped integer
and chronological, not compressed block-time smoothing.
Use native AO-2 finite G_z=(I-16 L_-)^(-z), integral z,
G_-z inverse, native Talisman paired turns at admitted
constant good-prime bank, CRT sew then invert. Check
bipolar, exact edge, sibling and mod-bank boundary
residuals. Preserve full raw and dressed lanes. No
nonlinear valuation extraction or variable-precision
commutation claim.

Independent sparse block decoder consumes four supplied
microstep-aligned header lanes, public source,N,V, bank
M>max(N,max(0,V-N-2)), M>=5. Each length <=N and H
surplus <=V-N-2. Decode integer headers, reject nonzero
interior, malformed high mark or noncanonical completion,
reconstruct whole word, replay from original x and
recompute every carry. No source endpoint, original
exponents, prefix ticks or carry lane passed to decoder.
This sufficient bound is not a claim of optimal minimal
information, and cannot obtain future data. Partial final
staircase is never silently marked complete.

Formal seam word uses its OWN four-arrow affine comparison
clock (f^-1,R^-1,f,R), not a selected Collatz timeline. Store
each cumulative rational affine matrix with both signed
numerators and common denominator (2/3 powers). Dress with
native Gamma and read by admitted Talisman; invert Gamma,
only divide by denominators that are units at declared
bank and check final (1,1). This tests the exact formal
commutator without presenting it as an actual acted path.

## SB-07 · Remaining frontier [OPEN]

Switching rigidity is substantially stronger than isolated
pole pictures. A and B runs have exact finite binary fuels;
two-block subcritical AB never strictly grows and subcritical
strictly growing BA must sharply shorten next B. But a
selected history can have supercritical pairs, high discharges
that reset both pole depths, and arbitrarily many growing
finite prefixes on varying sources. No universal source
bound on total renewal or odd flux has been obtained. The
next lamp is a chronological rank-aperture compiler on
maximal switches and H resets with the original-source
reserve and real altitude. In particular seek a genuine
bound on aggregate supercritical pair recycling before
first descent, testing RC-05 free recharge and FT-05
all-one null expansion charge, and distinguish actual
subcritical equality from a modular ghost. No global
termination claim follows from the formal affine commutator.
