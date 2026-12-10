# A common rational ruler for the moving tube, and the authentic hits

Use the ordered far pairs and normalization B² of XXVII-SP2. Write W=1+floor(log₂B), h=l−n>0, and set

    y_n = { k_n/H_n + r(n+1)/15 },     e_B=1/(B²W).

The SP2 tube predicate is exactly ‖y_l−y_n‖≤(h/B)e_B. It uses one real circle point per clock, computable from the selected chronological numerator and the next rational injection.

**Removing the lag-dependent radius.** On any fixed subset of the ordered pairs within the shell, counting instead with the common radius e_B overcounts by at most O(B²/log B), uniformly in the initial seed. Hence vanishing normalized tube occupation is equivalent to vanishing normalized common-radius collisions on this rational record. The latter can be counted on the full shell by one circular sort and a sliding interval, in O(B log B) comparisons; omitting the PS near pairs changes the normalized count by o(1). This equivalence concerns the shrinking tracking region. The signed fixed-width tent has a separate shoulder.

Proof. The true completed gap differs on the circle from y_l−y_n by at most h/(10B⁴)+1/H_B, from SP2. For all sufficiently late B this is at most half the smaller tested radius (h/B)e_B. A discrepancy between the two predicates is therefore a completed gap in the annulus with radii (h/2B)e_B and 2e_B. At a fixed lag the completed gap follows the exact map z↦16z mod 1. From the first annulus hit in any time interval of length P+1, P=floor(log₁₆(1/(4e_B))), its distance grows by 16 at every following tick up to the end of that interval, with no wrap before 1/2. The number of annulus hits there is ≤1+floor(log₁₆(4B/h)). Use at most ceil((B−h)/(P+1)) intervals; summing over h costs O(B²/log B) because Σ_{h<B}(1+log(B/h))=O(B), by an integral comparison. Double to count both orientations. Restricting the mask only decreases this nonnegative excess.

**Counting distinct clock pairs across shell starts.** For any given n<l, any eligible shell starts between floor(l/2)+1 and n inclusive. The number of prime-birth blocks between the two clocks equals the number d of primes of the form 2t−1 with n<t≤l. The far condition is B<d⁵. Finally B³(1+floor(log₂B)) is increasing. Thus every selected pair has a single, possibly empty, interval of eligible shell starts. Counting each shell appearance as a fresh occurrence can grossly overstate the amount of distinct tracking in a finite census.

### Complete finite census

We scanned every integer B from 64 through 65,535. The observer is the prescribed prime-birth far mask and the inclusive narrow SP2 tube, with the earlier clock taken first. There were four distinct unordered pairs.

| Earlier clock | Later clock | Inclusive starts of all shells reporting this pair |
| ---: | ---: | ---: |
| 451 | 597 | 299–312 |
| 810 | 1119 | 560–810 |
| 1669 | 2739 | 1370–1669 |
| 1675 | 2527 | 1264–1675 |

In total 677 distinct shell starts reported at least one hit, giving 977 pair–shell appearances. At most two different pairs appeared in any one shell in this range. This establishes occurrence on the genuine selected numerator, including even and odd lags. It does not decide infinite recurrence or positive asymptotic density. The addresses were discovered in an exploratory completed-phase scan and verified independently against the exact selected numerator.

**How the scan certifies completeness.** On an octave of starts K≤B<2K all relevant clocks lie in [K,4K). SP2 implies every hit has completed distance at most 1/(K²(1+floor(log₂ K)))+1/(10K³)+1/H_64. The scanning program obtains the completed points on a 96-bit grid. It sums the original four BBP lanes as signed integer floors at scale 16^N, with forty guard rows beyond the last clock. Signed rounding costs ≤8N and the omitted tail <9 in the scaled integer. After extracting the needed digits each circular error is <2 grid units. The program sorts all clocks in the octave and enumerates every pair within the inflated radius, including pairs crossing the origin; it needs no distribution or pseudorandomness assumption. In the complete range the coarse filter left twelve distinct admissible candidates.

For each candidate the signed displacement in the tube test is the completed displacement plus T_n−T_l−g and a_n−a_l. Twenty-four rational tail rows at each end give an absolute enclosure, with omitted weight ≤2/(15·16²⁴) in this range. Rounding the two cofactor remainders costs ≤1/H_64. Both bounds on the last eligible shell start agreed for every candidate. All actual hits are additionally verified by forward rational arithmetic with the odd history H_i and the literal numerator [k_l−(H_l/H_n)k_n] mod H_l. A direct enumeration on smaller shells, including hits, checks the radius, orientation, mask and endpoint conventions. The number of comparisons in the coarse scan is O(N log N + total close pairs), excluding the cost of source arithmetic. A concentrated source could make the latter pair count quadratic.

[Certified census](all_shell_tracking.py) · [Receipt](all_shell_tracking_receipt.json) · [Direct control](census_control.py) · [Quantitative link to signed occupation](SIGNED_OCCUPATION.md)

### Recovering all four hits through the mixed-place test

Take each pair's authentic winding difference and cofactor remainders on the chronological path. Compute its odd coset from the intervening carry translations. Independently compute the one-tick moving center on the future injection tape using an auxiliary register started at zero, then apply the mixed-lag parity theorem. Stop at the first order where the odd and binary moduli together cover the entire history grid. The two residue labels identify the full selected numerator.

| Clocks | One-tick order | Winding bits supplied | Top residual bit | Selected numerator bits |
| --- | ---: | ---: | ---: | ---: |
| 451, 597 | 632 | 1,261 | 1 | 1,691 |
| 810, 1119 | 1,159 | 2,317 | 1 | 3,199 |
| 1669, 2739 | 2,367 | 4,734 | 0 | 7,852 |
| 1675, 2527 | 2,367 | 4,735 | 0 | 7,291 |

All four reconstructions agreed exactly with direct forward selection, including both predicted parity cancellations. The raw-source finite-difference control verified 336 exact valuations and 112 parity cancellations. At the three even-lag addresses a separate two-tick center recovered the identical numerators at orders 421, 1579 and 1578 respectively. Reversing the moving center or changing the winding by one altered the recovered binary label on all seven decodings. The winding was read from the actual history. Predicting the selected numerator without supplying that history remains open. [Mixed-place proof and parity theorem](SELECTED_NUMERATOR.md) · [Independent center computation](hit_certificates.py) · [Integer commitments](hit_certificates_receipt.json)

The direct enumeration evaluated 5,552,965 unordered far pairs across fourteen starts. At B=1370 the two tracked pairs together contributed between 31 and 32 millionths to the ordered normalized signed sum, while the remaining pairs contributed between −3918 and −3917 millionths. The total lay between −3886 and −3885 millionths. Each interval comes from an exact integer tent sum, with each lower bound rounded down separately. A finite shell with two hits can therefore have negative total signed occupation. The asymptotic lower bound concerns a positive *proportion* of all pairs along a subsequence. [Signed sums and direct controls](census_control_receipt.json)
