# RT-01–02 — Sparse selected ternary vacuum and quantitative native Green bound

## RT-01. A clean 3-power birth in the actual BBP source (PROVED LOCAL)

Use U_0=0 and U_n=16 U_(n-1)+r(n), where

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

The signed poles sum to the positive split in the canonical proof spine, and the reduced denominator is odd (combine the two even-denominator lanes, as in FD-08). For an even m>=4 put P=3^m, B=(P+7)/8, I=[B,2B). Because P≡1 mod8, the first pole at n=B is exactly P. The four lane denominator classes mod8 are 1,4,5,6. Through clock 2B-1, every denominator is <=2P+4. The only positive multiples of P in range are P and 2P, the latter ≡2 mod8, so exactly one pole denominator is divisible by P. No denominator divisible by 3^(m+1) occurs. Therefore P U_n is 3-integral throughout this horizon. Here Z_(3) is the ring of rationals with denominator prime to 3; reduce such rationals modulo 3^j by denominator inversion. This is not a real fractional-part reduction. Integer parts of U_n do not affect the residues for j<=m.

Prior to birth P U_n≡0 mod3. At B the only leading contribution is 4, so P U_B≡1 mod3. Thereafter multiplication by 16 (≡1 mod3) and all remaining impulses preserve it. In particular v3(U_n)=-m at every actual clock n in I, no random assumption.

Fix 1<=j<=m. Define Q=3^j, R=Q/3, L=3^(m-j+1), a_n=P U_n mod Q (least nonnegative residue), y_n=a_n/Q. For a pole denominator d with v3(d)=v<=m, its contribution to P r(n) modulo Q is c*3^(m-v)*(d/3^v)^(-1) mod Q, for signed pole coefficient c. It is zero when v<=m-j. Thus the only clocks where a nonzero impulse is possible are those for which a literal lane denominator is divisible by L. Each lane is a single residue class n mod L, since gcd(8,L)=1. For any interval of N consecutive clocks there are at most 4(N/L+1) possible impulses. On all other transitions
    a_(n+1)=16 a_n mod Q.
This is an exact sparse native instruction: to compute at the chosen aperture, list the four progressions of possible impulses, evaluate their true rational contributions, then jump between them by powers of 16. No giant global denominator, no pi digits, no source reweighting. The marked positive-channel boundary of #893 sums to the same literal r(n) at each clock; at this place we first combine signed/positive channels exactly before projecting. Do not assign independent probabilities to them or invert their separate even denominators on an odd grid without justification.

For k>=1 the elementary LTE identity is v3(16^k-1)=1+v3(k). Proof: 16=1+15 has v3(16-1)=1; a power not divisible by 3 preserves that valuation by binomial expansion; cubing z≡1 mod3 increases valuation of z-1 exactly one because z²+z+1≡3 mod9. Iteration proves the formula. Thus ord_Q(16)=R and the generated subgroup is exactly the R units congruent to 1 modulo 3. Every actual a_n lies in that coset. On each uninterrupted rotation, multiplication by 16 visits all R states once per cycle.

## RT-02. Selected native Haar limit, joint timing and Green bound (PROVED LOCAL)

Let mu be the empirical law of y_n on I, and nu the uniform law on the grid G={a/Q:a=1,4,...,Q-2}. Split I at every possible impulse *after* its first clock. The number of nonempty rotation blocks K satisfies K<=4B/L+5. Within each block of length t, its sequence consists of floor(t/R) full cycles and at most R-1 remaining points, even when the initial state changes arbitrarily between blocks. With total variation equal to half l1 on the finite grid, removing the incomplete parts gives

    TV(mu,nu) <= min(1, K(R-1)/B)
              <= min(1, (4B/L+5)(R-1)/B).

This is a selected-clock statement on the original zero-seeded BBP source, not a complete-period assumption for the full rational denominator, a Galois comparison, a replica sampler, or an approximation. It applies equally to any subinterval J⊂I of N consecutive clocks with bound (4N/L+5)(R-1)/N by the same proof. Uniform offset-grid star discrepancy is at most 1/R, hence D*(mu,Haar)<=TV(mu,nu)+1/R. Choose j=ceil(m/3), so Q and R are comparable to B^(1/3), L comparable to B^(2/3). Then

    D*(mu,Haar)=O(B^(-1/3)), TV(mu,nu)=O(B^(-1/3)).

All even m→∞, B=(3^m+7)/8; not a theorem for arbitrary B or every actual real clock. The grid resolution tends to infinity. In particular all fixed continuous tests and all fixed powers of 4y(1-y) have the Haar limits on this moving native coordinate. For the latter the Haar moments are 4^k(k!)²/(2k+1)!, and the error is O_k(B^-1/3) by bounded variation and interval discrepancy (or quantile/grid coupling). This is the native-place version of CF-06, not CF-06 applied to the real z_n.

**Clock-conditioned law.** For an integer q>=1 with gcd(q,3)=1, keep n mod q alongside a_n. On any clean block, their joint orbit traverses G×Z/q exactly once every qR steps by CRT. Its discrepancy from product uniform is bounded on I by K(qR-1)/B, and on J by (4N/L+5)(qR-1)/N. Thus for fixed q, or q=o(B^(1/3)) under this schedule, joint TV tends to zero. This uses a genuine marked chronological side-report, not an independently resampled time. q divisible by 3 is excluded: the clean rotations have order a power of 3, so clock phases can remain locked, and the product-cycle argument is false. A general side-report can be treated by the weighted estimate RT-05, not by replacing q with its alphabet size.

**Normalized Green energy.** For any circle law mu, use CF-05 normalization E(mu)=(4pi²)^(-1) sum_(h!=0)|muhat(h)|²/h², equivalently one-half the integrated periodic B_2 kernel. Let delta=TV(mu,nu). For h not divisible by R, nuhat(h)=0 and |muhat(h)|<=2delta. For h divisible by R, the modulus is exactly one (all points in the grid have that common character), in particular <=1. Using sum_(h!=0) h^-2=pi²/3,

    E(mu) <= (1/12)[4 delta²(1-R^-2)+R^-2]
          <= (1/12)(4 delta²+R^-2) = O(B^-2/3).

The base-16 primitive restriction is nonnegative and <= the full energy. Equivalently E_primitive=E(mu)-16^-2 E((T_16)_*mu); the Fourier decomposition proves this for arbitrary mu, without an orbit assumption. This is an unconditional selected bound on this declared native rail. It does not apply to the original completed real cloud.

Actual arithmetic controls: m=4,6,8,10,12,14; B=11,92,821,7382,66431,597872; j=2,2,3,4,4,5; R=3,3,9,27,27,81. The V8 sparse impulse/rotation count and literal residue stepping give 672,609 selected sample labels, with exact histogram/Green identities. Independent Python full Fraction recurrence for first three shells and dense literal local modular recurrence for last three match all exact marginal and n mod5 TV numerators. At B=597872, TV=23132/96855264, joint TV=458444/484276320, E=0.000012701640 (truncated). These are exact arithmetic controls of the formulas, not the basis for the universal proof. Full selected real normality is OPEN.

## Next discriminator

The theorem forces genuine Haar behavior in one native observation of the original source, but RT-05 shows exactly which coupled complement must be controlled to transfer it to a fixed real Weyl character. A direct arithmetic proof of that complement estimate would constitute progress toward TARGET PS. RT-06 supplies a countermodel to inferring it solely from these marginals. No physical heat or quantum randomness assumed.
