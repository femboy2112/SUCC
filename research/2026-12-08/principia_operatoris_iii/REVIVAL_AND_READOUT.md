# Fractional rotor revivals and binary readout of an Oily seam

## Which Hamiltonian and which observer?

In the circumference-one rotor of OP-05, let $N e_h=h e_h$ for $e_h(x)=\exp(2\pi ihx)$. The Hamiltonian is $H=2\pi^2 N^2$. Write $U_q=\exp(-2\pi iN^2/q)$ for evolution through $1/q$ of a full revival. This defines a unitary even on Green amplitudes outside the domain of $H$. The Fourier coefficient of the zero-mass source $\sigma$ is $\widehat{\sigma}(h)=\int e^{-2\pi ihx}d\sigma(x)$. Its observer amplitude is $\psi_h=\widehat{\sigma}(h)/(\sqrt{2}\pi|h|)$ for $h\ne0$. The squared norm is the Bernoulli discrepancy $J(\sigma)$. A point source has finite Green norm and infinite expected $N^2$ in that amplitude. Only bounded unitaries enter the experiment. [OP-05–07](../principia_operatoris/OBSERVER_ALGEBRA.md)

**Known-result check.** At a quarter revival $U_4=(1-i)I/2+(1+i)T_{1/2}/2$, where $T_a f(x)=f(x-a)$. On even modes the multiplier is 1 and on odd modes it is $-i$. At a half revival the rotor translates exactly half a turn. At a full revival it returns every wavefunction. Thus the two copies at quarter time have a definite relative phase. Replacing them with a classical mixture changes a measurement on a superposition of even and odd modes. These statements hold on the full complex rotor, including its zero mode if desired. The proof is spectral. Rational-time wave-packet revival is a standard result. [Averbukh and Perelman (1989)](https://doi.org/10.1016/0375-9601(89)90943-2) · [Harter (2001)](https://doi.org/10.1103/PhysRevA.64.012312)

## Which times select the hexadecimal primitive frequencies?

**Paper deduction.** Let $q\ge2$ be the reduced denominator of a time $a/q$ in full-revival units. The modes fixed by $U_q^a$ are precisely those divisible by

$$
 b(q)=\prod_{p\mid q} p^{\lceil v_p(q)/2\rceil}.
$$

Indeed the multiplier is one iff $q\mid h^2$. Therefore exactly $q=128$ and $q=256$ retain all and only the $16$-divisible modes. Among reduced denominators 128 is the smallest with this kernel. At $q=16$ the mode $h=4$ is already fixed. The signed density proportional to $\cos(8\pi x)$ is a positive-energy input invisible at that time. This conclusion uses the continuum quadratic dispersion. A finite cycle-graph Laplacian has different eigenvalues.

Let $P_{16}$ retain $16\mid h$ and $Q_{16}=I-P_{16}$. Adopt $q=128,a=1$. The single-time response $R(\psi)=\|(I-U_q)\psi\|^2$ obeys

$$
4\sin^2(\pi/q)\|Q_{16}\psi\|^2 \le R(\psi)\le4\|Q_{16}\psi\|^2 .
$$

The lower constant occurs at $h=1$. Averaging the **amplitudes** $U_q^j$ over $0\le j<q$ gives $P_{16}$ by finite character orthogonality. Averaging the squared responses gives a second exact expression

$$
 \frac{1}{2q}\sum_{j=0}^{q-1}\|(I-U_q^j)\psi\|^2
 =\|Q_{16}\psi\|^2
 =J(\sigma)-16^{-2}J((T_{16})_*\sigma),
 \qquad T_{16}(x)=16x\bmod1 .
$$

The final equality follows by reindexing the Fourier sum. This computes the time-averaged readout exactly for rational empirical states through two Bernoulli energies. Averaging the evolved density matrices instead would be a different measurement.

For the raw zero-seeded BBP shell $p_n=\{U_n\}$, put $\sigma_B=\operatorname{law}(p_n)-m$, with $m$ Haar and uniform clock $B\le n<2B$. Its completion $z_n=\{16^n\pi/16\}$ satisfies $z_{n+1}=T_{16}z_n$ and $d(p_n,z_n)\le\epsilon_B=1/[(8B+1)(8B+2)]$. Point amplitudes at distance $d$ differ in norm by $\sqrt{2d(1-d)}$, so raw/completed means differ by at most $\sqrt{2\epsilon_B}$. The completed shell and its one-step shift differ by at most $1/(\sqrt2 B)$. Since the radix pushforward $A_{16}$ has norm 16, the raw invariance error is at most

$$
 d_B=\|(A_{16}-I)\psi_B\|\le 17\sqrt{2\epsilon_B}+1/(\sqrt2 B).
$$

Divide indices into ladders $k,16k,\ldots$, $16\nmid k$. Filling each from its root by the invariant sequence $\psi_k16^{-j}$ costs at most $d_B/15$ in norm by geometric summation of the recurrence. Hence

$$
 \|\psi_B\|\le
 \frac{\sqrt{R(\psi_B)}}{2\sin(\pi/128)\sqrt{1-16^{-2}}}+\frac{d_B}{15}.
$$

Vanishing single-time response on every late shell is equivalent to hexadecimal normality of the selected $\pi$ orbit. The reverse bound is $R(\psi_B)\le4\|\psi_B\|^2$. Uniform distribution on all such shells is equivalent to prefix uniform distribution by repeated halving. The new instrument measures the same primitive-frequency projection as OP-07. Establishing decay for the arithmetic input is the common outstanding theorem. For a completed locked orbit at zero the averaged half-response is $255/1536$, since $T_{16}$ fixes the point and the point energy is $1/6$. At Haar it is zero.

## Quantum hypothesis testing on the actual signed arithmetic input

Use instead the paired Oily discrepancy $\sigma_B=\mu^B-\nu^B$ of [the selected clock](SELECTED_OILY_CLOCK.md), with $J=J(\sigma_B)\le1/2$. Virtualis supplies a vacuum $|v\rangle$ orthogonal to the signed Green amplitude and the state $\phi=\sqrt{1-J}\,v+\psi$. Compare one copy of this known pure preparation with vacuum, with equal prior odds. In the basis $v,\psi/\sqrt{J}$ their density difference is

$$
 \begin{pmatrix}-J&\sqrt{J(1-J)}\\\sqrt{J(1-J)}&J\end{pmatrix}.
$$

It has eigenvalues $\pm\sqrt J$. Projecting onto its positive eigenspace maximizes the advantage, by diagonalizing the difference and optimizing $0\le M\le I$. Thus $P_{\rm opt}=(1+\sqrt J)/2$. Dephasing the two sectors gives eigenvalues $\pm J$ and success $(1+J)/2$, attainable by the fixed vacuum/excitation measurement. VF-03 already derives both trace distances. Here the Helstrom rule supplies their operational meaning for a specified source and its altered-seed control. The formulas extend continuously to $J=0$. The coherent optimum may depend on the signed alternative. Preparing this state requires the signed source amplitude. This is a mathematical experiment with specified preparations and priors. [Virtualis VF-03](../principia_virtualis/VIRTUAL_FIELD.md) · [Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

For the wrong seed with the authentic forcing, $J\to7/32$ at the critical Oily shear. This gives limiting optimum $(1+\sqrt{7/32})/2$ and fixed-sector success $39/64$. On the genuine zero seed, either success probability tends to $1/2$ on all integer shells iff $\pi$ is base-16 normal. This transfers an established quantum theorem to two genuinely different SUCC preparations while preserving the exact missing estimate. The finite-shell locked and selected data are in the clock receipt. The revival filter acts on a single raw law above. The signed difference here has its own clock-dependent transport and needs the selected-clock proof.

**Falsification and status.** Exact multiplier and rank-two algebra prove the stated formulas. Computational controls reconstruct a wave packet in position space, erase its quarter-revival coherence, enumerate reduced denominators, and compare a rational Bernoulli calculation with a bounded Fourier truncation on an authentic shell. The next arithmetic test is an all-shell bound for the zero seed. Further finite data calibrate the computation only.

### Exact replay through the existing SUCC observer

A rational signed test source permits an end-to-end known-answer test with the repository's actual qubit and observer interfaces. Set $\sigma=(9/10)(\delta_{1/3}-\delta_0)$. The OP-05 point kernel yields $J=(9/10)^2\,2(1/3)(2/3)=9/25$. In the vacuum/excitation basis the positive lift is $(4/5,3/5)$. The positive spectral projector of its density minus vacuum is $\tfrac15\left(\begin{smallmatrix}1&2\\2&4\end{smallmatrix}\right)$. Both binary Kraus projectors have rational entries. The unmodified instrument constructor checks completeness and the observer checks positivity of the input states. The observer records and replays all eight repeated-measurement branches on four preparations. The second measurement always repeats the first outcome. [SUCC quantum records](../../../observational_succ/quantum_records.py) · [Executable replay](observer_replay.py) · [Results](observer_receipt.json)

| Known decision experiment, equal priors | Exact success |
|---|---:|
| Signed test source versus vacuum, coherent optimum | $4/5$ |
| Dephased source versus vacuum, sector optimum | $17/25$ |
| Reverse the source sign and retain the original decision and outcome labels | $52/125$ |
| Positive versus negative signed lifts, optimal $X$ readout | $49/50$ |

The two signs have identical population records. We passed the rational branch maps on $(\rho_{00},\rho_{11},\rho_{01})$ to Principia's existing quotient-defect and predictive-completion routines. Population measurements close on the first two coordinates. Adding the Helstrom measurement increases the computed predictive rank from 2 to 3. This exhibits precisely which retained variable the original observer lacks. The rational example calibrates the instrument for known sources. The native arithmetic shell is a different input with its own measured discrepancy. [Principia Observatoris code](../../../observational_succ/principia_observatoris.py) · [Book V](../../../docs/principia_observatoris/05_effective_classicality.md)
