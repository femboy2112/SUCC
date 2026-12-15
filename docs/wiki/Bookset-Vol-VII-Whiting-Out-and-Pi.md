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

[PERIODORUM · PE-04–07](https://github.com/femboy2112/SUCC/blob/b1f2d18e1ea685400e14bb0f158bfb93e2a5cfde/research/2026-12-11/principia_periodorum/README.md) studies another clock, $`V_0=0`$, $`V_j=(1-i)V_{j-1}+1/j`$. The logarithm series and $`(1-i)^8=16`$ relate $`\mathrm{Im}\,V_{8N}`$ to $`16^N\pi/4`$ with a vanishing error. It has a different finite history from BBP. Split the phase into a prime component $`R`$ and everything else $`C`$. Write $`e(t)=\exp(2\pi it)`$. Even perfect cancellation of the mean of $`e(R)`$ permits the mean of $`e(R+C)`$ to equal one if $`C=-R`$.

An integration check on overlapping shells rules out the proposed uniformly slow variation of the complements under the stated good-prime conditions. It leaves the conditional implication intact. See the [argument and precise hypotheses](../../docs/PI_NORMALITY_FRONTIER.md). A better probe is to group the actual times by complement phase and bound the prime character **inside** those groups. Shuffling the columns destroys the experiment.

For the original tape write $`W_B(h)=B^{-1}\sum_{n=B}^{2B-1}e(h(U_n+T_n))`$. In increasing order of ambition:

- **R0** asks that the eventual upper limit of $`\mathrm{Re}\,W_B(1)`$ be strictly below one.
- **R1** asks the same for $`|W_B(1)|`$.
- **Normality** needs $`W_B(h)\to0`$ for every fixed nonzero integer $`h`$. The [proof spine](../../docs/principia/PROOF_SPINE.md) makes this equivalent to **TARGET PS**, a signed distant-pair inequality at one fixed width on the actual carries.

All three remain open. As a control, change only the initial state to $`-\pi/16`$. The completed orbit then stays at zero. A proposed proof using solely the shared forcing and ignoring that initial state would also certify this locked impostor.

## Main XXX · Where the zero seed must enter

**π base-16 normality, TARGET PS, R1, R0 and the digit-change density (CH) remain open.** Main XXX supplies no cancellation (Weyl-sum or density) estimate for the selected source; its only source-specific estimate, XB-03, is a conditional anti-locking bound that is linear in $`n`$. It adds five BBP donors, new GANDALF instruments, the UNITATIS UK results and the REDITUS XB track. The full account is the [Main XXX section of the π frontier](../../docs/PI_NORMALITY_FRONTIER.md#main-xxx-the-returning-carrier-2026-12-14). Every donor is read with the corrections of the [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md).

### Five new instruments

- [FIBONACCII RECURSIVA #916](https://github.com/femboy2112/SUCC/blob/65e66262f6e496cab727d37e60b60adb78efdd51/research/2026-12-12/principia_fibonacci_recursiva/README.md) builds the positive integers into a binary tree from the golden Beatty sequences $`\lfloor\varphi n\rfloor`$ and $`\lfloor\varphi^2 n\rfloor`$. **PROVED LOCAL**, with classical ingredients. Its whitening is exponentially fast, and exact only in the limit. No selected BBP or Collatz result follows.
- [VACUI #917](https://github.com/femboy2112/SUCC/blob/84d729ca72460899bccf0680da9e198f5a826c5b/research/2026-12-12/principia_vacui/README.md) proves a sharp horizon for residues of the normalized zeta law. **PROVED LOCAL** for that reference ensemble. It is not a BBP branch law.
- [HOLOGRAPHIAE BBP #918](https://github.com/femboy2112/SUCC/blob/309df323dabecf00ed4643fda62546359dd4a704/research/2026-12-12/principia_holographiae_bbp/README.md) reads the literal source on prime-square rails. HB-06 gives a sufficient target for normality. **Criterion**; decay OPEN. Its wrong-anchor control keeps every rail label and still locks.
- [TRANSDUCTIONIS BBP #919](https://github.com/femboy2112/SUCC/blob/855162e4abd69ce94cb12f7254c7fe6dd643e243/research/2026-12-12/principia_transductionis_bbp/README.md) proves that π is base-16 normal iff an energy-constrained channel distance to vacuum tends to zero (TD-04). **Criterion**; the selected limit is OPEN. **Erratum:** the receipt value `certified_upper.E16` at $`B=16384`$ is too small by a factor of 100. The rerun value is about 0.0415016 ([errata file](../../docs/integration/main_xxx/errata/transductionis_channel_probe_rerun.json)). TD-04 is unaffected.
- [BIFURCATIONIS BBP #920](https://github.com/femboy2112/SUCC/blob/eafa75be03a352ba46570e948f130fc0d3fc2f5c/research/2026-12-12/principia_bifurcationis_bbp/README.md) splits each tick into two zero-seeded half-clocks, $`V_k=4V_{k-1}+a_k`$ with $`V_{2n}=U_n`$. **PROVED LOCAL.** BF-05 is a criterion with explicit constants; decay OPEN.

### The localized obstruction

[`principia_gandalf` GA-19–22](../../research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md) settle every transverse direction of the joint prime-rail reading. The audit reads them as **PROVED LOCAL conditional on the imported Bourgain–Chang theorem and PE-05/06**, not as unconditional. What remains is one statement:

> The authentic prime-complement CUCC diagonal must cancel on the actual zero-seeded chronology.

This is equivalent to selected equidistribution (GA-22). It is a restatement, not progress. Three same-forcing wrong-origin controls keep the prime rails and lock this diagonal: GA-24, HB-06 and TD-07. Any proof must therefore use the zero origin itself. **OPEN.**

### REDITUS XB: what the zero seed can and cannot buy

[REDITUS XB](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) asks where source-specific information can enter. Notation: $`\alpha=\pi/16`$, $`U_0=0`$, $`U_n=16U_{n-1}+r_n`$.

- **XB-01, seed-blindness (BOUNDARY; PROVED).** Any statement that survives $`U_n\mapsto U_n+16^nc`$ holds at every seed. That includes the recurrence, the completion identity, tail bounds and digit extraction. Finite observational data cannot certify normality. This generalizes the locked impostor $`-\pi/16`$ above.
- **XB-02, rational mutations are harmless (PROVED / PROVED-FINITE).** A fixed rational shift of the seed transports the Green energy exactly. The tent law cancels for $`\alpha+c`$ at every fixed $`q`$ iff it cancels for $`\alpha`$.
- **XB-03, anti-locking (CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020).** Every $`P`$-periodic stretch of hexadecimal digits of $`\pi/16`$ that starts after position $`n\ge1`$ has length

  ```math
  k_n^{(P)}<41n+42P-41 ,
  ```

  using $`\mu(\pi)\le7.103205334137`$. This bound holds at the literal seed and fails for the coherent seed $`-\alpha`$. It is Mahler's theorem restricted to special denominators, and it uses the BBP chronology only through $`16\alpha=\pi`$. The bound is linear in $`n`$, and the qualifier matters: the literal orbit is fully $`1/256`$-locked on $`[100,4300)`$ to a target of period 4302.
- **XB-04 (PROVED; imports named).** Normality implies lock depth $`o(n)`$, and $`o(n)`$ is sharp. No bound on the irrationality measure can force the period-one lock rate below one: Shallit's number has measure 2 and rate 1.
- **XB-05, the wall (BOUNDARY).** For every $`N`$ there is a same-forcing control that agrees with the first $`N`$ digits, satisfies XB-03 and still collapses the resonant diagonal. Bounded lock depth would exclude collapse, but locks that grow however slowly are compatible with it. The missing input is a **density** statement such as (CH), which is OPEN.

### UNITATIS UK, with corrections

[`principia_unitatis_cucc` UK-1–3](../../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md) are DISCLOSED. UK-1 bounds polynomial models of the prime phases. It is conditional on Bourgain–Chang and holds for every seed, so it is **not source-specific**. UK-3's rational seeds keep the whole good-prime bank, but they depend on the shell. They are near-coherent locks that violate XB-03 for $`B\ge22`$, not fixed rational mutations. UK-2 and XB-05 agree on the next test: use the exact zero anchor to bound a density of departures from a locked phase.

### Status after Main XXX

| Statement | Status |
|---|---|
| π base-16 normality; TARGET PS; R1; R0; (CH) | **OPEN** |
| Cancellation of the CUCC diagonal on the zero-seeded chronology | **OPEN**; equivalent to selected equidistribution |
| TD-04, HB-06, BF-05 | Criteria or sufficient targets, not progress |
| XB-01, XB-05 | BOUNDARY |
| XB-03 | CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020 |
| UK-1 | DISCLOSED; conditional on Bourgain–Chang; not source-specific |

**RH.** The Riemann hypothesis is a separate program. An external Lean proof by Alpöge (2026-11-20) is certified by the Lean FRO and the Mathlib Initiative. It has not been refereed in human form, and SUCC did not replay it. SUCC's own `RH_PROVED` stays NO ([status](../../docs/RH_HANDOFF.md#external-rh-status-checked-2026-12-14)).

## Main XXXI · The genuine BBP orbit, matched to π

Main XXXI's π content is the BBP strand of [PONTIS EX CUCC #929](https://github.com/femboy2112/SUCC/blob/49251839c47315893104befffb5d7512a16be336/research/2026-12-14/principia_gammae/README.md) (prefixes DI, DS, PU, LA, CJ). Its central result, DI-05, derives the genuine four-pole BBP source orbit and proves it **equidistribution-equivalent** to the true π base-16 digit orbit — with no zero positions and no random digits used. DI-04 gives the exact normality criterion as a cofinal $`D_{N,L}/L\to0`$; PU, LA and DS give primary prime-rail mixing with high/low band cancellation and a middle-band wall. All **PROVED LOCAL**, and all **criteria**.

The wall is unchanged. The required Weyl decay — the source-matched entropy debt (CH) for the literal BBP source (DI-07) — is **OPEN**, and the joint four-pole carry/complement cancellation across the poles, distinct from per-rail mixing (the PU/LA middle band), is **OPEN**. The caution is kept exactly: no normality is claimed, and none is inferred from marginal mixing, reference entropy or affinity (the $`a\,\mathrm{Haar}+(1-a)\delta_0`$ control kills "affinity implies normal"). Base-16 normality implies base-2 only. π base-16 normality stays **OPEN**.

[The precise ladder](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [Carries and winding](Authenticated-BBP-and-Selected-Winding.md) · [The separate RH program](The-Riemann-Connection.md)

---

*Part 9 of 10 · ← [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Origin crosswalk](Bookset-Origin-Crosswalk.md) →*
