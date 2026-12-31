# PRINCIPIA RIGIDITATIS ADELICAE (RA)
## Fixed-origin primitive transport, conductor spacing and compulsory adelic innovation

**2026-12-31 — Disclosed within the domains below; not a proof of Collatz.**
Continuation of PRINCIPIA CONSERVATIONIS SPECTRALIS (CS), PR #1216. All
clocks are on one actual odd-source accelerated Collatz trajectory; no freely
chosen word, reset source, fresh oracle, independent prime activation or
probabilistic parity hypothesis. The object is a prime-to-six cofactor of an
actual source-identifying Hurwitz pulse, not a new physical field.

### 1. Native source and signed transport

Let $x_0$ be fixed positive odd, $2^{a_i}x_{i+1}=3x_i+1$,
$a_i=v_2(3x_i+1)\ge1$, and $K_i=\sum_{t<i}a_t$. In CS the
degree-two Hurwitz pulse is $j_i=2^{2K_i}(6x_i+1)/3^{2i+2}$.
Its two paid clock valuations identify $i,K_i$; stripping them gives

```math
m_i=6x_i+1,\quad (m_i,6)=1,\quad x_i=(m_i-1)/6.
```

Thus this primitive coefficient is native, not an appended separability
coordinate. The full CS J*0, Gamma, Ping-Pong and Riemann-Zappa records remain.
At the next step the *affine* offset is essential:

```math
2^{a_i}m_{i+1}=3m_i+2^{a_i}+3.
```

Define the positive rational correction and primitive ratio

```math
R_i=\frac{2^{a_i}m_{i+1}}{3m_i}=1+\frac{2^{a_i}+3}{3m_i},
\quad Q_i=\frac{m_{i+1}}{m_i},\quad g_i=\gcd(m_i,m_{i+1}).
```

Its valuations at 2 and 3 are exactly $a_i,-1$; at every $p\ge5$
the signed coordinate is $d_{p,i}=v_p(m_{i+1})-v_p(m_i)$. All omitted
coordinates are zero for this finite rational. The rational product formula
gives a real/finite-place balance, not a positive conserved variation:

```math
\log R_i=a_i\log2-\log3+\sum_{p\ge5}d_{p,i}\log p.
```

The signed vector telescopes, $\prod Q_i=m_N/m_0$. The *variation*
is separately
```math
h_i=\frac{m_im_{i+1}}{g_i^2},
\qquad \log h_i=\sum_{p\ge5}|d_{p,i}|\log p.
```
Exact prime factorization is optional audit instrumentation; the gcd
formula is sufficient. Signs, multiplicities, cancellations and the real
component are not replaced by one scalar. A finite word is a morphism of the
chronological path category; concatenation composes directed transport.
The signed valuation functor takes values in the direct sum of integer
prime coordinates, addition is composition, and variation is only a
path functional (cancellation means not a signed functor). Any abelian
group-valued transport of primitive rational ratios factors uniquely
through their prime valuations by the free abelian group property.
This is ordinary arithmetic, not a claim of quantum radiation.

### 2. J*0 and Gamma primitive displacement (RA-02)

For a window from $i$ to $j=i+\ell$, reset the **local clock**, not
the source. Put $A_t=K_{i+t}-K_i, A=A_\ell$ and
$C=\sum_{t=0}^{\ell-1}3^{\ell-1-t}2^{A_t}$. Iterating the actual
step gives $2^Ax_j=3^\ell x_i+C$, hence the primitive displacement

```math
2^Am_j=3^\ell m_i+B_w,\qquad B_w=6C+2^A-3^\ell.
```

Equivalently the source-dependent lawful letters drive J*0 convolution
$z^{A_t}(z^{a_{i+t}}+3)$ evaluated at 2. The native Gamma rate-3 recurrence
is $B_{t+1}=3B_t+2^{A_t}(2^{a_{i+t}}+3)$, initially zero. This stores the
unreduced convolution journal and invertible Gamma impulse lane; no
carry is discarded. For lawful composable words $u,v$,

```math
B_{uv}=3^{|v|}B_u+2^{A_u}B_v.
```

An affine map on the lifted coefficient acts by
$m\mapsto(3^\ell m+B_w)/2^A$. For this path category the affine transport
preserves identities and composition; it is not a guarantee of inverse
Collatz reachability for arbitrary word/source combinations.

The offset is positive for nonempty windows and coprime to 6
(by the identity and both primitive endpoints). Use $A_t\le A-(\ell-t)$
to obtain (C\le2^A[(3/2)^\ell-1]), so

```math
0<B_w\le 6\,2^A(3/2)^\ell\le6\,3^A .
```

The second inequality uses $A\ge\ell$. As 2 and 3 are units modulo
either primitive endpoint,

```math
\boxed{\gcd(m_i,m_j)=\gcd(m_i,B_w).}
```

This is the exact common-prime conductor certificate. A divisor (q>1)
coprime to 6 of both endpoints must divide the paid Gamma offset. No
identification is made between distinct sources with identical offsets.

### 3. Riemann-Zappa shell shift and local price (RA-03)

For odd positive sources $x\ne y$, put $u=v_2(x-y),v=v_3(x-y)$.
Their primitive coefficients differ by (6(x-y)), so both local ranks
shift by precisely one. At each finite binary aperture $d\ge1$, use
the inherited first split and signed shell convention, including the
censored equality sentinel. The coefficient at aperture (d+1) has
first split exactly one later and
$Z_{k+1}(6x+1,6y+1)=2Z_k(x,y)$ for $1\le k\le d$.
Equality stays equality; a censored aperture does not certify merger.

Dividing by (g=\gcd(6x+1,6y+1)) does not change the two local ranks.
The two positive coprime reduced integers differ by a nonzero multiple
of $2^{u+1}3^{v+1}$. Both their maximum and product satisfy

```math
\max((6x+1)/g,(6y+1)/g),\quad
(6x+1)(6y+1)/g^2\ \ge\ 1+2^{u+1}3^{v+1}.
```

On the **actual** lag-one nonmerging mismatch in Ping-Pong, CS gives
recharge $r_i=v_2(x_{i+1}-x_{i+2})$; retain
$v_i'=v_3(x_{i+1}-x_{i+2})$. Consequently the following primitive edge
has $h_{i+1}\ge1+2^{r_i+1}3^{v_i'+1}$. Write $S_N$ for those
switches inside the paid edge domain of the native tape,
$s=|S_N|,A_N=\sum_{S_N}r_i,V_N=\sum_{S_N}v_i'$.
The map $i\mapsto i+1$ is injective (no duplicated edge payment):

```math
H_N=\prod_{i<N}h_i\ge
\prod_{i\in S_N}(1+2^{r_i+1}3^{v_i'+1})
\ge2^{A_N+s}3^{V_N+s}.
```

Recharge demands primitive variation, not necessarily newly created
primes at each switch. An upper bound on $H_N$ cannot be assumed.

### 4. Fixed-source conductor spacing (RA-04)

The authentic integer recurrence implies
$2^{K_N}x_N=x_0\prod_{i<N}(3+1/x_i)\le4^Nx_0$, so
$K_N\le2N+\log_2x_0$; this includes cycling paths.
For integer (q>1) with ((q,6)=1), define
$s(q)=\min\{s\in\mathbb N_{>0}:6\,3^s\ge q\}$.
Any two occurrences of $q\mid m_i$ require
$K_j-K_i\ge s(q)$, by RA-02. Therefore

```math
\#\{0\le i\le N:q\mid m_i\}\le
1+\left\lfloor\frac{K_N}{s(q)}\right\rfloor .
```

For each fixed prime $p\ge5$ this bounds recurrence of $p^e$;
its asymptotic upper density is at most $2/s(p^e)\to0$.
This is an upper bound on recurrence *frequency*, not on the total
number of new prime-power occurrences. It neither assumes nor
contradicts the root loop (whose coefficient is 7).

### 5. Finite deck rigidity and compulsory innovation (RA-05/06)

Let $S$ be a nonempty fixed finite set of $r$ primitive primes and
$m_{i,S}=\prod_{p\in S}p^{v_p(m_i)}$. Mark all clocks with
$m_{i,S}\ge2^b$. Assign each mark to one dominant prime (ties
deterministically); its power is at least $2^{b/r}$.
Any two marks assigned to the same prime share the smaller power,
hence their binary-clock gap is at least
$s_r(b)=\min\{s\ge1:(6\,3^s)^r\ge2^b\}$.
The finite certificate is

```math
\#\{i\le N:m_{i,S}\ge2^b\}\le
r\left(1+\left\lfloor K_N/s_r(b)\right\rfloor\right).
```

An infinite nonrepeating positive-integer orbit satisfies $m_i\to\infty$
(finitely many integers below any bound). For arbitrary fixed $M\ge1$,
at indices where $m_i/m_{i,S}\le M$, beyond a finite index the S-part
must exceed any fixed $2^b$. Taking limsup in N gives upper density
at most $2r/s_r(b)$, then sending b to infinity gives zero:

```math
\boxed{\forall S\text{ finite},\ \forall M\ge1:\quad
\lim_{N\to\infty}\frac{\#\{i\le N:m_i/m_{i,S}\le M\}}{N+1}=0.}
```

The empty deck follows directly from escape to infinity. This is
density-one escape of the outside-S part from every *fixed* threshold,
not monotonic escape or a growth rate. In particular every infinite
injective orbit must encounter infinitely many primitive primes.
By determinism a repeated state implies eventual periodicity; hence
a fixed source whose entire orbit uses a finite prime deck is
eventually periodic. No claim that its period is the root.

**Quantitative factorization-free refinement.** For a prefix of
$n=N+1$ distinct odd states, choose $b=\lfloor\log_2 n\rfloor$;
there are at least $h=n-\lfloor(2^b-1)/6\rfloor\ge5n/6$
coefficients at least $2^b$. If $r$ is the total number of distinct
primitive primes in that prefix, applying the deck result to that
actual (not necessarily known) finite set yields
$h\le r(1+K_N/s_r(b))$. For $r\le b/6$, the defining inequality
and $6\,3^s<2^{3+2s}$ give $s_r(b)>b/(4r)$. For $r\le h/2$
as well, $h/2\le rK_N/s_r(b)<4r^2K_N/b$;
thus $r^2>bh/(8K_N)$ (nonempty long prefixes). In either excluded
case r already exceeds (b/6) or (h/2). With the fixed-source clock
bound this gives $r=\Omega(\sqrt{\log N})$ on hypothetical
arbitrarily long distinct prefixes of one source. The exact
threshold census in code certifies an integer support floor without
factoring any coefficient; the asymptotic bound is not a primality
test or proof of an infinite orbit.

### 6. Compulsory variation versus net real correction (RA-07)

By RA-02 on a single step $g_i=\gcd(m_i,2^{a_i}+3)\le(5/2)2^{a_i}$. If the N+1 states are distinct, each of the pre- and
post-edge lists contains N distinct odd positive integers. Sorted
list entry k has $m\ge12k-5\ge7k$. Thus

```math
H_N\ge\frac{7^{2N}(N!)^2}{(5/2)^{2N}2^{2K_N}}
\ge\boxed{\frac{(49/100)^N(N!)^2}{x_0^2}}.
```

The absolute prime-to-six log turnover must be
at least $2\log N!+N\log(49/100)-2\log x_0$, i.e.
$\Omega(N\log N)$ along hypothetical unbounded distinct prefixes.
In contrast, the signed correction telescopes. Write
$X_N=2^{K_N}x_N/3^N$ as in CS:

```math
\prod_{i<N}R_i=\frac{(6+1/x_N)X_N}{m_0}\le7X_N/m_0 .
```

On the CS distinct nonroot preturn domain its *same fixed source*
occupation bound gives $X_N^9\le[(10/9)(x_0+1/3)]^9\max(1,N-1)$
(for N in that bound's domain, see parent). Therefore
$\log\prod R_i=O_{x_0}(\log N)$ while primitive absolute log
variation must grow superlinearly. The distinction between net and
variation is essential: the two places' signed contributions can
cancel prime variation. At the root, $m_i=7,h_i=1,R_i=4/3$;
the inherited vacuum subtraction is required for excitation
observables. The bound on distinct prefixes never includes repeated
root edges.

### 7. Steelman, crucible, verdict and next aperture

* **Steelman:** the N-encoded payload does not purchase independent
  prime information, yet an actual pulse must acquire the local
  ranks and offset supplied by its lawful trajectory. The cofactor
  spectral coordinate gives a third, full primitive carrier.
* **Crucible:** root recurrence; equal and censored shell controls;
  mutation of an actual word rejected; shared conductor with
  increasing required gap; inherited hostile source family with
  arbitrarily large recharge while normalized real pulse heat
  tends to zero. For each selected R store full paid native tape,
  exact shell price and primitive displacement, without factoring
  giant coefficients. This family varies x0 and cannot refute a
  source-dependent asymptotic estimate. Conversely x0=3 already
  encounters primitive cofactors 19,31,7, refuting conservation of
  the initial prime alphabet. Finiteness of initial encoding does
  not impose a finite prime deck.
* **Verdict:** disclosed necessary recharge price, native
  conductor spacing, density-one compulsory primitive escape
  and factorial turnover on nonrepeating prefixes. The primitivity
  channel is not a reservoir with a proved finite capacity. In
  particular $A_N\le\log_2 H_N$ with a **lower** bound on H_N
  does not establish sublinear recharge. No implication to RO-R,
  OT-08, Collatz convergence, or absence of nonroot cycles is
  licensed. 
* **Next, PRINCIPIA EXHAUSTIONIS PRIMITIVAE:** seek a source-sensitive
  bound on primitive innovation or a forced descent relation
  using the signed Gamma resultant and source-identifying pulses.
  A proof of a finite fixed-source prime deck, or an upper bound
  `log H_N=o(N log N)` on distinct prefixes, would exclude
  infinite injective trajectories. A separate exclusion of
  nonroot periodic orbits would still be required. Any proposed
  upper bound must survive the hostile family and retain primitive
  signed variation, not assume that the product formula bounds
  absolute variation.

The implementation, claims, pinned provenance, deterministic replay
and compressed full carry accompany this packet.
