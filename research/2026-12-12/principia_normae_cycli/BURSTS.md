# NC-05–06 — Expansion-burst necessity and finite normalized cycle certificates

## NC-05. Necessary bursts on every nonterminating positive trajectory (PROVED LOCAL)

Use u>0 from QUOTIENT. A valuation 1 increases u by (3u+1)/2, ratio <=2; a=2 contracts by 3/4, a>=3 gives ratio <=3/8 when endpoint positive (actually strict). Thus a nonterminating trajectory must have infinitely many a=1 injections: otherwise every sufficiently late step contracts u by <=3/4, contradicting positive integrality. Group complete inter-injection blocks starting at a=1 and ending just before the next a=1. Each consists of one injection and k>=0 non-1 steps. Call a block short if it is exactly (1) or (1,2), so its following injection makes pattern (1,1) or (1,2,1). All other blocks are long.

A short block has ratio <=2. Any long block containing an a>=3 has ratio <=2*(3/8)=3/4. A long block containing no a>=3 must begin (1,2,2), whose ratio on u is
    (27u+9)/(32u).
Its starting u is odd, and u=1 cannot realize (1,2,2): x=3 ->5 and next valuation 4. Thus u>=3 and the ratio <=15/16. Further a=2 steps only decrease it. Accordingly every long block contracts by a uniform factor <=15/16.

For any r complete inter-injection blocks in a nonterminal prefix starting at u_*, let b_r be the number short. Positive integrality gives
    1 <= u_end <= u_* 2^b_r (15/16)^(r-b_r).
Taking logs,
    b_r/r >= [log(16/15) - log u_*/r] / log(32/15).
Hence every nonterminating positive trajectory has infinitely many occurrences of one of the two short patterns, and its liminf short-block fraction among injections is at least log(16/15)/log(32/15)>0 (about 0.085). This is not a density statement in all original clocks, since block lengths vary. Avoidance of both patterns after a finite time suffices for actual termination.

If an orbit never repeats (hence u->infinity), the injection ratio tends uniformly to 3/2 along late clocks. The short and long block ratio bounds then improve to 3/2+o(1), 27/32+o(1) respectively (long block with a>=3 costs at most 3/8 times injection, which is smaller). Applying the same product argument to late blocks with a fixed arbitrarily small error and taking limits proves
    liminf b_r/r >= log(32/27)/log(16/9)
for a hypothetical escaping positive trajectory (about 0.295). This is a necessary burst-pattern constraint, not a selected frequency estimate. A short pattern can occur on an actual terminating orbit; it is not a divergence detector. A cycle-relative null signature does not by itself prohibit those patterns.

## NC-06. Count-only necessary inequality for nontrivial cycles (PROVED LOCAL, exact finite certificate)

Suppose a nontrivial positive accelerated cycle has r>=1 injections a=1 and k>=0 non-injection steps; let m=r+k and H=sum_(a>=2)(a-2)>=0, K=r+2k+H. The r>=1 follows from strict contraction if every a>=2. Suppose u>=L>=1 at every vertex. Then the ratio of an injection is <=(3/2)(1+1/(3L)), all other ratios <=3/2^a. Product over a period is 1, so
    1 <= (3^m / 2^K) (1+1/(3L))^r.
The original positive affine constant C_m>0 and cycle equation 2^K x_0=3^m x_0+C_m also force 2^K>3^m. Thus
    3^m < 2^K <= 3^m (1+1/(3L))^r.                 (NC6)
This uses r rather than m in the correction from the inhomogeneous forcing, because cycle-neutral and high-removal steps have no positive centered injection. It supplies a necessary bound on the minimum state u_min <= 1/[3((2^K/3^m)^(1/r)-1)] by setting L=u_min. No claim of optimality versus classical cycle inequalities.

The finite signature filter is particularly efficient because for fixed r,k, the smallest possible K is max(r+2k, floor(log2(3^m))+1). If this K fails the upper bound, all larger ones fail. Further, write A=(3L+1)/(2L), giving 1<=A^r (3/4)^k 2^-H. Whenever A<(4/3)^2, k<2r. The finite count search is therefore a certificate over 2r count classes per r; no simulation of all possible arrangements or numerical logarithmic comparisons needed.

Both focused implementations independently iterate the actual accelerated odd seeds 3..2001 to 1 (1 already fixed). They agree on 1,000 seeds and 24,703 accelerated steps, longest 66. Thus any hypothetical nontrivial positive cycle has u>=1001 (a cycle visiting an already-terminating seed is impossible). Use L=1001, A=3004/2002, and exact integers for (NC6). For r=1..34 and 0<=k<2r, every class fails; first unexcluded minimum K class in the scan through r=35 is
    r=35, k=6, m=41, K=65, H=18.
This proves no nontrivial positive cycle can have <=34 valuation-one injections per accelerated period, within the finite seed-check certificate. The candidate at r=35 passes only this necessary inequality; no existence of a word, state or cycle inferred. The result is a deliberately modest check of the cycle-normalized method, not a new world-record cycle bound or a replacement for much stronger known Collatz verification methods. We did not use external verification bounds.

Earlier in the same Python replay a direct word census for r<=8 enumerates 279,003 words starting at an injection and satisfying A^r(3/4)^k2^-H>=1, with count matched to combinations and weak compositions. Each has 2^K<=3^m, so none yields a positive affine fixed point. The count-only filter supersedes that expensive check; the receipt retains both. The JS implementation independently computes the minimum K via repeated shifts rather than bit_length and confirms the exact count gate through 35.

## Next discriminator

The proof obligation is not showing the trivial signature has a simple normal form; it does. It is excluding arbitrary persistent injection-burst patterns or bounding the actual denominator debt for each seed. The exact count gate rules out limited cycle shapes, not large cycles or divergence. Use new constraints from the true word/source, not a reference Haar law on valuation words, an alternative seed, a fit to small trajectories, or a computational-vacuum assumption. The new normalization produces a clean target without pretending the target has been solved.
