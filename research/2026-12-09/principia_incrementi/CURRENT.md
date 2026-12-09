# Mandatory changes of the signed current

**Question.** Can the literal complementary screen keep gluing with zero current on long stretches? [G-1 to G-4 at b176eb20](https://github.com/femboy2112/SUCC/blob/b176eb20da6843a4adcc360862988fed712c1a60/research/2026-12-09/principia_transversalis/GLUING.md) exclude eventual periodicity and give the signed decoder. We prove the zero-current obstruction occurs with **bounded gaps and positive lower density**. Then we isolate a distinct failure mode. A phase near zero can hide in a *shifted* integer lift. We count exactly which short returns that lift would have to satisfy.

**Status.** PROVED LOCAL for the estimates below, with an exhaustive finite residue certificate in §2. No decay of diffuse bias follows. Use [CM-05](../principia_communionis/ECHO.md) for the original source and [CM-07](../principia_communionis/ECHO.md) for the reciprocal comparison.

## 1. Two lifts suffice

Take $b=16$, $R_0=0$, $R_n=bR_{n-1}+g(n)$ with

$$
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}-\frac{15}{8n-3}-\frac{15}{8n-2},
\qquad \beta=15\pi/16,\qquad T_n=b^n\beta-R_n .
$$

For a reduced rational $A/q$ with $q>0$, put $Q=3^{v_3(q)}5^{v_5(q)}$ and $E=q/Q$. Write $P(A/q)=[AE^{-1}]_Q/Q$, where residues are least nonnegative and a trivial modulus gives zero. This projection is additive modulo one by uniqueness of the decomposition into fractions with denominators supported on $3,5$ and on the remaining primes. In particular write

$$
 R_n=z_n+a_n+e_n,\quad a_n=P(R_n),\quad
 e_n=\{R_n-a_n\},\quad z_n\in\mathbb Z .
$$

At each $n\ge1$, the $p$-component of the reduced denominator of $R_n$ is at most $8n/p$ for $p=3,5$. Indeed every coefficient in the four lanes contains $p$, each lane denominator is below $8n$, and taking the common denominator uses the maximum depth. This includes all high-valuation addresses. Therefore $Q_n\le(8n)^2/15$. The CM-05 bound gives

$$
0<T_n\le\tau_n=\frac{15}{(8n+1)(8n+2)}<1/Q_n,\qquad a_n+T_n<1.
$$

For the bound directly, use $g(m)=15\int_0^1 x^{8m-8}(4-2x^3-x^4-x^5)\,dx$. The polynomial is positive inside the interval and at most $15(1-x)$. Sum $16^{-k}g(n+k)$ over $k\ge1$.

For $j\ge1$ set $n=2j+1$, $Y_j=\{16^n\beta\}$, $X_j=a_n+e_n+T_n$, $m_j=\lfloor X_j\rfloor$. The actual signed current and its two lifts obey

$$
 0<X_j<2,\qquad m_j\in\{0,1\},\qquad
 D_j=z_{n+2}-256z_n=256X_j-X_{j+1}
 =\lfloor256Y_j\rfloor+256m_j-m_{j+1}\in[-1,511].
$$

Here $\{X_j\}=Y_j$ since $z_n$ is integral. If $v_j=[z_n]_{16^j}$, then $v_{j+1}=[256v_j+D_j]_{16^{j+1}}$. These statements sharpen the range in G-1 and G-4 for the zero seed.

## 2. A periodic sieve and a positive density theorem

Put $\gamma_n=16g(n+1)+g(n+2)$ and $\theta_j=P(\gamma_n)$. Thus

$$
  a_{n+2}-256a_n\equiv\theta_j\pmod1,\qquad
  \gamma_n=256T_n-T_{n+2}.
$$

For a real $x$, write $\|x\|$ for distance to the nearest integer. Declare the edge $(j,j+1)$ **marked** if none of

$$
 16j+l,\qquad l\in\{9,12,13,14,17,20,21,22\}
$$

is divisible by $81$ or $125$, and $\theta_j\ne0$. No assertion about the discarded edges is needed. On a marked edge $\theta_j\in\tfrac1{45}\mathbb Z$ and $\|\theta_j\|\ge1/45$.

**Finite certificate.** The edge mask repeats with period $P_0=3^5 5^3=30375$. There are 17,973 marked edges per period, the largest cyclic gap between marks is 7, and 11,445 pairwise vertex-disjoint marked edges can be selected entirely within one period. For verification, at $p=3,5$ use depth cutoffs $r=3,2$ respectively. Write each address as $p^v u$ with $p\nmid u$. For a weighted coefficient $c$ including its factor 16 where appropriate, the prime component of the lane is zero at $v\le1$ and otherwise

$$
 \frac{[(c/p)u^{-1}]_{p^{v-1}}}{p^{v-1}}.
$$

The cutoff and this value for $v\le r$ depend only on the address modulo $p^{2r-1}$. Add the eight lanes at each prime and then add the two answers modulo one. This proves periodicity and the denominator bound. For reproducibility, the entire count can also be specified by this short enumeration.

1. Visit $j=0,\ldots,30374$ in order. Skip the two divisibility tests' excluded addresses. Append $j$ if the summed residue is nonzero.
2. Count successive differences of the list, closing it by the first entry plus 30375. The multiplicities at gaps $1,\ldots,7$ are $(9663,5136,2475,519,150,21,9)$.
3. Scan the list in order. Select $j$ if $j+1<30375$ and neither endpoint has been used. This gives 11,445 edges.

[current_probe.py](current_probe.py) executes this calculation and checks every retained sum against projection of the independently reduced rational $16g(2j+2)+g(2j+3)$. See [current_receipt.json](current_receipt.json). Run `python current_probe.py | diff -u current_receipt.json -` here. The finite domain is complete by periodicity. The separate replay of 255 literal currents is a regression test.

**Theorem C-1.** Every marked edge obeys

$$
 D_j\ge1\quad\text{or}\quad D_{j+1}\ge4 .
$$

For $j\ge96$ it also obeys

$$
 D_j\le509\quad\text{or}\quad D_{j+1}\le506 .
$$

Consequently every eight consecutive currents contain a strictly positive current and, from clock 96, one below 510. Each of the two properties separately holds on at least $(11445/30375)|I|-O(1)$ clocks of every integer interval $I$.

**Proof.** When $D_j\le0$, both $256a_n$ and $a_{n+2}$ lie in $[0,X_{j+1}]$ because $256X_j\le X_{j+1}$. Hence $X_{j+1}\ge\|\theta_j\|$ and $D_{j+1}>256/45-2>3$. For the opposite edge put $\bar X_j=2-X_j$, $\bar D_j=510-D_j$ and $\bar a_n=1-a_n-T_n$. The last quantity is positive and at most $\bar X_j$. Its change modulo one is $-\theta_j+\gamma_n$. For $j\ge96$, $T_n<1/150000$ and $0<\gamma_n<256/150000$. Thus $\bar D_j\le0$ forces

$$
 \bar D_{j+1}>256(1/45-256/150000)-2>3.
$$

Use integrality, the gap bound and disjoint edges from all complete periods in $I$. The two witnesses can be different. $\square$

For $j\ge2$ the zero screen $v_j\equiv0$ needs a nonzero injection whenever $D_j\ne0$, since the modulus exceeds 511. Thus the CM-07 exact reciprocal lock pays at least the first density above in authenticated gluing errors. This strengthens the infinitely-often conclusion of G-3.

## 3. The shifted lift and an exact cost for near-maximal harmonics

The same mask gives a deterministic set chosen using the primary alone,

$$
 S=\{j\ge96:\ \|a_{2j+1}\|\ge1/12000\}.
$$

Every marked edge from 96 meets $S$ since $257/12000<1/45$. Thus every eight consecutive clocks from 96 meet $S$, with the same lower density bound. At these clocks

$$
 1/24000<X_j<2-1/24000
$$

by the tail bound. This removes the two outer seams of the signed decoder.

Let $I$ be a finite interval of clocks from 96 and $h$ a positive integer. At each $i\in S\cap I$ allow an integer label $k_i\in\{1,\ldots,2h-1\}$. For successive $i,i+r$ of $S\cap I$, require

$$
 h W_{i,r}=256^r k_i-k_{i+r},\qquad
 W_{i,r}=\sum_{s=0}^{r-1}256^{r-1-s}D_{i+s}
 =256^r X_i-X_{i+r}.
$$

Define $E_h(I)$ as the minimum number of failed requirements over consistent choices of labels at vertices. The test uses only $r\le8$ and integer arithmetic. At $h=1$ there is no optimization. The required equality is $W_{i,r}=256^r-1$, equivalently $z_{2(i+r)+1}+1=256^r(z_{2i+1}+1)$.

**Theorem C-2.** With $\epsilon_h=\min(1/512,h/24000)$ and absolute constants,

$$
 4\epsilon_h^2 E_h(I)
 \ \le\ \sum_{j\in I}\big(1-\cos(2\pi hY_j)\big)
 \ \ll\ (1+\log h)(1+E_h(I)).
$$

**Proof.** Choose the nearest integer to $hX_i$ when $\|hY_i\|<\epsilon_h$ and an arbitrary allowed label otherwise. The interior bound makes every such nearest integer admissible. On an edge all of whose clocks satisfy this strict inequality, signed nearest-integer remainders evolve by multiplication by 256 since $256\epsilon_h\le1/2$. The edge equality follows by telescoping. Each failed edge therefore contains an exceptional clock and each clock belongs to at most two closed edges. Thus

$$
 \epsilon_h E_h(I)/2\le \sum_{j\in I}\|hY_j\|.
$$

For the squared estimate apply $1-\cos(2\pi x)\ge8\|x\|^2$ on those same exceptional clocks.

For the other direction choose minimizing labels and split at failures. A consecutive run of satisfied edges ending at vertex $t$ gives $hX_i-k_i=256^{i-t}(hX_t-k_t)$ at every vertex in the run. Starting from its first vertex, the integer current recurrence implies

$$
 \|hY_j\|\le\min(1/2,2h\,256^{j-t})
$$

at **all** intervening clocks. This also bounds a singleton run. Summing $1-\cos(2\pi x)\le2\pi\|x\|$ over each run costs $O(1+\log h)$ by the geometric tail. Uncovered clocks inside failed edges and at the ends cost at most $O(1+E_h)$ by the gap bound, including the case $S\cap I=\varnothing$. $\square$

For fixed $h$ this characterizes convergence of the real Weyl mean to its maximal value 1 along any sequence of growing intervals. For $h=1$ that is convergence to the point mass at zero. For a direct upper bound on the completed Green score $J$ of the $2|I|$ phases $y_{2j+1},y_{2j+2}$, where $y_n=\{16^n\beta\}$, one has

$$
 \boxed{J\le\frac16-\frac{E_{15}(I)}{12800\,|I|}.}
$$

Indeed $1/6-J$ is the pair average of $d(1-d)$ for circle distance $d$. Sum $\|15Y_j\|=d(y_{2j+1},y_{2j+2})$ by routing each pair through an arbitrary common phase and averaging that phase over the sample. This costs at most $2|I|$ times the pair average of $d$, bounded by $4|I|(1/6-J)$. Apply the first-moment estimate in C-2 with $\epsilon_{15}=1/1600$.

## 4. Every sufficiently wide epoch forces a failed return

**Theorem C-3.** Fix $\alpha>7.10321$ and $0<c<2(\alpha/7.10321-1)$. For all sufficiently large $B$,

$$
 E_h((B,\lfloor\alpha B\rfloor])\ge1
 \qquad\text{simultaneously for all integers }1\le h\le16^{cB}.
$$

Indeed if every edge succeeds, let $i,t$ be the first and last selected vertices. The gap bound gives $i\le B+8$ and $t\ge\lfloor\alpha B\rfloor-7$. The endpoint estimate from C-2 gives

$$
 \left|\beta-\frac{h z_{2i+1}+k_i}{h\,16^{2i+1}}\right|
 \le2\cdot16^{-(2t+1)} .
$$

The displayed denominator is at most $16^{(2+c)B+17}$, while $2\alpha>7.10321(2+c)$. These approximants would violate the [Zeilberger–Zudilin bound](https://arxiv.org/abs/1912.06345) for $\pi$ after scaling by $16/15$, as in [EN-2](ENTROPY.md). The reduced denominators must tend to infinity if there are counterexamples at arbitrarily large $B$, since the error tends to zero and $\beta$ is irrational.

Restricting any global labeling to disjoint subintervals gives a lower bound by the sum of their minimum costs. As in [EN-3](ENTROPY.md), take $B=\lfloor N/\alpha^j\rfloor$ for $j\ge1$ while $B$ exceeds the onset, 96 and $(\log_{16}h)/c$. Uniformly for $N\ge96$ and $h\ge1$ this yields

$$
 E_h([96,N])\ge
 \frac{\log(N/(1+\log h))}{\log\alpha}-O_{\alpha,c}(1).
$$

In particular the Green bound of §3 has an unconditional saving of order at least $(\log N)/N$ on those prefixes. Its normalization still permits a maximal limiting score.

## 5. Crucible and verdict

The zero-current comparison fails C-1. The constant current 255 passes both escape bounds and realizes $X_j=1$, $Y_j=0$ with every bridge satisfied. It even admits the actual primary and tail in the real lift if the complementary fraction is replaced by $1-a_n-T_n$. That replacement lies in $(0,1)$ and loses the rational complementary CRT constraint. This is a changed model. The literal current is nonperiodic by G-3. The comparison refutes an inference of phase decay from the escape bounds alone.

**Finite replay.** For $I=[96,256]$ the receipt records $(E_1,E_3,E_{15},E_{255})=(160,158,147,79)$ on 160 edges. The algorithm keeps the minimum cost at each final label. On the next edge each new label costs at most the previous minimum plus one, and a satisfying transition can carry over its predecessor's cost unchanged. Taking the lesser computes the exact minimum by induction. The probe compares with exhaustive labeling at $h=3$ on all 216 length-three words from a six-symbol control alphabet. The adjacent words 85 and 170 each admit a label pair at $h=3$ but cannot share the middle label. The replay also tests the all-255, all-zero and one-unit mutation controls.

**Next discriminator.** Test the density of failed shifted returns using the original complementary numerator. A positive limiting failure density at $h=1$ would exclude complete zero-phase trapping. Diffuse non-Haar laws can already have positive failure density. Their exclusion still requires cancellation in the signed cross-spectrum.
