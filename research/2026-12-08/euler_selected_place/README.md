# Which Euler factors the BBP observer can actually see

The radix map has primitive cycles, integer prime factors in its periodic denominators, and a distinguished real orbit from the zero-seeded BBP source. This packet identifies operations relating all three. At the exact chronological conductor H_n, the difference between two periodic-path counts is the gcd in the actual selected-numerator congruence. On the four individual lanes the pole labels also allow exact reconstruction of two clocks per retained lane reading. The remaining normality question is the frequency of paths taken by the named real orbit.

This is an additive child of [#752](https://github.com/femboy2112/SUCC/pull/752), with pinned inputs from [#751](https://github.com/femboy2112/SUCC/pull/751), [#753](https://github.com/femboy2112/SUCC/pull/753) and the concurrently opened [#754](https://github.com/femboy2112/SUCC/pull/754). In particular DA-02–04 already give the circle orbit zeta and its totient bridge, and DA-08 supplies the common signed Chebyshev filter. The estimates and tests below specify what additional structure the zero seed, named lanes, chosen embedding or observation graph contribute.

| Question | Proven statement and boundary |
| --- | --- |
| Why do the factors recur? | Evaluating the same clock difference on the expanding radix mode and on a tail moment gives the two factors. All normalized ratios equal one at t=1/√2. Their phase minima and their second derivative are explicit. A log cutoff of the marked geometric series has finite part −1/12. [Derivation, two Euler products and observation at −1](LOCAL_FACTORS.md) |
| What does the factor count on the genuine history grid? | The residue graph has 16ʰ−1+gcd(H,16ʰ−1) closed paths, the circle has 16ʰ−1 fixed points. Their difference gives the chronological gcd exactly at H=H_n. At H=17 exactly one successor is forbidden from each state. The unwrapped raw tape has O(B/log B) exceptional edges per shell. Normality requires the correct frequencies of arbitrarily long allowed words. [Graph, cut endpoints and single-prime criterion](PRIME17_TAPE.md) |
| What is shared by 37 and 73? | At lag nine both primes read the same signed winding innovations. Counting joint prime-periodic endpoints gives 288 period-nine cycles of exact denominator 37·73. The iid winding-word comparison has different leading pole phases: three at 73 and nine at 37. On the selected source the first joint cancellation of the nearest return numerator occurs at clock 996 within an exhaustive 8,192-clock scan. [Actual return addresses and first departure](PRIME_CARRY.md) · [Word readout, cycles and comparison spectrum](PRIME_WINDING_WORDS.md) |
| Can all finite valuations be silent? | At every distinct pair in every sufficiently late raw source shell, one minus the root of unity of the phase gap is an algebraic unit. The mean of its logarithmic modulus over all conjugates is exactly zero. Even conditioning on many original congruences leaves an exponentially small mean. The normality test still singles out one real embedding. [Selected-unit theorem, product criterion and hostile seed](SELECTED_UNITS.md) |
| What does a mixed clock difference select? | A complete parity classification closes the mixed-odd-step valuation question in CP-01. In the exceptional parity one binary root determines all excess orders, with an explicit shift from the midpoint. One irrational window detects the original normality property on any fixed root class. [Mixed valuation](MIXED_STEP_PHASE.md) · [Sharp aperture and stride conditions](ROOT_FIBER_APERTURE.md) |
| Where does the analytic endpoint enter the precision? | On the DA-08 signed filter the true moment is asymptotic to (−1)ᵐ times a positive explicit Gamma constant times m⁻¹ᐟ⁴. A positive-measure observer retaining only the summed moments has an attained rational Padé interval and a matching exponential lower bound. [Endpoint asymptotic](CHEBYSHEV_ENDPOINT.md) · [Scalar-moment interval](MOMENT_PADE.md) |
| What changes if the observer retains the four lanes? | With the pole labels and m readings per lane, Jacobi division reconstructs the unwrapped U through clock 2m exactly. At clock 2m+1 a Gaussian comparison agrees on the retained information and has a strictly positive, explicitly priced defect. A second lane-wise filter for the *completed* real coordinate has sharp sub-cell threshold m/n≈0.57823, with an exact 2-adic valuation on the same output. [Exact chronological window](EXACT_WINDOW.md) · [Lane-specific Jacobi theorem](LANE_JACOBI.md) |
| What does a persistent tent excess cost? | Each limiting zero-seeded prime-17 tape with signed tent excess E has entropy-rate deficit at least [(16 log16−15)/225] E nats per clock. A single bound controls all fifteen primitive frequency classes. A positive-density shrinking tube incurs a corresponding quadratic information-rate cost. The required zero-deficit assertion for π remains open. [Information-rate theorem](TENT_INFORMATION_RATE.md) |

An [invertible observation clock](REVERSIBLE_CLOCK.md) on a computable binary-normal stream visits every hex word and preserves every input bit. It has exactly 1/16 bit of entropy deficit per hex tick, the smallest positive deficit among sixteen-leaf memoryless prefix trees. With an explicit comparison BBP seed the signed tent detects this deficit even though the carrier has full observable support.

## Replaying the evidence

Each Python file runs directly from this directory with Python 3 and prints the corresponding JSON receipt. The fixed lanes and zero seed are used for every original-source census. Every alternate seed, measure, embedding, edge law and iid comparison is identified in its proof. Use the separate rational counterexamples and the finite benchmarks to test the mathematical hypotheses; a long finite word cannot establish its asymptotic frequencies.

| Probe | Receipt |
| --- | --- |
| [factor_probe.py](factor_probe.py) | [Divisor and orbit products](factor_receipt.json) |
| [unit_probe.py](unit_probe.py) | [Raw gap conductors, cyclotomic norms and conditional fibers](unit_receipt.json) |
| [prime17_tape.py](prime17_tape.py) | [Selected mod-17 tape and graph](prime17_tape_receipt.json) |
| [periodic_carry.py](periodic_carry.py) | [Prime cancellations and signed carries](periodic_carry_receipt.json) |
| [prime_word_probe.py](prime_word_probe.py) | [37/73 winding-word spectra](prime_word_receipt.json) |
| [mixed_step_phase.py](mixed_step_phase.py) | [Binary valuations and isometries](mixed_step_phase_receipt.json) |
| [root_fiber_probe.py](root_fiber_probe.py) | [Aperture tests](root_fiber_receipt.json) |
| [chebyshev_probe.py](chebyshev_probe.py) | [Exact enclosures for signed moments](chebyshev_receipt.json) |
| [moment_pade.py](moment_pade.py) | [Scalar-moment error](moment_pade_receipt.json) |
| [window_probe.py](window_probe.py) | [Exact winding and first distinguishing readout](window_receipt.json) |
| [lane_jacobi_probe.py](lane_jacobi_probe.py) | [Signed real error, binary depth and cutoff](lane_jacobi_receipt.json) |
| [reversible_clock.py](reversible_clock.py) | [Prefix tree rates, reversibility and signed tent](reversible_clock_receipt.json) |

The general facts about dynamical zetas, Jacobi polynomials, Gaussian quadrature and Euler products are classical. The source-specific conclusions in the table are paper deductions. The receipts cover their stated finite inputs. A verdict-changing upper bound would show that every genuine subsequential prime-17 tape attains entropy log 16, or equivalently establish the all-length criterion using either lag-nine winding prime. Current results quantify what a failure would cost. Base-16 normality of π and RH remain open.
