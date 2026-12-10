# INTERFERENTIA — incomplete terminal ternary cancellation on the actual clock

## IF-01. Incomplete exponential sum with the original orientation

**Proved.** Use $b=16$ and write $\mathrm e(x)=\exp(2\pi i x)$. Fix $0<\epsilon<1$ and $C_0\ge1$, and choose an integer $k\ge2$ with $\rho=1/(k+1)\le\epsilon/4$. Put $\gamma=\rho/2^k$. For $Q=3^a$, let $c$ be any unit modulo $Q$. For any integer $t_0$ and integer $d\ge1$ with $v_3(d)\le \lceil \rho a\rceil-1$, any integer $H$ satisfying $C_0^{-1}Q^\epsilon\le H\le C_0 Q^2$, and any real polynomial $P$ of degree less than $k$,
$$
 \left|\frac{1}{H}\sum_{x=0}^{H-1}
       \mathrm e\!\left(\frac{c[16^{-t_0-dx}]_Q}{Q}+P(x)\right)\right|
 \ll_{\epsilon,k,C_0} Q^{-\gamma}. \tag{IF-1}
$$
The estimate is uniform in all the remaining parameters, including $c$ and the coefficients of $P$. The chirp is evaluated at its stated numerator with its sign. The proof does not average over orientations.

**Proof.** Let $\ell=\lceil\rho a\rceil$, $s=\ell-1-v_3(d)\ge0$. Split the sample index $x$ into its actual nonempty residue classes $r\bmod 3^s$ and write $x=r+3^s y$. For $u=[16^{-d3^s}]_Q-1$, lifting the exponent gives $v_3(u)=\ell$ for all sufficiently large $a$, since $v_3(16^m-1)=1+v_3(m)$. Inversion modulo $Q$ preserves the valuation below $a$. As $(k+1)\ell\ge a$,
$$
 c[16^{-t_0-dx}]_Q\equiv c_r\sum_{j=0}^{k}\binom{y}{j}u^j\pmod Q,\qquad
 c_r=[c16^{-t_0-dr}]_Q .
$$
Terms beyond $k$ are multiples of $Q$ because the binomial coefficients at nonnegative integer $y$ are integers. The real polynomial phase after division by $Q$ and addition of $P(r+3^s y)$ has exact leading coefficient $c_r u^k/(k!Q)$, whose reduced denominator has 3-part
$$
 3^{a-k\ell+v_3(k!)} .
$$
The exponent is positive eventually. The prime-to-3 part divides that of the factorial, so the full denominator is $q\asymp_k Q^\rho$.

Each residue class has $N\asymp_{C_0} H/3^s$ terms for large $a$, thus $N\gg_{C_0} Q^{\epsilon-\rho}$. Weyl's degree-$k$ inequality with exact leading rational coefficient bounds the normalized sum on the class by
$$
 O_{k,\xi}\!\left(N^\xi(1/q+1/N+q/N^k)^{1/2^{k-1}}\right)
$$
for all $\xi>0$. This version allows arbitrary real lower coefficients. Because $k(\epsilon-\rho)\ge2\rho$, the parenthesis is $O_{k,C_0}(Q^{-\rho})$. Use $N\le C_0 Q^2$ and $\xi=\rho/2^{k+1}$. Bound every class by its actual length times $O(Q^{-\gamma})$ and sum.

**Classical input and provenance.** The Weyl inequality is Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Lemma 2.4. The binomial splitting and leading denominator mechanism has related precedents in the earlier repository atom estimates [OS-01–03](../../2026-12-06/interferentia_ordinal_strands/STRANDS.md) and [GO-06](../../2026-12-07/interferentia_global_observer/REFINED_INTERFEROMETER.md). The parameter here is an arbitrary power-scale *incomplete interval of the genuine terminal port*, with its exact orientation and no delayed atom.

**Independent estimate in the unit-step range.** For $3\nmid d$, the sequence along $x$ has period $T=Q/3$ and visits the multiplicative coset of its starting orientation. For $a\ge2$, summing autocorrelations on this coset gives zero unless the lag is a multiple of $T/3$, as in #767 TC-02. Its unnormalized discrete Fourier coefficients have magnitude at most $\sqrt{Q}$, and its mean is zero. Fourier inversion on a subinterval of one period and the geometric bound $\min(T,(2\|m/T\|)^{-1})$ give $O(\sqrt Q\log(2Q))$ for its unnormalized incomplete sum. For an untwisted sum on a longer interval first remove the complete periods. This is the simpler square-root threshold, as in [DC-03](../../2026-12-06/interferentia_deep_carrier/FOURIER.md). IF-1 applies to polynomially shorter intervals where this completion bound alone can exceed $H$.

**High-valuation stride control.** Put $a=4v$, $d=3^{3v-1}$, and choose $U$ so $16^{-d}\equiv1+U3^{3v}\bmod3^{4v}$ with $3\nmid U$. For any unit $c$, select a clock $t_0$ so that $c16^{-t_0}U\equiv\sigma\bmod 3^v$, where $\sigma\in\{1,2\}$ has the same residue modulo 3 as $cU$. Such a clock exists because 16 generates the principal units modulo $3^v$. All powers beyond the linear term in $(1+U3^{3v})^x$ vanish modulo $Q=3^{4v}$. The sum without polynomial modulation is therefore a unit constant times the sum of $\mathrm e(\sigma x/3^v)$. At length $H=\lfloor Q^{1/8}\rfloor$ its normalized magnitude tends to 1. This rules out dropping the stride valuation restriction from a uniform statement over incomplete intervals, even with the original orientation.

## IF-02. Selected conditional cancellation with binary and frozen-prime clocks

**Proved, using #767's terminal conductor and #768's clock identity.** Let $R_0=0$, $R_n=bR_{n-1}+15r(n)$, where $r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$ is the original forcing. Use $N=2B+1$, write $R_N=a_N/q_N$ in lowest terms, let $3^e\Vert q_N$, and take its exact ternary charge $c=[3^e R_N]_{3^e}$ using the inverse of the denominator prime to 3. #767 TC-01 gives $3^e\asymp B$ and the actual sign $c\bmod3$, including the exceptional depth regimes. For $1\le t\le B$ use clock $n=N-t$ and actual chirp
$$
 X_t=\frac{[c16^{-t}]_{3^e}}{3^e}\pmod 1 .
$$
The only means in this section are uniform finite averages over the declared chronological sample $t=1,\ldots,B$.

Retain the low $m$ bits of $R_n$ at 2, the actual residues $Z_p(n)$ for any subset $\mathcal F$ of the #772 SE-01 frozen primes, and the interval label of $t$ in any partition into $K$ contiguous intervals. These choices may vary with $B$. Set $J=\operatorname{lcm}(2^m,\operatorname{ord}_p(16):p\in\mathcal F)$. Fix $0<\eta<1$, apply IF-1 with $\epsilon=\eta/2$ and its parameter choice $\rho$, and assume
$$
 JK\le B^{1-\eta},\qquad v_3(J)\le(\rho/2)\log_3 B .
$$
Write $\Lambda_t$ for the observed label. Then, uniformly in these choices and for all $1\le|h|\le B^{1/4}$, every complex $G$ with $|G|\le1$ has
$$
 \left|\frac1B\sum_{t=1}^B \mathrm e(hX_t)G(\Lambda_t)\right|
 \ll_{\eta} B^{-3\gamma/4}+B^{-\eta/2}. \tag{IF-2}
$$
Here and below $k$ is fixed as a function of $\eta$. The labels may be arbitrarily dependent. In particular, with no frozen primes and $K=1$, the bound applies to any function of the actual binary clock at resolution $2^m\le B^{1-\eta}$.

**Proof.** By CV-01, at these elapsed precisions the binary label is a permutation of $n\bmod 2^m$. By SE-01, $Z_p(n)=s_p16^{n-n_p}\bmod p$ with $s_p\ne0\bmod p$. The formula also holds at the endpoint $n=2B$. The largest address is $16B-2<4p$ and the active residue classes exclude $2p,3p$, just as in SE-01. Equality of the full binary and frozen label is therefore exactly congruence of clocks modulo $J$. The full label, including a macro interval, describes a single consecutive stretch of one such progression. This uses the true joint dependence, including coincidences between orders. The sample has at most $JK$ nonempty cells.

Cells with fewer than $B^{\eta/2}$ terms have total mass at most $B^{-\eta/2}$. In each other cell reduce the conductor of $\mathrm e(hX_t)$ to $Q_h=3^{e-v_3(h)}$. The numerator is a unit even when $3\mid h$. We have $B^{3/4}\ll Q_h\ll B$. In particular its exponent satisfies $v_3(J)\le \lceil \rho\log_3 Q_h\rceil-1$ eventually, and each cell length $H$ meets $C_0^{-1}Q_h^{\eta/2}\le H\le C_0 Q_h^2$ for a fixed $C_0$. IF-1 bounds its normalized mean by $O_\eta(B^{-3\gamma/4})$. Weight by actual cell masses. Equivalently, the expectation of the absolute conditional $h$-th coefficient satisfies the same bound, by choosing $G$ as the conjugate direction of the conditional coefficient.

The same estimate allows a degree-less-than-$k$ polynomial phase in the progression index on each cell, with separate coefficients on each cell, by the corresponding uniformity in IF-1.

For an actual multi-prime consequence, let $c_p$ be the terminal local charge at any prime $p\in\mathcal F$ in the common terminal denominator, including zero if its charge vanishes. Its terminal exponent in that denominator is one for sufficiently large $B$. The complementary terminal port $[c_p16^{-t}]_p/p$ is a function of $Z_p(N-t)$, since $Z_p(N-t)$ is the reduction of a fixed $p$-unit times $16^{-t}$. This remains true if $c_p$ incorporates an additional injection at the terminal clock. Thus (IF-2) bounds the actual joint character of the ternary port and all those terminal frozen ports, even with arbitrary integer character frequencies on the frozen ports and a bounded multiplier on the observed binary or macro labels. The proof uses chronology to determine the exact joint period.

For a probability measure $\mu$ on the circle use the Green energy $\mathcal E(\mu)=\sum_{h\ne0}|\widehat\mu(h)|^2/(2\pi^2 h^2)$. On the actual conditional chirp laws this gives
$$
 \sum_\lambda \Pr(\Lambda=\lambda)
       \mathcal E(\operatorname{law}(X_t\mid\Lambda_t=\lambda))
 \ll_\eta B^{-3\gamma/2}+B^{-\eta/2}+B^{-1/4}. \tag{IF-3}
$$
Indeed for each good cell, square the uniform bound through $B^{1/4}$, then use the universal Green tail $O(B^{-1/4})$. Bound each bad cell by $1/6$. This is a selected energy estimate for the actual deepest ternary phase in the indicated joint field. CV-05's three-prime clock identifier can exceed the $J$ budget. With singleton fibers the energy of any chirp law is $1/6$, so the restriction has an observable consequence.

## IF-03. Signed pairing after eliminating the controlled clock contribution

**Proved finite bound with an open remainder.** Let $w^{(3)}$ be the literal complementary no-floor word of #767 TC-01, formed using the actual recent binary residue and all original odd local charges except at 3. For a fixed $h\ne0$ put $F_t=\mathrm e(h w^{(3)}/16^t)$ and $\Pi_\Lambda F=\mathbb E(F_t\mid\Lambda_t)$, with the label bank of IF-02. TC-01 and VT-03 give, for the completed shell character $W_B(h)=B^{-1}\sum_{t=1}^B\mathrm e(h16^{N-t}(15\pi/16))$,
$$
 W_B(h)=
 \frac1B\sum_t\mathrm e(hX_t)\big(F_t-\Pi_\Lambda F\big)
 + O_{\eta,h}\big(B^{-3\gamma/4}+B^{-\eta/2}+\log B/B\big). \tag{IF-4}
$$
The difference between the true carry word and the no-floor word has mean angular cost $O(\log B/B)$. The original moment chart incurs the additional inherited $O_h(B^{-1/4})$ cost. The other term removed from the pairing is bounded by IF-2 since $|\Pi_\Lambda F|\le1$.

In particular, a subsequence on which $|W_B(h)|\ge a_*>0$ forces
$$
 \frac1B\sum_t |F_t-\Pi_\Lambda F|^2\ge(a_*-o(1))^2
$$
simultaneously for every permitted growing clock bank. This follows by Cauchy–Schwarz and is a direct restriction on where a persistent actual bias can reside. It pays the entire contribution from the projection on the clock field. It leaves the signed pairing against the orthogonal variation of the genuine complement open. Proving the whole complementary variation tends to zero would suffice but is stronger than required.

## IF-04. Same-forcing near-lock with only one odd prime port altered

**Proved finite adversarial boundary.** For each $B$ and prescribed $B$-digit word $w\in[0,16^B)$ choose $5^j>16^N$ and the rational seed
$$
 z=\frac{\lceil(w-R_N)5^j/16^N\rceil}{5^j},\qquad R_n'=R_n+16^n z .
$$
The forcing is unchanged and $w\le R_N'<w+1$, so the actual terminal carry word is exactly $w$. Since the added term is integral at every odd prime except 5, all other local fractional charges of every $R_n$ are preserved. For example, if $p^a\Vert\operatorname{den}(R_N)$, $p\ne5$, then $v_p(R_N)=-a$, the strictly larger valuation of the added term preserves $a$, and $p^aR_N'\equiv p^a R_N\bmod p^a$. The signed native ternary port and every frozen prime $p>5$ are thus preserved. Also $16^n z$ is divisible by $16^n$ at 2, so it preserves the full elapsed binary register, including $R_N\bmod16^B$. This establishes exact aliasing even with all original odd prime ports except 5 retained, at the cost of allowing higher 5-primary precision in a different seed.

For $w=0$, choose $5^j>16^N B^2$. Then $0\le R_N'<B^{-2}$. For $n=N-t$, $1\le t\le B$, unrolling the same forcing gives
$$
 R_n'=16^{n-N}R_N'-\sum_{j'=1}^{N-n}16^{-j'}\,15r(n+j')=O(B^{-2})
$$
uniformly by the existing $r(n)=O(n^{-2})$ bound. All its raw shell characters tend to 1. The selected TC-01 pairing tracks this lock while the retained labels and ternary chirp in IF-02 are exactly those of the zero seed. The carry seam still costs $O(\log B/B)$ because the set of distinct denominator primes can gain only 5, irrespective of its new exponent. The change at the unobserved 5-primary port can implement any carry word, including finite periodic and de Bruijn words. The example is shell-dependent and uses the exact source rational $R_N$. Its denominator may be larger than the allowed zero-seeded conductor. The example rules out a bound derived solely from the surviving clocks, the signed chirp, and same-forcing transport without the literal zero-seed or conductor constraint.

**Refined obligation.** Use the actual 5-primary register, remaining high-order complementary phases and binary suffix to bound the remainder in IF-4. One possible discriminating estimate is a bound on its signed overlap with the actual incomplete chirp after conditional projection. The chronology needs an incomplete-interval estimate. A changed complement shows logical possibility, while the dynamics with the specified zero seed still chooses just one source.

**Cross-forge control in the original common denominator.** For dyadic $B$, let $D_N$ be the common odd forcing denominator through $N=2B+1$ and let $F$ be the union of the widened half-shell packets in [SELECTOR](SELECTOR.md). Each prime of $F$ still has exponent one through $N$ because its square exceeds the largest lane address. Let $Q'=D_N/(F3^{v_3(D_N)})$. SELECTOR gives $\log F=(1733/315+o(1))B$ and $\log D_N=(12+o(1))B$. In the latter expression, extending the clock from $2B-1$ to $2B+1$ costs at most $O(\log B)$ because four denominators of size $O(B)$ occur at each new clock. Removing the $3$-part also costs $O(\log B)$. As a result $\log Q'=(2047/315+o(1))B>(2\log16+\delta)B$ for some fixed $\delta>0$. Repeat the carry prescription with $Q'$ in place of $5^j$. The rounded seed lies on the allowed denominator grid, gives any desired carry word exactly for large $B$, and preserves the terminal ternary port, both enlarged frozen packets and every elapsed binary register. For the zero word, the terminal perturbation relative to zero is exponentially small and the same $O(B^{-2})$ raw shell bound follows. This variant can alter multiple omitted odd ports while keeping the original denominator envelope. The one-port example above instead fixes every other odd port. Both roundings are compatible with the sharp coverage theorem in [VIRTUALIS](VIRTUALIS.md).

## Reproduction and claim ledger

Run from the repository root.

~~~
python research/2026-12-09/operation_causal_vacuum/interferentia_probe.py
~~~

The script reimplements the four-lane rational recurrence, the local charge, incomplete-binomial congruences, conditional clock progressions and the same-forcing lock. It replays every terminal depth regime of TC-01 and checks the passage from a frozen clock charge to its terminal port. Exact finite algebra checks do not verify Weyl's asymptotic. [Raw receipt](interferentia_receipt.txt)

The independent Crucible worker checked the exponent budget, clock-label equivalence, bad-cell accounting and same-forcing alias proof.

Pinned donor proofs for the terminal and clock passports. [TC-01–04](https://github.com/femboy2112/SUCC/blob/82174cf3f150e8eaec836903f58e944588ba87c1/research/2026-12-08/principia_virtualis_ii/TERNARY_CHIRP.md) · [CV-01/05](https://github.com/femboy2112/SUCC/blob/39e5a17aa13c943d0f03e0e8dff5b29d3efba8d0/research/2026-12-08/virtualis_causal_solenoid/PROOFS.md) · [SE-01](../../2026-12-08/principia_selector/PROOFS.md)

| Result | Status | Dependencies |
| --- | --- | --- |
| IF-1, short progression bound | Proved | Binomial congruence, LTE, classical Weyl inequality |
| IF-2 and IF-3, selected conditional character and Green estimates for the deepest ternary port | Proved using inherited terminal depth and clock passports | IF-1, #767 TC-01, #768 CV-01, #772 SE-01 |
| IF-4, controlled projection contribution | Proved, residual open | IF-2, #767 TC-01, #765 VT-03 |
| Arbitrary carry word with only one odd prime port changed | Proved finite countermodel | Exact same-forcing seed shift, local integrality |
| Selected full pairing, selected conditional Green discrepancy, base-16 normality of $\pi$ | Open | Requires a new bound on the actual complementary phase |
