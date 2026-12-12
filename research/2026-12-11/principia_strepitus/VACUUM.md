# A vacuum with a BBP susceptibility and an exact source-discrimination law

**VC1–VC6 · local proofs in a specified quantum model.** Can a source generate genuinely independent noise, while a calibrated intervention on that same source returns $\pi$? Yes. An array of two-level systems suffices. In dimensionless units the static ground-energy curvature is $-\pi/8$, and conditioning the response on the geometric clock supplies the literal positive BBP split. A second result measures the price of detecting a fault that is exponentially faint in that energy but changes a two-digit window. All fields, preparations and readouts below are mathematical specifications. No claim about a natural physical vacuum or construction of hardware.

**Provenance.** Use the [mainline proof spine](../../../docs/principia/PROOF_SPINE.md) for the exact source and positive split, [#891 PT-01–02](https://github.com/femboy2112/SUCC/blob/e2bc28725de5afa8749b340b4b29de060b24c04e/research/2026-12-11/principia_portarum/THEOREMS.md) for the shift algebra, [#892 IN-06](https://github.com/femboy2112/SUCC/blob/3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6/research/2026-12-11/principia_instructionis/RESOLVENT.md) for the marked Abel clock, [#888 SO-01](https://github.com/femboy2112/SUCC/blob/03794e2046758c1f80345df7743491fc922dff61/research/2026-12-11/principia_societatis/CORE.md) for the triadic contrast, and [#890](https://github.com/femboy2112/SUCC/tree/83b0656bae5f7a9359c884f1961b6e3fc34cbd5d/research/2026-12-11/principia_fidelitatis) for the calibrated fault question. The [Bailey–Borwein–Plouffe identity](https://doi.org/10.1090/S0025-5718-97-00856-9) is classical. A short evaluation is included to show where the geometry enters. No priority claim.

## VC1. A gate-level spectrum and the vacuum

Let $S|k\rangle=|k+1\rangle$ on $\ell^2(\mathbb N_0)$ and $P_0=I-SS^*$. Take 15 labels $a$, with $j(a)$ respectively 4, 5, 6 on groups of size 6, 4, 5. For $i=(k,a)$ set

$$
 w_i=4^{-(k+1)},\qquad D_i=(8k+1)(8k+j(a)),\qquad g_i=1/D_i.
$$

Our one-excitation space has clock and label basis $|i\rangle$. The clock forcing ket and Green effect are
$$
 |w\rangle=\tfrac14(I-S/4)^{-1}|0\rangle\otimes\sum_{a=1}^{15}|a\rangle,\qquad
 G=\sum_{k,a}g_{k,a}\, S^kP_0(S^*)^k\otimes |a\rangle\langle a|.
$$
Here $\|w\|^2=1$, and its clock marginal is the IN-06 distribution at $r=1/16$. One can sample $(k,a)$ by reading independent uniform hex symbols until the first nonzero $a$, with $k$ preceding zeros. Equivalently $|w\rangle$ gives the same Born weights. The truncation at clocks $k<n$ costs exactly $16^{-n}$ in squared ket norm of the omitted part, and at most $1/((8n+1)(8n+4))$ in operator norm of the omitted Green effect. This follows immediately from the geometric series and orthogonal coordinate projections. Thus these objects are norm limits of finite shift and label expressions. The unbounded excitation energy $D$ itself is specified separately as a diagonal operator on its maximal domain. Finite clock and label calculations need only integer arithmetic and rational coefficients. Preparing a coherent clock, implementing a positive effect, and providing a Hamiltonian are additional operations beyond a deterministic counter program.

For clocks $k<n$ use one qubit per $i$, ground ket $|\Omega\rangle=|0\ldots0\rangle$, number projector $N_i=|1\rangle\langle1|_i$ and bit flip $X_i$. Define
$$
 H_0=\sum_i D_i N_i,\qquad F=\sum_i w_i X_i,\qquad H(u)=H_0-u F
$$
for real applied field $u$. Use subscripts $n$ where needed. The one-excitation sector of $H_0$ is exactly $D$, and $F|\Omega\rangle=|w_{<n}\rangle$. Measuring all $X_i$ in the vacuum gives independent fair signs in distribution, since the ground state is a product and the single-site probabilities are $1/2$. These observations commute. A repeated projective reading of the **same** qubit without reset is not a fresh draw. The ideal infinite sign law is the consistent product of these finite laws. For every collection of positive gaps, the entire passive sign law is the same.

## VC2. Four ways to read a single scalar

Write $E_n(u)$ for the lowest eigenvalue of $H_n(u)$. The equalities below are exact on each finite array.
$$
 \boxed{\begin{aligned}
 \chi_n
 &= -\tfrac12 E_n''(0)
 = \int_0^\infty\langle\Omega|F_n e^{-tH_{0,n}} F_n|\Omega\rangle\,dt\\
 &=\langle w_{<n}|G|w_{<n}\rangle
 =\operatorname{Var}_\Omega\!\left(\sum_{k<n,a} w_i\sqrt{g_i}\,X_i\right)
 =\sum_{k<n,a}16^{-(k+1)}g_i .
 \end{aligned}} \tag{VC1}
$$

* The eigenvalues of each two-by-two term solve $\lambda^2-D_i\lambda-u^2 w_i^2=0$. The sum of the smaller roots equals $E_n(u)$ since distinct sites commute and admit a common product ground state. Differentiation gives the first identity.
* The insertion of $F_n$ excites only one site. The correlator is therefore $\sum_i w_i^2 e^{-tD_i}$, giving the second and third identities upon integration. The parameter $t$ here is positive Euclidean time. The real-time correlator uses $e^{-itD_i}$ instead. A collapsed sequence of signs does not sample either correlator without an additional protocol.
* In the last experiment the raw signs have mean zero and identity covariance. The weights include $\sqrt{g_i}$ explicitly. The variance identity follows by expansion. If this experiment alone is used, the arithmetical gaps have been supplied in the measurement rule.
* The finite-field error obeys
$$
 0\le\chi_n+E_n(u)/u^2\le u^2\sum_i w_i^4/D_i^3\le u^2/64 \quad(u\ne0).
$$
Indeed for $a_i=-\lambda_{i,-}\ge0$ one has $a_i(D_i+a_i)=u^2 w_i^2$. The difference in the individual estimates is $a_i^2/(D_i u^2)$. Use $D_i\ge4$ and $\sum w_i^2\le1$. This bound is uniform in $n$, and the energies converge at each fixed field since $a_i\le u^2 w_i^2/D_i$. Differentiation of the limiting energy twice at zero also follows from the uniformly summable second derivative bounds $2w_i^2/D_i$. No limit of infinite bare zero-point energies has been subtracted.

With $s=8k+1$ the level sum is
$$
 t_k=\frac6{s(s+3)}+\frac4{s(s+4)}+\frac5{s(s+5)}
 =\frac4s-\frac2{s+3}-\frac1{s+4}-\frac1{s+5}.
$$
Thus $16\chi=\sum_{k\ge0}16^{-k}t_k$ for $\chi=\lim_n\chi_n$. To evaluate, integrate the geometric series on $[0,1]$ to obtain
$$
 16\chi=\int_0^1\frac{4-2x^3-x^4-x^5}{1-x^8/16}\,dx
 =\left[2\log\frac{2-x^2}{x^2-2x+2}+4\arctan(x-1)\right]_0^1=\pi .
$$
The interchange is uniformly absolutely convergent. The logarithms cancel at both ends. In the specified units the answer is a **response of the vacuum to a field**, with $E(0)=0$ and $E''(0)=-\pi/8$. The weights and spectrum were chosen from the BBP identity without using any digits. This is an inverse design. The state is pure despite the fair measured noise. No assertion of a maximally mixed vacuum is required.


## VC3. The same clock gives the raw return and the future completion

Enable layers in increasing $k$, retaining a source mark. Let $P_{\ge n}$ project onto the remaining layers. Then
$$
 \begin{aligned}
 U_n&=16^n\chi_n,\qquad U_0=0,\qquad U_{n+1}=16U_n+t_n,\\
 T_n&=\frac{\langle w|P_{\ge n}G P_{\ge n}|w\rangle}
              {\langle w|P_{\ge n}|w\rangle}
     =16^n(\chi-\chi_n),\\
 U_n+T_n&=16^n\pi/16,\qquad
 0<T_n<t_n/15\le (8n+1)^{-2}.
 \end{aligned} \tag{VC2}
$$
The normalization of $T_n$ is the survival probability $16^{-n}$ of the noise clock. Its bound uses strict decrease of $t_k$, followed by the positive split. The activated susceptibility multiplied by the radix gain is the precise rational state of the zero-seeded mainline recurrence. The unactivated susceptibility **conditioned on survival** is its completion. Access to the former at finite $n$ needs no future layers. Access to the exact latter is an additional limit. The raw marginals alone are not asserted to be invariant under multiplication by 16.

An intervention at one layer changes exactly the corresponding forcing increment. For example replace one slot with $j=4$ at layer $K$ by $j=5$, leaving all else unchanged. Define
$$
 L_K=(8K+1)(8K+4)(8K+5),\quad
 p_K=16^{-(K+1)},\quad
 n_*=K+1+\lfloor\log_{16}(L_K/2)\rfloor .
$$
This mutation decreases $t_K$ by $1/L_K$ and $\chi$ by $p_K/L_K$. The raw paths agree through $K$. At $n_*$ the two raw paths differ by the same amount as the two completed paths, namely
$$
 16^{\,n_*-K-1}/L_K\in(1/32,1/2].
$$
This is also their circular distance, so their first **two** hex digits after the radix point cannot agree. A fault with exponentially small aggregate energy contrast becomes visible at a prescribed two-digit window only $O(\log(K+2))$ layers later. For the digit claim use the half-open convention at endpoints. No changes to the actual BBP source are proposed.

## VC4. The price of reading the changed digits

Consider the two simple hypotheses from VC3, with the suspect clock $K$ and slot known. Neither the measured sign record nor the truth label is provided as calibration. Compare independent fresh trials of the following stationary instruments, each returning a classical record. For a Green readout, the two effects on the one-excitation sector are $G,I-G$ and a retained coordinate is measured by the commuting basis projection. Equivalently, given the coordinate, sample an independent Bernoulli variable of parameter $g_i$. For integer gaps this can be done exactly by uniform integer rejection sampling. This is **one specified observation oracle**. Its cost need not equal that of spectroscopy or of coherent queries with access to $D$ itself.

| Record per trial | Access supplied | Trials for optimal equal-prior error at most $1/4$ as $K\to\infty$ |
|---|---|---|
| Passive vacuum signs | Any fresh $X_i$ in the ground state | Impossible |
| Unmarked Green response | $\lvert w\rangle$, only the Bernoulli bit | $\Theta(256^K(K+1)^6)$ |
| Joint Green response | Same preparation, retain $(k,a)$ and bit | $\Theta(16^K(K+1)^4)$ |
| Addressed Green response | Prepare exactly the suspect basis ket by label and shift | $\Theta((K+1)^4)$ |

These are costs for interpreting the two possible digit windows, **given the two candidates**, by choosing the correct one. In the last row preparation time and channel addressing are separate resources. Infinite preparations can equivalently be replaced by the classical label sampler where applicable.

**Proof.** For probability laws $P,Q$ put $A=\sum\sqrt{P Q}$. For independent repetitions $A_N=A^N$. With half-norm TV, $1-A_N\le d_{\rm TV}\le\sqrt{1-A_N^2}$ by bounding the smaller mass by the geometric mean and by Cauchy–Schwarz on the square-root sums and differences. Optimal equal-prior error is $(1-d_{\rm TV})/2$ by choosing the larger likelihood. Thus for $0<1-A\ll1$ the trial count is $\Theta((1-A)^{-1})$. The same order applies to a fixed worst-case error threshold $1/4$, by targeting average error $1/8$ for the upper bound.

For Bernoulli parameters $0<q\le p\le1/4$,
$$
 1-A=\tfrac12[(\sqrt p-\sqrt q)^2+
              (\sqrt{1-p}-\sqrt{1-q})^2]
 \asymp(p-q)^2/p,
$$
by rationalizing each difference. At the suspect site the gap reciprocals are of order $(K+1)^{-2}$, and their difference $1/L_K$ has order $(K+1)^{-3}$. This proves the addressed row. In the joint record, affinity is the coordinate-probability weighted sum of conditional affinities, so its deficit is multiplied by $p_K$. Erasing the coordinate instead leaves two Bernoulli parameters bounded away from zero and differing by $p_K/L_K$, which squares the clock penalty. Finally passive signs have exactly unit affinity. Neither computational completeness nor additional sign samples can restore information that this last measurement never received.

The distinction between the two output windows is guaranteed by VC3, independently of rounding of numerical estimates of $\pi$. When the calibrated gaps are already known exactly, rational computation of finite heads with a shrinking tail interval is available. The table is not a lower bound for those arithmetic algorithms.

### VC4b. A rate experiment cuts the polynomial factors with one timed bit

Here is an alternative active readout in which no reciprocal is supplied as a measurement weight. Choose a site from the clock or address it. Flip that vacuum qubit and give it an absorbing decay channel with **rate calibrated equal to** its excitation gap $d$. For time $t\ge0$ a concrete Kraus pair on the qubit is
$$
 B_0(t)=|0\rangle\langle0|+e^{-dt/2}|1\rangle\langle1|,
 \qquad B_1(t)=\sqrt{1-e^{-dt}}\,|0\rangle\langle1|.
$$
The effects sum to identity and $B_0(t+s)=B_0(t)B_0(s)$. Thus under monitoring for the first jump the survival function is $e^{-dt}$, by multiplying no-jump operators on the excited state. The **mean waiting time** is exactly $1/d$. Under the marked clock the survival law is the infinite VC2 Euclidean correlator and the mean time is $\pi/16$. This auxiliary dynamics is designed. The closed Hamiltonian alone would leave its excited eigenstate occupied forever.

Under the VC3 hypotheses put $d=(8K+1)(8K+4)$, $e=(8K+1)(8K+5)$, and $\Delta=e-d$. With entire waiting times reported, the orders of trial complexity for the same decision criterion are
$$
 \begin{array}{c|ccc}
 &\text{unmarked}&\text{joint}&\text{addressed}\\\hline
 N&\Theta(256^K)&\Theta(16^K(K+1)^2)&\Theta((K+1)^2).
 \end{array}
$$
Every order is already attained by one threshold bit per time, **jumped by $1/d$**, retaining the coordinate where specified. The time scale and knowledge of the suspect site are explicit resources. This test splits the two rival windows. It does not generally estimate the mean from one threshold.

**Proof.** The VC4 affinity argument works with densities by integration. For exponential densities $f_d(t)=d\exp(-dt)$ and $f_e$, the affinity is $2\sqrt{de}/(d+e)$, with deficit $\asymp\Delta^2/d^2$. Joint reporting multiplies the deficit by $p_K$. For the two unmarked densities $f,f'$ we have $f-f'=p_K(f_d-f_e)$ and $f(t)\ge (6/16)4\exp(-4t)$ from the original six first slots. Consequently
$$
 1-A=\tfrac12\int_0^\infty
 \frac{(f-f')^2}{(\sqrt f+\sqrt {f'})^2}\,dt
 \le \tfrac13p_K^2\int_0^\infty \exp(4t)(f_d-f_e)^2\,dt.
$$
The integral evaluates to
$$
 \frac{d^2}{2d-4}+\frac{e^2}{2e-4}-\frac{2de}{d+e-4}
 =\frac{\Delta^2}{2(d+e-4)}
 \left(1+\frac4{(d-2)(e-2)}\right)=O(1).
$$
Indeed $\Delta^2/d=(8K+1)/(8K+4)\asymp1$. These bounds prove the necessary orders.

For sufficiency the addressed threshold probabilities are bounded away from zero and one, differing by $\exp(-1)(1-\exp(-\Delta/d))\asymp\Delta/d$. The deficit is of squared order in that difference. Retaining the mark again multiplies it by $p_K$. Unmarked, the difference is $p_K$ times the addressed difference and both probabilities are $\asymp 1/d$ by the first slots for the lower bound and $1-\exp(-x)\le x$ with uniformly bounded mean gap for the upper bound. The latter mean is bounded by a convergent geometric sum with quadratic weights. Rationalizing the Bernoulli deficit as before gives order $p_K^2\Delta^2/d\asymp p_K^2$. This matches the lower bounds for the full waiting times. A probe with the same integrated signal can thus have a provably different ability to detect a localized error.

## VC5. What two levels identify, and what even all level means miss

**Rigid stationary code.** Suppose there are 15 slots at each clock, the denominators are $(8k+1)(8k+j)$ with $2\le j\le8$ integer, and multiplicities $m_j$ are nonnegative integers independent of $k$. Then
$$
 (t_0,t_1)=(47/15,106/819)
 \quad\Longrightarrow\quad (m_2,\ldots,m_8)=(0,0,6,4,5,0,0).
$$
This identifies the code up to a permutation of labels. To prove it, clear denominators in the difference between $9t_1$ and its specified value. Among the denominators $10,\ldots,16$, the primes $11,13,7$ each divide exactly one. Reduction modulo those primes gives
$$
 m_3\equiv 0\bmod 11,\qquad m_5\equiv4\bmod13,\qquad
 m_6\equiv5\bmod7 .
$$
Thus $m_5=4$. With 11 remaining, $m_6=5$ and $m_3=0$. At $t_0$ the prime 7 then gives $m_7=0$ since only six slots remain. Finally $m_2+m_4+m_8=6$ and $m_2/2+m_4/4+m_8/8=6/4$, so $m_8=2m_2$. The remaining difference at $9t_1$ is $(1/10-3/12+2/16)m_2=-m_2/40$, forcing $m_2=0$.

The finite enumeration in the receipt tests all $\binom{21}6=54\,264$ legal codes by integer cuts. There are 38 matches for $t_0$ alone and four for $t_1$ alone. The closest distinct code in the maximum norm on the two increments has distance $2/27027$, attained by $(0,1,2,9,3,0,0)$. Thus with guaranteed error strictly below $1/27027$ on both increments, nearest-code decoding recovers this code when it was transmitted. A midpoint at equality can be ambiguous. This is a finite separation bound, conditional on the code class and the error promise. If multiplicities become real weights of total 15, six levels suffice for uniqueness. Indeed $\sum_j\delta_j/(x+j)$ for the difference of two weight vectors has numerator of degree at most five by cancellation at infinity. Zeros at $x=0,8,\ldots,40$ force a zero numerator, and taking residues gives all $\delta_j=0$.

**Three-way control outside that class.** Allow individually adjustable rational positive gaps. Draw clock $k$, label $a$, and Green bit $Y$ as in VC4. On clocks $K,K+1$ and labels $a,b$, let $r_k$ be respectively $+1,-1$ and $s_c$ respectively $+1,-1$. Put
$$
 \varepsilon=\tfrac14p_{K+1}\min_{k,c}g_{k,c},\qquad
 g'_{k,c}=g_{k,c}+\varepsilon r_k s_c/p_k
$$
on these four cells only, taking the minimum there. The relative perturbations are at most $1/4$, so this is a valid effect with positive gaps. All level means, $U_n,T_n$, energy curvatures and every **pair** law of $(k,a,Y)$ agree. In fact the change of joint probability on the eight affected atoms is exactly $\varepsilon r_k s_c(2Y-1)$ and each line sum vanishes. Yet the expectation of the product $r_k s_c(2Y-1)$, extended by zero off the rectangle, increases by $8\varepsilon$. The full joint TV distance is $4\varepsilon$. This realizes a pure SO-01 interaction with no pair signal, even given arbitrarily many independent pairs. Repeated trials with known common hidden coordinates, higher energy derivatives, or joint records could supply additional information.

### VC5b. One survival probability identifies even nonstationary integer tables

Drop stationarity but retain the integer denominators of VC5 with 15 slots per clock. Allow arbitrary multiplicities $m_{k,j}$, including zero. Keep only the **unmarked no-jump bit** at a single time $\log 16$ in the rate experiment. Its exact probability is
$$
 q=\sum_{k\ge0}\sum_{j=2}^8 m_{k,j}\,16^{-B(k,j)},\qquad
 B(k,j)=k+1+(8k+1)(8k+j).
$$
Hence the base-16 digit of $q$ at position $B(k,j)$ after the radix point is precisely $m_{k,j}$. Indeed $B$ increases strictly in lexicographic order, since the increments within a row are $8k+1$ and $B(k+1,2)-B(k,8)>1$. Every multiplicity is at most 15. There are infinitely many skipped zero positions, so a carry from a tail of 15s is excluded. This proves injectivity up to relabeling within rows. From the resulting digits one obtains each $t_k$ by the original reciprocal sum, and therefore both the raw return and the mean waiting time.

More quantitatively let $M=B(n-1,8)$ for $n\ge1$. All omitted terms are at most $16^{-M-1}$ in total by the first skipped position. From any estimate $\widehat q$ with $|\widehat q-q|<16^{-M}/4$, round $16^M\widehat q$ to the nearest integer to recover the entire code through row $n-1$. This requires precision growing quadratically in $n$ measured in hex places. Exact access to the law is an idealization. A finite set of independent bit samples has no such guaranteed accuracy in general. The time scale uses the known radix and the assumed gap-to-rate calibration. In particular $q$ itself is **never normal** in this class. At most $O(\sqrt m)$ out of the first $m$ hex digits can be nonzero, because $B(k,j)$ grows quadratically. The same decay process thus has a provably sparse timed law which determines a mean whose own digit distribution is a separate question.

**Sharp trial law.** For $n\ge2$ write $L=B(n-1,7)$. To decode the first $n$ rows with worst-case failure at most $1/4$ from independent copies of this fixed bit, the minimax sample order over all such tables is
$$
 \Theta(16^{2L}).
$$
Indeed the last digit in the final row is fixed by its sum 15. Since $B(n-1,8)-L\ge9$, rounding at $L$ instead of $M$ has the same accuracy guarantee. The empirical proportion has variance at most $1/(4N)$, so Chebyshev gives the upper bound for $N\ge16\cdot16^{2L}$. Conversely consider tables differing only by moving one slot from 7 to 8 in row $n-1$. The probability difference is $16^{-L}(1-16^{-(8n-7)})$, while the two probabilities lie in $[15\cdot16^{-9},16^{-2}]$ from the first row and the minimum gap. The VC4 affinity lower bound gives the required sample order even for this pair. Exact identification from a single law and affordable statistical access are very different here.

## VC6. Arbitrary tail laws hidden behind exponentially accurate calibration

**Claim.** Keep the original gaps up to any clock $K-1$. Choose one fixed label $a$ with $j(a)=6$. For clocks $k\ge K$ allow only positive rational gaps with
$$
 g'_{k,a}=g_{k,a}+e_k,\qquad
 |e_k|\le b_k=2^{-k-2}g_{k,a},
$$
leaving all other cells untouched. Every computable real $\alpha$ satisfying $|\alpha-\chi|\le p_K b_K/2$ occurs as the resulting susceptibility, by a computable sequence of rational errors. In particular, passive signs, any prescribed finite prefix of marked level responses, and agreement of the gap expansion through **every algebraic order** are consistent both with a terminating hexadecimal susceptibility and with one normal in base 16.

**Proof.** The prescribed cell always has $g'_{k,a}\le5/24<1/4$. Its absolute gap perturbation is bounded by $D_{k,a}2^{-k-2}/(1-2^{-k-2})$, smaller asymptotically than any inverse power of $k$. Start with residual $R_K=\alpha-\chi$. Given $|R_k|\le p_k b_k/2$, choose rational $e_k$ within $b_{k+1}/32$ of $R_k/p_k$. This is effective since the original $\chi$ has the VC3 tail bound and the previous corrections are rational. Then $|e_k|<b_k$ and
$$
 |R_{k+1}|=|R_k-p_k e_k|\le p_{k+1} b_{k+1}/2 .
$$
The residual tends to zero. Equivalently the whole interval is attained when arbitrary infinite rational tables are permitted, and the computable part already suffices to separate the digit laws.

For completeness, terminating hexadecimal numbers are dense, and a computable normal tail can be appended to any finite prefix. One such tail concatenates, for $h=1,2,\ldots$, all length-$h$ hex words in lexicographic order with leading zeros. For a fixed length-$\ell$ test word, the count of internal occurrences in a uniform $h$-word has expectation $(h-\ell+1)16^{-\ell}$ and variance $O_\ell(h)$ since disjoint position ranges are independent. At most $O_\ell(16^h/\sqrt h)$ words depart from that expectation by more than $h^{3/4}$, by Chebyshev. Thus in **any initial segment** of a stage, counting atypical words pessimistically, the absolute discrepancy against frequency $16^{-\ell}$ is $o(h16^h)$ including the $O_\ell(16^h)$ boundary loss and at most one incomplete word. The preceding stage already has length $(h-1)16^{h-1}$, so division by prefix length kills this error even near the start of a stage. Summing completed-stage discrepancies has the same vanishing relative error by the geometric growth. This proves the claim for each test word. Choose an entire prefix cylinder strictly inside the allowed interval.

The single-trial marked TV against the original model is at most $\sum_{k\ge K}p_k b_k\le(32/31)p_K b_K$, by summing conditional Bernoulli distances. For $N$ independent records multiply this bound by $N$ using a product coupling. Thus even a fixed finite activated dataset can have arbitrarily weak discrimination against these rivals. The adversary programmed its target in the calibration. **This gives no conclusion on normality of the exact BBP source.** The two-level rigidity theorem and this instability theorem have explicitly different hypotheses.

## Steelman, crucible and verdict

**Steelman.** The same system should exhibit distributionally fair noise before intervention and encode the BBP law in its response. There should be a way to tell if the source law was changed.

**Crucible.** The passive sign counterfamily includes every positive choice of gaps. An activated slot swap changes an exactly located digit window, yet may require exponentially many unaddressed trials. Under the fixed stationary integer promise two calibrated increments suffice. Even without stationarity, one exact survival probability suffices under the integer gap promise. Relaxing it lets a joint change evade every two-way test. Exponentially small calibration errors can even supply arbitrary computable digit tails after a sufficiently long common prefix.

**Verdict.** VC1–VC6 are **proved here under the stated models**, with the enumeration and finite arithmetic regressions separately **checked**. The proposed inference of the source law from passive signs alone is **refuted in these models**. A natural vacuum generating the specified spectrum, a hardware realization, normality of the selected $\pi$ orbit, and any deterministic Collatz conclusion are **unestablished**. The next physical discriminator would be to swap a single gap while holding the passive detector fixed, measure both the curvature and the marked lifetime shift, and separately test the product contrast. No lifetime shift would falsify the assumed rate calibration, even if the passive signs and static curvature fit.

Run from this directory with assertions enabled.

~~~sh
python vacuum.py | cmp - vacuum.json
~~~

The [script](vacuum.py) and [receipt](vacuum.json) aggregate all $2^{15}$ sign patterns by binomial multiplicities, bracket the field response by integer square roots, check the raw recurrence and variance for 160 levels and exercise all mutations $K=0,\ldots,128$. Decimal-free brackets for affinity costs report floors of reciprocal deficits, **not exact optimal trial counts**. The unmarked Bernoulli numerical control emits zero beyond clock $K$, so both probabilities there are rational. The rate control checks the factored integral and addressed deficit. Timed decoding checks sparse digits for adversarial and stationary tables. Other controls cover all stationary codes, five signed rectangles, and 32 effective perturbations for each of five terminating targets. These are mathematical regressions without physical data.

The independent $\pi/16$ check bounds 144 common hexadecimal digits using a 150-layer Green interval and alternating arctangent intervals. In detail, for $a=\arctan(1/5)$ one has $\tan(2a)=5/12$ and $\tan(4a)=120/119$ with $0<4a<\pi/2$. Thus $\tan(4a-\pi/4)=1/239$ and $\pi/16=a-\arctan(1/239)/4$. Integrating the finite geometric expansion of $1/(1+x^2)$ bounds each omitted tail by its first omitted term with that term's sign. This check uses a different series, while sharing the same exact rational arithmetic implementation.
