# RT-03–04 — A freely rotating ternary factor in real frozen-head cycles, and its sharp chronology limit

## RT-03. Arbitrarily fine uniform grid factors of actual frozen BBP heads (PROVED LOCAL)

This strengthens the finite-head complete-period experiment in PORTARUM PT-06 by an explicit infinite family and exact uniform-grid factor. It uses the full original zero-seeded U_B, including its first term (see #897 FRONTIER for the earlier clock/indexing warning). There is no appeal to prime density, random residues or independence of all prime orders.

**Theorem.** For every nonnegative integer S, there are infinitely many even m>=4 such that, for B=(3^m+7)/8, the periodic real orbit

    x_k^(B) = {16^k U_B}, k>=0,

over its full least period has a probability distribution which is a mixture of translated uniform grids of size 3^(S+1). Consequently all Fourier averages at integers h not divisible by 3^(S+1) vanish exactly, its star discrepancy from Haar is <=3^(-S-1), and normalized full Green energy is <=1/(12*3^(2(S+1))). Hence there is a sequence B→∞ of genuine frozen heads whose **complete-cycle real** laws converge to Haar.

Proof. Put e=m-S-1 and require e>=2. The reduced denominator M of U_B is odd, v3(M)=m by RT-01, and all prime divisors of M are <=3^m+5 since each of the original forces through B has denominators bounded by that number. We shall choose infinitely many even m so that no prime q!=3, q<=3^m+5, has q≡1 mod3^e.

Any such q has q=c*3^e+1 with 1<=c<=3^(S+1), since 3^e>5. The prime is odd (q>2) and c even. Pick e0>=2 with parity e0≡S+1 mod2. For each even c in that finite range, d_c=c*3^e0+1>1 is coprime to 3. Let A be the least common multiple of 2 and the multiplicative orders of 3 modulo all d_c. For e=e0+tA, t>=1, every candidate q=c*3^e+1 is divisible by d_c, strictly larger than d_c, hence composite. Then m=e+S+1 is even. This elementary congruence construction gives infinitely many m for each fixed S, irrespective of unknown shifted-prime distributions; no useful effective small-onset claim beyond the displayed progression.

Write M=3^m M' with gcd(3,M')=1. For each prime power q^v dividing M', ord_(q^v)(16) divides phi(q^v)=q^(v-1)(q-1). Since q!=3 and no such q≡1 mod3^e, the 3-valuation of this order is <=e-1. Therefore v3(ord_(M')(16))<=e-1. RT-01 gives ord_(3^m)(16)=3^(m-1), so the full period N=ord_M(16) has v3(N)=m-1. (The numerator of U_B is coprime to the reduced M, hence this really is the least period.)

Let D=N/3^(S+1). Then v3(D)=e-1, and D is a multiple of every order on M'. Thus the transformation k→k+D fixes **all other prime components of the actual rational phase**. Modulo 3^m it multiplies the leading unit by 16^D, which is 1 mod3^e but not mod3^(e+1), by LTE. Its subgroup has order 3^(m-e)=3^(S+1) and equals all units congruent to 1 mod3^e. Multiplication therefore visits all residues in one fixed unit coset modulo 3^e. Since the other components are fixed, CRT for the rational primary decomposition shows that the real phases of the D-step orbit are exactly a translated additive grid of size 3^(S+1). More explicitly, writing the rational phase as a/3^m+b/M' modulo 1, with 3 not dividing a, the other b/M' is fixed and a is replaced by every residue congruent to a mod3^e. This adds all increments t/3^(S+1) mod1. The complete period partitions into such subcycles. The Fourier and discrepancy bounds follow for each grid and its mixture; the Green bound follows by summing only frequencies divisible by its grid size. Choose S→∞ and m from its progression sufficiently large and increasing, yielding the cofinal complete-cycle result. QED.

Exact small source example: m=4, B=11, S=0. The only forbidden candidate q is 55, composite. Full Fraction replay gives reduced M=76784965817741472215925, period N=270270 and D=90090. Independent code computes the orders and checks that all nonternary components are fixed and the three real phase values are spaced by 1/3 mod1. This is an actual complete-period property of the literal head, not a toy product. Additional certificates (m,S)=(8,0),(12,0),(14,1),(14,2) check all forbidden candidate composites and the exact local subgroup, without constructing a huge full head period. At m=14,B=597872,S=2 there are thirteen candidates, each with an explicit proper divisor in receipt.json; the theorem therefore gives a 27-point exact grid factor in the true frozen real orbit. The m=14 computation is a local arithmetic certificate, not enumeration of its entire enormous period. No normality of pi has been established.

The theorem is a concrete example of an analytic truth (uniform-grid Fourier cancellation) that transfers from a native prime-power place to the real place specifically because an activated exact causal-algebraic rail fixes every other coordinate. This is stronger than the claim that arbitrary finite periodic heads often look uniform, but it concerns a frozen source and a complete multiplicative period.

## RT-04. Sharp logarithmic shadow horizon (PROVED LOCAL)

The genuine completed source is z_n={16^n alpha}, alpha=pi/16, U_B+T_B=16^B alpha. Freeze the arithmetic head at B as in RT-03. At lag d>=0 the completed phase minus the frozen phase is precisely 16^d T_B modulo 1; before taking fractional parts it is a positive real quantity. CF-03's beta bracket proves T_B~1/(64 B²), with positive tail and uniform upper bound T_n<=1/[(8n+1)(8n+2)]. For any fixed epsilon>0 and d<=(2-epsilon)log_16 B, the circular error is O(B^-epsilon), directly from this bound.

But set
    d_*=min{d>=0:16^d T_B>=1/32}.
For large B, d_*>0, and 1/32<=16^d_* T_B<1/2 by minimality. Thus the circular error is >=1/32, and
    d_*=2 log_16 B+O(1).
Even the true raw forced phase at B+d_* differs from that frozen phase by at least 1/32-T_(B+d_*)>=1/64 for all sufficiently large B. This is an actual source-specific macroscopic departure, not just a bound whose usefulness happens to expire. Later re-alignment may occur; no claim of permanent separation or positive-density divergence is made.

In RT-03, the free-grid stride D=N/3^(S+1) has v3(D)=m-S-2; in particular D>=3^(m-S-2). For fixed S and m→∞ this is of order at least B/3^(S+2), far greater than the logarithmic fidelity horizon. Even along a diagonal choice with m sufficiently larger than S this separation persists. Thus the exact frozen complete-period transport cannot simply be applied to consecutive clocks of the growing source by a uniform small perturbation argument. New forces matter on the time scale of the chosen rail. This is the mathematical place where an additional authenticated transport gate must operate.

The rational shadow RT-06 is stronger still: it can preserve all primary coordinates except one fixed odd prime q, and still have the RT-03 exact free-grid complete-period property on the same cofinal progression for sufficiently large e, because q^a adds at most v3(q-1) to the other-order valuation. It is nonnormal. So frozen full-cycle equidistribution and native selected Haar together do not force the selected real limit without the literal growing-source coupling. No claim that a true frozen head is an alternative solution of the original recurrence.
