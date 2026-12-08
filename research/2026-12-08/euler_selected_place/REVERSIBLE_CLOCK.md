# What a reversible observer's clock can change

Every hex word can remain observable at positive frequency, and every input bit can be recoverable, while the observed digit law has a persistent entropy deficit. There is a computable example with a binary-normal input. Among complete memoryless binary prefix codes for sixteen output digits, this example makes the smallest possible positive change in entropy per digit.

## Construction and rate

From a known initial boundary, read a bit stream down the following complete binary prefix tree. Emit one hex digit at each leaf, then return to the root.

| Hex digit | Bit word |
| --- | --- |
| 0 | 000 |
| 1 through D | Four-bit binary representations of 2 through 14 in order |
| E, F | 11110, 11111 respectively |

Encoding the digit back to its word inverts this rule on every infinite stream. At most five bits suffice to find the next boundary. For fair independent bits the hex law is independent across ticks with probabilities

$$
p=(1/8,\underbrace{1/16,\ldots,1/16}_{13},1/32,1/32).
$$

In fact the cylinder for any prescribed string of labels has fair-bit mass two to the negative of its total length. Each input bit is recovered, and the mean length is 63/16 bits per output tick. Its entropy rate is exactly 63/16 bits per tick, a deficit of 1/16 bit from the uniform four-bit clock.

**Sharpness within complete memoryless prefix trees.** The mean length under fair bits is the entropy in bits of the leaf label. In any full tree with unequal leaf depths for sixteen leaves, the shallowest depth a and deepest depth b differ by at least two. Indeed a complete tree with depths differing by one can have a power-of-two number of leaves only when they are all equal, by the Kraft identity. Split one shallowest leaf and contract a deepest sibling pair. This keeps the number of leaves fixed and increases the mean length by exactly 2⁻ᵃ−2¹⁻ᵇ. Repeating must terminate since there are finitely many tree shapes with sixteen leaves. The terminal depths are all four. In the last move the original depths must be three and five, with all other surviving depths four. That move gains exactly 1/16 bit. The displayed tree attains the bound. Larger observers with memory or clock-dependent rules fall outside this optimization.

## A single deterministic stream with these frequencies

Concatenate the positive integers in base 32. Their digit stream is normal in base 32 by the Copeland–Erdős theorem applied to all positive integers. Partition its 32 symbols in order into one class of size four, thirteen of size two, and two singletons. Map these to the sixteen hex labels in the table. For every finite hex word the limiting frequency is the product of its label probabilities, by summing finitely many base-32 cylinder frequencies. In particular digit zero has frequency 1/8 and every possible word has positive frequency. [Copeland and Erdős, *Note on normal numbers*](https://users.renyi.hu/~p_erdos/1946-01.pdf)

Now expand this chosen hex stream to bits using the table. This expansion and its inverse define the observer. The base-32 construction above only specifies one computable example. To verify its expanded input is binary normal, fix a bit word w of length k. Count its starts at offsets in the first codeword, reading across boundaries as needed. This bounded count depends on at most k+1 consecutive hex labels. Its time average per codeword is therefore the same as for independent p-labelled digits. The same argument gives the mean codeword length. Under independent p-labelled digits the expanded bits have the law of fair independent bits, by the prefix-cylinder calculation above. Their almost-sure w-frequency is 2⁻ᵏ. Consequently the ratio of the two per-codeword averages is 2⁻ᵏ on the chosen deterministic stream as well. Ending inside a codeword or at an incomplete test word changes only O(k+5) counts. This works for every k. Subtracting prefix counts also gives the same limiting frequencies on doubling shells.

**A control with matched clocks.** Grouping the binary-normal input into ordinary blocks of four gives a normal hex stream by normality in equivalent integer bases. More generally any invertible continuous relabelling of the full hex shift that commutes with one hex tick preserves normality. Indeed the uniform independent digit law is the unique invariant law of entropy log 16, by the block entropy chain rule. The conjugacy preserves its entropy and transfers convergence of the empirical measures by continuity. The variable prefix parser reads three to five bits at each output tick and changes this comparison.

## Connection to the selected BBP test

Let x be the real with the chosen nonuniform hex digits. The constant comparison seed s=x−π/16 in the [original four-lane recurrence](../chronological_tent/SEED_REFLECTION.md) has completed phases {16ⁿx}. No further change to the injections is needed. This real seed is computable. It does not supply the genuine rational zero-seed anchor. For the signed width-1/16 tent, the [independent-digit formula](TENT_INFORMATION_RATE.md) applies to the limiting empirical law of this one deterministic orbit. Collision probability is 35/512, adjacent overlap is 63/1024, and the mean ordinary distance between two independent phases is 897/2719. Its limiting signed excess is therefore

$$
E=10035/174016 > 0.
$$

The original research target is to show that the fixed zero seed attains the full log 16 rate on each shell limit. Exact recovery of all bits and eventual observation of every finite word are both compatible with the explicitly positive deficit above. The [finite probe](reversible_clock.py) checks the prefix partition, reversible triples, bit cylinders through length four, the tree extremum, and the signed excess in exact arithmetic.
