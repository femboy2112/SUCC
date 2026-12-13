# SO-04–06 — The Collatz fellowship, two-bank arithmetic repair and descent

## SO-04. An actual positive-integer triadic sector (PROVED LOCAL)

Accelerated map A_a(x)=(3x+1)/2^a on positive odd x, where a=v_2(3x+1). Take two steps and report S=K=a_1+a_2, F=y mod 3, T=x mod 5 restricted to 0,1. T is a proposed arithmetic anchor at a separate prime, not an independent probabilistic source. CNJ-07 gives four words and the pair rectangle. Every fixed legal word has a seed cylinder modulo 2^{K+1}; because 5 is coprime to this modulus, CRT realizes both requested T values. The following minimal positive odd representatives were also obtained by brute forward stepping, not by assuming the rectangle.

| word | K | F | T | seed x | endpoint y |
|---|---:|---:|---:|---:|---:|
|1,2|3|1|0|75|85|
|1,2|3|1|1|11|13|
|2,1|3|2|0|25|29|
|2,1|3|2|1|41|47|
|2,2|4|1|0|65|37|
|2,2|4|1|1|1|1|
|1,3|4|2|0|115|65|
|1,3|4|2|1|51|29|

Uniform weights on even versus odd K+F+T give each of the four cells in every pair marginal weight 1/4; the triple character (-1)^{K+F+T} has expectation ±1. Full cube rank is one in SO-01, any missing edge kills this contrast. Thus the Sam-conditioned instrument can separate genuinely realized arithmetic ensembles whose every pairwise report is identical. This is not a statement about how frequently one orbit samples these seeds. Signed contrasts are not probability kets of a physical system.

## SO-05. Exact two-bank error correction and the Ring alias (PROVED LOCAL)

Fix an authenticated nonempty valuation word w=(a_1,...,a_m), K=sum a_i, A=2^K, B=3^m, C=sum_{j=0}^{m-1}3^{m-1-j}2^{K_j}, K_0=0. The real source's positive odd endpoints obey
\[
Ay-Bx=C.
\]
Conversely, any positive odd x,y satisfying this equation gives the exact lawful word: start with y odd and peel backward, or use CNJ-06's congruence x≡B^{-1}(A-C) mod 2A. For completeness, for each prefix j<m reduce the final numerator modulo 2^{K_j+1}: later terms beyond j vanish except the term 3^{m-1-j}2^{K_j}, so 3^j x+C_j≡2^{K_j} mod 2^{K_j+1}. Each prefix endpoint is odd integral, and positivity follows by forward branch formulas. Full word legal.

All other positive odd solutions have
\[
(x',y')=(x+2Aq,\ y+2Bq),\qquad q\in\mathbb Z
\]
subject to positivity. Indeed AΔy=BΔx and gcd(A,B)=1 give Δx=A k, Δy=B k; oddness of y,y' and B odd force k even. Conversely this translation preserves the equation and oddness.

Let reported odd endpoints be \tilde x=x+e_x,\tilde y=y+e_y, even integer errors, and D=A\tilde y-B\tilde x-C=A e_y-B e_x.

**Binary repair:** e_x ≡ -B^{-1} D mod 2A (e_y even). If an external calibration guarantees |e_x|<A, its centered representative is unique; reconstruct x, then y=(Bx+C)/A. No bound on the ternary/endpoint error is necessary.

**Ternary repair:** e_y ≡ A^{-1}D mod B. Evenness gives a unique residue modulo 2B; if |e_y|<B recover its unique centered representative, then y, then x=(Ay-C)/B. No bound on the binary/seed error is necessary.

One independently certified small-error bank is enough for exact pair recovery, even when the other is arbitrarily corrupted. These are ordinary CRT and lattice algebra applied to a source-marked Collatz word. They do not authenticate the word or the bound. If only "one is accurate" is known but not which, conflicting outputs can both be admissible. Example: report x from one valid pair and y from its translate; each hypothesis explains one exact bank and an arbitrary failure of the other. If both banks are certified and the decoder results disagree, at least one declared hypothesis is false. If parity or positivity fails, reject rather than silently rounding.

The lattice spacing implies uniqueness in any real axis-aligned candidate box whose x-width is strictly less than 2A **or** y-width strictly less than 2B; larger boxes can contain two valid pairs (choose box corners equal to neighboring pairs). The strict centered-radius guarantees above are sufficient for odd reports, with boundary parity refinements possible. If the source x mod q0 is independently known for an odd integer q0, it fixes q mod q0 (since 2A is invertible mod q0), expanding the step to (2Aq0,2Bq0). Several coprime anchors multiply periods. This is a real increase of source discrimination; no automatic acquisition of anchor bits is asserted.

**Ring counterexample:** choose any lawful positive pair and replace both reports by x+2A,y+2B. D=0, every word, affine, parity and endpoint-law test passes, but the source mark is wrong. In particular (x,y,w)=(11,13,(1,2)) and its translate (27,31,(1,2)); both lawful, only the first is our chosen source. A source anchor x mod5 separates them. If both shifted by 5 periods even that single anchor is blind. This is a source-map defect with perfect algebraic compatibility, distinct from phase dephasing. Never infer correctness from zero energy or coherence. The exact probes exercise 3000 such aliases.

## SO-06. Certified descent gate and remaining selected-orbit debt (PROVED LOCAL conditional; universal OPEN)

For fixed legal w and candidate seed x, strict descent is exactly
\[
(A-B)x>C.
\]
C>0. If A≤B there is no strict descent. If A>B, every source-consistent candidate x in a known lower-bounded set with x≥L>C/(A-B) descends after this word. More sharply, for a finite nonempty legal fiber, using its smallest x gives an if-and-only-if universal descent certificate on that fiber. Proof: affine formula and increasing (A-B)x for A>B. Even if endpoint reports are corrupted, SO-05 can certify actual x,y and hence strict descent provided the word and one-bank bound are authenticated. A finite source fiber alone does not certify that future words reach the gate.

If every positive odd n>1 has some authenticated finite word passing the strict descent gate, well-ordering gives eventual arrival at 1; proof by strong induction, stripping powers of two between odd endpoints. This is not a new unconditional Collatz proof or an estimate of the occurrence of such words. The obstruction is selected paths: the fixed-word lattice and pairwise/triple source correction do not supply a uniform bound for the first gate time, nor exclude nontrivial cycles. The same algebra works for odd multipliers coprime to 2 and does not itself distinguish 3x+1 from 5x+1, or force positivity if omitted. The positive 5x+1 cycle (1→3→1 accelerated: 6/2=3,16/16=1) is not nontrivial relative to reaching 1; use the positive disjoint cycle 13→33→83→13 (66/2,166/2,416/32). It satisfies legal affine certificates but does not reach 1. Thus a multiplier-blind claim that guard repair implies universal descent is refuted.

Tao's published theorem (2022, https://doi.org/10.1017/fmp.2022.8) controls the minimum by any function tending to infinity for logarithmic-density almost all seeds, using 3-adic mixing; it does not certify each selected seed. #881's survivor pressure and #883/#884's selected-window/Green gates remain separate obligations. Next discriminator: at a stopping time with independently marked actual source, bound the probability or deterministic count of non-descending source-compatible words in short seed windows beyond reference/Haar, explicitly keeping all rare exceptional candidates. Do not reweight by survival or reset at unverified predictions. An actual uniform descent or equivalent exhaustive survivor exclusion is OPEN.

