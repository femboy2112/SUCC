# Choosing where to look in the past

Fix the genuine stride-four return, the three primes, the shell-frozen threshold, and the growing radix-b word of [DC-06/07](../../2026-12-06/interferentia_deep_carrier/SIGNAL.md). Here b=16^4, L=floor(log_b(B)/16), q=b^L. Use natural logs in this note. Call a pair of stride offsets eligible when it passes the explicit three-prime congruence screen in [the two-old-word theorem](PRIME_LAG_SCREEN.md). They lie in 0<r<s≤B^{2/3}. In measuring the present at n, the two old clocks are n−4s and n−4(s−r). Incomplete windows use a fixed padding symbol. They count in the clock distribution.

For each eligible pair j and prime p write W_{p,j} for the two real q-bins of the specified deep carrier at the old clocks and the intervening local records. F_p and S_p are the present deep carrier and complementary q-bins for that same prime. The selected return closes at clock n+d. If readout at n is required, drop the recent local return measurements whose endpoints follow n, and restrict to separated old clocks that have closed by n. The bounds survive projection. A return's complement and completed-word witness still refer to the selected return.

## A common set of hard times remains after observing two old words

**Paper theorem.** If π is nonnormal in base 16, there is a fixed word, tolerance, positive a, and a subsequence of shells on which the following holds. For at least a−o(1) of the actual times, at all three primes simultaneously, an exponentially large authentic-to-shuffled likelihood ratio occurs for a fraction 1−o(1) of all eligible pairs. One may preselect *any* distribution of eligible pairs for each shell, in which case the conclusion is in its probability mass. The same completed word is atypical at those times. The three per-prime likelihood ratios share a time index; multiplying them would require another hypothesis.

To prove it, choose the common atypical completed-word event G of authentic mass ≥a from [CS-04](CONDITIONAL_SHUFFLE.md). For each p,j let Q_{p,j} pair the current F_p and S_p independently conditional on W_{p,j}; let i_{p,j} be the genuine log likelihood relative to this conditional shuffle. The triple-bin discrepancy proof bounds the variation distance of (F_p,W_{p,j}) from uniform times its actual W marginal by a polynomially decaying number, uniformly in j. Indeed projecting its product approximation gives the same bound on the W marginal, and a triangle inequality costs at most a factor of two. CS-01's translated atypical-word count and the four possible raw/return shifts give Q_{p,j}(E_p)≤K exp(−κL), uniformly in p,j for some κ>0. On G every E_p fires. By the likelihood inequality, for 0<κ'<κ,

    P(time ∈ G and some i_{p,j}<κ'L) ≤ 3K exp(−(κ−κ')L).

Average over the chosen distribution on j. Markov's inequality now discards at most 3K exp(−(κ−κ')L/2) of the shell mass, leaving failed-lag mass at most exp(−(κ−κ')L/2) at every retained time in G. With uniform offsets the ineligible fraction among all pairs is O(B^{−1/15}); counting all pairs therefore gives the same limiting statement. This does not put the union of all past measurements in one observer. Reading a different pair defines a different observation.

## An adaptive observer can choose its own lag pair

Let N be the actual uniform shell clock and let J be a random eligible pair, chosen by any policy that may inspect N and its source data. Record the chosen pair along with its measurements. Assume I(N;J)=o(L). This charges only the information that selection of the pair communicates about the actual clock, even when the menu of possible pairs is large. A fixed choice costs zero. A deterministic selector with exp(o(L)) possible announcements meets the condition.

In the selected experiment P, at prime p the marked record is (J,W_{p,J},F_p,S_p). Define its actual log likelihood i* using its own conditional shuffle given (J,W_{p,J}). On the same bad shells,

    P(G and i* ≥ λL simultaneously at p=5,37,73) ≥ a−o(1)

for every fixed 0<λ<κ. Thus endogenous choice of an observation with a sublinear information budget cannot erase the record-level obstruction. The experiment allows retrospective policies; declaring a policy causal requires its inputs to be available by the announced observation time.

**Change-of-measure proof.** Write P₀ for the reference assignment with exactly the same marginals of N and J but independent choices. The full divergence is D(P||P₀)=I(N;J). Each displayed record, or any of its subrecords, has divergence at most this quantity by data processing. Under P₀ use the fixed-j estimate above. For any event E with P₀(E)≤exp(−cL), binary data processing gives P(E)≤(I(N;J)+log 2)/(cL). Apply it to the union of exceptional baseline likelihoods on G, absorbing fixed constants by decreasing c. G has the same authentic probability under either assignment since N keeps its law.

There is also a change in the likelihood instrument itself. For a record subset Z put l_Z=log(P_Z/P₀,Z) on its selected support. For W=W_{p,J}, F=F_p and S=S_p,

    i*−i_{p,J} = l_{JWFS}+l_{JW}−l_{JWF}−l_{JWS}.

The negative part of a marginal log density has expectation under P at most 1/e, by x log(1/x)≤1/e on [0,1] and integration against P₀. Thus E_P |l_Z|≤I(N;J)+2/e for every term. Markov and a union bound show that the change divided by L tends to zero in P-probability for all three primes. Choose an intermediate threshold between λ and κ to finish.

**Boundary and decisive test.** Revealing the full index makes every actual conditional shuffle equal to its true cell law and all log likelihoods vanish. Its clock information is log |I_B|, of order L at these scales. Conversely even large carrier/residual likelihoods can coexist with uniform output under positive copying. The witness here requires the *same times* to have an atypical output. On an all-shell sequence, suppressing that intersection for one assigned observer and one prime, for every fixed word and tolerance at a threshold below its shuffle exponent, would establish normality by the preceding argument. No such bound for the true remainder is inferred from the lag-screen estimate. The [finite selection check](lag_policy_probe.py) compares adaptive and exogenous marked histograms, including their conditional shuffles.
