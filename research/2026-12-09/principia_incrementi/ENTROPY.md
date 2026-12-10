# An unconditional entropy saving on the selected orbit

**EN-1 to EN-4 · PROVED LOCAL with a classical input.** This controls the rounded branch deficit $K_M$ of [CH-5](../principia_interferentiae/INCREMENTS.md) directly on the true completed orbit. A departure from a long reverse-predictable cycle has a logarithmic entropy cost. This strengthens the consequence of a single clock escape, though the normalized saving still tends to zero.

Take $b=16$, $\beta=15\pi/16$, $Y_n=\{b^n\beta\}$, and $\mu_I$ the empirical law on a finite interval $I$ of clocks. Write $K_M(I)=K_M(\mu_I)$ for integer $M\ge1$. All logarithms are natural unless explicitly based. Fix $\alpha>7.10321$, for example $\alpha=8$. Uniformly as $B/M\to\infty$, put $X=B/M$. Then

$$
 |I|\big(\log b-K_M(I)\big)\ge \log X-O_\alpha(1),\qquad I=(B,\lfloor\alpha B\rfloor]. \tag{1}
$$

$$
 B\big(\log b-K_M([1,B])\big)
 \ge \frac{(\log X)^2}{2\log\alpha}-O_\alpha(\log X). \tag{2}
$$

Intervals in these formulas contain only integers. In (1) the scale factor 8 covers three consecutive dyadic shells *pooled before conditioning*. The bound does not apply separately to those three shells. For the prefix use the empirical law on that prefix. The parameter $M$ can be much larger than the aperture for chart approximation because the proof uses the true rounded law. No claim is made that the error in CH-5 (3) is smaller than this saving.

## EN-1. From hard predecessor errors to rounded ambiguity

Let $n$ be uniform on $I$. Write $d_n=\lfloor bY_n\rfloor$, so $bY_n=d_n+Y_{n+1}$. Round $bM Y_n$ stochastically to obtain $A M+C$ modulo $bM$, $0\le A<b$, $0\le C<M$. Then $\log b-K_M(I)=H(A\mid C)$. For integer $r\ge1$ put $R=b^r$, $F=MR$, $j_n=\lfloor F Y_{n+1}\rfloor$. The following bound has no arithmetic hypothesis:

$$
 H(A\mid C)\ge(1-1/R)H(d_n\mid j_n). \tag{3}
$$

Indeed write $j_n=Rk+l$. The real number $M Y_{n+1}$ is in $[k+l/R,k+(l+1)/R)$. For every point in this fine cell, rounding to $k$ has probability at least $1-(l+1)/R$, and rounding to $k+1$ has probability at least $l/R$. These two common parts have total probability $1-1/R$ independently of $n$. Split off those outcomes by a mixture coin of that probability. Conditional on the common part and the fine cell, the endpoint choice is independent of $d_n$. Given that endpoint, $C$ is fixed and $A$ is $d_n$ plus the known overflow modulo $b$. Even if $M=1$, retaining the endpoint distinguishes the overflow. Reveal the mixture coin, fine cell and endpoint to the decoder. Conditioning cannot increase entropy, proving (3). No independence assumption on the orbit is used.

## EN-2. Every late long interval has an expensive reverse error

For each occupied cell $j$ choose a most frequent predecessor digit $a(j)$, with fixed tie breaking. Set $a(j)=0$ on empty cells. Call clock $n$ an error when $d_n\ne a(j_n)$. Put $E$ equal to their number, $m_j$ equal to the cell count and $H_*=|I|H(d_n\mid j_n)$. Two elementary bounds are

$$
 H_*\ge E,\qquad
 H_*\ge\log m_j\quad\text{if cell }j\text{ has any error}. \tag{4}
$$

For the first bound use the conditional entropy lower bound $-\log p_{\max}\ge1-p_{\max}$ on each cell. For the second group a minority digit against the rest. With nonzero integer counts the smallest positive binary entropy in a row of mass $m_j$ is $h_2(1/m_j)$, and $m_j h_2(1/m_j)\ge\log m_j$.

On a consecutive run of correct clocks, the backward update is the deterministic map

$$
 j_{n-1}=a(j_n)F/b+\lfloor j_n/b\rfloor.
$$

This holds even if $M$ is not a radix power, since $b\mid F$. A run of length $v>F$ thus has a periodic digit prefix of length at least $v-F$, of period at most $F$. Run the map from the right and at most $F$ steps precede its eventual cycle. If an error clock immediately precedes this correct run, its own cell is the next state on that cycle and occurs at least $\lfloor(v-F)/F\rfloor$ times on the correct run. This is the source of the logarithm in (4).

Let $I=(B,D]$, $D=\lfloor\alpha B\rfloor$. Choose $7.10321<\nu<\alpha$. By [Zeilberger and Zudilin](https://arxiv.org/abs/1912.06345), the irrationality exponent of $\pi$ is below $\nu$. The same upper threshold holds for $\beta$, since multiplying any approximants by $16/15$ changes denominators by at most a fixed factor and we have strict exponent slack. This is the Diophantine input also used in [Chronos](../operation_causal_vacuum/CHRONOS.md). We use it to bound initial periodic runs of **all** periods up to $F$ at once.

If the initial correct run has length $U>F$, matching digits from positions $B+2$ through $B+1+U-F$ to a periodic continuation gives a rational approximant of denominator at most $b^{B+1}(b^F-1)$ and error at most $b^{-(B+1+U-F)}$. The reduced denominators grow uniformly with $B$ because the error tends to zero and $\beta$ is irrational. Therefore for all sufficiently large $B$,

$$
 U\le(\nu-1)(B+1)+(\nu+1)F. \tag{5}
$$

The bound holds trivially for $U\le F$. This is an asymptotic assertion, with no effective onset claimed.

Choose $r=1$, so $F=bM=o(B)$. By (5) at least $c_\alpha B$ clocks remain after the initial correct run, for a fixed positive $c_\alpha$. If $E\ge 2\log X$, (3) and (4) suffice. Otherwise $1\le E<2\log X$. The remaining clocks partition into $E$ segments, each starting with an error and followed by a possibly empty correct run. Let $n$ be the error preceding a longest such run of length $v\ge c_\alpha B/E-1$. In particular $v/F\gg_\alpha X/E\to\infty$.

**Using actual future digits removes the constant loss in (3).** Put $L=\lfloor(v-F)/2\rfloor$. The cells from $j_n$ through $j_{n+2L}$ lie on a single cycle of period $p\le F$. Within the cycle the backward map is bijective. For each $1\le h\le\lfloor L/p\rfloor$, the cell $j_{n+hp}$ equals $j_n$, and the $L$ digits immediately following clock $n+hp$ agree with the $L$ following $n$. Indeed all those digits are correct and corresponding states on the cycle agree. Group clock $n$ with $\lfloor L/(2p)\rfloor$ of these later clocks. This gives a group $G$ of size $m$ with

$$
 m\gg_\alpha X/E,\qquad |Y_{s+1}-Y_{t+1}|\le b^{-L}\quad(s,t\in G).
$$

In this group there is exactly one error and the others have the same correct digit. The values $M Y_{s+1}$ share an integer part because the fine cell is fixed. The common endpoint mass from the proof of (3) is now at least $1-M b^{-L}$, by using the range of these values in place of $1/R$. Thus the group pays at least $(1-M b^{-L})\log m$ in unnormalized rounded conditional entropy. The loss $M b^{-L}\log m=o(1)$ holds uniformly because $L\gg_\alpha B/\log X$, $M\le B$ and $m=O_\alpha(B)$.

On the complement of $G$, reselecting majorities still leaves at least $(E-1)/2$ errors. To see this, first remove the one error. Among the original majority occurrences in its row at most half were grouped with it. In each row, every digit count remaining is at least half its value after removing just that error. The minimum number of errors is the minimum, over predictors, of a nonnegative linear function of those counts. Apply (3) and (4) on the complement, and reveal group membership for the full law. This gives

$$
 |I|H(A\mid C)
 \ge \log X-\log E-O_\alpha(1)+(1-1/b)(E-1)/2
 \ge \log X-O_\alpha(1).
$$

The second inequality holds because a positive linear term dominates $\log E$. This proves (1).

## EN-3. Pooling the cost without a chart error

Use endpoints $D_j=\lfloor B/\alpha^j\rfloor$. On $(D_{j+1},D_j]$, apply (1) to the contained subinterval $(D_{j+1},\lfloor\alpha D_{j+1}\rfloor]$ with the **same** $M$. Conditioning on the subinterval label can only lower $H(A\mid C)$, so the unnormalized costs add as lower bounds. Retain only indices with $D_{j+1}/M$ above a sufficiently large fixed threshold. The sum of $\log(D_{j+1}/M)$ over those indices is $(\log X)^2/(2\log\alpha)+O_\alpha(\log X)$ by summing an arithmetic progression and paying at most a constant per floor. The lower-order losses total $O_\alpha(\log X)$. This proves (2).

For clarity, a general finite version gives a direct upper bound on the original deficit. On any measured interval compute the actual $m_j$ and $E$ at one chosen guard. Then

$$
 K_M(I)\le\log b-\frac{1-b^{-r}}{|I|}
 \max\left(E,\sum_{j\text{ with errors}}\log m_j\right). \tag{6}
$$

The sum is allowed because the second argument of (4) is local to each cell. The arithmetic input makes (6) nontrivial over the pooled intervals without measuring any digits. Complete maximal entropy would require a substantially stronger lower bound on the actual predecessor entropy. Equation (6) by itself cannot certify it.

## EN-4. Sharpness of the order and failure on single dyadic shells

Take the comparison $x=\sum_{j\ge0}b^{-4^j}$. Its irrationality exponent is at most five. Indeed the truncation with denominator $Q_j=b^{4^j}$ is reduced and the remaining tail is at most $2/Q_j^4$. Given a large denominator $q$, take the first $Q_j>4q$, so $Q_j\le(4q)^4$. A rational of denominator $q$ differs from the truncation by at least $1/(qQ_j)$, and subtracting the tail still leaves at least $1/(2qQ_j)$. This is the same sparse-seed mechanism as in [the earlier additive controls](../../2026-12-06/interferentia_additive_tacks/ADDITIVE_TACKS.md).

On any fixed-ratio late interval, the comparison has $O_\alpha(1)$ nonzero predecessor digits, and $O(\log B)$ on a prefix. For $M\ge2$ there is no overflow in stochastic rounding because $Y_{n+1}\le1/(b-1)<1-1/M$. For $M=1$ the sum of overflow probabilities is bounded by $O_\alpha(1)$ on the former intervals and $O(\log B)$ on prefixes by geometric summation of each nonzero digit's influence. Thus $H(A\mid C)\le H(A)\le h_2(\Pr(A\ne0))+\Pr(A\ne0)\log(b-1)$ gives the matching orders $O_\alpha((\log B)/B)$ and $O((\log B)^2/B)$ for fixed $M$. These orders also match for $M\le B^\delta$ with fixed $\delta<1$.

At $B=4^j$ the comparison has only zero predecessor digits on $(B,2B]$. Consequently $K_M=\log b$ there for **all** $M\ge2$. This refutes extending (1) to every individual dyadic shell from the same irrationality-exponent hypothesis. The constant completed lock has zero predecessor cost on every interval. Both comparisons can be supplied by changing the initial lift in the same forced recurrence. Neither is the literal zero-seeded trajectory.

**Next discriminator.** The rate question remains whether the actual zero boundary forces much more frequent departures from low-entropy backward predictors, with near-uniform predecessor distributions at growing depths. Finite irrationality type alone permits the sparse comparison above. The present saving is quantitative and unconditional on the stated selected intervals. It is far too small to imply normality or even a uniform positive entropy rate.

## EN-5. Reproducible finite check

The following standalone Python 3 probe checks (3), (6), the backward update and the repeated-cell count using rational orbits. For integer row and cell counts, the exponential of unnormalized conditional entropy is the product of row masses raised to themselves divided by the corresponding cell product. The soft counts have an extra multiplier $q$. The two assertions for (6) use $P=\prod_{j\text{ with errors}}m_j$ and the stronger finite test $(11/4)^E\ge e^E$. Here $e<11/4$ follows immediately by bounding the exponential series tail from $1/4!$ by a geometric series of ratio $1/5$.

**OBSERVED.** One run printed `1701 24221 40`. All 1,701 cases passed. Replacing the quotient by the remainder broke 24,221 individual updates. Dropping the prefactor in (3) failed on 40 orbits. These controls test finite identities and inequalities. The asymptotic estimate uses the proof above.

```python
from collections import Counter
from math import prod

def factors(rows):
    masses = [sum(row.values()) for row in rows.values()]
    return (prod(c**c for c in masses),
            prod(c**c for row in rows.values() for c in row.values() if c))

cases = mutation = sharpen = 0
for b in (2, 3, 16):
    for M in (1, 2, 3):
        R, F = b, b*M
        for q in range(2, 20):
            for a in range(q):
                y = a
                h, s, obs = {}, {}, []
                for n in range(25):
                    jm = F*y//q
                    d, y = divmod(b*y, q)
                    j = F*y//q
                    assert jm == d*(F//b) + j//b
                    mutation += (jm != d*(F//b) + j%b)
                    h.setdefault(j, Counter())[d] += 1
                    obs.append((j, d))
                    k, u = divmod(M*y, q)
                    for g, w in ((0, q-u), (1, u)):
                        s.setdefault((k+g)%M, Counter())[(d+(k+g)//M)%b] += w
                sn, sd = factors(s)
                hn, hd = factors(h)
                z = q*(R-1)
                assert sn**R * hd**z >= sd**R * hn**z
                sharpen += (sn * hd**q < sd * hn**q)
                P = prod(sum(row.values()) for row in h.values() if len(row)>1)
                E = sum(sum(row.values()) - max(row.values()) for row in h.values())
                assert sn**R >= sd**R * P**z
                assert sn**R * 4**(z*E) >= sd**R * 11**(z*E)
                pred = {j: row.most_common(1)[0][0] for j, row in h.items()}
                v = 0
                for n in range(24, -1, -1):
                    j, d = obs[n]
                    if d == pred[j]:
                        v += 1
                    else:
                        if v > F:
                            assert sum(t[0] == j for t in obs[n+1:n+1+v]) >= (v-F)//F
                        v = 0
                cases += 1
print(cases, mutation, sharpen)
```

## EN-6. Stability on the raw and recombined phases

**PROVED LOCAL.** Both (1) and (2) hold with $K_M$ computed on any perturbed phases $Z_n$ satisfying $\|Z_n-Y_n\|_{\mathbb T}\le C_0/n^2$ at the observed clocks, for fixed $C_0$. The constants may depend on $C_0$. No recurrence is required of $Z$.

Indeed retain the exact $d_n,j_n$ for prediction. On the interval in (1) each individual rounding probability on the $bM$ grid changes by at most $\varepsilon=C_0 bM/B^2$, by the Lipschitz bound for a linear interpolation hat. For either of the two endpoints specified in EN-1 subtract $\varepsilon$ from the common lower mass, truncating at zero. This works even across the circle seam because the hats are periodic. The two lower masses still sum to at least $1-1/b-2\varepsilon$ when $R=b$. Trim them proportionally in each fine cell to this same total. Conditioning as in (3) gives the altered factor with the hard entropy unchanged. For the matched group the common mass is at least $1-Mb^{-L}-2\varepsilon$. In the proof of (1), the first factor eventually exceeds $1/2$ and the added group loss is $O_{\alpha,C_0}((\log B)/B)=o(1)$. The complement still pays at least $(E-1)/4$. Pooling gives (2) with exactly the same leading term.

In particular this applies to the **literal raw recurrence** $Z_n=\{R_n\}$ by the positive tail bound in [Chronos](../operation_causal_vacuum/CHRONOS.md). It also applies to every recombined chart from [CH-1](../principia_interferentiae/CHARTS.md). Explicitly, let $D_0$ be the last observed clock and take $N\ge D_0+\lceil 2\log_b D_0\rceil$, $D_0\ge2$. For any admissible divisor $D$ of the odd denominator of $R_N$, use CH-1's $c_D,z_D$ and store $w_D=[z_D+c_D D^{-1}]_{b^N}$. At $t=N-n$ put

$$
 Z_n=\left\{\frac{[c_D b^{-t}]_D}{D}+\frac{[w_D]_{b^t}}{b^t}\right\}
     =\{(z_D+c_D/D)b^{-t}\}.
$$

The equality follows by clearing $D b^t$ and comparing modulo each coprime factor. Since $0\le R_N-z_D-c_D/D<1$ and $b^N\beta-R_N=O(1)$, the phase error is $O(b^{-t})=O(D_0^{-2})$ uniformly in the chart. Even $N=D_0+1$ suffices for the two conclusions. For (1) restrict first to $(B,\lfloor\alpha'B\rfloor]$ with fixed $7.10321<\alpha'<\alpha$. For (2) use $[1,\lfloor B/2\rfloor]$. Both restrictions leave linear terminal slack and preserve the leading bounds up to their stated errors. Pooling can only increase the unnormalized conditional entropy. The result concerns stochastic rounding **after** recombination. The loss in estimating mutual information of separately quantized chart words in CH-5 (3) can be larger than this saving.

## EN-7. A logarithmic cost for the actual hard chart branches

**PROVED LOCAL using AR-1.** Take $I=(B,8B]$, $N=8B+1$ and the prime bank of CH-1 at scale $4B$, with its fixed $0<\gamma<1/2$. Use the same $X_p,F_p$ but store $w_D$ modulo $b^{7B}$ so all clocks are available. Here $D=Q_3Q_5p$, $t=N-n$. There is **no auxiliary random rounding**. Write $U=\lfloor bM X_p(t)\rfloor$, $V=\lfloor bM F_p(t)\rfloor$ and split the sum as

$$
 [U+V+1]_{bM}
 = A_p M+C_p,\qquad 0\le C_p<M .
$$

For every fixed $0<\epsilon<1$ there are $c_1,c_2>0$ such that outside at most $\lceil B^\epsilon\rceil$ primes, simultaneously for all integers $1\le M\le c_1\log B$, for all sufficiently large $B$,

$$
 |I| H(A_p\mid C_p,U)=|I| H(V\mid [V]_M,U)\ge c_2\log B. \tag{7}
$$

The equality holds because given $U$, the sum and its remainder are translations of $V$ and $[V]_M$. In particular the actual chart branches satisfy

$$
 I\left(\lfloor U/M\rfloor;\lfloor V/M\rfloor\mid [U]_M,[V]_M\right)
 \le \log b-c_2\frac{\log B}{|I|}. \tag{8}
$$

Here the two residues are exactly the $M$-words at the next clock since both chart phases advance by multiplication by $b$ modulo one (extend to $t=0$ by the same formulas). Conditioning on both residues isolates the mutual information of the predecessor branches. The unconditioned sum also obeys $|I|H(A_p\mid C_p)\ge c_2\log B$.

The same estimate (7) holds interchanging $U,V$. Use the predictor of EN-2 with $F=bM$. On $I$ the joint law of $U$ and the displayed sum is within $O(B^{-\xi})$ in TV of the independent product of a uniform $U$ and the rounded comparison law, for some $\xi>0$ outside $O(B^{\epsilon/2})$ primes simultaneously in this aperture. Indeed the [CH-1 proof](../principia_interferentiae/CHARTS.md) at exponent $\epsilon/2$ works unchanged on this longer interval. Its pair bounds are [AR-1](../principia_interferentiae/ARITHMETIC.md) on $7B$ consecutive clocks, and the terminal error still sums to $O(1)$ over $1\le t\le7B$. The entropy error is $O(B^{-\xi}\log B)$ by coupling the joint laws and their projections to $(U,C_p)$. Under the comparison law conditioning on $U$ has no effect. The same comparison holds for $V$ since subtracting a uniform word from any fixed sum yields a uniform word. Fix $0<\eta<\min(\xi,1)/2$. If $E\ge B^{1-\eta}$, (3) and (4) give (7).

Otherwise the longest correct run following an error at $n$ has $v\gg B^\eta$ by (5). Use $L$ as in EN-2 and denote the cycle period by $a\le bM$. On the progression

$$
 \mathcal S=\{n+ha:1\le h\le\lfloor L/a\rfloor\}
$$

the digits $d_s$ all equal the majority digit, distinct from $d_n$. For $s\in\mathcal S\cup\{n\}$, the following $L$ digits agree with a common periodic expansion of period $a$. Denote its value by $y_*$, allowing $1$ for an all-maximal expansion. The denominator divides $b^a-1$. Also $N-s\ge L$, so the chart recombination error is $O(b^{-L})$ here.

**Discrepancy on the selected progression.** For some fixed $\kappa>0$ the values $X_p(N-s)$ on $\mathcal S$ have interval discrepancy $O(B^{-\kappa})$ outside $O(B^{\epsilon/2})$ primes for each $M\le\log B$. To verify this, on the full interval $(n,n+L]$ the unit columns $e(k X_p(N-s))$ have pairwise inner products $O(B^{-c})$ for $1\le k\le B^\rho$, $0<\rho<1/2$, by AR-1 at length exponent $\eta/2$. The common primary cancels and $k<p$. For any $J=\lceil B^{\epsilon/2}\rceil$ columns the Gram norm is at most $1+O(J B^{-c})$ by row sums. Project against the progression indicator. With normalized inner products on the full interval, the average squared progression mean is at most
$O((L/|\mathcal S|)(1/J+B^{-c}))$.
Since $L/|\mathcal S|=O(\log B)$, Fejér smoothing and Cauchy–Schwarz bound average discrepancy by

$$
 O\left(B^{-\rho/2}+\log B\sqrt{(\log B)(1/J+B^{-c})}\right).
$$

Indeed enlarge and shrink each interval by $B^{-\rho/2}$ at both ends and convolve with the normalized Fejér kernel of order $\lfloor B^\rho\rfloor$. The mass outside distance $B^{-\rho/2}$ is $O(B^{-\rho/2})$ by integrating $O(B^{-\rho}\|x\|_{\mathbb T}^{-2})$. The two convolutions therefore bracket the indicator up to that error. Their nonconstant coefficients are $O(1/|k|)$ by the interval integral, so the squared-mean estimate gives the displayed bound after summing. This is $O(B^{-\kappa})$ for some $0<\kappa<1$. Taking the worst $J$ primes proves the assertion. The progression depends on $M$ and the completed orbit alone, so this choice of columns is valid.

**Separating the carry exactly.** Choose $0<\theta<\min(\eta,\kappa)/2$ and $c_1\le1$ so $b^{bM}\le B^\theta$ in the claimed range. Write $M y_*=k_0+u_*$, $0\le u_*<1$. Each $u_p(s)=\{bM X_p(N-s)\}$ has reduced denominator divisible by $p>4B$ because the local charge is nonzero and $p\nmid bM$. Its denominator is at most $D=O(B^3)$ by the primary depths in [CM-05](../principia_communionis/ECHO.md). Thus $u_p(s)$ differs from $u_*$, $0$ and $1$ by at least $1/(D B^\theta)$. The approximation error $O(Mb^{-L})$ is smaller. Subtracting $u_p(s)$ before taking the second floor therefore makes the integer sum exactly

$$
 [d_s M+k_0+\mathbf1_{\{u_p(s)<u_*\}}]_{bM}.
$$

The side of the threshold occupied by the error clock has length at least $B^{-\theta}$, including the case $u_*=0$ where the occupied side has length one. Restrict also to the error's exact $U$-bin. The corresponding interval for $X_p$ has length at least $B^{-\theta}/(bM)$. By discrepancy, at least $\gg B^{\eta-\theta}/(\log B)^2$ progression clocks occupy this interval. They have the same $(C_p,U)$ as the error and a distinct $A_p$ since the digits differ. Applying the second row bound of (4) to these actual counts proves (7). For the symmetric bound, instead restrict to the bin $U_s=[U_n+(d_s-d_n)M]_{bM}$, common to the progression since $d_s$ is constant there. On that same threshold side the shift of $U_s$ cancels the shift of the sum, giving $V_s=V_n$ exactly. The length and count estimates are unchanged. The exceptional sets over $O(\log B)$ resolutions together have size $o(B^\epsilon)$.

This argument uses the rational grid of the added prime to protect a single rare clock where the TV comparison alone would be insufficient.

## EN-8. Exact accounting for the pooled chart increment

**PROVED LOCAL.** Write $x=\lfloor U/M\rfloor$, $u=[U]_M$ and similarly $y,v$ for $V$. Denote by $U_M,V_M$ the $M$-words on the original interval. For the pooled hard mutual-information increment $\Delta=I(U;V)-I(U_M;V_M)$ define

$$
 L_X=I(x;v\mid u),\quad L_Y=I(y;u\mid v),\quad
 \tau=I(u;v)-I(U_M;V_M).
$$

The chain rule gives the exact identities

$$
 \begin{aligned}
 \Delta-\tau
 &= I(x;y\mid u,v)+L_X+L_Y\\
 &= H(y\mid v)-H(V\mid v,U)+L_X\\
 &= H(x\mid u)-H(U\mid u,V)+L_Y .
 \end{aligned}
$$

Thus (7) and its symmetric form need only the smaller of the two measured cross terms, giving

$$
 \Delta\le \log b-c_2\frac{\log B}{|I|}+\min(L_X,L_Y)+\tau. \tag{9}
$$

The signed endpoint term satisfies $|\tau|\le 2h_2(1/|I|)$. Indeed both word-pair laws mix the same common clocks with one endpoint each. Revealing the Bernoulli endpoint label changes each mutual information by the difference between two mutual informations with that label, of magnitude at most its entropy. The conditional mutual informations after revealing the label agree because each endpoint is deterministic.

**At $M=1$ this gives the full pooled increment bound** $\Delta=I(U;V)\le\log b-c_2(\log B)/|I|$, since the residues and coarse words are constant. At larger $M$, (9) retains the measured correction. Even the endpoint bound alone is of the same order as the saving. The available entropy-continuity estimate does not show the corrections are negligible. A sharper control of their signs or magnitudes would be needed for that conclusion.

## EN-9. A full bound for the mean of the first chart increments

**PROVED LOCAL.** The cross terms in (9) can be avoided when averaging from resolution one. For the same pooled interval and bank, reducing constants if needed, outside at most $\lceil B^\epsilon\rceil$ primes simultaneously for $1\le j$ with $b^j\le c_1\log B$,

$$
 H(V_{b^j}\mid U_{b^j})\ge c_2 j\frac{\log B}{|I|},\qquad
 \frac{I(U_{b^j};V_{b^j})}{j}\le\log b-c_2\frac{\log B}{|I|}. \tag{10}
$$

Here subscripts are resolutions. The second left side is exactly the mean of the first $j$ consecutive information increments, since the resolution-one information vanishes.

Put $W=V_{b^j}$ and $P=U_{b^j}$. The chain rule from least significant digit to most significant gives
$H(W\mid P)=\sum_{i=1}^j H([W]_{b^i}\mid [W]_{b^{i-1}},P)$.
For each term put $h=j-i$, $s=n+h$, $M=b^{i-1}$. Restrict the shifted clock to $B+j<s\le8B$, losing nothing in a lower bound on unnormalized entropy by revealing membership. The two reduced words modulo $b^i$ are the resolution-$b^i$ words at $s$. The extra conditioning on $P$ fixes $h$ more primary digits. Apply the EN-7 predictor on the restricted interval, where (5) still leaves a linear margin since $j=O(\log\log B)$.

For large $E$, apply CH-1 at resolution $b^j$ on the full original interval. In its comparison law $P$ is independent of the rounded sum. Reducing that sum modulo $b^i$ gives the rounded law at resolution $b^i$ of $Y_{n+h}$, since $b^jY_n$ and $b^iY_{n+h}$ differ by a multiple of $b^i$. Thus the comparison conditional entropy is the rounded branch entropy on the shifted interval, which dominates the restricted cost after weighting by the restricted fraction. The same TV entropy error as in EN-7 is absorbed.

For small $E$, on the EN-7 progression in $s$ use discrepancy of $X_p(N-s+h)$. The proof is unchanged since the clock shift only changes the nonzero residues in AR-1. To match the error's entire $P$ and threshold side, use a single interval of length at least $B^{-\theta}/b^j$ in this earlier phase. Indeed $\{b^j X_p(N-s+h)\}=\{b^i X_p(N-s)\}$. Matching $P$ fixes the primary word at $s$ and the same argument gives a repeated row with distinct predecessor digits. This proves the stated cost per term. There are $O((\log\log B)^2)$ pairs $(i,j)$, absorbed in the exceptional budget of EN-7. Summing proves (10). This controls the mean even when the sign of an individual endpoint correction remains unresolved.

## EN-10. Two public offsets extend the aperture to a power of the clock

**PROVED LOCAL.** Use EN-7's pooled interval, terminal and prime bank. For a public label $R$ uniform independently of the clock define

$$
 U_m^R=[\lfloor m X_p+\lambda_m(R)\rfloor]_m,\qquad
 V_m^R=[\lfloor m F_p-\lambda_m(R)\rfloor]_m.
$$

The opposite translations preserve the sum of the underlying phases. The two choices below give distinct observation rules.

* For a binary label $R\in\{0,1\}$ take $\lambda_m(R)=R/2$ in grid units.
* For $R\in\{0,\ldots,12\}$ take $\lambda_m(R)=mR/13$. This translates the phases by $\pm R/13$ independently of resolution, so the partitions are nested along radix powers.

For every fixed $0<\epsilon<1$ there are $a_0,c_0>0$ such that outside at most $\lceil B^\epsilon\rceil$ primes, simultaneously at all indicated scales for all sufficiently large $B$, both rules satisfy

$$
 |I|H(V\mid [V]_M,U,R)\ge c_0\log B,\qquad
 (U,V)=(U_{bM}^R,V_{bM}^R),\quad bM\le B^{a_0}. \tag{11}
$$

For the thirteen phase translations require $13\nmid M$. The symmetric inequality interchanging $U,V$ also holds. Thus (8) holds with the additional conditioning on $R$ and this constant. For either rule, simultaneously for $j\ge1$ with $b^j\le B^{a_0}$,

$$
 |I|H(V_{b^j}^R\mid U_{b^j}^R,R)\ge c_0 j\log B,\qquad
 \frac{I(U_{b^j}^R;V_{b^j}^R\mid R)}j
 \le\log b-c_0\frac{\log B}{|I|}. \tag{12}
$$

These are averages of conditional quantities over the public label. There is no entropy credit for hiding the label. No individual fixed offset is certified throughout the aperture.

**Proof.** Use $m=bM$ in (11). For a term $i$ in the EN-9 chain for (12) use $m=b^j$, $bM=b^i$, $h=j-i$ and $s=n+h$. In (11) set $h=0$, $s=n$. Reducing the full words modulo $bM$ gives words at clock $s$ with the **same grid displacement $\lambda_m(R)$**. For the phase translations this need not equal $\lambda_{bM}(R)$. It corresponds to the label $b^hR$ modulo 13 there, a permutation. Retain the full primary word $U_m^R$ in the conditioning. The restricted interval in EN-9 still leaves a linear margin in (5) since $j=O(\log B)$.

For $E\ge B^{1-\eta}$ the comparison argument of EN-7 and EN-9 works for every label. In the CH-1 coupling simply shift both sets of coarse bin edges oppositely. Their marginal boundary probabilities are unchanged under the uniform comparison, as is the comparison rounded sum. Use its exponents $\delta,\xi$ at exceptional exponent $\epsilon/2$, and $0<\eta<\min(\xi,1)/2$.

For smaller $E$ the long run has length $\gg B^\eta$. Use its progression $\mathcal S$ as in EN-7. Write $c>0$ for the AR-1 pair exponent at length exponent $\eta/2$ and $d=\min(c,\epsilon/2)$. Choose

$$
 0<a_0<\min(\delta/2,\eta/3,1/8,d/4,\epsilon/4).
$$

The cycle period is at most $bM\le B^{a_0}$, so $|\mathcal S|\gg B^{\eta-a_0}$ and $L/|\mathcal S|=O(B^{a_0})$. Use the EN-7 Gram estimate for the earlier phase $X_p(N-s+h)$ with $J=\lceil B^{\epsilon/2}\rceil$, frequency cutoff $B^{1/4}$. Its progression discrepancy outside $O(J)$ primes is

$$
 O\left(B^{-1/8}+(\log B)B^{(a_0-d)/2}\right)=o(B^{-a_0}).
$$

This is uniform in the test interval. It costs one exceptional set per progression, independent of labels and of the selected bin.

At the error clock choose a label giving $v=\{mX_p(N-s+h)+\lambda_m(R)\}\in[1/4,3/4]$. Two antipodal offsets guarantee this. The thirteen offsets do too since $13\nmid m$. Write $M y_*=k_0+u_*$ as in EN-7. At the error and the progression clocks the sum of the reduced words plus one, modulo $bM$, is

$$
 [d_s M+k_0+1+\lfloor u_*-v+e_s\rfloor]_{bM},
 \qquad |e_s|\ll M b^{-L},
$$

where $v$ is evaluated at the corresponding clock. At the error the last floor is $0$ or $-1$. In the first case $u_*\ge1/4-o(1)$, and in the second $1-u_*\ge1/4-o(1)$. Thus even in a tie the same floor can be enforced on an interior interval of $v$ of length $1/8$, separated from the threshold and the seam by a fixed positive margin.

Fix also the error's entire $U_m^R$ bin. This leaves a circular interval of length $1/(8m)$ in the earlier phase. Discrepancy gives $\gg B^{\eta-2a_0}$ progression clocks there. Their reduced remainders agree with the error and the branch differs. The second bound of (4) now pays $\gg\log B$ in this row. For the symmetric part of (11) shift the prescribed primary bin by $(d_s-d_{\rm error})M$ as in EN-7. Averaging over the public label keeps at least $1/13$ of the guaranteed cost. A different successful label may be used to lower-bound each term of the conditional chain rule. The union over $O(B^{a_0}+(\log B)^2)$ progressions and the comparison exception costs $o(B^\epsilon)$ primes. This proves (11) and (12).

One grid offset alone cannot guarantee this geometric step uniformly in the phases. Its $v$ can be arbitrarily small with $u_*=2v$, making the selected interval arbitrarily short. This explains the two offsets in the proof and leaves the larger aperture for a single unshifted chart open.
