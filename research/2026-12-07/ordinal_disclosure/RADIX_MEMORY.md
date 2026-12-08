# A conserved digit, a disappearing dyadic observation, and a 43-adic return

Fix the fractional BBP state u_n={U_n}, its known four-tap forcing r(n+1), and the digit d_n=floor(16u_n). The same construction applies to the completed hexadecimal digits of π with zero forcing. Give the observer an integer register W, updated by W'=16W+d_n. Starting at zero this is the actual emitted digit history as a radix integer. For the completed orbit initialized at {π} and W=3, the register after n−1 steps is floor(16^{n−1}π).

## A lossless state update with a measurable escape depth

One may run the register in the 2-adic integers, with the least significant nibble read directly. On the known clock the augmented map is invertible:

    (u,W) ↦ (u'={16u+r(n+1)}, W'=16W+floor(16u)),
    d=W' mod 16,    W=(W'−d)/16,    u=(d+{u'−r(n+1)})/16.

The full register survives an update; its finite bottom bits lose older distinctions. For example choose initial seeds u_0=J/16 with the same W_0 and the same literal forcing, and allow J to range over 0,…,15. At all n≥1 their fractional BBP states are identical. Their registers differ from the J=0 replay by exactly 16^{n−1}J. If J is uniform, given the reference replay and n, the bottom m binary bits reveal exactly

    min(4, max(0,m−4(n−1))) bits about J.

This follows by reducing 2^{4(n−1)}J modulo 2^m. For every fixed binary depth the entire distinction vanishes there eventually. No future real digit or future forcing detects J in this experiment. These are changed-seed controls, outside the singleton zero-seed source contract. The same register identity holds for an actually emitted digit: omit its contribution from a comparison register while feeding both registers every subsequent genuine digit. Now the difference after ℓ further digits is exactly 16^ℓ d. The comparison register or an equivalent retained suffix is required; an unknown continuation of digits is a different experiment.

Two decimal digits suffice to recover that entire missing nibble at every finite age with the paired registers. Reduce the difference modulo 25 and multiply by 16^{-ℓ} mod 25. The unique residue in 0,…,15 is d. Only ℓ mod 5 is needed since 16 has order five modulo 25. In binary the first four informative positions move out by four bits per tick. In the 5-adic component 16 is a unit. Both comparisons evaluate the same integer recurrence. A single decimal digit recovers d mod 5 at positive age, enough for a binary distinction such as 0 versus 1. This is not a conversion of a bare, unanchored 2-adic limit into a decimal prefix. There is no continuous identity-on-integers map from the 2-adic completion to the 5-adic one: 16^n tends to zero in the former and has constant 5-adic norm one.

## The 37/73 pair and the contribution of 43

Omit two genuine hexadecimal digits at known positions, with positive separation d and common trailing age ℓ. Write a for the later digit and b for the earlier one. With the same other digits retained, the integer difference is 16^ℓ(a+16^d b). For any odd modulus the known age factor is invertible. The following exact classification concerns this emitted-digit register. The underlying 37/73 primary terms of a rational BBP state are different observables.

Put M=37·73=2701. Both primes give order 9 to 16. Thus for d divisible by 9, their paired observation recovers exactly the sum a+b, with 31 possible reports. For **every** remaining d it recovers the ordered pair, with 256 possible reports. For an explicit proof, when two digit pairs collide their differences satisfy α+16^d β=0 mod M with |α|,|β|≤15. The least circular absolute residues for 1≤β≤15 are given below. Each entry is a finite minimum of 15 integer residues and is independently rechecked by enumerating the full 256 pairs.

| d mod 9 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 16^d mod 2701 | 1 | 16 | 256 | 1395 | 712 | 588 | 1305 | 1973 | 1857 |
| Minimum | 1 | 16 | 115 | 89 | 124 | 110 | 91 | 95 | 168 |

Now add 43. Since 2^7=3·43−1, the order of 16 modulo 43 is seven. At a multiple of 9 the first two ports supply S=a+b. If 7 does not divide d, then (a+16^d b)−S=(16^d−1)b determines b modulo 43, enough to identify it exactly. Thus the three ports recover both digits **iff 63 does not divide their separation**, for the instrument that must work on all digit pairs. At 63 and its multiples, different ordered pairs with the same sum are observationally identical. At separation 42, 43 sees just the sum and the 37/73 pair resolves the order. At separation 9 the roles reverse. This use of 42 reflects a multiple of the seven-step period.

## Two inequivalent orders of revelation for the same lost digits

Fix p=43 and separations d=7·43^j, j≥0. In the ordinary p-adic tower measure a+16^d b modulo increasing powers of p. One has v_p(16^7−1)=1, since 2^7+1=3·43 and none of the remaining factors of 2^28−1 brings another 43. The lifting-the-exponent formula (or repeated binomial expansion) gives v_p(16^d−1)=j+1. The first j+1 p-digits reveal precisely S=a+b, which is below 43. At p-adic precision **j+2** the next digit gives the unit multiple ((16^d−1)/43^{j+1}) b mod 43 after subtracting S. Both digits are now known. The distinct pairs (1,0) and (0,1) agree at every lower precision and separate at exactly this stage.

There is a second, polynomial-valued observer. At an announced measurement grade k it keeps the polynomial register in F₄₃[t]/(t^{k+1}), using the multiplier 16(1+t) for each emitted digit. This is the finite list of Hasse coefficients, or coefficients of a polynomial expansion, through grade k. For the two missing digits, undo the unit trailing-age factor [16(1+t)]^ℓ. The result is

    a+b 16^d(1+t)^d = a+b(1+t^{43^j})^7    in F₄₃[t].

At every positive grade below 43^j, all coefficients are zero. At grade **43^j** the coefficient is 7b mod 43, isolating the earlier digit. This is the first sufficient grade for all pairs. An observer may compute the new measurement directly if its instrument permits it; the ordinal index here is the truncation grade, independent of computational runtime or storage lower bounds.

Every fixed finite level of either tower fails for some finite gap. The family of all finite levels separates all these pairs at every finite gap. The same conserved distinction first appears at ordinary precision j+2 and polynomial grade 43^j. A query that leaves both registers fixed at an inadequate level need never see a defect later. The phrase “ordinal threshold” here describes the ordering of allowable distinctions and the absence of a uniform finite stage.

**Evidence and scope.** The [probe](radix_memory_probe.py) checks the reversible source update, decimal and binary precision laws, all nine and 63 modular cases, both precision boundaries, and two genuine π digit omissions against matching BBP and Machin prefixes. The modular recovery rules are general radix-16 arithmetic. Neither imposing them on the authentic stream nor recognizing any of these primes establishes a frequency law for π. The earlier [binary-clock and multi-place construction](../../2026-12-06/interferentia_decimal_place/BINARY_PREFIX.md) acts on a different register.
