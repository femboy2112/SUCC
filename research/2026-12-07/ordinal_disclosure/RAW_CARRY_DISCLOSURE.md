# The native carry port and the information at the radix seam

Let C_n=⌊U_n⌋, κ_{n+1}=C_{n+1}−16C_n, u_n={U_n}, y_n={16^{n−1}π}, and let d_n=⌊16y_n⌋. The exact positive BBP tail T_n satisfies U_n+T_n=16^{n−1}π and 16T_n−T_{n+1}=r(n+1)>0. Put e_n=⌊u_n+T_n⌋∈{0,1}. Thus e_n=1 iff y_n<T_n. For every sufficiently late clock,

    κ_{n+1}=d_n+16 e_n−e_{n+1}   in {0,…,16}.

This is the original carry cocycle. The sparse renewal of literal 16 and the carry-change result precede this work. [ZSC-03](../../2026-11-11/innovation_arithmetic_decoupling/CARRY_FLUX.md)

## Recovering an earlier real window from one integer register

For m≥1 let D be the integer encoded by the true word d_n,…,d_{n+m−1}. Summing the cocycle with the radix weights gives

    K = C_{n+m}−16^m C_n = D+16^m e_n−e_{n+m}.

Thus given the native carry word, or just C_{n+m} mod 16^m, the m-digit real word has at most two possible labels. The circular error in the approximation y_n≈(C_{n+m} mod 16^m)/16^m is at most 2·16^{−m}. More precisely all real words yielding the same register lie in two adjacent bins, a single circular arc of length 2·16^{−m}. Use the differences ||Qπ|| from [the future disclosure proof](FUTURE_DISCLOSURE.md). On every sufficiently large shell, after any common wait t≥1 the single low integer register C_{N+t+m} mod 16^m recovers the entire original N for m=ceil(6.2(2B+t)). It may equivalently be accumulated from m literal carries on the subsequent path. The floor operation defining C already uses the real cut. The 2-adic residue of U itself is a different observation. The one-register device spends 4m bits of readout resolution. Presenting it as one measured object preserves that cost.

## What the whole carry word can additionally encode

The reverse fiber has a subexponential size bound even when a seam occupies much of the shell. Fix N≥B sufficiently large; m may grow arbitrarily. Put g=⌊log₁₆ B⌋. If e_i=1 for i≥B, then y_i<T_i<16^{−g}, so its next g true digits are zero. Within a true zero run, y_{i+1}=16y_i and T_{i+1}<16T_i. Thus e can only be an initial string of ones there, followed by zeros. In a given length-m completed word, only complete zero runs of length l≥g can have this nonzero prefix, together with the possibly incomplete last run. There are at most l+1 options per complete run and at most m+1 for the final run. At most two possibilities remain for e_{N+m}. Since log(l+1)/l decreases, the number of possible literal carry words given this true word is at most

    2(m+1)(g+1)^{m/g}.

This is a support statement for *all clocks in the shell*, using no probabilistic assumption on the true digits. In bits, for arbitrary extra information V,

    H(d^m | κ^m,V) ≤ 1,
    H(κ^m | d^m,V) ≤ E_{B,m} = 1+log₂(m+1)+(m/g)log₂(g+1).

Here κ^m starts with κ_{N+1}, and the same bounds hold if the readings start at N+t for a common t≥0. Consequently for any B→∞ and m→∞, the words have the same conditional entropy per digit up to o(1), uniformly over V. Also the discrepancy between their respective mutual informations with any finite target, conditional on V, is ≤E_{B,m}. This preserves the rate even in a setting where raw 15 and completed 0 persist in place of each other for a long interval.

There is an explicit classification at stationary infinite depth. On [B,2B), the number of transitions of e is O(1+B/g): each zero run hosting an active seam accounts for at most two transitions and has at least g sites except for a clipped endpoint. Hence in every joint stationary empirical digit-process limit, e_i=E for all i almost surely. Invariance and countable intersection make this simultaneous for all time shifts. On the branch E=1 the true trajectory has every digit zero and the raw carries are all 15. On E=0 both trajectories have identical digits. The latent seam bit has zero entropy *rate* and may have positive entropy as a single branch label. Its mass on the selected π orbit remains unbounded by this classification. At any fixed k all nonconstant words, as well as all words other than 0^k and 15^k, therefore have the same limiting frequencies in the two readings. Directly their finite discrepancy is O(k/g+k/B) by removing the starts meeting a transition. When the true word law is Haar the all-zero branch has zero mass. When the raw word law is Haar the all-15 branch has zero mass. Thus ordinary hexadecimal word normality of either stream is equivalent to that of the other, allowing the sparse literal symbol 16 in the raw comparison. This concerns frequency limits; no premise of normality has been proved.

## A fully rational ordinal-disclosure test

In the conditional packing proof of [Future disclosure](FUTURE_DISCLOSURE.md) replace all true output windows by the successive **literal raw carries** on the same physical clocks. Carrier blocks and translations of the native observer are unchanged. The full output window has length m≤M+r=O(log B) and tends to infinity; its raw entropy is bounded above by the completed-word entropy plus E_{B,m}=o(M). The same per-carrier-digit lower bound 4−h(1+r/M)−o(1) on remaining uncertainty follows, even when k is fixed. It would not suffice simply to divide a per-window O(log log B) error by fixed k; the proof first packs into the long carrier word. After this early raw record, a later native carry sequence or its terminal integer register decodes the shell clock and exactly pays the remaining realized surprise in cumulative comparative log score. In particular the all-shell gain tests for a positive entropy floor and for base-16 normality may be posed entirely on the original rational recurrence. The requisite lower gain on the selected source is open.

**Controls.** The [finite probe](raw_carry_disclosure_probe.py) reads the raw integer carry from the four taps and independently certifies the true digits using Machin and BBP. It compares both window supports and unique-decoding depths. Changed-seed tests include an invariant seam bit of one, and a genuine literal 16 followed by zeros. They show why omitting the carry bit can change whole-word interpretations. [Receipt](raw_carry_disclosure_receipt.json)
