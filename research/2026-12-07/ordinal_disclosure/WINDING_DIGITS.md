# One hexadecimal digit of the model defect per clock

The rational [packet decoder](PACKET_DECODER.md) observes two-digit symbols d_n and d_{n+1}. It selects the correct lift G_n of z_{n+1}−16z_n, where z_n=d_n/256. Its integer winding

    K_n = G_n−z_{n+1}+16z_n = ceil(3/4+16z_n−z_{n+1})

is exactly floor(V_{n+1})−16 floor(V_n) and lies in {0,…,17} at late clocks. The two local symbols recover this unwrapped integer through the packet's lift interval. Define the single output digit w_n=K_n mod 16. This is a fixed two-symbol lookup on a stream of rationals computed from the original BBP packet grades. The following statements are invariant under changes to finitely many initial symbols.

**Paper theorem.** The stream w is hexadecimal normal if and only if π is hexadecimal normal. More strongly it has the same entropy rate as the true circle phase in each stationary limit on complete critical annuli. The smallest open real saving, R0, is equivalent to positive lower shell density of the single lookup event w_n≠15.

## A backward decoder that knows when a digit becomes identifiable

Let y_n={X_n}, e_n=floor(X_n)−floor(V_n) and h_n=floor(16y_n) be respectively the true phase, the missing carry, and the true digit. Eventually 0<E_n=X_n−V_n<1, so e_n is the bit 1_{y_n<E_n}; quantizing V_n down in 256 bins preserves its integer part. Substituting the two decompositions into X_{n+1}=16X_n gives

    h_n=K_n−16e_n+e_{n+1},    w_n=(h_n−e_{n+1}) mod 16.       (1)

Given the terminal bit e_{n+1}, one obtains e_n=floor((K_n+e_{n+1})/16) and h_n=(K_n+e_{n+1}) mod 16. Whenever K_n≠15 the backward update determines e_n for either possible value of e_{n+1}. A run with K=15 propagates the terminal bit unchanged. Thus to get h_n, look forward from n+1 for the first non-15 winding, recover the carry there, then read backward. At every sufficiently late n this search terminates on the actual π path: an infinite neutral run would give either an all-zero or all-15 true tail, contradicting irrationality. This decoder uses full K, whose value is obtained locally from the two-symbol rational record. A stream of only the w residues has the entropy and normality statements below.

For every fixed l≥1 and every late clock one has the exact test

    K_n=⋯=K_{n+l−1}=15
       iff   0≤y_n<E_{n+l}/16^l    or    1−(1−E_{n+l})/16^l≤y_n<1.   (2)

Indeed the carry is constant on such a run, and (1) gives l true zeros with terminal carry one or l true digits 15 with terminal carry zero. Conversely the indicated interval forces precisely that word and terminal bit. At every earlier position of the zero word the phase is at most sup(E)/16<inf(E), and along the 15 word it is at least 15/16>sup(E); (1) therefore forces K=15. The strict bounds used for E can be fixed once on the entire late tail, for example 1/32<E<1/8. The event in (2) is one translated arc of length 16^{-l}, crossing the circle endpoint. It follows that a neutral run beginning at n has length at most a(n−1)+O_a(1) for any a>μ(π)−1: (2) bounds ||16^{n−1}π|| by 16^{-l}, while the irrationality bound gives a lower bound proportional to 16^{-a(n−1)}. The finite-symbol decoder has an observable stopping rule even without a numerical value of that constant.

This already yields an unconditional, sparse lower bound on the number of observable carry resets. Let R(N) count n≤N with wₙ≠15, and list the late reset positions r₁<r₂<⋯. Applying the run bound at n=rⱼ+1 gives rⱼ₊₁≤(1+a)rⱼ+Oₐ(1). Thus every interval [N,cN] contains a reset for large N whenever c>μ(π), and

    liminf R(N)/log N ≥ 1/log μ(π) ≥ 1/log(7.10321).

Here log is natural. To see the counting bound, take any c>μ(π), then choose μ(π)−1<a<c−1. Eventually successive reset times grow by a factor at most c. Iteration and then c↓μ(π) give the result. The numerical constant uses [Zeilberger and Zudilin's published upper bound](https://doi.org/10.2140/moscow.2020.9.407). It gives a lower bound of logarithmic order where R0 requires a positive proportion on each late dyadic shell.

For R0 use the [frontier definition](../../../docs/PI_NORMALITY_FRONTIER.md) limsup_B Re E_B exp(2πiy_n)<1 for B≤n<2B. It is equivalent by compactness, or a direct cosine bound, to some fixed positive shell fraction staying a fixed distance from zero on every sufficiently large shell. By (2) with l=1, K_n≠15 forces ||y_n||≥1/(32·16). Conversely for any fixed δ>0 choose l with 16^{-l}<δ. A phase with ||y_n||≥δ has a nonneutral winding in its next l positions. Counting shifts costs O(l/B) in shell proportions, so a lower density of these phases gives a lower density of nonneutral windings. Only K=15 has residue 15 in the allowed range. This proves the stated R0 equivalence. An all-shell lower density for this event on the rational packet remains open. A locked orbit y=0 with a fixed omitted offset 3/32 gives K=15 forever; a nonzero packet discrepancy by itself cannot force a reset.

## Why the one-symbol stream preserves entropy

Use a stationary annular limit of (t,y,Z) from the packet decoder, where t is the invariant annular coordinate, and Z codes floor(256{y−D/√t}). Its seam argument supplies the correct symbol almost surely. For a static value E=D/√t the algebra (1) gives, with h=floor(16y),

    w=(h−1_{Ty<E}) mod 16,        Ty={16y}.

Thus given the future phase Ty and t, the winding symbol is a permutation of the current true hexadecimal digit. Future winding symbols are measurable functions of (Ty,t). If H denotes entropy in bits, stationarity and the reverse order of the block entropy chain rule give

    h(w)=H(w₀ | future w) ≥ H(w₀ | Ty,t)=H(h₀ | Ty,t)=h(y).

For the final equality, take an increasing sequence of finite partitions P of t generating its Borel sets. Conditioning on any fixed P changes an L-block entropy by at most log₂ |P|. Since P is invariant, the reverse chain rule and convergence of finite conditional entropies give H(h₀ | Ty,P)=h(y); the infinite string of future true digits generates Ty. Taking the increasing partition limit gives the equality for t. Conversely w is a two-symbol factor of the 256-symbol report, whose entropy rate equals h(y) by [the matched-length list proof](PACKET_DECODER.md). Hence h(w)=h(y). This proof includes non-Haar and nonergodic limits.

If π is normal, every full-annulus phase marginal is Haar. Its ergodicity makes y independent of the invariant coordinate t. In particular the preceding calculation gives entropy four for the 16-symbol w limit, which forces every finite winding word uniform. Conversely when w is normal its shell limits have entropy four, forcing h(y)=4 and hence Haar. Partial annuli transfer as in the packet proof: when full-annulus marginals are Haar or the uniform digit process, extremality makes their conditional marginals given t equal to those same marginals, and all positive-length portions converge. Thus the equivalence holds for the ordinary prefix definition on both streams. Under normality the frequency of length-l neutral runs is exactly 16^{-l} in the limit, a falsifiable prediction for the delayed backward decoder.

**Status.** The integer relation, stopping rule, R0 equivalence and entropy equality are source-specific deductions. Verifying individual candidate digits, or observing an apparent nonneutral frequency on a few shells, leaves the all-shell bound open. [Exact checks against genuine digits and hostile neutral runs](winding_digit_probe.py)
