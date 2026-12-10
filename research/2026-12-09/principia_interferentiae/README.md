# Principia Interferentiae · What a persistent complementary echo would cost

**Status on 9 December 2026 · Base-16 normality of π remains open.** This is an additive child of [Communionis, PR #818](https://github.com/femboy2112/SUCC/pull/818), pinned at [8ff7af64](https://github.com/femboy2112/SUCC/commit/8ff7af641e65c45b4503fa99e7cefb8444503dc2). The new work controls parts of the authentic complementary interaction, proves what any surviving bias would have to do, and constructs adversarial arithmetic histories that explain why those constraints alone do not force decay.

## The question in the observer's language

The E-Tower receives two streams. One records selected prime coordinates. The other records the integer winding left over after that choice. Can both streams look uniform while their sum keeps transmitting a bias? **Yes.** Even observing every denominator after a specified starting clock can miss it. But a bias would have to transmit *new shared information at every sufficiently fine resolution*. And a large part of the two-stream spectrum can now be excluded unconditionally.

A useful way to see the distinction is to hand an observer one additional genuine prime and recompute both readings. At resolution $M$, send the bins $U,V$ of these readings. In almost every enlarged chart, $U$ is close to uniform, $V$ is close to uniform, and

$$
 (U,V)\ \simeq\ (U_*, S_M-1-U_*\bmod M).
$$

Here $U_*$ is uniform independent of $S_M$, and $S_M$ linearly interpolates each true orbit point between its two neighboring grid nodes. The unit shift comes from the carry. Equation (2) of [CH-1](CHARTS.md) specifies the total variation error, exceptional set and growing aperture. One can read the remaining signal directly by adding the bins and restoring the unit. Every off-diagonal joint character cancels up to that error. The diagonal retains the hard arithmetic.

## Start here

1. [Charts and the exact Green energy](CHARTS.md) give the one-prime theorem, the signed diagonal, a sharp grid error, and the primitive innovation at each finite resolution.
2. [Information increments](INCREMENTS.md) relate that innovation to what the next hexadecimal digit must disclose. They also prove a bound on the fraction of exceptional charts among all subsets of the old prime bank.
3. [Temporal spectrum](SPECTRUM.md) and [resonant strides](STRIDES.md) locate the signed interaction in frequency. SP-5 gives an equivalent bounded test. ST-3 gives a different, one-sided test on the original two-prime split. ST-4 shows exactly why its converse fails.
4. [Omitted-prime cancellation](ARITHMETIC.md) and [the enlarged bank](LARGE_BANK.md) control mixed prime and clock predictors and the total of every proper coefficient of the origin-selection polynomial. The enlarged case saves a power where the earlier unsigned estimate tends to $3/4$.
5. [Shared observer records](JOINING.md) and [hostile arithmetic histories](OBSTRUCTION.md) quantify the cost of the interaction, show sharpness at small bias, and separate selecting a boundary from estimating it.
6. [Validation and numerical scope](VALIDATION.md) gives exact replays, holdouts, mutations, and the distinction between rigorous enclosures and floating diagnostics.

## Fixed conventions and proof obligations

Use $e(x)=\exp(2\pi i x)$ and $b=16$. The literal calibrated recurrence is

$$
 R_0=0,\quad R_n=16R_{n-1}
 +\frac{60}{8n-7}-\frac{30}{8n-4}-\frac{15}{8n-3}-\frac{15}{8n-2}.
$$

Write $\beta=15\pi/16$, $Y_n=\{16^n\beta\}$, $\mu_B$ for its empirical law at $B<n\le2B$, and $J_B$ for the average of $B_2(\{Y_i-Y_j\})$ over all ordered pairs there, with $B_2(x)=x^2-x+1/6$. Use positive phase exponents and negative analysis exponents for the temporal DFT. Pair opposite frequencies. The temporal spectra of SP and the joint digit characters of CH are in different variables.

[CO-06 and CM-01–04](../principia_communionis/BAND.md) give $J_B\to0$ on all dyadic shells iff π is base-16 normal. [CM-05–07](../principia_communionis/ECHO.md) transport the echo using **both endpoints**, control clock-predictable terms and identify the signed sum left to bound. The classical relationship between the forced and completed orbits is discussed in [Bailey–Crandall](https://www.davidhbailey.com/dhbpapers/bcrandom.pdf) and [Lagarias](https://arxiv.org/abs/math/0101055). We do not assume Hypothesis A. [AR-1](ARITHMETIC.md) specifies the application of [Bourgain–Chang, Theorem 4.1](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf#page=38). No RH, GRH, independence hypothesis on π, or formal proof assistant result enters the claims.

## Claim ledger

| Result | Earned scope | What it leaves open |
|---|---|---|
| AR-1–2 | Classical input plus local proof of power savings against sparse hybrid prime and temporal projections, including a post-birth estimate | The remaining high-dimensional projection |
| AR-3–4 | Local proof of absolute power-small proper coefficients even for old active primes $p>B^{2/3}$ with limiting reciprocal mass $\log(3/2)$ | The full coefficient agrees with the unknown selected amplitude up to power-small error |
| SP-1–5 | Local fourth-moment bound, $\Omega(\sqrt B)$ required bins in the original polynomial-lag split and $\Omega(B)$ in each one-prime representation on many lags. Bounded signed criterion is an equivalence | Sign cancellation across ordinary-sized terms |
| ST-1–4 | Local proof of $\Omega_\eta(B)$ required bins on special macroscopic lags even for the original complement. Converse to this sufficient criterion refuted on normal comparison tapes | One successful stride at the required scales for the chosen source |
| CH-1–4 | Local proof of a universal joint law up to the actual diagonal, plus exact energy identities | The law on that diagonal |
| CH-5–6 | Local proof of a uniform information cost, exact branch monotonicity and exceptional-set bound. Fixed and moving limits distinguished by counterexample | An authenticated upper bound on the increment |
| J1–3 | Local lower bounds on mutual information and common predictor dimension after disclosures | Upper bound for the literal input |
| O1–5 | Local comparison construction preserving all post-onset denominators. Marginal tests refuted as a standalone inference. Exact finite replay | These alternative seeds fail the full prebirth test |
| Five scripts and O5 | Tested at stated finite parameters only | No fitted rate or extrapolation |

## One estimate that would change the verdict

Let $\widehat I_m(B)$ be the median empirical mutual information, in nats, of the two $m$-bin readings after appending one old prime as in CH-1. Put $\Delta_M(B)=\widehat I_{16M}(B)-\widehat I_M(B)$. For some $\delta,\xi>0$, uniformly for $16M\le B^\delta$, CH-3–5 give

$$
 \Delta_M(B)\ \ge\
 4(1-16^{-2})J_B-\frac{2}{16M}
 -O((B^{-\xi}+B^{-1})\log(2B)).
$$

A proof of $\Delta_{M_B}(B)\to0$ for **one** sequence $M_B\to\infty$ in this aperture over every sufficiently large dyadic shell would finish the argument. The existence version is equivalent to normality. Its independent content here is the proved chart law and the lower bound across every admissible resolution. A prescribed fast depth can fail even on a normal tape.

The next arithmetic target is an upper bound on the three nonnegative conditional information terms of CH-5 using the literal zero winding and the first nonzero prime charges. Any proposed proof based only on post-onset denominators, separated spectra or marginal entropy must first fail on the O1–3 biased comparison laws and pass their uniform control. An argument replacing one unknown old prime by a uniform comparison would force smallness even on the lock by AR-4, so that substitution loses exactly the distinction required. The steady communication criterion survives. Decay of its actual input remains unproved.
