# A decodable exponent clock inside the integer moments

At time n≥0 put M_n(m)=T_n(−m) for integers m≥0. These are the common integral moments of the [opposed address measures, EG-05/06](https://github.com/femboy2112/SUCC/blob/526481f8aa46a13bb89b4f6f3c9de09849ea6ea0/research/2026-12-08/interferentia_evaluation_germ/OPPOSED_MEASURES.md). They all have zero fractional phase. Modulo powers of two they carry an exactly decodable exponent. We determine its smallest period and preperiod, and the exact price of transporting it to the reciprocal.

## The odd-address component

In the backward binary expansion write A_j=8(n−j)−7 and B_j=8(n−j)−3. For x in the binary integers define

$$
F_n(x)=\sum_{j\ge0}16^j\bigl(-4 A_j^x+B_j^x\bigr).
$$

All bases lie in 1+4ℤ₂, where exponentiation in x is continuous, obtained by extending the integer powers. The series converges uniformly. At integer m≥0 this is the projection onto the two odd addresses. Its constituent forward and backward polynomial lane moments are rational, since derivatives of each rational lane generating function are rational.

**Exponent isometry.** For distinct x,y in ℤ₂,

$$
v_2(F_n(x)-F_n(y))=2+v_2(x-y),\qquad F_n(0)=1/5.
$$

Indeed B_0≡5 mod 8 and A_0≡1 mod 8. For an odd integer base u≡1 mod 4, u≠1, elementary successive squaring gives v₂(u^h−1)=v₂(u−1)+v₂(h) for h≠0 integral, and continuity gives the same statement on ℤ₂. The B_0 term therefore has valuation exactly 2+v₂(x−y), while the A_0 term and all j≥1 terms have strictly higher valuation (a base one contributes no difference). At x=0 the geometric sum gives 1/5. Thus (F_n−1/5)/4 is an isometry onto ℤ₂. Surjectivity follows by injectivity on every finite residue quotient, followed by completeness.

**Exact transient.** For nonnegative m the two excluded addresses 8(n−j)−4 and 8(n−j)−2 have depths two and one. In the binary series for M_n(m) their weights are +2 and +1. Their j=0 contributions have valuations 2m+1 and m, and j≥1 costs at least four more bits on the respective lane. Hence

$$
v_2(M_n(m)-F_n(m))=m.
$$

For every k≥1 the sequence m↦M_n(m) modulo 2^k has least preperiod **k** and least eventual period **2^{max(k−2,0)}**. Once m≥k the sequence equals F_n, whose period is exact by isometry. Every possible eventual period is a multiple of this period. Were a period already valid at m=k−1, its later value could only equal F_n(k−1), contradicting the displayed exact transient. For k≥2 the stable residues run through each class 1 mod 4 exactly once per period. Thus the period improvement over the general Euler bound in EG-06 is strict for k≥2.

**Time also has an exact scale.** Extend n continuously to ℤ₂ by the same series. At m=−1,

$$
v_2(F_{n+h}(-1)-F_n(-1))=3+v_2(h)
$$

for h≠0. The B_0 difference of reciprocals equals −8h divided by odd units, and the other terms gain at least two bits. In particular proximity in the exponent and proximity in time have different slopes relative to this observer.

## What the integer continuation forgets at the true reciprocal

At degrees m_h=2^h−1 with h≥3 we have v₂(M_n(m_h)−F_n(−1))=h+2, by the exponent isometry and m_h>h+2. Thus the integer moments converge to the odd reciprocal F_n(−1). Among stable degrees m≥k a single moment can match F_n(−1) modulo 2^k only when m≡−1 mod 2^{k−2} (k≥2).

Let U_n denote the authentic zero-seeded reciprocal BBP history, whose negative equals the full backward reciprocal by EG-06 and its binary anchor. Restoring the two even lanes gives exactly

$$
-U_n-F_n(-1)=D(n),\qquad D(x)=\sum_{j\ge0}16^j\,\frac{3(x-j)-1}{(2(x-j)-1)(4(x-j)-1)}.
$$

Indeed the two original signed inverse lanes at k=n−j add to 2/(8k−4)+1/(8k−2). Each has binary depth −1; their sum is the displayed binary integer.

**Selected clock class.** D is a bijective isometry of ℤ₂. The difference quotient of d(x)=(3x−1)/[(2x−1)(4x−1)] at two different binary integers is odd: its denominator is a unit, the numerator polynomial has odd slope and the change in the denominator is divisible by twice the input difference. The first term in the series for D consequently has the exact input valuation, and all others have at least four extra bits. Surjectivity follows on finite quotients as above. There is a unique β in ℤ₂ with D(β)=0. It satisfies

$$
v_2(-U_n-F_n(-1))=v_2(n-\beta).
$$

At precision 2^k the uncorrected continuation therefore agrees with the genuine reciprocal at exactly one clock class, of density 2^{-k} among original integer times. For example β≡91 mod 256 and β≡18267 mod 65536. The proof requires no ordinary integer representative of the infinite β.

**Selected pairs.** For every l>n the discrepancy in the signed lag between the genuine negative register and its odd reciprocal projection is D(l)−D(n), of exact order v₂(l−n). The odd projection itself has order 3+v₂(l−n). Hence its predicted lag valuation exceeds the full valuation by precisely three, at every nonzero lag. Agreement of the two lag registers modulo 2^k occurs exactly at l≡n mod 2^k. This determines the leading three bits of the full lag divided by 2^{v₂(l−n)} from the even correction alone. It controls a binary difference and imposes no real fixed-width tent upper bound.

The [exact probe](binary_exponent.py) independently computes Taylor/Stirling moment integers, the opposed series, and the zero-seeded rational recurrence. It checks the transient counterexample at m=k−1, the complete transient-free cycle, the inverse clock residues and both lag valuations. [Receipt](binary_exponent_receipt.json)
