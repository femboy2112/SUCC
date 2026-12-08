# Logarithmic distribution of the genuine leading units across lost depths

**Status.** Paper and finite-certificate proof for the original zero-seeded P chart. The first readout in [LOGCLOCK.md](LOGCLOCK.md) can vanish when the available denominator depth exceeds the occupied one. U1–U3 prove convergence by successive refinement; U5 certifies finite termination for these primes at precisions 61 and 2, gives sharp denominator-loss bounds at every clock, and yields finite logarithmic sums in every clock class modulo nine.

Let `p=37 or 73`, `X=8n`, `k=floor(log_p X)` (equivalently `p^k<=X<p^(k+1)`), `y=X/p^k in [1,p)`, and

```
c(a)=P_j(a) 16^(-floor((a-1)/8)),
S_p(n)=p^k 16^(1-n) U_n in the p-local rationals,
V_p(n)=16^(1-n) lead_p(U_n) in the nonzero residues mod p.
```

The rational `16^(1-n) U_n=sum_(a<=X) c(a)/a`. If the residue of S_p modulo p^L is nonzero, divide it by its exact power of p, then reduce modulo p. The result is the genuine V_p, even when S_p vanishes modulo p. This division only uses a known finite residue: if its valuation is j<L, changing representatives by p^L preserves the quotient modulo p. Positivity of each original P octave ensures U_n is nonzero.

## U1. Finite mantissa cells determine every fixed precision

Write `b_37=-2^(-18)`, `b_73=2^(-36)`. Then the rational identity `c(pa)=b_p^a c(a)` holds for all positive a. One proof checks a=1,...,8 with the four original taps and extends by a+8 using `b_p^8=16^(1-p)`; zero taps obey the same relation. Both bases equal 1 modulo their respective primes, since 2 has order 36 modulo 37 and order 9 modulo 73. Iteration yields

```
c(p^v u) = b_p^[u(1+p+...+p^(v-1))] c(u).
```

For M>=1 this is constant modulo p^M for all v>=M-1. Indeed an increase in v adds an exponent divisible by p^(M-1), while an element equal to 1 mod p raised to that power is 1 mod p^M, by the binomial theorem. This also handles zero taps and the case v=0.

For L>=1, k>=L-1, write `m=floor(p^(L-1)y)`. Define

```
T_(p,L)(m) = sum_(h=0..L-1) p^h
    sum_(1<=u<=floor(m/p^(L-1-h)), p does not divide u)
        c(p^(L-1-h) u)/u         modulo p^L.
```

Then `S_p(n)=T_(p,L)(m) mod p^L` exactly. To prove it, discard from p^k times the source prefix terms with valuation at most k-L; they vanish modulo p^L. Every remaining address has a unique factorization `a=p^(k-h)u`, p not dividing u, 0<=h<L, and `u<=floor(p^h y)`. Its contribution requires the numerator only modulo p^(L-h). The stabilization just proved allows k-h to be replaced by L-1-h. The formula is therefore constant on each half-open cell `[m/p^(L-1),(m+1)/p^(L-1))` and preserves exact endpoint cutoffs. There is no unmeasured parity choice for k.

## U2. Uniform escape from the cells with unresolved depth

Each parent cell at depth L has p children at depth L+1, indexed by pm+d for d=0,...,p-1. Child residues reduce to the parent modulo p^L. Consider a parent with zero residue. In the child formula, the layers h<L are constant across all its children, now computed at their higher precisions. The h=L layer adds prefixes over u<=pm+d with p not dividing u. As d increases from d-1 to d, 1<=d<p, its change in the new base-p digit is `c(pm+d)/(pm+d) mod p`. Thus the two digits differ whenever the corresponding tap is active.

For every `pm+d=1 mod4` the tap is at j=1 or 5 and is a unit. There are at least `floor((p-1)/4)` such d in 1,...,p-1. These adjacent pairs of children are disjoint (successive d differ by 4); at least one child of every pair is nonzero at precision p^(L+1). Consequently the total Lebesgue length of the unresolved cells is multiplied at each refinement by at most

```
r_p = 1-floor((p-1)/4)/p < 1.
```

The normalized logarithmic mantissa measure is `dy/(y log p)`. The unresolved mass at depth L is bounded by `(p-1) r_p^(L-1)/log p`; the exact sum over remaining cells generally gives much tighter bounds. This contraction is a statement about the actual nested modular coefficients. It assumes no independent digits or primes.

## U3. Joint conditional logarithmic distribution

For any nonzero a mod37 and b mod73 and any fixed n modulo nine the joint logarithmic density of `V_37(n)=a, V_73(n)=b`, conditioned on that time class, exists and equals `M_37(a) M_73(b)`. For each p,

```
M_p(a) = lim_(L->infty) (1/log p) sum_m log((m+1)/m),
```

where the sum is over the precision-L indices whose nonzero modular value reduces to the unit a after its p-power is removed. The resolved sets increase, and adding the logarithmic masses of the unresolved cells gives a convergent upper bound. This is an effective algorithm for all unit probabilities.

For each finite L the product assertion follows from the two logarithmic mantissa coordinates and arithmetic-progression averaging proved in [L2](LOGCLOCK.md). The finite partition at higher precision still has finitely many geometric cutpoints on each p-power scale; its bounded discretization error may depend on L. First take the chronological limit at fixed L. Then let L increase. The upper and lower rectangles differ only when at least one prime remains unresolved, and the sum of the two unresolved probabilities tends to zero by U2. This proves existence, conditional independence under the stated sampling law and convergence without interchanging an unbounded-depth cutoff with the chronological limit. On clock class n=r mod9, the unnormalized leading units are recovered by multiplying by the fixed residues 16^(r-1) in each field. The ordinary-density failure for their synchronized anchor in [B4/B5](BOUNDARY.md) still holds.

## U4. Exact two-level refinement for the synchronized anchor

The event from [B4](BOUNDARY.md) is `V_37=V_73=4`. At L=2 the direct finite sums in U1 give the following exact cells. An index m represents `[m/p,(m+1)/p)`.

| Prime | Indices with genuine resolved unit 4 | Unresolved indices |
|---|---|---|
| 37 | 37 through 147 | 925, 950, 951, 952 |
| 73 | 73 through 291, plus 2204 and 2245 | none |

In particular **all** genuine 73-unit probabilities are exact with two digits of the envelope-depth residue. For the anchor the 73 mass is

```
g = log(4 * (2205/2204) * (2246/2245)) / log(73).
```

The genuine joint probability, in each of the nine time classes, is bounded by

```
g log(4)/log(37) <= M_37(4) M_73(4)
                  <= g log(4*(926/925)*(953/950))/log(37).
```

Outward rounding gives `[0.124128362, 0.124507422]` at depth two, compared with `[0.124047922, 0.143414476]` at depth one. These bounds enclose the actual limiting mass, including any lower-depth occupants. The extra two 73-cells are genuine additions that a zero-valued top residue misses. For ordinary sampling the exact 73 hit set occupies Lebesgue length 3+2/73 per mantissa scale. Applying the pre-birth geometric sum in [L3](LOGCLOCK.md) proves conditional lower natural density of the joint anchor at most `(3+2/73)/(73-1)=221/5256`, while the upper natural density remains at least 3/4.

The standard-library [probe](units_probe.py) evaluates all 1332 and 5256 two-level residues, checks stabilization across two further exponents, checks direct exact rational U_n states, and bounds every logarithm by a positive atanh series with explicit integer-rounded tails. The [independent higher-resolution calculation](resolution_probe.py) further narrows the 37-unit contribution. These estimates determine a p-adic observable of the selected recurrence. A conclusion about its real phase requires an additional relation between that phase and the measured units.

## U5. Finite termination and sharp uniform denominator losses

For these two specified primes the unresolved set actually becomes empty at finite depth. The following is an exact finite-computation theorem. The classification of a nonzero leaf uses only modular arithmetic; floating-point output in the probe is used solely to display the masses.

| Prime | First empty depth | Unresolved cells at preceding depth | Cells tested, counting only descendants of unresolved parents | Leaves newly resolving to unit 4, all depths |
|---|---:|---:|---:|---:|
| 37 | 61 | 2 | 44,436 | 1,198 |
| 73 | 2 | 3 | 291 | 5 |

Here the traversal starts with every m=1,...,p-1 at L=1. For each cell evaluate U1 exactly in the ring modulo p^L. Record the first nonzero residue and its stripped unit. Replace each zero cell m by the p children pm,...,pm+p-1. All children outside this search already have a certified unit by U2. At 37 the last seven unresolved counts, at depths 55 through 61, are `5,6,1,3,1,2,0`. At 73 they are `3,0`. Termination proves that each marginal law in U3 is an exact *finite* sum of log-ratios. Each newly resolved hit leaf contributes `log((m+1)/m)/log p` just once, at the level where it first resolves. The exact joint value is the product of those finite sums. Feeding the emitted leaf indices to the rational logarithm bounds gives the independent outward enclosure shown below.

| Measured hit-4 mass | Certified lower bound | Certified upper bound |
|---|---:|---:|
| 37 | 0.383973324778129537 | 0.383973324778129538 |
| 73 | 0.323320458537831406 | 0.323320458537831407 |
| Joint | 0.124146431433560503 | 0.124146431433560504 |

Replay with `python resolution_probe.py --cells | python units_probe.py --certify-masses`. This uses integer floors/ceilings and 23 positive terms of the atanh expansion with a geometric tail; each cell contributes its own logarithmic width.

*Fast evaluation underlying the finite certificate.* At required layer precision p^M, write the unit-filtered prefix as

```
K_M(u) = sum_(1<=l<=u, p does not divide l) c(p^(M-1) l)/l mod p^M.
```

The numerator has period 72 modulo p^M: a shift by 72 multiplies it by `16^(-9p^(M-1))=1 mod p^M`, while the tap lane stays fixed. Partition natural addresses l into residues a=1,...,72p with p not dividing a. Write l=a+72pj. On this column the numerator is constant and

```
1/(a+72pj) = a^(-1) sum_(t=0..M-1) (-72p/a)^t j^t mod p^M.
```

The finite geometric remainder vanishes in that ring. Precompute the coefficient column sums for all residues up to a, so a partially completed block has an exact lookup. To sum a column through B complete blocks, use the exact integer power sums `s_t(B)=sum_(j=0..B-1)j^t`, with `s_0(B)=B` and `(t+1)s_t(B)=B^(t+1)-sum_(i<t) binom(t+1,i)s_i(B)`. This is an integer identity before reducing modulo p^M, including when t+1 is a multiple of p. Finally U1 at (L,m) equals `sum_(h=0..L-1) p^h K_(L-h)(floor(m/p^(L-h-1))) mod p^L`. This gives the replayable finite algorithm even for very large mantissa indices. Run `python resolution_probe.py --verify` to replay those decisions using both the power sums and an alternative Newton forward-difference expansion, with complete-block sums supplied by the hockey-stick binomial identity; [the shallow direct enumeration](units_probe.py) uses a different implementation. The search result is specific to these taps and primes. U2 remains a proof of convergence without a finite-extinction assumption.

*Arithmetic consequence at every physical clock.* Let `d_p(n)=v_p(den(U_n))=max(0,-v_p(U_n))` and `k=floor(log_p(8n))`. The loss from available denominator depth is bounded sharply:

```
0 <= k-d_37(n) <= 60    (k computed at 37),
0 <= k-d_73(n) <=  1    (k computed at 73).
```

Every rational summand has denominator depth at most k. Write L_* for the first empty depth. If k<L_*-1, the upper bound on loss follows from d_p(n)>=0. Otherwise the stable formula U1 applies at L_*, and the finite certificate gives `v_p(p^k 16^(1-n)U_n)<=L_*-1`. Removing the p-unit radix factor proves the bound. To see sharpness, choose an unresolved cell at level L_*-1. For any sufficiently large exponent k there exists an integer clock n in that cell, since its physical interval of possible 8n has length p^(k-L_*+2)>8 and lies in the scale p^k<=8n<p^(k+1). At n the residue vanishes modulo p^(L_*-1) and is nonzero modulo p^L_*. Its valuation is exactly L_*-1. Thus the maximal loss is genuinely attained on arbitrarily high physical scales. This bound refers to the reduced denominator, including clocks where U_n is p-integral.
