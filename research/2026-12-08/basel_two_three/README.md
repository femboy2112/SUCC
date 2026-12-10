# The 2 and 3 places on the selected BBP computation

This packet extends [#758](https://github.com/femboy2112/SUCC/pull/758) at 54341a59 and reads the parallel [#757](https://github.com/femboy2112/SUCC/pull/757) at 91e1b3c7. The question is whether the two prime actions force uniform real digits for the specific BBP value π/16. All normality statements here concern base 16, equivalently base 2. The results below are paper theorems in their stated domains. The script receipts are finite cross-checks.

## What the observer can now read

| Question | Result |
| --- | --- |
| Why the reciprocal squares? | Following pairs of successor counts by increasing sum gives gcd h with limiting probability 1/[ζ(2)h²]. On selected BBP states this yields the exact Bernoulli gap energy. Squaring the actual four-lane series independently gives ζ(2) as a harmonic convolution; its signed 2- and 3-divisibility gates interact. [Two-counter derivation](SUCCESSOR_BASEL.md) |
| Does the reflection select 2 and 3? | Deleting precisely these primes gives (π/3)². It is the unique deletion giving (π/m)² for a positive integer m, even allowing infinite prime sets. It is also the unique nonempty finite prime set with integral reflected multiplicity. Equal fibers of a concrete 36-state observer give that multiplicity 3. Under uniform CRT sampling an immediate choice of both projective directions at the first level has eventual disagreement probability 17/72; retaining a pending direction gives a coherent refinement. [Normalization](BASEL_NORMALIZATION.md) · [Observer and refinement proof](REFLECTION_SELECTOR.md) |
| When does the register reveal the prime? | Folded parity masses ±1/5 already expose 5; modulus 10 is the first deepening in its named family. The modulus-nine witnesses 37 and 73 select distinct algebraic poles. The first cylinder detecting 43 is at modulus 28. [Modulus thresholds](OBSERVER_MODULUS.md) · [Full prime-power readouts](POLE_CHARACTERS.md) |
| Can one read the entire chronological ternary denominator? | For A=⌊log₃(8n)⌋, the exponent in the reduced denominator of U_n is A, A−1 or A−2, exactly determined by the parity of A and the first two ternary digits of 8n. The first double loss occurs at n=6. A second proof by nested birth intervals supplies seed-independent local estimates. [Pointwise law](TERNARY_LEADING_DIGITS.md) · [Nested intervals](TERNARY_BIRTH_DEPTH.md) |
| What do the radix-16 dynamics do to the actual ternary numerator? | On complete ternary blocks the normalized register has a Haar law in one unit coset for even block index and an explicit mixture of four cosets for odd index. All higher ternary digits are jointly uniform conditional on the forced valuation and leading unit. Their chronological process is a rotation, with explicit persistent mod-nine lag correlations. The real innovation torus is independent of this local register and its significand in the joint weak limit. [Ternary shell law](TERNARY_SHELL_LAW.md) · [Joint distributions](TERNARY_STATE_OBSERVER.md) |
| What really is maximally shuffled? | Sixteen order-dilated rational innovations equidistribute jointly. A bounded observer can simultaneously see a polynomial-sized clock modulus, a growing number of unit digits of the true ternary past, and a growing window of nearby states. Its correlation with every fixed nontrivial innovation character still vanishes at a power rate in the displayed regime. [Torus and relations](DILATED_CLOCKS.md) · [Conditional state theorem](TERNARY_STATE_OBSERVER.md) |
| What does −1 measure on this source? | The reciprocal-square Fourier energy equals −π² times the shifted zeta value at −1 for the actual gap measure. At s=1 the selected finite pole residue is precisely 1/(4B); the finite part contains γ/(4B) and an explicit sum of log-sine distances. A growing bank of ternary readings retains exponential reduced denominator in every distinct difference. [Reflection and analytic test](SPECTRAL_SEAM.md) · [Selected pole residue](SELECTED_POLE_RESIDUE.md) |
| Which entropy would a bias have to retain? | On each limiting pair the mutual information per hex digit equals log 16 minus the projected entropy rate. Under tripling invariance of that projection, its non-Haar part has zero collision dimension. A subexponential-probability concentration can coexist with positive average Shannon entropy. [Information and rigidity](TWO_THREE_OBSERVER.md) |

## The remaining arithmetic question

Average the four binary substeps of the actual projected shell and call its law λ_B. It is sufficient to prove, on every limiting law, that tripling preserves the law and that the probability of two independent draws landing in the same fine arc gains a positive power of the arc length on arbitrarily fine scales. The signed Bernoulli energy tests the first condition continuously. Under the first condition, the second can also be tested by analytic regularity of the selected Fourier Dirichlet series at one. Neither estimate has been established on this orbit. The conditional state theorem eliminates the part of any surviving mode predictable from its specified observer.

Distinct rational phases and unity of the finite Euler normalizations do not estimate proximity within real arcs. The [denominator-matched comparison](DENOMINATOR_TWIN.md) gives an explicit changed forcing with the same complete denominator sequence and a locked completed orbit. The [sixteen-clock comparison](DILATED_CLOCKS.md) also preserves the limiting multivariate shuffle. A verdict-changing probe estimates the angular occupation or signed tripling defect **on the unmodified four-lane numerator**, with the clock limit taken before the angular resolution limit.

## Replay

Run each script with Python 3 from a checkout of this branch. Each prints the adjacent JSON receipt; the linked outputs contain the finite bounds and control cases. Theorems about limits use the derivations above.

| Script | Checked-in output |
| --- | --- |
| [Successor weights](successor_basel.py) | [Gcd and source controls](successor_basel_receipt.json) |
| [Balanced selector](reflection_selector.py) | [Reflection and lifts](reflection_selector_receipt.json) |
| [Cylinders](observer_modulus.py) | [Thresholds](observer_modulus_receipt.json) |
| [Pole characters](pole_characters.py) | [Prime-power cells](pole_characters_receipt.json) |
| [Chronological recurrence](ternary_birth_depth.py) | [Nested depths](ternary_birth_depth_receipt.json) |
| [Leading digits](ternary_leading_digits.py) | [Pointwise depth checks](ternary_leading_digits_receipt.json) |
| [Ternary shell law](ternary_shell_law.py) | [Local Haar calibration](ternary_shell_law_receipt.json) |
| [Sparse state precision](ternary_state_readout.py) | [Unit digits and mutations](ternary_state_readout_receipt.json) |
| [Rational control](denominator_twin.py) | [Denominators and locking](denominator_twin_receipt.json) |
| [Projected shell](two_three_observer.py) | [Signed gap energies](two_three_observer_receipt.json) |
| [Dilation and reflection](reflection_shuffle.py) | [Signed grids and binary depth](reflection_shuffle_receipt.json) |
| [Completed orbit](completed_holdout.py) | [Real tripling, collisions and a ternary-cylinder test](completed_holdout_receipt.json) |
| [Finite pole](selected_pole_residue.py) | [Exact sample support](selected_pole_residue_receipt.json) |
