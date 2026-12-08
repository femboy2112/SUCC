# The two prime witnesses in the arithmetic of the physical clock

**Status.** Paper proofs for the original rational BBP computation with its specified zero seed. The exact finite-field enumeration in B5 has a standalone certificate in `boundary_probe.py`. The terminal statements concern p-primary units of the actual rational states. Their Archimedean phases require a different measurement.

## B1. The ternary boundary retains the entire odd denominator

Use P,Q and the order-one endpoints C_q from [the descent theorem](../interferentia_reciprocal_descent/DESCENT.md). For q=3^e, e>=1, put

```
d=2^((q-1)/2), eps=(-1)^e, t=eps/d,
R=2d²-1, H=2d²-2 eps d+1, D=RH.
```

For either chart W the first actual selected boundary coefficient is

```
B_q^W(N)=sum_(l>=1, q|(8N+l)) 16^(-ceil(l/8)) W_j(l),
j(l)=1+((l-1) mod 8).
```

It is the limit of `8M(16^(M-1) C_q(W)-U_(M;q)^W)` through M=N mod q (D3). With `a_(N+1)=sum_(1<=j<=8, q|(8N+j)) W_j`, separating the first octave gives `B_q(N+1)=16B_q(N)-a_(N+1)`.

At N=0 the common denominator is precisely D for both P and Q. When e is even their respective numerators are `d²(d-eps)` and `eps d(2d-eps)/2`. For odd e they occur in the opposite order. To check the expressions, apply `z d/dz` to the divisibility-filtered order-one generating series at z=rho, divide by 16, and use SL-03. The derivative removes the denominator address. For T the retained or exchanged tap polynomial, differentiation gives `eps t T(t)/(16-t^8)`. Explicitly the two possible functions are

```
eps t (1-t) / [(2-t²)(t²-2t+2)],
eps t² (2-t) / [2(2-t²)(t²-2t+2)].
```

They follow by cancellation of the original P,Q polynomials in PF-01, and substitution of t=eps/d gives the stated rational numbers. The half is integral because d is even. Any odd prime dividing d divides neither R nor H. At d=eps both R and H reduce to 1. At 2d=eps one has 2R=-1 and 2H=1 modulo that prime. Hence both numerators are coprime to D.

For P, integer a_N and the recurrence give reduced denominator D at **every** N. For Q, the odd part is D at every N; its half-integral tap can introduce an extra factor 2 (e.g. q=3, N=2, B=47/182). Indeed at each prime dividing D the numerator rotates by the unit 16 after scaling by D, since all a_N are p-integral. The recurrence introduces no other odd denominator.

## B2. A simultaneous clock directly readable from finite sector states

The [period-rank theorem](../interferentia_reciprocal_descent/RANK.md) supplies a radial prime p_R|R with ord(2)=q and an angular prime p_A|H with ord(2)=4q. The order of 16 is q at both. For either chart W the common nonzero numerator residues obey

```
(D B_q^W(N))/(D B_q^W(0)) = 16^N   modulo p_R and modulo p_A.
```

The ratio here is taken in each residue field, after removing the common denominator. It lies on the same q-element cycle in the two factors. On the product of the two order-q subgroups there are q² possible pairs. Even knowledge of both separate marginal distributions would miss this exact dependence. At q=9, p_R=73, p_A=37 and `D=511*481=245791`; the P numerator at N=0 is 3840.

For q>=9 the boundary is exactly readable from any q+1 consecutive rational **filtered** states U_(n;q), from n=N through n=N+q. Each octave contains at most one positive address m divisible by q. When it contains one, `m(U_(n+1;q)-16U_(n;q))=a_(n+1)`. Set a=0 for an empty octave. Then

```
B_q(N) = [sum_(h=1..q) 16^(-h) a_(N+h)]/(1-16^(-q)).
```

The finite observations include the actual BBP terminal partial block. This tap readout cancels a homogeneous seed perturbation. It determines a force-derived boundary coefficient. The next statements use the unfiltered selected U_n itself.

## B3. Exact joint CRT cycle in the original finite state

Take U_0=0, U_n=16U_(n-1)+sum_j P_j/(8n-8+j). For n=10,...,18,

```
37 U_n = -16^(n-5) mod 37,     73 U_n = 4*16^(n-10) mod 73,
4*2701 U_n = 110*16^n mod 2701.
```

All displayed rational reductions have invertible denominators in their stated rings. The first active multiples of 37 and 73 are 37 and 73 at clocks 5 and 10, with taps -1 and 4. For either prime its multiples by 2 and 3 hit inactive lanes, and the next active multiple is 4p. They arrive at clocks 19 and 37 respectively. Multiplying the state by p kills all p-integral contributions in its reduction. This proves the two equations, and elementary CRT combines them, using `16^5=-4 mod37` and `16^9=1 mod73`. The nine residues at either prime are distinct. At clock 19 the tap at 148 adds -1/2 to the homogeneous prediction for 37U_19 mod37 while 73 receives no new injection. Denominator survival does not license extrapolating a free rotation through an injection. The [radix calculation](RADIX.md) gives the associated native period.

## B4. Macroscopic synchronized intervals of the original zero-seeded states

For p in {37,73}, define `lead_p(x)=p^(-v_p(x))x mod p` for nonzero rational x. The positive original states are nonzero (each P octave has strictly positive signed sum). Consider the single fixed assertion at clock n

```
E(n): 4 lead_37(U_n) = 16^n mod 37  AND  4 lead_73(U_n) = 16^n mod 73.
```

This predicate is defined at all n>=1 and has fixed anchors. There are arbitrarily long intervals on which every n satisfies E, with upper natural density of its clock set at least 3/4.

*Proof.* Choose r even and s positive tending to infinity so that a=37^r and b=73^s satisfy a/b -> 1. The ratio log(37²)/log(73) is irrational by unique prime factorization; denominators of continued-fraction convergents give integer multiples differing by o(1) before exponentiation. Both a,b equal 1 modulo 72. From

```
ceil(max(a,b)/8) <= n < ceil(4 min(a,b)/8)
```

the sole active multiple of a up to 8n is a itself: the possible multipliers 2,3 have zero taps. Exactly the same holds for b. The first tap is 4, and its birth clock (a+7)/8, respectively (b+7)/8, equals 1 modulo 9. All denominators with smaller valuation vanish after multiplying by a modulo 37, respectively b modulo 73. Thus `a U_n=4*16^(n-1) mod37` and `b U_n=4*16^(n-1) mod73`. Both are nonzero, proving the valuations are exactly -r,-s and E holds. The length of the interval divided by its last clock tends to 3/4. Each such interval traverses all nine synchronized CRT phases repeatedly.

## B5. The synchronization predicate has no natural density

For b=73^s and `4b<=8n<9b`, the only active b-multipliers are 1,4,5,6 up to the current cutoff. All their birth clocks equal 1 modulo 9. At every such n, `16^(1-n)bU_n mod73` is consequently one of `7/2, 33/10, 47/15`. Each is nonzero and differs from 4 modulo 73. Thus E is false on the entire interval. Taking its right endpoints gives lower natural density at most 4/9, strictly below the upper density in B4. In particular E has no natural density.

A finite-field sharpening gives

```
lower natural density(E) <= 7/73,   upper natural density(E) >= 3/4.
```

For `m b <= 8n < (m+1)b`, 1<=m<=72, the same argument gives

```
16^(1-n) b U_n = h_m = sum_(k=1..m) P_j(k) / [k 16^floor((k-1)/8)] mod73.
```

Indeed `ceil(k b/8)=ceil(k/8) mod9` since b=1 mod72. The exact finite enumeration from h_0=0 gives h_m=4 just for m=1,2,3, and h_m=0 just for m=30,31,32. The displayed modular recurrence is also a certificate checkable with 72 finite-field additions. On every other m, the state has exact valuation -s and E fails. At zero h_m there may be a depth drop, so leave those clocks unclassified. Including m=0 before b's birth, at most seven of the 73 equal-length multiplier intervals remain possible. The integer endpoints cost O(73) clocks; let s increase.

The density obstruction is an asymptotic property of one explicitly defined chronological observable. Each of its primary coordinates discards every p-adic digit beyond the leading unit. The Archimedean return cloud uses different information. The finite-interval phenomenon also survives any seed integral at both primes; for any fixed rational seed, B4/B5 survive once the birth depths exceed the seed's denominator depths. A finite observation can distinguish certain nonintegral seeds; the asymptotic theorem by itself cannot single out the original one. [RHF-07/08 on sibling #712](https://github.com/femboy2112/SUCC/blob/809785dd3c1e233861363f582f05b6529670bf47/research/2026-12-06/interferentia_reflected_half_density/MACHIN_COFACTOR.md) treats the common lattice and its Archimedean approximation. B1–B5 retain local units and make no approximation to that common-coordinate numerator.
