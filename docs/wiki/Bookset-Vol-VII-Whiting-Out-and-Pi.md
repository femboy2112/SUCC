# VII · Generating π and testing its digits

*Part 9 of 10 · ← [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Origin crosswalk](Bookset-Origin-Crosswalk.md) →*

A machine uses fair coins and its yes/no answer has probability $`\pi/16`$. What can we conclude about the hexadecimal digits of that probability? **Generating the number is possible. Its normality remains open.** Even the event “the first flip is heads” uses a fair input, yet its probability $`1/2`$ has a hexadecimal expansion that ends in zeros.

## Keep the source attached

For $`n\ge1`$ the Bailey–Borwein–Plouffe (BBP) source is

```math
r_n=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},
\qquad U_0=0,\quad U_n=16U_{n-1}+r_n.
```

The first tick is $`47/15=3+2/15`$. Keep the integer 3. Retaining only $`2/15`$ would pass a test of fractional phase and fail a test of the actual carry. The completion tail $`T_n=\sum_{j\ge1}16^{-j}r_{n+j}`$ gives $`U_n+T_n=16^n\pi/16`$. We need observations at the original consecutive times. The [source passport](../../docs/principia/SOURCE_PASSPORT.md) specifies what may be transported.

## A lottery with an exact answer

[SORTITIONIS · V-01](https://github.com/femboy2112/SUCC/blob/f6cc4a2ed7eede857131338a15d3e6c5e1655678/research/2026-12-11/principia_sortitionis/README.md) factors a signed expression into positive pieces. With $`k=n-1`$ and $`c=(4,4,4,2,1)`$, telescoping gives

```math
r_{k+1}=\sum_{j=0}^4\frac{c_j}{(8k+j+1)(8k+j+2)}.
```

Read fair hexadecimal symbols until the first nonzero symbol. Count the preceding zeros as $`k`$. Assign the fifteen possible nonzero symbols to five groups of sizes $`c_j`$. With fresh bits accept with probability $`1/[(8k+j+1)(8k+j+2)]`$. For example, if the first symbol selects group zero immediately, accept with probability one half. The total chance of accepting with a given $`k`$ is $`16^{-k-1} r_{k+1}`$. Summing gives $`\pi/16`$.

At depth $`n`$, completed yes/no prefixes contribute integers to $`16^n`$ times the probability. The remaining fractional part is the **unweighted** sum of the still undecided conditional probabilities, reduced modulo one. The probability of landing on an undecided prefix can shrink while that sum remains consequential. [IMPULSUS VACUI](https://github.com/femboy2112/SUCC/blob/dd56262346d875c7d8fe264d1d08c8163d6d3085/research/2026-12-11/principia_impulsus_vacui/README.md) examines the cost of resolving this boundary. [CONFLUENTIAE](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_confluentiae/README.md) keeps the layer marks during transport between the probability experiment and the deterministic recurrence.

## A Gaussian version of the same question

[GAUSSIANAE](https://github.com/femboy2112/SUCC/blob/a4c6472e76a592efad09f0d653f26944f34291b7/research/2026-12-11/principia_gaussianae/README.md) starts with a two-dimensional Gaussian density proportional to $`e^{-|x|^2}`$. The squared radius $`T`$ has exponential tail $`\Pr(T>t)=e^{-t}`$. Hence $`e^{-T}`$ is uniform on the unit interval. The marked partition of that interval supplies the arithmetic program. [STREPITUS](https://github.com/femboy2112/SUCC/blob/c83b7db95829cde94f22449591958d1f41bc2805/research/2026-12-11/principia_strepitus/README.md) instead resolves the oscillator response into the BBP layers. It also carries a correction to the finite-period comparison in [PORTARUM](https://github.com/femboy2112/SUCC/blob/e2bc28725de5afa8749b340b4b29de060b24c04e/research/2026-12-11/principia_portarum/README.md). Skipping the first injection loses $`2/15`$ modulo one even at later clocks, since multiplication by 16 preserves that residue.

**Control.** [VACUI COMPRESSI](https://github.com/femboy2112/SUCC/blob/2c7f8354a4dc890f576d8d31e49c59f896ab3179/research/2026-12-11/principia_vacui_compressi/README.md) shifts a Gaussian with variance one half by multiplying by $`16^n`$ and reading modulo one. At fixed harmonic $`h\ne0`$, the absolute Fourier coefficient is $`\exp(-\pi^2 h^2 16^{2n})`$ regardless of its center. The centers zero and π both pass. This detector loses sensitivity to the very difference we need to test.

## What “whiting out” can mean

Draw one clock uniformly from a shell of consecutive times and set $`x=\{U_n\}`$. Draw an independent uniform offset $`u`$ on the circle. Then $`v=\{u+x\}`$ is also uniform for **every** input tape. But if the tape is identically zero then $`v=u`$. The joint pair retains the lock that both separate histograms miss. [VACUI GENERATIONIS · VG-06](https://github.com/femboy2112/SUCC/blob/33a2c9f905919a1748bcc2bd245e52b8656ff821/research/2026-12-11/principia_vacui_generationis/README.md) measures the relation between the offset and a digit of the output after mixing clocks. For the actual source, the completed shift law is essential to interpreting that test.

[ROTATIONIS TERNARIAE](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_rotationis_ternariae/README.md) follows a moving ternary view of the source. [DEALBATIONIS](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-11/principia_dealbationis/README.md) studies the joint 3- and 5-primary views. [RESTITUTIONIS](https://github.com/femboy2112/SUCC/blob/1b6b952fd6c87f6dfff017a1b574b5a2ca09ee80/research/2026-12-12/principia_restitutionis/README.md) extends the analysis to banks indexed by 3, 5, 17, 257 and 65537. The local results concern these specific moving projections. Keeping a cycle label can still recover the clock. Resetting a work register can still leave a relative phase. Neither observation decides the completed real digit law.

## Where the unresolved sign lives

[PERIODORUM · PE-04–07](https://github.com/femboy2112/SUCC/blob/b1f2d18e1ea685400e14bb0f158bfb93e2a5cfde/research/2026-12-11/principia_periodorum/README.md) studies another clock, $`V_0=0`$, $`V_j=(1-i)V_{j-1}+1/j`$. The logarithm series and $`(1-i)^8=16`$ relate $`\operatorname{Im}V_{8N}`$ to $`16^N\pi/4`$ with a vanishing error. It has a different finite history from BBP. Split the phase into a prime component $`R`$ and everything else $`C`$. Write $`e(t)=\exp(2\pi it)`$. Even perfect cancellation of the mean of $`e(R)`$ permits the mean of $`e(R+C)`$ to equal one if $`C=-R`$.

An integration check on overlapping shells rules out the proposed uniformly slow variation of the complements under the stated good-prime conditions. It leaves the conditional implication intact. See the [argument and precise hypotheses](../../docs/PI_NORMALITY_FRONTIER.md). A better probe is to group the actual times by complement phase and bound the prime character **inside** those groups. Shuffling the columns destroys the experiment.

For the original tape write $`W_B(h)=B^{-1}\sum_{n=B}^{2B-1}e(h(U_n+T_n))`$. In increasing order of ambition:

- **R0** asks that the eventual upper limit of $`\operatorname{Re}W_B(1)`$ be strictly below one.
- **R1** asks the same for $`|W_B(1)|`$.
- **Normality** needs $`W_B(h)\to0`$ for every fixed nonzero integer $`h`$. The [proof spine](../../docs/principia/PROOF_SPINE.md) makes this equivalent to **TARGET PS**, a signed distant-pair inequality at one fixed width on the actual carries.

All three remain open. As a control, change only the initial state to $`-\pi/16`$. The completed orbit then stays at zero. A proposed proof using solely the shared forcing and ignoring that initial state would also certify this locked impostor.

[The precise ladder](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [Carries and winding](Authenticated-BBP-and-Selected-Winding.md) · [The separate RH program](The-Riemann-Connection.md)

---

*Part 9 of 10 · ← [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Origin crosswalk](Bookset-Origin-Crosswalk.md) →*
