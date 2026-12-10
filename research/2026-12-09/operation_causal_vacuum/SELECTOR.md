# SELECTOR

**Proved.** Applying the earlier Prime–Frobenius pulse to both half-shells gives larger packets whose selected residues share explicit blockwise weights. The weighted magnitude of the explicit negative valuations increases from the coefficient \(2-\log(16)/2\) in SE-05 to \(37/14-\log(16)/3\) and \(3061/630-\log(16)/3\). Positive packet valuations occur on a vanishing fraction of the prime-factor incidences. The lag-sum residue decodes the full digit word. Same-forcing countermodels within the original denominator rule out bounds based on the widened packets and denominator alone.

**Open.** The selected real residual bound \(\log M_{\mathrm{block}}=o(B^2)\).

## S1. Euler folding and wider frozen packets

Let \(b=16\), let \(B\) tend to infinity through powers of two, and let \(D\) be the least common denominator of \(g(n)=15r(n)\) for \(1\le n<2B\), using the frozen forcing from SE-01. It is odd. For a seed \(\theta\), put \(R_0(\theta)=\theta\), \(R_n(\theta)=bR_{n-1}(\theta)+g(n)\), and \(A_n=[DR_n(0)]_D\), with brackets the least residue. The source has seed zero. Its lane addresses \(8n-a\) have \(a=7,4,3,2\) and coefficients \(15w_a\), with \(w_a=4,-2,-1,-1\).

If an active lane address equals \(kp\) for a large odd prime \(p\), its occurrence \(n=(kp+a)/8\) contributes \(15w_a/k\) to \(pR_n(0)\bmod p\). When \(v_p(D)=1\), transport to clock 1 gives the normalized contribution
\[
 \frac{15w_a}{k}b^{-(n-1)}
 \equiv \frac{15w_a}{k}\left(\frac{2}{p}\right)^k 2^{(8-a-k)/2}\pmod p .
\]
Indeed \(4(n-1)=k(p-1)/2+(k+a-8)/2\), with \(k+a\) even. Apply Euler's criterion and the supplementary law for \(2\). Reduction of a rational modulo \(p\) inverts its denominator. The zero seed contributes nothing, and the same holds for any \(p\)-integral seed.

This is the earlier PF-02 event-to-event pulse written in a common clock-1 normalization. The new application here is the common residue across the two mod-8 subtypes and its use in widening the SELECTOR packets. [Prime–Frobenius Echo, PF-01/02](../../2026-11-04/frobenius_prime_saturation/PROOFS.md)

The possible active multiplier residues modulo 8 are \(1,4,5,6\) if \(p\equiv1\pmod4\) and \(2,3,4,7\) if \(p\equiv3\pmod4\). Substitution gives the following folded weights for the first four active multipliers in each class. Both mod-8 subtypes produce the same table.

| \(p\bmod4\) | Multipliers | Folded weights in order |
|---|---|---|
| 1 | \(1,4,5,6\) | \(60,-15/2,-3,-5/2\) |
| 3 | \(2,3,4,7\) | \(-30,-10,-15/2,15/14\) |

In particular the two single-occurrence lanes of SE-01 give the same \(60b^{n-1}\bmod p\) at clock \(n\). Changing their pole coefficients to \(a_1,a_5\) transports them to \(a_1,-4a_5\). Synchronization in that packet uses \(a_1=-4a_5\), which holds for the original \(60,-15\).

For each block \([s,e)\) use the primes in the following bands. Impose the exact endpoint conditions \(kp\le8s-7\) and \(k'p>8e-10\). The listed intervals for \(p/B\) describe those conditions up to bounded endpoint shifts. All occurrences through multiplier \(k\) are at or before \(s\), and the next occurrence is at or after \(e\).

| Block | \(p\bmod4\) | \(p/B\) | Last and next multipliers \(k,k'\) | Sum \(h_p\) of folded weights |
|---|---:|---|---|---:|
| First | 1 | \((3,8)\) | \(1,4\) | \(60\) |
| First | 3 | \((12/7,2)\) | \(4,7\) | \(-95/2\) |
| Second | 1 | \((4,12)\) | \(1,4\) | \(60\) |
| Second | 1 | \((16/9,2)\) | \(6,9\) | \(47\) |
| Second | 3 | \((16/3,6)\) | \(2,3\) | \(-30\) |
| Second | 3 | \((16/7,3)\) | \(4,7\) | \(-95/2\) |
| Second | 3 | \((8/5,12/7)\) | \(7,10\) | \(-325/7\) |

Here the blocks are \([B,3B/2)\) and \([3B/2,2B)\). Eventually each chosen \(p\) exceeds all fixed numerators and denominators in the table and exceeds \(\sqrt{16B}\), so \(v_p(D)\le1\). At its first occurrence it divides only one lane address, since addresses at a clock differ by at most five. That lane coefficient is a \(p\)-unit, so \(v_p(D)=1\). The same argument validates the additive contributions at all occurrences. For the resulting packet \(P_s\) and \(p\mid P_s\), the selected register for \(s\le n<e\) is
\[
 Z_p(n)=[(D/p)^{-1}A_n]_p=[h_pb^{n-1}]_p .
\]
The fixed-modulus prime number theorem in progressions, applied to each band, gives
\[
 \log P_B=(37/14+o(1))B,\qquad
 \log P_{3B/2}=(3061/630+o(1))B.
\]
For the union \(F=\operatorname{lcm}(P_B,P_{3B/2})\), it gives \(\log F=(1733/315+o(1))B\). The class \(1\bmod4\) union comprises \((3,12),(16/9,2)\) and the class \(3\bmod4\) union comprises \((8/5,2),(16/7,3),(16/3,6)\). Half the sum of their lengths yields the coefficient.

The literal CRT offset on each block's frozen packet is
\[
 t_s=\left\{\sum_{p\mid P_s}\frac{[h_pb^{s-1}]_p}{p}\right\}.
\]
Indeed \(A_n\bmod p=(D/p)Z_p(n)\bmod p\). Subtracting \(\sum_{p\mid P_s}Z_p(n)/p\) from \(A_n/D\) leaves a rational with denominator dividing \(D/P_s\). The packet contributions advance by multiplication by \(b\) modulo one. In particular the SE-01 offset is \(\{60b^{s-1}\sum_{p\mid P}1/p\}\). An approximation to the clock-1 reciprocal sum needs an error that survives multiplication by \(b^{s-1}\).

## S2. Exact word decoding and signed valuations

For a half-block of length \(L=B/2\), choose \(1\le d<L\), and write \(m=L-d\). Retain the integers of SE-04
\[
\begin{gathered}
 \Lambda=(b^2-1)D,\quad A_{i,d}=[A_{s+i+d}-A_{s+i}]_D,\quad
 j_i=\lfloor bA_{i,d}/D\rfloor,\quad k_i=2j_i+1-b,\\
 u_i=\Lambda+6[bk_iA_{i,d}-j_i(j_i+1)D],\\
 S_d=\sum_{i=0}^{m-1}u_i,\qquad W_d(X)=\sum_{i=0}^{m-1}k_iX^i .
\end{gathered}
\]
For \(p\mid P_s\), write \(T_p=6b(D/p)[h_pb^{s-1}]_p\bmod p\), a unit. The exact congruences are
\[
 u_i\equiv T_p(b^d-1)k_ib^i,\qquad S_d\equiv T_p(b^d-1)W_d(b)\pmod p.
\]
The normalized residues \(T_p^{-1}S_d\bmod p\) determine \(H_d=(b^d-1)W_d(b)\), since \(|H_d|<b^L\) and \(P_s>2b^L\) eventually. Then
\[
 J_d=\frac{W_d(b)+b^m-1}{2}=\sum_{i=0}^{m-1}j_i b^i
\]
recovers all \(m\) digits, including zero digits at the high end. In particular \(W_d(b)\) is odd and \(|W_d(b)|\le b^m-1\). Decoding uses the **lag-sum residues** as inputs, in addition to the frozen phase registers.

Let \(Q_0=2L\Lambda^2\), \(N_{i,d}=Q_0+S_du_i>0\), and \(E_p=v_p(Q_0)\) for any prime \(p\). With \(a=v_p(S_d)\), \(w=v_p(u_i)\), and \(v_p(0)=+\infty\), the signed exponent in this factor is
\[
 v_p(N_{i,d})-E_p
 =
 \begin{cases}
 a+w-E_p,&a+w<E_p,\\
 0,&a+w>E_p,\\
 v_p(Q_0/p^{E_p}+(S_d/p^a)(u_i/p^w)),&a+w=E_p.
 \end{cases}
\]
This follows by dividing out the smaller power of \(p\) before adding the two summands. At a prime outside the support of \(Q_0\), \(E_p=0\), and the final case can supply positive valuations when both \(S_d\) and \(u_i\) are units. The sum of all signed exponents times \(\log p\) over \(i,d,p\) equals \(\log M_{\mathrm{block}}\).

For \(p\mid P_s\) the denominator exponent is 2. If \(p\nmid b^d-1\), every \(u_i\) is a unit. The signed exponent is \(-2\) when \(a=0\), \(-1\) when \(a=1\) and zero when \(a\ge3\). For \(a=2\) positive valuation requires \(k_ib^i\) to equal a specific nonzero residue modulo \(p\), constant in \(i\). For each of the \(b\) possible \(k_i\), the clocks solving the residue equation form at most one residue class modulo \(t_p=\operatorname{ord}_p(b)\). The positive incidence count for fixed \(p,d\) is at most \(b(1+\lfloor(m-1)/t_p\rfloor)\). If \(p\mid b^d-1\), all \(u_i,S_d\) are divisible by \(p\), and the exponent is nonnegative with positivity possible only in the case \(a+w=2\).

For any integer \(T\ge1\),
\[
 \sum_{\substack{p\mid P_s\\ t_p\le T}}\frac{\log p}{t_p}
 \le\sum_{t=1}^T\frac{\log(b^t-1)}{t}\le T\log b .
\]
The omitted part is at most \(\log(P_s)/T\), so taking \(T=\lceil\sqrt B\rceil\) gives \(O(\sqrt B)\). At most \(L/t_p\) lags resonate with \(p\). Hence
\[
 \sum_{d=1}^{L-1}(L-d)\log\gcd(P_s,b^d-1)
 \le L^2\sum_{p\mid P_s}\frac{\log p}{t_p}=O(B^{5/2}).
\]
All chosen \(p\) have \(\log p\ge\log B\) eventually. The number of positive packet incidences \((i,d,p)\) is \(O(B^{5/2}/\log B)\), combining the resonant bound with the nonresonant incidence count. Here the floor term uses the same order sum, and the constant term contributes \(O(B^2/\log B)\) by the prime number theorem. Relative to the \(\Theta(B^3/\log B)\) packet incidences the positive sector has support proportion \(O(B^{-1/2})\). Its valuation depths are still open.

The primes lost to \(W_d(b)\) have product at most \(b^m-1\). Each prime outside the two losses contributes exactly \(-2\) to every factor of that lag. With \(\alpha_s=37/14\) or \(3061/630\) from S1, the magnitude of this explicit negative sector is at least
\[
\begin{aligned}
 2\sum_{d=1}^{L-1}m\big(\log P_s-m\log b-\log\gcd(P_s,b^d-1)\big)
 &\ge L(L-1)\log P_s-2\log b\sum_{m=1}^{L-1}m^2-O(B^{5/2})\\
 &=(\alpha_s-\log b/3+o(1))BL(L-1).
\end{aligned}
\]
This sharpens the negative-sector estimate in SE-05. The unpaid real cancellation stays at scale \(B^2\), with contributions from every old and new numerator prime.

## S3. Countermodels using the original denominator

The full odd common denominator satisfies \(\log D=(12+o(1))B\), the common-envelope estimate of PF-05 at horizon \(2B-1\), with the factor 15 affecting only the fixed primes 3 and 5. Directly, for \(p>\sqrt{16B}\), the survival argument of S1 applies. If \(p\equiv1\pmod4\), its first active multiple is \(p\), which occurs up to \(p=16B-O(1)\). If \(p\equiv3\pmod4\), the first is \(2p\), occurring up to \(p=8B-O(1)\). Fixed-modulus PNT gives the contributions \((8+o(1))B\) and \((4+o(1))B\). Smaller primes contribute \(O(\sqrt B\log B)\) since each prime power dividing \(D\) divides a lane address no greater than \(16B\). [PF-05](../../2026-11-04/frobenius_prime_saturation/PROOFS.md)

For the widened packet union put \(Q=D/F\). Then \(\gcd(F,Q)=1\) and
\[
 \log Q=(2047/315+o(1))B>2B\log b+cB
\]
eventually for a fixed \(c>0\). Each seed \(\theta=t/Q\), \(t\in\mathbb Z\), keeps all its orbit denominators dividing \(D\) and all \(Z_p(n)\) for \(p\mid F\) unchanged at every clock through the shell, because \(Db^n\theta=Fb^nt\). The forcing and its least common denominator remain identical.

**Proved countermodels.** For each sufficiently large dyadic \(B\), two such rational seeds give \(\Theta(B^2)\) versus \(O(B)\) for \(\log M_{\mathrm{block}}\) in both half-blocks.

For the large value, let \(\theta_*=-\sum_{n\ge1}b^{-n}g(n)\) and take \(t/Q\) within \(1/(2Q)\) of \(\theta_*\). Since \(\sum_a w_a=0\), subtracting \(1/(8n)\) from each inverse lane address gives \(g(n)=O(n^{-2})\). The completed orbit \(R_n(\theta_*)=-\sum_{k>n}b^{n-k}g(k)\) is \(O(n^{-2})\). The added seed error on the shell is at most \(b^{2B}/(2Q)=O(e^{-cB})\). With the Lipschitz spline \(K_*\) and \(C=K_*(0)=85/512\), we have \(u_i/\Lambda=1+O(B^{-2})\) uniformly. The SE-05 bounds for \(\log M_d\), with normalized lag sum \(m(1+O(B^{-2}))\), give \(\Theta(B^2)\) on summation.

For the small value, average over \(t\bmod Q\). At start \(s\), \(y=b^s t/Q\bmod1\) ranges over the full uniform \(Q\)-grid since \(b\) is a unit modulo \(Q\). Each lag observable has form \(f_i(y)=K_*((b^d-1)b^iy+\gamma_i)\), with real shifts fixed by the true forcing. Under Haar probability it is measurable with respect to \(\sigma(b^iy\bmod1)\) and has conditional mean zero given \(\sigma(b^{i+1}y\bmod1)\) by the \(b\)-translate sum of \(K_*\) and \(\gcd(b^d-1,b)=1\). Distinct clocks in a lag are orthogonal. Writing \(c_d=L^{-1}\sum_i f_i\) gives \(\mathbb E\,c_d^2\le C^2m/L^2\). The Lipschitz constant of \(c_d\) is \(O(b^L/L)\) uniformly in \(d\), by summing the geometric progression of multipliers. The same bound holds for \(c_d^2\) because \(|c_d|\le C\). Its Haar-to-grid error is therefore \(O(b^L/(LQ))\), by integrating over grid cells. Summing over all lags in the two blocks bounds the grid expectation of the sum of their purities by \(O(1)+O(b^L/Q)=O(1)\). Positivity and SE-05 give one grid seed achieving \(O(B)\) for the sum of its two log products, hence for each separately.

**Proved word freedom.** Fix one block, one lag \(1\le d<L\), and any prescribed \(m=L-d\) digit word. For every sufficiently large \(B\), a seed on the same \(Q\)-grid gives that word. The initial lag offset \(x_0\) ranges over a translated grid of mesh \(\gcd(Q,b^d-1)/Q\), since its seed-dependent shift is \(b^s(b^d-1)t/Q\). As \(x_0\) varies continuously, subsequent lag coordinates obey \(x_{i+1}=\{bx_i+\delta_i\}\) with fixed real \(\delta_i\). Append \(x_m=\{bx_{m-1}\}\), so \(\delta_{m-1}=0\). For a prescribed \(j_i\), the unique inverse branch is \(x_i=(j_i+\{x_{i+1}-\delta_i\})/b\). Each inverse step introduces at most one new breakpoint because \(x_{i+1}\) determines \(x_m\) by the forward equations. Thus the \(x_0\) map on \(x_m\in[0,1)\) is injective and piecewise affine with slope \(b^{-m}\) on at most \(m+1\) intervals. Its image contains an open interval of length at least \(b^{-m}/(m+1)\). The mesh is less than \(b^d/Q<b^{-m}/(m+1)\) eventually, uniformly in \(d\). That interval contains a grid point. The diagnostic integers \(W_d(b)\) range freely over their individual digit ranges with the widened packet fixed. This assertion concerns one lag at a time.

The constructions can also keep any prescribed fixed prime-power part of \(D\) intact by dropping that part from \(Q\), at logarithmic cost \(O(\log B)\) per prime. In particular one may require a \(3\)-integral seed and keep the full authenticated \(3\)-primary register. The proofs carry over with the smaller \(Q\) and the same strict exponential margin.

These seeds depend on the shell and differ from the source seed. They refute uniform results from the exact packet phases, forcing and original denominator. The actual complementary numerator data and zero seed remain available for a source-selected proof.

## S4. Common-clock form of the inherited Frobenius formula

Let \(D_{\mathrm{large}}=\prod_{p\mid D,\ p>\sqrt{16B}}p\) and \(D_{\mathrm{small}}=D/D_{\mathrm{large}}\). All exponents in \(D_{\mathrm{large}}\) are one and \(\log D_{\mathrm{small}}=O(\sqrt B\log B)\). Write \(w_{c}(k_0)\) for the folded weight in the first table, using \(c=p\bmod 4\). For every active multiplier \(k=8r+k_0\), with the same \(k_0\) as in that table, its normalized contribution is
\[
 w_c(k_0)\frac{k_0}{k}b^{-r}.
\]
Indeed the lane \(a\) depends only on the multiplier's residue modulo 8, \((2/p)^{8r}=1\), and \(2^{-8r/2}=b^{-r}\). These properties propagate the mod-8 subtype equality in S1 to every active multiplier. For \(1\le n<2B\), let \(h_p(n)\) be the sum of these weights over occurrences satisfying \(kp+a\le8n\), using the actual active lane at \(kp\). Then for the literal source
\[
 R_n(0)\equiv
 \sum_{p\mid D_{\mathrm{large}}}\frac{[b^{n-1}h_p(n)]_p}{p}
  + \frac{E_n}{D_{\mathrm{small}}}\pmod1
\]
The correction is \(E_n=[D_{\mathrm{large}}^{-1}A_n]_{D_{\mathrm{small}}}\). Every large-primary summand clears against \(D\) to a multiple of \(D_{\mathrm{small}}\). In particular \(E_0=0\) and \(E_n\equiv bE_{n-1}+D_{\mathrm{small}}g(n)\pmod {D_{\mathrm{small}}}\), with the rational increment reduced by inverting its remaining denominator, which divides \(D_{\mathrm{large}}\). The large-prime formula computes each primary register from the lane weights and removes it by CRT as in S1. Every active \(k\) is at most \(16B/p<p\), so the modular inverses exist. The reformulation assembles the inherited simple-prime data in one exact real chart, including primes that enter during a block. The low-prime correction can move the real phase by order one despite its small logarithmic denominator. A real estimate remains to control the displayed reciprocal-weighted sum and its low-prime correction at the actual selected value.

## Dependencies and reproduction

- S1 and S4 use the frozen source, #772 SE-01 and the earlier PF-01/02 pulse formula. The proofs spell out the necessary Euler step. Packet sizes use the fixed-modulus prime number theorem in progressions. [PF-01/02](../../2026-11-04/frobenius_prime_saturation/PROOFS.md)
- S2 uses S1 and the exact spline and product of #772 SE-04 and SE-05. The elementary order count bounds the support of the packet's positive exponents. The larger negative-sector estimate still needs the signed complement, including outside-denominator numerator primes.
- S3 uses S1, the signed-lane tail bound, and the reverse-conditioned Haar identity from SE-02 followed by grid quadrature. The Haar calculation is an existence proof for a countermodel.
- Run `python research/2026-12-09/operation_causal_vacuum/selector_probe.py` from the repository root. It authenticates both halves, tests the signed factor branches and CRT decoding and checks integer or rational finite controls without a digit oracle.
- A verdict-changing lemma would give a selected real estimate from the primary formula in S4, with explicit control of selection against the actual low-prime correction. On the product route, the proposed saving must hold after inclusion of every old and new numerator prime and discriminate the same-denominator controls above.
