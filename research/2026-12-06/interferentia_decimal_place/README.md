# Which local measurements recover the real BBP phase?

For the zero-seeded, radix-16 BBP recurrence, the rational state at cutoff $n$ is $U_n$. Its real fractional part is $U_n-\lfloor U_n\rfloor$. The question is what a finite observer of that same path must retain to produce this real output. The choice of local observable, the position of the radix point and the available source cutoffs each affect the answer.

## What comes from the companion branch

This packet joins the prime-direction study at `dff9dcbb` (PR #715) to the additive-tacks and multiplace proofs through `fd1a0309` (its proof files first landed at `ab667c26`). The latter already constructs a decimal successor address by pairing $U_n$ with the integer clock $J_n=(16^n-1)/15$. It also recovers real phases from the known winding and denominator, and gives the carry for sums of prime-primary components. Its protected-prime rivals preserve specified observations at 3, 5, 37 and 73 while changing the forcing. Its equidistribution theorem averages over digit combinations of actual returns. Real equidistribution along the one literal orbit remains open. We replayed all four companion receipts. [Additive tacks](../interferentia_additive_tacks/ADDITIVE_TACKS.md) · [Multiplace](../interferentia_additive_tacks/MULTIPLACE.md) · [Protected rivals](../interferentia_additive_tacks/PROTECTED_RIVALS.md)

## Results on the original forcing

| Status and question | Result and required observation |
| --- | --- |
| Proved. Can two measurements entirely at 2 suffice? | Two consecutive binary denominator depths of the actual normalized partial sums identify the clock by a maximum. Single-state observations can even agree at both exact prime depths and any fixed numbers of binary and quinary unit digits, yet have different real fractions, at positive density. [Adjacent collisions](ADJACENT_COLLISIONS.md) An explicit replay then constructs two finite modular registers, assembles a decimal numerator, and recovers the real fraction. [Binary-only input and decimal counterpart](BINARY_PREFIX.md) |
| Proved. Where is the decimal point? | The exact minimal shift making $10^kU_n$ integral at 2 and 5 is $k=\lfloor\log_5(8n)\rfloor$ for every $n\ge1$. It bounds the physical time to a known finite interval. Sufficient binary digits of the original state within that interval recover the exact clock, then the real fraction by source replay. [Proof and sharp precision](CLOCK.md) |
| Proved. Can the four taps themselves provide the other clock? | With $S(n)=16^{1-n}U_n$ and $S(0)=0$, the rational dilation difference $D(n)=(5S(5n)-S(n))/25$ induces an analytic isometric permutation at 5. Its divided differences are $-1$ modulo 5. [Derivation from the tap covariance](FIVE_CLOCK.md) |
| Proved. How do decimal digits move? | Combine the binary reading of $U_n$ with the quinary reading of $D(n)$. A time increment of $10^h$ decrements digit $h$ of this paired word, leaving all lower digits fixed. Every word appears once in every complete block at that depth. A past-only variant uses a retained checkpoint and the current clock modulo 5. [Clock and implementation](CLOCK.md) |
| Proved. What does the same rational measurement do over the reals? | $D(n)$ strictly decreases for positive clocks and tends to $4\pi/25$. Two real readings, $D(n)$ and $D(5n)$, recover the original rational $U_n$ exactly by rounding at a known denominator bound. The direct measurement uses physical cutoffs through $25n$. The five-adic telescope retains a nonzero boundary term. [Readout and precision bounds](TWO_READINGS.md) |
| Proved. When do local digits actually spell the real fraction? | After removing the local principal fraction, negative signed cuts at two positions a multiplicative order apart give a finite word for the complementary real fraction. A moving single cut with the stated multiplier transfers every fixed-frequency Weyl sum with bounded additive error. [Cut and examples](SIGNED_CUT.md) |
| Proved within the specified rational observation model. What happens with a known winding and incomplete local precision? | The full candidate set is explicit. At fixed reduced cofactor $d$, modulus $M\ge d$ suffices given the principal fraction and winding. Below the first-order conductor threshold, competitors can prescribe real phases with exponentially small error while preserving those registers and the normalized endpoint. They use changed forces. [Candidate formula and controls](PRINCIPAL.md) |

The [raw shifted state](FIVE_CLOCK.md) and the [paired clock](CLOCK.md) have different sampling laws. The former has a product distribution in logarithmically weighted physical time after retaining its unit at 5. The latter permutes all finite decimal words in ordinary complete time blocks. Neither marginal supplies a real digit frequency. The final section of [CLOCK.md](CLOCK.md) shows that equidistribution of the real phase on even one fixed paired-word class is equivalent to base-16 normality of $\pi$. This identifies a real observation that could distinguish stronger distributional hypotheses.

## Reproduce the observations

From this directory run the following seven programs using Python 3.10 or later, with assertions enabled. Each writes a JSON result. The combined [receipt](receipt.json) records the exact outputs. No third-party packages are required.

~~~sh
python binary_prefix_probe.py
python adjacent_collision_probe.py
python five_clock_probe.py
python clock_probe.py
python two_readings_probe.py
python signed_cut_probe.py
python principal_probe.py
~~~

The finite observations include 160 end-to-end binary-scale to decimal to real replays, four complete decimal levels through 10,000, 109,784 five-adic slope comparisons, 1,242 clock reconstructions, four held-out modular increments at 81–581-bit clocks, 96 exact two-reading recoveries, and rational rivals with prescribed real phases. Wrong weights, changed octave ages, omitted coordinates, misaligned cuts and one-digit-short observations have explicit controls. The all-clock assertions depend on the accompanying proofs. The orbit's real Weyl cancellation, normality of $\pi$, and a critical-line identification remain open here.
