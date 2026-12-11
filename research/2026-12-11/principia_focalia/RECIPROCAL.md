# Returning the phase to one observer has a communication cost

**Steelman.** The two causal wings together know a phase invisible on either wing. Can FUCC return that information to SUCC through a small causal channel, and can the whole controller return to its origin at bounded optical cost?

**Scope and provenance.** IC-1 to IC-3 are local proofs for the finite [IG-1 pair](GEOMETRY.md) of this dossier, the [TT-03 history clock](../../2026-12-09/principia_trinitatis/CLOCK.md) on Main XXVIII and the [IR-3 optical test](RAIL.md). Relabel the conjugate basis on F by its partner's index. Assume ideal finite registers, a shared basis and phase convention, independent local ancillas, no ancillary shared entanglement, no prior angle record and a deterministic one-way protocol from F to S. These are causal communication restrictions within a mathematical model. No spacetime bridge or physical cost per bit is assumed.

## IC-1 · A single unknown angle can require the entire Schmidt alphabet

Fix the cloud, cutoff, filter and $\theta$ in IG-1. Write the occupied labels as $j=0,\ldots,D-1$, including vacuum, and set $q_j=\sigma k$ on successful ports and zero elsewhere. The task for **every** unknown angle $x$ is the pure-state channel

$$
|\Psi_x\rangle=\sum_j a_j e^{iq_jx}|j,j\rangle
\longmapsto |v_x\rangle=\sum_j a_j e^{iq_jx}|j\rangle_S .
$$

This preserves relative phases and the projected metric of the path. Either input marginal by itself is constant in $x$. The task exceeds deciding two hypotheses or reading one scalar. Assume at least one occupied successful port. Then the minimum number of possible classical messages is **exactly $D$**. For a quantum carrier the minimum dimension is **exactly $\lceil\sqrt D\rceil$**.

**Proof of the information requirement.** Purify all operations by retaining their discarded registers. A finite channel with operators $K_i$ has the isometric lift $v\mapsto\sum_i K_i v\otimes|i\rangle$ because $\sum_i K_i^*K_i=I$. A pure desired output forces the final vector to factor as $|v_x\rangle|e_x\rangle$. Global phase can be absorbed in $e_x$. Output and input overlaps coincide and have modulus at least $1-2D_0\ge2/3$ by the vacuum weight of IG-1. Hence $\langle e_x|e_y\rangle=1$ for every pair. By Fourier extraction the same environment occurs on every normalized charge vector

$$
|b_q\rangle=P_q^{-1/2}\sum_{j:q_j=q}a_j |j,j\rangle,\qquad
P_q=\sum_{j:q_j=q}|a_j|^2>0 .
$$

Their F marginals $\rho_q$ are diagonal and their supports partition all occupied labels. Every nonzero charge is a singleton in IG-1. One such charge suffices for the argument.

For a classical message $t$ write the F operation, including its local discarded registers, as $W_t$ with $\sum_t W_t^*W_t=I$ on the support. Retain a copy of the message in the environment. The unnormalized matrix $W_t\rho_qW_t^*$ must be the same for all $q$ because S operations cannot change that retained block. By the singleton it has rank at most one. Summing the matrices over charges gives the same rank bound, and $\sum_q\rho_q$ has full support. Thus $\operatorname{rank} W_t\le1$. Summing the effects requires at least $D$ messages.

For a quantum message, the F isometry lands in $E\otimes\mathbb C^d$, with $E$ retained. Its reduced state on $E$ is common to the charge inputs. The singleton forces that state to have rank at most $d$ by writing the pure image in a message basis. Every label's image lives in this same support tensored with the message space, by positivity of the charge mixtures. The $D$ orthogonal images therefore fit in dimension at most $d^2$. This bound also applies to serial one-way transmissions with product message dimension, since operations on messages already sent can be delayed to the receiving end in the absence of feedback.

**Attainment with a classical message.** Transform F by the Fourier matrix with entries $D^{-1/2}e^{2\pi itj/D}$. Send the measured row $t$ and multiply S label $j$ by $e^{-2\pi itj/D}$. Each row has probability $1/D$ independent of the angle. Each conditional output is the same $|v_x\rangle$. A record with zero standalone angle information can therefore unlock all the angle information on the other wing. Discarding the message before correction freezes the output to its initial diagonal. The code uses a known list of occupied labels. Using all candidate labels also works and can cost more.

**Attainment with a quantum carrier.** For $d=\lceil\sqrt D\rceil$ let $|\Omega_d\rangle=d^{-1/2}\sum_{l<d}|l,l\rangle$ on registers $E,R$ prepared entirely on F. Index the occupied labels by distinct pairs $(p_j,r_j)$ modulo $d$ and put $V_j|l\rangle=e^{2\pi i r_jl/d}|l+p_j\rangle$. Encode F by the map
$$
|j\rangle_F\longmapsto (I\otimes V_j)|\Omega_d\rangle_{E,R}.
$$
Distinct shifts have zero trace overlap, as do distinct modulations of the same shift by the geometric sum. Thus the images have inner products $\operatorname{tr}(V_i^*V_j)/d=\delta_{ij}$ and this is an isometry on the support. Send only $R$ to S. Controlled by S label $j$, apply $V_j^*$ on $R$. The result is exactly $|v_x\rangle_S|\Omega_d\rangle_{E,R}$ with no residual angle dependence in the ancillary pair. There is no extra classical message and no initial shared pair. One maximally entangled pair of dimension $d$ is left across the cut. This construction works even for arbitrary amplitudes on the correlated label subspace, while the lower bound needed only the one-parameter orbit with its singleton. If the input is given only as two dephased marginals the protocol fails before transmission.

**Resolution.** Parseval for each clock transform gives
$D\ge 1+2(L-\lfloor L/16\rfloor)$ for any cloud at finite filter. On an odd grid of denominator $Q$, the successful harmonic $Q$ is occupied for $L\ge Q$. Thus the exact requirement diverges even for one fixed finite exterior. With no occupied successful port the path is constant and local preparation suffices. With the singleton assumption removed, a large redundant Schmidt factor can be left untouched. For instance tensor a two-label phase pair with an independent maximally entangled pair of rank $r$. Erasing the first with two messages and locally preparing the known second factor on S suffices for the corresponding one-wing target of dimension $2r$.

## IC-2 · A sharp finite-accuracy test

Choose one marked label $a$ and a normalized complementary vector $|b\rangle=\sum_{j\ne a} b_j|j,j\rangle$. Put $p_j=|b_j|^2$ in decreasing order on the complement. Test the cross operator $X=|a,a\rangle\langle b|$ by preparing superpositions with four relative phases $0,\pi/2,\pi,3\pi/2$ and linearly combining their output densities. For $m$ classical messages, the maximum retained trace norm is

$$
\boxed{\quad \max_{\mathcal N}\|\mathcal N(X)\|_1
=\sqrt{\sum_{j=1}^{\min(m-1,D-1)} p_j}.\quad}
$$

Here the channel ends on S. This independent binary calibration uses a controllable reference. It does not assert a lower bound of this size for approximate readout of the original entire angle path.

**Proof.** Let $E_t$ be the F measurement effects, $\delta_t=\langle a|E_t|a\rangle$ and $v_t=E_t|a\rangle/\sqrt{\delta_t}$, omitting zero-probability rows that annihilate $a$. The conditional S cross matrix has row $a$ with entries $\bar b_j(E_t)_{ja}$. The trace norm cannot increase under subsequent S channels, since the isometric lift preserves it and partial trace contracts it by duality against operators of norm at most one. Thus by triangle and Cauchy–Schwarz the squared output norm is at most

$$
\left(\sum_t\sqrt{\delta_t}\sqrt{\langle v_t|P|v_t\rangle}\right)^2
\le \operatorname{tr}(P A),\qquad
P=\operatorname{diag}(p),\quad p_a=0,\quad A=\sum_t|v_t\rangle\langle v_t|.
$$

Each summand of $A$ is bounded by $E_t$ by Cauchy–Schwarz in the $E_t$ form. Hence $A\le I$, $\operatorname{rank}A\le m$ and $A|a\rangle=|a\rangle$. The remaining diagonal entries lie in $[0,1]$ and sum to at most $m-1$. Filling the largest weights first gives the claimed upper bound. Fourier mixing on $a$ and the largest $m-1$ complementary labels with the IC-1 correction achieves it. Attach $I/m$ on the unused complement to each effect, so no cross term with the unused labels survives. For $m>D$ simply use $D$ messages.

**Accuracy control on the full IG-1 family.** Fourier mixing all labels through $K\le L$, including vacuum, costs at most $1+2BK$ messages. The omitted weight $\delta\le1/(\pi^2K)$ follows by summing the Green majorant. The corrected output retains the exact low block and dephases the tail. Its trace distance from the desired pure state is at most $\sqrt{\delta(1-\delta)}+\delta$ by splitting off the cross block and bounding the trace distance on the tail by its total mass. Thus fixed trace accuracy has a finite cost at fixed $B$ uniformly in $L$. This says nothing about accuracy of derivatives in $x$, which multiply by $k$.

## IC-3 · A reversible controller and a focal obstruction

For the IC-1 protocol one can keep the message coherent. Copy the Fourier row to a blank carrier, transmit it and control the correction on S. The output factors as
$D^{-1/2}\sum_t |t,t\rangle_{F,R}\otimes |v_x\rangle_S$.
A subsequent coherent reversal restores the original pair. A durable outside copy of the row spoils that full echo. Indeed the overlap probability after reversing a dephased midpoint against the original global vector is $\sum_t(1/D)^2=1/D$, by unitarity. The forward readout still succeeds.

Take any unitary implementation of this transfer with $N$ edges and gates $U_{j+1}$. Use the centered, norm-scaled TT-03 clock in units $\hbar=1$,

$$
H=\frac{J}{N}\sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}
\left(|j+1\rangle\langle j|\otimes U_{j+1}+\text{adjoint}\right),\qquad J>0.
$$

Changing basis at site $j$ by the cumulative gate product leaves a scalar clock, the restriction of $(J/N)\sum_i X_i$ to symmetric $N$-qubit states grouped by Hamming weight. Flipping one bit between adjacent normalized weight sums gives the displayed square root. Starting at site zero, simultaneous qubit rotations give exact transfer at $T=\pi N/(2J)$ and a full echo at $2T$ up to global phase, without a midpoint intervention. The mean vanishes and the variance is $J^2/N$ by the first edge. Both are conserved. The centered Hamiltonian can be shifted by $J I$ for positivity. These are finite programmed gates and internal clock sites.

**Optical consequence.** Suppose the complete history ray including the clock contributes to the IR-2 matter metric, with constant branch amplitude $g>0$ and an inert orthogonal reference. Fit just the forward transfer into a log-time interval of length $\Delta\le\log2$ by any continuously differentiable retiming. Its projected length before gain is $T J/\sqrt N=\pi\sqrt N/2$ for monotone timing, and at least this under retracing. Thus

$$
\int Q^{\Phi}_{\tau\tau}\,d\tau\ \ge\ \frac{g^2\pi^2N}{4\Delta}
$$

by Cauchy–Schwarz. A centered clock attains equality at constant speed. A change of phase relative to the inert reference only adds nonnegative cost. If each edge of the compiled **endpoint circuit** transfers at most one radix-$b$ system, $b\ge2$, one way with no other channel, IC-1 requires $N\ge\tfrac12\log_b D$. There is no deduction of this serial assumption from an unrestricted history Hamiltonian.

For the initial expansion of IR-3 the absence of any focal zero would require $\frac\kappa2\int Q^{\Phi}_{\tau\tau}d\tau\le1+(\log2)/4$ on each doubling. Consequently unbounded $D$ over successful windows forces a focal zero at any fixed positive gain in this implementation, **independently of arithmetic bias**. The same conclusion holds if extra nonnegative null loads are counted. This is a countercontrol for replacing the prescribed gates by an arbitrarily long serial TT-03 clock while keeping the same optical budget. IR-1 itself does not require phase transfer to a single wing. Its original ray-speed estimate stands.

**Verdict and next test.** The exact one-way resource and coherence laws survive. A full serial erasure history can focus the test bundle by its own clock motion. The obstruction is specific to this controller and readout. Seek a bounded-cost direct measurement of the signed power that avoids full erasure, or a matched differential measurement with a separately proved optical inequality. Subtracting clock curvature by fiat would invalidate the positivity argument. No autonomous selection of the arithmetic input, local relativistic circuit, physical ER=EPR map or normality theorem follows.

**Finite receipt.** Run `OPENBLAS_NUM_THREADS=1 python reciprocal_probe.py` here and compare with [the receipt](reciprocal_receipt.json). [The probe](reciprocal_probe.py) includes the raw zero-seed clocks 2 and 3, an incorrect-sign mutation, finite effects, quantum transfers for all label counts from 2 through 38 and the full three-edge clock on a binary transfer. Floating checks test formulas at the specified sizes. The logical lower bounds use the proofs above.
