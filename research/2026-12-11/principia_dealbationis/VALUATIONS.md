# DE-01–02 — All-clock valuation classification of literal BBP

Put b=16 and U_0=0, U_n=b U_(n-1)+r(n), with the exact original forcing

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

The lane denominator residues mod 8 are respectively 1,4,5,6, and their coefficients respectively 4,-2,-1,-1. No integer part affects a normalized leading residue when the denominator has a positive p-exponent. For p odd, reduce p-integral rationals modulo p^j by inverting the denominator prime to p. Write e_p(n)=-v_p(U_n)>0 and c_p(n)=p^(e_p(n)) U_n mod p when defined. We use only the literal four-pole source; the completed phase is {U_n+T_n}, T_n=O(n^-2) as in main.

## DE-01. Exact ternary cancellation and recovery (PROVED LOCAL)

For each even m>=4 set P=3^m and define integer clocks

    t1=(P+7)/8, t4=(4P+4)/8, t5=(5P+3)/8,
    t6=(6P+2)/8, t9=(9P+7)/8.

These are strictly ordered. On [t1,t9), the actual source has

| interval | e_3(n) | c_3(n) |
|---|---:|---:|
| [t1,t4) | m | 1 |
| [t4,t5) | m | 2 |
| [t5,t6) | m-1 | 2 |
| [t6,t9) | m+1 | 1 |

Proof: P=1 mod8. All pole denominators before t1 are <P. Through t6-1 the only pole denominators divisible by P are P (lane 1), 4P (lane 4), 5P (lane 5), at their declared clocks; 2P and 3P have no lane, and no larger multiple occurs. No higher 3-adic denominator has appeared yet. Thus P U_n is 3-integral and, since 16=1 mod3, its residues mod3 successively become 4=1, 4-2/4=2, 4-2/4-1/5=0 mod3. The first two give exact e_3=m.

To resolve the third interval without assuming a nonzero next digit, let T=P/3, T=3 mod8. Through t5 the only denominators divisible by T are lT for l=2,3,4,7,10,11,12,15. The coefficients in that order are -1,4,-2,-1,-1,4,-2,-1. For l not divisible by 3, P times the contribution is 3c/l times a power of 16. Their residues mod9 sum to 3 times the sum of c/l mod3; these five residues mod3 are 1,1,2,2,2, summing to 2, so the total is 6 mod9. The three high-valuation terms at l=3,12,15 contribute 4,-1/2,-1/5 before multiplication by 16. Their clock residues mod3 are 2,2,0, respectively, because 8n=lT+offset. At t5, 16=7 mod9 with order 3, so the high terms give 7(4-1/2)-1/5=0 mod9. Therefore P U_(t5)=6 mod9. There is no further denominator divisible by T before t6: the next possible multiplier is 18. Multiplication by 16 preserves 6 mod9. This proves e_3=m-1, c_3=2 on [t5,t6).

At t6 the only first occurrence of 3^(m+1) is the denominator 6P=2*3^(m+1) in lane 6, coefficient -1. Its scaled contribution -1/2=1 mod3; every prior term is zero mod3 at the new normalization. Before t9 there is no other pole denominator divisible by 3^(m+1), since its first and third multiples in that interval have denominator residues 3 (absent) and 1 (next t9). Hence e_3=m+1, c_3=1 until t9. This proves the classification.

As t9 is the next t1 with m replaced by m+2, these intervals cover every integer clock n>=11. In particular e_3(n)=log_3 n+O(1), with a bounded number of regime boundaries in any [B,2B). This is an all-clock source theorem, including the previously omitted cancellation interval. It is not the real selected phase distribution.

## DE-02. Exact quinary classification (PROVED LOCAL)

For m>=1 let P=5^m, and let t_m=(P+d_m)/8 with d_m=7 for even m, d_m=3 for odd m. Set u_m=(4P+4)/8. Then on [t_m,t_(m+1)),

    e_5(n)=m,
    c_5(n)=4 for t_m<=n<u_m, and c_5(n)=1 for u_m<=n<t_(m+1).

Proof: P is 1 mod8 when m even, 5 mod8 when m odd. The first pole denominator divisible by P is P at t_m, with coefficient 4 or -1, both 4 mod5. Before t_m all pole denominators are less than P; before t_(m+1) all are less than 5P. Among the next multiples 2P,3P,4P only 4P has a lane (2P=2 mod8, 3P=3 or 7 mod8, 4P=4 mod8). Its coefficient is -2. Because 16=1 mod5, at the new birth the scaled residue is 4 and it becomes 4-2/4=1 mod5 at u_m, remaining nonzero. All n>=1 are covered starting from t_1=1. Hence e_5(n)=log_5 n+O(1), and only boundedly many regime boundaries occur in [B,2B).

For each p=3,5 and j>=1, ord_(p^j)(16)=p^(j-1). Indeed v_p(16-1)=1 and, for odd p, the binomial expansion gives v_p((1+p^v c)^p-1)=v+1 for v>=1 and p not dividing c. A power coprime to p leaves v unchanged. Iteration yields v_p(16^a-1)=1+v_p(a) for positive a. The generated subgroup is therefore all units 1 mod p. On a fixed leading-residue coset c mod p with c nonzero, multiplication by 16 is transitive.

Validation: independent exact Fraction values through n=2048; sparse V8 and separate dense Python modular replay at larger clocks, including changes of e_3 and c_p. See receipts. Do not infer similar valuations for arbitrary primes without a separate proof.
