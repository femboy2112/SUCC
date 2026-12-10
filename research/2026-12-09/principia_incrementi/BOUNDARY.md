# Which changes of history can move a branch increment?

**Verdict.** A fixed rational error in the initial condition has a bounded total squared effect across logarithmically many depths. It can still move one increment at a suitably chosen growing depth by a full bit on a coherent comparison tape. A different threshold governs changes of the signed currents. A fraction of order $1/\log M$ already suffices to move $K_M$ by a constant, even between two rational alternatives with the entire post-onset denominator record fixed. The latter alternatives can vary with the shell. None of these bounds decides the zero seed.

## Definitions and provenance

All logarithms are natural. Use $b=16$, $\beta=15\pi/16$, and sample $n$ uniformly on $B+1,\ldots,2B$ for $B\ge2$. Write $\mu_B(x)$ for the empirical law of $y_n(x)=\{b^n x\}$. Stochastic rounding at size $m$ has law $s_m$ of $[\lfloor mY+U\rfloor]_m$ with $Y$ of the specified law and $U$ independent uniform on $[0,1)$. Brackets denote least residues. For $AM+C$ of law $s_{bM}$, with $0\le C<M$, put

$$
D_m=\log m-H(s_m),\qquad K_M=\log b-H(A\mid C).
$$

We use the [CH-5 identities and monotonicity](../principia_interferentiae/INCREMENTS.md), the carry argument of [QU-04](../principia_quotientis/THEOREMS.md), and the [O1 simultaneous sieve](../principia_interferentiae/OBSTRUCTION.md). The signed current is the one in [G-1 and G-5 at b176eb20](https://github.com/femboy2112/SUCC/blob/b176eb20da6843a4adcc360862988fed712c1a60/research/2026-12-09/principia_transversalis/GLUING.md). We include the needed current formulas below. All entropy statements concern empirical laws or explicitly specified comparison distributions.

## B1. Transfer with a loss of depth — PROVED LOCAL

For arbitrary reals $x,x'=x+s$, possibly varying with $B$, let $a_l=K_{b^l}(\mu_B(x))$ and use primes for $x'$. Define

$$
C_L=H(\lfloor b^L\{b^n s\}\rfloor)+\log 2,\qquad
E_L=2Lh_2(1/B)+L(L-1)(\log b)/B,
$$

where $h_2$ is binary entropy. For all integers $1\le d\le L$,

$$
\boxed{\sum_{l=0}^{L-1}(a_l-a'_l)^2\le 2\log b\,(C_L+E_L)},\qquad
\boxed{a_{L-d}\le a'_{L-1}+(2C_L+E_L)/d}.
$$

The second inequality holds in either direction. In particular, at most $2\log b\,(C_L+E_L)/\epsilon^2$ levels can differ by at least $\epsilon>0$.

**Proof.** Couple the two roundings at $m=b^j$ by the same $U$. The second node is the first node plus $\lfloor m\{b^n s\}\rfloor$ and a carry bit, modulo $m$. Given these two extra data either node determines the other. Nesting of floor bins gives $|D_m-D'_m|\le C_L$ for every $0\le j\le L$. By CH-5 the error of replacing $a_l$ by $D_{b^{l+1}}-D_{b^l}$ is at most $h_2(1/B)+l(\log b)/B$ for each tape. Thus the partial sums $S_j=\sum_{l<j}(a_l-a'_l)$ satisfy $|S_j|\le C_L+E_L$ since $D_1=D'_1=0$. On an arbitrary subinterval the sum is bounded in modulus by $2C_L+E_L$. Apply this last bound on $[L-d,L)$ and use monotonicity of both sequences to get the second claim.

Writing $\Delta_l=a_l-a'_l$, summation by parts gives

$$
\sum_{l<L}\Delta_l^2=S_L\Delta_{L-1}+
\sum_{j=1}^{L-1}S_j(\Delta_{j-1}-\Delta_j).
$$

Both $a_l,a'_l$ increase weakly in $[0,\log b]$. Thus the sum of the absolute coefficients on the right is at most $|\Delta_{L-1}|+a_{L-1}+a'_{L-1}\le 2\log b$.

**Application.** Suppose $L\to\infty$, $L=O(\log B)$ and $C_L=o(L)$. A vanishing top increment for $x'$ transfers to $x$ after losing $d-1$ levels for any $d=o(L)$ with $C_L=o(d)$. Such $d$ exist. This suffices for normality of a fixed $x$ if obtained on all large dyadic shells, by CH-5's energy bound and the shell criterion. In particular one may take $x=\beta$. For fixed rational $s$ of denominator $q$ we have $C_L\le\log(2q)$. After clearing powers of two one can replace $q$ in this bound by the period of the shift. B4 tests the need for a distinction between one level and many.

For clarity, on dyadic shells a vanishing increment at any diverging radix depth forces vanishing at every fixed depth by monotonicity. The endpoint formula then forces all fixed rounded laws to converge to uniform, hence weak convergence to Haar by the rounding error. To pass to arbitrary prefixes, fix a nonzero harmonic $h$ and average the next $k$ shifted copies of its character at each clock. The squared modulus of that function has Haar integral $1/k$ by orthogonality of $hb^i$ for $0\le i<k$. On any subinterval of the dyadic slab the original character sum divided by $B$ thus has modulus at most $1/\sqrt k+o(1)+2k/B$ by Cauchy–Schwarz and endpoint comparison. Take $B$ large first and then $k$ large. Summing completed slabs and one partial slab gives the usual normality criterion.

## B2. Current errors and the aperture — PROVED LOCAL

For rational initial $s$ let $R_n(s)=R_n+b^n s$ for the [O1 recurrence](../principia_interferentiae/OBSTRUCTION.md). Once its denominator is odd, decompose $R_n(s)=z_n+a_n+e_n$ with $z_n$ integral and $a_n,e_n\in[0,1)$ the CRT fractions on the 3,5 part and its complement. Equivalently $z_n=\lfloor R_n(s)-a_n\rfloor$. Write $T_n=b^n\beta-R_n$, positive and less than one for $n\ge1$ by the four-pole tail bound. Then

$$
d_j=z_{2j+3}-256z_{2j+1},\qquad
X_j=b^{2j+1}(\beta+s)-z_{2j+1}
=a_{2j+1}+e_{2j+1}+T_{2j+1}
=\sum_{k\ge0}d_{j+k}256^{-k-1}.
$$

Indeed $X_j=(d_j+X_{j+1})/256$ and $0<X_j<3$. These currents are bounded uniformly. The phases at the two native clocks are $\{X_j\},\{bX_j\}$.

**Fixed rational rigidity.** If the odd part $q$ of the reduced denominator of $s'-s$ exceeds one, every sufficiently late run of $\lfloor\log_{256}(3q)\rfloor+1$ consecutive paired currents contains a discrepancy. In fact $\|X'_j-X_j\|_{\mathbb T}\ge1/q$ after clearing twos, whereas equality for $u$ consecutive currents gives $|X'_j-X_j|<3\cdot256^{-u}$. If $q=1$ then the shift between states is eventually integral and the paired currents eventually agree. This gives a finite detection window beyond the eventual criterion G-5. A positive density of discrepancies can coexist with B1.

**Sparse errors.** More generally take any two bounded signed integer current streams defining phases by the geometric series above, with $|d'_j-d_j|\le C$ from $j_0=\lfloor B/2\rfloor$ onward. Put $j_1=B-1$ and

$$
\rho=\frac2B\#\{j_0\le j\le j_1:d_j\ne d'_j\},\qquad
W(t)=\sum_{u\ge1}\min(1,t256^{-u})
\le\lceil\log_{256}\max(1,t)\rceil+1/255.
$$

For the two shell laws let $v$ be the TV distance of the $s_{bM}$ laws. Then

$$
v\le (\rho+2/B)W(Cb^2M),\qquad
|K_M-K'_M|\le h_2(v)+v\log b .
$$

**Proof.** Changing a phase by circular distance $t$ changes its rounded law at $m$ by at most $\min(1,mt)$ in TV by linear interpolation. An error at index $k$ in the slab contributes at most $\min(1,Cb^2M256^{-(k-j+1)})$ at each of the at most two clocks of $j\le k$. Sum over $j$ and then over errors. All errors past the slab together perturb $X_j$ by at most $C256^{-(j_1+1-j)}/255$, giving the final $2W/B$ allowance. For the second bound couple the two rounded nodes with mismatch probability $v$ by matching their common masses. Conditioning also on the mismatch flag reduces each conditional entropy by a number in $[0,h_2(v)]$. On a match the conditioned laws coincide, and on a mismatch the conditional entropies lie in $[0,\log b]$.

Hence $(\rho+1/B)\log(2M)\to0$ preserves the increment for bounded $C$. In particular vanishing error density preserves every fixed level, and thus the normality truth of coherent tapes on dyadic shells.

**Regaining depth.** Even when $\rho\log M$ stays large, $\rho\to0$ still allows the transfer in B1 with $o(L)$ depth loss for diverging $L=O(\log B)$. To quantify this, take $C\ge1$, put $u=\lceil (L+1)/2\rceil$, and assume $\delta=\rho+2u/B\le1/2$. Then

$$
C_L\le \log\!\big(4(2+\lceil 2C/255\rceil)\big)
+u\big(h_2(\delta)+\delta\log(2C)\big).
$$

Indeed the streams give coherent circle orbits because $256X_j-X_{j+1}$ is integral. For the shift between them record the parity of $n$ and the $u$ current differences starting at $j=\lfloor(n-1)/2\rfloor$. Each entry is nonzero with probability at most $\delta$ by the slab count and the at most $u$ new paired clocks at the end. Each has at most $2C$ nonzero integer possibilities. Use entropy subadditivity. The unknown series tail in the difference of phases, multiplied by $b^L$, has absolute value at most $Cb^{L+1}256^{-u}/255\le C/255$ before modular reduction. This leaves at most $2+\lceil2C/255\rceil$ possible floor bins. Paying also the carry bit in B1 proves the estimate. For fixed $C$ it is $o(L)$ under the stated limit. The next two constructions test how much stronger an individual moving test can be.

## B3. Two coherent normal tapes at the threshold — PROVED LOCAL

Fix $r\ge2$. For dyadic $B=2^j$ take $N$ a multiple of $r$ asymptotic to $\sqrt j$, eventually $N\ge2r$, and $P=2^{\lceil\sqrt j\rceil}$. Put $m=b^N$, $M=m/b$ and $p=b^{1-r}$. There are two fixed normal tapes $x,\tilde x$ differing in at most $O(r/N)$ of the digits in each such shell, with

$$
K_M(\mu_B(x))=o(1),\qquad
K_M(\mu_B(\tilde x))\ge
\log b-h_2(p)-p\log(b-1)-o(1).
$$

These depths fit every fixed positive polynomial aperture. The lower bound approaches the maximum as the fixed $r$ increases.

**Construction.** Form a circuit by listing every $N$-digit word $W$ once in lexical order, each repeated consecutively $P$ times. Pair it with the circuit in which the last $r$ digits of each copy are reset so that the digit sum in each residue class of positions modulo $r$ vanishes modulo $b$. Call this word $\tilde W$. Because $r\mid N$, cyclic rotation preserves the constraints. Uniform $W$ yields uniform $\tilde W$ on the constrained set, with any consecutive $N-r$ cyclic digits uniform since each class has one missing position. Fill positions $B+2,\ldots,2B+1$ by repeating the two circuits with any common rotation, truncating at the end. These slabs partition the tail. The circuit length $F=NPm=2^{o(j)}$ is $o(B)$.

For any fixed block length, frequencies in whole circuits are asymptotically uniform on both tapes. Replacing the end of each run of copies by its own periodic continuation affects only $O(1/P)$ of starts. A partial circuit costs at most $F$ starts. The estimates hold on arbitrary subintervals of a slab with additive error $o(B)$ in counts. Summing over completed dyadic slabs and one partial slab proves normality on all prefixes. The edit count follows by counting the last $r$ positions per copy.

**Moving laws.** At resolution $m$ the shell laws differ in TV by $o(1)$ from their respective ideal rounded laws for the periodic continuation of uniform $W$ or $\tilde W$. In detail, a start with $u$ remaining digits of its run or slab costs at most $\min(1,mb^{-u})$ in TV. The sum per run is at most $N+1$, and the incomplete circuit costs $F/B$ in normalized TV. Uniformity under cyclic rotation identifies the ideal laws. The same argument works at $bm$.

The ideal first phase is $w/(m-1)$ modulo one, $w$ uniform in $0,\ldots,m-1$. At resolution $m$ the probability of node zero is $2/m$ and each other node has probability $(m-2)/(m(m-1))$ by summing the two adjacent rounding weights. TV from uniform is $1/m$, so B2's conditional entropy bound gives the first conclusion.

For the second law predict the first digit from the negative sum modulo $b$ of digits $1+r,1+2r,\ldots,1+N-r$ of the rounded word. All are in $C$. A rounding carry can disturb those digits or the first digit only if the last $r-1$ digits of $\tilde W$ are all $b-1$. This includes a possible all-maximal word wrapping to zero. The exceptional probability is $p$. Conditioning on the prediction error flag bounds $H(A\mid C)$ by $h_2(p)+p\log(b-1)$, as the error leaves at most $b-1$ choices and the bound increases up to error $1-1/b$. Transfer to the actual slab by B2.

**Overlapping observations.** Take $N$ nondecreasing in $j$. On a shell of length $H$ with $B\le H<2B$, keep the depth $M$ from $B$. The first increment still vanishes uniformly. Indeed on the next slab the finer law restricts to the coarse one by the CH-5 rounding map, which preserves grid uniformity. The same estimates on partial circuits give total additive count errors $o(B)$. For the second tape write $\lambda=(2B-H)/H$. Revealing which slab the sample came from costs at most $h_2(\lambda)$ in conditional entropy. For $\lambda$ bounded away from zero this gives

$$
K_M(\mu_H(\tilde x))\ge
\lambda\big(\log b-h_2(p)-p\log(b-1)\big)-h_2(\lambda)-o(1).
$$

This stays positive for $\lambda\ge3/5$, hence on a positive fraction of overlapping shells.

## B4. A single fixed rational translation can move one deep test — PROVED LOCAL

Take $r=3$ and choose $N$ odd in B3. For its first tape, on the same dyadic shells **one level deeper**,

$$
K_m(\mu_B(x))-K_m(\mu_B(x+1/17))=\log 2+o(1).
$$

Both tapes are normal by B3 and B1. The assertion is about comparison tapes, with no assumption on the unknown digits of $\beta$.

**Proof.** The shift at clock $n$ alternates between $\pm1/17$ because $b\equiv-1\bmod17$. In a full circuit every offset within every repeated word occurs equally on the two parities since $N$ is odd and $P$ even. The ideal law is thus the uniform periodic grid of B3 with an independent equally likely translation by either sign. The same run and truncation bounds apply, with TV error $O(1/P+F/B+N/B)$. Even multiplied by $\log(bm)$ this tends to zero. Entropies at either size thus change by $o(1)$ by the mismatch flag bound with the full alphabet.

Write $q=m-1$. Replacing the duplicate endpoint by uniform mass on the $q$ distinct grid points costs $O(1/m)$ in TV. At resolution $m$ every translate of this grid rounds to within $o(1)$ in TV of uniform, with entropy $\log m+o(1)$. To see the rate, the $q$ scaled points are spaced by $1+1/q$ in node units. The sum of the interpolation weights at each node is at most one, so the maximum mass is $1/q$ and TV is at most $1/m$. At resolution $bm$ distinct points of one grid have disjoint rounding supports. The two translated grids also have disjoint supports since

$$
\|2q/17\|_{\mathbb T}=4/17>2/b
$$

and their minimal circular separation is $(4/17)/q$. The rounded entropy of one translate by $t$ is

$$
\log q+\frac1q\sum_{i=0}^{q-1}h_2(\{bm(i/q+t)\})
=\log q+\int_0^1 h_2(u)\,du+o(1)
$$

uniformly in $t$ by coprimality of $bm,q$ and uniform continuity. Mixing the two translates adds exactly $\log2$ to their mean entropy. Apply the CH-5 endpoint identity to the actual tapes at $M=m$. This proves the claimed gap.

## B5. Realizing B3 with sparse errors in the actual CRT currents — PROVED LOCAL

For every sufficiently large dyadic $B$ there are two **rational** initial values $s,\tilde s\in(0,b^{-B})$ preserving the forcing, the 3,5 fractions and **every** reduced denominator $q_n$ for $B\le n\le2B+1$, such that the two bounds of B3 hold with $x,\tilde x$ replaced by $\beta+s,\beta+\tilde s$. Their actual paired current discrepancy fraction in B2 satisfies

$$
\rho=\Theta_r(1/N)=\Theta_r(1/\log M).
$$

**Proof.** O1 applies with cutoff $B$, no additional divisibility tests and $6>2\log 16$. Thus the $B$ digits in each slab can be prescribed separately for these two alternatives. Arbitrary continuation beyond the slab changes its rounded laws at size $m$ by $O((N+1)/B)$ in TV. We must also control the integer CRT carries, which can change even where a digit agrees.

For either seed write $y_n=y_n(\beta+s)$ and

$$
c_n=\lfloor b^n(\beta+s)\rfloor-z_n
=-\lfloor y_n-T_n-a_n\rfloor.
$$

Both $T_n$ and $a_n$ are common to the alternatives. At $n=2j+1$ the exact paired current is the two-digit integer starting at $n+1$ plus $256c_n-c_{n+2}$. We choose the common circuit rotation before applying O1.

Sample a rotation uniformly among the $F$ positions. Ignore $O(N+1)$ boundary clocks so both $N$-digit prefixes are prescribed. Conditional on the position modulo $N$, let $u$ be the number of common digits guaranteed before the next possible edit, counting zero in the final $r$ positions. Then $|y_n-\tilde y_n|\le b^{-u}$ for all continuations. For a carry difference the first tape's $N$-digit grid approximation must be within $b^{-u}+b^{-N}$ of $a_n+T_n$ modulo one. Conditional on the position modulo $N$, the current word $W$ is uniform. The first prefix is its cyclic shift except possibly at the last copy in a run, an event of probability $1/P$. Thus the probability of even a **possible** carry difference is $O(b^{-u}+1/P)$ by counting grid points. Averaging over the position costs at most

$$
\frac1N\left(r+\sum_{u=1}^{N-r}b^{-u}\right)\le\frac{r+1/(b-1)}{N}
$$

for the first term. A rotation exists with $O(Br/N+B/P+N)$ potentially affected clocks, regardless of the continuations chosen by O1. The digit differences cost $O(Br/N+N)$ more. Each clock enters at most two paired currents. This proves the upper bound. The strictly positive limiting gap in B3 and the uniform current bound in B2 force the matching lower order by B2.

**Scope and next discriminator.** B3 supplies two single infinite histories, and B4 even fixes their translation in a separate comparison. B5 supplies genuine rational trajectories only shell by shell. They pass every listed post-onset denominator test. A prebirth test as in O1 can reject them. To transfer a moving upper bound at $\log M=o(B)$ from an easier current stream at that very depth, it now suffices to prove $o(B/\log(2M))$ actual current errors on each dyadic slab with bounded future currents. B5 rules out replacing little-oh by an unrestricted big-oh on the matched-denominator family. No such approximation or upper bound for the selected zero seed has been obtained here.

## Finite adversarial check — OBSERVED

A small exact control for B3 uses $b=16,N=4,r=2$. Counts are in units $1/(m(m-1))$ from the two linear interpolation weights. The predictor makes 127430656 weighted errors out of 4294901760. Moving the minus sign inside the floor division gives 4152791040, violating the bound. This checks the residue convention and the endpoint mass only.

~~~python
b,N,r=16,4,2
m=b**N
h=[0]*m
bad=mut=0
for w in range(m):
    h[w]+=m-1-w
    h[(w+1)%m]+=w
    a,c=divmod(w//b**2,b)
    v=((a*b+c)*b+(-a)%b)*b+(-c)%b
    for i,count in ((v,m-1-v),((v+1)%m,v)):
        bad+=count*(i//b**3!=(-(i//b))%b)
        mut+=count*(i//b**3!=(-i//b)%b)
assert h[0]==2*(m-1) and all(z==m-2 for z in h[1:])
assert bad*b <= m*(m-1) < mut*b
print(bad, mut, m*(m-1))
~~~
