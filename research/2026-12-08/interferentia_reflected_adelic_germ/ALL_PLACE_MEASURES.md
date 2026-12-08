# RG-06–08 — One rational cylinder field, distinct bounded completions

Use RG-01's actual G_n. #756 EG-06 treated real and binary Green measures. The new result realizes the same moment functional at EVERY prime, and proves a precise obstruction to boundedly gluing all its transverse residue reports. No claim of a universal physical carrier or unproved all-place probability law.

## RG-06. Exact rational folded cylinders

For L>=1 and a mod L set
    N_(L,n)(a) = sum_(t=1)^L 16^(L-t) sum_i w_i 1_[8(n+t)-c_i=a mod L],
    m_(L,n)(a)=N_(L,n)(a)/(16^L-1).                   (RG-5)
This is precisely the mass of the forward real signed measure from EG-06 folded onto residues mod L: split all positive t into L-length blocks and sum a convergent geometric series. The total mass is zero and the total real variation is <=8/15, uniformly in L,n. If L divides L', masses add compatibly under reduction, by folding the very same absolutely convergent measure. In the cyclic polynomial algebra with y^L=1,
    D(y) sum_a m_(L,n)(a)y^a = y^(8n+1)(1-y),
    D(y)=(2-y²)(y²-2y+2)=4-4y+2y³-y⁴.              (RG-6)
This follows from the original geometric sum and cancellation of the common polynomial factor, or evaluating at the L-th complex roots (none is a pole because each pole has modulus sqrt2). The Laurent shift n changes the folded mass by translation 8n.

Fix a prime p and L=p^k. In F_p[y]/(y^L-1)=F_p[y]/(y-1)^L, D is a unit because D(1)=1. Therefore multiplication by D on the free Z_p module Z_p[y]/(y^L-1) has unit determinant and an integral inverse. Equation RG-6 has a unique integral solution, hence the exact rational masses in RG-5 belong to Z_p, even for p=3,5 where the unreduced geometric denominator may have p factors. Projective consistency defines a unique bounded Z_p-valued measure mu_(p,n) on Z_p: integrate locally constant tests by finite sums, use the uniform norm bound one and density of locally constant tests to extend to continuous tests. This is a standard p-adic measure, i.e. a bounded linear functional, not a real nonnegative probability.

Its Amice transform is exactly
    int_(Z_p) (1+T)^a dmu_(p,n)(a) = G_n(1+T).
Proof: translate-by-one on the measure multiplies the transform by 1+T; apply RG-6 on all finite cylinders, then continuity and the coefficientwise binomial tests. Since D(1)=1, formal division uniquely gives the rational germ. This is also the classical Amice–Mahler correspondence (https://leanprover-community.github.io/mathlib4_docs/Mathlib/NumberTheory/Padics/Measure/AmiceTransform.html): integral binomial moments specify a bounded integral measure. Thus the SAME rational integers g_(n,k) from EG-05 are binomial moments at every prime, and the ordinary polynomial moments agree with the real weighted T_n(-m) integers. For p=2 this is exactly the opposed backward measure of EG-06 by uniqueness; no new binary source anchor claimed.

## RG-07. A source-native p-unit reciprocal probe at every finite place

Define the continuous Z_p-valued function f(a)=a^-1 on Z_p^times and zero on p Z_p. For M=phi(p^k)-1 with M>=k, we have a^M=f(a) mod p^k for every a in Z_p, by the unit group exponent and nonunit depth. The boundedness above gives the exact congruence
    int f(a) dmu_(p,n)(a) = T_n(-M) mod p^k.          (RG-7)
As k->infinity along applicable k, this sequence of negative integer evaluations converges in Q_p to the punctured reciprocal probe. At p=2 the full reciprocal of EG-07 additionally reads the two finite even address grades; the unit-only probe is not the full -U_n. At odd p, no full reciprocal integral on Z_p is asserted, since a^-1 is unbounded near zero. This is an explicit new access port with its required cutoff, and does not identify its value with pi in Q_p. Evaluating a giant integer T_n(-M) numerically is unnecessary for the modular report: finite cylinder sums at L=p^k and modular powers suffice, though large p^k can still be expensive.

## RG-08. All local bounded norms do NOT glue to a single all-prime bounded norm

The real rational cylinder masses RG-5 form a common projective field on Z-hat (the profinite completion of Z). At p=2 they define a bounded Z_2-valued measure even on the full profinite cylinder algebra: 16^L-1 is odd for EVERY modulus L. Equivalently the backward weighted atomic sums converge in the 2-adic norm on the whole compact profinite space. But not at odd primes.

Explicit p=5 control: take L=2*5^k, k>=0. Since 16=1 mod5 and 8t runs twice through each even residue mod L as t runs through 1..L, each numerator N_(L,n)(a) equals +6 mod5 for odd a and -6 mod5 for even a (the odd signed weights sum 3, even weights sum -3). Thus it is a unit. By odd-prime LTE,
    v_5(m_(2*5^k,n)(a)) = -(k+1)
for EVERY residue a. Both the mod-5^k chart alone and the finite parity chart alone exist, but the transverse refinement has arbitrarily large 5-adic norm. The exact cylinder data do not change. A model assuming an everywhere-bounded joint norm from locally bounded norms is refuted.

In fact there is no bounded Q_p-valued measure on all of Z-hat with these cylinder masses for ANY odd p. Suppose there were. Every pole alpha of G (±sqrt2,1±i) is a p-adic unit in C_p for odd p, as follows from the displayed roots and their products of norm one. Choose its Teichmuller lift omega, a root of unity of order d prime to p with the same residue as alpha. Twist the hypothesized measure by the continuous character a -> omega^a using its mod-d component and push to Z_p. This is a bounded C_p-valued measure. Its bounded-coefficient Amice transform A(T) is analytic on |T|_p<1. Applying RG-6 to this twist gives
    D(omega(1+T)) A(T) = [omega(1+T)]^(8n+1) (1-omega(1+T)).
This follows from the exact cylinder measure translation identity and the binomial transform; no convergence assumption on real Laurent expansions at this argument. At T=alpha/omega-1, which is in the open unit disk by the choice of omega, the left side vanishes and the right side does not. Contradiction. Thus the obstruction is an actual transverse pole, not a missing numerical measurement or an invented energy.

This is a mathematically precise limitation of the proposed unmolested, all-direction carrier: compatible scalar cylinder data and separately bounded local observer maps need not admit a single bounded joint observer in a chosen topology. At p=2 the joint norm is special because of the native radix contraction. At odd p the explicit pole and parity twist locate the missing norm budget. The common rational/profinite cylinder field itself remains compatible. This theorem does not imply that any BBP statistical defect persists, or that the real orbit is normal. It distinguishes a local-to-global boundedness obstruction from source selection. Next probe: use the p-unit reports and actual finite p-primary ports without requiring a fictitious globally independent product law.

