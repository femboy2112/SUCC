# PRINCIPIA DISSIPATIONIS TERNARIAE
## The N-rail inverse ground, exact affine charge, and chronological reserve reuse

2026-12-31, direct additive child of CURVATURAE PRIMITIVAE (#1243).
The integer residual is 1 in the actual affine arrow. We construct a
conservative reverse routing of that residual, prove its exact
Gamma/parity intertwiner, identify the ground or chirality obstruction
at the end of each native Ping-Pong shadow, and bound repeated
Gamma-priced historical reserve use on a fixed origin. This is an
arithmetic charge model, not joules or watts, and not a proof that
every forward orbit reaches 1.

### DT-01 — N-rail grounding (PROVED)

On the positive odd carrier x=2z+1, z in N_0, the actual accelerated
arrow is y=(3x+1)/2^a, a=v2(3x+1)>=1. Hence y is odd and not divisible
by 3. For inverse root y odd prime to 3 there is a unique minimal
positive admissible letter a0=2 if y=1 mod3, a0=1 if y=2 mod3.
All odd integer predecessors, with no missing rank, are

    a=a0+2k,  x_k=(2^a y-1)/3,  k>=0,
    x_(k+1)=4 x_k+1,
    x_k=4^k x_0+(4^k-1)/3.

The last x_0 denotes this inverse rail's first predecessor, not
the forward orbit's origin. Its N ranks satisfy z_(k+1)=4z_k+2.
All inverse sources have y's sign; the negative version is used
only for formal signed references, not as a positive Collatz orbit.
Modulo 3 the predecessor rank cycles through all three residues.
Exactly every third inverse atom is a multiple of 3, and no such
odd atom has any accelerated odd predecessor. These are absorbing
ground leaves. The graph is unfolded into marked inverse histories;
a repeated state, e.g. the self-loop of 1, does not create a new
independent arithmetic integer.

### DT-02 — conservative dyadic current and full grounding (PROVED model)

Normalize the dyadic cylinder masses 2^-a over admissible letters.
Uniqueness within that prescribed base distribution follows from
normalization. (The odd 2-adic valuation cylinder has one residue
mod 2^(a+1) within the odd inputs, giving 2^-a; conditioning only
on the inverse parity, not on the exact landing integer.) Then

    q_a = 3/2^(a+(a mod2)),
    q_k = (3/4) 4^-k,
    sum_(k>=0) q_k=1.

This is a declared, canonical parity-normalized dyadic routing
model. It does not assert a stochastic distribution of letters
along one forward orbit, and arithmetic does not uniquely force
a physical charge distribution among predecessors absent the
dyadic routing convention.

For r the first ground rank, r in {0,1,2}, the exact one-hop
ground mass is g= (3/4)4^-r/(1-4^-3) = (16/21)4^-r.
The remaining mass is 1-g.

| y mod 9 | a0 | r | ground mass |
|---|---:|---:|---:|
| 1 | 2 | 2 | 1/21 |
| 2 | 1 | 2 | 1/21 |
| 4 | 2 | 1 | 4/21 |
| 5 | 1 | 0 | 16/21 |
| 7 | 2 | 0 | 16/21 |
| 8 | 1 | 1 | 4/21 |

Each active root discharges at least 1/21 per inverse layer.
For mass c at a non-ground root and unrestricted branching,
active mass after L layers is <= c(20/21)^L. All transitions
have nonnegative normalized weights, so induction on the countable
path layers (nonnegative sums) and passage to the limit prove that
all c is absorbed in the ground leaves of this *root's* inverse
history, with no infinite-path residual mass. No assertion about
coverage by the root 1 or common origin of arbitrary leaves.

Finite expansion records every emitted branch and separately
the unexpanded tail c 4^-K when keeping K ranks; ground plus
frontier plus all omitted rail tails equals c exactly. The ideal
unrestricted residual bound is not a claim that a truncated
expansion has routed its omitted mass; its explicit active
frontier is at most the full ideal residual. For 88 complete
reverse layers, the worst-case remaining fraction is
(20/21)^88 ≈ 0.0136566, not an arithmetic speed limit or 1.21 GW.
Nothing here fixes physical units or a maximum discharges velocity.

### DT-03 — coherent deep grounding apertures (PROVED)

For integer d>=0, a predecessor has v3(x_k)>=d iff

    2^a0 y 4^k ≡ 1 mod 3^(d+1).

Since 2^a0 y belongs to the residue class 1 mod3, the powers of
4 exhaust that group exactly: v3(4^(3^m)-1)=m+1 by induction
from (1+u)^3-1=u(3+3u+u²) when 3|u. Thus 4 has order 3^d
mod 3^(d+1), equal to the number of units congruent to 1 mod3.
There is a unique rank r_d mod M_d=3^d; the three candidate
lifts r_(d-1)+j 3^(d-1) have one valid residue. These give
coherent ternary digits of the deep ground aperture.

Exact current to the depth-d set, on one inverse step, is

    g_d(y)= (3/4)4^-r_d / (1-4^-M_d).

The mass to exact depth d is g_d-g_(d+1) (d=0 includes
nonground). For a nonzero fixed signed odd y, r_d is nondecreasing;
if bounded it is eventually constant, forcing a fixed predecessor
x_k=0 by divisibility by every power of 3, impossible for odd x_k.
Thus r_d→infinity and g_d→0. No charge disappears into a
zero integer or an infinite depth at one inverse step.

### DT-04 — CP bipolar reserve is a ratio of grounding aperture periods (PROVED)

For an actual non-ground root y, let sig=-1 if y=1 mod3,
sig=+1 if y=2 mod3, the native selected nonzero rail y+sig;
the exceptional zero rail at y=1 is separately masked.
Let h=v3(y+sig)>=1. For d=h-1, M=3^(h-1):

* sig=-1: y≡1 mod3^h; a0=2. 4^(k+1)≡1 implies
  r_d=M-1. Deep ground mass is 3/(4^M-1).
* sig=+1: y≡-1 mod3^h; a0=1. (-2)4^k≡1;
  squaring gives 4^(2k+1)≡1, and squaring is injective in the
  group of odd order M. Thus r_d=(M-1)/2 and deep ground mass
  is 3*2^(M-1)/(4^M-1).

This double-exponentially small deep ground charge is not the
total shallow ground charge. The code keeps the exact rank/period
symbolically for huge h and materializes rational mass only on request.

For CP's consecutive live marks i,j the local depths are
p_i=v2(x_i+sig_i), h_i=v3(x_i+sig_i). Let M_i=3^(h_i-1).
The previously derived reserve is exactly

    V_ij = 2^(p_i-p_j) (M_i/M_j).

Thus the ternary release is literally a ratio of two coherent
inverse grounding aperture periods, not merely a log analogy.
The old native recharge witness (CP) from target clocks 125→133
has h=7→5 and same sig=-1:

    old grounding depth 6, rank 728 mod729,
    new grounding depth 4, rank 80 mod81,
    M_i/M_j=9, binary release=1,
    homogeneous expansion G=6561/16384,
    primitive gain >3.6, normalized E within 10^-32 of 1.

The deep aperture contracts ninefold. This compares depths chosen
by the native local reserve, NOT masses at the same fixed depth.
It does not show that release of one charge unit can pay for an
arbitrary unweighted cofactor boost.

### DT-05 — actual Gamma charge and exact inverse intertwiner (PROVED)

With P_k=2^(sum a), H_k=3^k, Q_k=P_k/H_k and W_k=Q_k x_k,

    2^a x_(k+1)-3x_k=1,
    W_(k+1)-W_k=Q_k/3 = c_k.

The +1 is an exact additive residual, not a decrease in W. The
model assigns that normalized amount c_k to a packet rooted at
the landing x_(k+1), retaining original source clock and full
native Gamma/Ping-Pong/CP ancestry. DT-02 routes this packet
conservatively: direct ground + direct survivor = c_k, ultimate
ground over the unfolded reverse histories also equals c_k.
For finite trace n: total eventual ground charge of these packets
is W_n-W_0, by telescoping. Do not identify a packet's backwards
deposit with another packet's forward emission or erase multiplicity.
For an arbitrary distinct-source prefix AC bounds total c_k <
(2^40-1)x_origin. For an infinite nonrepeat fixed orbit, this
is uniform and aggregate packet charge therefore finite by
nonnegativity; interchange of countable sums is legitimate.
The repeated/steady ledger is retained but not eligible for the
distinct bound.

The bridge is exact at branch and paid-path level. Put
epsilon_k=a_k mod2. Then

    q_(a_k) Q_(k+1) = 2^(-epsilon_k) Q_k.

If s<=t are actual paid clocks and o(s,t)=sum_(s<=k<t) epsilon_k,
the inverse path weight is

    P(s,t) = product_(s<=k<t) q_(a_k)
           = Q_s/Q_t * 2^-o(s,t).

Hence a reference node amount c_t=Q_t/3 pulls back along its
actual paid history to c_s 2^-o(s,t). This is an exact
intertwining of inverse charge and native forward Gamma scaling,
with a chiral discount of one half per odd valuation letter.
It differs from the actual emitted packet at landing t (amount
c_(t-1)), whose mass at the historical node s<t is

    D_(s,t) = c_(t-1) P(s,t)
            = c_s 2^-o(s,t) (3/2^a_(t-1)).

No additional information is bought to traverse that word.
Pullback composition P(s,t)P(t,u)=P(s,u) follows from telescoping
and additivity of o. It is a scalar functor on the paid path
category; the sign mask labels the two reference rails. Drop the
parity discount and the weighted identity fails on every odd letter.
The dyadic conditional mark is a specified law, not a choice made
independently at each step.

### DT-06 — native Ping-Pong shadow: ground or forced chiral turn (PROVED)

At target t choose either signed rail x_t+sig. The reference root
is -sig (positive +1 for sig=-1, formal negative -1 for sig=+1).
Reverse the *actual paid word* using the true inverse minus arrow
X↦(2^a X-1)/3 on both actual and reference points. This is the
negative of DP's reverse_capacity plus-arrow on terminal sig.
For a shared integer suffix of length c,

    x_s - shadow_s = (Q_t/Q_s)(x_t+sig), s=t-c.

The exact integer suffix length is c=min(t,v3(x_t+sig)) from DP;
when the rail is zero it is all t, with zero marked separately.
For every s within paid credit, the two reference and actual
paths have identical admissible letters, hence identical prices
P(s,t). A positive reference corresponds to a true positive
inverse rail; a negative one only to the signed algebraic
comparison. At the end of a nonzero uncapped suffix (c<t),
v3 of the difference equals zero. The actual x_s is prime to 3
because s>0. The reference shadow_s is in a distinct residue mod3.
Therefore the next paid backward letter cannot apply:

* If shadow_s ≡0 mod3, it is a **ground** (no inverse letter).
* Otherwise its residue is the other nonzero class, all admissible
  inverse letters have **opposite parity**. This is a **chiral turn**
  out of the paid suffix, not a ground leaf.

If c=t the boundary is the fixed origin, not an unobserved
ground/turn. Both zero and unselected signs retained. This
proves the actual Ping-Pong chronological boundary is a grounding
OR parity obstruction; treating all reserve stops as ground is
false. CP's h7→5 witness stops at positive references 217 and 7,
both parity turns. Other actual roots produce ground stops.
The full reverse tree has exhaustive absorption (DT-02), but a
single paid shadow can stop well before reaching any ground.

### DT-07 — fixed-clock historical charge reuse rigidity (PROVED)

Take ANY actual finite nonvacuum segment x_s,...,x_t>=3, with
no distinctness required here. Count even letters e(s,t)=t-s-o(s,t).
For every even a>=2,

    x_next-1 <= (3/4)(x-1).

For every odd a>=1, since x>=3,

    x_next-1 <= 2(x-1).

Let L=bit_length(x_s-1). Group every three even letters using
(3/4)^3=27/64<1/2. Then e<3(L+o); otherwise
x_t-1 <= (x_s-1)2^o (3/4)^e <1, contradicting x_t>=3.
Thus for any finite endpoint N while all states remain nonvacuum,
the number A_m of clocks t from s through N with o(s,t)<=m
satisfies A_m<=3L+4m. (Includes t=s; count e+o+1.) Summation by
nonnegative layers gives

    sum_(t=s..N) 2^-o(s,t)
       = (1/2) sum_(m>=0) 2^-m A_m <= 3L+4.

Combining the exact intertwiner,

    sum_(t=s..N) c_t P(s,t) <= c_s (3L+4),
    sum_(t=s+1..N) D_(s,t) <= (3/2)c_s (3L+4).

The second follows from 3/2^a <=3/2. This is a uniform finite
bound **for one old fixed clock, against arbitrarily long
nonvacuum future history**, even if a nontrivial cycle were
to occur. No stochastic assumption, no distinctness, no bound
on the number of future steps. If an infinite nonvacuum future
exists, both positive series converge. They price passage along
the specific paid suffix, not all alternative histories that
happen to reach an equal integer.

At each native CR transition attach its single emitted packet
to all actually selected integer-suffix clocks, using the exact
path price. Preserve born, shared, newly unlocked, retired
and reference branch labels. Each (anchor,landing) share is
charged once, so the charge routed to any one old clock by all
subsequent active reserve events is bounded by its total D_(s,t),
including repeated unlockings. Retired clocks are kept as markers,
not fictitious current shares. Once the first actual 1 appears,
the raw zero/steady/merging bookkeeping remains, but this
nonvacuum price is not used.

### DT-08 — fixed-origin all-history reserve exposure (PROVED weighted)

For a fixed source x0, anchor clocks s in the distinct prefix,
Q_s<2^40 x0/x_s by AC. The DT-07 per-anchor packet bound is

   (3/2)c_s(3L_s+4) = (Q_s/2)(3L_s+4)
       <= (7/2)2^40 x0 bit_length(x_s)^2/x_s.

Sum over distinct anchors, using CP's exact squared-bitlength
shell moment M2(m), which tends to zero uniformly for
x_s>=32^m. Thus total paid Gamma-weighted repeated historical
reserve exposure on all distinct anchors is bounded by

    (7/2)2^40 x0 M2(m),

with uniform vanishing tails over high anchors. This includes
arbitrarily long future pricing for each anchor; no requirement
that the future eventually visits 1. On a hypothetical infinite
nonrepeat orbit it also gives finite positive joint sum over
anchor/landing pairs and hence tail exhaustion of the landing
index by nonnegativity. This is stronger than bounding a single
local release price, but the weights can become extremely small.
No bound on unweighted count, total released depth, or CP's positive
primitive-frame variation follows without new coercivity.

Countermodel to a careless charge-only proof: at steady x0=1,
Q_k=(4/3)^k, every positive packet is absorbed in the reverse
routing model, while total raw emitted charge through n is
(4/3)^n-1, unbounded. The distinct-prefix price counts only the
first steady arrow and nonvacuum historical credit excludes
vacuum clocks. Thus full inverse absorption cannot alone imply
finite raw emission, global forward convergence, or no cycles.
This control is actual arithmetic, not a hypothetical dynamical
system.

### DT-09 — conservative marked Riemann–Zappa splitting (PROVED)

At each paid source clock, split the packet into ground/survivor
fractions g,1-g, and separately Gamma amounts c*g,c*(1-g).
Retain original selected sign from its actual landing, raw and
block lags, exclusion and roof debt. Lift both descriptions to
GG, GS, SG, SS pair channels, plus total. Both cross terms are
essential: sum of the four products equals the full product.
For original equality kernel I,J and signed pair weights u,v,
motion obeys

    (vJ-uI)/|h|^s = u(J-I)/|h|^s + (v-u)J/|h|^s.

The four spectra add to the full channel in each linear
before/after/frozen/transport/within/cross/coarse/roof quantity;
absolute motion satisfies the triangle inequality (not generally
exact additivity). All CP and earlier AD/RC/TR marks remain as
native parents. With Gamma amounts, their total absolute weights
are finite on a distinct source prefix and conditionally on an
infinite nonrepeat orbit (DT-05), so pair absolute sums at
nonnegative inverse raw lag powers are bounded by products of
charge masses (and their tails vanish in the summable case).
Fraction-only weights do not acquire this bound: g>=1/21.
No Riemann hypothesis, completed zeta physical observable, or
ER=EPR identification invoked.

### DT-R — next dependency cut: native unweighted reserve coercivity

DT-04 gives exact inverse aperture geometry for the local reserve.
DT-06 connects the same reference depth to the paid chronological
suffix; DT-07/08 prove finite source-weighted reuse even across
arbitrary future horizons. Need an intrinsic lower price for
recurrent **unweighted** positive frame supplies, taking account
of deep ground mass tending rapidly to zero and chiral turns.
Simply treating every newly revealed clock as an independent
purchase, or assuming a probability law along the forward orbit,
would misprice already-paid information. The actual CP moving-origin
counterexample survives. No global Collatz proof, cycle exclusion,
OT-08, or physical EHHS conclusion.
