# TE-01–03 — Latest-safe intervention and arithmetic resolution

## TE-01. Exact latest-safe stopping in a finite information-state game (PROVED LOCAL)

Let t=0,...,T be discrete clock times, and I_t a finite set of information states, including source candidate set, known control state, instrument/deadline/energy budget and transcript. A safe subset S_t is given. Each available action a at v∈I_t has a known nonempty successor set F_t(v,a)⊂I_{t+1}; this must include every actual possible outcome. If the wait action is absent it is considered unavailable, not an empty successor set. Actions may not alter a fixed source's arithmetic law. Physical delays are represented explicitly by the time and state/budget. Let S_T also encode the required terminal objective. Define backward:
\[
V_T=S_T,\quad V_t=\{v\in S_t:\exists a,\ F_t(v,a)\subseteq V_{t+1}\}.
\]
By backward induction V_t is precisely the set with a policy ensuring safety through the terminal objective against every allowed successor. Necessity: any winning action must lead exclusively to winning states. Sufficiency: choose a witnessing action and subsequent winning policies. This is standard robust reachability/viability applied to the fellowship.

Define a policy to wait whenever available and F_t(v,wait)⊂V_{t+1}. Otherwise, if v∈V_t, choose a witnessing intervention. If v∉V_t, return NOT_VIABLE relative to this model, not impossibility in reality. Along a viable trajectory, the first non-wait-compatible time
\[
\tau_G=\inf\{t<T: v_t\in V_t,\ \text{wait unavailable or } F_t(v_t,\mathrm{wait})\not\subseteq V_{t+1}\}
\]
is an observable stopping time for the information-state filtration, because membership and successors are known at t. This policy preserves viability at every clock. At the first forced intervention, no policy continuing to wait can guarantee safety from that state; before it, continued waiting has a certified viable continuation. Thus latest safe *first* intervention along the waiting history, not necessarily unique or globally optimal in energy, total number of actions, or utility. A fully calibrated transition model is an assumption, not inferred from arithmetic coherence. With no legal action/complete model there is an access/probe gap.

**Non-oracle boundary.** Two source worlds with identical current transcript but different actual latest deadlines d1<d2 cannot be assigned different deterministic decisions on that transcript. If intervention must occur by d1 in world 1 and is considered premature before d2 in world 2, neither deterministic nor randomized policy can guarantee both exact deadlines unless a discriminating observation arrives by d1. A robust policy uses the earliest deadline among indistinguishable relevant possibilities; this can be early for the realized world. The author's ideal is achievable relative to certified viability, not always relative to hidden reality. Calibration positive: known deadline and effective action; negative: no viable state; mutation: wrong transition model omits losing successor. A finite game with known complete states is not an infinite-horizon decidability theorem.

## TE-02. Guard spectral deadline (PROVED LOCAL, classical alternating projections)

Retain SO-02: fixed finite orthogonal projections P,Q onto compatibility and independently authenticated anchor subspaces, R onto their intersection, c=||QP-R||<1. The guard H_G=2I-P-Q obeys H_G≥(1-c)(I-R); ||H_G^+||≤1/(1-c). For k≥1,
\[
\|(QP)^k-R\|=c^{2k-1}.
\]
For completeness write P0=P-R,Q0=Q-R and A=Q0P0; (QP)^k-R=(Q0P0Q0)^{k-1}A. Its product with its adjoint is (Q0P0Q0)^{2k-1}, giving squared norm c^{4k-2}, since ||Q0P0Q0||=c². Thus equality, not merely a sufficient upper bound. This is the classical alternating-projection rate (SO-02 cites Kayalar–Weinert). For 0<c<1, 0<η<1, the exact minimum number of full sweeps k≥1 for uniform operator-norm residual ≤η is
\[
k_{\min}=\max(1,\lceil(1+\log\eta/\log c)/2\rceil).
\]
For c=0 one sweep. If a sweep takes one unit of the calibrated clock, constraints are fixed and a known deadline T requires this residual, the latest starting time is T-k_min (or already not viable if fewer ticks remain). Starting later fails the worst-case operator-norm target. This does not assert every actual input requires that many sweeps; no recovery guarantee for Rψ=0, no normalization of annihilated states, no source authentication from a well-conditioned but wrong Q. Finite c<1 can approach 1 under growing aperture; the gap bound is a susceptibility diagnostic, not actual physical time unless an independent time/cost calibration is given.

Under a common unitary chart change H_G, its Green operator and R transform covariantly and c is invariant. If generators are time-dependent or constraints rotate relative to each other, use an authenticated transported common R in one frame; if each Q_tP_t-R contracts by c_t, then the product minus R has norm at most product c_t (R commutes with each, cancel common part). Without a common transported R this product estimate is not warranted. H_rel remains the signed SUCC–FUCC generator, not H_G. No physical Einstein metric or unitary rescue dynamics inferred.

## TE-03. Sharp price of an arithmetic rescue bit (PROVED LOCAL)

Fix SO-05's authenticated Collatz valuation word w, A=2^K,B=3^m,C>0, and an independently marked candidate interval and existing congruence anchors. Suppose the remaining legal seeds form exactly the finite consecutive progression x_j=x0+D j, 0≤j<N, D positive (e.g. D=2A times the product of existing coprime odd anchor moduli). The endpoint is (Bx+C)/A. For A>B the descent predicate is x>C/(A-B). If the fiber straddles this threshold, there is a nontrivial cut 1≤r<N with j<r non-descending and j≥r descending. If A≤B or no straddling, no extra anchor is necessary for this endpoint predicate.

A new modular anchor x mod q, q≥1, identifies j modulo p=q/gcd(q,D) (equal residues iff q divides D(j-j')). **It resolves the descent predicate for every possible anchor outcome iff p≥N.** Sufficiency: then injective. Necessity: if 1≤p<N, choose j between max(0,r-p) and min(r-1,N-1-p); the interval is nonempty since 0<r<N and p<N. Then j<r≤j+p<N have equal anchor residue and opposite predicate. A fixed system of multiple congruence anchors is equivalent to modulus lcm(q_i), so the same criterion applies to its effective period. In particular a predetermined coprime odd modular anchor must have at least N possible residues to guarantee resolving even this one threshold bit, whereas a direct authenticated predicate observation needs only one bit. This is an arithmetic instrument restriction, not an abstract information lower bound for all probes. A particular modular outcome can resolve sooner, or an adaptive choice of anchors can do so; no claim of lower bound on every adaptive branch. If candidate interval is not consecutive in index, use actual support and do not apply this iff blindly.

This turns a Gollum source-lock into a crisp intervention condition: the unresolved fiber straddles a load-bearing predicate, and the available modulus has effective period too short. Increasing the modulus or using another source-faithful predicate probe can resolve it. A source label or repeated same congruence does not enlarge p. Test with shifted alias (SO-05), q dividing D (p=1), one-sided interval, partial support. Next: derive native source-bound candidate intervals and cost of acquiring additional residues in the actual BBP/Collatz observer architecture.

