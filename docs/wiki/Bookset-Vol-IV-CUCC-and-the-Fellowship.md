# IV · Three views of one arithmetic event

*Part 6 of 10 · ← [Physics supplement](Bookset-Supplement-Physics-Metaphor-Bodies.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md) →*

What can we know about an integer if one instrument records **when it arrived** and another records **how to take it apart**? Start with the seventh tick after zero. One machine counted seven successor steps. A second machine says “two groups of three, remainder one.” Both machines can be right. A third reading asks whether they can be right **about the same event**.

## The coupling is observable

[CONIUNCTIONIS · CNJ-01–04](https://github.com/femboy2112/SUCC/blob/80c48200e527b3712a2237423114d060bee626a1/research/2026-12-11/principia_coniunctionis/README.md) uses one marked carrier $`R`$. A mark identifies the source, version, clock, orientation and comparison rule. For two reports $`s,f`$, the allowed pairs are

```math
C=\{(s(r),f(r)): r\in R\}.
```

That is the meaning of **SUCC × FUCC ∼ CUCC** here. SUCC traces realization. FUCC supplies a declared reciprocal construction. CUCC records compatibility, retaining evidence of the common source. A pair chosen freely from two lists can fail this test. For example, tick 7 paired with quotient 2 and remainder 2 in base 3 reconstructs 8.

There is information in the pairing itself. Toss a fair bit, record it twice and compare with a second experiment that complements the second copy. Each column reads half zeros and half ones in either law. Ask “do the two entries agree?” and the answers are opposite. On a full two-by-two square the difference has the sign pattern

```math
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```

Every row and column sums to zero. The support matters. On a tree of allowed pairs any such signed difference vanishes, because a leaf has one incident edge, which the zero sum forces to vanish. Remove the leaf and repeat. A cycle supplies the alternating signs. **Local theorem** on finite support. A third recorder of the same data adds no independent trial.

## What makes an observer objective?

[COMPLETIONIS · CP-01–04](https://github.com/femboy2112/SUCC/blob/7ac424c52d7d6e0c9c725d64b48117efa6541f06/research/2026-12-12/principia_completionis/README.md) proposes a precise standard. Declare the whole family of lawful observations, including legal transitions and context when needed. Two source states are equivalent if every observation reports the same thing on them. The **formally complete CUCC** is the set of these equivalence classes. It is objective relative to that family. To distinguish every source state requires a family that actually separates them.

Why call this a minimum? If another report determines every observation, equal values of that report force equal values of all observations, hence the same class. So its realized values determine the complete CUCC. A finite set of questions gives a coarser view. To propagate a class through a step, equivalent states must agree on legality and have equivalent successors.

**Counterexample.** Allow only infinite bit strings that eventually become zero. Every finite request for an initial run of ones can be met. The compatible answer “ones forever” has no source in this family. The space of consistent finite answers can be larger than what the carrier realizes.

## Reversing a question

Swap the endpoints of every marked edge and keep its label. Swapping twice recovers the relation. Even an infinite enumeration can be reversed entry by entry. Finding all predecessors, certifying that none exists, and finding one cheaply are different tasks.

For radix $`p\ge2`$, writing $`n=pq+r`$, $`0\le r<p`$, and rebuilding $`n`$ are effective finite algorithms. Erasing $`r`$ leaves a whole block of candidates. In the one-based repository clock the corresponding convention is $`n-1=p(q-1)+r`$. Mixing origins moves a boundary.

**Utility test.** If FUCC is a deterministic function of a retained SUCC report, its added conditional information about any target is zero under a finite sampling law. It can still save time. A fresh lawful probe of a different bit can add one bit about that bit and zero about an independent bit.

## Three clocks on the same integers

Here is a worked example of a choice of activation rules. It can be tested without any probability assumption.

1. SUCC has reached integers $`0\le n\le t`$.
2. FUCC reveals the lowest $`k`$ binary digits, giving the partition by $`n\bmod 2^k`$. Each increase in depth splits an existing residue class. For the class 1 modulo 4, SUCC sees 1, 5, 9, 13, … at separate times. The next reciprocal refinement alternates between 1 and 5 modulo 8.
3. CUCC restricts each class to the realized prefix and retains only witnessed pairs. An empty class at time 4 can acquire a witness at time 5. Projection to an older depth is reduction modulo the smaller power. Restriction to an earlier time discards later witnesses. These operations commute on marked integer records.

Time grows by inclusion of events. Depth grows by refinement of distinctions. No unique speed relating them follows. A reciprocal wavefront can therefore look like separated arithmetic activations along SUCC. Compare the [certificate example](Bookset-Vol-VI-Collatz-and-Coverage.md) for a much harder distinction between local compatibility and a single realized integer.

### When the first relationship appears

[DIAGONALIS · DG-111–116](https://github.com/femboy2112/SUCC/blob/62f8db8f6e34b450c79d7ed360342475f4ab01e7/research/2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md) gives a second, native clock. On the divisor instrument the reciprocal time $`q`$ on channel $`d`$ is visible at forward address $`n=dq`$. For $`1\le n\le N`$ and $`2\le d\le D`$ the count of witnessed events is $`F(N,D)=\sum_{d=2}^D\lfloor N/d\rfloor`$. Raising both cutoffs by one from $`N-1,D-1`$ gives one genuinely joint new event exactly when $`D`$ divides $`N`$. Channels 2 and 3 first meet at **positive address 6**.

A different clock asks when a signed contrast first hides from **both** marginals. Start at zero. Give each consecutive $`h`$ its cell $`(h\bmod2,h\bmod3)`$. Number the cells by rows, from 0 to 5. The scan visits **0, 4, 2, 3, 1, 5**. After four visits there is no cycle. After five the first rectangle closes. After six a second one closes. In this ordering their vectors are

```math
L=(1,-1,0,-1,1,0),\qquad R=(0,-1,1,0,1,-1).
```

Both have zero row and column sums. Their squared lengths are 4 and their inner product is 2. The orthogonal directions $`u=L-R`$, $`v=L+R`$ therefore have difference $`v-u=(0,-2,2,0,2,-2)=2R`$. The factor two reflects this choice of basis. All integer contrasts $`mL+nR`$ have squared norm $`4(m^2+mn+n^2)`$. The six shortest directions make the hexagon of a scaled $`A_2`$ lattice.

The [six-state gate](https://github.com/femboy2112/SUCC/blob/62f8db8f6e34b450c79d7ed360342475f4ab01e7/research/2026-12-12/principia_diagonalis/PENTADIC_GATE_COMPILER.md) sends 1 → 3 → 4 → 2 → 1 while fixing 0 and 5 separately. Multiplication by three modulo five describes the interior. Identifying the boundary labels would discard information. For $`R`$, [DG-121](https://github.com/femboy2112/SUCC/blob/62f8db8f6e34b450c79d7ed360342475f4ab01e7/research/2026-12-12/principia_diagonalis/CUCC_EISENSTEIN_ROOTS.md) computes where the squared length goes after one gate. The binary part gets $`2/3`$, the ternary part $`1/4`$ and the joint part $`1/12`$. The whole vector returns after four applications. Projecting away the marginals on each turn would be a different experiment.

### How many measurements would find the missing information?

Suppose the two observers report the totals for each row and each column of the six cells. Two degrees of freedom can hide from them. Now pass the very same group through the gate once and ask **only for the three new column totals**. A hidden change $`mL+nR`$ shifts those totals by $`(-n,n-m,m)`$. The first and last entries tell you exactly what was hidden.

That lucky recovery fails for a longer register. Pass the trit along two or more bits, starting at the low bit. Even if the observers save the whole register distribution and the trit distribution separately after every step, exactly one direction remains invisible for arbitrary input laws. A single joint count repairs it. Count the inputs whose second-lowest bit is zero **and** whose initial trit equals one. The [reconstruction and rank proof](../../docs/CUCC.md) explains why this works at every width. A fixed starting carry is a different experiment.

## The fellowship as a protocol

[SOCIETATIS](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_societatis/README.md) adds a third marked report, the talisman. A fair pair of bits with their XOR gives an instructive case. Every pair is independent, yet the triple has even parity with certainty. Switching to complemented XOR changes only the three-way test. Keep the joint record.

| Role | Observable duty | What can go wrong |
|---|---|---|
| Frodo · SUCC | Execute the next legal forward step. | A predicted step may have been recorded as performed. |
| Sam · talisman | Carry the original seed, step order, bounds and rejected alternatives. | Compression may have discarded a needed carry. |
| Sméagol · reciprocal guide | Search allowed predecessors and check them against the record. | A plausible inverse may be illegal in the actual domain. |
| CUCC | Test the joint report and the marks behind it. | Multiple sources can fit the same report. |
| Gollum · failure mode | Flag guidance that has lost source contact. | A coherent wrong answer can pass every available check. |
| Gandalf · intervention | Make a separating observation before the last safe repair time. | The instrument may arrive late or lack discrimination. |

[ANULI](https://github.com/femboy2112/SUCC/blob/6f23b7a849c7c05c8167bed4018bc7b25865b7d7/research/2026-12-11/principia_anuli/README.md) uses the guide name for a **correlation readout** of the coupled pair. The operational guide in SOCIETATIS can consult that readout. Keep both meanings. A maximally noisy channel and a fixed answer have opposite entropies, yet either can be useless. A **Ring** can also be a coherent false lock. [TEMPESTIVITATIS](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_tempestivitatis/README.md) separates a last safe intervention, a resolution deadline and a statistical alarm. An alarm on a reference distribution cannot certify divergence of a selected orbit.

**Try the repair guard.** [FIDELITATIS · FD-01](https://github.com/femboy2112/SUCC/blob/83b0656bae5f7a9359c884f1961b6e3fc34cbd5d/research/2026-12-11/principia_fidelitatis/README.md) sends residues modulo 3, 5 and 7. Over the interval 0 to 3, numbers 0 and 3 give the same first residue. Receiving $`(0,0,3)`$ fits either if one bank may be wrong. Marking a bank as missing instead leaves two known good residues, enough to decode. Over 0 to 105 even a perfect reading can confuse 0 with 105. The guard must keep the ambiguity or obtain a fresh separating mark. A score of zero mismatches cannot authenticate the interval.

## What can be programmed?

[SPECULI](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_speculi/README.md) asks whether a second representation follows every allowed instruction. [CIRCUITUS](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_circuitus/README.md) realizes counters using factors 2 and 3 and tracks their costs. [PORTARUM](https://github.com/femboy2112/SUCC/blob/e2bc28725de5afa8749b340b4b29de060b24c04e/research/2026-12-11/principia_portarum/README.md) uses successor $`S`$ on the half-line, its adjoint $`S^*`$ and the boundary detector $`S^*S-SS^*=|0\rangle\langle0|`$. The reverse shift loses the origin. [INSTRUCTIONIS](https://github.com/femboy2112/SUCC/blob/3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6/research/2026-12-11/principia_instructionis/README.md) specifies guarded arithmetic steps and checks which inverse branches are legal.

A gate library can emit a constant tape. It can also emit a tape whose every finite word has the expected frequency. Universality alone chooses neither. The next useful test is to change a single provenance mark, erase a residue, and ask the decoder to distinguish **wrong source**, **ambiguous**, and **recovered** while preserving the original transcript.

## Main XXX · Forward, backward and the whole view

Main XXX adds three packets to this volume: [GANDALF #921](https://github.com/femboy2112/SUCC/blob/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf/README.md), [QUADRATURAE #915](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/README.md) and [UNITATIS #926](https://github.com/femboy2112/SUCC/blob/3ee66a92004376afe1f8f34f164a6632ba316140/research/2026-12-14/principia_unitatis_cucc/README.md). The canonical account is the [Main XXX section of the CUCC contract](../../docs/CUCC.md#main-xxx-marked-operators-the-terminal-quotient-and-the-objective-algebra). Statuses below are read through the [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md). The GA, NS, FW, RE and UZ prefixes are reused elsewhere, so we write `principia_gandalf GA-40` and `principia_unitatis_cucc UC-01`.

### Forward and backward on one marked word

Take the shortened Collatz map and a parity word $`w`$ of length $`m`$ with $`s`$ odd steps. Put $`A=2^m`$, $`B=3^s`$ and let $`c`$ be the word's additive signal. The seed 3 takes two odd shortened steps, $`3\to5\to8`$, so its word is 11 and $`Ay=Bx+c`$ reads $`4\cdot8=9\cdot3+5`$. [`principia_gandalf` GA-40–42](../../research/2026-12-13/principia_gandalf/SUCC_FUCC_ROTATION.md) write the forward and backward readings as operators on the positive Fourier modes:

```math
\mathrm{SUCC}_w=E_A^{*}M_cE_B,\qquad
\mathrm{FUCC}_w=E_B^{*}M_{-c}E_A=\mathrm{SUCC}_w^{*}.
```

Here $`E_d`$ sends mode $`n`$ to mode $`dn`$ and $`M_c`$ shifts by $`c`$. The forward operator admits a source only when $`A`$ divides $`Bx+c`$, a binary gate. The backward operator admits a target only when $`B`$ divides $`Ay-c`$, a ternary gate. Both are partial isometries, and each is the transpose of the other on one marked incidence relation. **PROVED LOCAL / DISCLOSED.**

Why keep the word? Sum over all words of one length and you get the ordinary step operator $`P`$. On one step $`P`$ sends both $`\lvert3\rangle`$ and $`\lvert10\rangle`$ to $`\lvert5\rangle`$, so $`P(\lvert3\rangle-\lvert10\rangle)=0`$. With the words kept, GA-42 builds an isometric lift whose generator squares to $`-I`$. Four quarter-turns return the marked state. With the words erased, the square is not $`-I`$ and the merge at 5 is the countermodel. SUCC and FUCC close into a rotation only on the marked, realized sector. The bank has exponentially many words, so this is an exact compiler of finite chronology, not a speedup.

### What the objective observer is, and is not

[`principia_gandalf` GA-45–49](../../research/2026-12-13/principia_gandalf/OBJECTIVE_CUCC_LIMIT.md) test the objective observer on the Collatz carrier. **PROVED LOCAL.**

- Complete marked reports separate every positive source. Parity alone completes to the 2-adic integers, where the all-ones word is the point $`-1`$.
- The algebra generated by the step and the even projection splits into one block per weak component of the Collatz graph (GA-46). Collatz is **equivalent** to a scalar center. That is a criterion, and it is **open**. Adding an unrestricted successor $`x\mapsto x+1`$ would make it trivial, so the legal arrow family matters.
- The terminating seeds are dense 2-adically (GA-48). A profinite completion therefore cannot prove coverage.

[`principia_unitatis_cucc` UC-01–05](../../research/2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md) give the general form. **DISCLOSED** in the stated models. UC-01 takes a category of lawful continuations and records every allowed report after every continuation. The resulting quotient is **terminal** among quotients that carry all current reports and a descended action. That is the precise sense of "formally completed CUCC relative to the lawful observation family." It cannot create missing experiments. The eventually-zero tapes of the [counterexample above](#what-makes-an-observer-objective) still admit a formal all-ones point that no source realizes. UC-02 separates Bayesian reversal from information truly lost at a model boundary. UC-03 gives the minimum-action reciprocal lift Gandalf uses, and shows it is not Bayesian reversal. UC-05 counts how many sine signs are needed to orient a bank of cosine clocks.

[`principia_unitatis_cucc` UA-01–06](../../research/2026-12-14/principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md) add memory on the edges and a Green cost on connected observers. **DISCLOSED.** UA-05 turns connectivity into a dichotomy that is an equivalent obstruction, not progress. The $`5x+1`$ cycle through 13 is connected at every finite quotient, so connectivity alone gives a false positive.

So the objective observer is the formally completed CUCC relative to the lawful observation family. It is **not** omniscience, not tractability, not universal arithmetic convergence and not physical spacetime.

### Circle, line and square

- **Circle–line aperture.** [`principia_gandalf` GA-01](../../research/2026-12-13/principia_gandalf/README.md) uses the Cayley chart $`G=\cot(\alpha/2)`$ from the circle to the line. The seam at $`\alpha=0`$ is kept as a marked pole. UC-04 transports the circle's inverse Green operator exactly through this chart, with trace $`1/6`$, and shows that free line momentum loses the seam. **DISCLOSED.**
- **Arithmetic square.** [QUADRATURAE QD-01–02](../../research/2026-12-12/principia_quadraturae/README.md) write a periodic Collatz word as integer equations $`Mx=e`$ and form $`H=M^{\mathrm T}M`$. The real minimizer is the decoded rational state. The integer residual is zero exactly when that state is integral. **PROVED LOCAL.** The hostile control: words 0000011 and 0000101 have the same determinant and the same self-pairing, yet denominators 119 and 17. Determinant and self-action do not identify the source.

### The fellowship in Main XXX

The roles above are unchanged. The [UC-02 role table](../../research/2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md), the [REDITUS fellowship](../../research/2026-12-14/principia_reditus/README.md) and the GANDALF packet assign them by function.

| Role | Main XXX function | Example | Control |
|---|---|---|---|
| Frodo | Literal source and chronology | $`\mathrm{SUCC}_w`$ on the actual seed, the zero-seeded BBP clock | A marginal endpoint can alias inputs |
| Sam | Identity, history and ledgers | The marked lift, receipts, the audit's corrections | A deterministic copy adds no contact |
| Sméagol | Reciprocal and alternative routes | $`\mathrm{FUCC}_w`$, Bayesian reversal, conditional routes kept with their labels | Check each candidate by forward replay |
| Gandalf | Inverse Hamiltonian, Green action, brachistochrone, circle–line aperture, verification, exact closure | GA-01 chart, GA-02 cycloidal clock, GA-03 inverse Green operator, GA-08 action, GA-42 quarter-turn | Prices assume the declared test class |
| Gollum | Adversarial substitutes and false closure | The 3, 10 → 5 merge, the point $`-1`$, the $`5x+1`$ cycle, all-pass return read as noise cancellation | An explicit rival refutes a decoder |

**Audit caveat.** The UNITATIS UC and UA results were checked by one same-model proof auditor and one refuter. Their agreement is a consistency check, not blind human review. These results therefore stay DISCLOSED. See the [UNITATIS section of the audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#principia-unitatis-926).

[Technical contract](../../docs/CUCC.md) · [The finite observer](The-Finite-Observer.md) · [Why source marks matter](Source-Authentication-and-Adversarial-Controls.md)

---

*Part 6 of 10 · ← [Physics supplement](Bookset-Supplement-Physics-Metaphor-Bodies.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md) →*
