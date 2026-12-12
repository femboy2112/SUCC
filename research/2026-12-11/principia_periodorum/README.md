# PRINCIPIA PERIODORUM — Pisot–Gaussian period quotient, one-lane Gaussian clock, and selected prime-rail cancellation

2026-12-11 (US Eastern). Author asks to search the pole-preserving normality-equivalent class from GAUSSIANAE, recalling archived Pisot work. Steelman: use a lossless period-level transformation, retaining its source passport and rational offsets, to obtain a simpler selected arithmetic problem. Aim for actual signed estimates, not normality of an independently randomized ensemble.

Stacked additive child of #898 GAUSSIANAE at a4c6472e76a592efad09f0d653f26944f34291b7, inheriting #895 IMPULSUS VACUI, #893 SORTITIONIS and Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. Main/core/archive/ledger unchanged. AGENTS.md read; draft review only. Read-only archived donors at Main XXVIII:
- research/2026-10-28/pisot_relativistic_geometry/RECONSTRUCTED_FIXED_POINT_PISOT_BRIDGE.md: silver anisotropy, inverse-central-binomial source, Gaussian poles, limits of reconstruction (the file is itself a labelled reconstruction, not a frozen original).
- research/2026-11-02/pisot_gamma_gluing/README.md: PG-01–10, stable Pell conjugate and moving-frame firewall.
- research/2026-10-07 is not a source here; actual research/2026-11-07/harmonic_pisot_boundary/THEOREMS.md: HPB-02–04, Pisot return and anti-normality.
- research/2026-10-30/pisot_ramification/PISOT_RAMIFICATION.md, PR-01–03: exact polynomial/binomial coordinate changes versus dynamical conjugacy; research/2026-10-28/prime_pisot_field/RESEARCH.md: distinct source and zero-divisor fidelities.
- research/2026-11-03/gaussian_unit_gluing/PROOFS.md, GR-01–03: authentic reduced rational transfer, exact rank four, Q(sqrt2) x Q(i), half-clock projection; original October 26 two-quadratic atom work is inherited there. research/2026-11-01/arctan_reciprocity/PROOFS.md: source-adapted angular reciprocity; research/2026-10-27/OILY_ZERO_ONE_LOG_GERM_BRIDGE.md: classical Euler series via authenticated packet masses; research/2026-10-29/minimal_pole_gamma_bridge/RESEARCH.md: distinct conditional minimality of the four Mellin lanes; research/2026-11-17/causal_clock_scrambling/BBP_POLE_SHIFT_CRUCIBLE.md: rational clock coboundary obstruction and locked controls.
- Concurrent #897 STREPITUS, #894 VACUI GENERATIONIS, #896 VACUI COMPRESSI, #888 SOCIETATIS, #892 INSTRUCTIONIS reviewed in current PR inventory, not merged. Parent GAUSSIANAE gives Gaussian effects and a sufficient rational-affine pole condition. Not a full independent audit of these packets.

Classical external ingredients: original BBP (Bailey–Borwein–Plouffe, DOI 10.1090/S0025-5718-97-00856-9); Baker, Transcendental Number Theory, Thm 2.1 (Cambridge, 1975), statement reproduced in W. D. Brownawell and D. W. Masser et al., LMS biographical article DOI 10.1112/blms.12553 (section 4); Wall rational-affine normality theorem (e.g. Airey et al., Thm 1.3, https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/descriptive-complexity-in-cantor-series/19EAD3B2B426D3826A6DA9405DFB7D81); classical Chebyshev bound and prime number theorem; Bourgain–Glibichuk–Konyagin exponential sum estimate for multiplicative subgroups, DOI 10.1112/S0024610706022721 (2006), exact statement in E. Kowalski, *Exponential sums over small subgroups, revisited*, Theorem 1.1, https://people.math.ethz.ch/~kowalski/small-subgroups.pdf. These external theorems are imported, not proved or Lean-certified here. No academic priority claim for partial fractions, complex logarithm series, arctangent identity, or standard finite Fourier completion.

## PE-01. Reduced pole class and the complete relative period quotient (PROVED LOCAL)

Let u in [0,1], f=4-2u^3-u^4-u^5, D=1-u^8/16, H=u^2-2, G=(u-1)^2+1, K=f/D. Original pi=int K, alpha=pi/16. The two other quadratic factors of D cancel from f. As in archived GR-01/02, the reduced transfer has two irreducible quadratic sectors, not eight actual poles. This clarifies GA-05's all-eight-denominator-root condition: four are removable already; cancellation of all eight is sufficient for those polynomial shadows, not a necessary definition of period equivalence.

Direct rational identity:

    K=4u/H -4(u-1)/G +4/G
     = 2 d/du log[(2-u^2)/G] + 4/G.

The logarithmic boundary ratio is 1 at both endpoints, so the first term is an exact zero relative period. Removing it leaves 4/G with integral pi. This is not a source-history isomorphism: reduced pole count for a period differs from minimal rank four of the original complete rational transfer (GR-01).

For ANY F in Q[u], write unique partial fractions

    K F = P+(Au+B)/H+[C(u-1)+E]/G

with P rational polynomial and A,B,C,E rational. Let lambda=1+sqrt2, the silver Pisot unit. Integrating,

    I(F)=q+(E/4)pi-[(A+C)/2]log 2 -(B/sqrt2)log lambda,
    q=int P in Q.

For the real constant term, int_0^1 du/(u^2-2)=-(1/sqrt2)log lambda; the two log-derivative terms integrate to -log2/2 each; int du/G=pi/4. For independence, log(-1)=i*pi, log2, log lambda are Q-linearly independent. A rational relation first loses the imaginary coefficient; exponentiation after clearing denominators gives 2^a lambda^b=1. Field norm to Q in Q(sqrt2) gives 4^a(-1)^b=1; absolute value forces a=0, then b=0. Baker's theorem now gives independence of 1 and these three logarithms over the algebraic numbers. Thus the period is in Q+Q*pi IFF B=0 and A+C=0. The coefficient E/4 is uniquely determined; E=0 in this class gives rational completion, E!=0 gives the same normality status as pi in every integer base by Wall. This is classification of rational-affine periods in the declared class, NOT classification of the normality status of all other periods.

Explicit CRT classification: F mod H = a+b u and F mod G = d+e(u-1). The residues are

    A=4a, B=8b, C=4(e-d), E=4(d+e).

Thus b=0, d=a+e, and the pi coefficient c=a+2e. Let F_*=(u^2-2)(1-u)/4. It has residues F_*=0 mod H, F_*=u/2 mod G, hence c=1 and K F_*=4/G-4. The entire affine class is

    F=a+(c-a)F_* + H G R,    a,c rational, R in Q[u].

Its completed period is c*pi+4(a-c)+int K H G R (last term rational). Therefore the nonzero-c family is a two-dimensional residue plane mod HG with an arbitrary polynomial gauge. The older common-value-on-poles class is strictly smaller. A polynomial term can be removed by keeping its rational integral in the talisman. The zero-period logarithmic combination can remove an entire quadratic sector. In the restricted proper-fraction class with only the G pole pair, the unique rational-affine nonzero-pi representative up to scale is 4/G: C=0 and E!=0. No one-pole rational-affine pi representative exists within the original rational reduced denominator since each factor is irreducible quadratic. Non-normal rational rival: E=0 with B=A+C=0. Other fields are not classified.

Concrete silver regulator witness: F=u gives I(u)=2*pi-4*sqrt2*log lambda. F=u^2 gives I(u^2)=2*pi-8*log2. These are actual period decompositions, not normality of either extra logarithmic direction.

## PE-02. Positive Gaussian-only gauges and arbitrarily high tail order (PROVED LOCAL)

For integer M>=1 set

    F_M=(2-u^2)(1-u)^(2M-1)/4,
    K_M=K F_M=4(1-u)^(2M)/G,
    q_M=4 sum_(j=0..M-1) (-1)^j/(2j+1).

K_M>0 on 0<u<1, has just the two simple G poles (numerator nonzero at both), and

    beta_M=int K_M=(-1)^M(pi-q_M)>0.

This follows by dividing t^(2M)/(1+t²) using t=1-u. It is Wall-equivalent to pi for each FIXED M. Since P_M=D K_M is a rational polynomial, the source can still be evaluated on the original geometric base-16 clock with r_M(k)=int u^(8k) P_M(u)du, positive rational. For n>=1,

    A_M(n)=sum_(k<n)16^(n-k) r_M(k),
    16^n beta_M=A_M(n)+T_M(n),
    T_M(n)=int u^(8n)K_M(u)du
          <=4 B(8n+1,2M+1)=4(2M)!/prod_(j=1..2M+1)(8n+j).

Exact at every n, by geometric summation and positive integrands. Tail O_M(n^(-2M-1)), versus O(n^-2) original. M=n gives T<=4[(4/5)^8(1/5)^2]^n by maximizing u^(8n)(1-u)^(2n). At any n,M the literal completed phase e(h16^n pi) equals

    e(h16^n q_M) e((-1)^M h A_M(n)) + error, |error|<=2pi |h| T_M(n).

The finite sum and rational mark are both necessary. For fixed M, q_M's base-16 orbit is eventually periodic, and Wall normality equivalence is exact; one cannot drop the periodic weight from a particular Weyl sum without control of residue subsequences. If M=M(n), normality of a succession of different representatives is not Wall's theorem. Choosing M extremely large can hide nearly all information in q_M (beta_M<=4/(2M+1)); this is a hostile growing-gauge control. Large M increases numerator degree and rational denominators. Faster tail does not imply easier signed cancellation.

## PE-03. Unique convergent rational Möbius clock with exact radial return (PROVED LOCAL)

The minimal representative 4/G is the pullback of 4 dt/(1+t²) under t=u/(2-u). More generally t_r(u)=u/[r+(1-r)u], r>0, is orientation-preserving and fixes 0 and 1; its pulled-back kernel is 4r/[(r+(1-r)u)^2+u²]. The two reciprocal poles are (r-1 +/- i)/r. Their common pole radius is

    R(r)=r/sqrt(1+(r-1)^2)<=sqrt2,

with equality uniquely at r=2 (difference of squared inequality is (r-2)^2). For rational r>0, if a positive integer power of the reciprocal pole is real, its ratio to its conjugate is a root of unity in Q(i), hence one of +/-1,+/-i. Nonzero imaginary part rules out +1, pure imaginary requires r=1, diagonal requires r=2 or r=0 (excluded). Thus only r=1 and r=2 admit this exact finite real-radix return; r=1 has modulus 1 and no geometric tail. At r=2 the fourth power is -1/4 and eighth power 1/16. This is a sharply scoped rigidity/optimality theorem among endpoint-fixing real rational Möbius maps, NOT a global optimal BBP formula. Multiple arcs or higher-degree maps are not covered.

## PE-04. Single-denominator Gaussian logarithm clock (CLASSICAL identity + PROVED LOCAL transport)

Let z=(1+i)/2, b=1-i=z^-1. The principal analytic log series in |z|<1 gives

    L=-log(1-z)= (log2)/2+i*pi/4 = sum_(j>=1) z^j/j,
    V_0=0, V_n=b V_(n-1)+1/n = sum_(j=1..n)b^(n-j)/j.

One denominator per step; source in Q(i); no independent random sampling, no changed initial value. Completion

    b^n L=V_n+R_n,
    |R_n|<= sum_(j>=1)|z|^j/(n+j)
          <=(sqrt2+1)/(n+1) <3/(n+1).

At n=8N, b^n=16^N and Im V_(8N) approximates 16^N pi/4 with that error. Since pi/4 has same normality status as pi, Weyl's criterion reduces the problem to

    (1/B) sum_(N=B..2B-1) exp(2pi i h Im V_(8N)) ->0
    for each fixed integer h!=0.

This is an exact alternative source representation, not the literal original four-fraction recurrence. Its tail is O(1/n), weaker than original or PE-02's high-order gauges, but its modular arithmetic is simpler. The analytic link to original is PE-01's zero relative period plus the elementary log derivative / branch check above. At every fixed digit depth the finite rational intervals eventually isolate the digit by irrationality. No uniform complexity claim.

Half clock: b^4=-4. If v_N=Im V_(4N), then

    v_0=0,
    v_(N+1)=-4 v_N-[2/(4N+1)+2/(4N+2)+1/(4N+3)].

Equivalently pi=sum_(k>=0)(-1/4)^k [2/(4k+1)+2/(4k+2)+1/(4k+3)]. All three reduced denominators are odd. Also directly: for n divisible by 4, terms j divisible by 4 in Im V_n vanish; j odd have odd denominator; j=2 mod4 contributes an even imaginary numerator cancelling the sole factor 2 of j. Thus the imaginary observer lies on an exact odd grid, with no unjustified inverse on the real circle. Gaussian sector is not a Pisot number: both conjugates of z have modulus 1/sqrt2; b has both conjugates of modulus sqrt2. Archive PG moving-Pisot-sheet firewall remains relevant. This is not a Pisot normality theorem.

## PE-05. Exact prime-power top digit and near-full denominator saturation (PROVED LOCAL)

Put H_k=sum_(j=1..k) z^j/j in Q(i) (this notation is unrelated to the polynomial H in PE-01). Let p be odd prime, a=floor(log_p n) with p^a<=n<p^(a+1), k=floor(n/p^a)<p. For rational coordinates, p-integral reduction modulo p is defined by inverting their denominators prime to p. In the algebra F_p[i]/(i²+1), including split primes, direct filtering of j by top p-valuation gives

    p^a V_n mod p = b^n sum_(m=1..k) z^(p^a m)/m mod p
                  = b^n H_k^(sigma) mod p,

where sigma is identity if p^a=1 mod4 and conjugation if p^a=3 mod4. All other j terms become multiples of p. Frobenius on i gives the last identity, and b is invertible mod p since its norm is 2. If 4 divides n, b^n=(-4)^(n/4) is real, nonzero mod p. Writing V_n=x_n+i y_n:

    v_p(denom(y_n))=a  IFF  p does not divide numerator(Im H_k),
    v_p(denom(x_n))=a  IFF  p does not divide numerator(Re H_k).

Failure of the test means the exponent is <=a-1, not that the prime is wholly absent. These are exact actual-source top-digit tests for ALL odd primes, not just new primes; reduction of H_k legal since k<p.

Both prefix coordinates Re H_k and Im H_k are positive for every k>=1. Direct for k<=3: at k=3 they are 5/12 and 5/6; absolute tail from j>=4 is <=1/[16(1-1/sqrt2)]<1/4. Hence both coordinates are nonzero. Multiplying by 2^k lcm(1,...,k) gives nonzero integers of absolute size exp(O(k)), using Chebyshev log lcm(1,...,k)=O(k) and |H_k|<=sum |z|^j/j<3.

Let L_n=lcm(1,...,n), psi(n)=log L_n, Q_n=denom(y_n), P_n=denom(x_n) in reduced rational form. Both divide L_n. For all n divisible by 4,

    0<=psi(n)-log Q_n=O(n^(2/3)),
    0<=psi(n)-log P_n=O(n^(2/3)).

Proof: K=floor(n^(1/3)); restrict to p>n/(K+1), so for large n p>sqrt n, a=1 and k<=K. Except primes dividing the nonzero integer numerator of the relevant prefix, the top-digit test puts p into denominator. For each k, sum log p over exceptions is bounded by log absolute numerator <=O(k), even if a numerator prime divides more than one prefix (overcount harmless). Across k<=K the lost log mass is O(K²). Smaller primes including 2 have total prime-power log mass at most theta(n/(K+1))+sum_(a>=2) theta(n^(1/a))=O(n/K+sqrt(n)log n) by Chebyshev. Combine. By PNT log Q_n=n+o(n), and likewise P_n. This is a quantitative all-selected-clock arithmetic height theorem, with explicit prime-level certificate, not equidistribution. In particular at n=8N the imaginary phase uses denominator exp(8N+o(N)), almost the full lcm height. The price of simpler one-lane arithmetic is potentially LARGE total rational conductor.

Hostile exact control: on real base-16 clock define U_0=0, U_n=16^n/2-1/L_n for n>=1, r_n=U_n-16 U_(n-1)>0 (first r_1=7, thereafter 16/L_(n-1)-1/L_n). U_n has denominator exactly L_n, tail 1/L_n tends to zero, completed value 1/2 has locked orbit. Thus even full denominator saturation plus positive zero-seed forcing and vanishing completion error does not imply normality. This control is not a claim of identical BBP forcing or tail order.

## PE-06. Unconditional cancellation on almost all individual prime rails along actual shell chronology (PROVED LOCAL, external BGK)

This is a selected-time estimate, not complete-period substitution. Fix nonzero integer h. Let B be a large positive integer, actual clocks N in [B,2B). Choose p prime in (4B,8B]. For n=8N we have p<=n<p² and k=floor(8N/p) in {1,2,3}; p is a denominator prime for all these clocks for large B, since three fixed nonzero prefix values have fixed numerators. The CRT p-primary phase of y_n is the rational number modulo 1

    R_p(N) = (16^N sigma_p Im H_k mod p)/p,

with sigma_p=+1 if p=1 mod4, -1 if p=3 mod4. In detail, for a rational x whose reduced denominator contains p^a, its unique p-primary phase is (p^a x mod p^a)/p^a, using the p-integral reduction. Subtracting the sum of these over denominator primes leaves an integer: verify prime-integrality at each p and no other denominator. For this p a=1, the PE-05 formula is exactly its p-primary phase. The residual C_p(N)=y_(8N)-R_p(N) mod1 has no p in its denominator. Both are functions of the SAME actual clock.

For all but O(B^(2/3)/log B) primes p in (4B,8B], ord_p(16)>=p^(1/3). Indeed primes of smaller order divide prod_(1<=j<=ceil((8B)^(1/3)))(16^j-1), whose log is O(B^(2/3)), while each counted prime contributes log p. PNT gives density 1 in this interval.

For good p let H=<16> subset F_p^*, T=|H|>=p^(1/3). Imported BGK states for some nu>0 independent of p, all a!=0 mod p:

    |sum_(x in H) e_p(a x)| <= C T p^-nu, e_p(t)=exp(2pi i t/p).

A standard derivation extends this to uniform chronological interval sums. For any character chi on H,

    |sum_(x in H) chi(x)e_p(a x)|²
      = sum_(t in H) chi(t) sum_(y in H) e_p(a(t-1)y)
      <= T+C(T-1)T p^-nu

where the final inequality is an absolute-value bound, with t=1 separated. Thus every discrete Fourier coefficient of the period-T sequence e_p(a 16^N), in unnormalized convention, is O(T p^-delta) with delta=min(nu,1/3)/2. Fourier completion on a remaining interval shorter than T costs at most O(log(2T)) in normalized Dirichlet-kernel l1 norm: bound each nonzero Fourier frequency by min(length, T/(2 distance(j,TZ))) and sum. An interval of length <=p has at most p/T complete periods plus a remainder, so its absolute sum is O(p^(1-delta) log(2p))=O(p^(1-epsilon)) for epsilon=delta/2>0, uniformly in the starting clock and a!=0. On actual shell [B,2B), split at the at most two changes of k. Each coefficient h*sigma_p Im H_k is nonzero mod p for large B. Therefore, uniformly for good p and ANY consecutive subinterval I of [B,2B),

    |sum_(N in I) exp(2pi i h R_p(N))| <= C_h B^(1-epsilon).

In particular the isolated actual prime rail has vanishing normalized Weyl amplitude, for every fixed h!=0, for density-one choice of primes from this moving dyadic interval. This is an unconditional cancellation theorem for a marked component of the selected arithmetic source, as opposed to averaging independent prime phases or all seeds. The constant/exponent are not claimed effective numerically here; BGK is an external theorem. Prime rails at smaller primes, prime powers, and full sum are not covered by this estimate.

## PE-07. The remaining coupling debt, with a quantitative sufficient gate (PROVED LOCAL conditional)

For each good p let b_N=e(h C_p(N)). By summation by parts and PE-06, using |b_N|=1,

    |B^-1 sum_(N=B..2B-1)e(h y_(8N))|
      <= C_h B^-epsilon [1+sum_(N=B..2B-2)|b_(N+1)-b_N|].

Completed pi/4 phase error is O_h(1/B) by PE-04. Hence one sufficient route is to find, for each fixed h and every sufficiently large B, a good prime p with complement phase total variation o(B^epsilon). More general low-complexity approximations of the complement weights in chronological interval basis or controlled Fourier basis can replace this very strong variation requirement. No such complement bound is proved. Alternatively condition on complement phase bins and seek uniform conditional bias bounds for R_p; unconditional PE-06 alone does not bound that conditional bias. Perfectly cancelling weights b_N=e(-h R_p(N)) give the maximal possible counterexample for arbitrary complex weights. Although true arithmetic C_p has denominator prime to p, that alone does not bound real-circle correlation: rationals of denominators coprime to p can approximate -R_p arbitrarily well. The all-prime conductor and exact source relation must be used to rule out such cancellation at selected scale. No substitution of independent random phases, complete periods, or Pisot moving harmonics.

A plausible next genuine arithmetic attack: estimate mixed characters of R_p and the actual rest, using prime bands k=floor(8N/p), the exact Frobenius top-digit formula, and the arithmetic constraints linking complements across p. PE-06 supplies an unconditional marginal estimate and a uniform interval bound. This is more than a criterion alone, but not the desired whole-source estimate. Preserve actual selected N and raw signed phases; compare rational locked control and artificial inverse weights. TLICA: source transport exact for completed period, different finite history; prime-level contact/denominator saturation proven, isolated phase discrimination proven; joint selected-phase correlation unresolved. No native vacuum energy, physical ER=EPR, RH or Collatz consequence.

## Claims and validation

- PE-01: PROVED LOCAL, with Baker external; complete rational-affine period quotient in original reduced polynomial multiplier class.
- PE-02: PROVED LOCAL; positive Gaussian-only high-order rational-affine gauges.
- PE-03: PROVED LOCAL; scoped Möbius geometric/return rigidity.
- PE-04: CLASSICAL logarithm identity + PROVED LOCAL selected clock and tail transfer.
- PE-05: PROVED LOCAL; exact prime-power certificate, log-denominator loss O(n^(2/3)), Chebyshev/PNT external.
- PE-06: PROVED LOCAL with external BGK; actual isolated prime rail cancellation for density-one primes, uniform intervals.
- PE-07: PROVED LOCAL conditional sufficient complement gate; required bound OPEN.
- PE-R1: REFUTED; every original pole must survive to preserve rational-affine period (PE-01).
- PE-R2: REFUTED; denominator saturation or marginal rail cancellation alone implies normality (PE-05 control / PE-07 arbitrary complementary weights).
- PE-C1: OPEN; actual full phase Weyl cancellation and pi normality.

See probe.py and VALIDATION.md. No local full checkout, provenance/full repository tests, Lean or hosted CI certified. Finite tests do not prove the asymptotic theorems; derivations above carry quantifiers. No manual workflow dispatch, parent/main/core/archival edits or merge.
