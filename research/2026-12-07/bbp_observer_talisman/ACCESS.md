# Can every clock find a witness locally?

The talisman can tell an observer what to look for before it knows which clock supplies it. Consider one specific task. At a clock $n$ and a declared harmonic $h$, look for a clock $m$ whose phase nearly cancels the phase at $n$. Two questions have different experimental answers. How close must the witness be? Can all observers use their witnesses together without spending the same clock many times? The latter question gives a finite certificate for cancellation on the original chronology.

## The available observations

Use the [canonical source and Weyl target](../../../docs/PI_NORMALITY_FRONTIER.md), $x=\pi/16$, $U_0=0$, $y_n=\{16^nx\}=\{U_n+T_n\}$, and $e(t)=\exp(2\pi i t)$ in turns. For the general lemmas $x$ can be any real and $y_n=\{16^nx\}$. Give every clock in the integer shell $I_B=\{B,\ldots,2B-1\}$ weight $1/B$. Fix $h\in\mathbb Z\setminus\{0\}$, angular tolerance $0<\tau<1/2$ and a physical clock radius $R\ge1$. Build a bipartite graph on two copies of the shell. The allowed witness pairs satisfy

~~~math
0<|m-n|\le R,\qquad
\big\|h(y_m-y_n)-\tfrac12\big\|_{\mathbb T}\le\tau.
\tag{1}
~~~

Here $\|t\|_{\mathbb T}=\min_{a\in\mathbb Z}|t-a|$. A chart centered at $n$ can query the clock offsets in its menu, obtain source-certified enclosures, and tighten them. It may examine a candidate without knowing the sign of the final shell mean. The menus use both temporal directions. An implementation with forward-only physical steps can record the two indices when the later observation arrives. A hard online deadline or a compulsory forward-only matching would be a different experiment.

One precise category of access is the poset of finite query records for this fixed shell and menu. An arrow appends authorized clock queries or replaces an enclosure by a certified subinterval. Composition is successive refinement. Smaller records are recovered by forgetting the extra evidence. For a record $a$, let $G_a^-$ contain certified edges and $G_a^+$ contain every allowed pair the record has yet to exclude. Then $G_a^-\subseteq G\subseteq G_a^+$. Along an arrow $a\to b$, $G_a^-\subseteq G_b^-$ and $G_b^+\subseteq G_a^+$. This is an order-theoretic access model. Observation probabilities on this shell come from its declared counting measure. A jump between clocks needs an allowed offset.

**Cost of observing the original BBP phase.** The [four-pole tail bound](../../../docs/PI_NORMALITY_FRONTIER.md) gives $0<T_n<b_n=r(n+1)/15$. The raw test on $h(U_m-U_n)$ differs in turns from the completed test by at most $\gamma_{nm}=|h|(b_n+b_m)$. Thus a raw distance at most $\tau-\gamma_{nm}$ certifies an edge, and one above $\tau+\gamma_{nm}$ excludes it. Leave the intervening band unresolved or sum further rational tail terms, bounding the remainder after $s$ terms by $16^{-s}b_{n+s}$. For fixed $h$ these guards tend uniformly to zero on late shells. For the canonical irrational completed orbit and rational $\tau$, distinct indices cannot hit the boundary exactly, since $h(16^m-16^n)x$ is irrational. Arbitrary rational controls can land on a boundary and require explicit endpoint handling. A report should record queried offsets, precision, rejected queries and ambiguous pairs. The prespecified radius permits up to $2R$ candidate queries per clock. An observer can maintain its exact rational state by one four-pole recurrence per tick and retain the last $R$ states. It can also derive a forward candidate at lag $k$ from its current state and the next $k$ forcing values. The cost of acquiring the initial state and the growing register precision belong to the implementation. The error above compares the two actual endpoint tails, even if the raw lag is formed by forward recurrence.

## Matching and the dual cut

**Finite theorem (paper derivation).** Let $d=1-\nu(G)/B$, where $\nu(G)$ is the maximum number of disjoint left–right pairs. Then

~~~math
d=\max_{A\subseteq I_B}\frac{|A|-|\Gamma(A)|}{B},\qquad
\left|\frac1B\sum_{n\in I_B}e(hy_n)\right|
\le d+(1-d)\sin(\pi\tau).
\tag{2}
~~~

Any matching must leave at least $|A|-|\Gamma(A)|$ left vertices unmatched. For the reverse inequality, choose a maximum matching and follow alternating paths starting at unmatched left vertices. Traverse unmatched edges left to right and matched edges right to left. Every reached right vertex is matched, since an unmatched endpoint would augment the matching. The reached left set $A$ consists exactly of unmatched starts and matched partners of reached right vertices. Its full neighborhood is the reached right set, since the matched neighbor of a reached matched left vertex already lies on the path. This gives equality, including $A=\varnothing$ for a perfect matching. For the second inequality, add the two copies of the same shell sum. Each matched pair contributes at most $2\sin(\pi\tau)$ in modulus by (1). Each of the $2Bd$ remaining terms contributes at most one. Divide by $2B$.

A matching in $G_a^-$ gives an upper bound on the remaining deficit. A set $A$ with too few neighbors even in $G_a^+$ gives a lower bound. In particular $d(G_a^+)\le d(G)\le d(G_a^-)$. Shrinking this bracket measures what the observer learned. The actual value of $d(G)$ measures what its source and menu can supply. At fixed $h=1$, any certified positive lower matched fraction $c$ on all sufficiently late shells for a fixed $\tau<1/2$ would already give $\limsup_B|W_B(1)|\le1-c(1-\sin(\pi\tau))$, meeting the repo's R1 and hence R0. This source estimate is open.

**Hostile finite control.** On a four-site labelled array take phases $+1,+1,+1,-1$ and allow all opposite-sign pairs. Every site has a witness and a fully observed chart gives every correct answer. The three positive left sites share one negative right site. A maximum matching covers two left sites, so $d=1/2$, exactly the magnitude of the mean. With two of each sign one gets $d=0$ and zero mean. These are synthetic controls for the inference from local coverage to cancellation.

## A finite BBP shell where every clock sees a witness

**Observed on the canonical zero seed.** Fix $h=1$, $R=32$, $\tau=1/16$ and the 32 clocks from 32 through 63. Every one of the 32 clocks sees an admissible partner. Only 28 can be matched simultaneously between the two copies. The certificate below supplies 14 disjoint unordered pairs, usable in both directions, and a set of 18 left clocks with only 14 possible right neighbors. The lower and upper bounds meet. All 496 pair decisions cleared the analytic tail guard using exact fractions at depth zero. This is an actual occupancy failure on a finite π shell, with no inference about later shells.

Run this from the repository root to verify the primal and dual certificates directly.

~~~python
from fractions import Fraction
from itertools import combinations
from observational_succ.duck_bbp import lifted_orbit, source_tail_budget

clocks = range(32, 64)
phase = {n: lifted_orbit(n) % 1 for n in clocks}
edges = {n: set() for n in clocks}
for n, m in combinations(clocks, 2):
    gap = abs((phase[m] - phase[n]) % 1 - Fraction(1, 2))
    guard = source_tail_budget(n) + source_tail_budget(m)
    assert abs(gap - Fraction(1, 16)) > guard
    if gap < Fraction(1, 16):
        edges[n].add(m)
        edges[m].add(n)

pairs = [(32,47), (33,39), (34,58), (35,36), (37,54), (38,44), (40,42),
         (41,43), (46,55), (48,50), (49,56), (52,61), (53,63), (59,62)]
cut = {32,34,35,37,39,40,41,44,45,46,48,49,51,52,53,57,59,60}
assert all(edges.values()) and all(m in edges[n] for n, m in pairs)
assert len({v for pair in pairs for v in pair}) == 28
assert len(cut) - len(set.union(*(edges[n] for n in cut))) == 4
~~~

The same exact guard had zero ambiguous pairs for all nine settings below. Each cell shows the number of clocks with some witness and the maximum number simultaneously matchable. A direct signed four-pole implementation with unreduced rational states and a separate sparse matching implementation reproduced every count. The two calculations share the same source identity and tail theorem.

| Shell start and size $B$ | $R=2$ | $R=8$ | $R=32$ |
|---:|---:|---:|---:|
| 32 | 13 / 12 | 24 / 20 | 32 / 28 |
| 64 | 23 / 18 | 59 / 48 | 64 / 62 |
| 128 | 53 / 44 | 113 / 96 | 127 / 118 |

## The price of a fixed clock radius

**Countertheorem (paper derivation).** Even on a base-16 normal orbit, the limiting fraction of clocks with at least one candidate in (1) is at most $\min(1,4R\tau)$ for fixed $R,\tau,h$. For a positive lag $k\le R$, the test asks whether $h(16^k-1)y_n$ lies within $\tau$ of $1/2$. This integer multiplier is nonzero, so the preimage of the target arc has Haar length $2\tau$ and a finite boundary. Equidistribution gives this same limiting frequency on the chronological shells as $B$ tends to infinity. Negative lags have the same bound after shifting the starting clock by $k$, costing at most $2k/B$. Sum over the $2R$ possible lags. The fraction matchable is bounded by the fraction with a candidate. For fixed $R$, the latter bound tends to zero as $\tau$ shrinks. A normal carrier itself therefore defeats the precise version of the compass that promises near-exact direct cancellation at uniformly bounded clock distance.

## What a growing radius can recover

**Converse on a normal orbit (paper derivation).** Choose integers $k,L\ge1$, set $Q=16^k$, $R=kL$ and $\tau=1/Q$. On any base-16 normal orbit, for each fixed $h\ne0$,

~~~math
\limsup_{B\to\infty}d(G_{B,h,R,1/Q})\le\sqrt{Q/(2L)}.
\tag{3}
~~~

Partition a chronological window of length $R$ into the $k$ residue classes of its within-window offset modulo $k$. Bin $\{hy_n\}$ into the $Q$ half-open cells $[j/Q,(j+1)/Q)$. In each class there are $L$ samples. Match each cell $j$ to its opposite cell $j+Q/2\pmod Q$, in both directions between left and right copies. Members of opposite cells satisfy (1). With counts $C_j$ the number left unmatched in that class is exactly $\sum_{0\le j<Q/2}|C_j-C_{j+Q/2}|$.

To evaluate the window average under Haar, its starting phase $u$ is uniform. For each offset class $s$, $\{16^sh u\}$ is also uniform. The $L$ cell labels then read successive disjoint $k$-hex-digit blocks of this one uniform phase. In the uniform phase coordinate, a cylinder specifying any sequence of these labels has length $Q^{-L}$, so the labels are independent and uniform within that class. Consequently $C_j-C_{j+Q/2}$ has mean zero and variance $2L/Q$. Cauchy–Schwarz bounds its expected absolute value by $\sqrt{2L/Q}$. Summing over the $Q/2$ opposite pairs and dividing by $L$ gives the bound in (3) on the expected unmatched fraction. The calculation sums expectations over offset classes without assuming independence between them.

For fixed $h,k,L$, this window statistic is a bounded step function of its starting phase with a finite boundary. Normality gives convergence to the Haar integral over **all** window starts in the shell. To realize a single matching, consider the $R$ offsets of a disjoint length-$R$ block tiling. Each wholly contained window occurs in one tiling. Averaging unmatched fractions over tiling offsets costs at most an additional $2R/B$ for partial endpoint blocks. At least one tiling achieves that average, and its within-block matchings are disjoint. This proves (3). Independence enters only in evaluating Haar under the normal-control hypothesis.

**Equivalent test with quantifiers.** The completed base-16 orbit is normal exactly when, for every fixed $h\ne0$ and $\eta>0$, there exist a finite radius $R$ and a rational $0<\tau\le\min(\eta,1/4)$ such that $\limsup_{B\to\infty} d(G_{B,h,R,\tau})\le\eta$. For necessity choose $k$ with $1/16^k\le\min(\eta,1/4)$, then $L\ge16^k/(2\eta^2)$ in (3). For sufficiency apply (2) at arbitrarily small $\eta$ and use the all-integer-shell Weyl criterion. Equivalently, for bounded phases, if every doubling shell mean tends to zero, recursively split a prefix at its half-length. The total mass of late shells has arbitrarily small mean, the initial finite prefix has vanishing weight, and integer rounding costs $O(\log N/N)$.

**Verdict and next probe.** This recovers the global target using locally testable witnesses, with the required growth of reach exposed. The canonical source-specific work is to construct enough disjoint edges from the four signed poles, zero seed and controlled real tail at predeclared $h,R,\tau$ on all large shells. Solving the completed circle matching after reading every phase can audit a proposed policy, but gives no independent source estimate. First compare its certified matched fraction against unrestricted opposite-bin pairing and record a maximum-deficit cut when local availability is high but pairing stalls. Earlier work tests double-return tent energy and constructs a signed objective frame. The selected π estimate remains open. See the [short-lag carry criterion](../interferentia_causal_horizon/LOCAL_LAGS.md) and the [signed objective frame](../interferentia_global_observer/GLOBAL_FRAME.md).
