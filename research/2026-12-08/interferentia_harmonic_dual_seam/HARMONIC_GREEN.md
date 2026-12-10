# HG-01–04 — harmonic conductor, two-place Pascal Green seam and reflection

Base Main XXVII a050f794e65363fd52d619068240e853390bd98a (#750). The author's intuition links the finite harmonic clock to the infinite analytic place and a reflected computational direction. Read #704 HA-06, #570 BGEM, #369 TGH, #440 U2–6, #646 BC-1–4, #744 MH-01–03, #748 TF-01–05, #747 LC-01–04, and the canonical proof spine. The literal BBP source and zero seed are unchanged. This packet joins known identities in a new two-place instrument; it does not prove normality.

## HG-01. The harmonic accumulator actually has the chronological conductor

Use H_n for LC-04's integer conductor, and h_N=sum_(j=1)^N 1/j for ordinary harmonic numbers. The odd-address accumulator
    A_n=sum_(j=1)^n 1/(2j-1)=h_(2n)-(1/2)h_n
has EXACT cumulative denominator envelope
    lcm_(1<=j<=n) den A_j = lcm(1,3,...,2n-1).
Proof: each A_j has denominator dividing the right side; conversely its consecutive difference is 1/(2j-1), whose denominator divides lcm(den A_j, den A_(j-1)), with A_0=0. Thus H_n equals this envelope after the initial factor 3 is included (already present for n>=2). This is more than a resemblance of notation: the same odd-address increments generate the common chronological lattice. It is NOT the claim that the BBP cofactor k_n is the numerator of A_n.

Moreover log den A_n=(2+o(1))n. For fixed epsilon>0 and sufficiently large n, every odd prime p in (epsilon*n,2n-1] exceeds sqrt(2n); its only nonintegral contributions are 1/p times sum of 1/m over odd m<=floor((2n-1)/p). The latter belongs to a finite bank of strictly positive rational numbers with bounded numerators and denominators depending only on epsilon. Thus all these large p occur in the reduced denominator to exponent one. PNT gives log den A_n >= (2-epsilon+o(1))n; upper bound is the envelope by PNT. Send epsilon to zero. Individual exceptional small primes need not survive.

At the real place Euler–Maclaurin's harmonic expansion gives
    A_n = (1/2)log n + log 2 + gamma/2 + 1/(48n²)+O(n^-4).
Indeed h_N=log N+gamma+1/(2N)-1/(12N²)+O(N^-4). The 1/n terms cancel. Equivalently 2A_n-log n-2log 2 -> gamma. Thus the actual chronological denominator lattice has an explicit finite harmonic trace and real logarithmic finite part. This does not identify its real harmonic asymptotic with the distribution of k_n/H_n.

The source itself has the exact signed digamma sum of #704 HA-06:
    sum_(j=1)^N r(j) = (1/8) sum_i w_i [psi(N+a_i)-psi(a_i)],
    w=(4,-2,-1,-1), a=(1/8,1/2,5/8,3/4).
The common Euler constant and log N cancel in the four-pole sum. We also have an exact bridge to the *future tail* T_n: for every 0<=a<c,
    15 sum_(n=a)^(c-1) T_n = sum_(j=a+1)^c r(j)+T_c-T_a.    (HG-1)
Proof: 16T_n-T_(n+1)=r(n+1); sum. Thus all lag-tail cumulative center budgets are finite digamma differences plus paid boundary terms. HA-06 already evaluates the total forcing sum; no new claim about gamma's irrationality or a proof of mixing from the harmonic trace.

## HG-02. One rational sequence of approximants has two distinct limits

Let b=16, x=pi/16, U_0=0, U_n=bU_(n-1)+r(n), T_n=sum_(j>=1)b^-j r(n+j), so U_n+T_n=b^n x. For a positive INTEGER step s let E_s advance n by s, Delta_s=E_s-I, q_s=b^s-1, and use the actual block forcing
    f_s(n)=sum_(i=1)^s b^(s-i) r(n+i)=U_(n+s)-b^s U_n.
Define the finite rational future-Pascal approximation, K>=1,
    P_(n,s,K)=sum_(j=0)^(K-1) Delta_s^j f_s(n)/q_s^(j+1).
This is the shifted block variant of #440 U5; #731 uses the one-step real form. The exact telescope gives
    U_n+P_(n,s,K)=Delta_s^K U_n/q_s^K =: C_(n,s,K).     (HG-2)
Indeed f_s=(Delta_s-q_s)U. No limiting rearrangement is required for HG-2.

Real side: R(t)=(4-2t³-t⁴-t⁵)/(16-t⁸), T_n=int_0^1 t^(8n)R(t)dt, with 0<R(t)<=1-t for 0<t<1. The mixed tail identity of MH-02 gives
    C_(n,s,K)=b^n x + (-1)^(K+1) J_(n;s,...,s)/q_s^K,
    J_(n;a_1,...,a_m)=int t^(8n) R(t) prod_i(1-t^(8a_i))dt.
In particular P_(n,s,K)->T_n in R, with exact alternating remainder sign (-1)^K for T_n-P, and
    |T_n-P| <= min(T_n, (K+1)! (8s)^K /prod_(j=1)^(K+2)(8n+j))/q_s^K.  (HG-3)
This applies for all integer K>=1, not merely fixed-order asymptotics. The bound follows by 1-t^(8s)<=8s(1-t) and the beta integral. For fixed s and K and n->infinity, the beta upper bound is asymptotically sharp by the source endpoint behavior R(t)/(1-t)->1.

Binary side: #646 BC-3a identifies U_n=F(n) on the restricted analytic 2-adic source clock F(t)=sum_(j>=0) b^j r(t-j). #744 MH-01 proves that its Taylor coefficient of degree i at EVERY t in Z_2 has valuation i-1 for i>=1. We strengthen the repeated-step part: for any nonzero s in Z_2 (in particular any positive integer, odd or even), any K>=1,
    v2(Delta_s^K F(t))=K-1+v2(K!)+K v2(s).            (HG-4)
Proof: the finite difference of (s j)^l in the local Taylor expansion vanishes for l<K and equals s^l K! S(l,K) for l>=K, with S(l,K) a Stirling number of the second kind (integer), by inclusion-exclusion. At l=K S=1; each l>K term gains at least l-K in valuation relative to the leading term. The restricted series permits termwise finite differences. This does NOT extend the arbitrary mixed odd-step claim of MH-01: equal-step factorial divisibility is essential. The same proof applies to the original r with its corresponding local coefficients, and to f_s by its actual state difference. Since q_s is odd, v2(C) is exactly HG-4. Therefore P_(n,s,K)->-U_n in Q_2. In particular the SAME rational sequence P_(0,s,K) converges to pi/16 in R and zero in Q_2. The two places are not the same metric, and their different limits do not imply an equality of real and binary statistics.

At s=1 this is the base-15 expansion; at s=2 it is the base-255 expansion. The latter fits the inherited mixed-signature contract. This supplies a genuine common rational approximation ladder whose accuracy improves in both places. It is a finite-to-analytic seam, not a new proof of the classical endpoint identity. A short approximation may still need large rational denominator; see MOVING_TUBE.md.

## HG-03. The true opposed Green solutions and the seed-centered involution

For any real seed a, U_n(a)=b^n(x+a)-T_n. There is exactly one bounded real solution on the nonnegative clocks, at a=-x, namely -T_n. It is the future Green solution of (b-E_1)T=r(n+1). The 2-adic clock F is constructed from the backward Green series, where b is a strict contraction. Its zero anchor F(0)=0 is an inherited source theorem, NOT a consequence of real boundedness. These are opposed boundary choices for the SAME recurrence, in different completions. HG-2 displays their common rational Pascal bridge explicitly.

Changing a to -a by itself does not reverse time or negate the completed orbit: the completed amplitude changes from x+a to x-a. The actual reflection is
    a -> -2x-a,   J_n(w)=-w-2T_n,
    J_(n+1)(b w+r(n+1))=b J_n(w)+r(n+1).
Proof by the tail recurrence. It is an involution on each real state fiber, commuting with the clock-labeled forward dynamics. Centering at -T_n sends J_n to ordinary sign reversal of the homogeneous coordinate b^n(x+a). The locked seed -x is its fixed point, not the negative of the literal seed 0. On the completed circle the reflection sends z to -z, conjugating characters while preserving the even primitive collision energy. It leaves the expansion factor b unchanged. Reversing the time direction requires the inverse affine transition on the unwrapped state, or the earlier full solenoid history; a sign is not an inverse. The lock selects zero homogeneous amplitude at the real place, whereas the authentic zero anchor selects the binary Green solution. The irrational locked seed is outside the rational binary source domain. Do not assign it a Q_2 value by writing pi as a formal symbol.

## HG-04. Exact finite signature obstruction and hostile rational near-lock seeds

For a nonzero rational seed a with odd denominator and nonnegative binary valuation, the same forcing gives
    Delta_s^K U_n(a)=Delta_s^K U_n(0)+b^n q_s^K a.
At n=0 the repeated-step valuation at order K is retained iff v2(a)>K-1+v2(K!)+K v2(s): if the added term has smaller valuation it dominates; if equal the two binary units sum to an even number and valuation rises (including zero). Thus matching the order-1 through order-M even-step signatures at the literal origin is equivalent to v2(a)>2M-1+v2(M!), and all orders force a=0. The same test at a late base n only constrains 4n+v2(a), so a finite old seed is invisible in many late signatures. This is a source-specific exact origin discriminator. It does not infer which real phases the selected seed visits.

For any prescribed finite order bank and finite shell, take R large enough that 2^R-divisible seed numerators preserve every required repeated or even mixed positive-step signature at the tested bases (the homogeneous mixed factor prod(b^s_i-1) is odd). Given an odd denominator Q choose the nearest multiple -2^R A of 2^R to -Qx. Then a=-2^R A/Q, with |a+x|<=2^(R-1)/Q. For Q large enough the completed orbit remains within any prescribed radius rho of zero through 2B, since b^(2B)|a+x|<=rho. This near-lock construction retains literal forcing, finite binary signatures, small real tail, and exact cofactor rounding, but changes the seed and may add enormous denominators. It does not preserve the full zero-seed passport or the entire cofinal valuation law. It is not an opposite-normality infinite rational-seed construction (rational translations preserve normality). The actual irrational endpoint is used only as a target; the executed examples choose a rational certified BBP enclosure to round and charge its width. Thus even very high finite signatures and an exponentially narrow real tube are compatible in the wrong-seed class. An actual selected occupation estimate must use more than this finite information.

References: classical digamma recurrence/special values and beta identity, NIST DLMF https://dlmf.nist.gov/5.5, https://dlmf.nist.gov/5.4, https://dlmf.nist.gov/5.12. All uses of the classical harmonic asymptotic and PNT are imported. No physical analytic-place energy or unproved Euler-constant theorem is asserted.

