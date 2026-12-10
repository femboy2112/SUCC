# EG-01–04 — The retained evaluation germ and the genuine prime jet register

Additive child of #754 at 957a2edd10d1564aaa8ec402e361a5a383130c44. The author proposes that a scalar observation truncates accessible computational history, leaving a possible J*0 degree of freedom, and that the native BBP boundary arrows should connect to actual Euler continuation. Reuse #710 SL-05–07's typed oriented germ and Gamma successor, #705 ZS-03/04, #751 HG, #753 CP, #754 DA, and read-only #755 at 59131b10ef8db429aa2db15cd823d1efc160d578. The canonical four-pole recurrence, literal seed and main are unchanged.

## EG-01. Evaluation is a quotient, not annihilation of the form

For the local ring O of holomorphic germs at z0, write t=z-z0, m=t O. Evaluation is the ring map O -> C, with kernel m. The first differential is the class in m/m², and the order-K jet is O/m^(K+1). A zero scalar may carry a nonzero class in m/m²; the former alone cannot determine the latter. For f(z0)=0 and g with simple pole at z0, the product fg can be holomorphic and (fg)(z0)=f'(z0) Res(g,z0). There is no multiplication of literal zero by infinity in this identity. The type of the operand changes when one passes from a germ to its value. More generally the finite part of a product with a pole of order d uses jet coefficients through order d, not merely the value.

This is a precise J*0 mechanism, consistent with #710 SL-07's Cayley germ, without identifying every instance of the symbol J or asserting nonzero scalar J times zero. A later probe may separate two germs in the same evaluation fiber. It need not do so: a constant form has zero derivative, and if all accessible future observations factor through the scalar, the forgotten distinctions remain inaccessible. The observer may retain its entire germ and thus incur no such loss. An unrestricted 'carrier supports all mathematical truths' premise does not entail that an effective observer can decide every target, nor that current probes suffice to prove normality. The operational requirement is a named separating access path and its cost. The remainder of this packet supplies such paths on the actual BBP grammar.

## EG-02. An actual entire comparison family with a special value -1

Let b=16, w=(4,-2,-1,-1), c=(7,4,3,2), d=8-c=(1,4,5,6). For complex z let
    r_z(n)=sum_i w_i (8n-c_i)^(-z),
    U_0(z)=0, U_n(z)=b U_(n-1)(z)+r_z(n),
    X(z)=sum_(n>=1) b^-n r_z(n).
Use the positive real logarithms of all denominator addresses. For z in a compact set, r_z and each fixed derivative grow at most polynomially in n times powers of log n. The weighted series and its derivatives converge locally uniformly; X is entire. At z=1 this is precisely the original source and X(1)=pi/16. The other z are comparison forms, not alternative executions of canonical BBP.

At z=0 all forces vanish. At z=-1 the weighted address sum is -15 at every clock, so
    U_n(-1)=1-b^n, X(-1)=-15/(b-1)=-1.
The completed phase b^n X(-1) is an integer. This is an ORDINARY convergent weighted series, not zeta(-1). The unweighted R(z)=sum r_z(n) has a different continued value at -1, as in #705 and EULER_SEAM.md. In a general radial weighting b^-n the same local arithmetic gives X_b(-1)=-15/(b-1), emphasizing the native radix normalization.

The derivative U_n'(-1) is positive for n>=1: the function a log a strictly increases for a>=1, the first address is strictly smallest, and the other three negative weights sum to -4. The derivative X'(-1)>0 by the same argument and convergence. Thus the phase readout F_n(z)=exp(2 pi i U_n(z)) has F_n(-1)=1 but F_n'(-1)=2 pi i U_n'(-1) nonzero. The germ F_n-1 lies in m but not m². This is an actual retained-zero source example, not merely an arbitrary dual-number formalism.

## EG-03. Exact logarithmic jets transduce the original prime arithmetic

For every integer m>=0 put
    J_(n,m)=exp(-partial_z U_n(-m)).
For the literal finite address list a=8t-c_i at t<=n, define C_a=w_i b^(n-t). Then
    J_(n,m)=prod_a a^(C_a a^m) in Q_(>0),
    V_(n,p,m)=v_p(J_(n,m))=sum_a C_a v_p(a) a^m.     (EG-1)
The notation Q_(>0) means positive rationals, not a local field. All powers in this product are integers, possibly negative. The exponent register is the useful exact finite representation; there is no need to expand the gigantic numerator and denominator. It obeys a multiplicative chronological recurrence
    J_(n+1,m)=J_(n,m)^b prod_i (8(n+1)-c_i)^[w_i (8(n+1)-c_i)^m].
Hence V updates by the same radix carry *before* rational division. Ratios J_(l,m)/J_(n,m) retain the actual lag coefficients; ratios J_(l,m)/J_(n,m)^(b^(l-n)) retain just the fresh injections. These are distinct chronological observations.

At a prime p>4n occurring as an active odd address p in the first n clocks, it is the only p-divisible address, and has exponent one. If its birth is t and weight w, then
    V_(n,p,1)=p w b^(n-t),
    p U_n(1) = V_(n,p,1)/p mod p,                 (EG-2)
in the local p-integral congruence. The p-primary fraction of U_n(1) is [V_(n,p,1)/p]_p/p. In particular a prime p>max(4l,8n) at an active address in the later state l supplies the same primary fraction of U_l(1)-U_n(1) using the -1 jet of J_(l,1)/J_(n,1). This explicitly welds the negative-order evaluation germ to the actual fresh CRT port of TARGET PS. It is not a random prime sample and no independence of real residues follows.

**All-prime finite recovery theorem.** For a fixed prime p and finite clock n, let A_p be the set of p-divisible active addresses, of size d_p<=floor(8n/p). Given the source-address list and the exact valuation jets V_(n,p,m) for 0<=m<d_p, reconstruct every C_a on A_p by Vandermonde inversion. In detail let L_a(X)=prod_(b in A_p,b!=a)(X-b)/(a-b), where this dummy address b is not the radix. Then
    C_a v_p(a)=sum_(m<d_p) [X^m] L_a(X) V_(n,p,m).
Thus the exact sum of C_a/a over p-divisible addresses is recovered, and the omitted addresses are p-integral. If the recovered local fraction is u/d in lowest terms and p^e||d, its canonical primary is [u (d/p^e)^(-1)]_(p^e)/p^e (zero when e=0). The sum of these primary fractions over the finite prime list equals U_n(1) mod1 by ordinary CRT. The same linear formula recovers actual lag primary fractions using the valuation difference of the two registers with a common address list. This is an exact finite observer map from the negative exponent jet bank to the original fractional arithmetic. The theorem is source-sensitive in its address list and does not pretend a scalar -1 supplies that list. The first -1 derivative alone is sufficient only for the specified singleton prime port (or another independently proved injective port). For a prime with multiple addresses the stated finite bank pays for them.

Each integer exponent has bit length O(n+(m+1) log(n+1)) for fixed source weights, by geometric summation and v_p(a)<=log_2(8n). But inferring the exponent register from an approximate real derivative is NOT a cheap evaluation. Linear independence of log p over Q follows from unique factorization and implies uniqueness for exact rational log-linear combinations. For distinct candidate products A/B the elementary separation |log(A/B)|>=1/max(A,B) follows by integrating 1/t between A and B. A height upper bound on both integers gives a (possibly extraordinarily small) sufficient resolution; this is not an efficient decoder or a necessary precision lower bound. The paper and tests use symbolic prime exponents, not guessed factorizations from floating logarithms.

## EG-04. Finite germ access versus all-order continuation

For any K>=0, set
    M_K(z)=(5^(-z)-1)(5^(-z)-5)^(K+1).
It has zero at z=0 and a zero of order K+1 at z=-1, but M_K(1)!=0. Expanding in 5^(-z) gives integral coefficients at the addresses 1,5,25,...,5^(K+2), each in the original ACTIVE odd residue lanes 1 or 5 mod8. Adding this finite exponential polynomial to a finite weighted observation changes its exponent-one value while preserving its first K jets at -1 and its value at 0. This changes actual scalar coefficients; it is NOT a rival satisfying the literal four-pole coefficient schedule or the zero-seeded source contract. It shows why finite evaluations, even with the same address-support type, cannot justify an unspecified general descent theorem.

All derivatives at one point determine an entire function. For finite U_n there is also a paid real Taylor transport from -1 to 1:
    |U_n(1)-sum_(j=0)^K 2^j U_n^((j))(-1)/j!|
      <= [64n (b^n-1)/15] (2 log(8n))^(K+1)/(K+1)!    (EG-3)
for n>=1. For each a, expand a exp(-2 log a); Taylor's integral remainder is bounded by a(2 log a)^(K+1)/(K+1)! since the derivative of exp(-x) has modulus<=1 on the positive segment. Sum absolute weights. Stirling's formula shows that K=ceil((log b+eta)n/log n) for any fixed eta>0 makes this absolute bound exponentially small as n->infinity (at most exp(-(eta-o(1))n)). This pays a sufficient unwrapped accuracy budget, not necessity or cost of computing derivatives. The homogeneous seed is still selected by the original source passport. Exact point values or any fixed finite jet cannot be substituted for this growing precision proof.

There is no general implication that a form evaluating to -1 participates in the prime Euler product. One must authenticate the analytic family, its domain, and the source/path maps. EG-1/2 and the explicit shifted zeta expansion below are two such source-attested links, not an unrestricted causal assertion. TARGET PS remains open.

