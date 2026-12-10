# PRINCIPIA BAKER–WEYL — triple Baker, marked Weyl, and actual prime-birth equidistribution

Date 2026-12-09. Additive draft, parent #832 at f44ff7d435ef7e1bbfc71b62793d937c4a18aa08. Inherit #821 TL-01/02 (actual denominator ladder, unique unwrapped additive lift), #823 DC-01–05 (selected Weyl/Green and full adelic clock criterion), #830/831 (stroboscopic quantum code and work/locality boundaries), #832 TR-01–04 (finite signed phase transduction). Older in-tree sources: research/2026-11-02/weyl_borg_fusion/PROOFS.md (WB-01–06, source and signed Ward transport), research/2026-11-04/europa_weyl/weyl/WEYL_CONDUCTOR.md (EW-01–05, finite Jacobi/Weyl covariance and refinement obstructions). The author's older triple-Baker program distinguished classical/quantum baker maps, BCH, and Alan Baker logarithmic forms; preserve these as distinct tools. No main, archives, workflows, old claims or original source edited.

## BW-01. One marked adelic baker map, with the literal BBP drive

Use b=16, R_0=0, R_n=bR_(n-1)+g(n), with
    g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)].
The domain of the unwrapped source is Z_(2), rationals with odd denominator. Inherit the full additive solenoid S=(R x Zhat)/diag Z and iota(r)=[r,(r at 2,0 odd)]. Every point has a unique measurable fundamental-domain representative (x,z), 0<=x<1, z in Zhat. On this chart the exact source-driven map is
    d=floor(b x+g(n)),
    x'={b x+g(n)},
    z'=b z+(g(n) at 2,0 odd)-d,
where d is subtracted in every finite component. This follows by reducing the real coordinate of b[x,z]+iota(g(n)). It is bijective: from x',z' the integer d lies in [g(n)-x',g(n)-x'+b) and satisfies d=g(n)_2-z'_2 mod b; the interval contains exactly b successive integers, hence precisely one such d. Then x=(x'+d-g(n))/b and z=(z'-(g(n)_2,0 odd)+d)/b; division exists at 2 by the congruence and at odd primes by the unit property. These are exact identities, including early forcing with carries outside 0,...,15. The selected source is the orbit from the zero point. The map is not the unforced baker map with an independently uniform carry. Its chart discontinuities are not physical curvature singularities.

When g=0, put a=-z_2 and write a=sum_(j>=0) a_j b^j, a_j in {0,...,b-1}. Define y=sum_(j>=0) a_j b^(-j-1). Then a'=ba+d, d=floor(bx), so almost everywhere
    (x,y)->({b x},(y+d)/b).
This is the ordinary base-b baker transformation, the invertible natural extension of x->b x mod 1 (two-sided digit shift). Ambiguous radix expansions affect a Haar-null set; no continuous conjugacy of the connected solenoid with a square is claimed. The odd-place fibers are additionally updated by z_p'=b z_p-d, p odd, and cannot be discarded for full observation. This gives the original source a native driven baker representation; the completed unforced real orbit arises by the previously proved tail and binary shear (DC-05).

Haar-reference statement: for fixed nonzero rational characters chi_q on S and increasing times with all consecutive gaps tending to infinity, the expectation of the product of character observations of the driven affine maps, starting from HAAR, vanishes eventually unless all q=0. Indeed their product equals a known unit source phase times chi_(sum b^t_i q_i). For fixed nonzero labels the last nonzero term dominates all earlier terms when gaps are sufficiently large, so the sum is nonzero. Character density extends this to mixing of all orders for continuous fixed tests, with arbitrary translation drive. This statement is about Haar-distributed initial conditions, not the selected point. Same forcing with initial real anchor -beta, beta=15pi/16, gives real phase tending to 0 by the future-tail identity while all Haar-reference laws remain unchanged. Thus mixing of the reversible carrier does not prove the selected orbit is typical. The actual normality gate is still S_N(h)/N -> 0 for all fixed nonzero integer h. The ordinary classical baker map is not a proof of the semiclassical limit of any particular quantum baker quantization.

## BW-02. BCH exact affine resummation and marked Weyl law

On the unwrapped REAL affine group take matrices D=diag(1,0), P_12=1, all other P entries zero, so [D,P]=P. Direct matrix exponentiation gives
    exp(t D+u P)=[[exp(t),u (exp(t)-1)/t],[0,1]]
with the continuous value at t=0. For the original step (b,g(n)), its unique logarithm within this real two-dimensional Lie algebra is
    L_n=(log b) D + g(n) log b/(b-1) P.
The ordered matrix product A_n...A_1=[[b^n,R_n],[0,1]], so the exact resummed logarithm is
    log(A_n...A_1)=n log b D + n log b R_n/(b^n-1) P.
This is a finite-dimensional exact Baker–Campbell–Hausdorff calculation, not reliance on convergence of a truncated BCH series. Retain the order: A_i A_j versus A_j A_i have translation difference (b-1)(g(j)-g(i)). More generally B T_a B^-1 T_a^-1=T_((b-1)a), the inherited affine comparison square. For the full solenoid use the discrete group identity, not continuous real dilations (CJ-07 obstruction).

For fixed finite horizon and odd source conductor M as in TR-01 or EW1, let X|a>=|a+1>, Z|a>=e(a/M)|a>, P_b|a>=|ba>. Then ZX=e(1/M)XZ, V_n=X^(M g(n))P_b, and
    V_n^* Z^h V_n=e(h g(n)) Z^(bh).
The actual finite register can also encode rational solenoid phase ports with the enlarged odd modulus of TR-01. The Heisenberg–Weyl translation/modulation algebra, ordered affine BCH and driven baker map are thus compatible representations with explicit markings; no arbitrary phase conventions or unlabeled Fourier diagonals replace the source. A finite odd-conductor affine permutation is not being identified with a standard even-dimensional Fourier quantum baker. The classical real Lie-algebra logarithm does not give a canonical local field Hamiltonian, and the earlier field locality/reaction obstructions remain.

## BW-03. Exact first birth clocks of the authentic BBP prime rails (new paper derivation)

Let D_N=lcm_(1<=n<=N) den(g(n)) with reduced positive denominators. For every prime p>=7 and depth k>=1 define tau_p(k)=min{N:p^k divides D_N}. Then, with q=p^k,
    t(q)=1 if q=1 mod4, and 2 if q=3 mod4,
    tau_p(k)=ceil(t(q) q/8).
Proof: the four positive pole denominators 8n-7,8n-4,8n-3,8n-2 have pairwise differences of magnitude at most 5, and all numerators after multiplying by 15 are p-units for p>=7. Therefore at most one lane is divisible by p, and its negative valuation cannot cancel against the other integral lanes. Thus p^k enters exactly when some positive multiple tq belongs to a pole denominator. The allowable residues modulo 8 are {1,4,5,6}; for an odd q congruent to 1 or 5 mod8, t=1 works. For q congruent to 3 or 7, t=1 fails and t=2 gives residue 6. These are the earliest positive multiples, with earliest clock ceil(tq/8); monotonicity of ceil and positivity of the lane addresses establish the minimum. This sharpens TL-01's sufficient witness clock for these primes. p=3,5 are excluded because numerator divisibility and cross-lane cancellation require separate treatment. The valuation is of the accumulated forcing denominator, NOT of every individual selected state. No prime-independence hypothesis.

Equivalently for p=1 mod4, v_p(D_N)=floor(log_p(8N)); for p=3 mod4, let m=floor(log_p(8N)), then the depth is m unless m odd and 2 p^m>8N, in which case it is m-1. Depth zero means no birth yet. This is the actual BBP ladder, not the earlier universal LCM clock. The finite source probe checks minimum clocks by independent congruence solutions, actual rational forcing valuations and exhaustive early clocks, including the t=2 mutation control.

## BW-04. A genuine Baker–Matveev–Weyl theorem on these birth clocks

Fix ANY finite bank of DISTINCT primes p_1,...,p_d>=7, and keep this bank fixed in the asymptotic. Define the vector
    z(k)=({log_b tau_(p_i)(k)})_(i=1)^d in T^d.
These are marked LOGARITHMIC BIRTH PHASES of the actual four-pole source. Equal depth k means the individual prime events have the same valuation depth, generally at different physical successor clocks. This is not simultaneous sampling of all rails at one clock n.

Write k=2j+epsilon, epsilon in {0,1}, j>=1. The rounding error is exact in sign and bounded:
    log_b tau_p(k)=k log_b p+log_b(t(p^k)/8)+delta_(p,k),
    0<=delta_(p,k)<=8/(p^k log b)
because ceil(s)-s<1 and log(1+u)<=u. The t offset is constant on each parity. Put theta_i=log_b p_i. On a depth-parity shell j=J,...,2J-1 and any fixed integer character h !=0, the mean of e(h dot z(k)) differs from a constant unit phase times the geometric mean of e(2j h dot theta) by at most
    C_d ||h||_infty p_min^(-2J)
for a constant depending only on b and the finite bank. Indeed use the elementary Lipschitz bound for e and the above rounding. Unique factorization gives 2 h dot theta not an integer: otherwise product p_i^(2h_i)=16^m, contradicting distinct odd prime valuations. The geometric average has magnitude <=min(1,1/[2J ||2h dot theta||_T]), using |sin(pi x)|>=2||x||_T. Thus each parity, and their union, is jointly equidistributed by multidimensional Weyl. Ordinary prefix averages follow directly from the geometric sum and summability of rounding errors, or from summing complete shells and a partial one. No Baker bound is needed for a fixed h.

**Baker strengthens this to a growing-frequency theorem.** Let H=max(1,||h||_infty). Choose m nearest to 2h dot theta, so |m|=O_bank(H). The nonzero logarithmic form
    Lambda=2 sum_i h_i log p_i - m log 16
is in fixed positive rational algebraic numbers. Matveev's classical effective lower bound for nonzero products minus one implies constants c>0,C>=1 depending only on the bank such that ||2 h dot theta||_T >= c H^(-C). To see the exact hypotheses: apply the theorem to bases 16,p_1,...,p_d of degree 1, integer exponents bounded by a fixed multiple of H, fixed logarithmic heights; e^Lambda-1!=0 by prime valuations. Its lower bound has form exp(-C_0(1+log(C_1 H))). Since |Lambda|<=log(16)/2, |e^Lambda-1|<=4|Lambda|, giving the stated lower bound after dividing by log 16. Reference: E. M. Matveev, Izv. Math. 64 (2000) 1217–1269, https://doi.org/10.1070/IM2000v064n06ABEH000314. We use this established theorem as an input, not a locally checked new transcendence proof; no numerical value of C is computed.

Consequently, uniformly on 1<=||h||_infty<=H,
    |(1/J) sum_(j=J)^(2J-1) e(h dot z(2j+epsilon))|
       <= min(1,C' H^C/J)+C_d H p_min^(-2J).
For example H<=J^(1/(2C)) makes the RHS tend to zero. The result is unconditional, quantitative, source-specific for the ACTUAL logarithmic first-birth phases of the fixed prime bank. It includes 37 and 73. For a fixed finite-dimensional torus box, its asymptotic frequency is Haar volume; in particular first significant base-b mantissa bins [a,a+1) have probability log_b((a+1)/a) after scaling mantissas into [1,b). This is a statement about the first significant digits of the birth clocks, not base-16 digits of pi.

No uniformity for a growing prime bank, for reciprocal log p forms, or for a sum of signed original BBP phases is obtained. Baker's logarithmic-form bounds do NOT automatically apply to arbitrary moving rational bases, derivatives of log pole products, or the transcendental lacunary phase 16^n pi. A fake bank {7,49} has the exact log relation log 49=2 log 7; multiplicative independence is essential. The same-forcing changed-seed lock retains the entire first-birth journal and this unconditional theorem, but has selected real Weyl average tending to 1. This is a decisive obstruction to using the new birth equidistribution as a substitute for the selected signed current.

## Verdict and next lamp

The three Bakers and Weyl now coexist in a single marked diagram: native driven baker carrier -> ordered affine/BCH reaction -> finite Weyl characters -> selected phase detector, with an independently proved Baker–Matveev–Weyl estimate on the actual prime-birth logarithmic rail. BW-01/02 classical algebra in the source-preserving charts, BW-03 exact first-birth theorem and BW-04 conditional on the classical Matveev theorem (unconditional in ordinary arithmetic) are PROVED LOCAL in their stated scopes. No full quantum baker quantization, local physical realization, RH or pi normality claim.

Next discrimination: transport the FIRST-BIRTH phase into the actual selected complementary carry current with a signed conditional bound. Test same forcing/different seed (including the coherent lock), and a fake dependent prime bank. The birth law is identical under changed seed, so any proof relying on it alone is inadequate. An additional source-selected winding/interference estimate is necessary; neither Baker separation nor Haar-reference mixing implies it. In particular a lower bound on individual nonzero multiplicative logarithmic differences does not give cancellation of an additive exponential sum.

Validation: probe.js executed in this session with exact BigInt rational arithmetic; receipt.json stores actual counts. Independent minimum via lane residue congruences, direct source valuation and exhaustive small births; exact driven chart and inverse with one extra binary digit of precision plus odd component, ordered affine products and four-cycles, and exact finite multiplicative nonresonance/degeneracy controls. No numerical evaluation of Matveev constants, log-phase fit or asymptotic simulation. Universal statements rely on the above paper proofs and explicitly cited classical inputs. No local full repository checkout, full root suite/provenance/Lean gate or independent referee. No CI success claimed. Draft only.
