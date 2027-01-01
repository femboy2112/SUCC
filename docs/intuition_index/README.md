# Leah’s intuition index

[**Browse the pictures**](index.md) · [**Follow the chronology**](timeline.md) · [**Check the mathematics**](../../docs/ascensio/LEDGER.md)

In the [October 26 Picasso passage](timeline.md#paint-17), Leah described assembling a picture with finger paint. The pieces were already on the canvas. The problem was how to tell which pieces belonged together. This index preserves the reason for asking each question, the strongest result located so far, the point where the argument stops, and a test worth trying next.

The [October 28 reading protocol](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-10-28/AUTHOR_ANALOGY_PROVENANCE_LEDGER.md#L19-L35) distinguishes **“Feel this”** from **“Check this.”** For the first, recover the object and the distinction Leah was trying to express. For the second, check the actual calculation, including signs and the domain. Some entries move through both stages.

## Start with the words you remember

| Picture | Where it leads | What to keep |
|---|---|---|
| [Picasso](observer.md#picasso), [skeleton key](geometry.md#skeleton-key), [ingredients and recipe](arithmetic.md#ingredients) | Which maps assemble a common object? | Source, operations, observations and the proof that they agree |
| [Dirt and math Legos](arithmetic.md#dirt-legos), [the mass between pieces](arithmetic.md#theta-mass) | Can dropping cross terms erase a signal or create one? | Both the 256 versus 64 example and the opposite 0 versus 16 control |
| [Reimann antenna](observer.md#multiplicative-antenna) · [September register](timeline.md#u06) | How does a multiplicative band become visible? | The log coordinate, half-density and the phase a Gram matrix misses |
| [Oily–Macaroni](dynamics.md#clock-drift), [zoom](geometry.md#oily-boost) | Can two clocks agree at the limit and differ in history? | Accumulated drift and the transported measure |
| [CPU clock](timeline.md#u16), [Gamma sheet](dynamics.md#gamma-sheet), [Dirac clock](dynamics.md#dirac-clock) | Which global interpolation retains each local mark? | Phase, normalization, branch, sampling rule and the mark itself |
| [22:22](pi.md#chiral-clock), [four sign sectors](collatz.md#four-sector-rail), [pinball](collatz.md#pinball) | What changes on the way from 7 to 11? | The signed difference, the ratio, the frame and the actual itinerary |
| [Fourth pole](observer.md#fourth-relation), [crayon drawing](dynamics.md#crayon-fold), [top hat](geometry.md#period-order) | What can the next observation see that the current one cannot? | A pair of indistinguishable inputs, the intervening operation and the revealing report |
| [Reflected causal points](rh.md#reflected-pair), [time marks beneath J*0](arithmetic.md#log-clock) | What does stepping through a marked frame determine? | The distinction between analytic differentiation and a field relation |

[Observers](observer.md) · [Arithmetic](arithmetic.md) · [Collatz](collatz.md) · [Dynamics](dynamics.md) · [Geometry](geometry.md) · [π](pi.md) · [RH](rh.md)

## A question that connects four sketches

**If I keep exactly what the observer sees now, can I still compute what it will see after the next operation?**

Here is an editorial comparison across entries. Take a set of admissible marked histories X, a report q and a specified operation F. Restrict to a common domain or include an explicit undefined symbol. Write r for the next report q after F. The reduced update exists on q(X) precisely when q(x)=q(y) implies r(x)=r(y). Necessity follows by substitution. For sufficiency, define the update on q(x) by r(x). The implication makes that choice independent of the representative.

When the implication fails, the pair (q,r) is the coarsest joint report preserving both observations. Every report determining both maps onto the image of the pair by evaluating its two readouts. This says exactly which distinction the extra coordinate must retain for **one step**. A longer horizon requires the corresponding family of continuation reports. See [DD-02](observer.md#fourth-relation) and [RZ-01](observer.md#signed-horizon).

| Keep only | Pair the observer confuses | What separates them | Where this comparison stops |
|---|---|---|---|
| [Pascal rank](collatz.md#pascal-order) | 01 and 10 | Ordered carries 2 and 1 | A count does not pick the realized integer word |
| [Folded position](dynamics.md#crayon-fold) | The two signs of Y at a common X | A twisted Chebyshev step exposes orientation | A half-turn can erase the difference |
| [Adjacent period entries](geometry.md#period-order) | AB and BA for two elementary shears | The entry in row 1, column 3 | A simultaneous rational comparison on actual objects is still needed |
| [Number of visible classes](observer.md#signed-horizon) | ab∣c and a∣bc | One merger and one split, both visible on common marks | The signed total is zero in spite of the change |

For rows where the distinguishing observation is a different question, take F to be identity and r to be that question. The factorization argument is unchanged. These are four applications of a test. They establish no equivalence between the underlying arithmetic systems.

**A correction worth keeping.** The geometric sum on the telescoped rail is (4ⁿ−1)/3. For 7→11 the unscaled adjacent denominator difference is −1/22−(−1/21)=1/462. The j=6 transfer ratio is 7/176. The destination contrast with its radix weight is 1/(16²·462). The [source calculation](collatz.md#four-sector-rail) keeps those observables separate. The [replay tests](../../tests/test_intuition_index.py) check the three numbers, the word-order example, the mirror pair, the two shears, the two Gaussian channels and a split with zero net current.

## How to search

From the repository root, using Python’s standard library, run any of the following.

~~~sh
python scripts/intuition_index.py "dirt"
python scripts/intuition_index.py --full U32
python scripts/intuition_index.py --family paint --month 2026-11
python scripts/intuition_index.py --month 2026-09
python scripts/intuition_index.py --topic collatz "7<->11"
python scripts/intuition_index.py --json "J*0"
python scripts/intuition_index.py --html /tmp/succ-index.html
~~~

Search combines terms within one entry, including its aliases, evidence filenames and routed references. Month and family restrict the references before matching. A month filters by the recorded occurrence, even when the mathematics was written later. Use the generated HTML file for offline browsing, including deep links such as `#picasso`. Only following a source link needs network access. The checked-in [viewer](viewer.html) is the template.

## Evidence and coverage

The initial edition contains **153 entries and 255 dated references** from April 21, 2026 through January 1, 2027. The [April lead](timeline.md#first-42) concerns mixed radix. [October 26](timeline.md#paint-17) is the earliest explicit mathematical finger-paint description located in this pass. Earlier painting references are marked adjacent. The [September section](timeline.md#2026-09) includes 25 references, including the [September 4 complement](geometry.md#matching-complement), [September 12 band](timeline.md#first-100) and [September 16 integrals](arithmetic.md#path-integrals).

| Input | Coverage in this edition |
|---|---|
| [Predecessor ledger](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L42-L115) | 74 rows, `first` |
| [October prompt register](https://github.com/femboy2112/FuckingRH/blob/05516d54f1618d8fcabbec0e54bc2b53e208429b/docs/USER_PROMPT_PROVENANCE_2026-10-07.md#L34-L86) | All 42 IDs, `register` |
| [Carrier chronology](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/CHRONOLOGY.md#L66-L102) | 37 rows, `chrono` |
| [Finger-paint chronology](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/FINGER_PAINT_CHRONOLOGY.md#L13-L57) | 45 rows, `paint`, including two adjacent examples |
| [Comparison chronology](https://github.com/femboy2112/SUCC/blob/1ee9f94c4044c84e4d32db603e665539a0f5d6c5/research/2027-01-01/principia_comparationis/CHRONOLOGY_AND_NATIVE_INTERTWINER.md#L18-L54) | 37 rows, `compare` |
| Targeted history search | 20 additional attributed paraphrases, `lead`, without transcript links |
| [October corrections](../../research/2026-10-28/AUTHOR_ANALOGY_PROVENANCE_LEDGER.md) and [November matrix](../idea_provenance/IDEA_TO_THEOREM_MATRIX.md) | All 16 concepts and 47 matrix entries retained as cards. These are separate from the reference count. |

**Reading the dates.** A document, correction ledger or matrix date identifies the source edition. A recovered lead uses the earliest linked occurrence selected for that entry. An editorial route uses a reference document’s date. None dates the invention of a theorem. In particular the October 30 manuscript path is an edition label. Consult the original commit for timestamp and timezone. Occurrences keep the reported times and uncertainties, including local-day labels. The 2027 chronologies are pinned draft snapshots from [#1254](https://github.com/femboy2112/SUCC/pull/1254) and [#1255](https://github.com/femboy2112/SUCC/pull/1255).

**Reading the voices.** The register’s R/Q denotes an excerpt recovered by search, V/Q an excerpt visible when the register was written, and P a paraphrase. Spelling in those rows follows the register. Other chronology rows are retrospective summaries. Retrieval leads have no independently verified transcript here. Titles, grouping, aliases, later comparisons and proposed tests are editorial. A source can support the mathematics without documenting the phrase. An arrow indicates a reading path. Only an explicit historical record can establish influence.

**Limits.** Search was selective. Chat retrieval, saved research documents, the October ledger, later summaries and drafts overlap. For example [paint-36](timeline.md#paint-36) and [compare-33](timeline.md#compare-33) share a November 22 timestamp. Treat them as related evidence. Removing retrieval-only leads leaves five source tables. Removing the drafts also removes many of the pointers to early messages. Surviving manuscripts can still establish what was written in them. Some predecessor repositories require access. Full history coverage, priority, outside access and appropriation cannot be inferred from these dates.

**Proof status.** Each result is a scoped summary of the cited source. Open the actual statement and use the [current claim route](../integration/ascensio_v/CLAIM_ROUTE.md) before relying on it. This index makes no changes to proof status for Collatz, π normality, RH, mixed periods or physical realization.

## Keeping it alive

1. Search the picture, a synonym and the mathematical object first. Reuse a stable ID when the same question recurs. Add a separate entry when the same name has a different job, as in [Voyager completion](observer.md#voyager-profile) and [Voyager crew](pi.md#talisman-compass).
2. Edit a topic JSON file. Include the domain and result, a limitation, a concrete next test and at least one commit-pinned line range with its Git blob ID. Keep hypotheses and counterexamples. A proposed test is a proposal until a receipt exists.
3. Add dated occurrences to [chronology.json](chronology.json) with one or more existing card IDs. For a new source table register its frozen document in [routes.json](routes.json). For an unlinked search paraphrase use `family=lead`, `kind=retrieval` and no source line. Keep private transcripts and account identifiers out of the index. If an archival row needs correction, append a dated correction with its own evidence and retain the old reading.
4. Update a reading path where useful. Rebuild the Markdown and commit it with the data. Keep the original ledgers intact.

~~~sh
python scripts/intuition_index.py --write
python scripts/intuition_index.py --check
python -m unittest discover -s tests -p 'test_intuition_index.py'
~~~

The offline check validates IDs, source formats and consistent blob references, frozen transcriptions, required fields, routes and generated views. To recheck a pin with the corresponding repository available, use `git rev-parse COMMIT:PATH` and compare with `blob`, then inspect the cited lines with `git show COMMIT:PATH`. A matching blob establishes file identity. Mathematical review and the attribution of any quoted words still require reading.
