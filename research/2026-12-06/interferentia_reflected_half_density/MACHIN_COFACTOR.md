# RHF-06–08 — exact odd-sector Machin paths and a reduced common conductor

Retain original BBP zero seed, the two genuine P,Q charts and the null path. Use #710 SL-03 finite decimation; #709 CC-03/05 actual common lattice and affine cofactor; #708 MP-02/03 finite entropy transport. No replacement of the canonical recurrence.

## RHF-06. Derive Machin from the denominator-sector composition

The normalized coefficients v_A(m)=8 sin(pi m/4) and v_Y(m)=8 cos(pi m/4)-4(1+(-1)^m) follow by the eight-entry table. Thus expanding log(1-z exp(i pi/4)) in |z|<1 (the angle is specified by the algebraic root (1+i)/sqrt2), or differentiating the rational generating functions and fixing value zero at t=0, yields
    F_A(1,rho t)=8 atan[t/(2-t)],
    F_Y(1,rho t)=4 log[(2-t^2)/(t^2-2t+2)],
where rho=1/sqrt2 and the displayed real branches suffice for t in [-1,1].
For odd q let chi2=(2/q), chi4=chi_-4(q), chi8minus=chi2 chi4. The actual q-divisor extraction D_q F_A=chi4 q^-1 F_A(1,chi2 z^q); D_q F_Y=q^-1 F_Y(1,chi2 z^q). These follow from the normalized lane action. In particular at q=3,z=rho the transformed t is -1/2, giving
    D_3 F_A=(8/3) atan(1/5), D_3 F_Y=(4/3) log(7/13).
The identity (5+i)^4/(1+i)=478+2i on the continuous positive-quadrant branch yields 4 atan(1/5)-atan(1/239)=pi/4. E_(3,n)=16^n times the sum of the genuine A prefix terms with denominator divisible by 3, so 6 E_(3,infty) in normalized endpoint units equals atan(1/5). No pi digit input. The angular and radial decimations are distinct; do not erase the nonzero radial contribution.

## RHF-07. Arbitrarily small fixed odd-sector conductor rate

For every fixed odd q>=3, set b_q=2^((q+1)/2)-chi2>=2^(q/2) and beta=atan(1/b_q)>0. At z=rho, the signed angular sector is exactly (8/q) chi8minus beta. Pick an integer m such that |pi/4-m beta|<=beta, via exact Gaussian integer powers (b_q+i)^m. Start in the first quadrant and take the first power crossing its diagonal, compare the absolute rational residual tangent before and after crossing. The chosen power stays in the first quadrant; nearest residual is at most beta. This procedure terminates by the angle addition law, without numerical pi as an oracle. With a+ic the selected Gaussian power, r=(a-c)/(a+c) has |r|<=1/b_q, and on the branch |pi/4-m beta|<=beta the exact identity is
    pi/16=(m/4) beta+(1/4)atan r.
For q=3 the nearest rule gives m=4,r=-1/239.

Define E_(q,n)=16^n sum_(j<=8n,q|j) 16^-ceil(j/8) A_(j mod8)/j using positive residue 1..8, with E_(q,0)=0. Let J_n>=1 be minimal with b_q^(2J_n+1)>=16^n. Set a_J(r)=sum_(j=0)^(J-1) (-1)^j r^(2j+1)/(2j+1). Construct the genuine hybrid
    W_(q,n)=(m q chi8minus/2) E_(q,n)+(16^n/4) a_(J_n)(r), n>=1.
The endpoint equality above and SL-03 give W_(q,n)=16^n pi/16+O_q(1/n): the E tail after scaling by 16^n is bounded by sum |A_j|/[15(8n+1)] (sum geometric complete octaves, even if the filter omits terms); the atan error after scaling is <=1/[4(2J_n+1)]=O_q(1/n) by alternating remainder. Fixed q is essential; constants include m and the full rational residual height. For q=3 one can use the faster denominator 239 in the actual atan bound instead of b_3=5; the earlier cofactor_probe does so.

Write l_(q,n)=lcm of positive odd integers <=floor(8n/q), with empty LCM 1; let r=a_r/b_r in lowest terms. For all sufficiently large n, 2J_n-1 <=floor(8n/q), since minimality gives b_q^(2J_n-1)<16^n when J_n>1, and log b_q>=q log2/2. When J_n=1, the only index is 1, dividing any LCM including empty LCM. Every hybrid denominator divides
    H_(q,n)=4 l_(q,n) b_r^(2J_n-1).
Indeed cancel q in the E terms; A has no valuation-two or higher even-address taps, and all rational coefficient denominators plus residual powers of 2 cost at most 4 in (m/2) A/k. The atan denominators are odd indices times b_r powers; 16^n/4 is integral. This envelope is monotone by divisibility. No claim that the reduced hybrid denominator equals the envelope.

From #709, the pair lattice intersection G_n=lcm odd j<=4n-1. For q>=3, l_(q,n)|G_n. Thus the new triple intersection G_(q,n)=gcd(G_n,H_(q,n)) is nested by divisibility, and
    l_(q,n)|G_(q,n)|G_n,
    G_(q,n)/l_(q,n) divides b_r^(2J_n-1).
The additional factors only use the fixed primes dividing b_r, and their log total is O_q(log n) because each valuation in G_n is at most log(4n)/log p. The classical prime number theorem for the odd LCM gives
    log G_(q,n)=(8/q+o(1))n.
This generalizes the special q=3 rate 8/3 rather than 4 for the two-chart intersection and 6 for the original P envelope. It holds for every FIXED odd q, including composite odd divisors. For any epsilon>0 choose a fixed q with 8/q<epsilon. No uniform growing-q theorem or computational complexity improvement follows.

## RHF-08. Exact residual orbit and critical-window transport; where the information went

The three rational states U_n^P,U_n^Q,W_(q,n) agree in completed limit after multiplying by 16^-n; retain their actual finite differences delta_PQ and delta_PW as exact rationals, not merely their small Archimedean error. Their denominators divide L_P,L_Q,H. Apply #709 CC-05 twice: first the coset alpha_PQ+(1/G_n)Z mod1 determined by delta_PQ; then intersect this with delta_PW+(1/H)Z mod1. Subtract alpha_PQ in the second intersection, use the same Bezout anchor formula, add the two anchors, and reduce modulo 1/G_(q,n). Compatibility is guaranteed by the actual U_n^P. The unique representative alpha_n lies in [0,1/G_(q,n)). We have
    frac U_n^P=alpha_n+k_n/G_(q,n), 0<=k_n<G_(q,n).
As in CC-05, with initial G=1,alpha=k=0, the injection c_n=G_(q,n)(16 alpha_(n-1)+r_P(n)-alpha_n) is an integer and
    k_n =16 (G_(q,n)/G_(q,n-1)) k_(n-1)+c_n mod G_(q,n).
This is an exact affine successor with all source offsets retained. The old cofactor projection can therefore be refined repeatedly using genuine period computations rather than arbitrary source fingerprints.

For fixed d, the return cloud {k_(n+d)/G_(q,n+d)-k_n/G_(q,n)} differs in circle distance from the original raw P return by <=2/G_(q,n). Because its exponential rate 8/q is positive for every fixed q, this displacement is negligible at original HARMONICA mesh H<=B. MP-02/03 imply identical limiting normalized charge and critical-window field on compact spectral sets. This reduction uses the original chronology and common partition; no independent trials or gauge randomization.
The retained alpha_n is essential: evaluating the exact chart differences can already require the whole original arithmetic. The small residual conductor does NOT bound the real winding, total information cost, or computational complexity, nor does it imply normality. In the extreme case of coprime compatible lattices the cofactor can be trivial while the anchor encodes the whole answer. The next real proof obligation is an all-shell bound on heavy arrivals for the ACTUAL selected residual numerator using its paid injection c_n; no assertion that smaller modulus alone yields cancellation.
