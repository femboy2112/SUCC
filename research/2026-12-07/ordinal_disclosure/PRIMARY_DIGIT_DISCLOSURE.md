# The exact price of recovering the BBP clock at a later primary observation

On the natural stride-four shell I_B=[B,2B)∩4ℤ keep Λ=(plateau,n mod 36,three low primary return numerators), with every bad current start given its own label. N denotes the uniformly chosen clock in I_B. The underlying source has the original four taps and zero seed. Use the fixed deep carriers at 5,37,73 of [DC-02/04](../../2026-12-06/interferentia_deep_carrier/FOURIER.md) with θ=1/16, or the original or old-shallow-absorbed joint carriers of [OS-01–04](../../2026-12-06/interferentia_ordinal_strands/STRANDS.md) with θ=5/24. These branches prove the free rotation on each natural plateau and the bounded denominator losses used below. We do not assign the formulas for the *natural* fiber sizes to an observer that additionally discloses finer reset intervals or an absolute time.

## How much of the clock is still hidden?

Set ell_p=floor(θ log_p B). On a good natural plateau the K_p-threshold depth and numerator loss ν_p are fixed. Λ=λ restricts the possible clocks to consecutive values

    n_j=n₀+Δj,    0≤j<M_λ,    Δ=36 ∏_p p^(ell_p−ν_p−1) ≍ B^(3θ).

This holds for all large B when each low digit depth exceeds its bounded loss and the initial step valuation. In the p-coordinate X_p(n_j)=a(16^Δ)^j/p^(K_p−ν_p), with p∤a, and v_p(16^Δ−1)=ell_p−ν_p. These are the inherited arithmetic fiber formulas. The symbol M_λ counts actual clocks, including the incomplete final progression. Each natural plateau has O(B^(1−θ)) physical times because any octave containing a multiple of T_p=p^(K_p(B)−ell_p+1) triggers a cut, with T_p≍B^(1−θ). Thus M_λ≤C B^(1−4θ). There are O(B^θ) plateaus, O(B^(3θ)) labels on each, and O(B^θ) singleton cuts. Under the uniform shell law,

    P(M_Λ ≤ B^(1−4θ) exp(−t)) ≤ C' exp(−t),   t≥0.

Indeed each such cell has that many starts at most, and the number of cells is O(B^(4θ)). In particular log M_Λ=(1−4θ)log B+O(1) in mean absolute deviation. Therefore H(N|Λ)=(1−4θ)log B+O(1). The currently missing clock information is three quarters of log B on DC's schedule and one sixth on the distinct quartic schedule. The equalities concern prior uncertainty at a sampled clock.

## A delayed primary port reads that uncertainty one digit at a time

Fix one of the three primes. At a later clock n+g, take the canonical numerator of its actual full return carrier at the available native denominator p^{K_p(n+g+d)}. The observer reads the next m base-p digits **above** its lowest ell_p positions; it already holds λ. Positions beyond the native denominator can be zero-padded. The lag, prime and requested precision are known. This online port computes a finite residue from the actual source. To get the ideal register for comparison, instead transport the current numerator by 16^g in its current native modulus p^{K_p(n+d)}. On every window between n and n+g+d that avoids a cut the two readings agree. The original low digits of the transported numerator equal 16^g times the known Z_p numerator modulo p^{ell_p}. No extra address digits are provided.

For n_j,n_k in one fiber, the valuation of the difference of the two transported numerators, below the available-depth cap, is

    ν_p+v_p((16^Δ)^(j−k)−1) = ell_p+v_p(j−k).

The common multiplier 16^g is a p-adic unit. This identity is the lifting-the-exponent formula on the literal progression, and includes all physical lags. Thus reading the next m transported digits partitions the candidate indices exactly by j mod p^m up to saturation at m=K_p−ell_p. Full saturation has p^(K_p−ell_p)≍B^(1−θ) classes, exceeding M_λ for large B. One current canonical primary numerator plus Λ therefore identifies the **whole shell clock**. In fact only m_λ=ceil(log_p M_λ) new digits are needed. This is within one p-digit of the shortest possible worst-case fixed-length code for this cell. It also gives a prefix-reading policy whose mean bit cost differs from H(N|Λ)/log 2 by less than log₂ p. Acquisition of one such native-depth readout may itself require computing its p-adic digits. This result counts the bits transferred at the declared port.

At smaller depths put m'=min(m,m_λ); deeper measurements refine no further for this decoded target. Write M_λ=u p^{m'}+v, 0≤v<p^{m'}. The conditional entropy remaining in this ideal fiber is exactly

    [v(u+1)log(u+1)+(p^{m'}−v)u log u]/M_λ,

with 0 log 0 interpreted as zero. The classes have u or u+1 clocks. The expression differs from (log M_λ−m log p)_+ by at most log 2. This includes the last partially used digit. Passing to expectation uses the preceding mean bound on log M_Λ and the 1-Lipschitz property of the positive part.

Let F_m denote the *true* later port, retaining every start. For any g≥0 with g+d=o(B^{1−θ}) the probability of crossing a cut or shell edge is bounded by r=O((g+d+1)B^{θ−1})=o(1). Couple ideal and true observations on the actual clock. Adding the common disagreement flag costs at most h₂(r) on each side, and conditional clock entropy on its bad part is at most log |I_B|. Using the actual disagreement probability in h₂ or an eventual increasing upper bound gives

    H(N|Λ,F_m) = ((1−4θ)log B − m log p)_+ + O(1)+O(h₂(r)+r log B).

The estimate is uniform in m and p among the three specified choices. It gives an explicit linear information profile up to saturation. At g=O(B^{1−θ−ε}) for fixed ε>0 the additional entropy error is o(1). For the adaptive choice m=m_λ the actual clock is decoded correctly outside the same exceptional mass. No future cut flag is supplied. Any forced delay g→∞ below the indicated scale still permits the declared recovery.

## An exact mixed-place budget and the first differing digit

The same clock j is seen at all three primes. Reading m_p additional positions at each of them, at three potentially different declared delays, gives j mod Q with Q=∏p^{m_p} by the ordinary Chinese remainder theorem, until a conductor saturates. The baseline depth-two binary word is already determined by the address mod 36. Also allow the observer to read m₂ additional digits of the *native dyadic state* U at a known delayed clock: its [proven dyadic isometry](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md) identifies congruence modulo 2^{m₂+2} of this state with congruence of its time modulo 2^{m₂+2}. Since v₂(Δ)=2, and every candidate shares the two low time bits, the additional binary word partitions j exactly modulo 2^{m₂}. This factor never needs the no-cut condition.

Thus the four-port budget is Q=2^{m₂}5^{m₅}37^{m₃₇}73^{m₇₃}. Moduli with excess precision can be capped at current conductor depth: by the time an individual odd conductor saturates its period already exceeds the entire fiber. The exact floor/ceiling occupancy formula above applies with Q in place of the one-prime modulus. In particular for fixed nonnegative digit budgets per shell the genuinely observed residual entropy is

    [(1−4θ)log B − Σ_{p∈{2,5,37,73}} m_p log p]_+ + O(1)+O(h₂(r)+r log B).

Here r bounds the union of odd-port crossing and edge probabilities for the selected delays. For any two distinct candidates j,k in a good fiber the first additional distinguishing p-digit is precisely 1+v_p(j−k), on the ideal branches and on uninterrupted actual branches. At p=2 the analogous statement is exact at every delayed clock. An adaptive observer may select the next place from its existing transcript. On a free branch each resulting cell is still a single congruence class; multiplication of Q by the selected prime splits that cell into sizes differing by at most one. Reading until Q≥M_λ uses less than log M_λ+log 73 nats of digit capacity, and identifies the candidate. The chosen port carries no extra information if its choice is a rule of the existing transcript. Using both 2 and 5 here combines a binary clock register with a prime-return register. Equating those registers with the fractional digits of a real decimal would require a further observation map.

## Every retained function of the clock has a future score account

With F the full adaptive report, let T be any deterministic current mark on this finite shell. The ratio between predictions of the same future report given (Λ,T) and given Λ satisfies exactly at the realized clock

    log[P(F|Λ,T)/P(F|Λ)] = −log P(T|Λ) + log P(T|Λ,F).

For every map T, the remaining surprise obeys

    0 ≤ −log P(T|Λ,F) ≤ −log P(N|Λ,F)

on the **same** records. By decoding, H(N|Λ,F)≤h₂(r)+r log |I_B|=o(log B). Thus the deficit between future predictive gain and current hidden surprise is o(log B) in mean and in probability, uniformly even over families of deterministic marks chosen separately for each shell. No nonnormality hypothesis enters. Examples include the real digit label, a fresh same-prime word, the outside-prime signal or their joint mark. A source map implementing an absolute constant mark yields zero predictive gain. Revealing a clock-dependent mark can lead to large gains even when the output digit sequence is normal. The selected *unconditional* signed output law remains open.

Two delayed records can also share this information without present access to N. Take one sufficiently long actual primary digit window before n and a second sufficiently long one after it, both inside a single natural plateau except on o(1) mass. Their primes may differ and known relative shifts may grow o(B^{1−θ}). Either window and Λ recovers N by the unit rotation and this fiber theorem. Each transcript is itself determined by N. Chain rules give their conditional mutual information as H(N|Λ)+o(log B), hence (1−4θ)log B+o(log B). This uses the fine canonical numerator resolution; [screening of coarser older real words](../ordinal_carrier/PRIME_LAG_SCREEN.md) remains valid at its own resolution.

## Finite calibration at depths where an asymptotic premise can fail

For a finite good fiber of physical step Δ the general class exponent for m extra digits is

    e=max(0, min(K,ell_p+m)−ν_p−v_p(16^Δ−1)).

Here valuation of a zero numerator may be taken as K. The classes are j mod p^e. In a small shell the first additional positions may all be constant and the period at the full modulus can be shorter than the fiber. This finite formula follows from the same valuation difference; it prevents promoting an often-vacuous finite score to the large-shell bound. The [source probe](primary_digit_disclosure.py) enumerates genuine fibers, compares exact prefix-induced partitions, and counts how frequently ignoring the valuation and interval boundaries supplies a wrong answer. A sharp next question is whether a short *real* hexadecimal word port, with no p-adic choice of positions, can reach the same optimal clock-bit price. The chronological real-digit decoder in [the forecast result](DELAYED_PRIME_FORECAST.md) presently uses a larger guaranteed width.

The independent finite replay covered 6,788 exact partition identities on 513, 1,025 and 2,048 stride-four starts. Discarding the finite valuation delay gave a wrong class count in 698 cases. At B=8,191, p=37, every tested nonsingleton candidate was recovered by the adaptive delayed port; the same finite recipe at p=5 was ambiguous or wrong on 1,886 such starts. These observations illustrate why the bounded losses, growing ell_p and scale of the cuts appear in the asymptotic theorem. [Receipt](primary_digit_disclosure_receipt.json)
