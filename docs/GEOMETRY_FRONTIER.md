# Geometry and dynamics of the coupled observer

[Foundations](FOUNDATIONS.md) · [CUCC contract](CUCC.md) · [Source passport](principia/SOURCE_PASSPORT.md) · [Proof spine](principia/PROOF_SPINE.md) · [Manuscripts and receipts](principia/REGISTRY.md)

**Main XXIX · Einstein–Hilbert–Heisenberg–Schrödinger.** A finite constructive result connects all four ingredients. One can encode a chosen arithmetic clock permutation in a Schrödinger trajectory, follow its observables in the Heisenberg picture and put that trajectory in a classical field solving Einstein's equations. The very same metric and total stress also admit a locked tape. The discriminating measurement is the *marked transition*, and its cost depends on which clocks must be linked. Deriving the interaction, a geometry with independently calibrated units and a cofinal resource bound from the arithmetic carrier remains **OPEN**.

**Main XXX · the returning carrier.** The EHHS/PONTIS results of QUADRATURAE #915, PONTIS DYNAMICA #925, UNITATIS #926 and PRINCIPIA REDITUS (XP) now have their own canonical frontier, [EHHS_PONTIS_FRONTIER.md](EHHS_PONTIS_FRONTIER.md). §7 below gives the routing. Every nonzero physical conclusion that depends on the arithmetic source is conditional on $W_E f(c)>0$, which holds only if some positive Collatz history never repeats. Under the Collatz conjecture those conclusions are vacuous ([claim audit](integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording)).

The statements below are paper deductions in the specified models. The two transport estimates in §2 combine earlier results under explicit hypotheses. The other sections reconcile the cited arguments and their limits. Experiments have finite scope. Nothing here promotes a donor's formal or physical status.

## 1. What moves on a static carrier?

Use the marked source with a fixed set of lawful operations. SUCC gives the realized order. FUCC supplies a specified converse, reconstruction or dual instrument. CUCC gives the compatible reports and joint tests on the very same history. Keep the realized support, its signed marginal-null sector, and the subspace satisfying a talisman guard distinct. [CNJ-01–04, #887](../research/2026-12-11/principia_coniunctionis/CORE.md) and [SO-01–03, #888](../research/2026-12-11/principia_societatis/CORE.md) fix those types. Complete CUCC takes all admissible probes [relative to the declared family](../research/2026-12-12/principia_completionis/README.md). Finite inclusions do not supply every limiting state.

| Object | Clock and inner product | What it measures |
|---|---|---|
| Arithmetic path | Selected clock $n$, marked affine edges $(a,c)$ with $x\mapsto ax+c$ | $\log\lvert a\rvert_v$ adds under composition and sums to zero over normalized places for rational nonzero $a$. This gives no unique metric. |
| CUCC incidence $B$ | Counting measure on realized report edges | $H_C=B^*B$ sees marginal changes. $I-B^*(BB^*)^+B$ extracts invisible circulations. |
| Guard projectors $P,Q$ | Declared finite Hilbert norm at one aperture | $H_G=2I-P-Q$ vanishes precisely on the common subspace. The Green inverse on its complement can grow as the principal angle closes. |
| Hilbert–Schmidt comparison $J$ | Synchronized time with one orientation | $i\hbar\dot J=H_SJ-JH_F$. The relative generator $H_S\otimes I-I\otimes H_F^T$ on the matched conjugate basis can be signed. |
| Physical candidate | Proper time, affine ray parameter or Killing time, as specified by the action | A varied metric couples to *total* stress. Calibration must relate its clock to the arithmetic one. |

A change of frame conjugates the links at their endpoints. It preserves the spectrum of a loop product. In [SUBTRACTIONIS #882, SU-01–03](../research/2026-12-11/principia_subtractionis/STATIC_AND_HISTORY.md), a continuously differentiable unitary $G(t)$ carries the generator to $GHG^*+i\hbar\dot G G^*$. Use the same frame for the reference dynamics, the observables and the allowed subspace. Subtracting the energy of an interaction does not undo its phase response. SU-02 integrates the transported commutator with that interaction over the whole history.

The discrete analogue is [INTERFERENTIA #737, GO-01–03](../research/2026-12-07/interferentia_global_observer_pr737/ADAPTIVE_TRANSPORT.md). In $V_n=U_n^P+\mu_nU_n^Z$ the moving chart contributes $16(\mu_{n+1}-\mu_n)U_n^Z$ in addition to the mixed forcing. Omitting it changes the source. A feedback-dependent choice of chart can make a delayed return look locked or nearly uniform. Keep the raw records and undo the chart before judging the source. This is one reason the fellowship needs a separately tested anchor.

## 2. A compatibility test with an explicit clock budget

**Moving subspace and transport error · PROVED LOCAL.** Fix a finite aperture over $0\le t\le T$. Let $K(t)$ be a continuous Hermitian generator of a desired marked evolution $V(t)$ and $H(t)$ a continuous Hermitian generator of a larger system $U(t)$. Both propagators start at identity, with $i\hbar\dot U=HU$ and the same convention for $V$, $\hbar>0$. Specify a continuously differentiable isometry $W(t)$ into the larger space independently of the desired residual. Put

$$
P=WW^*,\qquad D=HW-WK-i\hbar\dot W,\qquad
\varepsilon=\hbar^{-1}\int_0^T\Vert D\Vert_{\rm op}\,dt.
$$

Then $\Vert U(T)W(0)-W(T)V(T)\Vert_{\rm op}\le\varepsilon$. Indeed $i\hbar\,d(U^*WV)/dt=-U^*DV$. Exact intertwining at every time is equivalent to $D=0$ by differentiation. It has two independently testable parts.

* **Support.** $i\hbar\dot P=[H,P]$ iff $U^*PU$ is constant. Applied to $W$, this equation gives $(I-P)D=0$. Conversely the latter fixes the off-diagonal block of the projector equation, its adjoint fixes the opposite block and both diagonal blocks vanish by $P^2=P$.
* **On the support.** $W^*D=0$ iff $K=W^*HW-i\hbar W^*\dot W$. The last term is Hermitian by differentiating $W^*W=I$. This checks the internal dynamics, even when the support is all of the available space.

Both parts matter. For a fixed full space and $W=I$, any $H$ preserves the support, but $K=0$ misses a nontrivial rotation. For $H=K=0$ a rotating real unit column $W=(\cos t,\sin t)^T$ passes the internal check while the support moves away from the state. The corresponding full rotation generator $\hbar\sigma_y$ passes both checks. These tests concern linear subspaces. A law on marked records must still satisfy positivity, source and transition legality. A rank change needs another register or an explicitly nonunitary operation.

**Clock reach under approximate encoding · PROVED LOCAL conditional on the declared clock.** This combines the preceding estimate with [CONNECTIVITATIS #886, CT-01–04](../research/2026-12-11/principia_connectivitatis/TRANSPORT.md) and [CT-06](../research/2026-12-11/principia_connectivitatis/GEOMETRY.md). Use $B$ consecutive clocks with $N|n\rangle=n|n\rangle$ and a deterministic base-$b$ tape, $b\ge2$. A good edge $n\to m$ increments the current digit modulo $b$ and preserves the next $L$ digits. Let $M_B(L,r)$ be the largest bipartite matching of such edges with $\lvert m-n\rvert\le r$ for integer $r\ge1$. For a clock matrix $Z$, write $s(Z)=B^{-1}\sum_{\rm good}|Z_{mn}|^2$ with no lag cap in the sum. Let $N_H(t)$ be a continuously differentiable Hermitian clock on the larger space satisfying $N_H W=WN$ at both endpoints. Define

$$
\Lambda_T=\int_0^T\left\|\dot N_H+(i/\hbar)[H,N_H]\right\|_{\rm op}dt.
\qquad
\sqrt{s(V(T))}\le\varepsilon+
 \sqrt{M_B(L,r)/B+\Lambda_T^2/r^2}.
$$

To prove it compress to $A=W(T)^*U(T)W(0)$. The error estimate and the normalized Hilbert–Schmidt triangle inequality give $\sqrt{s(V(T))}\le\varepsilon+\sqrt{s(A)}$. Each row and each column of the contraction $A$ has squared norm at most one. For any set of input columns, the short good mass from them is at most the number of neighboring rows. Hall deficiency therefore bounds the total short good mass by $M_B(L,r)$. Now $[N,A]$ is the endpoint compression of $N_H(T)U(T)-U(T)N_H(0)$. Differentiating $U^*N_HU$ bounds its operator norm by $\Lambda_T$. Thus $B^{-1}\|[N,A]\|_{\rm HS}^2\le\Lambda_T^2$, which pays for long jumps and proves the bound.

If $L\to\infty$, $s(V(T))\to1$ and $\varepsilon\to0$, choose $r=\lceil e^{\sqrt L}\max(1,\Lambda_T)\rceil$. CT-03 applied to the resulting near-perfect matching forces

$$
\liminf \frac{\log(1+\Lambda_T)}L\ \ge\ \log b .
$$

This is a lower bound in **clock ticks**, invariant under the time-dependent frame change in §1 because both terms in the integrand transform together. No physical speed follows without an independent connection to distance and proper time. An encoding that hides the relabeling in $W(T)$ must still pass the endpoint clock test. Postselection, an unrecorded change of input weights or a fitting of the clock after the run changes the problem.

## 3. What Einstein's equations do and do not select

[CT-07](../research/2026-12-11/principia_connectivitatis/GEOMETRY.md) gives a constructive check on §2. For a clock unitary $V$ put $J_V=\left(\begin{smallmatrix}0&V^*\\V&0\end{smallmatrix}\right)$. Since $J_V^2=I$, the generator $\hbar\omega J_V$ swaps a SUCC input into the FUCC register with action $-iV$ at $T=\pi/(2\omega)$. For the complete digit cycles of CT-01 the squared first-character echo is $\lvert1-e^{2\pi i/b}\rvert^2\beta$, where $\beta$ is the fraction left outside full cycles. At fixed $\omega$ the swap time is independent of the largest jump. The clock commutator still charges that jump.

Use signature $(-+++)$, $c=1$ and a classical sphere-valued field $\Phi=Y\otimes q(t)$ with $Y$ the unit round three-sphere embedding and $q(t)$ the realified Schrödinger orbit. For kinetic coefficient $F>0$ the wave-map equation holds by $\Delta Y=-3Y$ and $\ddot q=-\omega^2 q$. Metric variation on $-dt^2+a^2d\Omega_3^2$ gives $\rho=F(\omega^2+3/a^2)/2$ and $p=F(\omega^2-1/a^2)/2$. Einstein's two components give $a^{-2}=\kappa F\omega^2/(2-\kappa F)$ and cosmological constant $\kappa F\omega^2$ for $0<\kappa F<2$. The stress is independent of $V$. Replacing a balanced cycle bank by the identity on a lock leaves the metric unchanged and switches the echo from dark to bright. This refutes selection from static stress alone. The first-order orbit was supplied to a second-order classical field equation.

The earlier **triangle** construction is a separate solution family.

* [CONIUNCTIONIS #829, CJ-01–07](../research/2026-12-09/principia_coniunctionis/README.md) builds a four-dimensional exterior with inverse-designed scalar and magnetic coefficients. Its positive-frequency probe has $H_\ell=\hbar\sqrt{-\partial_s^2+W_\ell}$ on the radial $L^2(\mathbb R,ds)$ via the positive self-adjoint realization in tortoise coordinate $s$. The signed affine Koopman action lives on the additive solenoid. [INTERTEXTUS #831, IX-01–03](../research/2026-12-09/principia_intertextus_native_field_intertwiner/SPECTRAL.md) supplies a noncanonical stroboscopic isometry into vacuum plus one-particle space. The constant mode needs that extra vacuum line. [IX-09](../research/2026-12-09/principia_intertextus_native_field_intertwiner/LOCALITY.md) limits compact localization at fixed band. A local generator of the encoded arithmetic kicks is open.
* [PONTIS #838, PO-07 and PO-08](../research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md) establishes, respectively, the two-sided nontraversable extension on the stated Kruskal domain and the fixed-background massive free-field Hartle–Hawking–Israel state by the cited existence theorem. The same-marginal sign twist destroys smooth Hadamard gluing. The [finite fidelity Laplacian](../research/2026-12-09/principia_pontis/GEOMETRY.md) has separate factorization and phase hypotheses. A continuum identification of local algebras, entropy cuts and geometric area remains open. Entanglement alone supplies no causal channel.
* [CALORIS #859, QS-01–09](../research/2026-12-11/principia_caloris/THEOREMS.md) treats **two-dimensional massless conformal** stress. For rank $d\ge2$, $h=d-1/2$, regularity selects $\kappa_s=2h$ in the given Killing normalization. The static vacuum has zero net flux yet singular $T_{uu}/F^2$. In QS-05 require nonzero matter coupling and a simple zero. Generally the equation gives $\kappa_s=|f'(x_H)|/2$ for $\kappa_s\ge0$. Existence of the nonlinear regular solution is open. The four-dimensional s-wave lift is approximate. Read the HHI reference in the donor as PO-08 and the stroboscopic embedding as IX-02, with IX-05/06 covering other work. QS-08's proposed mass quantization must address the allowed spectrum. A semibounded mass cannot admit a self-adjoint generator implementing *all* real spectral translations, since unitary conjugation preserves spectrum.

## 4. What is measured by uncertainty and curvature?

**Circular Green geometry.** On $L^2(\mathbb R/\mathbb Z,dx)$ with Haar mass one, use $H=-\tfrac12\partial_x^2$ on periodic $H^2$ and remove the constant mode. For a probability measure $\mu$, the distributional expression $\psi_\mu=H^{-1/2}(\mu-dx)$ is a square-integrable vector. Its squared norm is

$$
J(\mu)=\sum_{k\ne0}\frac{|\widehat\mu(k)|^2}{2\pi^2 k^2}
=\iint B_2(\{x-y\})\,d\mu(x)d\mu(y),
\quad B_2(t)=t^2-t+1/6 .
$$

The [reflection formula](../research/2026-12-08/basel_two_three/SPECTRAL_SEAM.md) gives $1/6=-2\zeta(-1)$ for a point. That value calibrates the kernel. The selected histories require a separate estimate. [GEMINORUM #868, GE-01–03](../research/2026-12-11/principia_geminorum/PACKETS.md) decomposes the primitive part $16\nmid k$ by the four valuations $v_2(k)=0,1,2,3$. Each grade needs a translated step function, including its phase for reconstruction. On the centered space the circular Hilbert transform squares to $-I$, and its product with parity squares to $I$. The [GE-04/05 comparisons](../research/2026-12-11/principia_geminorum/PAIR.md) distinguish the inverse clock from a reflected inverse. Removing the known BBP kick gives the joint marks $15x,17x$, with $8(17x)-9(15x)=x$. This identity needs paired measurements. Finite $\Gamma$ purification instead uses a weighted transpose $D K^T D^{-1}$, which reverses product order and can have norm amplification $N!$. Neither operation supplies a physical reversal of time.

**Affine generators.** On $L^2(\mathbb R,dz)$ take $P=-i\partial_z$ and $K=-i(z\partial_z+1/2)$, with common test domain smooth compact momentum support away from zero. [DYADIS #869](../research/2026-12-11/principia_dyadis/FRAME.md) and [INCERTITUDINIS #870, IN-01](../research/2026-12-11/principia_incertitudinis/AFFINE.md) yield $[K,P]=iP$, $[K,\log(|P|/p_*)]=iI$ for $p_*>0$. Gram positivity gives $\mathrm{Var}K\,\mathrm{Var}P-\mathrm{Cov}_{\rm sym}(K,P)^2\ge\langle P\rangle^2/4$. Reflection can kill that mean. Use the absolute or logarithmic generator with its own domain. The logarithmic bound $\Delta K\,\Delta\log(|P|/p_*)\ge1/2$ uses dimensionless natural logs. A finite cyclic Weyl phase and a dimensionful action scale are separate calibrations.

**From rays to an action.** In [IN-03–04](../research/2026-12-11/principia_incertitudinis/GEOMETRY.md) retain opposite chiral labels. For $\lambda=\log a$, $\omega_S=a\,d(c/a)$, $\omega_F=d\lambda$ and positive-branch mean $\beta$, the relative form is $\eta=d\theta+\beta\omega_S$. The balanced pair can have zero total Berry curvature and nonzero $d\eta$. Its positive target metric is $h=V_S\omega_S^2+V_F\omega_F^2+\eta^2$ with $V_SV_F\ge\beta^2/4$. This differs from the declared flat null metric on the affine group. For the classical action

$$
\int \sqrt{-g}\left[\frac{R}{2\kappa}-\frac12 g^{ij}(\Phi^*h)_{ij}\right]d^4x
$$

in four dimensions with zero cosmological constant and $\kappa>0$, metric variation and trace reversal give $\mathrm{Ric}=\kappa\Phi^*h$. Cauchy–Binet on the pulled-back two-plane gives $\mathrm{Ric}_{uu}\mathrm{Ric}_{vv}-\mathrm{Ric}_{uv}^2\ge\kappa^2|(\Phi^*d\eta)_{uv}|^2/4$. This is a local bound. A varying source preparation contributes additional tangent terms, as in [RE-05/06](../research/2026-12-11/principia_reconstructionis/VARIABLE_GEOMETRY.md).

[CURVATURAE #872, CV-01–05](../research/2026-12-11/principia_curvaturae/README.md) gives an especially transparent source test. For a square-summable positive-frequency sequence $a_k$ with a unit coherent vacuum reference, let $Z(t)=1+\sum_{k>0}|a_k|^2e^{-2tk}$, $t>0$. The frequency variance $V=(\log Z)''/4$ obeys $4\int_0^\infty tV\,dt=\log Z(0)$ by parts. The endpoint term vanishes by dominated convergence using bounded $tk e^{-2tk}$. With angle in radians, relative curvature is $-2V\,dt\wedge dx$. The integrated absolute weighted flux equals $\pi\log Z(0)$. Without the reference, a single mode has zero projective variance even on a bright input. With it, the statistic still forgets coefficient phases. In CV-04, stressing an entire spectral sheet has a conditional lower cost. Its summable upper budget and a single action for all shells remain unproved.

## 5. Receivers, horizons and the cost of knowledge

This table identifies the claim to reuse and the condition that keeps each result local. Links lead to the proof or the packet's own ledger, where the original validation and failed controls remain attached.

| Source | Reusable claim | Adverse case or missing input |
|---|---|---|
| [RECIPROCITATIS #857](../research/2026-12-10/principia_reciprocitatis/THEORY.md) RC-01–06 | Shared-origin clock projection reads $p_B=A_B(1)/16$, where $A_B$ is the full one-digit triangular energy of the chosen chronological cloud. | Independent origins erase the pair test. Pairwise independence can hide a triple constraint. |
| [COHAERENTIAE #858](../research/2026-12-10/principia_cohaerentiae/THEORY.md) CH-01–06 | Sequential recapture with fixed active register, and a coherence-length test in the exponential record model. | Check $B(1-\lambda_B)=O(1)$ for uniform lock visibility. Source preparation and memory can grow with $B$. |
| [FULMINIS #860](../research/2026-12-11/principia_fulminis/README.md) FL-01–08 | Reciprocal collision on a small characteristic rectangle, and separate finite channel transfer and leakage results. | Thermal marginals of a squeezed pair keep cross-correlations. No global localized guide follows. |
| [ANGUSTIAE #861](../research/2026-12-11/principia_angustiae/README.md) AN-01–68 | A recoverable $d$-dimensional code with rank-$r$ constant complement needs receiver dimension at least $dr$. Later chapters quantify access, mirror reconstruction, finite conductor uncertainty and memory energy. | AN-03 needs positive limiting optical slope, nonfading kinetic coupling and calibrated resets. AN-04 gives a reacting $R=u^\alpha$, $0<\alpha<1$, with a persistent bright mark and vanishing slope. |
| [FORMARUM #862](../research/2026-12-11/principia_formarum/FORMS.md) FM-01–03 | Eliminating a positive stiffness $A$ gives $-b^*A^{-1}b/2$ in the effective energy. | A maximizing coherent eigenvector need not be the source preparation. Degenerate minima alone select no path. |
| [MATRICUM #863](../research/2026-12-11/principia_matricum/NATIVE.md) MT-01–04 | Marked innovation blocks and equal-clock resolvent bracket. The unnormalized root-star graph has gap at least one. | A coupling through endpoint incidence alone sees zero path difference. Norm normalization may close the gap. The constant mode carries the selected defect. |
| [LIMINIS #864](../research/2026-12-11/principia_liminis/ACCESS_AND_RETURN.md) LI-01–03 | Mixed-radix Fourier labels can be indistinct in the accessible prefix yet perfectly decodable from the suffix. | Its ensemble is specified. The conformal entropy-return flux bound has a separate two-dimensional model. |
| [MOTUS #865](../research/2026-12-11/principia_motus/THEORY.md) MO-01–05 and [PRAEPARATIONIS #866](../research/2026-12-11/principia_praeparationis/THEORY.md) PP-01–04 | A conservative moving equilibrium has reciprocal momentum exchange. Attaching outgoing strings can damp the fixed-aperture observer to rest. | Co-moving solutions need not radiate. The stopping result uses nonzero coupling and the no-incoming condition. Hidden incoming waves defeat prediction from a reduced state. |
| [CURVARUM #867](../research/2026-12-11/principia_curvarum/README.md) CU-01–05 | Parabolic chords retain pair data. Singular cubics give rational additive and multiplicative charts. | Quadratic moments do not determine the primitive tent. Check actual winding. GE-06/07 in [Geminorum](../research/2026-12-11/principia_geminorum/SHEET.md) recover the related interrupted all-sheet argument. |
| [INTERIORIS #871](../research/2026-12-11/principia_interioris/MESH.md) IT-01–05 | Linear interpolation splits the Green energy orthogonally. For node-supported probability the residual from subtracting continuous Haar is $\sum_i\ell_i^3/6$ on cell lengths $\ell_i$. | Project the reference as well. A known atomic measure can have divergent momentum without any undetermined nodal data. |
| [RECONSTRUCTIONIS #873](../research/2026-12-11/principia_reconstructionis/AUDIT.md) RE-01–04 | Repeated verification in the prescribed unit-width affine excursion costs $32V_F/105$ impulse per audit. Forward cofinal feasibility for some finite initial momentum is equivalent to dyadic defect summability in this model. | A lock can continue under reconstruction alone. Stretching the audit clock can remove the gain floor. Summability is stronger than the required vanishing. |
| [FOCALIA #874](../research/2026-12-11/principia_focalia/WINDING.md) IW-1–4 | For $B=2^j$, $M_j=\sqrt B/j$ the prescribed Jacobi crossing count satisfies $\lvert N_j-M_j\sqrt{A_B}\rvert<2$. Its normalized decay is equivalent to normality at the original seed. | Finite integrated null stress allows a lock. [IF-1](../research/2026-12-11/principia_focalia/BOUNDS.md) refutes the raw seed-mean ceiling at $B=1024$ by $0.078575681>0.078048706$ (mean rounded). |
| [NEXUUM #875](../research/2026-12-11/principia_nexuum/README.md) NX-01–05 | An orthogonal retained flag gives vacuum surprisal $\log(1+A_B/2)$, agreeing with CV's tent curvature integral divided by $\pi$. | A fixed excitation gap, nonfading flag contrast and retention are hypotheses. Vanishing gaps or recycled flags defeat the mass argument. |
| [MASSAE #876](../research/2026-12-11/principia_massae/MASS.md) MA-01–03 | With unit kinetic normalization a co-moving linear oscillator adds $\langle b,A^{-2}b\rangle$ inertia, distinct from the first-resolvent response. | At fixed momentum a growing rest mass slows the particle. The adjustable regulator in MA-03 can depend on the defect itself. |
| [VINCULORUM #877](../research/2026-12-11/principia_vinculorum/README.md) VI-01–06 and [PARALLAXEOS #878](../research/2026-12-11/principia_parallaxeos/README.md) PX-01–05 | Under the fixed-progression prime density input, each old prime bank eventually admits four probes separating shell clocks. The matched clock covariance has rank one. | The omitted 3-place shadow has the same bank labels but fails instantaneous support. The phase-marked overlap needs the true complementary phase. The old-bank extension outside the shell is virtual. |

A provenance correction matters here. [MATRICUM ET LIMINIS](../research/2026-12-11/principia_matricum_et_liminis/README.md) is the distinct [unattached draft b851efa3](https://github.com/femboy2112/SUCC/commit/b851efa3465bdafeb9c3a4719533b99126a77bd7) whose original directory collides with #863. Cite **ML** for that variant and **MT** and **LI** for the two PRs. The ML JavaScript and symbolic probes and JSON receipt are byte-identical to #864's counterparts, so these are shared evidence. The prose and claim numbering differ. Likewise distinguish #878's prime parallax from the [earlier factorial parallax](../research/2026-12-10/principia_parallaxeos/PARALLAX.md).

### Entropy and the order of limits

For a finite closed bipartite unitary, $\Delta S(O)=-\Delta S(C|O)$ and $\Delta S(O)+\Delta S(C)=\Delta I(O:C)$. Both marginal entropies may rise. [MA-04/05](../research/2026-12-11/principia_massae/ENTROPY.md) instead test the deficit $L\log b-H(\text{length-}L\text{ words})$ on actual clocks. Bounded deficit at some increasing depth $L=o(B)$ suffices because subadditivity and Pinsker control each fixed shorter word. A normal source permits sufficiently slow schedules, with no guaranteed rate.

[DIFFUSIONIS #885, DFU-01–04](../research/2026-12-11/principia_diffusionis/THEOREMS.md) resolves why this is compatible with full recoverability. For actual digit $J$ and its next $L$ digits $V_L$, the score $E_B(L)=b\sum_v p(v)\sum_j p(j|v)^2-1$ is the sum of squared projections of the $b-1$ nonconstant predecessor characters onto the future-suffix subspace. At fixed $B$ for an irrational orbit the full future eventually separates clocks, so $E_B\to b-1$. Normality is equivalent to $E_B(L)\to0$ as $B\to\infty$ for **every fixed** $L$. Indeed the primitive character factors through $J$ up to a suffix phase approximable within $2\pi |h|b^{-L-1}$. Then take $L\to\infty$ and use the radix shift for nonprimitive modes. A de Bruijn cycle of order $k$ puts the whole transition at $L=k$ and illustrates the order-of-limits problem. The actual selected decay is open.

### What a finite hidden sector has to return

[SEMICONDUCTORUM, SC-03](../research/2026-12-12/principia_semiconductorum/README.md) distinguishes a closed unitary step from a reset. Write

$$
U=\begin{pmatrix}A&B\\ C&D\end{pmatrix}
\quad\text{on } H_{\rm seen}\oplus H_{\rm hidden},
\qquad r=\dim H_{\rm hidden}<\infty,
\qquad K_j=BD^jC.
$$

Here $K_j$ is the amplitude for entry into the hidden space, $j$ more steps inside it, and a return. It is a term of a memory kernel. Once a contribution returns, this calculation removes it from subsequent steps. Coherent evolution without that intervention also contains other paths and cross terms. The weights below are squared norms for this specified path family.

**Local sum rules.** Set $W=\mathrm{span}_{j\ge0}D^j\mathrm{ran}\, C$ and $d=\dim W$. Then

$$
\sum_{j\ge0}K_j^*K_j=C^*C=I-A^*A,\qquad
\sum_{j\ge0}(j+1)\|K_j\|_{\rm HS}^2=d .
$$

The second identity counts accessible hidden dimensions in units of one hidden tick. The Hilbert–Schmidt norm sums over an orthonormal family of input directions. It is not the return time of an arbitrary single input. For an individual $x$ the first identity accounts for all of $\|Cx\|^2$. The finite-window bound is

$$
\sum_{j\ge N}\|K_jx\|^2
=\|D^NCx\|^2\le \frac{d}{N+1}\|x\|^2.
$$

**Proof.** A unit-modulus eigenvector of the contraction $D$ is also an eigenvector of $D^*$ with the conjugate eigenvalue, by equality in the norm inequality. Since $I-DD^*=CC^*$, it is orthogonal to the range of $C$ and hence to $W$. Thus $D|_W$ has spectral radius below one. Also $W^\perp$ is invariant under $D^*$, which is isometric there by the same identity. Finite dimension makes that restriction unitary. The splitting reduces $D$ and $D^NC\to0$.

Now $B^*B=I-D^*D$ gives the telescoping operator identity through index $N-1$, with remainder $C^*D^{*N}D^NC$. For the second sum take traces of the other defect:

$$
\|D^jC\|_{\rm HS}^2
=\|D^j\|_{\rm HS}^2-\|D^{j+1}\|_{\rm HS}^2.
$$

Summing gives $r-(r-d)=d$. The left side is the tail $\sum_{i\ge j}\|K_i\|_{\rm HS}^2$ by the first telescoping argument. Exchanging the nonnegative sums proves the moment identity. The tails decrease, so their $N$th value is at most $d/(N+1)$. This proves the bound. If $Cx\ne0$, some $K_jx\ne0$ for $0\le j<d$, since otherwise Cayley–Hamilton on $W$ would make them all vanish.

**Timing matters.** A cycle through one visible site and $r$ hidden sites attains the first-return bound. For a two-dimensional rotation with squared sine $\epsilon>0$, the squared kernel weights are $\epsilon^2(1-\epsilon)^j$. Their sum is $\epsilon$ and their first moment with weight $j+1$ is one. Weak coupling can make a short observation almost silent even at fixed rank. At $\epsilon=0$ the reachable dimension vanishes. An infinite bilateral shift with one observed site has a nonzero entry and no return at any delay. Finiteness matters.

[Exact rational and permutation checks](integration/main_xxix/VALIDATION.md#feedback-and-impedance) test the finite residual before taking limits.

### Which part of the circuit is arithmetic?

[SC-04–07](../research/2026-12-12/principia_semiconductorum/README.md) supplies a particular passive realization. On the zero-mean circle rotor, $\lambda_h=2\pi^2h^2$. For a finite real signed measure $\sigma$ of mass zero and real $z>0$, define

$$
Z_\sigma(z)=\sum_{h\ne0}\frac{|\widehat\sigma(h)|^2z}{z^2+\lambda_h}.
$$

The finite oscillator stores energy and the port pairs velocity with drive. The small-$z$ slope is the inverse-rotor energy $J(\sigma)$ by dominated convergence. At point contact $\delta_0-\mathrm{Haar}$ the slope is $1/6$, and the transform is $\coth(z/\sqrt2)/\sqrt2-1/z$. Sending $z$ to positive infinity first at finite cutoff gives zero. Removing the cutoff first gives the limit $1/\sqrt2$. This difference between Laplace limits carries no claim of heat on the frequency axis.

Yoneda preserves arrows under its full hypotheses. A linear realization with encoder $E$ additionally needs $E^*G_{\rm out}E=G_{\rm in}$ for the chosen metrics. Multiplication by two fails for two Euclidean metrics. An inverse-transpose rule for the paired flow preserves power in invertible real coordinates. The Borwein readout measures a different property. A single uniform half-width 2 and two independent half-widths 1 both have support radius 2, yet the probabilities of landing in $[-1,1]$ are $1/2$ and $3/4$. The support threshold detects a crossing. It does not retain the convolution law, its chronology or a physical capacitance.

### Next decisive test

Predeclare a family of increasing suffix depths, permissible support and independent clock calibration. At each aperture retain both the best matching and a deficient subset of clocks as its dual certificate. Measure the support error and internal error of §2 separately. Repeat with a basis rotation, an omitted connection, a phase twist, a changed seed, a degenerate memory and a fully balanced cycle. A gain that also goes dark on the lock fails discrimination. An apparent speed advantage with a nonzero endpoint clock mismatch fails transport. A finite pass supports the specified implementation only. The arithmetic target is still a signed interval discrepancy or short-window collision estimate on the genuine history [CT-02/04](../research/2026-12-11/principia_connectivitatis/TRANSPORT.md), or directly [TARGET PS](principia/PROOF_SPINE.md). The independent physics target is a source-driven local coupling and conserved, calibrated stress on a common geometry.

## 6. Main XXIX geometry replay

**OBSERVED.** On Linux x86-64 with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and Node 24.24.0, all 55 Python/JavaScript entry-point runs in these 25 donor packets and the ML variant exited successfully (23 Python, 32 JavaScript, 53 distinct script blobs). Reproduce from each linked packet using the donor revision in the [registry](principia/REGISTRY.md) or the ML commit. Run from the packet directory with assertions enabled.

~~~sh
export OPENBLAS_NUM_THREADS=1
for f in ./*.py ./*.js
do
    test -f "$f" || continue
    case "$f" in
        *.py) python -B "$f" || exit 1 ;;
        *.js) node --permission - < "$f" || exit 1 ;;
    esac
done
~~~

All ten FOCALIA Python outputs matched the stored bytes, including the integer bank enclosure. The other Python scripts were run from pinned blobs via standard input with isolated imports. CT-07 symbolic and QS stress outputs matched their stored bytes. The CT finite receipt matched as parsed JSON. The JavaScript comparisons were recursive on corresponding JSON fields. The largest absolute numeric difference was below $1.04\cdot10^{-13}$ (#866), confined to floating diagnostics. Some archived reports also include base IDs, symbolic results or records of earlier failed controls absent from fresh stdout, including #866, #871 and #873. Retain those fields. This check establishes neither byte equality of all receipts nor independent replication of their mathematical premises. The C++ census and endpoint audit follow a [separate protocol](../research/2026-12-11/principia_focalia/VALIDATION.md). The integration runs of both matched the stored CSVs byte for byte.

**Additional finite control for §2.** For reproducibility this compact Python check compares the transport bound to full permutation enumeration on every binary cyclic tape of length two through six. It tests a truncation with two additional channels, three durations and three reach bounds (3,348 comparisons). The pure basis-change control separately tests the clock connection. The inequalities above stand on their derivations.

~~~python
import itertools
import numpy as np
from scipy.linalg import expm

def op(a):
    return np.linalg.norm(a, 2)

Y = np.array([[0, -1j], [1j, 0]])
G = expm(-0.79j * Y)
W = G[:, :1]
P = W @ W.conj().T
dW = -1j * Y @ W
dP = dW @ W.conj().T + W @ dW.conj().T
assert op(1j*dP - (Y @ P - P @ Y)) < 1e-14
assert op(Y @ W) > 0.999
C = G @ np.diag([0., 1.]) @ G.conj().T
assert op(-dP + 1j*(Y @ C - C @ Y)) < 1e-14
assert op(dP) > 0.999

rng = np.random.default_rng(991)
count = 0
for B in range(2, 7):
    permutations = list(itertools.permutations(range(B)))
    X = np.diag(np.arange(B + 2))
    W = np.eye(B + 2)[:, :B]
    for digits in itertools.product(range(2), repeat=B):
        for L in range(3):
            edges = {(m, n) for m in range(B) for n in range(B)
                     if digits[m] != digits[n] and all(
                         digits[(m+j) % B] == digits[(n+j) % B]
                         for j in range(1, L+1))}
            H = rng.standard_normal((B+2, B+2))
            H = (H + H.T) / 2
            K = W.T @ H @ W
            for t in (0.01, 0.15, 0.8):
                U, V = expm(-1j*t*H), expm(-1j*t*K)
                error = t * op(H @ W - W @ K)
                reach = t * op(H @ X - X @ H)
                assert op(W.T @ U @ W - V) <= error + 1e-13
                score = sum(abs(V[m, n])**2 for m, n in edges) / B
                for r in (1, 2, 3):
                    M = max(sum((p[n], n) in edges and abs(p[n]-n) <= r
                                for n in range(B)) for p in permutations)
                    assert score**0.5 <= error + (M/B + (reach/r)**2)**0.5 + 1e-13
                    count += 1
assert count == 3348
~~~

## 7. Main XXX: routing the returning carrier

Main XXX adds the all-time return of the hidden half and its constrained gravitational response on the native PONTIS bridge of §3 (PO-07, with the fixed-background HHI state of PO-08). The canonical inventory, statuses, flywheel verdict, adversarial tests, proof obligations and non-claims are in [EHHS_PONTIS_FRONTIER.md](EHHS_PONTIS_FRONTIER.md). The operative status corrections are in the [Main XXX claim audit](integration/main_xxx/CLAIM_AUDIT.md). The NS, FW and RE prefixes collide with earlier packets. In this section they mean `principia_unitatis_cucc` and are distinct from RECONSTRUCTIONIS RE-01–06 (#873) in §4 and §5.

**Route 1: return and response, RP → NS → UR → QI/RE.**

1. **RP.** [QUADRATURAE RP-01–03](../research/2026-12-12/principia_quadraturae/PONTIS_RETURN_AND_UNCERTAINTY.md) establish that the massive radial field has a confining outer end, one open channel, unit reflection and all-time return of the right Killing energy. RP-04 closes the whole-wedge coherent-displacement energy and relative-entropy ledger (operative heading). PROVED LOCAL. Uniform Jost asymptotics are asserted rather than written.
2. **NS, with XP.** [UNITATIS NS-01–05](../research/2026-12-14/principia_unitatis_cucc/NATIVE_RETURN_SPECTRUM.md) time the return.
   * NS-03 proves $\delta'(k)=2\log(2k/B)+o(1)$: a disclosed proof, sound with caveats in one same-model audit. REDITUS keeps the same formula as CONJECTURE XP-C1.
   * NS-05 places the limiting return at Killing time $2\log N$ plus a source-distributed offset. It is CONDITIONAL on the PH, EP, NX, HM and RP imports and vacuous if $W_E=0$.
   * The blind [REDITUS XP track](../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md) proves the reservoir is a lossless causal flywheel bank with a Herglotz memory kernel (XP-06), and gives the flywheel verdict.
3. **UR.** [UNITATIS UR-01–17](../research/2026-12-14/principia_unitatis_cucc/EHHS_RETARDED_RESPONSE.md) solve the constrained linear response, with the material-corrected mass $Q$ and the native master field. [UR-13–17](../research/2026-12-14/principia_unitatis_cucc/TWO_WINDOW_RESPONSE.md) give half and then full charge at a fixed sphere. This is a first-variation statement with no nonlinear remainder control over Killing time of order $2\log N_i$. It is nontrivial only if $W_E f(c)>0$.
4. **QI or RE.** Two readouts follow.
   * [QI-01–06](../research/2026-12-14/principia_unitatis_cucc/QUANTUM_NOISE_INFLUENCE.md) build a compact pure-metric curvature detector. Its divergent excess quantum variance (QI-02/06) is CONDITIONAL on $W_E>0$, PV-03 and $\epsilon_i\to0$.
   * `principia_unitatis_cucc` [RE-01–04](../research/2026-12-14/principia_unitatis_cucc/RELATIONAL_ER_EPR.md) do finite one-quantum-per-wing state tomography from $\kappa^2$-rescaled stress covariances in fixed-background linear response. This is matter-mode tomography, not ER=EPR.

**Route 2: thermal ledger and cut entropy, EP → UL → UT.**

1. **EP.** [QUADRATURAE EP-01–08](../research/2026-12-12/principia_quadraturae/PONTIS_THERMODYNAMIC_ENTROPY.md) supply the native Hawking-normalized thermodynamics, the horizon trace and half flux, rank-uniform whitening (EP-07) and the conditional GSL mechanism (EP-08). The cut-algebra modular flow stays OPEN.
2. **UL.** [UNITATIS UL-01–05](../research/2026-12-14/principia_unitatis_cucc/GENERALIZED_ENTROPY_LEDGER.md) build the symplectic KMS radiation map, the round-cut bulk algebra and the cut relative entropy, with first-order area accounting for a fixed massive free field. UL-05 has a gap: the RP-02 transfer to each angular mode is asserted, not written. UL-05 is CONDITIONAL on that transfer.
3. **UT.** [UNITATIS UT-01–04](../research/2026-12-14/principia_unitatis_cucc/ENTROPY_TOMOGRAPHY.md) recover the native metric from cut-dependent coherent entropy in two calibrated harmonics, inside the declared native family. The resolution of the area scale needs the calibrated dipole.

**FW boundary conditions.** [UNITATIS FW-03–07](../research/2026-12-14/principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md) solve prescribed characteristic replays. They are not a backreacted Cauchy development, and their conclusions depend on which end is normalized.

* **FW-03, FW-04 and FW-06 are future-normalized.** The affine $V$ is normalized to the recorded horizon coordinate, $x=\log V=\kappa_H v$. The native scalar is frozen at its horizon value on the ray, and $u(V)$ is prescribed as the recorded radiation. Terminal data $r(\infty)=R_H$ and $r'(\infty)=0$ are imposed with load $m\le m_0<1/3$. Under these conditions the replay has a unique solution, the classical rectification obeys a two-sided bound, and radius fractions of widely separated packets multiply (FW-06, under the two-window measure limits of NS-05).
* **FW-07 is past-normalized.** A marginal sphere $r(V_1)=R_H$, $r'(V_1)=0$ evolved forward with prompt load $p>0$ reaches zero radius by $V_2(1+1/p)$, before the delayed half returns. The cofinal (source-driven) version needs $W_E>0$, which holds only if a Collatz counterexample exists. It also needs $V_1,V_2$ to be non-atoms of the prompt measure, a hypothesis the audit noted as unstated.

The future-normalized stability and product law therefore do not transfer to the retarded marginal ray. No global event horizon or matching to a backreacted Cauchy development is proved.

**What to carry forward.**

* **The vacuity rule.** Read each "actual" or "authentic" divergence heading in PD-06 and PV-03 as conditional on $W_E f(c)>0$.
* **The flywheel verdict.** Ledger retention is PROVED. Noise cancellation and same-channel SNR gain are REFUTED within scope. Single-observable variance reduction survives only at a stated cost. Delay and dispersion survive.
* **The proof obligations.**
  * The second variation with the mass shift absorbed.
  * Generator identification over $2\log N$.
  * The nonlinear remainder.
  * The UL-05 RP-02 transfer.
  * A $W_E$ witness, which would be a Collatz counterexample.

The physical targets of §5 are unchanged: a source-driven local coupling and conserved, calibrated stress on a common geometry. No self-consistent semiclassical solution, mass calibration, physical ER=EPR, traversability or quantum gravity is claimed.

## Main XXXI — EHHS resource cuts and negative results

Main XXXI adds [PONTIS EX CUCC](../research/2026-12-14/principia_pontis_ex_cucc/THEOREMS.md) (#929, PX/IF/VA). The arithmetic thermofield double is a literal prime-bit bond network with cut `A_info = log zeta(beta) - beta zeta'(beta)/zeta(beta)`; the same-marginal off-switch and a uniform double-scaling law are proved. The physics discipline is unchanged and reinforced by three negative results: a density alone cannot fix a directed bridge (identifiability obstruction), there is no universal fidelity/entropy exchange constant, and fixed-background throat area is not the resource cut times any constant. The solenoid is a topological flow, not a Riemannian manifold; the CHSH realization is not a loophole-free Bell test and not a wormhole signal. No physical ER=EPR, traversability, smooth-spacetime emergence, mass calibration or quantum gravity is claimed; the second-order native response and the missing intertwiner remain **OPEN**. See the [Main XXXI frontier](integration/main_xxxi/FRONTIER.md#d-ehhs-and-physical-erepr-929-pxifva) and [EHHS–PONTIS frontier](EHHS_PONTIS_FRONTIER.md).

## PHASIUM — research branch: causal–spectral compatibility and conformal backreaction

[PRINCIPIA PHASIUM](../research/2026-12-20/principia_phase_space/README.md) (PHAS-01–09, 2026-12-20) extends the already-authenticated native CALORIS/PONTIS base by allowing independent outgoing and incoming chiral preparations. Future regularity and the native Rindler-end incoming vacuum select rates `a=4h^2`, `b=1`, giving normalized Killing flux `hbar*c/(12*pi)` and an equal negative future-horizon ingoing component. The nonstationary clock seam requires a transported quadratic-order residual, not merely convergence; the exact 2D conformal polarization variation retains its nonlinear remainder. Different-flux states have the same leading formal interior stress, and a finite advanced-time window refutes automatic compression of the entire exterior future. PHAS-09 closes a **local nonlinear two-dimensional semiclassical characteristic problem** in the existing HO-04/QS-05 *dilaton* action, with propagated constraints and a strict signed dilaton response on a shared marked ray. These results are nontrivial even at `W_E=0`. They do not establish a global evaporating solution, physical 4D absolute RSET/backreaction, quantum-gravity phase transitions, equivalence of actual GR and QM, physical ER=EPR, mass/area calibration or traversability. All prior audited donor labels remain unchanged; see the [scoped ledger](../research/2026-12-20/principia_phase_space/CLAIMS.md).
