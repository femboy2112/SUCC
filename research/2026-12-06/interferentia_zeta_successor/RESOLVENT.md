# ZS-05–08 — The chronological zeta successor instrument

Parent #704 (HA-01–05,07–08) and #703 (AC-06–10); all objects use the authenticated original recurrence and actual birth partition. Preserve d=16,p=4,a=0 as canonical with p=1 calibration, and the all-integer-B quantifier. Let N=|I_B|, M=Lmax, H=H_B largest dyadic integer <=N/M, c_n actual earlier distinct-block raw close count at radius 1/H. Thus HM<=N<2HM. Let E_B(j)=#{n:c_n>=j}. c_n<=N, H->infinity. No ensemble substitution.

## ZS-05 — Entire finite interpolation and the exact tail transform

For each finite shell define the dimensionless spectral primitive

    Phi_B(s) = (M^(s-1)/N) sum_n Z(s;M,c_n)
             = (M^(s-1)/N) sum_(j=1)^N E_B(j)/(M+j-1)^s.

This is entire in s, a finite sum of exponentials, with real positive bases; the Hurwitz expression's poles cancel term by term. At the spectral values:

    Phi_B(-1) = [M sum c_n + sum binomial(c_n,2)]/(N M^2),
    Phi_B(0)  = sum c_n/(N M) = (N/(2HM)) A_B,
    Phi_B(1)  = S_B, the HA-01 harmonic charge,
    Phi_B(2)  = (M/N) sum_n sum_(j=0)^(c_n-1)(M+j)^(-2).

Thus the negative evaluation counts accumulated predecessor multiplicities (including two earlier neighbors of the same arrival). These are oriented two-edge stars, not necessarily triangles: close-neighbor relation is not transitive. The linear count, harmonic charge and quadratic-star count are exact evaluations of one finite analytic field. The Riemann zeta value -1/12 is not a substitute for these finite source-derived moments.

Define P_B(z)=N^(-1) sum_n z^(c_n), an ordinary probability generating polynomial of the empirical count law, not a claim that pi is random. Then

    (1-P_B(z))/(1-z) = (1/N) sum_(j>=1) E_B(j) z^(j-1),

with the value at z=1 taken continuously. For Re s>0, termwise integration of the finite geometric sums gives

    Phi_B(s) = M^(s-1)/Gamma(s) integral_0^infty
      t^(s-1) e^(-Mt) [1-P_B(e^(-t))]/[1-e^(-t)] dt.

In particular S_B=int_0^1 z^(M-1)(1-P_B(z))/(1-z) dz. This is the precise source-arrival analog of the classical successor heat kernel, but with the entire actual predecessor tail retained. It depends on the selected phase bank, unlike BBP.md's forcing-only trace. Proof is an elementary finite sum; no additional smoothing assumption.

## ZS-06 — Critical-window Laplace law with a finite error

For sigma=Re s>1, comparison to the integral of a decreasing reciprocal power gives

    |Phi_B(s)| <= 1/M+1/(sigma-1).

This is unconditional, including on the locked seed. Therefore control on fixed compact subsets of Re s>1 alone does not pay HA. The load-bearing limit is the window s=1+u/log H.

Set ell=log H and X_n=log(1+c_n/M)/ell; all X_n lie in [0, log(1+2H)/ell]. Define

    F_B(u)=Phi_B(1+u/ell)/ell,
    nu_B=(1/(N ell)) sum_(j>=1)
           E_B(j)/(M+j-1) delta_( log((M+j-1)/M)/ell ).

Then F_B(u)=int exp(-u v) dnu_B(v) exactly. The measure is positive, of bounded total mass and support tending into [0,1]. In particular F_B(0)=S_B/ell. For real fixed u>=0, positivity yields

    exp[-u log(1+2H)/ell] F_B(0) <= F_B(u) <= F_B(0).

Thus TARGET HA holds iff a SINGLE fixed real u>=0 has F_B(u)->0 on ALL B. This is an equivalent spectral test, not a weaker arithmetic requirement. A fixed s>1 would correspond to u growing with ell, and cannot be substituted.

For any fixed compact K in complex u, sufficiently large H gives Re s>=1/2 and bounded |s|. At a single arrival the summand in Phi_B is a left Riemann sum of f_s(x)=(1+x)^(-s), step 1/M, on [0,c_n/M]. Its error is bounded by (1/M) int |f_s'(x)| dx <= |s|/(M Re s). Consequently uniformly on K,

    F_B(u) = (1/N) sum_n int_0^(X_n) e^(-u v) dv
              + O_K(1/(M log H)).                       (ZS-6)

Substitute v=log(1+x)/ell in the integral to obtain the formula. At u=0 the primitive is X_n; otherwise it is (1-e^(-u X_n))/u, with the removable value at zero. If the empirical laws of X_n converge weakly along a subsequence to a probability law xi on [0,1], the F_B converge locally uniformly to the entire function

    F_xi(u)=int [(1-e^(-u x))/u] dxi(x)
           =int_0^1 e^(-u v) xi((v,1]) dv.

The interval endpoint choice is immaterial in Lebesgue integration. Uniform convergence on compact u sets follows from uniform continuity/boundedness of the integrand on the compact support and finite-net approximation. The derivatives at u=0 encode the moments: F_xi^(k)(0)=(-1)^k E_xi[X^(k+1)]/(k+1). This uniquely determines xi on [0,1] since all positive moments and total probability determine it (polynomial density). TARGET HA iff all limit laws xi are delta_0. This is a positive-measure spectral obstruction, not zeta zeros.

## ZS-07 — Exact hostile control against unscaled analytic continuation

Take finite synthetic circular clouds (not BBP trajectories) of N=H=2^(j^2) points, j positive even, M=1 and singleton chronological blocks. Choose H/L distinct points on the H-grid, and repeat each exactly L times in any order. At strict radius 1/H, only equal points are close. In each occupied cell the earlier counts run exactly 0,...,L-1. Hence

    Phi(s)=sum_(a=1)^(L-1) (1-a/L) a^(-s).

For BOTH families L=2^j and L=2^(j^2/2), L->infinity, so Phi(s)->zeta(s) locally uniformly on Re s>1 by the convergent positive majorant (dominated convergence and uniform tail bounds). Yet Phi(1)=h_L-1; dividing by log H gives respectively 0 and 1/2 in the limit. The first passes the HARMONICA-type normalization, the second fails. Their entire fixed right-half-plane limiting functions agree. This is an explicit probe-gap for recovering critical-window growth from the fixed-domain limit. Analytic continuation of the common limit does not commute with extracting the normalized boundary layer.

The locked same-forcing real counterseed from HA-08 has X_n->1 in empirical probability, since almost all arrivals after any fixed initial fraction have c_n comparable to N and N/M comparable to H. Thus its window function tends locally uniformly to (1-e^(-u))/u. The normality-sufficient TARGET HA predicts the zero window function. This is a discriminating test of the actual arithmetic limit, not a theorem that the selected source realizes the zero curve. The unscaled forcing family in BBP.md is identical on both seeds. A source-level analytic continuation alone cannot exclude the locked curve.

## ZS-08 — Actual arithmetic offensive, not another proof announcement

The finite E_B(j) are determined from c_n=c_n^++c_n^- by PI-06, using original oriented fresh-prime tent masses, actual chronology and complementary carry representatives. Thus the target is to show (for instance at u=1)

    1/(N log H) sum_(j=1)^N E_B(j)/(M+j-1)
          * exp[-log((M+j-1)/M)/log H] ->0.

This is TARGET HA expressed as a positive critical-window transform. It does not follow from the fixed-s absolute bound or from the forcing residual R(0). HA-07 supplies a small conditional exceptional set of unit lifts; its cardinality is not selection of u=1 (here use a different symbol for the unit multiplier than the spectral window coordinate). Preserve the all-one identity lift, literal zero seed, actual real winding and BC-08 quotient; do not replace them by averaged embeddings. Need a genuinely selected upper bound at the critical window, or another source-specific bound on prevalence that implies it. If a purported identity uses only the forcing family, test it against the cancel seed before any promotion. BC-09 rational horizon shadows remain relevant finite arithmetic controls.

The next discriminating computational step is to retain per-arrival signed counts and the joint rank-profile/primary-lift data on fresh nonaligned shells, with exact moment and critical-window certificates and a known locked reference. These can reject false finite inequalities, not establish the all-B estimate by extrapolation. TARGET HA, TARGET AC, G_B=o(1), R0, pi normality and RH remain OPEN. No physical energy equivalence, Euler product, or zeta-zero relation is claimed.
