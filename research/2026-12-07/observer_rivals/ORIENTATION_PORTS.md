# The 37, 43 and 73 harmonics each resolve the hidden orientation

Consider the [fifteen-cell observer](FIFTEEN_CELL_RIVALS.md) on the completed phase yₙ. Retain j=floor(15yₙ) and j′=floor(15yₙ₊₁), and put s=15yₙ−j. Its increment j′−j modulo 15 reads the local radix digit d=floor(16s) modulo 15. When the cell stays the same, d is either 0 or 15. All later 15-cell readings can miss this distinction. Here a second orientation at the **same clock** resolves it, even if the primary observer sees the ambiguity only once the next cell arrives.

For an integer h≥1 define jₕ=floor(15{hyₙ}). The observable residue

    jₕ−h j ≡ floor(h s) mod 15

can be computed solely from the primary and harmonic labels. Put m=ceil(h/16). At a stay the possible labels for d=0 are the residues of 0,…,m−1. For d=15 they are the residues of h−m,…,h−1. Both ranges are sharp by varying s on its two half-open intervals. The local read separates every ambiguity exactly when these residue sets are disjoint, equivalently 2m≤1+((h−1) mod 15). If they overlap, two phases yield the same j,j′ and jₕ while requiring different digits. This classification is about those three local inputs.

| h | d=0 | d=15 | Minimum gap in the continuous residue h s modulo 15 |
| --- | --- | --- | --- |
| 37 | 0,1,2 | 4,5,6 | 19/8 |
| 43 | 0,1,2 | 10,11,12 | 2 |
| 73 | 0,1,2,3,4 | 8,9,10,11,12 | 2 |

For the last column the two closed arcs are the images of [0,h/16] and [15h/16,h] on a circle of circumference 15. For 37 they are [0,37/16] and [75/16,7]. For 43 they are [0,43/16] and [165/16,13]. For 73 they are [0,73/16] and [135/16,13]. Taking the shorter intervening gap proves the constants. The smallest harmonic h=2 also works on the hard labels. In contrast h=16 produces precisely the next primary label and adds no orientation at all. This role of 37, 43 and 73 comes from the observation intervals and radix; it is separate from their multiplicative orders in [the omitted-digit experiment](../ordinal_disclosure/RADIX_MEMORY.md).

## Read the mark from a fixed number of genuine future ticks

For the [integer packet register](DYADIC_APPROXIMANTS.md), take the single residue Bₙ₊₃ mod 4096, divided by 4096. Its circular distance to yₙ is strictly less than 1/4096 at sufficiently late clocks. Multiply it by 15h and subtract h j modulo 15. The result is within 15h/4096≤1095/4096<1 of h s on the circumference-15 circle. At a stay, choose the closer of the two closed arcs above. Their distance is at least 2, so the result gives the correct private digit for all three choices of h, including phases near a hard label boundary. Three centered windings (four consecutive bytes) give the same error bound using [the future series](HARMONIC_ESCAPES.md). No high-precision π value, limiting density assumption or clock-dependent precision is required for this side measurement. The primary cell trace is supplied by the stated observer.

At other increments the primary labels already give d. Thus the complete true digit sequence of {15 yₙ} is recovered by querying this one-bit decision only on stays. The genuine phase at the starting time is then uniquely reconstructed inside its initial primary cell. For any specified reduced word v with z stays, compare the 2ᶻ possible orientation counts on precisely the same marked clocks. The [relative entropy identity](FIFTEEN_CELL_RIVALS.md) shows exactly what remains to prove: the reduced increment words must have their reference frequencies and the side words must be conditionally uniform in each such class. Reading the side word costs at most one decision per stay; a uniform conditional law uses exactly z bits for those orientations. The present finite arithmetic construction settles how to observe the conditional counts, while their all-shell limits on the original source remain open.

**Check.** [Exact rational label classification and original clock replay](orientation_ports.py) · [Receipt](orientation_ports_receipt.json)
