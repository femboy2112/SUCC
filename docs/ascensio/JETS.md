# ASC-F7. A pointwise cost for the forced BBP permutation

**PROVED LOCAL.** Use the [ASC-F3 binary clock and ASC-F4 real first cover](FRONTIERS.md). On $1,\ldots,N$ with $N=2^k$ let $T$ be cyclic successor and $J$ the unique permutation satisfying $U_{J(n)}=U_n+1\pmod N$ in the binary ring. Use circle distance $d$ and $f(n)=U_n/16\bmod1$. Put $\beta_k=\mathbb E_n d(f(Jn),f(n)+1/16)$ for uniform $n$. Then

$$
\boxed{\quad \beta_k+2^{-k}\ \ge\ 2^{-29} k^{-3}\quad(k\ge12).\quad}
$$

In particular $\beta_k\ge2^{-30}k^{-3}$ at **every** depth $k\ge64$. This excludes exponentially small or even $o(k^{-3})$ error for this prescribed permutation. It leaves $o(1)$ open. A comparison which does not request the full depth-$k$ binary increment can have a different cost.

The proof constructs short words that mix the actual finite time labels. The derivative of the native four-pole clock provides the necessary three initial directions. No generic spectral gap or independence of chronological samples is assumed.

## 1. Three near-identity motions

In the restricted power series ring $\mathbb Z_2\langle x\rangle$ (coefficients tend to zero), congruences below are **coefficientwise**. They survive addition, multiplication and substitution of integral restricted series. The binary constructions reduce to permutations on the stated finite block, with $N$ representing residue zero. By ASC-F3 and the inherited [TR-01 origin](../../research/2026-12-21/principia_turris_radicalis/TURRIS.md),

$$
F(x)=\sum_{j\ge0}16^j r(x-j),\qquad
r(x)=\frac{120x^2-89x+16}{(2x-1)(4x-1)(8x-7)(8x-3)},\qquad
J=F^{-1}(F+1).
$$

The reduced denominators expand at every integral center with degree-$i$ coefficients divisible by $2^i$ after inversion. Thus $r$ has degree-$i$ coefficient divisible by $2^{i-1}$ for $i\ge1$ by its numerator, and the same holds for $F$. The linear coefficient is odd. Writing $F=a_1 x+2h$ uses $F(0)=0$. The iteration $y\mapsto a_1^{-1}(x-2h(y))$ is a strict contraction in the coefficient supremum norm, so $F^{-1}$ is also an integral restricted series.

Set $v=1/F'$. Direct expansion gives, modulo 128,

$$
\begin{aligned}
 F' &\equiv91+84x+44x^2+32x^3+80x^4+64x^5+64x^6,\\
 v &\equiv83+12x+36x^2+64x^3+32x^4 .
\end{aligned}
$$

For reproduction, expand just $r(x)+16r(x-1)$ through degree seven and differentiate. All later chronological terms vanish modulo 128. Degrees $i\ge8$ before differentiation contribute zero by the bound above. Multiplying the displayed polynomials gives one modulo 128.

Let $P_i=T^{-i}JT^i$, $i=0,1,2$. For $r\ge7$ and an integer $c$,

$$
 P_i^{c2^r}(x)\equiv x+c2^r v(x+i)\pmod {2^{r+7}} .
$$

Indeed apply the integral Taylor expansion of $F^{-1}$ about $F(x+i)$ with increment $c2^r$ and use the inverse derivative. Products at that depth add their displacements to the same precision.

Call a map $x+2^m a(x)$ of type A, B or C if $a\bmod2$ is respectively $1,x,x^2$, with the additional requirement for A and C that **every odd-degree coefficient** of $a$ is divisible by four. At any $m\ge12$ we have the following seed words. The last column gives the normalized displacement modulo four for A and C and modulo two for B.

| Type | Word | Normalized displacement |
|---|---|---|
| A | $P_0^{2^m}$ | $3$ |
| B | $P_1^{2^{m-3}}P_0^{-2^{m-3}}$ | $x$ |
| C | $P_0^{2^{m-5}} P_1^{10\cdot2^{m-5}} P_2^{-3\cdot2^{m-5}}$ | $2+x^2$ |

Indeed $v(x+1)-v(x)\equiv16+8x$ and $v(x)+10v(x+1)-3v(x+2)\equiv64+32x^2$ modulo 128. Each word has length at most $2^m$ counting generators and inverses.

## 2. Balanced commutators

For $U=x+2^m a$, $V=x+2^n b$ with $m,n\ge2$, their commutator $UVU^{-1}V^{-1}$ has displacement divisible by $2^{m+n}$, with normalized series

$$
 a'b-b'a\pmod4 .
$$

Subtract $VU$ from $UV$ by Taylor expansion. The terms beyond the first derivatives gain at least $\min(m,n)$ extra powers of two. Composing the difference with $(VU)^{-1}\equiv x\pmod4$ proves the formula. These are group words, so inverse maps exist in the same ring.

For either A or C with B, the resulting type at depth $m+n$ is respectively A or C. Modulo two, only differentiating the B field contributes. Modulo four, the derivative of an A or C field has only odd powers with even coefficients. Multiplying by B cannot produce an odd power modulo four, since B's even-degree coefficients are even. The derivative of B has no odd powers modulo four either. For A with C the bracket is $2x\bmod4$ since the derivatives of the two fields are respectively zero and $2x$ modulo four. Thus we obtain B at depth $m+n+1$.

All three types at depth $m\ge12$ now have words of length at most $2^{15}(m-1)^2$. For $12\le m\le24$ the seed bound suffices. Subsequently split $m$ into nearly equal summands $u,w$ for A and C, and split $m-1$ for B. The commutator uses each constituent twice. In either case $2((u-1)^2+(w-1)^2)\le(m-1)^2$, proving the induction.

## 3. Mixing and real error

An A word of depth $m$ flips bit $m$ at **every** address and preserves lower bits. From any initial address first apply $P_0^j$ with $j$ uniform in $0,\ldots,4095$. This gives uniform low twelve bits since $J$ is conjugate to successor. Then, in increasing order $12\le m<k$, independently apply the A word of depth $m$ or the identity with equal probability. Conditional on the initial address the resulting output is exactly uniform by induction on bits. Every word used has length at most

$$
4095+2^{15}\sum_{m=12}^{k-1}(m-1)^2\le2^{14} k^3.
$$

Define $g=f\circ T^3$. The chronological defect $\epsilon=\mathbb E d(f(Tn),16 f(n))$ is at most $1/N$. The one cyclic seam costs at most $1/2$ before averaging. At every other step the discrepancy is at most $r(n+1)/16\le15/(16(8n+1)^2)$ by subtracting the three shifted poles from the first. Their sum is below $15/640$ by the telescoping bound in ASC-F4.

For $i\in\{0,1,2\}$ put $l=3-i$. By the triangle inequality through $16^l f(JT^i n)$ and $16^l f(T^i n)$,

$$
\mathbb E d(g(P_i n),g(n))
\le16^l\beta_k +2\epsilon(16^l-1)/15
\le 4096(\beta_k+1/N).
$$

The offset $16^l/16$ is integral since $l\ge1$. The same bound holds for inverses by permutation invariance. Telescoping each fixed word, then averaging the constructed mixture, gives for **independent** uniform addresses $n,y$

$$
\mathbb E d(f(n),f(y))=\mathbb E d(g(n),g(y))\le2^{26}k^3(\beta_k+1/N).
$$

Conversely eight deck steps approximate a half turn. Hence $1/2-8\beta_k\le\mathbb E d(f(n),f(J^8n))\le2\mathbb E d(f(n),f(y))$ by inserting the independent $y$. Combining gives the displayed bound. For $k\ge64$, $k^3 2^{-k}\le2^{-30}$ by monotonicity, giving the second claim. ∎

**Controls and next test.** [Finite checks](../../tests/test_deck_jets.py) use literal pole expansions, independent finite permutations and word-length arithmetic. The shape of $F$ matters. Replacing it by the identity makes all three generators identical, with vanishing commutators. A next target is a uniform expansion estimate for this particular generator family, or a bounded-cost obstruction for the prescribed phase functions. Neither follows from the polynomial word bound.

## 4. What success would force on growing binary time classes

**PROVED LOCAL.** For $12\le h\le k$ let $\mu_a$ be the empirical law of $f(n)$ over the original times $n\equiv a\pmod{2^h}$ in this same block. Let $\mu$ be the full empirical law and $m$ circle Haar. With $W_1$ for circle distance, put $B=\beta_k+2^{-k}$. Then
$$
2^{-h}\sum_{a\bmod 2^h}W_1(\mu_a,\mu)\le2^{26}h^3 B,
\qquad
2^{-h}\sum_{a\bmod 2^h}W_1(\mu_a,m)\le(2^{26}h^3+5)B .
$$

Use the depth-$h$ mixture of words from section 3, evaluated on the **full** depth-$k$ block. Every word is a compatible permutation at both depths. Thus it carries the uniform law on any one class bijectively to the uniform law on the image class. Randomizing the word sends that class to each class with equal probability, so the output address is uniform on the full block. The two values of $g$ before and after this random word therefore couple $\mu_{a+3}$ to $\mu$ when starting uniformly in class $a$. Averaging across starting classes makes the initial address uniform as well. The section 3 telescoping cost with length $2^{14}h^3$ gives the first inequality. For the second, ASC-F4 bounds $W_1$ of the true shadow law to Haar by $(64(\beta_k+1/(320N))+1/(2N))/15$. Passing back to $\mu$ costs at most $1/(640N)$, giving $W_1(\mu,m)\le5B$.

In particular, if $h=h(k)$ grows with $h^3(\beta_k+2^{-k})\to0$, the average class error vanishes. For every fixed positive tolerance the fraction of classes exceeding it tends to zero by Markov's inequality. This controls a growing family of **jointly labeled** time and phase observations. It neither assumes a uniform bound for every individual class nor proves that the required decay occurs.
