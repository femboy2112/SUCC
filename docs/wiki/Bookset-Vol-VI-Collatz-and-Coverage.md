# VI · Collatz and the missing integer

*Part 8 of 10 · ← [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md) →*

**The conjecture remains open.** The useful distinction in this volume is between finding a terminating number in every finite neighborhood of 3, say, and proving that 3 itself terminates. In this small case we can do both. See which argument actually reaches 3.

## Three clocks

| Convention | One tick | Trajectory starting at 3 |
|---|---|---|
| Ordinary | Odd goes to $`3x+1`$, even to $`x/2`$. | 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1 |
| Shortened $`T`$ | Include the first halving in the odd step. | 3 → 5 → 8 → 4 → 2 → 1 |
| Odd accelerated $`C`$ | Remove all factors of two after each odd step. | 3 → 5 → 1 |

In the last row record the number of halvings $`a=v_2(3x+1)`$. The journal for 3 begins 1, 4, then repeats 2 forever. The fixed point 1 has journal 2, 2, 2, … . This is the **trivial-cycle signature**.

[CONVOLUTIONIS](https://github.com/femboy2112/SUCC/blob/c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe/research/2026-12-11/principia_convolutionis/README.md) keeps the binary word and the affine factors separately. For a shortened word of length $`m`$ containing $`s`$ odd steps,

```math
2^m T^m(x)=3^s x+P.
```

Start with $`P=0`$. Appending parity $`b`$ at step $`j`$, starting at zero, replaces $`P`$ by $`3^bP+b2^j`$. The first two bits of 3 are both odd. They give $`P=5`$, hence $`4T^2(3)=27+5=32`$. Dropping the threes gives a useful binary address but loses the realized affine value.

## Can deviations from the trivial cycle pay themselves back?

[NORMAE CYCLI](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-12/principia_normae_cycli/README.md) completes a finite accelerated journal with the fixed-point future. That can reconstruct the original seed with increasing **binary precision** even when it fails to reconstruct its ordinary size. [DEBITI · DE-01](https://github.com/femboy2112/SUCC/blob/9466d1aa70f846a7516a40ed924a78825615f122/research/2026-12-12/principia_debiti/README.md) gives an exact comparison for $`x_i=C^i(x)`$:

```math
D_m=2m-\sum_{i<m}a_i,\qquad
\log_2(x_m/x)=D_m-\sum_{i<m}\log_2\frac{4x_i}{3x_i+1}.
```

Multiply the actual step ratios to verify the equality. At 3 we have $`D_1=1`$ and $`D_2=-1`$. For any odd $`x>1`$ that has never dropped below its start through step $`m`$, the increasing summand forces $`D_m\ge m\log_2(4x/(3x+1))`$. So one strict violation proves descent. **Open** for every starting odd integer. A calculation under random independent valuations never supplies that universal quantifier.

## Why multiples of three suffice

[COMPLETIONIS · CP-05](https://github.com/femboy2112/SUCC/blob/7ac424c52d7d6e0c9c725d64b48117efa6541f06/research/2026-12-12/principia_completionis/README.md) gives a short proof for the ordinary clock. For $`3\nmid n`$, the six residues of $`2^k`$ modulo 9, for $`1\le k\le6`$, are 2, 4, 8, 7, 5, 1. Choose $`k`$ with $`2^k n\equiv1\pmod9`$. Then

```math
m=(2^k n-1)/3
```

is a positive odd multiple of 3. Its ordinary odd step produces $`2^k n`$, followed by $`k`$ legal halvings to $`n`$. For $`n=5`$, use $`k=1`$ and recover $`m=3`$. Thus if every positive multiple of three terminates, so does every positive integer. The other implication is immediate. The construction goes **from** a multiple of three. Starting outside multiples of three and trying to enter one in forward time fails.

[FOLIORUM](https://github.com/femboy2112/SUCC/blob/333559e827626c8d87b9fb0702b656fd4b4658d6/research/2026-12-12/principia_foliorum/README.md) gives a second route. On positive odd inputs $`G(x)=4x+1`$ satisfies $`3G(x)+1=4(3x+1)`$. Thus $`C(G(x))=C(x)`$. Exactly one of $`x,G(x),G^2(x)`$ is divisible by 3. The sibling map changes the seed, preserving the accelerated successor. [LEXICOGRAPHIAE](https://github.com/femboy2112/SUCC/blob/c9373234bcbed980f3d80acade034da0d74b614a/research/2026-12-12/principia_lexicographiae/README.md) decodes the extra pairs of halvings by stripping trailing base-four ones. For instance, 3 and 13 both go to 5, using one and three halvings respectively.

### A smaller target and an induction that fails

It even suffices to cover $`12j+3`$ for all $`j\ge0`$. For odd $`x`$, the first nine siblings $`G^r(x)`$, $`0\le r<9`$, visit all residues modulo 9. To see this, use $`G^3(x)\equiv x+3\pmod9`$ together with the three initial residues modulo 3. Select a sibling $`y\equiv5\pmod9`$. Because $`y`$ is odd, $`z=(2y-1)/3`$ belongs to the desired progression. It satisfies $`C(z)=y`$ and $`C^2(z)=C(x)`$.

Why not always find a **smaller** member of that progression joining the very next output? The [relay proposal](https://github.com/femboy2112/SUCC/blob/62f8db8f6e34b450c79d7ed360342475f4ab01e7/research/2026-12-12/principia_diagonalis/WAVEFRONT_FELLOWSHIP.md) works on some families. But whenever a terminating seed sets a record for steps to 1 among smaller terminating members, a smaller member joining its next output in one or more steps would take at least as long to reach 1. That contradicts the record. The output itself is larger, since $`C(12j+3)=18j+5`$. The [record argument](../../docs/COLLATZ_FRONTIER.md) supplies infinitely many such obstructions. A longer forward prefix or a different ordering is needed.

### The price of finding a smaller witness

Take 1731. One odd return takes it to 2597. The smaller 1215 also reaches 2597, but takes seven odd returns. Is seven an accident? Count how many factors of three divide the original seed. Here there is one.

The [join bound](../../docs/COLLATZ_FRONTIER.md) shows that if an odd multiple of three begins with $`r`$ consecutive single halvings after odd steps and has $`h`$ factors of three, any smaller positive odd seed reaching that same endpoint takes **at least** $`r+h+5`$ odd returns. For $`h\ge3`$ add one more. Thus 1215 pays the smallest possible cost. The restriction to single halvings matters. Outside that domain 15 reaches 5 in four odd returns, and 3 reaches 5 in one. A strategy with fixed search depths misses even some proven terminating seeds.

## Start at zero, then test the address

[ACTIVATIONIS FOLIORUM · AF-01–04](https://github.com/femboy2112/SUCC/blob/9fa969be2145c3eb1f7350403654d9f68ca9686e/research/2026-12-12/principia_activationis_foliorum/README.md) begins with $`V_0=0`$ and $`V_{t+1}=4V_t+1`$. The positive terms 1, 5, 21, 85, … satisfy $`3V_t+1=4^t`$. Each reaches 1. Zero is an arithmetic starting marker outside the positive cycle.

Given a word as above and a ternary mark $`c\bmod 3^h`$, select a positive $`t`$ with

```math
2^m V_t\equiv P+3^s c\pmod{3^{s+h}},\qquad
x'=\frac{2^m V_t-P}{3^s}.
```

The clock can be lifted one ternary digit at a time because $`V_{t+3^q}\equiv V_t+3^q\bmod 3^{q+1}`$. Reversing the word now yields a positive legal seed ending at $`V_t`$. Every finite mixed aperture admits such a certificate.

**Try to fool it.** Request the one-bit odd word and residue zero modulo 3. Here $`m=s=P=h=1`$, $`c=0`$. Taking $`t=2`$ gives 3. Taking $`t=11`$ preserves the same observations but gives 932067. Both terminate by construction. Only the first certifies the requested address 3. For a general target $`n`$ the guarantee is $`x'\equiv n\bmod 2^m3^h`$. If both positive numbers are smaller than this modulus they coincide. Proving that kind of height control for every target would be decisive.

## Two clocks, one missing number

Start at 4. The shortened path is $`4\to2\to1`$. The clock that stops on entering the cycle reads **one**. The clock that waits for 1 reads **two**. [DIAGONALIS, DG-122–127](https://github.com/femboy2112/SUCC/blob/bdb31e116a9ba2ff6c25abf963e3d346ce9dab97/research/2026-12-12/principia_diagonalis/CYCLOTOMIC_FELLOWSHIP.md) uses the first clock. [CYCLOTRONIS, CY-01–07](https://github.com/femboy2112/SUCC/blob/2afade5eb4fae9918c66f144330ac5a2e61b6e91/research/2026-12-12/principia_cyclotronis/README.md) uses the second. Outside the cycle, the positive integer labels in layer $`m`$ of the first construction are exactly the first hits at $`m+1`$ of the second. The reason is that the last two steps must be the ones above.

Now try $`1/3`$. Its numerator is odd, and one shortened step takes it to 1. The construction works in the larger world where denominators can be powers of three. An observer keeping just one parity bit can mistake 1 for that fraction. The actual integer goes to 2. Even two successful endings can tell different stories about the source.

The second book associates one wheel of $`x`$ equally spaced points with each certified label $`x`$. Large wheels look uniform even if a different cycle is missing. To keep track of missing labels, let each unresolved $`x=12j+3`$ contribute a factor $`1+z^x+z^{2x}+\cdots`$. The first nonconstant power of the product tells you exactly which label is missing first. At 28 shortened ticks it is 27. At 70 ticks 27 arrives. The challenge is to prove that every fixed power eventually disappears.

The [clock bound](../../docs/COLLATZ_FRONTIER.md#how-fast-can-the-first-hit-wavefront-grow) counts how many labels could have arrived by a given time. It also narrows the dimension of the space of backward histories. Counting capacity alone does not tell us whether the particular number we need has arrived.

## A test that passes at every prime and still fails

A proposed repeating story has to bring its starting value back to itself. Read 00010011101 from left to right, taking the even branch for a zero and the odd branch for a one. After eleven steps the return condition is $`1805x=5320`$. Could this be a cycle of ordinary integers?

A reader testing modulo 5 finds no conflict. Another testing modulo 19 gets the same answer. Those are all the primes in 1805. But $`1805=5\cdot19^2`$, and the right side contains only one factor of 19. A reader who can resolve the second power sees the obstruction. The exact answer is $`56/19`$, a rational cycle that no integer realizes. This is one reason Sam must keep the resolution of a successful test in the record.

[Source and exact checks](https://github.com/femboy2112/SUCC/blob/774ec9a470ca28aa7473f294b0c9ee84d21925a9/research/2026-12-12/principia_diagonalis/decoder_rings_independent.py) · [Arithmetic controls](../../docs/COLLATZ_FRONTIER.md#decoder-rings-and-the-precision-of-a-modular-witness)

## A cancelled factor can hide a second test

Take the two six-tick histories 101000 and 000011. Each has two odd steps. Their signals are 7 and 80. Look at a proposed cycle made by putting them end to end. The common length and odd count give two scales, 64 and 9. The difference of the signals is 73, exactly the sum of those scales. One part of the return condition cancels completely.

Does that give an integer cycle? The whole denominator before reduction is $`64^2-9^2=73\cdot55`$. The signal for the joined word is $`9\cdot7+64\cdot80=73\cdot71`$. The proposed starting value is $`71/55`$. It still fails. Comparing the state at the ends of blocks can miss what fixes the state itself.

The [cyclic obstruction manuscript](https://github.com/femboy2112/SUCC/blob/a2ec0dcee665a7630e7054b5db2f54bab2d7c704/research/2026-12-12/principia_diagonalis/CYCLIC_FORCING_OBSTRUCTION.md) develops this test. The [period bound](../../docs/COLLATZ_FRONTIER.md#cyclic-obstructions-and-what-the-block-period-pays) uses the number of distinct block rotations. Neither test says that every possible cycle admits the required blocks.

## Can a shifted clock recover the missing factor?

Read the words 010100 and 001100 in blocks of three. The starting numbers are 14/55 and 4/11. Record only the denominator of the change from one boundary to the next. It is 11 in both cases. Look two blocks ahead and each change is zero, with denominator 1. Look three ahead and both readings are 11 again. The sequence repeats forever. Even a perfect record of this kind misses the factor 5.

The [Oily return clock](https://github.com/femboy2112/SUCC/blob/db75b485f93cdfc3fb37ec9ff17cf563fc779ca4/research/2026-12-12/principia_diagonalis/OILY_GEOMETRIC_CHARGE.md) weights a return after d blocks by 1/d. In both examples the first return is after two blocks. This gives the same harmonic shift, log 2, even though the fractions have different denominators.

Try moving the starting point by **one tick**. For 00011110, compare the window 000 with the next window 001. The changes have denominators 5 and 7. Their least common multiple, 35, is the full state denominator. This works whenever the bit entering the window differs from the one leaving it. The [proof](../../docs/COLLATZ_FRONTIER.md#when-a-shifted-clock-recovers-the-whole-denominator) also explains why the observer must have access to those particular phases. On an integer cycle every denominator here would already be one.

## A one-way street and a choice of starting numbers

Divide an even integer by two. If it was divisible by three, it still is. Now take an odd step. The result is always 2 modulo 3. Once the path leaves the multiples of three, it can never go back. This is a real one-way restriction. An observer who can write down the inverse formula still has to check whether a proposed predecessor is legal.

[DIODORUM](https://github.com/femboy2112/SUCC/blob/be1533ae050fcff2326814b7daa798a0545724e6/research/2026-12-12/principia_diodorum/README.md) asks how far that observation goes. Imagine a map on which each point stands for all the numbers with the same remainder. At an odd modulus, the points left after the one-way cut can all reach each other. The [common-clock theorem](../../docs/COLLATZ_FRONTIER.md#a-common-clock-for-all-admissible-modular-endpoints) even lets us prescribe the same total number of ticks and odd steps across all permitted journeys for that modulus.

Here is the catch. Both 1 and 13 leave remainder 1 on division by three. Over three ticks, 13 follows odd, even, even and lands at 5. The number 1 follows odd, even, odd and lands at 2. Their final remainders agree again. A route, a clock and both endpoint remainders can describe a perfectly real trip made by the wrong traveler. Sam has to retain the identity of the starting number.

## What could still survive?

[SUPERSTITUM](https://github.com/femboy2112/SUCC/blob/9b0712340f6aef43639e9f87c795d8268d2c850c/research/2026-12-11/principia_superstitum/README.md) counts words that can evade a coefficient test. [RECIPROCA COLLATZ](https://github.com/femboy2112/SUCC/blob/9944b5bb396dfef93661979e68b57800a9ef9b15/research/2026-12-11/principia_reciproca_collatz/README.md) uses a different test. With weights $`n^{-a}`$ for $`a>1`$, the graph energy $`\sum_n n^{-a}|f(n)-f(Tn)|^2`$ vanishes exactly on functions constant on each weak component. Component indicators belong to this weighted space. A one-dimensional kernel would prove connectivity. Positivity alone does not give its dimension.

The two Oily–Macaroni investigations must be read separately. [Selected integer](https://github.com/femboy2112/SUCC/blob/1f6c9f327553d59579becea9829306b622662e0a/research/2026-12-11/oily_macaroni_collatz/README.md) retains real height, binary prefix, ternary class and first-hit time. [Moonshot](https://github.com/femboy2112/SUCC/blob/fb75242d61acc23b854f8d8608e26af7c50325af/research/2026-12-11/oily_macaroni_collatz_moonshot/README.md) examines inverse-tree growth and how a spectral gap can lose sensitivity to the selected vertex. The [parity check](https://github.com/femboy2112/SUCC/blob/1f6c9f327553d59579becea9829306b622662e0a/research/2026-12-11/oily_macaroni_collatz/VALIDATION.md) caught a real error in a finite comparison. At a first pin of 2 the continued journal starts 0, 1. Appending 1, 0 changed 136 of 229 window counts. A large terminating set still leaves two possible kinds of exception, a nontrivial cycle and an orbit escaping every finite set.

[DIAGONALIS](https://github.com/femboy2112/SUCC/blob/62f8db8f6e34b450c79d7ed360342475f4ab01e7/research/2026-12-12/principia_diagonalis/README.md) connects the programs by treating the binary digits of $`\pi/16`$ as a shortened parity journal. Compatible prefixes specify a unique **2-adic** seed. Four parity shifts move the completed real reading one hexadecimal place. No proof identifies this seed with a positive ordinary integer or makes its digit frequencies uniform.

## Main XXX · When the remaining part is the whole problem

**Universal Collatz remains open.** Main XXX merged six donors with Collatz content: [GANDALF #921](https://github.com/femboy2112/SUCC/blob/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf/README.md), [NEGATIVORUM #922](https://github.com/femboy2112/SUCC/blob/b2399a22413275bf34ce52d4c78df7d7f55ba4f1/research/2026-12-13/principia_negativorum/README.md), [ROTATIONIS COLLATZ #923](https://github.com/femboy2112/SUCC/blob/ec8a50cd03ac6363c2a5f7f6d405eed163b000bd/research/2026-12-13/principia_rotationis_collatz/README.md), [MODULATIONIS #924](https://github.com/femboy2112/SUCC/blob/75666b5b387e74ad40cff807497a024f7afaae4b/research/2026-12-13/principia_modulationis/README.md), parts of QUADRATURAE #915 and the Collatz section of [UNITATIS #926](../../research/2026-12-14/principia_unitatis_cucc/COLLATZ.md). It also adds the new research track [REDITUS XC](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md). The full statements, proofs and corrections are in the [Main XXX section of the Collatz frontier](../../docs/COLLATZ_FRONTIER.md#main-xxx-the-returning-carrier). Several results below are **criteria**: they are equivalent to the conjecture, or to part of it, and are labelled that way rather than as progress.

### Winding: the binary clock against the ternary carrier

[ROTATIONIS RO-13](../../research/2026-12-13/principia_rotationis_collatz/CHEBYSHEV_FM.md) writes one odd step in logarithmic form. With $`\alpha=\log_2 3`$ and $`a_j`$ halvings,

```math
\log_2 y_{j+1}-\log_2 y_j=\alpha-a_j+\log_2\left(1+\frac1{3y_j}\right).
```

Multiplication by 3 is a carrier tone, halving is integer winding, and the $`+1`$ is a small positive modulation. **PROVED LOCAL.** A seed escapes only if the halvings keep falling behind the carrier. [RO-19–24](../../research/2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md) turn this into a monotone sieve. Weight the positive odd seeds by $`w_n=8/(\pi^2(2n-1)^2)`$. The mass $`U_j(M)`$ that still passes the winding gate after $`j`$ odd steps decreases to $`W_{\mathrm{bad}}`$, the weight of seeds that never reach 1.

The donor called the minimal-source part $`V_j`$ of this sieve "the genuine unsolved part". REDITUS shows it is the whole problem. XC-02 proves $`U_j(M)=V_j(M)+A_j`$ exactly for $`M\in\{3,5,7\}`$, where $`A_j`$ is the alias mass, and that the identity fails at $`M=9`$. Then

```math
V_j(3)\to0\iff W_{\mathrm{bad}}=0\iff\text{every positive odd seed reaches }1 .
```

This is [XC-03](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md), **PROVED; BOUNDARY**. It is a criterion equivalent to positive Collatz, not a reduction. Two related corrections come from the [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md):

- **RO-23.** For $`x\le H`$ the pressure gate is implied by the winding gate, so it filters nothing. RO-23 is a necessary signature equivalent to the winding ledger. Its pressure gate is redundant.
- **RO-24 certificate.** The bound $`Q_{8191,128}<0.000024787765`$ is correct, but every odd $`x\le8191`$ reaches 1 within 96 odd events. It is a **PROVED-FINITE calibration** with no content beyond direct verification.

**Pressure on one seed.** [XC-04](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) asks what happens if you follow a single positive odd seed and sum its pressure. The sum is finite exactly when the orbit is eventually periodic. **PROVED (criterion).** Excluding pressure for a fixed seed is exactly excluding divergence of that seed. It is blind to cycles, and it fails for negative sources.

### The alias tail and a refuted route

The alias mass satisfies $`A_j=\Theta(3^{-j})`$ (RO-20). REDITUS reduces $`3^jA_j`$ to Fourier coefficients of a 3-adic law $`\nu_j`$ (XC-05–XC-09) and certifies it in rigorous intervals for $`j\le13`$ (XC-10, PROVED-FINITE).

- **XC-C1, CONJECTURE.** $`\lim_j 3^jA_j=2/(3\pi^2)\approx0.0675`$. It is certified only to $`j\le13`$, and XC-08 proves it CONDITIONAL on FSM_4, a unit-frequency Fourier decay of the radix-four law. FSM_4 is OPEN.
- **XC-14, PROVED (route REFUTED).** The radix-four analogue of Tao's Proposition 1.14 is **false**. The gap entropy is $`(4/3)\log4-\log3\approx0.7498<\log3`$, and the limiting law $`\nu_\infty`$ is singular. The route "fine-scale mixing gives Fourier decay" is closed for this law. XC-14 does not refute FSM_4 itself.

A proof of FSM_4 would prove XC-C1 through XC-08. A refutation of FSM_4 would leave XC-C1 open. Neither moves universal Collatz, because $`V_j(3)`$ is the conjecture itself. It does not move universal Collatz, because $`V_j(3)`$ is the conjecture itself.

### Why a coercive estimate failed

REDITUS tried to combine the winding, pressure and alias results into one coercive estimate. **It FAILED.** Every link was an identity, a height-monotone constraint that the growth itself replenishes, or an average over sources. The [separation table](../../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) shows what actually separates the positive integers from look-alike controls.

| Control | What it shares with positive integers | What separates it |
|---|---|---|
| Negative cycles through $`-1`$, $`-5`$, $`-17`$ | Binary cylinder, ternary gate, drift | **Sign** |
| Positive rational anchors such as $`19/5`$ | All of the above, and positivity | **Integrality** and stabilisation |
| $`5x+1`$ cycles such as $`\{13,33,83\}`$ | Positivity, integrality, stabilisation | **Drift** |
| Prefixes $`2^k-1`$ | Genuine finite windows of maximal pressure | They terminate. None is a fixed escaping seed |

Any future closing estimate has to fail on at least one row. (UNITATIS UC-J2–J3 meet the $`2^k-1`$ row too: $`x=2^{m+1}-1`$ refutes a pressure bound uniform over all minimal prefixes.)

### A rational cycle is not an integer cycle

Try the word 100: odd, even, even. Start at $`1/5`$. One odd shortened step gives $`(3/5+1)/2=4/5`$, then $`2/5`$, then $`1/5`$ again. The word closes. Start instead at the integer 5 with the same word: $`5\to8\to4\to2`$. It does not close.

[NEGATIVORUM NV-01–10](../../research/2026-12-13/principia_negativorum/PERIODIC_PARTITION.md) and [`principia_gandalf` GA-56–61](../../research/2026-12-13/principia_gandalf/NEGATIVE_ACTIVATION.md) study these rational anchors exactly. Every nonzero word has an anchor $`c/(A-B)`$, which is an integer iff $`A-B`$ divides $`c`$. The map $`T^L`$ has exactly $`2^L`$ rational periodic points in the 2-adic rationals, split by sign with an explicit generating function. The identities are **PROVED LOCAL**. They count **rational periodic words**. They are not counts of integer cycles, and no selection theorem transfers them.

The audit corrects two readings.

- **NEGATIVORUM verdict.** "Moonshot SURVIVES" is **NOT SUPPORTED** in its strong form. Its four items are sign-blind: fractional negative anchors give the same shadows, the positive target 1 alone saturates finite support, the decoder inverts any periodic word, and the $`q^2`$ seam tests integrality in either sign.
- **Hurwitz detector.** GA-58, GA-61 and NV-07 are an exact **relabeling** of whether $`c/(A-B)`$ is an integer, since the input already contains the denominator. They add no discriminating power. The "negative boundary" and $`\zeta(-1)=-1/12`$ statements of GA-57, GA-59 and GA-61 are lattice-regularization identities. They hold for every integral anchor of either sign, including the positive cycle through 1 and 2.

### Finite numbers and equivalent obstructions

- **UNITATIS UC-J4.** $`W_{\mathrm{bad}}<0.000013121757`$ is a **PROVED-FINITE** rational bound. It carries no long-time content: it only says a bad seed would exceed 143.5, which direct verification already covers. UC-J's "fixed-floor estimate" is **equivalent** to universal positive Collatz by XC-03.
- **UNITATIS UA-05.** Every parity quotient is connected, both for $`3x+1`$ and for $`5x+1`$. So finite connectivity alone gives a false positive on the $`5x+1`$ cycle through 13. The Green-cost bound rejects that cycle once the aperture is at least 13. The resulting dichotomy is an equivalent obstruction. **DISCLOSED** ([OBJECTIVE_ALGEBRA.md](../../research/2026-12-14/principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md)).
- **GANDALF GA-44.** Collatz is equivalent to strong convergence of the forward descent projectors. The admitted density tends to one as the depth grows. Density one does not cover every source. **PROVED LOCAL** criterion, coverage OPEN.
- **MODULATIONIS** with NEXUUM, RADICIS and CALORIS is PROVED LOCAL as labelled. The RD-03 and NX-05 headings have no physical reading, and it is OPEN whether universal termination implies the CRL-05 log-moment condition.

### Status after Main XXX

| Result | Status |
|---|---|
| XC-03, $`V_j(3)\to0`$ iff Collatz | PROVED; BOUNDARY (criterion) |
| XC-04, fixed-seed pressure iff eventual periodicity | PROVED (criterion) |
| RO-23 | Necessary signature equivalent to the winding ledger |
| RO-24 certificate; UC-J4 bound | PROVED-FINITE calibration |
| XC-C1 | CONJECTURE; certified to $`j\le13`$; CONDITIONAL on FSM_4 via XC-08 |
| FSM_4 | OPEN |
| XC-14 | PROVED (route REFUTED) |
| Coercive estimate | FAILED |
| NEGATIVORUM identities; strong verdict | PROVED LOCAL; NOT SUPPORTED |
| Universal Collatz, nontrivial positive cycles, divergent orbits | **OPEN** |

[Proof obligations and corrections](../../docs/COLLATZ_FRONTIER.md) · [How finite reachability works](Bookset-Vol-0-The-Ancestral-Root.md)

## Main XXXI · The exact transport and the boundary it sharpens

**Universal Collatz remains open.** Main XXXI merged the Collatz boundary geometry of [RENORMALIZATIONIS #930](https://github.com/femboy2112/SUCC/blob/0471cb4d51950b8d5555d2bf1195ee6fe053979d/research/2026-12-14/principia_renormalizationis/README.md) (prefix RN, RN-01–74) and the cycle strand of [PONTIS EX CUCC #929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) (prefixes OR, CY), and added the integration round's own packet [SYNTHESIS XXXI](https://github.com/femboy2112/SUCC/blob/af1b2e90a3dfc84248dcc9fdcb0da464e1714eb8/research/2026-12-14/principia_synthesis_xxxi/README.md) (prefix SX). The authoritative reading of every claim is the [Main XXXI claim audit](../../docs/integration/main_xxxi/CLAIM_AUDIT.md). As in Main XXX, the strong results here are **local certificates**, labelled as such, not progress on the conjecture.

### An exact transport, and a gate that fires in strictly more cases

RENORMALIZATIONIS writes the shortened map through a whole-block convolution compiler and reciprocal peeling, and analyses one orientation-selected Chebyshev shadow. Its height-weighted gap is the constant $`u\cdot\lvert 2\,x_{\rm phase}(u)-1\rvert\ge 2/9`$ on odd layers, from which RN-68–74 derive the exact transport $`T^r(u)=t+3^{e}k`$ and the integer-only **source-below gate** $`(n-2)^2\,4^r > 9\,u^2\,3^r`$ for $`r\ge2`$, obtained by squaring $`3u(\sqrt3/2)^r < n-2`$. When it fires, a forward height $`u`$ reached after a shadow of depth $`r`$ is provably below the original source $`n`$. **PROVED LOCAL.** RN-06 **REFUTES** universal one-block descent: for odd $`r\ge3`$ the Mersenne source $`2^r-1`$ expands ($`31\to121`$), so no single block descends everywhere.

SYNTHESIS XXXI replaces the squared bound with the exact-transport value itself. SX-01 computes $`T^r(u)`$ from RN-70's closed form and tests the direct gate $`T^r(u) < n`$. This gate **strictly dominates** the integer gate — every firing of $`(n-2)^2 4^r > 9u^2 3^r`$ is a firing of $`T^r(u)<n`$ — and it **extends to $`r=1`$**, where the squared bound does not apply. The closed form matches direct iteration on all $`u\le4000`$ (0 mismatches), and across **10,566,359** deep-shadow events on odd seeds $`3\ldots500000`$ there are **0 dominance violations**. The sharpening is strict: at $`n=3,\,u=8,\,r=2`$ the exact gate gives $`T^2(8)=2<3`$ while the squared gate asks the false $`16 > 5184`$. **PROVED LOCAL.**

What the sharper gate does **not** do is close anything. It is a stronger *local* certificate, not a universal one. SX-02 (OBSERVED, range-bounded) measures that of the deep near-miss events, 89.22% give source-below descent, 2.21% are local-only — a genuine descent that is not below $`n`$ — and 8.57% give no descent, the odd small-$`r`$ gap in RN-70. SX-04 **REFUTES** the proposed rank "every $`n>2`$ is source-below-certified at its first deep near-miss"; the local-only and Mersenne witnesses are counterexamples. Local descent is not descent below the original source, and the smaller-root — not smaller-unit — induction guard of RN-20 is retained. A proof that the gate fires below $`n`$ for *every* source would close Collatz by strong induction. **OPEN.**

The controls reproduce exactly: $`107`$ at $`r=6`$ grows to $`137`$, so the $`r\ge7`$ threshold cannot drop to $`r\ge6`$; $`27`$ and $`31`$ both reach $`u=2308`$ at $`r=8`$ with an eight-step shadow landing at $`244`$, a local descent that is **not** source-below ($`244>27,31`$); the Mersenne prefixes hold shadow depth $`2`$ and never fire.

### Which integer cycles the projector can see

The cycle strand of PONTIS EX CUCC sharpens the earlier finite central-node results to a universal statement. OR-01 proves that at every central Pascal node $`n=2k`$, exactly the two seeds $`1`$ and $`2`$ fail to descend and every other positive-integer lift descends, with sharp contraction $`x_{2k}\le(5/6)x_0`$ for $`x_0>2`$ — superseding the earlier "exact-two through height 80". OR-04 proves that $`\mathrm{Tr}(\Pi_0 E_l)`$ counts the **primitive positive integer** cycles at $`(n,k)`$ through the integrality projector $`\Pi_0 = 1_{D\,\mid\,c(w)}`$, and OR-05 recovers Knight's 2026 high-cycle exclusion. The caution is kept exactly: rational periodic-word counts are **not** identified with integer-cycle counts — the $`19/5`$ five-state control has residue collisions but no integral point. OR-07 leaves the uniform projector-vanishing, hence the absence of nontrivial cycles, OPEN; $`31`$ never reaches the central line, so central descent alone is not a convergence criterion. **PROVED LOCAL; universal Collatz OPEN.**

### Status after Main XXXI

| Result | Status |
|---|---|
| RN-01–05 block compiler; RN-71 integer gate $`(n-2)^2 4^r>9u^2 3^r`$ | PROVED LOCAL |
| RN-06, universal one-block descent | REFUTED (Mersenne $`2^r-1`$) |
| SX-01, exact-transport gate $`T^r(u)<n`$ dominates RN-71 and extends to $`r=1`$ | PROVED LOCAL (sharper local certificate) |
| SX-02, deep near-miss split 89.22% / 2.21% / 8.57% | OBSERVED (range-bounded) |
| SX-04, source-below at first deep near-miss for every $`n>2`$ | REFUTED (local-only, Mersenne) |
| OR-01, central-node exact-two descent with $`5/6`$ contraction | PROVED LOCAL (universal at central nodes) |
| OR-04/05, integer-cycle count via $`\Pi_0`$; Knight exclusion | PROVED LOCAL; rational-word counts $`\ne`$ integer cycles |
| OR-07, uniform cycle-projector vanishing | OPEN |
| Universal Collatz, nontrivial positive cycles, divergent orbits | **OPEN** |

[Main XXXI claim audit](../../docs/integration/main_xxxi/CLAIM_AUDIT.md) · [Collatz frontier](../../docs/COLLATZ_FRONTIER.md) · [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md)

---

*Part 8 of 10 · ← [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md) →*
