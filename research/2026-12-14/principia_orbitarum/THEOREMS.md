# Orbitarum — proofs, arithmetic projectors and canonical cycle capacity

14 December 2026. Parent research: [CYCLORUM](../principia_cyclorum/THEOREMS.md), commit `6f920cf68306867ca3fdcb9aba0cd554f14c3db6`. All logarithms are natural. Every universal assertion below has an algebraic proof; finite checks are described separately. “PROVED LOCAL” means a proved result within the specified mathematical domain, not a new theorem-priority claim.

## Conventions and classical inputs

Use the shortcut map on positive integers

$$
 S(x)=\begin{cases}x/2&x\text{ even},\\(3x+1)/2&x\text{ odd}.\end{cases}
$$

For a chronological word $w=(b_0,\ldots,b_{n-1})$, let $k=\sum b_j$, let $j_1<\cdots<j_k$ be its odd positions, and put

$$
 c(w)=\sum_{i=1}^k2^{j_i}3^{k-i},\quad
 S_w(x)=\frac{3^kx+c(w)}{2^n},\quad D=2^n-3^k.
$$

Unless stated otherwise, cycle statements have $1\le k<n$, $D>0$. Then $D$ is coprime to 6, and each word gives a positive rational periodic point $c(w)/D$. The extension to rationals with odd denominator uses parity modulo 2. The fixed-point equation forces precisely the prescribed parity word: modulo $2^n$, it gives the same unique seed residue as the backward affine construction. Thus the periodic point is integral exactly when $D\mid c(w)$. A word is primitive when its least rotation period is $n$. For a deterministic orbit this is also the least state period.

These rational-cycle facts are classical, as recorded with sources in CY-04. The following primary sources constrain the present development:

1. John Simons and Benne de Weger, *Theoretical and computational bounds for m-cycles of the 3n+1 problem*, Acta Arithmetica 117 (2005); [author version 1.44, 2010](https://math.deweger.net/papers/%5B35a%5DSidW-3n%2B1-v1.44%5B2010%5D.pdf). Their run-level cycle matrix and positive logarithmic correction are classical antecedents of OR-02/03/06. Their $m$ counts local minima; our $m$ below is the value of the global minimum, and $n$ counts shortcut steps. These conventions must not be conflated.
2. Kevin Knight, *Collatz high cycles do not exist*, Discrete Mathematics 349(3), 114812 (2026), [DOI](https://doi.org/10.1016/j.disc.2025.114812), [publisher description and section snippets](https://www.sciencedirect.com/science/article/abs/pii/S0012365X25004200). The coprime upper Christoffel family in OR-05 is the high-cycle family in that paper. Our explicit endpoint proof recovers its integer exclusion and records the reduced denominator; we make no claim to have first excluded this family. The publisher description and snippets, not a claimed full-text audit, supplied the literature identification.
3. The fixed-logarithm Baker–Wüstholz lower bound is imported only where explicitly stated in OR-06, from the primary reference already given in CY-05. No other result here depends on it.

## OR-01. Universal central descent and the trivial-cycle discount (PROVED LOCAL)

### Statement and proof

Let $x_0,\ldots,x_n$ be an actual positive integer shortcut segment, with $k$ odd inputs. An even step has ratio $1/2$. For an odd input,

$$
 \frac{S(x)}x=\frac{3+1/x}{2}\le2,
$$

with equality exactly at $x=1$. Multiplication gives

$$
 \boxed{\frac{x_n}{x_0}\le2^{2k-n}.}
$$

If $n>2k$, strict descent follows. If $n=2k\ge2$, non-descent forces equality in every odd step. Every odd input is then 1. Once such an input occurs, the orbit lies in $\{1,2\}$; equality of endpoints therefore forces $x_0\in\{1,2\}$. Conversely those two starts return to themselves at each even depth. Consequently, at every central Pascal node $(2k,k)$, exactly the two least positive seed lifts 1 and 2 fail to descend. Every other positive integer lift descends.

This supersedes the earlier finite exact-two result through height 80. No equidistribution, probability or asymptotic passage is used.

### Exact nonnegative discount and sharp contraction

For a positive odd integer define

$$
 \sigma(x)=\log\frac{4x}{3x+1}.
$$

Then $\sigma(x)\ge0$, equality holds only at 1, and $\sigma(x)\ge\log(6/5)$ for odd $x\ge3$. The exact identity is

$$
 \boxed{\log\frac{x_n}{x_0}=(2k-n)\log2-
 \sum_{j:b_j=1}\sigma(x_j).}
$$

If $q$ counts the odd inputs greater than 1, then

$$
 \frac{x_n}{x_0}\le2^{2k-n}(5/6)^q.
$$

At a central segment with $x_0>2$, necessarily $q\ge1$: otherwise all step inequalities are equalities, while an input 1 forces the endpoint into the trivial cycle. Hence

$$
 \boxed{x_{2k}\le\frac56x_0\quad(x_0>2,\;k\text{ odd inputs}).}
$$

The constant is sharp: $6\to3\to5$. If $r$ is a nontrivial least seed in this node and $y=S^{2k}(r)$, then

$$
 (4^k-3^k)r-c(w)=4^k(r-y)\ge4^k,
 \qquad (4^k-3^k)r-c(w)\ge4^kr/6.
$$

This is an actual source-to-integer-lift inequality, stronger than bounding offsets without their seed addresses. The activation correction from the previous ledger,

$$
 D_{\rm act}=\sum_{j:b_j=1}\log(1+1/(3x_j)),
$$

satisfies $\sum\sigma=k\log(4/3)-D_{\rm act}$. The history-normalized quantity $x_n2^{n-2k}$ is nonincreasing. Its omitted parity normalizer can grow, so this is not a Lyapunov proof for the unnormalized orbit.

### A wider deterministic cone and a seed-sensitive barrier

For a start $x_0>2$, if the segment visits 1 then its endpoint is at most 2. Otherwise every odd input is at least 3, and

$$
 \frac{x_n}{x_0}\le\frac{(10/3)^k}{2^n}.
$$

Thus $10^k\le3^k2^n$ guarantees strict descent. Equality of these integers is impossible for positive depth by unique factorization. Equivalently, a sufficient cone is

$$
 \frac{k}{n}\le\frac{\log2}{\log(10/3)}\approx0.5757166425.
$$

More precisely, let $m$ be the least odd integer at least $x_0$. If there has been no earlier descent, every odd input is at least $m$. Thus

$$
 \frac{x_n}{x_0}\le\frac{(3+1/m)^k}{2^n}.
$$

The exact integer test $(3m+1)^k<2^nm^k$ then forces a descent by that depth. This constrains a prolonged non-descending prefix; it does not show that every parity history crosses the constraint.

### Hostile controls

The positive rational central cycle $5/7\to11/7\to20/7\to10/7\to5/7$ has word 1100. Its first odd input is below 1, so its odd gain exceeds 2. The integer-domain hypothesis is essential. Changing the source to $5x+1$ gives the central growth $3\to8\to4$; changing it to $3x+3$ gives the extra central cycle $3\to6\to3$. Source normalization matters.

The integer 31 never reaches the central line relative to its own starting time. Its exact prefix reaches 1 at $n=67,k=39$, with surplus $2k-n=11$; every earlier positive-time surplus is at least 1. The subsequent $1\to2\to1$ tail alternates surplus 12 and 11 forever. This finite-prefix-plus-periodic-tail argument shows why central descent alone cannot be a convergence criterion.

## OR-02. Affine origin transport and finite spectral closure (PROVED LOCAL)

For $0\le\alpha\le1$, direct substitution gives

$$
 \log\frac{S(x)+\alpha}{x+\alpha}
 =b\log3-\log2+d_\alpha(x),
$$

where

$$
 d_\alpha(x)=\begin{cases}
 \log(1+\alpha/(x+\alpha)),&x\text{ even},\\
 \log(1+(1-\alpha)/(3(x+\alpha))),&x\text{ odd}.
 \end{cases}
$$

Both corrections are nonnegative. Summing a finite segment retains the endpoint term. On a positive closed cycle it vanishes, so, writing $\delta=n\log2-k\log3>0$,

$$
 \boxed{\delta=
 \sum_{\rm odd}\log(1+1/(3x))
 =\sum_{\rm even}\log(1+1/(x+1)).}
$$

The odd branch is a pure dilation in the coordinate $x+1$; the even branch is a pure dilation in $x$. Moving between these origins moves the correction between branches. The total closed-loop correction remains fixed. This is an exact affine coboundary relation, not a physical heat law.

Let $O,E$ be the odd/even state multisets of a supplied finite cycle and set

$$
 P_O(z)=\prod_{x\in O}(z+x),\quad P_E(z)=\prod_{x\in E}(z+x).
$$

The image multiset equals the initial multiset. Factoring its polynomial yields

$$
 \boxed{2^nP_O(z)P_E(z)=3^kP_O((2z+1)/3)P_E(2z).}
$$

Conversely, for a supplied finite positive integer multiset correctly divided by parity, this polynomial identity says that the image multiset is unchanged. It therefore describes a finite union of cycles with multiplicity, not necessarily one primitive cycle. Its logarithmic derivative is the corresponding resolvent trace identity. Its power sums give, for every integer $r\ge1$,

$$
 (2^r-1)\sum_{E}x^r=(3^r-2^r)\sum_{O}x^r+
 \sum_{j=0}^{r-1}\binom rj3^j\sum_{O}x^j.
$$

In particular $\sum_E x=\sum_O x+k$. These are exact finite spectral/moment constraints. They are not by themselves an exclusion of integer solutions.

## OR-03. The integer rail matrix has a cyclic obstruction group (PROVED LOCAL; classical matrix antecedent)

Write the periodic branch equations as

$$
 2x_{i+1}-3^{b_i}x_i=b_i,\qquad x_n=x_0.
$$

Let $M_w$ be the integer matrix of this cyclic system. Its determinant has only the all-diagonal and all-shift contributions:

$$
 \det M_w=(-1)^{n-1}(2^n-3^k)=(-1)^{n-1}D.
$$

Define a row vector

$$
 \ell_i=2^i3^{\sum_{j>i}b_j}.
$$

All interior columns telescope, leaving

$$
 \ell M_w=(D,0,\ldots,0),\qquad \ell b=c(w).
$$

The map $y\mapsto\ell y\pmod D$ is onto because $\ell_0$ is a unit modulo $D$. It kills $M_w\mathbb Z^n$. Both its kernel and $M_w\mathbb Z^n$ have index $D$, so they are equal. Therefore

$$
 \boxed{\mathbb Z^n/M_w\mathbb Z^n\simeq\mathbb Z/D\mathbb Z,\qquad [b]\longmapsto c(w)\bmod D.}
$$

Equivalently the Smith normal form has invariant factors $1,\ldots,1,D$. The system has an integer solution exactly when its forcing class vanishes. For $D>0$, that solution is the positive rational cycle already constructed, now integral; the row equations themselves force the correct integer parities.

Since $D$ is coprime to 6, $M_w$ is invertible over $\mathbb Z_2$ and $\mathbb Z_3$, and over $\mathbb R$. The remaining integral obstruction is detected at primes dividing $D$. This makes the missing place precise: it is a finite cyclic quotient of the actual periodic affine equations. Conservation of slope at the original three places cannot annihilate this quotient. The run-level matrix determinant in Simons–de Weger is a classical predecessor; the displayed unit-step cokernel is proved explicitly here.

## OR-04. Rotation packets, bra-kets and the arithmetic projector (PROVED LOCAL)

Let $Rw=(b_1,\ldots,b_{n-1},b_0)$. The offset calculation gives

$$
 2c(Rw)=3^{b_0}c(w)+b_0D.
$$

Because 2 and 3 are units modulo $D$, the number $\gcd(c(w),D)$, and hence the reduced denominator $D/\gcd(c(w),D)$, is constant on each rotation orbit.

Let $\mathcal H^{\rm prim}_{n,k}$ have orthonormal basis $\{|w\rangle:w\text{ primitive of weight }k\}$. Rotation is the unitary permutation $R|w\rangle=|Rw\rangle$. Define the actual offset observable $\widehat C|w\rangle=c(w)|w\rangle$ and the integer projector

$$
 \boxed{\Pi_0|w\rangle=\mathbf1_{D\mid c(w)}|w\rangle,
 \qquad\Pi_0=\frac1D\sum_{h=0}^{D-1}
 \exp(2\pi i h\widehat C/D).}
$$

The second formula is finite character orthogonality. It is positive because it is exactly a diagonal 0/1 projector; positivity does not supply the value of its rank. Denominator invariance gives $[\Pi_0,R]=0$, and the selection consists of whole primitive word orbits.

For each such orbit $\mathcal O$, the Fourier kets are

$$
 |\mathcal O,\ell\rangle=\frac1{\sqrt n}
 \sum_{j=0}^{n-1}e^{-2\pi i\ell j/n}|R^jw\rangle,
 \quad R|\mathcal O,\ell\rangle=e^{2\pi i\ell/n}|\mathcal O,\ell\rangle.
$$

Every selected orbit supplies one ket at every frequency $\ell=0,\ldots,n-1$. With

$$
 E_\ell=\frac1n\sum_{j=0}^{n-1}e^{-2\pi i\ell j/n}R^j,
 \qquad P_{n,k}=\operatorname{Tr}\Pi_0,
$$

we obtain

$$
 \boxed{\operatorname{Tr}(\Pi_0E_\ell)=P_{n,k}/n
 =\#\{\text{primitive positive integer cycles at }(n,k)\}.}
$$

Proof: every nonidentity rotation has zero diagonal on primitive words, while the identity contribution is $P_{n,k}/n$. The same count is obtained by selecting the unique minimum-offset representative from each positive primitive rational orbit. Distinct primitive rotations have distinct states, since a repeated state in a deterministic orbit would give a shorter period.

This proves the packet-capacity implication $P_{n,k}<n\Rightarrow P_{n,k}=0$. For nontrivial cycles remove the two-dimensional trivial block at $(2,1)$; write its remaining count $P^{\rm nt}_{n,k}$. All minimum-residue capacities in OR-06 apply to $P^{\rm nt}$, not to the trivial block.

### Two necessary countermodels

Commutation alone is insufficient. On a single $n$-cycle, the rank-one constant-vector projector $J/n$ commutes with rotation and occupies only frequency zero. Our packet theorem additionally uses the diagonal selection of complete word orbits.

Nor does pigeonhole force the integer class. The primitive positive rational cycle

$$
 19/5\to31/5\to49/5\to76/5\to38/5\to19/5
$$

has $n=5,k=3,D=5$. Its five states exceed the four unit classes modulo 5, so residue collisions are unavoidable. Numerator residues are $4,1,4,1,3$; all five states retain denominator 5, and none is integral. A repeated residue creates an integer difference, not an integer point.

## OR-05. Local exchanges that force the full denominator (PROVED LOCAL; high-cycle exclusion recovered)

### Adjacent exchange

If $u=p10s$ and $v=p01s$, with the differing pair beginning at zero-based position $j$ and $h$ odd bits in suffix $s$, then

$$
 c(v)-c(u)=2^j3^h.
$$

Earlier contributions acquire the same total odd multiplier; later contributions are identical, and the moved activation contributes the displayed difference. If these two words are rotations of each other, the common $\gcd(c,D)$ must divide a unit modulo $D$. Consequently $\gcd(c,D)=1$: the full denominator survives. A formal interchange that is not a rotation of the same word does not justify this conclusion.

### Endpoint exchange

If $w=1u0$, $v=0u1$, then

$$
 c(v)=3c(w)+D-2^{n-1}.
$$

If $w,v$ belong to the same rotation orbit, their common divisor with $D$ divides $2^{n-1}$ and hence equals 1. This also forces the full denominator. It is useful when the exchanged bits are separated by a long block.

### Explicit infinite mechanical family

For $\gcd(n,k)=1$, $0<k<n$, define the upper and lower mechanical words

$$
 w_j=\left\lceil\frac{(j+1)k}{n}\right\rceil-
 \left\lceil\frac{jk}{n}\right\rceil,
 \quad
 v_j=\left\lfloor\frac{(j+1)k}{n}\right\rfloor-
 \left\lfloor\frac{jk}{n}\right\rfloor.
$$

No internal $jk/n$ is integral, so $w=1u0$, $v=0u1$ with identical interior $u$. If $t=k^{-1}\pmod n$, then $v_j=w_{j+t\bmod n}$. To see this, write $r=jk\bmod n$. The upper word is 1 for $r=0$ or $r\ge n-k+1$, and the lower word for $r\ge n-k$; adding 1 modulo $n$ converts these indicator sets. They are rotations, so the endpoint theorem yields

$$
 \boxed{\gcd(c(w),|2^n-3^k|)=1.}
$$

For a positive integral cycle one would need $D=1$. If $n\ge3$, the equation $2^n-3^k=1$ would give $3^k\equiv7\pmod8$, impossible since powers of 3 are 1 or 3 modulo 8. The remaining case is $(n,k)=(2,1)$, the trivial cycle. When $\gcd(n,k)=d>1$, the mechanical word repeats the coprime word of parameters $(n/d,k/d)$; its fixed point is unchanged, with reduced denominator $|2^{n/d}-3^{k/d}|$. Thus the only integral positive members are repetitions of the trivial alternating word.

This explicit family is the high-cycle family excluded in Knight's 2026 paper. The above proof is self-contained; it is included as a recovered classical exclusion and a transparent denominator certificate, not a claim that all words are balanced.

For a boundary control, the primitive word 110000 has $n=6,k=2,D=55,c=5$, and cycle

$$
 1/11\to7/11\to16/11\to8/11\to4/11\to2/11\to1/11.
$$

Its denominator reduces from 55 to 11. Therefore primitive rotation coherence alone does not force full denominator. The in-orbit exchange hypothesis is substantive.

## OR-06. Canonical minimum capacity and its Gamma form (PROVED LOCAL; classical product-bound core)

### Minimum restrictions and the upper bound

Consider a nontrivial primitive positive integer cycle. Its minimum $m$ is odd, since an even minimum immediately halves. No cycle state is divisible by 3: there is an odd step, its output is a 3-unit, and subsequent branches preserve being a 3-unit. If $m>1$ and $m\equiv1\pmod4$, two shortcut steps give $(3m+1)/4<m$, impossible. Therefore

$$
 \boxed{m\equiv7\text{ or }11\pmod{12},\qquad m\ge7.}
$$

Telescoping the actual step ratios gives, for the $k$ odd cycle states,

$$
 2^n=\prod_{i=1}^k(3+1/x_i),\qquad
 \delta=\sum_i\log(1+1/(3x_i)).
$$

Hence $(3m+1)^k\ge2^nm^k$, and

$$
 m\le\frac1{2^{n/k}-3}<\frac{k}{3\delta}.
$$

Primitivity makes the odd states distinct. Let $a_1(m)<\cdots<a_k(m)$ be the first $k$ positive integers at least $m$ coprime to 6. The sorted actual odd states satisfy $x_{(i)}\ge a_i(m)$, so

$$
 \boxed{\prod_{i=1}^k(3a_i(m)+1)\ge2^n\prod_{i=1}^ka_i(m).}
$$

Define $U(n,k)$ to be the largest integer trial bound $m\ge1$ passing this inequality, or 0 if none passes. Its left-to-right normalized ratio is nonincreasing and tends to $3^k/2^n<1$; therefore doubling followed by exact binary search computes a finite $U$. Trial values need not themselves be units; actual candidate minima must satisfy the residue restriction. For example $U(8,5)=25$, while the largest candidate minimum is 23.

### Exact Gamma product

When $m$ itself is coprime to 6, put $d=4$ if $m\equiv1\pmod6$, and $d=2$ if $m\equiv5\pmod6$. The sorted unit set alternates progressions $m+6j$ and $m+d+6j$. With $h=\lceil k/2\rceil$, $l=\lfloor k/2\rfloor$, define

$$
 F(a,r)=\frac{\Gamma(a/6+r+1/18)\Gamma(a/6)}
 {\Gamma(a/6+1/18)\Gamma(a/6+r)}.
$$

The functional equation for Gamma gives

$$
 B_k(m):=\prod_{i=1}^k\left(1+\frac1{3a_i(m)}\right)
 =F(m,h)F(m+d,l),\qquad e^\delta\le B_k(m).
$$

This is a product identity over the admissible odd states. Numerical Gamma evaluation is unnecessary; the proof and probes use rational rising factorials. For fixed $m$, $\log B_k(m)=\frac19\log k+O_m(1)$, by either the Gamma ratio asymptotic or summing $1/(3a_i)+O(a_i^{-2})$. Because $m\ge7$, $B_k(m)\le B_k(7)$, so every nontrivial primitive cycle satisfies

$$
 0<n\log2-k\log3\le\frac19\log k+O(1).
$$

Thus candidate nodes at height $n$ lie within $O(\log n)$ rows below the critical slope $\log2/\log3$. This does not exclude those rows. The packing step is invalid for repeated cycles: two repetitions of $1\leftrightarrow2$ have two equal odd states 1, and their actual product $16/9$ exceeds the distinct-unit substitute $64/45$. Primitivity cannot be dropped.

### Lower bound and exact cycle capacity

The adjacent exchange calculation shows that moving an odd bit to the right increases $c$. Hence the minimum offset in the whole node occurs at $1^k0^{n-k}$ and is $c_{\min}=3^k-2^k$. At the rotation anchored at the cycle minimum, $c=Dm$. Therefore

$$
 L(n,k):=\left\lceil\frac{3^k-2^k}{D}\right\rceil\le m\le U(n,k).
$$

Let

$$
 A(M)=\left\lfloor\frac{M+5}{12}\right\rfloor+
 \left\lfloor\frac{M+1}{12}\right\rfloor\quad(M\ge0).
$$

This counts positive integers at most $M$ congruent to 7 or 11 modulo 12. Each primitive cycle has one minimum and two distinct cycles cannot share it. With $P^{\rm nt}_{n,k}$ as in OR-04,

$$
 \boxed{\frac{P^{\rm nt}_{n,k}}n\le
 \max\{0,A(U)-A(L-1)\}.}
$$

This is the canonical capacity bound. It excludes the trivial primitive cycle at $(2,1)$ by definition. If the total count $P$ is used instead, add $\mathbf1_{(n,k)=(2,1)}$ to the right side.

Each interval candidate can be tested for at most $n$ actual shortcut updates: reject it once a state falls below $m$, if it returns too early, if its weight is wrong, or if it fails to return at step $n$. Every nontrivial primitive cycle is detected exactly once. This is a complete finite algorithm for a prescribed node, not a finite algorithm establishing every node at once.

Minimum-anchored prefixes also obey $(3m+1)^{k_j}\ge2^jm^{k_j}$ and the sharper affine constraint $c_j\ge(2^j-3^{k_j})m$, because their endpoints cannot be below $m$. Conditioning on this constraint does not license independent fair parity bits.

Applying the classical fixed-logarithm bound from CY-05, $\delta\ge c n^{-C}$ for fixed effective constants, gives $m=O(n^{C+1})$ and $P^{\rm nt}_{n,k}=O(n^{C+2})$. These are huge-constant bounds in the numerical period $n$, not in its bit-length, and do not bound how large an unknown period can be. The finite interval computations below do not use this estimate.

### Exact example and selected-node evidence

At $(n,k)=(8,5)$, $D=13$, $c_{\min}=211$, $L=17$, $U=25$. Only 19 and 23 satisfy the minimum residues. Their exact paths are

$$
 19\to29\to44\to22\to11<19,
$$
$$
 23\to35\to53\to80\to40\to20<23.
$$

Nine updates rule out both possible minima. Since $\gcd(8,5)=1$, every word at this node is primitive; its entire integer zero class is empty.

The receipt records the following selected-node tests. Bounds and decisions use exact integers, not floating-point thresholds.

| $n,k$ | $L,U$ | Candidate minima | Direct updates | Surviving primitive cycles |
|---|---|---:|---:|---:|
| 5,3 | 4,1 | 0 | 0 | 0 |
| 8,5 | 17,25 | 2 | 9 | 0 |
| 16,10 | 9,19 | 2 | 9 | 0 |
| 27,17 | 26,121 | 16 | 194 | 0 |
| 46,29 | 40,343 | 51 | 610 | 0 |
| 65,41 | 87,1133 | 174 | 1758 | 0 |
| 485,306 | 978,99323 | 16392 | 162253 | 0 |

The $(16,10)$ node can also contain repetitions from $(8,5)$, which was separately excluded. The other listed pairs are coprime. This table does not test all periods through 485 and is not a new computational cycle-search record.

## OR-07. The remaining proof obligations

For nontrivial cycles, the exact target is

$$
 \operatorname{Tr}(\Pi^{\rm nt}_0E_\ell)<1
 \quad\text{for every admissible }(n,k),
$$

equivalently zero surviving canonical minima. No theorem above establishes this uniformly over the near-critical, nonmechanical word families. Small-modulus cancellation does not automatically control the projector at the full $D$, and positive Hilbert norm does not make that projector vanish. OR-05 supplies a useful sufficient word property, not a characterization of every candidate.

For a divergent positive integer trajectory, there is no finite cycle word or periodic quotient. One needs a source-sensitive bound forcing the cumulative discount to outweigh any sustained parity surplus, or another actual-seed descent theorem. The history-normalized monotonicity and Haar packet statements alone do not do this.

The next discriminating work is to bound the integral projector on nonmechanical primitive words using a source-derived exchange relation or a uniform canonical-minimum/prefix exclusion. Any such proposed relation must survive the denominator-11 control and the five-state denominator-5 countermodel. A claimed all-seed descent implication must also handle the 31 trajectory, which never enters the central line. These are concrete proof obligations, not asserted consequences of coherence.
