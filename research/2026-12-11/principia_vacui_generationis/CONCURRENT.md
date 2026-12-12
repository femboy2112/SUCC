# VG-09 — Concurrent SORTITIONIS crosswalk and optimal boundary compression

While VG-01–08 were being developed, [PR #893 PRINCIPIA SORTITIONIS](https://github.com/femboy2112/SUCC/pull/893) landed on a separate main-based draft at [f6cc4a2ed7eede857131338a15d3e6c5e1655678](https://github.com/femboy2112/SUCC/tree/f6cc4a2ed7eede857131338a15d3e6c5e1655678/research/2026-12-11/principia_sortitionis). Read its full README V-01–05; it supplies a different, positive five-channel sampler with 15 marked nonzero-digit branches, an overlapping conditional-phase identity and martingale ledger, a finite-state obstruction and a stronger rational-moment shadow preserving all fixed polynomial endpoint orders. We do not claim priority over this concurrent work, or independently recertify its rational-moment construction. The one-threshold sampler VG-01, reversible interval exchange, Gaussian witness VG-04, CUCC information readout VG-06 and entropy transport VG-07 are distinguished here. No merge or changes to the sibling packet.

In particular, V-05's rational-moment shadow is stronger in force asymptotics than VG-08's elementary rational-function-tail control. VG-08 additionally retains odd reduced denominators and the exact whole-hex stopping law. Do not assume V-05's individual perturbed moment denominators are odd. Its finite-state rational absorption theorem is inherited; finite expected random bits do not make this an exactly realizable fixed finite-state machine.

## Optimal compression theorem (PROVED LOCAL)

Fix the literal exit shells J_n=[b^{-n},b^{-(n-1)}), b=16, and their prescribed accepted masses a_n=b^{-n}r_n. Consider ANY measurable event E' on this same uniform coordinate with Leb(E' intersect J_n)=a_n for every n. No assumption about its subinterval layout, extra channel marks, or regularity. All such events have probability alpha and the same all-zero-cell conditional probability T_k. Let p_C be conditional acceptance of E' on each length-k b-adic cylinder C. For an exit shell n≤k, there are M=(b−1)b^{k−n} such cylinders, each of mass b^{-k}; their conditional probabilities p_1,...,p_M lie in [0,1] and sum to s=b^{k−n}r_n. Since r_n has odd nonunit denominator, s is nonintegral.

For any finite list p_i∈[0,1] with prescribed sum s, every concave continuous function f:[0,1]→R with f(0)=f(1)=0 satisfies

    sum_i f(p_i) ≥ f({s}).                                     (VG9a)

Proof: the polytope {p∈[0,1]^M:sum p_i=s} is compact. Its extreme points have at most one coordinate strictly between 0 and 1: if two are fractional, opposite small increments express that point as a nontrivial midpoint. Conversely such points are extreme since the 0/1 coordinates are fixed under convex decomposition and the sum fixes the remaining coordinate. A concave function on a finite polytope has its minimum at an extreme point (every point is a convex combination of extremes; or repeatedly redistribute pairs until a boundary is met). The sole possible fractional coordinate is {s}. This proves the inequality, attained by packing the accepted mass contiguously in the first floor(s) full cells and one partial cell. For strictly concave f, equality requires such an extreme layout in each shell at that aperture.

Take f(p)=p(1−p), or f(p)=−p log p−(1−p)log(1−p) with 0 log 0=0. Thus the merged threshold event E of VG-01 simultaneously minimizes conditional variance and conditional binary entropy at EVERY complete-hex precision k among all layouts preserving the same shell masses. Its L² residual is exactly b^{-k}V_k, with

    b^k ||1_E'−E[1_E'|F_k]||² ≥ V_k.

It also minimizes the number of unresolved cylinders: nonintegral s forces at least one partial cell in each of the k earlier shells, and the all-zero cell is partial since 0<T_k<1. The VG-01 layout attains k+1 for every k. Consequently the expected digit cost b²/(b−1)² is the exact optimum in this restricted model: every correct decision reading the uniform input as successive complete hex symbols must wait at any partial cell, hence P(L>k)≥(k+1)b^{-k}; our threshold comparator attains equality. This is not a lower bound for arbitrary Bernoulli factories, bitwise interleaved decision rules, or other allocations of shell masses. The positive marked-channel representation may retain additional provenance deliberately; do not discard those marks when individual lane authentication is required.

## Actual split-channel crosswalk and robust Gaussian theorem

In SORTITIONIS use the zero-based k' = n−1 positive split, multiplicities c_j=(4,4,4,2,1) and q_(n,j)=1/[(8n−7+j)(8n−6+j)]. Since sum c_j q_(n,j)=r_n, its event preserves exactly the same exit shell masses as VG-01. At clock k≥n its conditional partial-cell list consists (ignoring fully decided cells) of c_j copies of {b^{k−n}q_(n,j)}, with zeros allowed for nonstraddling cases. Their sum has fractional part p_(n,k)={b^{k−n}r_n}. Therefore both models have exactly the same aggregate fractional mean at every clock. VG9a gives

    sum_j c_j {b^{k−n}q_(n,j)}(1−{b^{k−n}q_(n,j)})
         ≥ p_(n,k)(1−p_(n,k)).

The all-zero probability is common. This proves an exact source-preserving compression of the marked positive lanes into the minimal unresolved variance, but not a new source estimate or a proof that lane labels can be recovered from their sum.

More strongly, for ANY such layout E', take independent Bernoulli continuation draws of its conditional partial-cell probabilities at each fixed k, retaining the clock. Its centered integer-valued sum has variance at least V_k by VG9a, and therefore the unconditional high-variance witness in every logarithmic window in VG-04 transfers. Independent-summand Berry–Esseen again bounds the standardized distribution error by C/sigma, giving the same O(sqrt(log B/B)) witness rate. Its fractional centered sum is exactly −{b^k alpha}, by the general conditional mass identity (fully decided cells contribute integers). This is a robustness theorem for the native shell masses: **even the minimal-variance arrangement has recurring Gaussian-scale noise, yet every arrangement preserves the same microscopic arithmetic phase**. It is not a theorem about a single unreplicated physical vacuum. A finite arbitrary layout may require access to conditional probabilities that is not computable from its description; the statement is mathematical, with explicit effective comparators for the two named BBP layouts. No conclusion of normality from Gaussianity.

## Receipt

Executed separate standard-library script concurrent.py (no module import), output concurrent.txt:
    9,324 finite rational variance-extremum controls;
    8,256 literal split/merged boundary mass and variance comparisons;
    128 whole-clock phase and variance comparisons.

Git blob hashes: concurrent.py 6c9ef85f4f60d5f727e4669126517d1bdd737881; concurrent.txt 40cff5cfb4d944c7eb41a942671f4c68fced29b4. SHA-256 1b359ca255f56fa272198e22b70f0b67f244052f019ff2566df3f095268d63c0 and 941c4a89341495fc21535b29e5d74270514b57a2f6c56687a8e127b891f48642. Exact checks, not a finite proof of Berry–Esseen, optimality at all depths or the normality target. The latter claims have the scope stated in the paper proof. The other packet, main and previously tested files remain untouched. No full checkout, required root suite, provenance verifier, observer/ordinal probes, Lean, hosted CI or external review verified. VG-09 is PROVED LOCAL; actual signed fractional-phase cancellation remains OPEN.
