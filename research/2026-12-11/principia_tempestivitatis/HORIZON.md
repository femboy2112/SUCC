# TE-07–08 — The Gandalf depth of a digit tape

## TE-07. First-passage horizon law and explicit logarithmic deadline (PROVED LOCAL)

Fix integer radix b≥2, actual deterministic digit tape d_n, uniform actual shell I_B=[B,2B). Let J=d_n and V_L the next L digits. DFU-01 and SO-07 define
\[
E_B(L)=b\sum_v p(v)\sum_j p(j|v)^2-1,\quad 0≤E_B(L)≤b-1.
\]
The energy is nondecreasing in depth L by conditional variance. For threshold u∈(0,b-1), let
\[
\tau_B(u)=\inf\{L≥0:E_B(L)≥u\}.
\]
This is first passage in the *aperture depth* clock, not physical time, and uses actual marked records rather than predicted digits. If full future separates the sampled clocks (true for irrational radix expansions, since equal infinite tails imply eventual periodicity), E_B(L) eventually equals b-1 at each fixed B. Even for arbitrary tapes and fixed u the upper bound below guarantees finite passage for sufficiently large B. A uniform threshold U on (0,b-1) defines an auxiliary random variable only for representing the finite spectral budget; its cumulative distribution is exactly Pr(τ_B(U)≤L)=E_B(L)/(b-1), including depth-zero mass (no claim that the digits or physical system are random). This is the DFU-01 spectral increment law represented as a stopping-time distribution.

**Normality iff** τ_B(u)→∞ for every fixed u∈(0,b-1), equivalently τ_B(U)→∞ in probability. Proof: for every fixed L, E_B(L)→0 iff all positive thresholds eventually exceed E_B(L), iff their first passages escape every finite depth. DFU-01/SO-07 identify the fixed-depth criterion with actual normality, by conditional uniform predecessor law, induction on block length and shell-to-prefix decomposition. A single fixed threshold is not enough to establish E→0. Pi normality is still OPEN.

**Finite capacity deadline for every tape.** Write h_u=log(b/(1+u))>0 in nats. Conditional entropy H_B(L)=H(J|V_L) satisfies the DFU-02 bound, with explicit wrap correction for 0≤L<B:
\[
H_B(L)≤\frac{\log B}{L+1}+(L/B)\log b+h_2(L/B).
\]
To recall: wrap the B-digit shell into a cyclic tape, where stationarity and reverse chain rule yield (L+1)H_c(L)≤log B. At most L out of B windows disagree; mixture-flag entropy bounds the conditional entropy difference by (L/B)log b+h_2(L/B). For conditional probabilities q, sum q_j²≥exp(-H(q)) by Jensen/log concavity; averaging and applying Jensen again gives E_B(L)≥b exp(-H_B(L))-1. For any fixed C>1/h_u, L=floor(C log B) has H_B(L)<h_u eventually, so E_B(L)>u. Thus
\[
\limsup_{B→∞}\tau_B(u)/\log B≤1/\log(b/(1+u)).
\]
This holds for every deterministic tape, not just pi or normal sequences. A finite observer must encounter conditional reconstruction/alias collapse by logarithmic depth at a fixed threshold, independent of normality. In a normal tape the onset recedes beyond every fixed depth as B grows, while remaining O(log B). This describes finite address capacity and the order of limits, not physical entropy or actual runtime. Source edits/erasures require SO-09 audit; no guarantee the alarm will be visible to an uncalibrated instrument.

## TE-08. No universal quantitative lower escape rate among normal tapes (PROVED LOCAL, explicit construction)

For every function g:positive integers→positive reals with g(B)→∞, there exists a base-b normal deterministic tape and increasing shell sizes B_k such that for **every** u∈(0,b-1),
\[
\tau_{B_k}(u)=k,\qquad \tau_{B_k}(u)/g(B_k)→0.
\]
This shows even true normality does not by itself ensure Gandalf retreats at a specified diverging rate, e.g. log log B or a fixed fraction of log B. It does not say pi has this behavior.

Construction: let D_k be a cyclic de Bruijn sequence of order k on b letters (period p_k=b^k, each k-block occurs exactly once). Existence: use the directed graph with vertices (k-1)-words and edges k-words from prefix to suffix; every vertex has indegree=outdegree=b and the graph is strongly connected (append target word), so its Euler circuit gives such a sequence. For k=1 a cycle through the b symbols suffices. Repeating D_k periodically gives uniform length-d block frequencies for d≤k; length-k future word determines the preceding digit uniquely, since each k-word occurs once per period.

Form the infinite tape by concatenating finite stages of D_k repeated a whole number of periods, starting at s_k (s_1=0). Inductively choose B_k a multiple of p_k, B_k≥s_k, g(B_k)≥k² (for k≥2) and B_k>B_{k-1}. End stage k at s_{k+1}=s_k+M_k p_k large enough that s_{k+1}>2B_k+k and s_{k+1}≥b^{2(k+1)}. Such choices exist. Thus shell [B_k,2B_k) and its k-digit lookaheads stay inside stage k and contain an integer number of full periods. For L<k the joint law of J and V_L is uniform, so E=0. At L=k the future determines J, so E=b-1. First passage at every fixed positive submaximal threshold is exactly k; ratio ≤1/k for k≥2.

Proof of normality on arbitrary prefixes, not just the selected shells: fix word length d. Stages j≥d have exactly uniform within-period cyclic counts. A prefix ending inside stage k has an initial finite contribution from stages j<d, complete periods with uniform counts, at most O_d(k) errors from actual stage boundaries (at most d-1 per boundary), and at most p_k error from an incomplete period, with a fixed d boundary allowance at the prefix end. Since s_k≥b^{2k} for k≥2, (p_k+k)/N→0 for N≥s_k as k→∞. Therefore every fixed word has limiting prefix frequency b^{-d}. This is ordinary radix normality. The construction uses no random source. The independent Euler-cycle probe checks exact rational E at all depths 0..k for 20 finite cycles in b=2,3,4,16 (87 energy levels); the analytic construction proves the infinite prefix result.

Countercontrol to an incorrect inference: the universal log upper deadline in TE-07 cannot be promoted into a comparable lower bound solely from normality. The native arithmetic source must supply rate estimates. For pi, an actual nonvanishing fixed-depth energy would refute normality; an observed large finite depth is compatible with nonnormality unless the cofinal fixed-level criterion is proved. The source-authenticated BBP transport and selected Hall/interval discrepancy from #885/#886 remain the relevant discriminators.

