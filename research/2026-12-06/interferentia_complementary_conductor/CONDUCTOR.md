# CC-03/05 — exact complementary conductor and residual cofactor dynamics

Pinned parent #708 682bb6e12ed00defcd406c5a1c79736757d9184a. Preserve original zero seed and fixed forcing P. Read-only donors #497 at 4383bd31340af700e312f13d7ef28af090c152d5 (original saturation), #499 at 4ff640637d18b8161599402f7c6ba23388a63652 (prime-Frobenius tap action), #504 at f3327bdce023fe3f68d4c5431b5a7c2b53dac2ed, #707 PF-01/03/04 and #708 MP-01–04. Not a new claim of the original 6n theorem.

## CC-03. The exact common lane denominator

Use Q=P-Z/2, with eight taps P=(4,0,0,-2,-1,-1,0,0), Q=(0,4,2,2,0,0,-1/2,0); Z=2(P-Q), I(Z)=0. For W=P,Q,Z, U_0^W=0 and U_n^W=16U_(n-1)^W+r_W(n). Both P and Q are 2-integral at every clock:
    r_P(n)=4/(8n-7)-1/(8n-3)-(3n-1)/((2n-1)(4n-1)),
    r_Q(n)=2/(4n-3)+2/(8n-5)+3n/((2n-1)(8n-1)).
These are exact rearrangements; the last Q term combines the two half-integer coefficient contributions. Z is also 2-integral.

Define L_P(n), L_Q(n) as LCMs of the odd parts of all active lane denominators through clock n, BEFORE any reduction of the weighted sums. All selected state denominators divide their respective envelopes. For an odd prime power q=p^k, the membership thresholds are:
    P: q=1 mod 4, q<=8n-3; q=3 mod 4, q<=4n-1.
    Q: q=3 mod 4, q<=8n-1; q=1 mod 4, q<=4n-3.
To see this, the odd-denominator lanes in P exhaust integers 1 mod4 through 8n-3, and its 4n-1 lane exhausts 3 mod4 through 4n-1. Its other odd-factor lane 2n-1 is smaller. If a prime power of the other residue class divides an odd active lane, its multiplier is >=3; that possibility lies below the direct 4n cutoff. The same proof exchanges residue classes for Q, whose 4n-3 lane exhausts 1 mod4. Thus
    G_n=gcd(L_P(n),L_Q(n))=lcm{j odd:1<=j<=4n-1},
    L_n=lcm(L_P(n),L_Q(n))=lcm{j odd:1<=j<=8n-1}.
The exclusive factors A_n=L_P/G_n and B_n=L_Q/G_n are coprime, including their prime powers (the common part G_n need not be coprime to A_n or B_n).

By classical fixed-modulus PNT in arithmetic progressions (theta(x;4,a)~x/2; e.g. Zeév Rudnick, Primes in arithmetic progressions: fixed modulus, section 2, https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf), higher prime-power contributions are o(n). Hence natural logarithms give
    log L_P=(6+o(1))n, log L_Q=(6+o(1))n,
    log G_n=(4+o(1))n, log L_n=(8+o(1))n,
    log A_n=log B_n+o(n)=(2+o(1))n.
These are exact envelope identities and asymptotic rates, not evidence of mixing.

## CC-04. Both actual paths saturate their conductor envelopes

Extend the #499 prime-Frobenius action to a partial prefix, and use positivity of the actual P and Q tap sums, rather than independent prime heuristics. Fix odd prime p>5 with p^2>8n. For j=1..8 let j_a(l) be the positive residue a*l mod8, a=p mod8, and chi=(2/p). For rational eight-tap vector w define
    (S_a w)_l=chi^l 2^((j_a(l)-l)/2) w_(j_a(l)).
The formula applies to the specified taps, for which j_a(l)-l is even. In this case S_1,S_5 fix P,Q, and S_3,S_7 exchange P,Q with minus sign. Direct substitution verifies all eight rows of each action.

Every p-primary injection up to n occurs at denominator mp<=8n, m<=floor(8n/p)=M, with source time t=ceil(mp/8). Put k=ceil(m/8), l=m-8(k-1), j=j_a(l). Euler's criterion gives 16^(t-k)=chi^l 2^((l-j)/2) mod p. This follows by writing 4(t-k)=[m(p-1)+l-j]/2. Therefore the *actual selected* residue is
    p U_n^w = 16^n sum_(m=1)^M (S_a w)_l 16^(-ceil(m/8))/m mod p.
Here pU_n is p-integral and every displayed denominator is invertible mod p. This is the original finite source contribution formula, not averaging over lifts. The rational prefix on the right is zero only if it contains no active taps: in every P octave, the first positive term 4/m exceeds the absolute sum of all three negative terms, which have later denominators and total coefficient magnitude 4. Q has three initial positive terms and only a later -1/2 term, so every active partial octave is positive. The transformed prefix is a positive P or Q prefix, up to a global sign.

For each fixed epsilon>0, when p>epsilon*n, M<=8/epsilon; the finitely many nonzero rational prefixes have bounded numerator/denominator prime divisors independent of n. Thus for all sufficiently large n, EVERY p>epsilon*n in the active envelope survives at depth one in the respective actual state. Let epsilon down to zero using PNT and the o(n) total weight of higher prime powers. This proves
    log den(U_n^P)=log L_P(n)-o(n), log den(U_n^Q)=log L_Q(n)-o(n).
Because both reduced denominators divide their envelopes, their gcd and lcm lose at most the sum of the two logarithmic losses (check primewise). Consequently their actual gcd has log (4+o(1))n and lcm has log (8+o(1))n. For fixed d>=1 the same rates hold for U_(n+d)^W-U_n^W: outside the O(d) newly injected denominator slots, for p>epsilon*n the surviving p-primary residue is multiplied by 16^d-1, nonzero outside a fixed finite set. The upper envelopes at n+d differ by only O_d(log n) in log. This extends the original #497 saturation argument to both paths and the joint conductor; it does not imply that any centered numerator is large or distributed. Finite cancellations are retained.

## CC-05. Exact affine common-cofactor fiber and its successor law

For any positive Lp,Lq let G=gcd(Lp,Lq), A=Lp/G, B=Lq/G and L=GAB. Given a compatible difference delta=x-y in Q/Z, x in (1/Lp)Z/Z and y in (1/Lq)Z/Z, write r=L*delta modulo L. If x=a/Lp, y=b/Lq, the compatibility equation is
    B a - A b = r mod L.
Since gcd(A,B)=1, x ranges over exactly
    x=alpha+k/G mod1, k=0,...,G-1,
    alpha=(r B^(-1) mod A)/Lp,
where the residue modulo 1 is zero when A=1. The y coordinate is then x-delta and belongs to the other lattice. The representative alpha lies in [0,1/G), so x in [0,1) has a unique k. This is a torsor for the shared lattice, not a product of independent prime choices.

Apply this at every actual source clock using Lp=L_P(n), Lq=L_Q(n). The exact signed null state gives delta_n=U_n^Z/2 mod1; do NOT divide a generic phase by 2 without a lift (odd denominator also makes the operation unique in these lattices). The anchor alpha_n is thus computable from the null path and the two lane envelopes, without an input of the selected P phase. Define k_n by frac(U_n^P)=alpha_n+k_n/G_n. The actual recurrence implies the rational number
    c_n=G_n[16 alpha_(n-1)+r_P(n)-alpha_n]
is an integer. Indeed substitute the two exact states modulo 1 and G_(n-1)|G_n; all other terms become integers. With G_0=1, alpha_0=k_0=0, the exact selected cofactor evolution is
    k_n = 16(G_n/G_(n-1)) k_(n-1) + c_n mod G_n,
using the representative 0<=k_n<G_n. A new common prime dividing G_n/G_(n-1) resets the inherited term modulo that prime; its actual injection c_n is still deterministic. The congruence and integer quotient are not chosen from an ensemble.

For the authentic P return phase at n, replace it with the common-coordinate cloud
    K_n = {k_(n+d)/G_(n+d)-k_n/G_n}.
Its circular displacement from {U_(n+d)^P-U_n^P} is <=2/G_n, since the unwrapped anchor error is bounded by the respective reciprocal conductors. In a shell [B,2B), use the original HARMONICA mesh H<=N<=B, not a newly invented clock. Since G_B=exp((4+o(1))B), the displacement is exponentially smaller than 1/H. MP-02/03 then imply the normalized charge and the entire critical-window limit transport to this cloud with O(1/log H) error, locally uniformly on fixed compact spectral sets. This is a lawful nonlinear observation quotient, not a fixed rational BBP rewrite. It removes the two exclusive conductor sectors from the residual state, reducing its logarithmic conductor scale from 6n to 4n at negligible phase cost, while retaining the discarded null-path anchor explicitly.

The missing selected estimate is now an all-shell upper bound on heavy arrivals for the actual k_n/G_n return cloud. The exact recurrence is an arithmetic reduction, NOT a bound on its solutions. In particular, do not infer cancellation from the cofactor having a smaller denominator or a reset modulo a prime. Both genuine paths and all their finite correlations remain dependent through the same null bridge.
