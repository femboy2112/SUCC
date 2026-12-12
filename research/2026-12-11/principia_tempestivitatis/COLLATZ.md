# TE-04–06 — Reference alarm, finite-source transfer, and exact rescue branches

## TE-04. An anytime Collatz alarm with inevitable activation on non-descent (PROVED LOCAL)

Accelerated Collatz on positive odd integers: x_i=(3x_{i-1}+1)/2^{a_i}, a_i=v2(3x_{i-1}+1)≥1, K_n=sum a_i. A fixed nonempty legal word has exactly one odd cylinder mod 2^{K_n+1} (CNJ-06), with normalized odd 2-adic Haar mass 2^{-K_n}; hence the finite words under odd Haar have the geometric product reference law Pr(a=k)=2^{-k}. This follows from cylinder ratios; exceptional zero-measure undefined 2-adic iteration can be omitted. It is a reference law, not a probability assignment to a fixed positive seed.

Define M_0=1 and
\[
M_n=(5/3)^n(3/4)^{K_n}.
\]
Since sum_{a≥1}2^{-a}(3/4)^a=3/5, E(M_{n+1}|F_n)=M_n under that reference filtration. For λ>1 let τλ=inf{n≥1:M_n≥λ}. First hit is a stopping time; E M_{τλ∧n}=1 by summing conditional martingale increments on the events τλ>j. Nonnegativity gives Pr(τλ≤n)≤1/λ; monotone convergence of events gives the anytime (Ville) bound Pr(τλ<∞)≤1/λ. Classical martingale method, exact rational statistic.

For an actual positive odd x=x0≥3 with no strict descent through n (x_i≥x for all i≤n), multiplication gives
\[
2^{K_n}=(x/x_n)\prod_{i=0}^{n-1}(3+1/x_i)\le(3+1/x)^n.
\]
As (10/3)^4<2^7, at n=4h we have K_n≤7h and M_n≥(16875/16384)^h. If x≥33, (100/33)^5<2^8, giving at n=5h
\[
K_n≤8h,\quad M_n≥R^h,\qquad R=84375/65536>1.
\]
Thus for x≥33 surviving through 5h, τλ≤5h whenever R^h≥λ; for 3≤x<33 use 4h and its ratio. Every hypothetical indefinitely non-descending positive odd seed >1 must activate every finite threshold. Neither the alarm nor its bounded reference false-alarm rate proves actual divergence, or that an intervention forces descent. An arbitrarily long trajectory may still descend later.

Concrete false-alarm control under λ=2: seed 27 follows 27→41→31→47→71→107, first hit at n=5, then reaches 1 in another 36 accelerated steps. This is a true alarm for unusual reference-relative pressure but a false positive for a proposed divergence detector. Also x=1 is excluded from the non-descent growth hypothesis (fixed accelerated point). Changing the odd multiplier changes the actual slope threshold; do not claim universal multiplier-blind proof.

## TE-05. Stopped-cylinder finite interval transfer and uniform first-descent bound (PROVED LOCAL)

Let I contain N consecutive odd integers (any starting odd integer, positive for actual forward iteration). Fix cap k and horizon n. Consider first-hit words for τλ≤n and K_{τλ}≤k. Because K is increasing, they are prefix-free and their source cylinders disjoint; each first-hit word with total K has one residue among odd indices mod 2^K, hence at most N 2^{-K}+1 representatives in I. As K≤k, this is ≤(N+2^k)2^{-K}. Summing disjoint reference masses and using TE-04,
\[
\frac{\#\{x∈I:\tau_\lambda(x)≤n,\ K_{\tau_\lambda(x)}≤k\}}{N}
≤\min(1,(1+2^k/N)/\lambda).
\]
The event depends only on the stopped finite word. No reference independence of different actual seeds is assumed. The 2^k/N penalty is real; beyond this aperture a single seed in a rare cylinder can dominate relative density. Fixed depth word event is a special case.

If every x∈I is at least 33 and S_{5h}(I) counts seeds with no strict descent through 5h, TE-04 implies τ_{R^h}≤5h and K_{τ}≤K_{5h}≤8h. Thus
\[
S_{5h}(I)/N≤\min(1,(1+2^{8h}/N)R^{-h}).
\]
For N≥256 choose h=floor(log2 N/8), then the bound is ≤2R^{-h}=O(N^{-\gamma}), γ=log2(R)/8>0, uniformly over the interval location. Equivalently the exceptional count is O(N^{1-γ}) for this growing finite stopping depth. This is a modest explicit Terras-style finite-cylinder estimate, not a claimed improvement over optimal literature/repository density results. It proves uniform sparsity of indefinitely non-descending seeds in long intervals, not their absence; no iteration of this density bound along a selected orbit is justified. #881's weighted survivor pressure and #883/#884's actual short-box/source bridges remain distinct. The bound also cannot exclude nontrivial cycles by itself; minimal elements of such cycles are potential non-descenders. Next: improve selected small-box bounds with genuine source-marked correlation, not a larger reference exponent alone.

## TE-06. Universal finite-journal rescue extension (PROVED LOCAL; algebraic inverse-tree result)

**Every finite legal positive valuation word w=(a1,...,am) with m≥1 has infinitely many positive odd seed realizations that follow w and then reach 1 in one additional accelerated step.** Moreover a rescue exponent exists with 2m≤a_{m+1}<2(m+3^m). This is not a statement about the continuation of an already fixed seed. It is an explicit arithmetic construction showing why no finite valuation word alone can certify divergence.

Let A=2^K,B=3^m,C=∑_{j=0}^{m-1}3^{m-1-j}2^{K_j}; CNJ-06 gives endpoint y=(Bx+C)/A. Choose endpoint y=(4^ℓ-1)/3 for integer ℓ≥1; y is positive odd and 3y+1=2^{2ℓ}, so its next accelerated state is 1. To ensure integer x=(Ay-C)/B require
\[
4^\ell\equiv1+3(C A^{-1}\bmod B)\pmod{3^{m+1}}.
\]
The right hand side is congruent to 1 mod3. The powers of 4 generate the entire subgroup 1+3Z modulo 3^{m+1}, of size 3^m: for n≥1, v3(4^n-1)=1+v3(n). Proof: for 3∤n expand (1+3)^n modulo 9; cubing z≡1 mod3 increases v3(z-1) by exactly one because z²+z+1=3 mod9 (write z=1+3k). Thus the order of 4 is exactly 3^m. A unique ℓ residue mod B solves the congruence. Choose ℓ in [m,m+B-1] or any positive translate by B. Such ℓ gives y>C/A: since each a≥1,
\[
C/A≤\sum_{i=1}^m3^{i-1}/2^i=(3/2)^m-1 < (4^m-1)/3≤y.
\]
For the strict inequality, 4^m+2>3(3/2)^m for m≥1; holds at m=1 and follows by multiplying the right side by 3/2 while the left increases faster. Hence x>0. A is even, C odd, B odd, so x is odd. Its exact word is legal by CNJ-06/SO-05 (the endpoint is odd integral and prefix congruences force all intermediate odd endpoints). The final branch valuation is 2ℓ. As ℓ increases by B, x increases without bound, yielding infinitely many distinct legal positive seeds. The solution ℓ mod B is computable by lifting one ternary digit at a time, not by assuming a Collatz solution.

Example w=(1,2), m=2, A=8,B=9,C=5, target exponent ℓ≡4 mod9. ℓ=4 gives y=85, x=75. Literal orbit: 75→113→85→1 with valuations (1,2,8). The all-one word of length four has ℓ=41 and x=318400215865581346424671; this actual seed exhibits four consecutive expanding accelerated branches and nevertheless reaches 1 immediately after the word. This is a constructed source countermodel, not the same actual source as an unrelated survivor.

**Corollary (2-adic density of the basin).** Every nonempty odd residue cylinder mod 2^p has infinitely many positive odd seeds reaching 1. Pick a positive odd representative of that cylinder, follow enough actual steps that K_m+1≥p (K_m≥m), then every realization of its word has the specified residue mod 2^p by the exact seed cylinder. Apply the theorem. Every finite odd 2-adic aperture is compatible with eventual success. The result does NOT prove the basin is all positive seeds or that arbitrary simultaneous odd-prime anchors are preserved. A finite authenticated real bound can select one actual seed and exclude these alternative rescue realizations. It is not an impossibility claim about other arithmetic proof methods. Positive even cylinders can be reduced to their odd core when appropriate; only odd statement is asserted here.

This is Gandalf's **available rescue branch in the virtual source fiber**, not an ability to force the actual trajectory onto it. It sharpens the finite-word obstruction: even a catastrophic-looking finite deficit prefix has a genuine terminating realization. Any claim that the prefix itself proves divergence is refuted by a constructive witness. Need additional source information to separate these lifts, e.g. SO-05/TE-03, or a global argument that actually forces the true seed to descend. Exact independent probe checks ternary digit-lifting against direct search and literal integer walks for 1,092 words with 2,184 positive realizations (including up to 2,929-bit seeds). No academic priority claim for the elementary 2-adic density statement.

