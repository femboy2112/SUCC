# Where in the native dyadic clock can an entropy deficit live?

**Paper theorem, conditional on the cited SUCC arithmetic estimates.** For each of the actual deep carriers at 5, 37 and 73, essentially all its growing real-word entropy survives inspection of the first eighth of the binary address. Given those earlier digits, the remaining binary digits recover it completely. A nonnormal hexadecimal expansion of π would force a fixed positive fraction of these later **individual address depths** to reveal appreciably more about the deep carrier than about the raw return. Each carrier obeys this on the same witnessing shells. The exceptional depth sets can depend on the carrier.

## The observation and the source bound

Write all entropies in bits. Use [the deep-carrier construction at db88eaff](https://github.com/femboy2112/SUCC/blob/db88eaff02816b8c9b4fe142b1674c4a7d0372c8/research/2026-12-06/interferentia_deep_carrier/CONVOLUTION.md). Choose a uniform actual start in the stride-four shell $I_B=\{B\le n<2B:4\mid n\}$, with lag 16 and zero seed. For a chosen $p\in\{5,37,73\}$, the real phases are its deep primary return $X_p$, its literal complement $Y_p$, and their sum modulo one $V_n$. Put $b=16^4, m=\lfloor(\log_b B)/16\rfloor, q=b^m$. Abbreviate their respective bin labels by $A,S,Y$, using the half-open bins of mesh $1/q$. Let $J=(S,\kappa)$ where $Y=A+S+\kappa\pmod q$ and $\kappa\in\{0,1\}$ is the actual sub-bin carry.

Let $G_B$ record the three low return mantissas of depth $\ell_p=\lfloor(\log_p B)/16\rfloor$, the joint plateau label, and $n\bmod9$, keeping each discarded start separate. For $r\ge2$ use the nested observations
$$
 F_r=(G_B,U_n\bmod 2^r),\qquad R=\lceil\log_2 B\rceil .
$$
The next observation adds one binary digit $t_{r+1}$ of the *original state* $U_n$. Its [dyadic isometry](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md) makes the partition by the word of length $r$ exactly the partition by $n\bmod 2^r$. Knowing the shell, $F_R$ identifies $n$. The depth counts binary digits read in this experiment. Physical evolution from $n$ to $n+1$ is a different operation.

Fix $0<\alpha<3/16$, for example $1/8$, and $a=\lfloor\alpha\log_2B\rfloor$. For large $B$,
$$
 H(A\mid F_a)=\log_2 q-o(1),\qquad H(A\mid F_R)=0. \tag{1}
$$
Indeed the [DC-04 completion estimate](https://github.com/femboy2112/SUCC/blob/db88eaff02816b8c9b4fe142b1674c4a7d0372c8/research/2026-12-06/interferentia_deep_carrier/FOURIER.md) applies with $\theta=1/16, g=0$ for the quinary address exponent, and a growing dyadic address at $a$. Conditional on $F_a$ its average absolute Fourier coefficient is $O(B^{\alpha-1/4}\log B)$, uniformly through frequency $B^{1/8}$. The estimate is uniform on each address class, so average it on those classes that form $I_B$. Erdős–Turán gives mean conditional interval discrepancy $O(B^{-1/8}+B^{\alpha-1/4}\log^2 B)$. Average total variation of the $q$-bin law from uniform is at most $q/2$ times this bound. Since $q\le B^{1/16}$, this decays polynomially. Coupling to a uniform word gives entropy loss at most $h_2(t)+t\log_2q=o(1)$, where $t$ is that average total variation. This proves (1).

More generally the binary capacity and the number of possible clock indices in a fiber give, for $a\le r\le R$,
$$
 \log_2q-o(1)-(r-a)\ \le\ H(A\mid F_r)\ \le\min\{\log_2q,\log_2\lceil B/2^r\rceil\}. \tag{2}
$$
One binary digit conveys at most one bit, and each congruence class meets this integer shell at most $\lceil B/2^r\rceil$ times. In particular all but $o(1)$ bits of the growing carrier word are learned somewhere **after** $a$. No prediction of a sign for the completed orbit entered this proof.

## Two exact decompositions on the same physical starts

For any variable $Z$, put $g_r(Z)=I(Z;t_{r+1}\mid F_r)$. Put $g_r(A\mid S)=I(A;t_{r+1}\mid F_r,S)$. These quantities lie in $[0,1]$. For $a\le r<R$ write
$$
 u_r=g_r(A)-g_r(A\mid S),\qquad v_r=g_r(A)-g_r(Y).
$$
The three resulting identities are
$$
\begin{aligned}
 \sum_{r=a}^{R-1} u_r &= I(A;S\mid F_a),\\
 I(A;J\mid F_a)-I(Y;J,F_a)&=H(A\mid F_a)-H(Y),\\
 \sum_{r=a}^{R-1} v_r - I(Y;F_a)&=H(A\mid F_a)-H(Y). \tag{3}
\end{aligned}
$$
For the first and third, sum successive conditional-entropy differences and use that every variable here is determined by $F_R$. For the middle identity, given $J$, addition translates $A$ bijectively to $Y$, hence $H(A\mid F_a,J)=H(Y\mid F_a,J)$. Those proofs work verbatim for any starting depth. In particular a refinement from $F$ to $F'$ reduces the middle signed difference by exactly $I(A;F'\mid F)$.

The $u_r$ compare how much one next bit helps with and without the residual. They can have either sign. The $v_r$ compare how much that bit helps read the carrier and the output. The subtraction $I(Y;F_a)$ charges whatever the starting observer already knows about the output. For the raw signal alone, the middle identity also implies
$$
 I(A;S\mid F_a)\ \ge\ H(A\mid F_a)-H(Y)-1,
$$
since adding the carry gives at most one further bit.

## A nonnormal stream forces a positive density of later depths

By [DC-07 and its fixed-word amplification](https://github.com/femboy2112/SUCC/blob/db88eaff02816b8c9b4fe142b1674c4a7d0372c8/research/2026-12-06/interferentia_deep_carrier/SIGNAL.md), nonnormality would furnish a single fixed $k$, a deficit $\delta>0$ bits in a $k$-block of the completed stride-four return, and unbounded witnessing shells. On these shells its $m$-block deficit is at least $\lfloor m/k\rfloor(\delta-o(1))$. This uses subadditivity and the $O(m/|I_B|)$ chronological shift of each fixed-$k$ empirical law. The number of possible raw bins given a completed bin, or conversely, is at most three for large shells, so exchanging them costs at most $\log_2 3$ bits. Since $m/(\log_2B)\to1/256$, (1) yields
$$
 \liminf_{B\text{ witnessing}}\frac{H(A\mid F_a)-H(Y)}{\log_2B}\ \ge\ \frac{\delta}{256 k}>0. \tag{4}
$$
This applies to every one of the three choices of $p$. Thus (3) gives the same lower bound for each of $\sum u_r$ and $\sum v_r$, after normalization. For definiteness choose $0<h<\delta/(256k)$. For either profile $x_r=u_r$ or $v_r$, eventually $\sum x_r\ge h\log_2B$. Also $R-a\le\log_2B$ eventually because $\alpha>0$. Since $x_r\le1$, at least $(h/2)\log_2 B$ depths have $x_r\ge h/2$: those below this threshold contribute at most $(h/2)(R-a)$, and each other depth contributes at most one. There is no requirement that the depth sets for $u,v$ or for distinct carriers coincide.

An all-shell arithmetic upper bound
$$
 \limsup_{B\to\infty}\frac{\sum_{r=a}^{R-1} v_r-I(Y;F_a)}{\log_2 B}\le0
$$
for **one** carrier suffices for hexadecimal normality by (4). One sufficient, stronger target is $\sum_{r=a}^{R-1}(u_r)_+=o(\log B)$ on all large shells. Finite histograms evaluate (3); an all-shell estimate on the literal complementary phase remains open. Positive finite conditional mutual information by itself can also arise from sparse cells.

The [#719 moving-prime theorem](../inferential_dichotomies/PRIME_FIBERS.md) and [full-state entropy balance](../inferential_dichotomies/ENTROPY_BALANCE.md) give the same (2)–(3) transport on *all* shell starts for the fresh prime of that construction. Use its $A,C,Y$, set $S=C$, retain its other labels while varying the dyadic depth, and choose its permitted $L=\lfloor c\log_{16} B\rfloor$. The required inequalities are $c<\min(\eta,1/2-\alpha-4\theta)$, $0\le\gamma<\theta$. Its fixed-word obstruction again gives (4) with a positive constant depending on that depth and bad word. The moving prime and the three fixed deep primes use different arithmetic estimates and targets.

## Continuous ordinal limits and reading cost

For a fixed finite variable $A$ on a single probability space, an increasing countable observation sequence has $H(A\mid F_r)\to H(A\mid F_\omega)$ when $F_\omega=\sigma(\bigcup_r F_r)$. The finitely many conditional probabilities converge by [Lévy's upward theorem, Theorem 3.4.2](https://people.math.harvard.edu/~knill/books/KnillProbability.pdf#page=155), and bounded continuity of finite-alphabet entropy permits averaging the limit. The conclusion holds at any countable limit ordinal by taking a cofinal sequence when its limiting observation is the generated sigma-field. Perfect decoding from $F_\omega$ can coexist with positive uncertainty at every finite stage, tending to zero. Any positive discontinuous jump for a fixed target at the limit would require an additional observation at that stage.

For the actual growing target in (1), the order of limits has an exact effect. For each fixed $r\ge2$, conditioning at $r$ reveals no more than at $a(B)$ eventually. Extend $F_r$ past $R(B)$ by the full transcript. Then
$$
 \lim_{r\to\infty}\lim_{B\to\infty}
 \frac{H(A_B\mid F_{B,r})}{\log_2 q_B}=1,\qquad
 \lim_{B\to\infty}\lim_{r\to\infty}
 \frac{H(A_B\mid F_{B,r})}{\log_2 q_B}=0 .
$$
These are statements on a triangular family of actual finite shell experiments. No transfinite steps elapse along a sample path.

There is an operational cost even for adaptive reading. Starting with $F_a$, allow a deterministic policy to read successive native address bits and stop by $R$; write $K$ for the extra bits and $W$ for the stopped transcript. Conditional on any starting cell, the terminal binary strings form a prefix code, so $H(W\mid F_a)\le\mathbb E K$. This follows directly by summing the chance of visiting each internal node times the entropy of its next binary choice, which is at most one. If this policy reduces the signed balance $H(A\mid F_a)-H(Y)$ to at most zero, then
$$
 \mathbb E K\ge I(A;W\mid F_a)\ge H(A\mid F_a)-H(Y).
$$
Recovering $A$ with error probability $e$ requires $\mathbb E K\ge H(A\mid F_a)-h_2(e)-e\log_2(q-1)$, by recording the error indicator and the remaining incorrect label. This cost concerns the specified port. A separate register carrying the answer, or timing whose decision consults an unobserved bit, changes the experiment.

## Controls and provenance

The [exact probe](clock_depth_probe.py) keeps the actual integer chronology, zero-seeded state, $d=16$ return, joint cuts and low mantissas. Its two finite shells use $\ell_p=1$, $q=16$ and start depth two. Counts are checked via exact rationals $2^{N H(X\mid F)}=\prod_fn_f^{n_f}/\prod_{f,x}n_{f,x}^{n_{f,x}}$; displayed logarithms are descriptive. It checks all successive depths, all three carriers, actual sub-bin carry occurrences, native dyadic congruences and low digits independently projected from the full return. The [receipt](clock_depth_receipt.json) preserves each profile.

Three controls isolate the inference. For independent fair bits $X,M$, target $X$, residual $X\oplus M$, and clock order $M,X$, the two signed $u_r$ are exactly $-1,+1$. For a uniform odd grid both a copy and its negative share the full word with the carrier; the two output supports are the entire grid and a point. Finally a high $k$-bit word of a uniform $2k$-bit clock is independent of its low $k$ digits. Its additive inverse as residual locks every output. This supplies positive-rate coupling behind every fixed prefix; equation (1) alone allows such locking.

The older [Oily–Macaroni source bridge](../../2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md) proves cancellation on an auxiliary log-phase law; [its primitive-grade calculation](../../2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md) retains the source grammar and phase. The parallel [ordinal-strands protocol and packet calibration](https://github.com/femboy2112/SUCC/tree/8c396c3d83cfd94406b99c979628c1d987a7a832/research/2026-12-06/interferentia_ordinal_strands) already specify escaped-suffix controls and a different order-of-limits experiment for the unwrapped packet error. [Principia's observation-horizon discussion](../../../docs/principia_observatoris/04_horizons_completion.md) distinguishes a declared observer and a reachable measurement. Here the witnessed object is the new binary-clock entropy profile on the literal projected carrier. The unsigned and signed sums, the two limit orders and the conditional implication (4) are paper results. An established bound excluding (4) for the selected real returns would change the normality verdict.
