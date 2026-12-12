# PRINCIPIA STREPITUS · From a Gaussian vacuum to the BBP digits

**Research branch on Main XXVIII · 2026-12-11 · Local proofs, unreviewed.** The Gaussian route reaches an exact formula, a response that can be resolved into individual BBP terms, and a program that certifies every finite prefix of $\pi$. **Base-16 normality of $\pi$ remains open here.** There is now a way to pinpoint what a Gaussian limit leaves undetermined, even for the genuine rational source.

## Start with the oscillator

The vacuum has position density proportional to $e^{-x^2}$. Leave its normalization unknown. Couple a reference level to the origin in a second, gapped oscillator channel, with real strength $u$. Let $E(u)$ be the lowest energy. The [Green solution](GAUSSIAN.md) gives

$$
 E''(0)=-2\int_0^\infty e^{-x^2}\,dx,\qquad
 \frac{[E''(0)]^2}{16}=\frac{\pi}{16}
 =\sum_{k=0}^\infty 16^{-k-1}
 \left(\frac4{8k+1}-\frac2{8k+4}-\frac1{8k+5}-\frac1{8k+6}\right).
$$

The strongest part is the equality **before summing the layers**. Two half-line Gaussian integrals give a positive measure on paths. Sorting the two coordinates gives the disk integral. A [reversible exchange](FOLD.md) of two explicit regions converts the disk to a positive BBP density. A marked partition then identifies each path's contribution. Mask any set of layers and the resulting integral equals the corresponding subseries. The oscillator Hamiltonian needs no BBP coefficients. The readout contains the choice of base and the four-pole arithmetic.

The [second realization](VACUUM.md) puts that arithmetic inside the Hamiltonian. Its energy curvature is $-\pi/8$ in its own units. Its passive fair signs have the same distribution even if we change the gaps. The response to a field detects the change. A single gate fault can become visible in a two-digit window while remaining exponentially faint in the total energy.

The [certified calculation](gaussian.json) agrees through **160 hex digits counting the leading 3**, using direct Taylor integration with outward rounding and a separate four-pole recurrence. The first 32 digits are

$$
 \mathtt{3.243F6A8885A308D313198A2E0370734}_{16}.
$$

The proof in ST21 establishes termination for every requested length. It makes no claim about the statistical frequencies of the digits. The [common-seed tape program](LAMINA.md) also gives a pathwise route. Two streams can each be iid uniform while their signed difference, with sparse carries, converges to exactly the same number. The last nonzero carry has infinite expected date despite finitely many carries almost surely.

## The Gaussian limit and the information it retains

Take the exact split BBP acceptance circuit. At depth $n$, put one independent continuation in each still-undecided hex cell. Write $C_n$ for the integer count of successes, $Z_n=C_n-{\bf E}C_n$ and $\sigma_n^2=\operatorname{Var}(C_n)$. Then for **every sufficiently large depth** of either split design,

$$
 \sigma_n^2\gg\log\log n,\qquad
 Z_n/\sigma_n\ \Longrightarrow\ \mathcal N(0,1).
$$

The [all-depth proof](RESONANCE.md) uses incompatible small remainders at two clocks a prime apart, modulo that prime and modulo 7. It gives a local limit theorem. No digit randomness or unproved multiplicative-order assumption enters. [Short-window estimates](BOUNDARY.md) give linear mean variance on every polynomial-length window, also in the unsplit four-pole layout.

Now move the frequency of the **same experiment** to a reciprocal lattice point. For bounded $u$ and integer $h$,

$$
 {\bf E}\exp\!\left(i(2\pi h+u/\sigma_n)Z_n\right)
 =\exp(-2\pi i h\,16^n\pi/16)
 \big(\exp(-u^2/2)+O_u(1/\sigma_n)\big).
$$

At $u=0$ the phase is exact. A Gaussian envelope is compatible with a locked phase, a uniformly wandering phase, or any other behavior of the centers. ST18 constructs calibrated terminating and normal controls with the same limiting envelope. Those controls change a specified gap in later rows. They refute an inference from Gaussian statistics, leaving the literal four poles to be analyzed.

The [diagonal theorem](DIAGONAL.md) makes a second trap explicit. Reuse **one** Gaussian draw to perturb the rational approximations by less than $16^{-n}$. It is possible for every fixed digit to stabilize correctly and for the advancing digit stream to be normal almost surely even with target zero. If the angular error after scaling by $16^n$ instead tends to zero in density, normality of the advancing tape and of the target are equivalent. The proof includes carries. The actual unperturbed BBP program passes this precision condition.

## Claim ledger and proof dependencies

These are status labels within this packet. They do not promote the canonical ledger or claim historical priority.

| Result | Domain and status | Adversarial check or missing dependency |
|---|---|---|
| [ST1–4](FOLD.md) | Proved a.e. for uniform input. Minimum moved mass $\log\sqrt2$ for the folded exchange. Invertible ranking and rational prefixes. | Omitting the exchange changes 445 of 1,521 exact trials. |
| [ST5–9](TRIAD.md) | Proved for independent measurement tapes. Pairwise iid streams, joint Pearson divergence equal to half the Green energy, exact chronological lag. | Every pair passes with a frozen source. Optimal raw coupling for the original reports gives agreement on the whole infinite stream with probability at least $631/648$. |
| [ST10](MICROSCOPE.md) | Proved for prescribed phases. One sample per date, consistent signed coincidence statistic up to $B^{2-\epsilon}$ bins. | Critical quadratic grids can have no collisions. Keeping the diagonal adds $m/B$. |
| [ST11–14](BOUNDARY.md) | Proved for literal clocks. Short-window mean variance, gap from perfect alignment of unsplit layer characters, sharp log-frequency exponent and prefix costs. | Near-exponential lcm frequencies can realign most layers. A phase average differs from the phase of a sum. |
| [ST15–18](RESONANCE.md) | Proved for the specified split cells and independent continuations. All-depth local Gaussian law, selected momentum lower bound and surviving signed resonance. | Two rival tail laws with the same Gaussian limit. Unsplitting destroys the pointwise CRT proof. |
| [ST19–22](GAUSSIAN.md) | Proved in the contact model, conditional on the stated apparatus. Exact masked Gaussian response and certified output for every finite request. | A varying gain can select a terminating number. Physical realization unverified. |
| [ST23–24](APERTURE.md) | Proved for finite-energy packets. Constant visibility of a fixed nonzero harmonic under the wrapped position test costs kinetic energy of order $256^n$. | A classical shared reference changes the experiment. The relative-momentum bound includes entangled wavefunctions. |
| [ST25–26](DIAGONAL.md) | Proved for every prescribed sequence, sample-wise outside a sequence-dependent null set. Normal moving readout and a transfer theorem at finer precision. | Adaptive offsets can erase every observation. |
| [VC1–6](VACUUM.md) | Proved in a designed array. Identifiability and sharp orders of fault-detection costs for specified observation channels. | Two level means fix the stationary integer code. Loosening the code permits arbitrary computable completions in a small interval. |
| [LM1–5](LAMINA.md) | Proved for the common-seed transducer. Read costs, state lower bound, heavy final correction time and one-seed fluctuation theorem. | An orbit missing 14 digits can have the normal variance rate and a Gaussian limit. |
| [PIN1–5](PIN.md) | Proved on actual rational clocks. Almost a clockful of entropy and average squared bias $O_u(1/B)$ for a family of $\gg B$ character products containing the desired orientation. | The exceptional product may absorb the available budget. A changed initial seed attains this obstruction. |
| [Abel estimate](FRONTIER.md) | Proved for the original forcing. Raw-to-completed primitive norm cost $O(\sqrt{\log B}/B)$ at Abel scale $B$. Sharp worst-case cost for one shared ternary mark. | The lower control varies odd rational seeds. The upper bound also covers zero. |
| Selected-source cancellation | **OPEN** for $\pi$. | Neither a Gaussian limit, a Galois trace, a complete period nor a small average over a family bounds the one selected mode. |

**A concrete remaining test.** In PIN5 use the literal zero seed and the near-unit band. Estimate the bias of the particular integer vector $(16u,-u,0,\ldots)$ for each fixed nonzero $u$. It has zero weighted index but ordinary sum $15u$. It thereby cancels the drifting mask and retains the completed phase at frequency $15u$ up to a controlled error. Proving $o(1)$ for this member would give base-16 normality by PIN3–4. The bound on average bias and the locked-seed control explain exactly why the existing estimate cannot be substituted. ST17 gives an independent way to *measure* the same obstruction at its reciprocal peak.

## Lineage and interpretation

The author’s Gaussian and vacuum proposal, the supplied Monte Carlo discussion, and available recent conversation context on the fellowship, shared causal references and selected versus observational noise motivate the questions. Concurrent unpublished conversations were not treated as evidence. The repository is the source for its mathematical conventions.

- [Main proof spine](../../../docs/principia/PROOF_SPINE.md) and [frontier contract](../../../docs/PI_FRONTIER_CONTRACT.md) fix the positive tail and original seed. [Historical reflection](../../2026-12-06/interferentia_reflected_half_density/REFLECTION.md) and [random-norm work](../../2026-11-15/bbp_random_norm_weaving/THEOREMS.md) precede the reversible construction.
- The older [#877](https://github.com/femboy2112/SUCC/pull/877) through [#880](https://github.com/femboy2112/SUCC/pull/880) context motivates preserving input marks, order and an actual selected path. We import no Collatz conclusion. [FRONTIER](FRONTIER.md) tracks #887–892, the pure three-way sector, finite-aperture traps, operator instructions and Abel transport. Here the programmable fellowship means unbounded integer storage with guarded instructions. A fixed FPGA and a natural physical vacuum are separate hypotheses.
- [#893](https://github.com/femboy2112/SUCC/pull/893) supplies the adjacent lottery. [#894](https://github.com/femboy2112/SUCC/pull/894) supplies the merged layout, independent replicas, trace controls and fixed-shell optimum. [#895](https://github.com/femboy2112/SUCC/pull/895) supplies the marked determinant and momentum relation. [#896](https://github.com/femboy2112/SUCC/pull/896) analyzes Gaussian squeezing and the center. These are concurrent results, with shared ancestry detailed in the [validation notes](VALIDATION.md).
- Classical inputs include the [BBP paper](https://doi.org/10.1090/S0025-5718-97-00856-9), [Bailey–Crandall](https://www.davidhbailey.com/dhbpapers/baicran.pdf) and standard probability, Fourier and operator methods. The quarter-disk estimator differs from Buffon's needle. Uniform positive integers on an infinite range do not form a probability law. Coprime sampling needs a limiting box or an explicit profinite law. No spigot complexity claim from the prompt is used.
- Fresh independent vacuum readouts are model assumptions. Real homodyne acquisition can involve temporal correlation, apparatus noise and side information, as in [Gehring et al.](https://doi.org/10.1038/s41467-020-20813-w). There is no measured hardware claim, quantum speedup, or derivation of a spacetime field equation here.

See [VALIDATION](VALIDATION.md) for executable receipts, version pins and skipped coverage.
