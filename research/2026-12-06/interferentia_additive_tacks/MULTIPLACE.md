# MP-01–05 — the 2/3/5 successor carrier, exact decimal boundary and the 37/73 shuffle

Authorial correction: retain more than one arithmetic object when converting between 2-adic, decimal and real coordinates, and keep the ternary 9-clock and 37/73 structure. Read-only donors #646 at a991aa8ada68f5fa9d18bbc6fb6aaf2da842b281 (BC-0–4), #713 at b076665f38d268712e7ab13324f5a0adcbed4f0c (RADIX, BOUNDARY, TOMOGRAPHY, LOGCLOCK, UNITS), #711 RANK/DESCENT. Do not confuse arithmetic residue, symbolic digit reversal, denominator principal parts and real value. Original recurrence and seed unchanged.

## MP-01. Exact natural-successor transport across three places

By inherited BC-3a/4 the literal zero-seeded four-pole states U_n lie in Z_2, and v_2(U_n-U_m)=v_2(n-m). Define the integer weighted-additive clock
    J_n=(16^n-1)/15=sum_(i=0)^(n-1)16^i, J_0=0, J_(n+1)=16J_n+1.
For p=3 or 5, 16-1 has p-valuation 1. For n>m the identity
    J_n-J_m=16^m(16^(n-m)-1)/15
and classical lifting the exponent give v_p(J_n-J_m)=v_p(n-m). For completeness, for odd p and p|a-1, binomial expansion gives v_p(a^p-1)=v_p(a-1)+1; for p not dividing k the geometric sum 1+...+a^(k-1) is k mod p. Factor n-m into its p-power and unit to get the valuation law. Thus each of the three coordinates U_n (p=2), J_n (p=3,5) induces a compatible permutation at every finite modulus. At 2 the same J is unsuitable: for n>m the valuation of J_n-J_m is 4m, not v_2(n-m).

For all integers a,b,c>=0, the map
    n -> (U_n mod 2^a, J_n mod 3^b, J_n mod 5^c)
depends only on n modulo D=2^a3^b5^c and is a bijection on the D classes. Proof: equality of output implies n-m divisible by each prime power, hence by D; conversely the valuations imply equality. Each consecutive complete length-D block therefore visits every residue tuple exactly once, including nonaligned starts. CRT identifies the product with Z/DZ. In the inverse limit the three compatible isometries give a measure-preserving conjugate of the additive successor on Z_2 x Z_3 x Z_5. This is a joint arithmetic address observer, not an assertion that the literal rational U_n is integral at 3 or 5.

For a=c=k,b=0 this gives a decimal address code exactly uniform on blocks of length 10^k. With b=2 it gives a joint decimal/nine-class permutation over blocks of length 9*10^k. This result is distinct from a base-10 digit law for pi. The two coordinates used in the decimal address are U and J, not two independent experiments or the 2- and 5-adic evaluations of U itself.

## MP-02. Correct arithmetic decimal conversion and the retained real winding

As inverse-limit rings Z_10 is canonically Z_2 x Z_5 by CRT. It is not a field, and a 2-adic number alone does not canonically specify its 5-adic coordinate. An exact diagonal rational does determine its other rational evaluations, but a finite residue observation need not. The real irrational endpoint is not identified with an element of Q_2 by an implicit continuous change of base.

Write any rational U=A/D in reduced terms, D>0. For the BBP states D is odd, but can have a 5-power factor. Put e=max(0,-v_5(U)), X=5^e U, so X belongs to both Z_2 and Z_5 (for U=0 set e=0). Its finite decimal arithmetic code is CRT(X mod 2^k,X mod 5^k), equivalently the residue of X modulo 10^k. Keep the scaling 5^e. This operation is not the real fractional-part map. For U_1=47/15, e=1 and X=47/3 has decimal residue 49 mod100, while frac U_1=2/15. The actual integer winding is 3.

If the original denominator D and the integer winding W=floor U are retained, the numerator a=A-DW lies in [0,D). Since A=(D/5^e)X, recover a modulo 10^k from the joint arithmetic code and W modulo 10^k. If 10^k>=D, the representative a in [0,D) is unique, hence the fractional part is recovered exactly. This is a finite rational reconstruction certificate, not a bound on W or on its selected statistics. For U of arbitrary height, finite residues alone are not sufficient: rational perturbations D0 j/L, for integer D0 equal to the product of any finitely specified moduli and L coprime to D0 arbitrarily large, preserve those congruences and are arbitrarily dense on the real circle. Additional height, denominator, and/or winding data is load-bearing.

## MP-03. Full primary decomposition and exact radix seam

For each prime power p^e exactly dividing D, set a_p=[A(D/p^e)^-1]_(p^e). In Q_p this is the residue of p^e U modulo p^e, with unit denominator. The full primary part is rho_p(U)=a_p/p^e in [0,1), or zero if v_p(U)>=0. The integer sum sum a_p(D/p^e) equals A mod D by CRT. Consequently
    frac U = frac(sum_(p|D) rho_p(U)),
    W=floor U=U-sum rho_p(U)+ell, ell=floor(sum rho_p(U)).
This is the classical direct-sum primary decomposition of Q/Z; the signed integer part U-sum rho_p is an integer, and ell is its real-place composition carry. Only finitely many components are nonzero at each finite clock. For U_1=47/15, rho_3=1/3,rho_5=4/5, sum=17/15, ell=1, frac U=2/15.

For any integer radix B>=2 and k>=1,
    floor(B^k frac U)
       =sum floor(B^k rho_p)-B^k ell+floor(sum frac(B^k rho_p)).
Every term is exact even on half-open bin boundaries. The last floor is the cross-primary seam and cannot be omitted. Multiplication by B at a primary component with p^e denominator rotates it if gcd(B,p)=1, and if v_p(B)>0 it lowers its remaining depth to max(e-k v_p(B),0) after k shifts. Thus at radix 10 the 5-primary fractional sector terminates after e shifts, at radix 9 the 3-primary sector after ceil(e/2). Those contributions to earlier integer digits must not be erased. For base 16 the odd primary sectors remain unit rotations of a fixed denominator (before actual BBP forcing changes the state).

The same formula applies to the retained cofactor k_n/G_n=(frac U_n-alpha_n) with the actual denominator envelope, retaining alpha_n as a separate real rational coordinate. If the denominator G is not reduced, some primary numerators are zero or nonunits; CRT still holds. Recovering just some primary parts does not determine the complementary cofactor. This is an exact decomposition of the real return too, applied to the rational U_(n+d)-U_n, with the established positive tail transport to the completed phase.

## MP-04. Ternary shuffle separates the actual 37/73 radix coordinates

#713 B3 gives, on the literal original clock 10<=n<=18, the exact congruence
    4*2701 U_n = 110*16^n mod 2701.
Both primes have occupied depth one on this interval. Let M=37*73=2701 and a_n=[M U_n]_M, where the rational denominator of M U_n is a unit modulo M. Then the combined real primary sector is exactly a_n/M=frac(rho_37(U_n)+rho_73(U_n)), and a_n=4^-1*110*16^n mod M. In particular it is a unit times the actual diagonal nine-cycle. It is not the full real fractional part: the other prime sectors remain.

Here is the precise cross-radix action (multiplication on units modulo M):
    b        ord_37(b)    ord_73(b)    ord_M(b)
    2             36           9          36
    3             18          12          36
    5             36          72          72
    9              9           6          18
    10             3           8          24
    16             9           9           9
These orders follow by the finite power tables, or the exact enumeration in the probe; M's order is the lcm. Put g=16 and H_p=<g mod p>. We have the explicit identities
    9 = g^4 mod37,
    9^2 = g^8 mod37, 9^2=g^3 mod73,
    9^2 g^-3 = (g^5,1) in CRT coordinates,
    9^9=(1,-1),   10^3=(1,51).
Since g^5 generates H_37, the first decoupled pair permits independent H_37 and H_73 rotations. The second pair adds the order-two sign at 73. The third adds an order-eight element at 73 (51=10^3), coprime in order to H_73; order 8 and order 9 generate all units there. The first coordinate of 9 and 10 lies in H_37. Hence the exact generated subgroups have sizes
    <16>: 9;
    <16,9>: 162 =9*18;
    <16,10>: 216=9*24 (their subgroups intersect trivially since H_73 has odd order 9 and 10 there has order 8);
    <16,9,10>: 648=9*72, equal to H_37 x (Z/73Z)^*;
    <2,9,10>: 2592=36*72, the entire product unit group.
The final assertion follows since 2 has order 36 at 37, 2^4=16, and the second coordinate can already be varied independently. The 9/10/16 observer operations leave an index-four sector at 37; retaining the 2-unit action fills it. This is a precise group-action meaning of the proposed shuffle, not a new physical BBP recurrence or an assumption of stochastic independence. The reverse decimal digits 37/73 are separate from actual signed/rotated hexadecimal repetends, as #713 RADIX already proves.

The J-clock mod 9 at n=0,...,8 is (0,1,8,3,4,2,6,7,5), a bijection, recovering the physical n mod9. In contrast 16^n mod9 has just three distinct tags (1,7,4). One needs exponent data at mod27 (or divide the difference by 15 to retain J mod9) to decode the full nine-clock via the valuation identity. The #713 two 37-point seed scans using shift 1/9 still separate the paired lag classes; that is a different, conditional tomography instrument using two measurements, not a claim that the shift tag alone encodes n mod9.

## MP-05. The precise remaining joint-real estimate

Let S be any finite prime set, x_n=frac U_n, and let L_n=sum_(p outside S)rho_p(U_n) with primary sum understood modulo one. Then for each integer h,
    exp(2 pi i h x_n)=exp(2 pi i h sum_(p in S)rho_p(U_n)) exp(2 pi i h L_n).
A grouped mean over the actual indices is an exact weighted sum of conditional residual phase means, using a joint label containing the clock address and the retained primary components. Uniform address counts do not fix these signed conditional means. The corresponding formula applies to the cofactor and returns. The #713 leading-unit logarithmic distributions are not all primary digits and are under a logarithmic sampling law, not HARMONICA natural shells. No substitution of logarithmic density for the required all-shell bound, or free group-action average for the actual diagonal trajectory, is justified. PROTECTED_RIVALS gives a stronger negative control even retaining every primary component at 3,5,37,73 together with all shared tacks and the 2-adic isometry. The exact full mixed angular/radial source coupling remains indispensable.

The 2/3/5 code and the primary sum are different, compatible parts of a larger rational observer. This is a source-faithful transport refinement; the real Weyl averages, R0 and base-16 normality remain open.
