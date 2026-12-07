# Causal alternatives and selected BBP digit frequencies

The [Law of Inferential Dichotomies](../../../docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md) asks a reasoner to exhibit the possibility space, prove which alternatives cover it, and establish what an observed effect can distinguish. The application here is to the authentic zero-seeded BBP path. A cutoff decoder, a uniformly rotating prime component, and cancellation at shell-dependent frequencies each leave a different set of possible real digit laws. We give positive distribution results and explicit tests of those remaining distinctions.

## Research results

| Claim and status | Observation and proof |
| --- | --- |
| **Proved under the stated classical imports.** One complete real prime fraction becomes uniform against the growing 5/37/73 measurements. | On each sufficiently large natural shell pick a prime between five and six times the shell start. Its first four-pole birth covers the entire shell. Choosing the prime's residue classes keeps its multiplicative order large under every required address stride. Completing the clipped rotations gives an explicit decay estimate even for weights assigned after observing the cells. [Prime fibers](PRIME_FIBERS.md) |
| **Proved reduction.** There is an exact two-term information criterion for base-16 normality. | At resolution $16^L$, condition on the known plateau, clock address and low mantissas. The prime provides asymptotically full input entropy. The entropy deficit of the real word is the information shared by the prime and the remainder minus the information recovered in their sum, to within the prime deficit and two bits for the raw and completion carries. The required signed information bound on the genuine remainder is open. [Entropy balance](ENTROPY_BALANCE.md) |
| **Proved reduction and finite readout.** A single two-view word-collision rate is equivalent to real normality. | Count equal words beginning and ending in the interior digit set $3,\ldots,11$ on the original stream and on its translate by $7/15$. The translates commute with the radix successor and their windows jointly cover the circle. Nine digits are minimal in this same-gate protocol, and the optimal contiguous gate permits exactly the two shifts $7/15,8/15$. A common terminal BBP cutoff leaves at most two candidate pairs of complete digit histories. The measurement error has an explicit bound, while the asymptotic revisit rate remains open. [Marked collision theorem, MC-04/05](MARKED_COLLISIONS.md) |
| **Proved from the parent carry and conductor results.** A sparse family of growing Fourier frequencies has a power-saving root mean square on the actual full rational return. | Three primary readouts combine into one common integer frequency per shell. Orthogonality gives a bound on the number of exceptional modes. The fixed-frequency mode required for normality can be exceptional at every shell. [Selected real frequencies](REAL_FREQUENCIES.md) |
| **Proved on the same BBP source.** Identical raw observations can coexist with markedly different completed responses. | Two frequencies in the very same denominator residue class give exactly identical raw characters point by point. Choosing their lifts using certified real endpoint information makes one completed response nearly constant and the other cancel. This also records the exponential frequency-height cost and the dependence of the construction on the intended response. [Frequency lifts](FREQUENCY_LIFTS.md) |

## Ingredients and scope

The direct parent is [#718](https://github.com/femboy2112/SUCC/pull/718) at `f92f37bbf1623eb07b7a8309e9d749e5bda18809`. Its history includes #717, #716 and #715. The table records which earlier results enter a proof or define a surviving alternative.

| Earlier SUCC work | Use in this packet |
| --- | --- |
| [Principia Book I](../../../docs/principia_observatoris/01_source_observer.md), [Book III](../../../docs/principia_observatoris/03_knowledge_proof.md), [driven pinbed](../../2026-11-07/driven_pinbed_observability/PROTOCOL_AND_TRUTH.md), [TLICA CL-01](../../2026-10-13/TLICA_GENIE_SELF_ANCHOR_GAUGE.md) | Causal transcripts, possible and necessary predecessors, decoder existence, and what changes when the observation dictionary is uncertain. The law adds an explicit accounting of missing and overlapping explanations and applies the existing [MCD-04–06](../../../docs/CLAIM_SUPPLEMENT_META_CHOICE_DESCENT.md) empty-fiber and signed-graph results to explanatory labels. |
| [Real return seam](../../2026-11-06/adelic_return_bridge/THEOREMS.md), [carrier-relative entropy](../../2026-11-01/carrier_relative_entropy/PROOFS.md), [real signed rungs](../../../docs/PI_NORMALITY_FRONTIER.md) | Positive tail enclosure, exact comparison with the completed real orbit, full-word entropy, and the R0/R1 distinction. These fix the units and the quantifiers for the new gates. |
| [Learning Yoneda prime epochs](../../2026-11-07/learning_yoneda/arithmetic/PRIME_EPOCH_THEOREM.md), [signed chronology](../../2026-11-08/signed_covariance_round2/chronology/THEOREMS.md) | Birth of a full-size primary phase, classical subgroup cancellation, and conditional covariance. Here the prime selector also avoids resonance with the growing local time strides. |
| [#709 conductor](../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md), [#713 prime clocks](../../2026-12-06/interferentia_nine_clock/UNITS.md), [#714 spectral anchor](../../2026-12-06/interferentia_tack_anchor/README.md) | The true exponential denominator cost, bounded local depth losses, and which exact history the radial observable pins. An anchor alone leaves a common arithmetic component. |
| [#716 protected rivals](../../2026-12-06/interferentia_additive_tacks/PROTECTED_RIVALS.md), [#717 two binary depths](../../2026-12-06/interferentia_decimal_place/BINARY_PREFIX.md), [#718 joint rotation](../../2026-12-06/interferentia_mantissa_cocycle/ROTATION.md) | Controls for changed forcing, exact time recovery, and selected clipped progressions with explicit precision costs. The new prime, digit and Fourier results all sample the genuine clocks. |
| [HARMONICA arrivals](../../2026-12-06/interferentia_harmonica/README.md), [moving path budget](../../2026-12-06/interferentia_moving_path/README.md) | Other sufficient routes measure heavy cross-block arrivals or transport between equivalent paths. The marked pair statistic counts repeated real digit words and has its own window, diagonal and tail bounds. |

The exact negation of normality is the existence of a non-Haar subsequential empirical limit. This includes atomless, full-support laws and failure of the empirical laws to converge. The protected-rival examples change the source. The two-view omission controls change the endpoint. The frequency-lift obstruction changes only the measurement frequency. Each control tests precisely its stated inference.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. No third-party packages are required. Each program prints JSON. The two larger prime shells can be repeated with the last command.

~~~sh
python inferential_dichotomies_probe.py
python prime_fibers.py
python marked_collision_probe.py
python marked_holdout.py
python real_frequency_probe.py
python frequency_lift_probe.py
python prime_fibers.py --holdouts
~~~

[Logic receipt](inferential_dichotomies_receipt.json) · [Prime and entropy receipt](prime_fibers_receipt.json) · [Larger prime shells](prime_fibers_holdouts.json) · [Marked words](marked_collision_receipt.json) · [65,543-digit BBP/Machin readout](marked_holdout_receipt.json) · [Whole-return frequencies](real_frequency_receipt.json) · [Completed frequency lifts](frequency_lift_receipt.json)

The finite logic search compares every decision rule on the tested carriers. All phase and word probes use the signed taps. Character-energy intervals in the prime receipt are outward bounds; entropy figures there are floating displays of integer count tables. The marked-word receipt also uses an independently enclosed Machin series. A return paired with itself contributes to finite collision and energy statistics. The receipts retain that contribution so it can be subtracted before interpreting the physical effects.
