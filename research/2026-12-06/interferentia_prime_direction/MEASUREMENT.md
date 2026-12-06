# Prime size, chronological work and measured information

The literal BBP partial state is `U_n`. Set `k=floor(log_p(8n))` and let `D=k-v_p(den(U_n))`. The largest available denominator address has depth `k`. At a fixed prime this can exceed its depth in the reduced state. The first clock offering an address divisible by 37 is 5, and the first offering one divisible by 73 is 10. Their first one-power losses occur at clocks 116 and 274 respectively. Reaching a max-depth loss follows a different ordering.

| Prime of radix-16 order nine | Sharp maximal loss | First clock attaining that prime's maximum | Leading unit of the original state at that clock |
|---:|---:|---:|---:|
| 19 | 0 for even k, 3 for odd k | 1,677 (loss 3) | 1 |
| 37 | 60 | approximately 3.9773391725 × 10^94 | 25 |
| 73 | 1 | 274 | 47 |
| 109 | 3 | 16,070,034 | 8 |

For the first date of a **specified** cancellation the number of arithmetic transitions is meaningful. The exact time for 37 is in the machine receipt. The prime 109 exceeds 73, shares its radix order and admits a larger denominator loss. At 19 a change of exponent parity alone changes the answer. In particular the prime address and chronological direction together do not account for the observed depth sequence.

## Finite classification of the complete nine-clock prime family

An exact-order-nine prime divides `Phi_9(16)=16^6+16^3+1=3·19·37·73·109`. Direct modular exponentiation removes 3 and retains the other four. Use the original tap and octave weights `c(a)=W_j 16^(-floor((a-1)/8))`, `W=(4,0,0,-2,-1,-1,0,0)`, `j=1+((a-1) mod 8)`. Then `16^(1-n)U_n=sum_(a<=8n)c(a)/a`.

Here is a common reduction also covering the parity swap at 19. Every odd p satisfies `p²=1 mod 8` and therefore

```
c(p²a) = B^a c(a),      B=2^(-(p²-1)/2).
```

For these primes `B=1 mod p` by Fermat's theorem. If `v>=M-1`, successive increments of two in v leave `c(p^v u)` unchanged modulo `p^M`, by the binomial theorem applied to `B^(p^v u)`. This two-step transport preserves both exponent phases. For 37, 73 and 109 the phases coincide. Indeed when p=1 mod 8 a single step gives base `2^(-(p-1)/2)` and when p=5 mod 8 it gives base `-2^(-(p-1)/2)`, in each case raised to a and multiplying `c(a)`. Check the latter on the eight taps and extend by an octave. Each of these bases equals one in its field, either directly or by the supplementary law for the Legendre symbol of 2. In particular the companion 109 has base `-2^-54`.

Let `y=8n/p^k`, `1<=y<p`, `m=floor(p^(L-1)y)`. For `k>=L-1` fix its parity `s=k mod 2`. In layer `h=0,...,L-1` set `M=L-h` and `e=(s-L+1) mod 2`. Precisely the following sum gives `p^k 16^(1-n) U_n` modulo `p^L`.

```
sum_h p^h sum_(1<=u<=floor(m/p^(M-1)), p does not divide u)
                         c(p^(M-1+e) u) / u .
```

To derive it write each retained address as `a=p^(k-h)u`. Its numerator is needed to precision `M`. The smaller exponent `M-1+e` has the same parity as `k-h` and suffices by two-step transport. A zero cell m at this precision has candidates `pm,...,pm+p-1` at the next precision. Each child must be computed with the **same k parity**; e alternates.

The fresh enumeration gives all unresolved m at each successive depth below. A dash means the set is empty.

| p | k parity | L=1 | L=2 | L=3 | L=4 |
|---:|---|---|---|---|---|
| 19 | even | — | | | |
| 19 | odd | 1,4,5,6,15,16,17 | 37,316 | 706 | — |
| 73 | either | 30,31,32 | — | | |
| 109 | either | 97,98,99 | 10820 | 1179452 | — |

The [certificate for 37](../interferentia_nine_clock/UNITS.md) gives the counts 1,2,0 at its last three depths. The [probe](measurement_probe.py) independently sums the shallow controls by direct periodic columns. It uses the period `72 p^M` in u. This is a common multiple of the denominator-unit period and a numerator period, because increasing u by this value changes the octave factor by `16^(-9p^(v+M))=1 mod p^M` when `ord_p(16)=9`. The program sums one period and a partial prefix using modular inverses. For each first maximum at 19, 73 and 109 it additionally sums the actual physical endpoint and its predecessor after splitting the original source by address valuation. The inherited 37 calculation uses two polynomial prefix algorithms.

For a sharp loss d, clocks below the scale `k=d` cannot attain it. At `k=d`, the earliest clock in a surviving level-d parent m is `ceil(pm/8)`; all four certificates show this clock lies in the smallest parent and has loss d. In particular loss at 19 may include inactive denominator addresses, exactly as the original definition of available depth specifies.

## Reproducible costs and entropy

Take the high-scale loss D read from a stabilized mantissa tree. The two stopping problems differ. An observer given successive leading base-p digits of y and the finite tree can output D at depth 60 for p=37 and depth 1 for p=73, in the worst case. These bounds are attained. At 37 the single surviving depth-59 parent has two children with loss 60 and 35 with loss 59. At 73 the first digit alone determines whether D is 0 or 1. To read the genuine normalized leading unit, the corresponding worst-case digit costs are 61 and 2. Inside a deepest surviving parent the final digits differ on adjacent children wherever the tap is active, since the increment there is `c(pm+j)/(pm+j) mod p`. Hence the last digit matters for that observable. This model charges for mantissa digits after precomputation, with known prime and scale.

Under uniform y on `[1,p)`, let `N_L` count zero cells at precision L. The exact tail and the stopping time for the first nonzero unit digit are

```
P(D>=L) = N_L / ((p-1)p^(L-1)),      E[D+1] = 1 + sum_(L>=1) P(D>=L).
```

Taking successive differences gives all probabilities `P(D=d)` and their Shannon entropy `-sum_d P(D=d)log_2 P(D=d)`. Displayed decimals for these exact expressions are approximations.

| Prime | Mean digits until first nonzero | Entropy of reported loss D (bits) |
|---:|---:|---:|
| 37 | 1.0863994482 | 0.4329111419 |
| 73 | 1.0416666667 | 0.2498822928 |

Under the project's chronological logarithmic sampling, which weights integer n by `1/n`, the maximum-loss frequency is instead exactly the sum over deepest parents m of `log(1+1/m)/log p`. This follows from the [mantissa law](../interferentia_nine_clock/LOGCLOCK.md), including on each progression mod 9. The value at 37 is about `6.44067655e-95`. At 73 the three adjacent parents give `log(33/30)/log 73 = 0.02221444605...`. A large worst-case depth and a small probability of encountering it coexist. These entropies describe a chosen random observation of a deterministic recurrence. The computational cost of forming n, precomputing the tree or enumerating a literal rational orbit, as well as physical heat production, each requires a separate cost model.

## A continuous observable with an exact negative-even reflection

There is a scale-dependent continuum quantity determined by the finite 73-tree. For positive real x let `f(x)=1` when `30<=x/73^floor(log_73 x)<33` and zero otherwise. This is the indicator extending the exact loss cells across their full address intervals. At every physical clock `n>=10`, `f(8n)=D_73(n)`. Its artificial extension to the scale k=0 differs at n=4, where the reduced denominator cannot lose a power. The continuation of this particular step function is therefore a testable choice of what to measure between arithmetic points.

Write `h=30·33/73=990/73`. For Re s>0, integrate over the intervals `[30·73^j,33·73^j)`, j>=0:

$$
M(s)=\int_1^\infty f(x)x^{-s-1}\,dx
=\frac{30^{-s}-33^{-s}}{s(1-73^{-s})}.
$$

The right side extends meromorphically to the plane. It gives the exact orientation and scale in the negative-to-positive relation

$$
M(-s)=-h^s M(s),\qquad
s h^{s/2}M(s)=\frac{\sinh(\tfrac{s}{2}\log(33/30))}
                         {\sinh(\tfrac{s}{2}\log 73)} .
$$

The completed expression is even. In the log coordinate, `x -> 990/x` interchanges the two boundaries of every periodically repeated pulse (up to the half-open boundary convention). The residue of M at zero is exactly the earlier frequency `log(33/30)/log 73`. For integers m>=1 the continued sample at `-2m` equals `-(990/73)^(2m)M(2m)`; for example, `M(-2)=-21/1184`. Multiplying out the known kernel gives the actual integer `30^(2m)-33^(2m)`. The direction and rescaling thus follow from the two observed boundaries. Positive endpoints permit the same reflection at half-integer arguments. In this Mellin convention the reflection axis is Re s=0. The explicit numerator and denominator place their nonzero zeros on that line; they cannot coincide since no nonzero integer powers of `11/10` and 73 agree. The original BBP radial field, this continuous interval observable and the discrete clock series have distinct definitions. The [discrete calculation](CLOCK_MELLIN.md) keeps the integer cutoff phases.
