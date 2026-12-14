# V · What moves when the arithmetic stays fixed?

*Part 7 of 10 · ← [CUCC and the fellowship](Bookset-Vol-IV-CUCC-and-the-Fellowship.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) →*

Draw the integers and every legal edge once. An observer can learn a new edge, change coordinates or train a better instrument without changing which edges exist. [SUBTRACTIONIS](https://github.com/femboy2112/SUCC/blob/52a2dd027713ecda2ae9e6e6a69854c178b26594/research/2026-12-11/principia_subtractionis/README.md) distinguishes the static carrier from the observer's reference and from the history used to prepare a reading.

Consider a signal that rotates once around a circle while the detector rotates with it. Their relative angle is constant. A second detector fixed to the wall reports motion. Before calling the signal stationary, keep the two raw records and the rule that moved one into the other's frame.

## A detector that can be fooled

[RECIPROCITATIS](https://github.com/femboy2112/SUCC/blob/12f88c1d67a5a361a83d28381e6303ab34c78372/research/2026-12-10/principia_reciprocitatis/README.md) compares two readings at a **shared** translated origin. Repeating with independent origins would change the experiment. [COHAERENTIAE](https://github.com/femboy2112/SUCC/blob/30955139734fa5dacb2414a5b06828235e9f790d/research/2026-12-10/principia_cohaerentiae/README.md) asks whether the receiver retains a common phase between successive time bins. In its exponential record model a separation of $`d`$ ticks costs an overlap $`\lambda^d`$. Set $`\lambda=1/2`$ and a perfectly repeating source can look dark at long lag. A credible detector must also recognize a deliberately locked source.

[DISINTEGRATIONIS](https://github.com/femboy2112/SUCC/blob/c53f403c8743b8b7271c04a54a43226409409a04/research/2026-12-09/principia_disintegrationis/README.md) shows why retaining a short source record can radically change the relationship between individual arithmetic channels. For a toy version take two independent fair bits. Reveal only their sum modulo two. Neither individual bit is determined, but each now determines the other. Judge a claim about information **after** specifying who has that record.

### How a kernel measures a discrepancy

Use a circle of circumference one with $`H=-\tfrac12\,d^2/dx^2`$ on the periodic second-order Sobolev domain. Its modes $`e^{2\pi i h x}`$ have energies $`2\pi^2h^2`$. Remove the constant mode before inverting. For a finite signed measure $`\sigma`$ of total mass zero the Green quadratic form is

```math
J(\sigma)=\sum_{h\ne0}\frac{|\widehat\sigma(h)|^2}{2\pi^2h^2}.
```

The summable weights make the expression meaningful even for point masses. For a unit point minus uniform measure the sum is $`1/6`$. For two opposite signed points half a turn apart only odd harmonics remain and $`J=1/2`$. Translating the entire pair changes phases while keeping this number fixed.

[GEMINORUM](https://github.com/femboy2112/SUCC/blob/1609ae455baeb9e15fccdf4cd2310c3ba5b98ed7/research/2026-12-11/principia_geminorum/README.md) resolves the signal into chiral and dyadic contributions. Its counterexample shows why power alone cannot identify phase. [DYADIS](https://github.com/femboy2112/SUCC/blob/354b464a8d806a4deac9db1a2574949e96b0d2a3/research/2026-12-11/principia_dyadis/README.md) supplies a frame for comparing translation and dilation. Translating by one then doubling sends $`x`$ to $`2x+2`$. Reversing the order gives $`2x+1`$. The order is observable.

## What the uncertainty scale means

[INCERTITUDINIS · IN-01](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/README.md) uses a real-line affine representation. In a log-momentum coordinate $`y=\log(|p|/p_*)`$ on either sign branch with $`p_*>0`$, take $`Y=y`$ and $`K=i\,d/dy`$. On smooth compactly supported functions the product rule gives

```math
[K,Y]=iI,\qquad \Delta K\,\Delta Y\ge\tfrac12
```

for normalized states in that core. Measuring the log in base 16 divides the bound by $`\log 16`$. This fixes a dimensionless resolution tradeoff in the declared representation. An SI action unit needs separate calibration. A finite register cannot support this exact commutator, since the trace of a finite commutator is zero.

[INTERIORIS](https://github.com/femboy2112/SUCC/blob/d03cda27656a4f357dfdbef1a32990fbf799df72/research/2026-12-11/principia_interioris/README.md) separates the interpolated field on a finite mesh from between-node details. Finite Green norm does **not** ensure that all generator moments exist. For a point source the positive Green amplitudes decay as $`1/k`$, so weighting their squares by $`k`$ produces a harmonic divergence.

### A curvature that can be calculated

[CURVATURAE · CV-01–02](https://github.com/femboy2112/SUCC/blob/ece554edb9102be76a539e2c1cdfd44ca6de1734/research/2026-12-11/principia_curvaturae/README.md) attenuates amplitudes by $`e^{-tk}`$ for $`t>0`$. Add a unit reference at zero, normalize the resulting squared amplitudes and call their mean mode $`m`$ and variance $`V`$. Differentiating the normalized mean gives $`dm/dt=-2V`$. In the paired preparation the relative phase form is $`d\theta+m\,dx`$ and its curvature is $`-2V\,dt\wedge dx`$, where $`x`$ is an angle in radians. The variance survives a fixed phase change of each coefficient. This measurable curvature alone cannot authenticate the source.

**Local result.** [RECONSTRUCTIONIS](https://github.com/femboy2112/SUCC/blob/4095db342825d0e9cea4557631bb55b6b07fc6a4/research/2026-12-11/principia_reconstructionis/README.md) distinguishes paying once for newly resolved detail from paying repeatedly to verify an old feature. A static lock can be cheap to update and conspicuous on every verification. [FOCALIA](https://github.com/femboy2112/SUCC/blob/14ea34868bc3c0a769d05af8f453e7bc4776c7bc/research/2026-12-11/principia_focalia/README.md) counts focusing crossings in a calibrated plane-wave model. The central observer can continue while neighboring rays focus. The selected crossing-rate limit needed for normality is open.

## Four questions behind the physics names

| Question | What can be checked | What remains to supply |
|---|---|---|
| Which states and generators are allowed? | A Hilbert space, domains, an inner product and a Hamiltonian. | Why those generators describe the intended source. |
| What remains compatible after evolution? | For a fixed projector $`P`$ and finite Hermitian $`H`$, $`[H,P]=0`$ preserves its range under $`e^{-itH}`$. | For a moving projector compare $`P_tU_t`$ with $`U_tP_0`$. |
| Which description moves? | In Schrödinger form evolve the state. In Heisenberg form use $`U_t^*AU_t`$ on the initial state. Both give the same expectation. | Distinguish dimensionless evolution time from a measured clock. |
| Which geometry responds? | Vary a declared metric action with its specified matter, boundary conditions and stress. | Identify the actual arithmetic observable with that stress and justify the dynamics independently. |

In ordinary units with light speed set to one, a candidate gravitational term is $`(16\pi G)^{-1}\int (R-2\Lambda)\sqrt{|\det g|}\,d^dx`$. Boundary terms depend on the variational problem. Here $`R`$ is scalar curvature of the spacetime metric. Substituting the relative phase curvature above would conflate two different objects.

### Reading the model experiments

- [CALORIS](https://github.com/femboy2112/SUCC/blob/361c76b0f8e3e0180b58d201dcc2aba645924403/research/2026-12-11/principia_caloris/README.md) compares horizon regularity and asymptotic flux in a chosen two-dimensional conformal model. [FULMINIS](https://github.com/femboy2112/SUCC/blob/6c458c5d436d23f8e8d791c9792625cdf0e05cf1/research/2026-12-11/principia_fulminis/README.md) studies the meeting of characteristic data in a coupled wave-map model. Arithmetic activation alone specifies neither thermal state nor action.
- [ANGUSTIAE](https://github.com/femboy2112/SUCC/blob/8e1ca57e439e364bb8ead56323f430699832367a/research/2026-12-11/principia_angustiae/README.md) tests the tempting inference that an observer continuing indefinitely must see a vanishing defect. A persistent bright signal can coexist with continuation. A zero mean internal generator also leaves room for nonzero stress.
- [FORMARUM](https://github.com/femboy2112/SUCC/blob/d7eafcce062ec101db53b441f6da2317df2fe720/research/2026-12-11/principia_formarum/README.md) eliminates hidden variables from quadratic histories. [MATRICUM](https://github.com/femboy2112/SUCC/blob/ce2d6b4a9898e0436383ceec98a1487c35a3b84f/research/2026-12-11/principia_matricum/README.md) uses arrival marks to distinguish paths with identical endpoints. [LIMINIS](https://github.com/femboy2112/SUCC/blob/b1bfce97da34cd04b6469236b6e451655814f0a5/research/2026-12-11/principia_liminis/README.md) bounds access when the inverse key is hidden. The separately recovered [MATRICUM ET LIMINIS](https://github.com/femboy2112/SUCC/blob/b851efa3465bdafeb9c3a4719533b99126a77bd7/research/2026-12-11/principia_matricum/README.md) retains an alternative derivation of path forms, suffix records and horizon flux. Compare its ML claims with MT and LI before transferring hypotheses.
- [MOTUS](https://github.com/femboy2112/SUCC/blob/dc379908fbfffc16e64a448be1ce77d65664f628/research/2026-12-11/principia_motus/README.md) assigns drag to a declared interaction. [PRAEPARATIONIS](https://github.com/femboy2112/SUCC/blob/955314cf37ca0778954d87ea6435b0ddb6eb8986/research/2026-12-11/principia_praeparationis/README.md) derives stopping in a fixed-aperture model with nonzero coupling and no incoming waves. Incoming radiation can change future behavior without changing the available local report. [CURVARUM](https://github.com/femboy2112/SUCC/blob/91b4253ac8354fe1fde6961aabb2cc59c22fbd94/research/2026-12-11/principia_curvarum/README.md) tests quadratic and singular-cubic encodings. Matching low moments can still miss a digit-scale correlation.
- [NEXUUM](https://github.com/femboy2112/SUCC/blob/73540c3617b7f64bac4c5cb4ce04d70680d9dba7/research/2026-12-11/principia_nexuum/README.md) separates entropy from stored energy. For independent flags with equal energy gap, probabilities $`p_j=1/(j\log^2 j)`$ for $`j\ge3`$ have finite sum but divergent total binary entropy. This uses unlimited registers. [MASSAE](https://github.com/femboy2112/SUCC/blob/ac549ef3ee83104654c86c4ace22a9eafffa547d/research/2026-12-11/principia_massae/README.md) asks which mechanical couplings instead give a genuine change of effective inertia.
- [VINCULORUM](https://github.com/femboy2112/SUCC/blob/6020440a225657afdccd1324868510312443ead0/research/2026-12-11/principia_vinculorum/README.md) and [PARALLAXEOS](https://github.com/femboy2112/SUCC/blob/e09fc2fb0ff8afeaa13107ba023ae895b5cbb733/research/2026-12-11/principia_parallaxeos/README.md) recover clock information using distinct banks of prime records. A tiny real remainder can still carry exact residue distinctions. Two ways to decode a shared history supply a consistency test, with only one history sampled.

## Does the record move with the observer?

Picture a moving line in a plane. A vector can have zero velocity along that line and still slip off it as the line turns. Conversely, a rotation inside a fixed plane keeps the vector in the plane but changes what it encodes. A compatibility test must check **both** the motion of the allowed subspace and the evolution inside it.

For a time-dependent isometric encoding $`W`$, compare the larger generator $`H`$ with the intended generator $`K`$ through

```math
D=HW-WK-i\hbar\dot W.
```

Integrating the operator norm of this discrepancy and dividing by $`\hbar`$ bounds the final encoding error. The [finite transport proof](../../docs/GEOMETRY_FRONTIER.md) then tests how far a realization must move across arithmetic clocks. A change of coordinates alone can leave the entire arithmetic tape intact.

## Where did the pulse go?

Imagine three seats in a circle. A pulse moves one seat per tick, and only the first seat is visible. The pulse disappears for two ticks and then comes back. Now put the seats along an infinite street. The same two blank readings can precede an entirely different future.

[SEMICONDUCTORUM](https://github.com/femboy2112/SUCC/blob/9518819a25a01a21aa40cdfd87ce45197d508fae/research/2026-12-12/principia_semiconductorum/README.md) turns the question into a test of unitary motion with a finite hidden space. Send a pulse in and collect each part the first time it comes out. The sum of the returned squared amplitudes equals the amount that went in. Count each part once for every tick it spent inside, then sum over a full orthonormal set of input directions. The result is exactly the number of hidden dimensions that can be reached. With the three seats the pulse visits two hidden ones, so the weighted answer is two. The [proof and timing examples](../../docs/GEOMETRY_FRONTIER.md#what-a-finite-hidden-sector-has-to-return) explain why a very weak coupling can still hide the return for a long time.

Four circuit comparisons help keep the questions separate.

- An **arithmetic gate** can pass one ternary signal while blocking another. The parity word sets the gate. Repeating a measurement and taking another step can give different answers.
- A **transformer** preserves a chosen pairing only with the corresponding change of the dual variable. A faithful Yoneda description alone does not supply this calibration.
- An **inductor** describes the low-frequency response of a specified rotor model. The [same response test](../../docs/PI_NORMALITY_FRONTIER.md#testing-the-selected-source-at-one-real-frequency) still needs a decay estimate on the actual digits of π.
- A **threshold store** can tell when the total width in a Borwein integral crosses one. Equal total width can give different readings. The whole distribution matters.

The comparisons specify which measurement is being made. Turning them into a physical identification would require a physical model and evidence.

## Is it safe to forget a label?

Suppose you see only remainders modulo three. Start with 7, 15 and 23. They have different remainders. After one shortened Collatz step they become 11, 23 and 35. All three now read 2 modulo three. They continue to match for two more steps, reaching 26, 53 and 80.

Now watch the next two parity bits. You get even–odd, odd–even and even–even. The labels return. A summary designed only for the ternary report would have merged three states that a later experiment can distinguish. [DAEMONIS](https://github.com/femboy2112/SUCC/blob/c93b1ae97bf5c2b9ce8ee585e2401bd8435935fa/research/2026-12-12/principia_daemonis/README.md) shows how to make the delay arbitrarily long by choosing larger starting numbers. The [general calculation](../../docs/COLLATZ_FRONTIER.md#how-long-a-ternary-label-can-disappear) gives the exact number of bits required.

Three quantities need different experiments. How much uncertainty did the observer discard? How much of the signal is still visible? How much physical energy reached a bath? A reversible change of coordinates can hide a signal from one detector without erasing its record. Even a bath that looks random can be correlated with the information it receives. The [packing rule and bath example](../../docs/CUCC.md#safe-forgetting-under-a-declared-family-of-future-tests) explain why that initial correlation matters.

## Connectivity as a test

[DIFFUSIONIS](https://github.com/femboy2112/SUCC/blob/7d4d9e4143469e3ef26cefecb8fe4c312ba0f4da/research/2026-12-11/principia_diffusionis/README.md) asks how much of a selected record can be matched to a different predecessor with the same future suffix. [CONNECTIVITATIS](https://github.com/femboy2112/SUCC/blob/e7ad3c343663f4cfc2f9a7dbd9bf0dfb698b430d/research/2026-12-11/principia_connectivitatis/README.md) limits the lag allowed for the match. A graph may contain every possible edge while the selected path repeatedly uses one. Count actual unmatched records at each declared depth and lag. The required large-shell control is **open**.

This is where the ER=EPR analogy earns its keep as a question. Can one specify a causal path, a joint state, and a rule transporting the **same** information through both descriptions? Entangled records alone provide no traversable connection. A solution of one designed classical model supplies no general quantum-gravity identification.

## Main XXX · The returning carrier

Main XXX adds two finite action packets and a full model program on the PONTIS bridge. The canonical account of the bridge is the new [EHHS/PONTIS frontier](../../docs/EHHS_PONTIS_FRONTIER.md). Statuses below follow the [Main XXX claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md), which corrects several donor headings without editing the donors.

### How many bits does it cost to come back?

[ACTIONIS · AC-01–02](https://github.com/femboy2112/SUCC/blob/2b4c3c8f533449f3816327ef8654efa971f0da4f/research/2026-12-12/principia_actionis/README.md) follows a family of positive seeds that share a binary prefix and differ by a hidden tag $`h`$ with $`0\le h<3^k`$. A ternary snapshot recovers part of the tag. The remaining $`d`$ candidates must be separated by later parity bits. The exact minimum worst-case number of bits is $`m=\lceil\log_2 d\rceil`$. The chronological stopping rule achieves the expected cost

```math
A_{\mathrm{avg}}(d)=m-\frac{2^m-d}{d},
```

which no binary decision tree with unit query cost can beat when the $`d`$ candidates are equally likely. **PROVED LOCAL.** For the all-odd word, $`t\le k`$ odd steps need exactly $`\lceil t\log_2 3\rceil`$ further bits. This is the exact price of switching from a ternary to a binary reading. AC-04 builds a coherent version of the channel. Its interference test is decisive only inside that formal register model, for $`M\ge2`$ or at full recovery. It is not a physical ER=EPR experiment.

### A curvature you can count

[CURVATURAE · CV-01–05](https://github.com/femboy2112/SUCC/blob/bef045fda892a0ee01c443cf7ab093942cd71867/research/2026-12-12/principia_curvaturae/README.md) asks whether two arithmetic gates commute. Take $`f(x)=2x`$ and $`g(x)=3x+1`$. Their slopes commute, but $`f(g(x))-g(f(x))=1`$. CV-02 calls this unit the curvature $`\kappa`$ of the square. Spread the mismatch over the four edges with unit weights and the least residual action is $`1/30`$. Insist on integer vertices and the action is at least $`1/2`$, achieved by a single top-edge residual of $`-1`$. The ratio is 15. **PROVED LOCAL.** It is an integrality gap under a chosen norm, not a measured quantum of energy. CURVATURAE #914 shares its directory name with #872 above, so cite it as `2026-12-12/principia_curvaturae CV-02`.

### The EHHS chain

The Einstein–Hilbert–Heisenberg–Schrödinger (EHHS) program runs on the native PONTIS bridge. Four packets supply it: [QUADRATURAE #915](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/README.md) (PH, EP, RP, PC, HM, BR), [PONTIS DYNAMICA #925](https://github.com/femboy2112/SUCC/blob/ae37afec6973b83a1ea911f36b86667e0f7a262e/research/2026-12-13/principia_pontis_dynamica/README.md) (PD, PV), [UNITATIS #926](https://github.com/femboy2112/SUCC/blob/3ee66a92004376afe1f8f34f164a6632ba316140/research/2026-12-14/principia_unitatis_cucc/README.md) (NS, UR, FW, UL, UT, QI, RE) and REDITUS XP. Each arrow below is a separate construction under stated hypotheses:

1. original marked arithmetic history;
2. Haar residual;
3. local covariant matter;
4. HHI quantum preparation on a fixed background;
5. mean stress;
6. nonlinear Einstein evolution;
7. quantum noise;
8. constrained geometric response.

No arrow identifies a classical metric with a quantum state, an information quantity with a gravitational one, or the arithmetic with a choice of physical units. The [chain table](../../docs/EHHS_PONTIS_FRONTIER.md) lists, for each arrow, where it is built and what it does not supply.

### The one number every physical conclusion needs

The arithmetic enters the physics through one scalar, $`W_E f(c)`$. Here $`W_E`$ is the source weight of positive seeds whose accelerated odd Collatz history never repeats. Every weight is positive, so $`W_E>0`$ holds exactly when such a history exists. That would be a Collatz counterexample. Under the Collatz conjecture $`W_E=0`$.

**Rule.** Every nonzero PD, PV or RP physical conclusion is conditional on $`W_E f(c)>0`$, and is vacuous under Collatz. This covers PD-03's dust, PD-04's trapping, PD-06's and PV-03's divergences, and RP-04's and RP-07's separations. The audit reads the words "actual" and "authentic" in the PD-06 and PV-03 headings as "conditional on $`W_E f(c)>0`$". The scattering calculations, response operators and finite phase codes do not depend on $`W_E`$ and stay meaningful. No finite experiment with invented labels can supply a witness. A bounded-variance remark such as RP-07's is an equivalent reformulation, not a physics test of Collatz.

### Can a flywheel cancel noise?

The intuition is that the bridge's returning wave stores fluctuations and hands them back averaged. [REDITUS XP](../../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md) tests it on the fixed native exterior with one massive species, the HHI thermal reference and linear time-invariant passive couplings. The reservoir is a lossless all-pass delay line with a Herglotz memory kernel (XP-06, PROVED).

| Reading of the hypothesis | Verdict | Where |
|---|---|---|
| The ledger is retained | **PROVED** for the lossless return | XP-02, XP-06, XP-07 |
| Excess noise is cancelled | **REFUTED** within scope | XP-07, XP-12 |
| Same-channel signal-to-noise rises | **REFUTED** | XP-10, XP-12, XP-13 |
| One observable's variance drops | **Survives only at a stated cost** | XP-13 interference nodes, XP-12 lossy export |
| Delay and dispersion | **Survive** | XP-04, XP-05 |

The cost in the fourth row is concrete. Natively, an observable placed at a node of its own standing wave sees less variance: 0.113 against 1 in the numerical example. It pays with spatial redistribution, unchanged period mean, no signal-to-noise gain and exact blindness at zero frequency, since $`R(0)=-1`$. Non-natively, a lossy coupling exports the excess to a bath and gains no signal-to-noise either. The adversarial controls are in §4 of the [XP manuscript](../../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md), the lossy and interference routes in §4b and the scoped verdict in §5. Withdrawn claims stay visible there.

### When does the wave come back?

[`principia_unitatis_cucc` NS-03](../../research/2026-12-14/principia_unitatis_cucc/NATIVE_RETURN_SPECTRUM.md) proves the Wigner-delay asymptotic

```math
\delta'(k)=2\log(2k/B)+o(1).
```

REDITUS derived the same statement blind, as XP-C1, and could not close it. The status is recorded exactly: **proved in UNITATIS NS-03; disclosed proof, one same-model audit: sound with caveats.** XP-C1 stays labelled CONJECTURE in REDITUS. The [reconciliation](../../research/2026-12-14/principia_reditus/RECONCILIATION.md) found no contradiction between the two packets.

The other UNITATIS families carry these readings.

- [UR-13–17](../../research/2026-12-14/principia_unitatis_cucc/TWO_WINDOW_RESPONSE.md): a fixed sphere sees half and then the full charge. This is a first-variation statement with no nonlinear remainder control, and it is nontrivial only if $`W_E f(c)>0`$.
- [UL-05](../../research/2026-12-14/principia_unitatis_cucc/GENERALIZED_ENTROPY_LEDGER.md) has a **gap**. The transfer of RP-02 to every angular mode is asserted, not written, so UL-05 is CONDITIONAL on it.
- [RE-01–04](../../research/2026-12-14/principia_unitatis_cucc/RELATIONAL_ER_EPR.md) reconstruct a one-quantum-per-wing state from paired curvature covariances. This is matter-mode state tomography in fixed-background linear response. It is **not** ER=EPR: there is no geometric connection, traversability or topology.

### What is not claimed

No packet in this family claims a self-consistent semiclassical solution, a gravitational mass calibration, physical ER=EPR, traversability or quantum gravity. Gravity is not quantized anywhere. Curvature covariances are rescaled matter covariances in linear response. The open proof obligations, starting with the second variation and the nonlinear remainder over Killing time of order $`2\log N`$, are listed in §7 of the [frontier](../../docs/EHHS_PONTIS_FRONTIER.md).

[Geometry and proof boundaries](../../docs/GEOMETRY_FRONTIER.md) · [Observational General Relativity](Observational-General-Relativity.md) · [The Gamma operator](The-Gamma-Operator-and-ER-EPR.md)

---

*Part 7 of 10 · ← [CUCC and the fellowship](Bookset-Vol-IV-CUCC-and-the-Fellowship.md) · [Contents](The-Complete-PRINCIPIA-Bookset.md) · [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) →*
