# Iterated ternary descent at the BBP radius and the finite-clock correction

**Status.** Paper derivations for the literal zero-seeded rational eight-lane computation. The bounded probe supplies independent finite arithmetic checks. The quantities here concern selected denominator sectors, including their real lifts. A distribution estimate for their sum modulo one is open.

## The endpoint calculation

Use the vectors in [SL-02/03](../interferentia_sparse_lane_gamma/THEOREMS.md), with tap indices starting from 1:

```
P = (4,0,0,-2,-1,-1,0,0)
Q = (0,4,2,2,0,0,-1/2,0)
A = P+Q,  Y = P-Q
```

Write `j(m)=1+((m-1) mod 8)`, `rho=1/sqrt(2)` and `v_W(m)=2^(j(m)/2) W_j(m)`. Write `F_W(z)=sum_{m>=1} v_W(m) z^m/m` for the order-one field in SL-03 and `D_q` for the filter retaining positive addresses divisible by q. Denote the endpoint of this filtered series at rho by `C_q(W)`. In particular `C_1(P)=C_1(Q)=pi`. For `q=3^e`, including e=0, define

```
epsilon=(-1)^e,   d=2^((q-1)/2),   t=epsilon/d.
```

**D1. Exact endpoint at every level.** One gets

```
C_q(A) = (8/q) atan(1/(2d-epsilon)),
C_q(Y) = (4/q) log((2d²-1)/(2d²-2 epsilon d+1)).
```

The original and complementary sectors are respectively the half-sum and half-difference. The exact valuation-e contribution is `C_q(W)-C_(3q)(W)`. Successive reindexings of the residual address give this tower. Applying the divisibility filter D_3 twice without reindexing simply gives D_3.

*Derivation.* For -1/2 <= u <= 1, termwise integration gives `F_W(rho u)=16 int_0^u W(x)/(16-x^8) dx`, where `W(x)=sum_j W_j x^(j-1)`. [PF-01](../interferentia_path_first/PATHS.md) yields the following primitives, both anchored at u=0:

```
F_A(rho u)=8 atan(u/(2-u)),
F_Y(rho u)=4 log((2-u²)/(u²-2u+2)).
```

The angle uses the continuous real branch. For odd e, SL-03 changes the argument to `-rho^q` and the P chart to minus Q. For even e it changes the argument to `rho^q` and keeps P. Thus A has multiplier epsilon and Y has multiplier +1, each divided by q. Substituting `u=t` gives the two results. This also proves that `C_q(A)>0` for every e. For e>0 the sign of `C_q(Y)` is epsilon, as the numerator minus the denominator inside the logarithm equals `2(epsilon d-1)`.

**What is canceled.** The full radial null has `C_1(Y)=0`. Its 3-divisible part equals `(4/3) log(7/13)`, and its 3-free part equals `(4/3) log(13/7)`. The 9-divisible part is `(4/9) log(511/481)`. In particular, imposing the original period equality again at the transformed radius gives the wrong answer. The two 3-divisible charts have the same term `(4/3) atan(1/5)` and opposite terms `(2/3) log(7/13)`. Subsequent inside/outside cancellations are precisely the adjacent differences above, with the surviving endpoint at the retained depth.

## The first surviving power of the original chart alternates

**D2. Alternating orders, signs, and actual finite onset.** Along even e tending to infinity,

```
C_q(P) =  (4 sqrt(2)/q) rho^q + O(rho^(4q)/q),
C_q(Q) =  (4/q) rho^(2q)      + O(rho^(3q)/q).
```

Along odd e tending to infinity,

```
C_q(P) = -(4/q) rho^(2q)       + O(rho^(3q)/q),
C_q(Q) =  (4 sqrt(2)/q) rho^q  + O(rho^(4q)/q).
```

Indeed the first nonzero Taylor powers in F_P and F_Q at zero have degrees one and two. Absolute convergence on a fixed disk bounds the remainders. For the original P sector on odd e the degree-one parts of the angle and log in D1 cancel. Its surviving factor is `2^(-q)` where the other chart retains `2^(-q/2)`.

This distinction persists at the literal cutoff. Through an arbitrary positive address M, the q-divisible P prefix has sign epsilon as soon as `M>=q` for even e or `M>=2q` for odd e. Before then it vanishes. For even e, after reindexing by q, each P octave up to a positive common factor has coefficients `P_j d^(-j)/(8h+j)`. Its first positive term exceeds the sum of the magnitudes of all later terms since their unweighted magnitudes sum to 4 and their denominators are larger. For odd e one uses the overall negative of Q with argument `-1/d`. Its first active tap is j=2 with positive coefficient 4. Its only negative term after inserting parity is j=3 with magnitude 2. The first term dominates that term, including in a partial octave. This proves strict signs at every active cutoff. Consequently the exact-valuation P prefix also has sign epsilon as soon as the q-divisible prefix is active, since the nested 3q-prefix is zero or has the opposite sign. This is an exact signed decomposition of one computation.

## Chronological lift and the arithmetical boundary term

**D3. Finite-clock transfer, uniform in the odd divisor.** For an arbitrary odd q and N>=1 the exact selected prefix is

```
U_(N;q)^W = 16^(N-1) sum_{m<=8N, q|m} W_j(m) 16^(-floor((m-1)/8))/m.
```

Set `w_l=16^(-ceil(l/8)) W_j(l)`. The lifted error and its first local correction are

```
E_(N;q) = 16^(N-1) C_q(W) - U_(N;q)^W
        = sum_{l>=1, q|(8N+l)} w_l/(8N+l),
B_q(N)  = sum_{l>=1, q|(8N+l)} w_l
        = [sum_{l=1..8q, q|(8N+l)} w_l]/(1-16^(-q)),
|E_(N;q) - B_q(N)/(8N)| <= sum_l l |w_l| /(8N)^2.
```

Reindex the omitted terms by m=8N+l, retaining the phase of the partial octave. The geometric ratio after 8q steps is `16^(-q)`. Subtraction of the reciprocals `1/(8N+l)-1/(8N)` proves the bound, with constant `409/225` for P. All these inequalities also hold for any exact valuation sector by using its indicator throughout. The *sum* of the absolute first-order approximation errors across the disjoint valuation sectors is bounded by the same constant divided by `(8N)^2`.

The rational quantity B_q(N) is q-periodic. Since multiplication by 8 permutes residues mod q, summing B_q(N) over a complete period of N gives `sum_l w_l=(sum_j W_j)/15`. Hence the P boundary has mean zero in every odd divisor sector. The Q mean is `1/(2q)`. For q=3, the P cycle in order N=0,1,2 mod 3 is

```
(-5/91, 11/91, -6/91).
```

The 3-free component of the P boundary cancels that cycle pointwise, because B_1=0. This quantifies the cost of equating the completed 3-divisible path with its finite computation.

Higher orders follow from the finite geometric expansion of `1/(8N+l)`. For integer r>=1 retain powers k=0,...,r-1, replacing B_q with `sum_{l:q|(8N+l)} (-l)^k w_l` at denominator `(8N)^(k+1)`. Each coefficient is rational and q-periodic: split l modulo 8q and sum polynomially weighted geometric series. The remainder is at most `sum_l l^r |w_l|/(8N)^(r+1)`, independent of q. At q=1, P has `sum_l w_l=0`, `sum_l l w_l=-1`, hence `16^(N-1) pi-U_N^P=(8N)^(-2)+O(N^(-3))`. The first order which survives in the full chart follows from the signed source moments.

For fixed lag h>=0 the circular displacement between the filtered return and the difference of the two B-corrected endpoint lifts at N+h and N is at most `2(409/225)/(8N)^2` for P, uniformly in q. An endpoint value alone therefore misses a periodic O(1/N) term at each individual clock. These formulas transport the actual zero-seeded valuation sectors to explicit angle/log orbits. Estimating how often their *joint sum* returns to a shrinking arc across chronological shells still requires arithmetic information. In particular all endpoints and all the drift corrections come from the same two charts.

**Controls.** `python descent_probe.py` encloses D1 using separate rational Taylor bounds and a direct rational BBP tail, tests D2 against finite address cuts, and compares the D3 rational boundary against tail intervals and clock permutations. Mutations cover a missing twist, chartwise equality after descent and an erased clock phase.

The [period-rank theorem](RANK.md) determines which angle and logarithm periods can be eliminated by algebraic linear combinations across levels.

## Frequency content of the selected boundary correction

**D4. The DC cancellation, the surviving modes and the ternary clock.** Fix the physical W=P and any odd q. Let `omega=exp(2 pi i/q)`. Inserting the finite Fourier expansion of the divisibility indicator into B_q gives

```
B_q(N) = (1/q) sum_(k=0)^(q-1) omega^(8kN) g(omega^k),
g(x)   = sum_(l>=1) w_l x^l = x P(x)/(16-x^8).
```

The zero-frequency term vanishes. Every other Fourier coefficient is nonzero, since `P(x)=(1-x)(x²+2)(x²+2x+2)` has no unit-circle root besides 1. Multiplication by 8 permutes the q frequencies. In particular the cycle has least period q and its cyclic shifts span the full (q-1)-dimensional space of zero-mean functions on the clock residues. The span statement follows by diagonalizing cyclic shifts in the Fourier basis; it holds over the rationals as all entries of the shift matrix are rational.

Through nested moduli q=3^e, let `M_q(N)=q B_q(N)`. Give each clock residue modulo q equal mass. Averaging `M_(3q)` over the three clock residues N,N+q,N+2q gives exactly `M_q(N)`: the three divisibility indicators partition the addresses satisfying q|(8N+l). Thus these scaled, deterministic clock functions form a martingale on the refining residue partitions. This average is also an exact average over a complete physical clock period.

Its squared size is source-specific. With `mean_q` denoting the uniform average modulo q,

```
mean_q M_q² / q = sum_(l,m>=1, l=m mod q) w_l w_m,
|mean_q M_q² / q - 22/255| <= 32 rho^q/(1-rho^q).
```

Every congruent pair contributes once after clock averaging. The diagonal mass is `sum_l w_l²=(4²+2²+1²+1²)/(16²-1)=22/255`. For the off-diagonal use `|w_l|<=4 rho^l` and sum over m=l+hq, h>=1, counting both orientations; `rho²/(1-rho²)=1`. This proves the stated estimate even if the signed cross terms cancel. Consequently the mean square of B_q decreases like `(22/255)/q` along the ternary tower, although at any fixed modulus it carries every nonconstant clock frequency. This statement concerns the explicit first boundary correction in D3. The Fourier coefficients of the moving numerator of the full selected phase pose a different question.

## How the degree-five reflection actually interacts with divisibility

**D5. A finite identity linking the two operations.** The geometric calculation and the address filter meet on the normalized tap array itself. In the notation of [RECIPROCITY.md](RECIPROCITY.md), $v_P(m)=\sqrt2\,[x^{j(m)-1}]p(x)$, and likewise for $Q$. The sign and extra degree shift in $q(x)=-x^6p(1/x)$ mean

$$v_Q(m)=-v_P(-m).$$

Use periodic extension of both coefficient arrays, including their common zero at residue 0. Combining this identity with SL-02 gives $v_P(3m)=(-1)^m v_P(-m)$. The same law holds for $Q$. On these two arrays tripling is therefore a reflection of the *address* with a parity sign. In particular the first step $1\to4$ belongs to the compressed successor, while this involutive action describes multiplication of a denominator. This identifies precisely the sense in which the two charts contain reversed ternary dynamics.

There is a clock offset when one applies the mirror to a literal finite prefix. Set $L=8N$ and reflect the active address $m$ to $r=L-m$. The endpoint $m=L$ has zero tap. The condition $q\mid m$ becomes $r\equiv L\pmod q$, giving the exact rational sum

$$U_{N;q}^P=-\frac1{16}\!\sum_{\substack{1\le r<L\\r\equiv L\ (\mathrm{mod}\ q)}}
 \frac{16^{\lfloor(r-1)/8\rfloor}\,2^{j(r)} Q_{j(r)}}{L-r}.$$

Indeed $16^{N-1}\rho^{L-r}=\rho^{-r}/16$ and $\rho^{-r}v_Q(r)=16^{\lfloor(r-1)/8\rfloor}2^{j(r)}Q_{j(r)}$. The same identity exchanges $P,Q$. For odd $1<q<L$, the unshifted and mirrored address filters coincide precisely at $q\mid N$ and are disjoint otherwise. This assertion concerns the full address masks. Individual masks can still select only zero taps in short prefixes. For $q=3$ exactly one of the three clock residues permits dividing and reversing without translating the mask. That translation is measured by the chronological correction in D3, D4. Numerator order three in the even Mellin transform and arithmetic tripling on addresses are separately proved operations.
