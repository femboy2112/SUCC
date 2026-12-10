# What the complete post-onset denominator record can miss

**Verdict.** A stronger comparison family than the single terminal lock is possible. Even observing every exact reduced denominator from the activation cutoff through the leader clock, both limiting marginal laws, and the absence of large temporal Fourier coefficients in either echo leaves room for a persistent signed interaction. The forcing is authentic. The alternatives have a changed, shell-dependent initial condition. This refutes an inference from the listed observations, with no verdict on cancellation at the literal zero seed.

All proofs below are local mathematical deductions. Use [CM-05–07](../principia_communionis/ECHO.md), [CM-09](../principia_communionis/COALITION.md), [NU-09](../principia_nucleationis/SELECTION.md), and the quantified large-prime survival in [PF-05](../../2026-11-04/frobenius_prime_saturation/PROOFS.md) as in SUCC at `8ff7af64`. All logarithms are natural.

## O1. Full word capacity with every later denominator fixed

Use $b=16$, $N=2B+1$, $R_0=0$ and

$$
R_n=bR_{n-1}+g(n),\qquad
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}-\frac{15}{8n-3}-\frac{15}{8n-2}.
$$

Write $q_n=\operatorname{den}(R_n)$ in lowest terms, $D_n$ for the lcm of the reduced forcing denominators through $n$, and $q_N=QE$ with $Q$ the full 3,5 part. For fixed $0<\lambda\le1$ put $j_0=\lfloor\lambda B\rfloor$ and $E_0=\gcd(E,D_{j_0})$. Impose the CM-09 tests on $s=k/E_0$, $0\le k<E_0$, namely $G2^r\mid k$ with $G\mid E_0$ odd and $r\ge0$. Assume

$$
\liminf_{B\to\infty}\frac{\log(E_0/G)-r\log 2}{B}>2\log b.
$$

By NU-09, $\log E_0=(6\lambda+o(1))B$. For **every** sufficiently large $B$ and every $B$-digit word $w$ there are exponentially many $0<s<b^{-B}$ as above such that

* $R_n(s)=R_n+b^n s$ has denominator **exactly** $q_n$ for every $j_0\le n\le N$.
* The forcing, elapsed binary register, 3 and 5 fractional charges, and all the specified CM-09 tests agree. The activated grid condition holds from $j_0$ onward.
* $\lfloor b^N(\beta+s)\rfloor\bmod b^B=w$ where $\beta=15\pi/16$.

**Proof.** Fix a small constant $\delta>0$. Take $M$ the product of primes $p>\delta B$ dividing $E_0/G$. These occur to depth one for large $B$ since $p^2>8N$. The cost of discarding smaller primes is at most $(\delta+o(1))B$ in log by the prime number theorem, plus $O(\sqrt B\log B)$ for repeated powers since all maximal powers are at most $8N$. Choose $\delta$ small enough that $\log(M/2^r)>(2\log b+c)B$ for some $c>0$. Use $s=2^r j/M$, hence $k=2^r j E_0/M$.

At each $p\mid M$ the source has activated by $j_0$. The quantified PF-05 applied with $\epsilon=\delta/3$ gives $v_p(R_n)=-1$ simultaneously throughout $[j_0,N]$ once $B$ is large. Indeed $n\ge j_0\to\infty$, $p>\epsilon n$ and the factor 15 is a unit. The normalized local charge

$$
a_{p,n}=p b^{-n}R_n\pmod p
$$

is nonzero. It changes only when $p$ divides a lane denominator. There are at most $\lfloor8N/p\rfloor$ such clock events because all the lane addresses are distinct positive integers below $8N$. Therefore the complete list of forbidden residues

$$
j\equiv-2^{-r}(M/p)a_{p,n}\pmod p,\qquad j_0\le n\le N
$$

has size $f_p\le 1+8N/p=O_\delta(1)$. Avoiding them keeps the denominator at $p$ exactly $p$ throughout. At primes outside $M$ the shift is integral locally so no other denominator changes. The remaining registers follow from $M\mid E_0$, coprimality with $2Q$ and $G2^r\mid k$.

For a half-open interval $I\subset[0,1)$, inclusion-exclusion and CRT count admissible $s$ in $I$ with error

$$
\left|\#-\frac{M|I|}{2^r}\prod_{p\mid M}(1-f_p/p)\right|
\le \prod_{p\mid M}(1+f_p).
$$

Each consistent choice of one forbidden residue at each selected prime costs at most one lattice endpoint error. There are $O_\delta(B/\log B)$ primes, so the right side is $\exp(o(B))$ and the density product is $1-o(1)$. Choose $I$ strictly inside $(0,b^{-B})$ by requiring

$$
w+l b^B+1/4\le R_N+b^N s<w+l b^B+3/4
$$

for a suitable integer $l$. The spacing $b^{-B-1}$ of left endpoints leaves room, and $|I|=1/(2b^N)$. The count grows exponentially, and the unchanged completion tail $b^N\beta-R_N\in(0,1/4)$ certifies the word. This proves O1. In the reverse strict regime with limsup below $2\log b$, even before sieving the zero-prefix grid has at most $E_0/(G2^r b^B)+1$ seeds, exponentially too few for all words. Equality is untreated.

## O2. A continuum of couplings, with two Haar marginals

Choose a full-support digit distribution $p=(p_0,\ldots,p_{15})$ and let $\mu$ be the law of $Y=\sum_{i\ge1}D_i b^{-i}$ for independent digits of this law. These digits only construct comparison words. Put $e(x)=\exp(2\pi i x)$ and $\widehat\mu(h)=\mathbb E e(hY)$. Under O1 there is a sequence of admissible alternative seeds for which the empirical joint law on $t=1,\ldots,B$ satisfies

$$
(P(t),F(t),Z(t))\ \Longrightarrow\ (U,Y-U,Y)
$$

on the circle in each coordinate, with $U$ uniform independent of $Y$. Here $P(t)=[c_Q b^{-t}]_Q/Q$ is the unchanged primary phase of CM-05, and $F,Z=P+F$ are the **recomputed** complementary and total phases for $R_N(s)$. The notation $[\cdot]_Q$ uses the least nonnegative residue. In particular, both marginal tapes tend to Haar even for nonuniform $p$.

For $L_d=b^d-1$, any fixed $0<\kappa<1$ and each fixed nonzero integer $h$, one can simultaneously arrange

$$
\sup_{1\le d\le B^\kappa,\ \theta\in\mathbb R}
\left|\frac1B\sum_t e(h L_d F(t)-\theta t)\right|\longrightarrow0,
$$

$$
\sup_{1\le d\le B^\kappa}
\left|\frac1B\sum_t e(h L_d P(t))e(h L_d F(t))-\widehat\mu(h L_d)\right|\longrightarrow0 .
$$

The primary satisfies the first bound as well by CM-TILT. In the second bound the signed product can be replaced by its CM-06 residual after predictable subtraction. Uniformly for $d\to\infty$ in that aperture its mean tends to $|\widehat\mu(h)|^2$.

**Proof.** Supply O1 with the first $B$ digits of $Y$ as $w$, most significant first. Write $Y_t=\{b^{B-t}Y\}$. From the terminal word, the completed orbit at $N-t$ differs from $Y_t$ by at most $b^{-t}$ in circular distance. CM-05 gives distance at most $2b^{-t}$ between that orbit and $Z(t)$. For $t>d$ multiplication by $L_d$ can instead be handled by the difference of the two endpoints $t-d,t$ on both tapes. Thus replacing $Z$ by $Y_t$ in the echo averages costs $O((d+|h|)/B)$ including the first $d$ positions. The bound is uniform over arbitrary unit weights.

For completeness, weighted averages of $e(h L_d Y_t)$ with deterministic weights of modulus at most one differ from their expectations by $o(1)$ simultaneously over every specified polynomial-size list of tests with $1\le |h|\le B$, $1\le d\le B^\kappa$. This also holds with $L_d$ replaced by 1. Truncate each of the **two** radix tails to $m=\lceil4\log_b B\rceil$ digits before taking the difference. This costs $O(Bb^{-m})$ pointwise and uses only $O(B)$ independent digits. Changing one digit affects at most $2m$ summands, hence each real or imaginary average changes by at most $4m/B$. To see the concentration directly expose the digits one by one. Each centered conditional-expectation increment has absolute value at most $4m/B$. Convexity bounds its conditional exponential moment at argument $u$ by $\cosh(4um/B)\le\exp(8u^2m^2/B^2)$. Multiplication and exponential Markov optimization give a tail at threshold $B^{-1/4}$ bounded by $4\exp(-c'\sqrt B/m^2)$ for an absolute $c'>0$ after adjusting constants for two components. A union bound suffices. This proves existence for each large $B$ with a common choice of digits.

For the joining use weights $e(aP(t))$ and unlagged tests $e(hY_t)$ for $|a|,|h|\le B$, including the trivial zero cases. For fixed $a\ne0$ the average weight tends to zero by the same CM-TILT proof with multiplier $a$ in place of $hL_d$ (the reduced conductor is $\gg_a B^2$). Character uniqueness gives the claimed independent $(P,Z)$ limit and hence the joining. For the two echo assertions take weights $e(-h L_d P(t)-\theta t)$ and 1 respectively. A mesh of $B^3$ equally spaced frequencies costs $O(B^{-2})$ by the elementary Lipschitz bound on the normalized sum. The expectations factor into the average weights times $\widehat\mu(h L_d)$ by stationarity of the digit law. CM-TILT kills the first average weight and CM-PRED kills the predictable part regardless of the choice of complementary word. Finally $\{b^d Y\}$ is independent of the first $d$ digits, so truncating $Y$ there in $e(-hY)$ gives

$$
\widehat\mu(h L_d)=|\widehat\mu(h)|^2+O(|h| b^{-d}).
$$

## O3. Price of the trap and a null control

Take $p=(1-\eta)\operatorname{Unif}+\eta\delta_0$, $0<\eta<1$. At $h=1$ the first-digit characteristic factor is $\eta$. The remaining digits contribute an independent tail supported on $[0,1/b]$, whose characteristic factor has modulus at least $\cos(\pi/b)$ by rotating to the midpoint. The limiting signed residual is therefore at least $\eta^2\cos^2(\pi/b)>0$ on every growing lag sequence in O2. A rectangular band of width $\lfloor B^\kappa\rfloor$ has limiting off-diagonal Green residual $\sum_{h\ne0}|\widehat\mu(h)|^2/(2\pi^2 h^2)$ by summability and vanishing weight on bounded lags. The independent uniform-digit control $\eta=0$ gives zero, while all one-port limits just displayed agree.

In the limiting joining the mutual information per radix digit between $U$ and $Y-U$ equals $\log b-H(p)$. Indeed, for $m$ digits per coordinate, the pair of integer words for $(U,Y-U)$ determines the words for $(U,Y)$ up to one carry bit, and conversely up to one borrow bit. The joint entropy thus differs by at most $\log 2$ from $m(\log b+H(p))$. Both marginals have entropy $m\log b$. Divide by $m$ and pass to the limit. This cost can be arbitrarily small and positive. The order here is the limiting joining first, then growing digit depth. No finite-sample entropy convergence at arbitrary moving depth is used.

**Next discriminator.** For every prime actually changed in the reduced seed denominator, the predecessor just before its first genuine activation has a spurious charge. The post-onset denominator sequence cannot see it. An exact prebirth test there, or the literal initial value itself, rejects that rival. Bounding the signed interaction **after** selecting that boundary remains open. Neither the random construction nor the sequence $s_B\to0$ supplies a single alternative rational orbit with the asserted asymptotics.

## O4. Sharp coefficient for the shifted-column information test

In the comparison class of O1, the coefficient **one** in the leading $c_d^2$ term of [J2](JOINING.md) cannot be uniformly increased, even with $h=1$, the shifted columns $a=0$, and a constant transcript. This statement concerns the coefficient at small bias. It leaves open a stronger estimate using extra features of the literal seed.

**Construction.** Fix a block length $m$ and $0<\eta<1/4$. Generate independent words of length $m$ in base $b$. Within each word sample digits from right to left. If the already generated suffix has radix value $z\in[0,1)$ (zero for the empty suffix), give the next digit $a$ probability

$$
\frac{1+2\eta\cos(2\pi(a+z)/b)}{b}.
$$

The sum is one by character orthogonality. The conditional expectation of $e((a+z)/b)$ is exactly $\eta$, since the first and second harmonics of the uniform polygon vanish. The conditional entropy deficit from $\log b$ is $\eta^2+O(\eta^4)$ uniformly in $z$. Indeed average $(1+x)\log(1+x)$ over the polygon with $x=2\eta\cos(2\pi(a+z)/b)$, using vanishing first and third moments, second moment $2\eta^2$ and the uniform fourth-order remainder for $|x|\le1/2$. By the chain rule the block entropy divided by $m$ is $\log b-\eta^2+O(\eta^4)$.

Let $\nu$ be the radix law seen from a uniformly chosen offset within the first block, continuing through independent full blocks. For $r$ digits left including the current digit, the phase is the internal suffix plus $b^{-r}$ times an independent next-block tail $V$. Consequently

$$
\widehat\nu(1)=\frac{\eta}{m}\sum_{r=1}^m \mathbb E e(b^{-r}V)
=\eta(1+O(1/m)).
$$

The entropy rate of $\nu$ is the block entropy divided by $m$. Conditioning on alignment changes a word entropy by at most $\log m$, and the two partial blocks contribute at most $2m\log b$ for fixed $m$.

**Realization and limit order.** Use O1 with the first $B$ digits of the concatenation. The unlagged joining proof in O2 applies with $Y$ distributed at the limit by $\nu$. In detail, expose whole independent blocks in the concentration argument. A block changes at most $m+\lceil4\log_b B\rceil$ truncated unlagged summands. For fixed $m$ this still gives the stated concentration. At each fixed harmonic the expectation of the output character at position $t$ is periodic in $B-t$ modulo $m$. Its constant Fourier coefficient as a function of that residue is $\widehat\nu(h)$, and CM-TILT for the fixed nonzero primary multiplier kills every term of the finite Fourier expansion when the primary character is nonconstant. Hence $(P,F)$ converges to $(U,Y-U)$ for independent uniform $U$ and $Y\sim\nu$.

For every fixed word length $L$ the joint bin probabilities converge since the marginal laws are continuous. For *all* shifts $d\le B^\kappa$, multiplication of both phases by $b^d$ just reindexes the $t>d$ entries, changing the empirical joint law in TV by at most $d/B$. Thus $c_d\to |\widehat\nu(1)|$ uniformly and, first taking $B\to\infty$ then $L\to\infty$, the information per digit tends uniformly to $\eta^2+O(\eta^4)$ by the carry argument of O3. One may take a single sufficiently slowly growing $L(B)$ within J1 by waiting at each length for convergence of the normalized entropies and marginal TV to within $1/L$, and for $b^L\le B^\lambda$ with any fixed $0<\lambda<\min(\kappa,1/6)$ (here $\lambda$ is the aperture exponent, independent of the O1 cutoff). Taking $m$ large and then $\eta$ small makes the ratio of information per digit to squared correlation arbitrarily close to one. This proves sharpness in this comparison class with no fitted numerical constants.

## O5. Exact small replay of the simultaneous denominator sieve

**Observed, Python 3, integer and rational arithmetic.** Use $j_0=B$ and $r=32$. Choose the finite prime bank by intersecting all the actual denominators and keeping simple large primes. This ensures the nonzero premise locally without relying on PF-05 to supply a finite cutoff. The bank lies in $E_0$ because $q_B$ divides $D_B$ and each chosen prime exceeds 5. Test three words in order, all zero, all hexadecimal F, and hexadecimal 19 repeated. An intentional forbidden residue must destroy a denominator at its designated prime. The last column counts the exact denominator comparisons **per word**. The digit certificates use the O1 completion tail. This small replay tests neither a limiting joining nor a power saving.

| B | Primes | Sum of forbidden set sizes | Bits in M | Clocks per word |
|---:|---:|---:|---:|---:|
| 512 | 406 | 1391 | 4170 | 514 |
| 530 | 419 | 1460 | 4321 | 532 |

Run the following standalone Python block with assertions enabled.

```python
from fractions import Fraction as F
from math import ceil, gcd, isqrt, prod

def check(B):
    N = 2*B+1
    R = [F(0)]
    for n in range(1, N+1):
        R.append(16*R[-1]+sum(F(a, 8*n-i)
                  for i,a in ((7,60),(4,-30),(3,-15),(2,-15))))
    q = [x.denominator for x in R]
    D = gcd(*q[B:])
    P = [p for p in range(isqrt(8*N)+1, 8*B+1)
         if D % p == 0 and all(p%i for i in range(2,isqrt(p)+1))]
    M = prod(P)
    T = 16**B
    S = 16**N
    r = 32
    bad = {}
    for p in P:
        bad[p] = {(-pow(2,-r,p)*(M//p)*R[n].numerator*
                  pow(q[n]//p,-1,p)*pow(16,-n,p)) % p
                  for n in range(B,N+1)}
    # An intentionally forbidden j at one prime must drop its depth.
    p = P[0]
    j0 = next(iter(bad[p]))
    assert any((R[n]+F(16**n*2**r*j0,M)).denominator % p != 0
               for n in range(B,N+1))
    for w in (0, T-1, (T-1)//255*25):
        left = w+F(1,4)-R[N]
        left += (1+ceil(-left/T))*T
        j = ceil(left*M/(S*2**r))
        while any(j%p in bad[p] for p in P):
            j += 1
        s = F(j*2**r,M)
        assert 0 < s < F(1,T) and left <= S*s < left+F(1,2)
        assert all((R[n]+16**n*s).denominator == q[n] for n in range(B,N+1))
    print(B,len(P),sum(map(len,bad.values())),M.bit_length(),N-B+1)

for B in (512, 530):
    check(B)
```
