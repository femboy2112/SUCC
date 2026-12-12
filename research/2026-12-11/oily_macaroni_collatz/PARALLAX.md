# A moving periodic comparison for a selected integer

**Status** — local proofs, conditional only on the cited classical theorems in their stated domains. The estimates do not assume that any orbit terminates. They apply to the *shortened* map. All logs are binary. Let $\theta=\log_2 3,\ \mu=\theta-1$. The letters below denote actual input parities, in time order.

## Results at a glance

* On every injective positive orbit, for each $0<\alpha<1$,
  $$
  \min_{1\le p\le N^\alpha}
  \frac{\#\{0\le i<N:b_i\ne b_{i+p}\}}{\log_2 N}
  \longrightarrow\infty. \tag{1}
  $$
  This excludes even a changing lag with only logarithmically many disagreements. The same bound holds uniformly for finite segments with controlled starting height and no corresponding merger. In particular the count of **runs** grows superlogarithmically.
* Disagreements can be dense inside a bounded number of intervals. On any sufficiently long length-$L$ window with $p=o(L)$, nonmerger forces their total width plus a specified odd-step surcharge and the logarithmic source height to pay at least $L-o(L)$ bits. Local odd counts in the two windows can differ arbitrarily.
* On primitive positive integer cycles, every lag with at most $C\log n$ disagreements has **bounded additive order** modulo the period $n$, uniformly in $n$ for fixed $C$. Bounded order is a remaining possibility. This result uses the explicit height and packing estimates in [CYCLES.md](CYCLES.md).

The conceptual change from a single repeated word in [#879 CN-05](https://github.com/femboy2112/SUCC/pull/879) is to carry a different rational periodic point at **every** tick. This absorbs the long common portions even when the two compared branches have unequal slopes. The method of [rStation 276, Theorem 1](https://rstation.ai/problems/collatz/papers/276) treats two arbitrary orbits with locally weight-matched substitutions. We use its valuable common-basis idea, proved below, and pay for the lag to remove that weight constraint on a single orbit. Neither result contains the other in full. [rStation 313](https://rstation.ai/problems/collatz/papers/313) treats a single unequal-weight interval via a shifted unit and an effective two-logarithm bound. Here the number of intervals is any fixed integer. No priority claim.

## P1. The exact signed defect

Let $x_i=T^i x_0$ for an integer $x_0$, $b_i=x_i\bmod2$, and $p\ge1$. For a word $w$ let $h(w)$ be its weight and
$$
 c(w)=\sum_{j=0}^{|w|-1}b_j2^j3^{\sum_{k>j}b_k},
 \qquad F_w(u)=(3^{h(w)}u+c(w))/2^{|w|}.
$$
These are the CN-01 convolution at 3 and its real affine map. At 1 the same polynomial gives the pure parity signal. For each window $w_i=b_i\cdots b_{i+p-1}$ set
$$
 A=2^p,\quad d_i=A-3^{h(w_i)},\quad r_i=c(w_i)/d_i,\qquad
 z_i=\frac{x_i-x_{i+p}}{d_i}=\frac{x_i-r_i}{A}.
$$
Every $d_i$ is odd and nonzero, so $z_i$ is a rational with odd denominator. $r_i$ is the unique affine fixed point of that word, with its legal periodic 2-adic itinerary by the parity cylinder bijection. Its sign or integrality is immaterial. $z_i=0$ means a real merger, $x_i=x_{i+p}$. A merger persists.

Write $b=b_i$, $e=b_{i+p}$ and $g=3^{h(v)}, c=c(v)$ for the intervening $p-1$ letters $v$. Then
$$
 \boxed{2z_{i+1}=3^b z_i+(b-e)\frac{4c+A-g}{d_i d_{i+1}}.} \tag{2}
$$
Indeed $r_i=(g b+2c)/(A-3^b g)$ and
$F_b(r_i)=(3^b c+bA/2)/(A-3^b g)$, whereas $r_{i+1}$ has the latter expression with $e$ in place of $b$. Subtract and use $z_i=(x_i-r_i)/A$. Thus the source is exactly zero on agreement and is a **2-adic unit** on each disagreement, since $4c+A-g$ is odd. The orientation is earlier minus later. The affine multiplier simultaneously acts on $\mathbb R,\mathbb Q_2,\mathbb Q_3$ with product of local norms one.

In observer language, the binary readouts give the support and sign of the defect, the ternary polynomial gives its magnitude, and the real integer contributes the initial displacement. Dropping that displacement changes the equation. A clock permutation or a Haar law alone fixes none of the selected costs below.

## P2. The arithmetic estimate used in the proof

Fix a finite set $S$ of primes including 2 and 3. Write $u_S(a)$ for the positive part of $|a|$ left after stripping all primes in $S$, for a nonzero integer $a$. Write $v_l$ for the exponent at a prime $l$. Fix $k,C$ and $\eta>0$. Suppose nonzero integers $X,U_1,\ldots,U_k,Z$ satisfy
$$
 Z=X+\sum_j U_j,\quad v_2(Z)\ge L,\quad
 0\le v_2(U_1)<\cdots<v_2(U_k)<L,\qquad
 \max(|X|,|U_j|,|Z|)\le2^{CL}.
$$
Then for all sufficiently large $L$, uniformly over these integers,
$$
 \boxed{\quad |X|\!\!\prod_{\ell\in S\setminus\{2\}}|\!X\!|_\ell
 \prod_j u_S(U_j)>2^{(1-\eta)L}.\quad} \tag{3}
$$
The height ceiling matters when stripping arbitrarily large powers from $X$. For $k=0$ this is immediate. The argument also permits any smaller number of terms for fixed $k$ by taking a maximum over the finitely many dimensions.

**Proof.** There is no vanishing nonempty proper subsum of $(X,U_1,\ldots,U_k,-Z)$. Take the complement if needed to omit $X$, then use the unique smallest binary valuation, or $Z\ne0$.

Suppose there is a violating sequence with $L\to\infty$. Take a rational linear subspace $V\subseteq\mathbb Q^{k+1}$ of least dimension containing such a sequence of $(X,U_1,\ldots,U_k)$. Use the coordinate forms and $Z=X+\sum U_j$ on $V$. There is a basis of $V^*$ consisting of $X$ and some $U_j$ in which replacing $X$ by $Z$ still gives a basis. Here are the details of the basis exchange.

Start with a basis containing $X$ from the coordinates. In the bipartite graph joining each nonbasis form to the basis elements in its support, $X$ and $Z$ are connected. Otherwise split the identity $X+\sum U_j-Z=0$ into the direct sum of the component spans and evaluate to obtain a forbidden proper subsum. Choose a basis with shortest possible such path. If its beginning is $X,f,B,g,\ldots,Z$ (possibly $g=Z$), pivot $B$ out for $f$. Form $g$ now has a nonzero $X$ coefficient, as it previously lacked one. If there is a next basis vertex, its coefficient in $g$ survives because $f$ did not use that vertex. Later nonbasis vertices did not use $B$, by shortestness. This shortens the path, a contradiction. Thus $Z$ uses $X$, giving the exchange.

Use the first basis at infinity and all primes in $S$ except 2, and the exchanged basis at 2. The product of all corresponding absolute values is
$$
 |Z|_2\, |X|\!\!\prod_{\ell\in S\setminus\{2\}}\!\! |X|_\ell
 \prod_{j\ {\rm in\ basis}}u_S(U_j)
 \ \le\ 2^{-\eta L},
$$
since omitted factors are positive integers. In the first basis the point has integer coordinates of sup norm $H\le 2^{CL}$. Divide out their gcd if needed. By the product formula this cannot increase the product, and only reduces the height. For dimension at least two this contradicts minimality of $V$ by the rational $S$-adic Subspace Theorem, with fixed independent forms at each place and exponent e.g. $\eta/(2C)$ for $C>0$. Bounded primitive heights also give finitely many lines. In dimension one $Z$ is a fixed nonzero rational times $X$, so the displayed product is bounded below by a positive constant by the product formula. This proves (3). No effective onset is asserted. $\square$

Classical input: Schlickewei, [1977](https://doi.org/10.1007/BF01220405), in the rational $S$-adic form stated by [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) with as many forms as variables. See also [Evertse 1984](https://www.numdam.org/item/CM_1984__53_2_225_0/) and the comparison above. Our derivation keeps the 2-factor of the initial displacement and permits deleting a **fixed** bank of odd prime powers under a height ceiling. No uniformity in the number of primes, dimension or $\eta$ is implied.

## P3. A price for unequal-weight disagreement intervals

On $[0,L)$ suppose $x_L\ne x_{L+p}$. Cover the mismatches by $k\le K$ disjoint nonempty intervals $[t_j,t_j+l_j)$ in time order, discarding empty-of-error intervals. Let $h_j$ be the earlier word's weight on interval $j$, $s$ its total weight on $[0,L)$, $s_j^+$ its weight strictly after interval $j$. Use
$$
 D=|d_0|\prod_j |d_{t_j}d_{t_j+l_j}|,\qquad
 B_j=2^{l_j} z_{t_j+l_j}-3^{h_j}z_{t_j}.
$$
$D$ is odd, $D\le 3^{(2k+1)p}$, and clears every endpoint denominator used here, since $d$ is unchanged between disagreements. By (2) the valuation of $B_j$ is exactly the index of the first mismatch within that interval. Iterating gives (3)'s hypotheses on signs and valuations for
$$
 X=3^s D z_0,\qquad U_j=2^{t_j}3^{s_j^+}D B_j,\qquad
 Z=2^L D z_L .
$$
In particular (3) charges the exact product
$$
 |D z_0|\!\prod_{\ell\in S\setminus\{2\}} |D z_0|_\ell
 \prod_j u_S(D B_j)>2^{(1-\eta)L}. \tag{4}
$$
This holds for fixed $K,S$ and $\eta>0$, $p\le L$, and $\log(1+|x_0|)=O(L)$ with a fixed implied bound. To check the height premise, $|x_i|+1\le(3/2)^i(|x_0|+1)$ and $|d_i|\ge1$. Thus every term has at most $O_K(L+\log(1+|x_0|))$ bits, also by the bounds below.

For a usable width estimate put $W=\sum_j l_j$, $H=\sum_j h_j$. For a length-$l$ word with $h$ ones, $0\le c(w)\le 2^{l-h}(3^h-2^h)$ by moving the ones as far right as possible. In particular $|r_i|\le3^p$. The entire change to the rational reference inside an interval telescopes:
$$
 A B_j=3^{h_j} r_{t_j}+c(b_{t_j}\cdots b_{t_j+l_j-1})-2^{l_j}r_{t_j+l_j}.
$$
Consequently $|B_j|\le 3(3/2)^p 2^{l_j+\mu h_j}$ and
$|z_0|\le (1+|x_0|)(3/2)^p$. Dropping all prime savings in (4) proves
$$
 \boxed{\log(1+|x_0|)+W+\mu H+
 (k+1)[(2k+1)\theta+\mu]p+k\theta>(1-\eta)L.} \tag{5}
$$
The real-height restriction may be dropped in (5) because an input above $2^L$ already pays the bill. Likewise for $p>L$. Constants here are deliberately conservative. The bound applies to signed starting integers too.

For example, from any fixed positive start on an injective orbit, if $p=o(L)$ then for **any fixed number** of covering intervals
$$
 \liminf W/L\ \ge\ 1/\theta=\log_3 2.
$$
This is a width lower bound, not a positive density of mismatches. The stronger price $W+\mu H$ uses the earlier word itself. The same argument works on moving windows with sublinear logarithmic starting height. If the price is too small at sufficiently large scale, **the two actual endpoints must have merged**, i.e. the orbit has reached a cycle whose period divides $p$. For $p=2$ this captures the trivial positive cycle: the four period-two words have fixed points $0,-1,1,2$. For general $p$ one still owes cycle exclusion.

## P4. Uniform superlogarithmic separation

Here and below only finite comparisons are needed. Let $0<\alpha<1$ be fixed. Consider length $N$ comparisons with $1\le p\le N^\alpha$, $x_N\ne x_{N+p}$ and $\log(1+|x_0|)\le N^\alpha$. Put $\beta=(1+\alpha)/2$. Take disjoint windows $[L,2L)$ with $L$ a power of two in $[N^\beta,N/2]$. On each,
$$
 \log(1+|x_L|)\le N^\alpha+\mu L.
$$
Each window ends before or at $N$ and hence has no merger. For any fixed $K$, (5) forbids $K$ or fewer mismatches there for all sufficiently large $N$, uniformly: use singleton intervals, $W+\mu H\le\theta K$, $p/L=o(1)$, and $\eta=(1-\mu)/2>0$. There are $(1-\beta)\log N+O(1)$ such windows. Letting the fixed $K$ be arbitrarily large proves (1) and its stated finite-segment version. No exchange between a growing dimension and the Subspace Theorem occurred.

A more flexible consequence uses $M=\max(1,p,\log(1+|x_0|))$. If $N/M\to\infty$ along any sequence of nonmerging comparisons, the mismatch count divided by $\log(N/M)$ tends to infinity, by using $L\ge\sqrt{MN}$ in the same proof. The comparison also works in **clusters**. With fixed $K$, $\eta<(1-\mu)$, and $p/L$ sufficiently small, (5) requires total covering width at least $(1-\mu-\eta-o(1))L/\theta$ in each such window. This explicitly excludes concentration around finitely many isolated times per scale.

## P5. Cycle consequence via lag packing

Let $s_n(h)$ count disagreements over one primitive positive integer period $n$ at nonzero lag $h\bmod n$. For every fixed $C>0$ there exists $D_C$ such that
$$
 s_n(h)\le C\log n\quad\Longrightarrow\quad n/\gcd(n,h)\le D_C.
$$
To see this, begin at the minimum. By CY-1 its logarithmic height is $O(\log n)$. By CY-4 with exponent $1/2$ there is a bounded $d\ge1$ with $\|dh\|_n\le n^{1/2}$, where the norm is circular distance to zero. If $p=\|dh\|_n>0$, then $s_n(p)=s_n(dh)\le d\,s_n(h)$ by the Hamming triangle inequality and cyclic invariance. Primitivity forbids endpoint merger. Apply P4 with $N=n,\alpha=2/3$, contradicting the bounded ratio to $\log n$ for large $n$. Hence $dh=0\bmod n$ and the order is at most $d$. Absorb finitely many smaller $n$ by increasing the bound. This is uniform over cycles and lags. It is ineffective. In particular it says nothing alone against a near half-period with order two.

**Failure boundary.** $1\leftrightarrow2$ at lag two has $Z=0$. The negative fixed point $-1$ at lag one does too. $3$ and $10$ are distinct with $T(3)=5=T(10)$, so initial separation alone does not suffice for a two-source version. Mersenne prefixes permit zero disagreements on arbitrarily long windows with starting height comparable to the window length. Nonintegral periodic points give every periodic word in $\mathbb Z_2$. Removing integrality removes the finite integer product bound. These tests explain the endpoint, height and denominator hypotheses. None of (1)–(5) implies the negative real drift required for convergence.
