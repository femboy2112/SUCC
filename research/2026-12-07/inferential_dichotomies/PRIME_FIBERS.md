# One full real prime component conditioned on the 5, 37 and 73 measurements

Fix the original zero-seeded four-tap recurrence from [the multiplace source](../../2026-12-06/interferentia_mantissa_cocycle/KNOWLEDGE_VOLUME.md). Write $\rho_p(x)$ for the canonical $p$-primary fraction of the rational $x$, and $e(x)=\exp(2\pi i x)$. A shell is the full integer interval $B\le n<2B$. The target $V_n$ may be $U_n$ or $U_{n+d}-U_n$, with fixed $d\ge1$. This section proves a joint law for one moving primary fraction at its **original real scale** and the three extracted mantissas in [MV-05–07](../../2026-12-06/interferentia_mantissa_cocycle/ROTATION.md). Its hypotheses concern the literal source throughout.

## Choose a prime which stays on the same branch of the recurrence

Select the least prime $p\in[5B,6B]$ with
$$
p\equiv 9\pmod{16},\qquad q\nmid p-1\ (q=3,5,37,73),\qquad m=\operatorname{ord}_p(16)>p^{1/3}.
$$
This exists for every sufficiently large integer $B$. The first two conditions include a fixed reduced residue class by Chinese remaindering (use residue 2 at the four odd primes). The [fixed-progression prime number theorem](https://kskedlaya.org/ant/chap-primes-in-ap.html) gives $\gg B/\log B$ primes in the interval. The exceptions have the product bound in [PE-02](../../2026-11-07/learning_yoneda/arithmetic/PRIME_EPOCH_THEOREM.md): each exceptional prime divides $\prod_{j\le(6B)^{1/3}}(16^j-1)$, so there are $O(B^{2/3})$ of them.

On the entire shell through $2B+d-1$, $p$ has its first active address at $p$, in lane 1 with weight 4. The next active multiple is $4p$, in lane 4. The intervening multiples $2p,3p$ are silent. For large $B$, $(p+7)/8\le B$ and the next birth $(p+1)/2>2B+d-1$. Thus, with $n_p=(p+7)/8$,
$$
 \rho_p(U_n)=\frac{[4\,16^{n-n_p}]_p}{p}.
$$
Taking a return multiplies the numerator by $16^d-1$ modulo $p$. For fixed $d$ this factor is nonzero at every sufficiently large selected $p$. In both cases $e(h\rho_p(V_n))=e(\xi 16^n/p)$ for a nonzero $\xi\bmod p$ whenever $p\nmid h$. This is a character of the **whole** $p$-primary fraction; it carries its actual amplitude in the real phase.

## Conditional shell theorem

Use the literal joint address of #718, equivalently $n\bmod M$ with $M=9\cdot2^a5^c$. Fix $\alpha,\gamma\ge0$ and choose $\theta>\gamma$ with $\alpha+4\theta<1/2$. Put $a=\lfloor\alpha\log_2 B\rfloor$, $c=\lfloor\gamma\log_5 B\rfloor$, and $\ell_q=\lfloor\theta\log_q B\rfloor$ for $q=5,37,73$ at large $B$. Use precisely the plateaus and markers of MV-05, including its discarded boundary starts. Denote its three return readouts by $Z_n$. These are the $\ell_q$ low numerator digits divided by $q^{\ell_q}$ after clearing the available $q$-depth. Let $\mathcal O$ record plateau, address and the three readouts; give every discarded start its own label if desired.

**Paper theorem with classical imports.** Uniformly for every address class, every complex weight $w$ of magnitude at most one that is a function of $\mathcal O$, and every $h$ with $p\nmid h$,
$$
\left|\mathbb E_{B,\mathrm{class}} w(\mathcal O_n)e(h\rho_p(V_n))\right|
\ \ll\ p^{-\eta}+B^{\alpha+4\theta-1/2}\log p=:\varepsilon_B
$$
for a constant $\eta>0$. The bound also holds for averages over the whole shell. In particular even a weight chosen after seeing the full data, assigned independently to each observed cell, obeys it. This is an averaged conditional statement; it allows individual small cells with large errors.

*Completion estimate.* Suppose $g$ has order $t\ge p^{1/4}$ modulo $p$. On any interval of $L$ consecutive exponents,
$$
\left|\sum_j e(\lambda g^j/p)\right|\ll Lp^{-\eta}+\sqrt p\,\log(2p)
\qquad(p\nmid\lambda).
$$
For the full periods use [Bourgain–Konyagin, Thm. 2.1](https://www.numdam.org/item/10.1016/S1631-073X(03)00281-4.pdf), at exponent $1/4$. On the remaining interval of length less than $t$, expand its indicator on $\mathbb Z/t$ in normalized Fourier coefficients. Their absolute sum is $O(\log(2t))$ by the geometric-series bound. For every Fourier mode, identifying $j$ with $g^j$ makes the complete twisted sum an additive character summed over a subgroup against a multiplicative character of that subgroup. Extend the character to $\mathbb F_p^\times$ and average over all characters trivial on the subgroup. Each complete Gauss sum has magnitude at most $\sqrt p$ (the trivial multiplicative character gives $-1$). This proves the interval estimate uniformly in the starting time, twist and frequency. [Gauss sum magnitudes](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf)

*Why conditioning preserves this estimate.* On each good plateau and fixed address, the three labels repeat with joint period $P_I$, a product of powers of $5,37,73$ by MV-06. Split its starts into at most $P_I$ progressions of physical step $s=MP_I$. The weight is constant on each. Since $m\mid(p-1)/4$, $v_2(p-1)=3$ and the four specified odd primes do not divide $p-1$, one has $\gcd(m,s)\le2$. Thus $\operatorname{ord}_p(16^s)\ge m/2>p^{1/4}$ eventually. Apply the completion estimate separately on these possibly clipped progressions. MV-05 gives $C=O(B^\theta)$ plateaus and $O_d(C)$ discarded starts. MV-07 gives $M\max P_I=O(B^{\alpha+3\theta})$, and the number of starts per class is $\asymp B/M$. Summing the complete-period term costs at most $O(p^{-\eta})$ after normalization; all interval end costs together give $O(B^{\alpha+4\theta-1/2}\log p)$. The discarded starts fit the same error. This proves the theorem, including incomplete periods.

**Four real coordinates.** For every interval $J$ and box $R$ in the three small readouts, uniformly over addresses,
$$
|\Pr(\rho_p(V_n)\in J,\ Z_n\in R)-|J|\operatorname{vol}(R)|
 \ll \varepsilon_B\log p+p^{-1}+B^{-(\theta-\gamma)}+B^{\alpha+4\theta-1}.
$$
Indeed the indicator of the residues $j/p\in J$ has Fourier coefficient absolute sum $O(\log(2p))$ and constant coefficient within $2/p$ of $|J|$. Apply the weighted theorem to $1_R$ at each nonzero mode and MV-07 to the zero mode. All measurements use the same physical times. In particular, this also proves the full-size prime coordinate is asymptotically independent in every interval or character test against an arbitrary bounded function of the growing three-place observation. The bin or test class and the errors for growing resolution are specified above.

## A sufficient condition for the first signed rungs

On the whole shell take $V_n=U_n$, $X=e(h\rho_p(U_n))$, $Y=e(h(U_n-\rho_p(U_n)))$ and let $P$ denote conditional averaging on the cells of $\mathcal O$. Set $K_B(h)=\mathbb E|PY|^2\in[0,1]$. The theorem with the conjugate phase of $PX$ as weight gives $\mathbb E|PX|\ll\varepsilon_B$. Since $|PX|\le1$, also $\mathbb E|PX|^2\ll\varepsilon_B$. Orthogonal projection and Cauchy–Schwarz give
$$
|\mathbb E e(hU_n)|\le O(\varepsilon_B)+\sqrt{1-K_B(h)}.
$$
In detail, $\mathbb E XY=\mathbb E(PX)(PY)+\mathbb E(X-PX)(Y-PY)$. The first term costs $\mathbb E|PX|$ and the second is bounded by $\sqrt{(1-\mathbb E|PX|^2)(1-K_B(h))}$. The known positive BBP tail gives the same limiting bound for the completed real phase at fixed $h$. Thus $\liminf_B K_B(1)>0$ would establish the [R1 absolute saving, hence R0](../../../docs/PI_NORMALITY_FRONTIER.md). Having $K_B(h)\to1$ for every fixed $h\ne0$ would suffice for normality. Neither estimate for the actual complementary factor has been established here.

There is a direct paired-time interpretation: sample a shell time uniformly, then another uniformly in its observation cell, allowing a repeat. The expected real part of $Y_n\overline{Y_{n'}}$ is $K_B(h)$. The diagonal contribution is the number of nonempty cells divided by $B$, which is $O((MC\max P_I+dC)/B)=o(1)$ at the stated growth rates. A positive asymptotic lower bound would therefore detect agreement at **distinct** genuine times. Choosing $Y=\overline X$ as a changed complementary observation keeps every prime/address law above and gives $XY=1$, with $K_B\to0$. Conversely $Y=1$ gives $K_B=1$. These controls delimit the implication and attach no distributional assumption to the authentic complement. The exact remaining signed term is $\mathbb E(X-PX)(Y-PY)$. [Finite source and hostile checks](prime_fibers.py)
## A check against self-pairing in the proposed R1 route

For the same finite instrument (address 9, local depths 2,1,1, lag 16, target state $U_n$), the exact histogram and outward trigonometric bounds give the following values. The last two shell sizes were chosen after the initial five fixtures.

| Shell start | Chosen prime | Certified interval for $K_B(1)$ | Exact self-pair contribution |
| ---: | ---: | ---: | ---: |
| 8,191 | 41,177 | [0.065277, 0.065438] | 504/8191 |
| 16,381 | 81,929 | [0.054725, 0.054886] | 886/16381 |
| 32,749 | 164,057 | [0.029687, 0.029848] | 979/32749 |

The signed distinct-time contribution is positive in the first two rows and negative in the last. The data reject extrapolating a persistent positive distinct-time contribution from the first two observations. The theorem's actual sufficient condition is an all-late-shell lower bound, and the asymptotic instrument has growing depths. These finite fixtures establish neither that condition nor its failure. The receipt also retains the early shell where every path crossed an injection boundary. [Focused checks](prime_fibers_receipt.json) · [Larger shells](prime_fibers_holdouts.json)
