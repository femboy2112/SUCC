# FA-05 / FA-06 — Prime-resolved above-vacuum cycle aperture and cofinality

Additive child of FRACTALIS ADELICI commit 318d1fea12db31faee35a376252bc7943060136a. Inherits RV-02, FA-03, CCa-08, and genuine Talisman denominator schedule. Proved local; all claims here concern prescribed periodic valuation words on rationals, not a counterexample among positive integers.

## FA-05. Extra primes are the exact integrality seam

For any nonempty word w of length n and total A, write d=2^A-3^n, C=C_w and x*=C/d. Both C and d are odd, and both are ternary units (C mod3 is the final 2^A_(n-1) term). Thus the rational fixed point is an odd binary unit and ternary unit. Its reduced denominator is |d|/gcd(C,|d|), coprime to6. It is an actual positive integer cycle exactly when d>0 and d divides C (with x*>1 for a nontrivial cycle). RV-02 supplies legality and periodicity. Equivalently, integer integrality holds iff for every p>=5 dividing d, v_p(C)>=v_p(d). The affine word transports all other prime valuations consistently; integrality of the initial rational implies that of its whole legal odd itinerary. A single missing denominator prime refutes the candidate even when the real, binary and ternary charts all look consistent. No known nontrivial positive integer cycle is obtained.

For a rational cycle whose EVERY phase x_j>1, multiply its actual step ratios:

    2^A = product_(j<n)(3+1/x_j).
    3^n < 2^A < 4^n, hence n log2(3)<A<2n.

This strict window is independent of a bound on individual depths. To have p obstruct integrality one necessarily has 2^A=3^n mod p. Reduction of C may cancel that raw prime; do NOT infer a witness solely from d.

### Exact earliest above-vacuum appearances of 23, 29, 31

At p23, ord(2)=11 and 3=2^8. Thus A=8n mod11. For 1<=n<7 no integer A in the strict window satisfies this (check A in [n,2n-1] with 2^A>3^n); at n=7, A=12. At p29, ord(2)=28 (2^14=-1 mod29 and 2^4 !=1), 3=2^5, so A=5n mod28. For n<=8 the only possibilities in [n,2n-1] are n7,A7 and n8,A12, both failing 2^A>3^n. At n9,A17. At p31, ord(2)=5 and ord(3)=30 (powers 3^15,3^10,3^6 all !=1 mod31). Hence n must be multiple6, 3^6=2^4 mod31. At n6 the strict window A=10 or11 has neither A=4 mod5; at n12 A23 is legal. These are finite exact congruence exclusions covering arbitrary exponents at earlier lengths, not cap-limited scan conclusions.

The bounds are attained by actual rational cycles with all phases >1:

| p | w | (n,A) | C | raw d | reduced x* | reduced factors |
|---|---|---|---:|---:|---|---|
|23|(1,1,1,1,1,3,4)|(7,12)|2251|1909|2251/1909|23*83|
|29|(1,2,2,2,1,3,2,2,2)|(9,17)|117599|111389|5113/4843|29*167|
|31|(1,2,2,2,2,2,2,2,2,2,2,2)|(12,23)|8211461|7857167|8211461/7857167|31*191*1327|

For the middle word raw d=23*29*167 and C=23*5113, so 23 cancels EXACTLY. Consequently the smallest nonintegral prime is29; the original six primes and23 all see integral reports. Prior to each example all primes smaller than its p see integral coordinates. The exact rational stepping code verifies all phases and repeats; given common denominator reduced, update numerator by (3z+m)/2^a, test v2 and z>m. Thus these examples demonstrate a strictly increasing detection ladder, without implying special properties of integer seeds 27/31 or the infinitude of twin primes.

Use authentic Talisman raw source R_N,D_N and CCa paired port to report C mod p^e where e=v_p(d), at first native row with p^e|D_N. A nonzero residue certifies nonintegrality; zero certifies cancellation at that prime, not all primes. This is an exact evaluation on a known finite candidate, not an independent physical sensor or a proof of selected descent.

## FA-06. Every prime power is needed for full periodic-denominator reconstruction

For ANY p>=5 and e>=1, let m=p^e, k=ord_m(2), t=ord_m(4/3) (units modulo m). Choose n a multiple of t with n>3k. Because (4/3)^3>2, 2^(2n-k)>3^n. Form words with k letters 1 and n-k letters 2; A=2n-k. Then d=2^A-3^n is divisible by m: 2^k=1 and (4/3)^n=1 mod m.

Take u=(1,2, rest), v=(2,1, same rest) with the remaining k-1 ones and n-k-1 twos. The CCa-02 transposition identity gives C_u-C_v=3^(n-2)(2-4), a p-unit. Hence at least one of C_u,C_v is a p-unit. Choose that word. Its reduced denominator contains p^e (indeed v_p(d)). All its forces 4-2^a are nonnegative and at least one is positive, so E_w>0 and the contracting fixed point x*=1+E_w/d>1. Each letter 1 or2 preserves the strict real half-line x>1; all phases therefore remain above vacuum. This proves arbitrary prime-depth obstruction in genuine rational Collatz periodic words.

This is a new cofinality result for the periodic-denominator family, distinct from BBP denominator cofinality. It does NOT assert that p is the only nonintegral prime for each cofinal construction, or that every finite bank fails to reject *all* noninteger cycles (it does fail to reconstruct their full denominators). The explicit first-23/29/31 examples do evade their earlier banks. Future target: can each finite preceding bank be defeated by a word whose *smallest* denominator prime is the next admitted prime? General case OPEN. None of the rational constructions violates integer Collatz.

## Receipt

Run cycle_aperture.py for exact examples, minimal-length arithmetic exclusions, real-floor legality, native source reports and cofinal prime-power witnesses. Separate bounded alphabet scan a in 1..4, lengths<=7 and <=9, counts only word representatives with all phases>1 and noninteger cycle. The finite scan is not used to prove minimal lengths (those are arithmetic) or cofinality (paper proof).

### Authentic clock distinction

The literal native paired source reports give first available conductor rows 6 at23, 4 at29, 8 at31. For the 29 word, row6 at23 gives zero carry residue (cancellation), row4 at29 gives residue4 (obstruction). Thus BBP prime birth order 29→23→31 differs from earliest above-vacuum cycle obstruction length order 23→29→31. Both are exact but no causal implication between these orders is established.
