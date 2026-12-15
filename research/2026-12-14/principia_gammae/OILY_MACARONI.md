# OILY-MACARONI — the inverse-golden / Euler–Mascheroni tangent defect
2026-12-14. User hypothesis: the pulling apart of arithmetic counting and its real continuum tangent is Euler–Mascheroni; reciprocal golden ratio arises from recursively coherent geometric relations; their difference is the proposed Oily-Macaroni constant, measuring separation between affine structure and real/analytic/infinite-place support. Preserve this as the author's hypothesis, not a theorem of physical heat, RH, Collatz or geometry. For Q the real place is itself the infinite/Archimedean place; the analytic continuation is a procedure rather than a second independent physical location. The precise contrast tested here is discrete vs real tangent and a Fibonacci projective return.

## OM-01. Genuine arithmetic tangent defect (CLASSICAL / PROVED LOCAL)
For n>=1 let d_n=1/n-log(1+1/n)=int_0^1 t/[n(n+t)] dt>0. The exact finite sum D_N=H_N-log(N+1) and limit gamma give
    gamma=sum_(n>=1) d_n.
The same constant is finite part of zeta(s) at s=1: for s>1, zeta(s)-1/(s-1)=sum_(n>=1)[n^-s-int_n^(n+1)x^-s dx]. Each cell difference is nonnegative, uniformly <=2/n² for s in [1,2] by mean value; dominated convergence gives gamma. Also Gamma'(1)=-gamma. Thus gamma genuinely occurs as normalized discrete-to-continuum log-clock defect, without fitting. At general a>0,
    D(a)=sum_(k>=0)[(k+a)^-1-log(1+1/(k+a))]=log a-psi(a).
It is strictly decreasing: D'(a)=1/a-psi'(a)<0 since sum_(k>=0)(k+a)^-2 exceeds integral from 0 to infinity. D(1)=gamma; D(1/2)=gamma+log2. Additive cutoff scale c>0 changes finite part H_N-log(cN) to gamma-log c. Such changes are not arbitrary physically if a model fixes unit and origin; they exhibit why an invariant must fix or cancel them. GA-05 gives exact p-residue D(a_r) sum = p gamma+log(p!) and explicit factorial counterterm. No residual is automatically an independently conserved physical energy.

## OM-02. Recursively coherent geometric term (PROVED LOCAL for chosen recurrence)
Fibonacci transfer F=[[1,1],[1,0]] acts linearly on adjacent recursive coordinate pairs. Its Perron ratio for second/first coordinate is r=1/phi=(sqrt(5)-1)/2. This is fixed point r=1/(1+r) of a projective Möbius return (not itself an affine map on the scalar ratio). Setting F_0=0,F_1=1,F_(n+2)=F_(n+1)+F_n,
    r_N=F_N/F_(N+1),
    r_(n+1)-r_n=(-1)^n/(F_(n+1) F_(n+2)),
    r=sum_(n>=0)(-1)^n/(F_(n+1) F_(n+2)).
The Cassini identity proves the telescoping increments; convergence follows Perron eigenvalue phi and subdominant -1/phi (absolute increments geometrically summable). This is a legitimate recursive geometric observable, provided this particular transfer is actually selected by the carrier. Nothing in the radix-b right/left Haar symmetry alone selects it.

## OM-03. Exact signed two-ledger observable, candidate Oily-Macaroni constant (PROVED LOCAL identity / HYPOTHESIS interpretation)
Define explicitly
    c_OM = r-gamma
         = sum_(n>=1)[(-1)^(n-1)/(F_n F_(n+1)) - (1/n-log(1+1/n))]
         = (sqrt(5)-1)/2+Gamma'(1).
Both series absolutely converge; actual proposed signed difference is realized as a paired recursive innovation ledger, with same indexing, not a numerical coincidence. Partial c_N=r_N-D_N. For asymptotic sign, exact tail bounds:
    1/[2(N+1)] <= gamma-D_N <= 1/(2N)
since 1/[2n(n+1)] <= d_n <= 1/(2n²). The alternating Fibonacci remainder <=1/(F_(N+1)F_(N+2)). The independent tail of gamma is algebraic O(1/N), while projective recurrence tail geometric O(phi^(-2N)); c_N approaches c_OM with an eventually positive O(1/N) correction. With explicit normalization, numerical c_OM=0.040818323848361987598... (not physical units). Probe exact rational interval certificate establishes sign and a narrower interval by atanh/log bounds; decimal display beyond the enclosure is informational only.

This is a precise mathematical observable *of the pair* (chosen Fibonacci transfer, unit-origin normalized harmonic tangent). The user's stronger identification -- the canonical intrinsic difference between carrier affine geometry and all real/analytic support, or a universal geometric/thermal Oily-Macaroni constant -- is HYPOTHESIS, not proved by naming the difference.

## OM-04. Hostile alternatives and needed discriminator
Same real affine rail and Gamma tangent permit other positive integer recurrences F_(k)=[[k,1],[1,0]], k>=1. Their Perron ratios r_k=(sqrt(k²+4)-k)/2 are distinct and positive. At k=2, r_2=sqrt2-1<gamma, so signed constant flips sign despite exactly same translation-dilation/Haar/Gamma framework. With original Fibonacci transfer, replacing origin a=1 by half-shift a=1/2 gives r-gamma-log2<0. Thus universal positive Oily-Macaroni constant under arbitrary return geometry or tangent origin is REFUTED; these are explicit controls, not denials of a carrier-selected value.

Discriminating next step: from actual SUCC/FUCC activating maps (no fit to target), derive a two-coordinate projective transport and prove its normalized return has precisely the Fibonacci transfer up to conjugacy with a physically fixed ratio observable. Derive a=1 and log-scale from the marked quarter/source normalization, or show all permitted observer renormalizations cancel in the combined ledger. Then compare the resulting independent route to c_OM using exact sign, independent held-out bases and fake return k=2, fake half-origin control. If alternative recurrences/normalizations remain admissible and give unequal values, intrinsic claim fails. If other observable ratios selected, preserve the failure. A genuine arithmetic or physical relation must constrain both sides, not merely add classical constants.

Relate to earlier Collatz discussion only as a possible target: 2-log_2(3)=0.415... and 1-log_2(3)/2=0.207... are distinct constants, not the above value, no equality or normalization inferred. The earlier inverse-golden intuition is durably recorded. No RH/Collatz proof, no claim that gamma or r encodes a measured physical heat or Einstein curvature.

Primary reference: DLMF 5.4, 5.5, 25.2; the elementary Fibonacci identity and all bounds derived here. No external source used to select r-gamma.

Certified exact-rational probe at N=1024 (atanh expansion of log with rational remainder, Fibonacci brackets, explicit harmonic tail) encloses c_OM in [0.04081792, 0.04081841]. These are outward rounded decimal endpoints; the 40-digit numerical approximation is not a certificate at that precision.
