# Arithmetic — original BBP signed Green transport and first-birth capacity

Retain d>=1 fixed, original four signed poles
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), n>=1,
    U_0=0, U_n=16U_(n-1)+r(n),
    T_n=sum_(k>=1)16^-k r(n+k), U_n+T_n=16^n pi/16.
The BBP identity is an imported classical source fact. Set D_n=U_(n+d)-U_n (unwrapped), V_n=frac D_n, H_n=T_n-T_(n+d), R_n=frac(D_n-H_n). Distinguish the integer common denominator D from the indexed difference D_n.

## SQ-08. Signed Green double-difference transport (DISCLOSED)
The genuine source has Q(t)=4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4), 0<Q(t)<=15(1-t) on (0,1). The moment identity for r(n) and geometric summation give T_n=int_0^1 t^(8n) Q(t)/(16-t^8) dt. Thus for i<j,
    0 < H_i-H_j
      = int t^(8i)(1-t^(8d))(1-t^(8(j-i)))Q(t)/(16-t^8) dt
      <= 384 d(j-i)/[(8i+1)(8i+2)(8i+3)(8i+4)].
Indeed 1-t^k<=k(1-t), denominator>=15, and int t^(8i)(1-t)^3=6/product_(k=1)^4(8i+k). The same computation with one difference gives
    0<H_i<=16d/[(8i+1)(8i+2)(8i+3)].
These are source-specific signed estimates, improving the prior O(B^-2) individual Green bound to O_d(B^-3) for fixed return lag, with O_d(|j-i| B^-4) pair difference. No assumption of digit distribution.

For N consecutive p-spaced times in I_B, average over all ordered pairs:
    eps=384 d p (N^2-1)/(3N product_(k=1)^4(8B+k)),
    (1/N^2) sum |H_i-H_j| <= eps.
This uses the exact mean spacing p(N^2-1)/(3N). Hence |J_(B,m)^raw-J_(B,m)^R|<=K_m eps by tent Lipschitz continuity. Exact stride recurrence:
    D_(n+p)=b D_n+Gamma_n,
    Gamma_n=sum_(k=1)^p16^(p-k)[r(n+d+k)-r(n+k)]
           =H_(n+p)-bH_n.
For i<j, Gamma_i<Gamma_j<0 and |Gamma_i-Gamma_j|<=b(H_i-H_j): the integral difference decreases when both indices advance. Thus
    |F_(B,m)^raw+J_(B,m+1)^raw-J_(B,m)^raw| <= 2/N + K_m b eps.
Proof: the left expression is the difference between tent means of multiplication-by-b raw points and original raw points. Compare the first with shifted original chronological points using the actual Gamma differences, then compare shifted versus unshifted product measures by TV<=2/N. This retains exact endpoint cost, no iid hypothesis. The finite normalized quotient error is at most K_m times this bound (J>=1/K_m). For fixed p,d,m all errors vanish. No unconditional moving-scale estimate, signed gap saving or control of the portal mass obtained from this bound.

## SQ-09. Genuine far-pair first-birth prime witnesses (DISCLOSED, classical PNT-AP input)
Let B<=i<j<2B. Let P(i,j) be the product of primes l with
    8(i+d)<l<=8(j+d)-7, l=1 mod 4, l not dividing 16^d-1.
Since l>4(j+d), 2l>8(j+d); among the four actual source denominators through time j+d, l can occur only once, as a denominator equal to l in one of the two odd poles. For l=1 mod8, t=(l+7)/8 and coefficient c=4; for l=5 mod8, t=(l+3)/8 and c=-1. Then i+d<t<=j+d. Every other contribution is l-integral, so
    l(D_j-D_i) mod l
      = c 16^(j+d-t) - 1_(t<=j) c 16^(j-t) mod l !=0.
The indicator term is omitted entirely when t>j (no negative exponent evaluation needed). If t<=j the expression factors into c16^(j-t)(16^d-1), nonzero by hypothesis. Thus v_l(D_j-D_i)=-1, also after subtracting any rational with denominator a power of two, or any integer. The reduced denominator is divisible by P(i,j). The same statement holds for an integral rational seed with denominator avoiding these primes; literal zero is retained here. This uses actual first-pole/source coefficients, not independent primes.

Classical prime number theorem in fixed arithmetic progressions gives theta(x;4,1)=x/2+o(x) (e.g. Iwaniec–Kowalski, Analytic Number Theory, prime number theorem in arithmetic progressions; or https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf). Uniformly in the indicated shell endpoints for fixed d,
    log P(i,j)=4(j-i)+o(B).
Subtract the two theta values; exclude only finitely many prime divisors of the fixed 16^d-1. In particular every gap >=eta B for fixed eta>0 has exponentially growing denominator product for sufficiently large B. An exact collision V_i=V_j is then impossible, since the difference cannot be integral. For a fixed stratum, equal-value classes have diameter o(B) uniformly; class occupancy is o(N). Consequently the all-pair EXACT collision mass nu_B^raw({0})=sum_classes (occupancy/N)^2 tends to zero. This is an unconditional selected-source structural theorem, not a bound on pairs within a fixed positive radius. It extends the older first-birth denominator mechanism (SCE-05 and the cofactor dossiers) to actual pairs of return defects; no priority claim.

## SQ-10. Portal numerator quotient and its remaining capacity debt (DISCLOSED identity / OPEN estimate)
For each pair take any common denominator D for all source terms through j+d with exactly one l factor for these first births, e.g. the lcm of reduced denominators. Let A=D(D_j-D_i), an integer (reduce modulo D only for phase). The signed integer portal numerator for a candidate branch k is N_k=b A-kD; the circle transport permits any integer k, retaining its carry. For each first-birth prime l, N_k mod l is b(D/l)[l(D_j-D_i) mod l], independent of k and nonzero. CRT determines the residue rho modulo P(i,j). A portal of refinement m satisfies |N_k|<=D/(2b^m), and the scaled weight equals (1-2b^m |N_k|/D)_+. k nearest to bA/D is unique except ties, with zero weight at the m=0 ties. Noncentral portals are k not congruent to 0 mod b. The central branch and ALL noncentral portals share the same prime-birth residue; it cannot alone estimate their relative masses. Writing N_k=rho+P(i,j) L_k, the possible integers in this strip of that residue number at most floor(D/(b^m P(i,j)))+1. This counts allowed NUMERATORS for a specified pair/denominator, not actual pairs, not probabilities, and not a selected-source upper bound. The quotient L_k contains unpaid complementary numerator/carry information.

A much sharper finite asymptotic question is now possible: prove that the actual signed carry-weighted sum of central-versus-noncentral portal weights gives G_(B,0)=o(1), not simply that each pair satisfies many local congruences. Pay the actual joint distribution of rho,L_k,k across the original chronology; do not replace the remaining quotient by a random uniform residue or infer real dispersion from p-adic noncoincidence.

**Hostile controls:** exact noncollision does NOT imply atom-free limiting measure. The same-forcing real cancel seed s=-pi/16 gives U_n(s)=-T_n, D_n(s)=H_n strictly decreasing positive and tending to zero. Eventually all V_n distinct on each shell, so exact collision mass is only 1/N, yet mu_B->delta_0, alpha=1, G_0=b-1. This seed is real, not in the rational p-integral class of SQ-09. A separate rational grid of distinct points converging to 0 proves the same topological obstruction without seed. The rational seed 1/16 aliases real phases after n>=1; exact original selector remains an independent passport. The prime-birth theorem supplies genuine arithmetic structure and does not identify the missing fixed-scale distribution. No claim of R0 or pi normality.
