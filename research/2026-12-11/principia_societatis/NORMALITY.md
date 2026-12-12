# SO-07–09 — Horizon information, false fellowship and source audit

## SO-07. Talisman-conditioned horizon increment (PROVED LOCAL; DFU-01 refinement)

For a deterministic base-b tape, sample a shell I_B=[B,2B) of actual source clocks uniformly. Let J be the predecessor digit, F=V_L the next L digits (empty for L=0), T the next digit after F. Sam supplies the authenticated refinement (F,T)=V_{L+1}; it is not an extra independent tape. Put
\[
E(L)=b\sum_f p(f)\sum_j p(j|f)^2-1.
\]
DFU-01 identifies E with the squared conditional Fourier projection norm summed over nontrivial characters. By conditional variance, exactly
\[
E(L+1)-E(L)=b\sum_{f,t}p(f,t)\sum_j (p(j|f,t)-p(j|f))^2.
\]
Proof: expand the square, use sum_t p(t|f)p(j|f,t)=p(j|f). Empty fibers have zero contribution. Thus the extra report can reveal a joint distinction invisible at the previous level. This is a martingale increment, not a new independent physical mode. The normalized horizon budget for a finite irrational source becomes b-1 at sufficiently large depth since the future identifies the clock, as DFU-01 proves. An anchor that is already a function of the current report gives zero increment. Exact raw and refined ledgers, not a scalar truth metric.

In actual pi base 16, use x_n={16^n pi/16} and J_n=floor(16 x_n), F=floor(16^L x_{n+1}). DFU-01 shows normality iff E_B(L)→0 at every fixed L. An equivalent elementary proof: if E_B(L)→0, the conditional law of J tends in mean TV to uniform by Cauchy–Schwarz. For each fixed word length k, telescope the length-(L+1) word law against uniform using conditional first digit and the suffix block distribution on the shifted shell (at most 1/B boundary TV), iterating down to length 1. Conversely normal word frequencies on prefixes imply the same on [B,2B), so E→0 by finite continuity. Prefix averages follow by decomposition into dyadic shells with negligible initial remainder, or the usual Cesàro telescoping. This is a criterion, not a new selected estimate.

## SO-08. Pairwise-normal deterministic false friend (PROVED LOCAL)

For any integer b≥2 take the distribution on (j,f,t)∈(Z/b)^3 uniform on j+f+t=0 mod b. Every pair is exactly uniform and independent; each pair determines the third. Its joint Fourier character e^{2πi(j+f+t)/b} is identically 1 (uniform-product expectation 0). This is declared additive character transport. E(0)=E(1)=0 but E(2)=b-1. All pairwise checks see no defect while a triple probe detects maximal conditional defect. This is different from randomly erasing the output; it is a structured false friend.

There is a literal deterministic one-sided digit tape attaining this law asymptotically, not just an artificial nonstationary triple table. At round r=1,2,... concatenate, in a fixed order, for each (a,d)∈(Z/b)^2, r repetitions of the three-digit block (a,d,-a-d mod b). Each completed round has length 3rb². Compare each chunk with its own circular continuation: rotation permutes the b² allowed triples, so every allowed triple occurs exactly 3r times across the ideal circular counts of that round. In the actual tape only at most two starting positions per chunk disagree with the circular counting, at most 2b² per round. Through R rounds total length Θ_b(R²), boundary errors O_b(R). A partial round adds O_b(R) digits. Thus prefix counts have discrepancy O_b(√N), and subtracting prefixes gives the same normalized limit on every shell [B,2B). Every pair of consecutive-triple positions has uniform asymptotic law but the triple law is supported on only b² of b³ words. The tape is not normal. It is eventually nonperiodic or periodic only if compatible with this limit; no irrationality assertion needed. For b=16 the exact limiting E levels are 0 and 15, verified on circular counts by two implementations.

This kills any proposed proof of pi normality from pairwise decorrelation alone, including between SUCC/FUCC, SUCC/talisman, and FUCC/talisman. To get genuine normality the entire fixed-depth hierarchy must be controlled, with source and actual clocks retained. It does not show that pi has this false law.

## SO-09. Robust distinction between source normality and instrument-induced dephasing (PROVED LOCAL)

For any law p of (J,V) with |J|=b, write E(p)=b sum_v sum_j p(j,v)^2/p(v)-1, zero terms at empty fibers. The following exact convex variational representation holds:
\[
(E(p)+1)/b=\sup_{q_v\in\Delta_b}\sum_{j,v}p(j,v)(2q_v(j)-\|q_v\|_2^2).
\]
For each v the objective equals p(v)(||p(.|v)||²-||q_v-p(.|v)||²); the maximizing q_v is the conditional law. Each score 2q_v(j)-||q_v||² lies in [-1,1] (upper bound 2q_j-q_j²≤1). Thus E is convex and
\[
|E(p)-E(p')|\le 2b\,\operatorname{TV}(p,p').
\]
Here TV is half the l1 distance. If at most δ fraction of actual marked clock reports are replaced (any adaptive selection, same denominator), TV≤δ, so a spurious measured zero still leaves E(actual)≤2bδ. The inequality is an audit bound, not a claim of sharp constant.

If a fraction δ of clocks is deleted, with accepted normalized law a and rejected law r, actual p=(1-δ)a+δr. Convexity and 0≤E≤b-1 give
\[
E(p)\le(1-\delta)E(a)+\delta(b-1).
\]
The accepted subset can be selected adaptively; all missing mass must be counted. Equality is possible, e.g. disjoint suffix fibers for uniform accepted and deterministic rejected laws. On pure digit/suffix pairs the exact balanced-deletion optimum is CT-01's beta=1-b sum_v min_j N_{j,v}/B, not newly claimed. Here the audit also covers arbitrary corrupted report labels and imperfectly balanced acceptance.

Combining edits of at most ε fraction of the accepted subset and erasures δ:
\[
E(p)\le(1-\delta)(E(\widetilde a)+2b\epsilon)+\delta(b-1).
\]
Accordingly, if for every fixed L measured E→0, erasure δ→0, edit ε→0 and the labels genuinely refer to the specified same actual source and shell, then pi normality follows by SO-07. This is conditional; the source-specific estimates and certification of ε,δ are OPEN. A fake detector that independently randomizes J has E=0 even for the constant tape, with mismatch probability 1-1/b; a detector that deletes exceptional clocks can similarly make a false friend. Dephasing can erase a measurement without removing any underlying source information. Sam must retain original marks, missing mass and error budget; an internally consistent simulator that agrees with itself cannot certify them.

Next probes: held-out actual BBP blocks and independent source extraction, compare raw versus transported marks and audit erasure/edit rates without fitting to target digits; build signed native joint character/interval discrepancy bounds at growing apertures while keeping fixed-level asymptotics separate. Use the SO-08 control, a constant tape, a de Bruijn tape and source-shuffled same-marginal control. An authenticated vanishing defect on the actual pi source, not just the existence of a matching or a coherent instrument, remains the proof debt.

