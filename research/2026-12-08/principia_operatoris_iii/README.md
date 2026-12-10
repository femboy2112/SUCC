# PRINCIPIA OPERATORIS III — Quantum Action of the Oily–Macaroni Seam

**The Oily seam has a measurable, dimensionless action scale.** Hold the $m$ positive lag labels fixed while the native clock $n$ advances, and put $r=m+2$. Let $H(n,n+1)$ be the affinity of the two adjacent normalized positive BBP tail laws, with both observed in the same source coordinate. The laws themselves determine

$$
 \hbar_{\mathrm{OM}}:=\frac{1}{8\lim_{n\to\infty}n^2(1-H(n,n+1))}
 =\frac{1}{m+2}.
$$

In the limiting Gamma dilation experiment the same number is the minimum one-observation relative variance for unbiased estimation of scale. In the positive amplitude it is also the coefficient in $[D/r,Q/r]=-i(Q/r)/r$. The choice of dimensionless observables matters. Clock affinity gives this normalization an operational interpretation. The two raw clocks exist before a preparation phase or a finite rotor resolution is chosen. [Native-clock derivation](AFFINE_SEAM.md) · [Quantum metrology](WEYL_METROLOGY.md)

**The same rank sets the spectral threshold.** For the native mixed-lag mass $Z_n$, the exponent in $Z_n\asymp n^{-r}$ is $r=1/\hbar_{\rm OM}$. A phase probe resolves an order-one moving profile at frequency of order $B^r$ on the shell $B\le n<2B$. A single fixed unit lag therefore gives both $\hbar_{\rm OM}=1/3$ and the critical amplification $32B^3$. The paper proves the connection for every fixed lag list and gives the corresponding signed normality test. [Rank and action theorem](RANK_AND_ACTION.md)

The causal source is the positive Oily–Macaroni representation of the authentic four-lane BBP tail. The observer can measure a coordinate, a grade, its resolved loop labels, or a coherent phase. These choices have different sufficient statistics. The finite unit-area torus has the convention $2\pi\hbar_q=1/q$ (one cell of area $1/q$). The rank alone leaves the rotor sampling interval, phase character and twist undetermined. For the normalized log-scale step, a radian character produces $e^{i/r}$, with no exact finite matrix representation, while a turn character yields $e^{2\pi i/r}$ and $r$-dimensional fibers. A physical Planck action would require an additional dimensional calibration. [Weyl fibers and twisted trace](WEYL_METROLOGY.md) · [Finite periodic Green rotor, sibling #762](https://github.com/femboy2112/SUCC/blob/9a071699945287b45766278ca533e8a5953e8d59/research/2026-12-08/rotor_shuffle/FINITE_ROTOR.md)

## Results and their scope

| Question | Result in this packet | Discriminating check |
|---|---|---|
| When does minimum affine uncertainty hold? | The variance-product excess $\delta=\operatorname{Var}Q\,\operatorname{Var}D-(EQ)^2/4$ vanishes in the positive Gamma lift. At fixed lag labels it is positive at every finite native clock and is of exact order $n^{-4}$ for logarithmic endpoint dilation. A single lag with ratio tending to one gives $\delta=37\pi^4/810-40/9>0$. [Derivation](AFFINE_SEAM.md) | A dilation newly defined in the linear endpoint chart has order $n^{-2}$. A preparation phase can increase quantum information with identical position data. |
| Does the loop grade capture the source motion? | Endpoint grade probabilities realize the index-one $SU(1,1)$ number law. For the actual conditional loop tangent, split counts carry 8 units of Fisher information, total grade carries 4. The two labeled endpoint covariances first appear at different powers of the clock. [Packet observer](PACKET_OBSERVER.md) | A symmetric perturbation loses no first-order information. An opposed perturbation is invisible to grade alone. |
| Does the operator algebra pass known QM tests? | The dilation estimator attains the Braunstein–Caves information bound, and the Mellin/translation pair satisfies finite-Weyl uncertainty. Quarter revival reproduces two wave copies with their relative phase. A rational Green source yields optimal Helstrom success $4/5$ through the repository's actual observer. [Weyl tests](WEYL_METROLOGY.md) · [Revival and observer replay](REVIVAL_AND_READOUT.md) | The population readout needs a third coordinate for the coherent measurement. Wrong twist, wrong phase, dephasing and commuting replacements have distinct predictions. |
| Does the seam address the selected arithmetic orbit? | Amplify the native one-step lag $T_n-T_{n+1}$ by $32B^3$. Vanishing of one signed discrepancy on dyadic shells is equivalent to base-16 normality of $\pi$. At $o(B^3)$ the readout vanishes for every seed. [Selected-clock theorem](SELECTED_OILY_CLOCK.md) | The locked wrong seed gives exactly $7/32$ in the critical-scale limit. A finite Bessel bound transfers any persistent selected mode into a positive discrepancy. [Finite bound and limiting-law controls](PASSBAND.md) |

**Claim status.** The equalities and implications above are paper deductions under stated observer and source hypotheses. The cited QM theorems and imported source identities retain their prior status. Rational arithmetic certifies the specified finite inputs. Floating-point quadrature and finite Fourier cutoffs have the error qualifications in their notes and receipts.

## The outstanding arithmetic step

Let $U_0=0$, $U_n=16U_{n-1}+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$. At every fixed nonzero integer $h$, a sufficient and necessary next theorem is

$$
 \frac1B\sum_{B\le n<2B}e^{2\pi ihU_n}
       \left[1-e^{2\pi ih(B/n)^3}\right]\longrightarrow0,
 \qquad B=2^j,\quad j\to\infty .
$$

The rational shift $(B/n)^3$ approximates the native Oily phase uniformly in turns. Its relative clock position and the genuine old phase $U_n$ share the same index $n$. A source-only bound for the positive tail loses that correlation. The locked seed has the same positive kernel and local uncertainty scale. On the genuine shell at $B=509$, the native discrepancy is approximately $0.000340370753$. Earlier shell values move in both directions. The selected zero-seed limit, the canonical signed-pair bound TARGET PS and base-16 normality of $\pi$ remain open. [Certified shell data](oily_clock_results.json) · [Canonical frontier](../../../docs/PI_NORMALITY_FRONTIER.md)

## Source lineage and reproduction

This is a research child of [PRINCIPIA VIRTUALIS #765](https://github.com/femboy2112/SUCC/pull/765) at commit 58c5a07e. It uses the [original Oily packets](../../2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md), [earlier clock affinity](../../2026-10-26/OILY_LOG_CLOCK_HILBERT_TRANSPORT.md), [#751 mixed lags](../interferentia_harmonic_dual_seam/OILY_LAG.md), [#763 Operatoris algebra](../principia_operatoris/OBSERVER_ALGEBRA.md), [#764 critical scales](../operatoris_critical_scale/README.md), and [#765 signed vacuum lift](../principia_virtualis/VIRTUAL_FIELD.md). The finite cycle traces come from the [#762 sibling](https://github.com/femboy2112/SUCC/pull/762). The new shear uses the chronological $U_n$ recurrence. The earlier scalar shuffle uses a different BBP moment register. [Earlier scalar comparison](../interferentia_ternary_shuffle/SCALAR_SHUFFLE.md)

From the repository root, run the following commands with the repository's Python research dependencies. Each script prints the linked receipt. Float printouts may vary across math libraries.

| Command | Stored output |
|---|---|
| `python research/2026-12-08/principia_operatoris_iii/affine_probe.py` | [affine_receipt.txt](affine_receipt.txt) |
| `python research/2026-12-08/principia_operatoris_iii/packet_observer.py` | [packet_receipt.json](packet_receipt.json) |
| `python research/2026-12-08/principia_operatoris_iii/weyl_metrology.py` | [weyl_metrology_receipt.json](weyl_metrology_receipt.json) |
| `PYTHONPATH=. python research/2026-12-08/principia_operatoris_iii/observer_replay.py` | [observer_receipt.json](observer_receipt.json) |
| `python research/2026-12-08/principia_operatoris_iii/revival_probe.py` | [revival_receipt.json](revival_receipt.json) |
| `python research/2026-12-08/principia_operatoris_iii/oily_clock_probe.py` | [oily_clock_results.json](oily_clock_results.json) |
| `python research/2026-12-08/principia_operatoris_iii/grade_clock_probe.py` | [Cross-rank phase and next-tick intervals](grade_clock_receipt.json) |

The local repository regression suite ran 15,092 tests with two skips. The provenance, observer-foundations and ordinal-observer scripts completed successfully. The seven research probes replay separately because this research directory is outside unittest discovery. All changes in the draft are research files.
