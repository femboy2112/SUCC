# Collatz, rails and carry

[Guide](README.md) · [All pictures](index.md) · [Timeline](timeline.md)

- [A small processor with a carry register](collatz.md#processor-comb)
- [Collatz as a mixed-radix signal](collatz.md#mixed-radix-signal)
- [Collatz convolution and the visible initial term](collatz.md#collatz-convolution)
- [Does a Gram matrix remember the walk?](collatz.md#gram-vs-motion)
- [Four sign sectors on telescoped rails](collatz.md#four-sector-rail)
- [Pascal remembers which bit arrived first](collatz.md#pascal-order)
- [Pinball and upside-down Plinko](collatz.md#pinball)
- [The 4x+1 staircase](collatz.md#radix-staircase)
- [Where did the ternary clock go?](collatz.md#ternary-clock)
- [Which normal form did the comb reach?](collatz.md#puadc-progress)

## processor-comb

**A small processor with a carry register**

2026-07-21 · document

Ask how far a short control alphabet can explain the arithmetic of a full trajectory.

**What survived**  
One polynomial of the valuation word yields the binary signal at (1,2) and the terminated carry at (3,2).

**Limit**  
Finite control syntax leaves an unbounded integer register. A shared representation alone cannot establish termination.

**Try next**  
Hold control labels fixed and vary the register. Check which claimed transitions need the omitted data.

[Processor and path polynomial](https://github.com/femboy2112/collatz/blob/920d152de959d8cd8c5e6bcc4828d6bee2d9a5e0/research/abh_macro_tree/POINTED_COLLATZ_COMB_SYNTHESIS.md#L259-L313)

Dated references · [2026-07-21 · first-55](timeline.md#first-55) · [2026-07-21 · first-56](timeline.md#first-56) · [2026-07-21 · first-57](timeline.md#first-57) · [2026-10-06 · U16](timeline.md#u16)

Compare · [Collatz as a mixed-radix signal](collatz.md#mixed-radix-signal)

## mixed-radix-signal

**Collatz as a mixed-radix signal**

2026-04-21 · recovered lead

Read multiplication by three and binary rescaling as a signal. Which part would a floating-point display conceal?

**What survived**  
The June calculation separates 3x into (2x XOR x) + 2(2x AND x). The second term detects adjacent occupied bits. The subsequent +1 and division depth still matter.

**Limit**  
The carryless operator 1+t is invertible modulo tⁿ for every n, yet lacks a polynomial inverse. A finite window cannot certify descent.

**Try next**  
Compare x=3 and x=5 with and without the carry term, then recompute the valuation of 3x+1.

[Recovered chronology](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L42-L43) · [Recovered chronology · continuation](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L51-L51) · [Recovered chronology · continuation](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L56-L56) · [Arithmetic of the truncated view](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L144-L151) · [June carry calculation](https://github.com/femboy2112/collatz/blob/c18edaa7358ab1444591c2a955a300f1f0935949/audit/invlimit/gapid_carry_decomposition.md#L9-L19)

Dated references · [2026-04-21 · first-42](timeline.md#first-42) · [2026-04-22 · first-43](timeline.md#first-43) · [2026-07-07 · chrono-66](timeline.md#chrono-66) · [2026-07-13 · first-51](timeline.md#first-51) · [2026-07-20 · chrono-67](timeline.md#chrono-67) · [2026-07-21 · first-56](timeline.md#first-56)

Compare · [The 4x+1 staircase](collatz.md#radix-staircase) · [A small processor with a carry register](collatz.md#processor-comb)

## collatz-convolution

**Collatz convolution and the visible initial term**

2026-10-28 · correction ledger

Convolve powers of three with cumulative powers of two. Leah’s indexing uses n+1 odd steps and leaves the initial contribution 3ⁿ visible.

**What survived**  
The reindexed trajectory identity gives 7→11→17→13→5→1 with total exponent 11. The ledger retracts an initial indexing objection.

**Limit**  
The valuation increments are forced. The extra inequality m &gt; Σf(k) fails here because 11 &lt; 1+2+4+7.

**Try next**  
Replay each claimed trajectory against every actual valuation, then test whether its proof forces a descent on arbitrary starting values.

[Author ledger, Concept 02](https://github.com/femboy2112/SUCC/blob/f515096f499e11ee59fad5ea7c6b011ba4012bb2/research/2026-10-28/AUTHOR_ANALOGY_PROVENANCE_LEDGER.md#L126-L170) · [Collatz source-height obligation](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/docs/ascensio/LEDGER.md#L13-L16)

Dated references · [2026-10-26 · paint-20](timeline.md#paint-20)

## gram-vs-motion

**Does a Gram matrix remember the walk?**

2026-04-24 · recovered lead

Keep the residue order and represent the zero residue by a full period in the exponent. Distinguish a transfer K from B=KKᵀ.

**What survived**  
The June audit reconstructs the exact finite slices. After accounting for the scalar normalization, Gram eigenvalues measure squared singular values. A separate transfer calculation exposes transient states.

**Limit**  
The Gram spectrum alone cannot recover the eigenvalues of a general nonnormal transfer. The June reconstruction does not date the original witness bytes to April.

**Try next**  
Compute both characteristic polynomials at the first finite level. Replace the full-period exponent by zero and check which coefficients change.

[Recovered chronology](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L44-L47) · [Evidence dates and exact rings](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L121-L126) · [Residue and lift convention](https://github.com/femboy2112/collatz/blob/79d844683557718f9e5951cb66b863c6b52acee9/audit/M1_TOOLKIT_REPORT.md#L8-L18) · [Finite Gram and raw transfer comparison](https://github.com/femboy2112/collatz/blob/4f30429efd57871e3335cc60cdd29a035ff1caa8/audit/invlimit/gapid_transfer_operator_assembly.md#L9-L13)

Dated references · [2026-04-24 · first-44](timeline.md#first-44) · [2026-04-27 · first-45](timeline.md#first-45) · [2026-04-28 · first-46](timeline.md#first-46) · [2026-05-14 · first-47](timeline.md#first-47)

## four-sector-rail

**Four sign sectors on telescoped rails**

2026-12-30 · document

Use the two signs to label four ways to read a telescoped path. Keep the corrected geometric numerator 4ⁿ − 1 and the frame changes.

**What survived**  
The ratio of marked BBP weights for 7 → 11 in the j=6 chart is 7/176. Four Walsh blocks resolve the signed transfer while preserving carry.

**Limit**  
The frame scales specify a model. Finite similarity does not establish a spectral gap.

**Try next**  
Expand two matched paths into primitive ticks and compare the endpoint, elapsed ticks and accumulated carry with their telescoped records.

[Author sectors and correction](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-30/principia_matricis_chiralis_ferroviariae/PROVENANCE.md#L3-L5) · [Signed transfer and frame changes](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-30/principia_matricis_chiralis_ferroviariae/README.md#L128-L198)

Dated references · [2026-12-31 · lead-15](timeline.md#lead-15)

Compare · [22:22, four poles and the step from 7 to 11](pi.md#chiral-clock) · [Pinball and upside-down Plinko](collatz.md#pinball)

Search terms · 7↔11 · 7&lt;-&gt;11 · 4^n · 8x+1 · chiral weights · telescoped rails · four-sector transfer matrix

## pascal-order

**Pascal remembers which bit arrived first**

2026-12-26 · editorial route

Can the composition count keep both clocks and the order of moves?

**What survived**  
For marks (m,i,c) followed by (n,j,d), the carry is 3^j c + 2^m d. Words 01 and 10 have equal length and rank but carries 2 and 1. The ordered Gamma kernel composes by addition of its parameters in the formal length grading.

**Limit**  
Summing a Pascal row loses this split. An algebra allowing every word cannot select the itinerary of a fixed integer by itself.

**Try next**  
Move the cut through a fixed word. Verify the same full mark at every cut and make sure swapping the two letters changes the carry.

[PCP-01](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-26/principia_convolutionis_pascalianae/README.md#L11-L41) · [PCP-03](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-26/principia_convolutionis_pascalianae/README.md#L90-L110)

Dated references · [2026-07-26 · first-65](timeline.md#first-65) · [2026-10-06 · U10](timeline.md#u10) · [2026-12-30 · chrono-96](timeline.md#chrono-96)

Compare · [Where did the ternary clock go?](collatz.md#ternary-clock) · [22:22, four poles and the step from 7 to 11](pi.md#chiral-clock) · [Switch sheets without losing the integer](geometry.md#signed-sheets)

Search terms · FUCC is Pascal · binomial · Vandermonde · ordered Gamma · carry convolution

## pinball

**Pinball and upside-down Plinko**

2026-12-31 · editorial route

Which bumper forces discharge after a homogeneous run?

**What survived**  
For a positive odd x other than the root, v₂(3x+1) splits x into 3 mod 4, 1 mod 8 and 5 mod 8. The first two runs evolve on x+1 and x−1. The third discards at least three bits.

**Limit**  
The discharge return map is partial. Drawing a bottom cannot supply a stopping theorem.

**Try next**  
Look for a fixed positive origin whose itinerary evades a proposed discharge bound. Keep every valuation and return time.

[MC-01 regions](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-31/principia_machinae_causalis/README.md#L5-L54) · [MC-05 partial return](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/research/2026-12-31/principia_machinae_causalis/README.md#L255-L278)

Dated references · [2026-12-31 · lead-16](timeline.md#lead-16) · [2026-12-31 · lead-17](timeline.md#lead-17)

Compare · [Four sign sectors on telescoped rails](collatz.md#four-sector-rail) · [How many points to draw it, how many to tell it apart?](observer.md#fourth-relation)

Search terms · bumpers · energized rails · Plinko

## radix-staircase

**The 4x+1 staircase**

2026-06-19 · document

Track the repeated binary suffix 01 through a whole family of odd integers.

**What survived**  
Appending 01 leaves the accelerated odd successor unchanged and raises the binary valuation by two. The tree depth records the discarded coordinate.

**Limit**  
A common next odd value gives no uniform bound on termination.

**Try next**  
Compare the finite transfer with and without its depth index and identify which returns survive.

[Syracuse fibres and depth](https://github.com/femboy2112/collatz/blob/c18edaa7358ab1444591c2a955a300f1f0935949/audit/invlimit/gapid_radix_syracuse_dynamics.md#L7-L19) · [Transfer before and after collapse](https://github.com/femboy2112/collatz/blob/c18edaa7358ab1444591c2a955a300f1f0935949/audit/invlimit/gapid_radix_tree_transfer.md#L9-L16)

Dated references · [2026-06-18 · first-50](timeline.md#first-50) · [2026-07-21 · first-58](timeline.md#first-58) · [2026-12-26 · lead-9](timeline.md#lead-9) · [2026-12-27 · lead-11](timeline.md#lead-11)

Compare · [Collatz as a mixed-radix signal](collatz.md#mixed-radix-signal) · [Where did the ternary clock go?](collatz.md#ternary-clock)

Search terms · 4n+1 · 4x+1 · 01 · 1→21→1

## ternary-clock

**Where did the ternary clock go?**

2026-07-18 · document

Check whether the binary and ternary clocks are still visible after normalization.

**What survived**  
Every term in the original Gram matrix has the same ternary factor Y⁻². Dividing it out leaves the shape blind to that continuous clock.

**Limit**  
The variable-length refinement still requires an unbounded arithmetic state for the proposed global test.

**Try next**  
Compare words of equal binary depth and distinct lengths before and after normalization.

[Two-clock research question](https://github.com/femboy2112/collatz/blob/98cf7cf02853106f3b086680a37ff317abf88e1d/research/renewal_v4/TWO_CLOCK_ORIENTATION.md#L3-L14) · [Exact erasure mechanism](https://github.com/femboy2112/collatz/blob/98cf7cf02853106f3b086680a37ff317abf88e1d/research/renewal_v4/TWO_CLOCK_ORIENTATION.md#L20-L47)

Dated references · [2026-07-18 · first-52](timeline.md#first-52) · [2026-07-18 · first-53](timeline.md#first-53) · [2026-07-18 · first-54](timeline.md#first-54) · [2026-12-27 · lead-10](timeline.md#lead-10)

Compare · [The 4x+1 staircase](collatz.md#radix-staircase) · [Pascal remembers which bit arrived first](collatz.md#pascal-order)

Search terms · ping pong · bits and trits · 2-adic · 3-adic

## puadc-progress

**Which normal form did the comb reach?**

2026-07-22 · recovered lead

Use the primitive unit-pointed affine-dyadic comb to separate local simplification of a trajectory certificate from actual arrival at the root.

**What survived**  
Each ordered H rewrite strictly lowers a positive label. Its endpoint is the least H in its forward component. Ruling out all other components would give the desired global conclusion.

**Limit**  
The standard evaluator still needs a proof that the least surviving candidate escapes every fixed height bound.

**Try next**  
Fix a height bound, test all candidates below it at increasing depths, and identify what would make exclusion uniform in the bound.

[Recovered chronology](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L59-L60) · [Recovered chronology · continuation](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L66-L66) · [Word, clock and root distinction](https://github.com/femboy2112/SUCC/blob/02e918358ad858b82979c1c4dfcae6a2dedbfc04/research/2027-01-01/principia_nexus_periodorum/PREDECESSOR_CHRONOLOGY.md#L168-L180) · [Evaluator progress theorem and open estimate](https://github.com/femboy2112/collatz/blob/b9fece0bac33616cf849ca25e92455395929008b/research/abh_macro_tree/PUADC_EVALUATOR_PROGRESS.md#L15-L37)

Dated references · [2026-07-22 · first-59](timeline.md#first-59) · [2026-07-22 · first-60](timeline.md#first-60) · [2026-07-25 · compare-19](timeline.md#compare-19) · [2026-07-29 · first-66](timeline.md#first-66)
