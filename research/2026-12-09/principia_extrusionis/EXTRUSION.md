# EX-01–04 — the original extruded triangle, hidden fiber volume, and Einstein–Hilbert reduction

Research-only child of #783 at cb46296c49670990eadbfa1249b7b3167e8915b8. Read-only donors: original October 30 [Time Extrusion](https://github.com/femboy2112/SUCC/blob/cb46296c49670990eadbfa1249b7b3167e8915b8/research/2026-10-30/time_extrusion/TIME_EXTRUDED_TRIANGLE.md), [Spacetime Triangle](https://github.com/femboy2112/SUCC/blob/cb46296c49670990eadbfa1249b7b3167e8915b8/research/2026-10-30/spacetime_triangle/RESEARCH.md), [original triangle provenance](https://github.com/femboy2112/SUCC/blob/cb46296c49670990eadbfa1249b7b3167e8915b8/research/2026-10-29/operational_triangle_frontier/ORIGINAL_TRIANGLE_PROVENANCE.md); #780 curved clock, #783 HORIZON HO-01–04. The historical author-named Harmonic / Golden Ratio / Euler–Mascheroni triangle and Oily–Macaroni lambda-gamma remain preserved. The original auxiliary posterior is not the selected pi digit law. No physical gravity claim, no conjecture proof.

## EX-01. Exact extrusion fiber volume: preserve the histories the projection forgets

The literal original four-pole kernel is Q(x)=4-2e^(-3x)-e^(-4x)-e^(-5x), x>0. Let f=e^(-8x), g=1-f. Original ET-1 uses n>=1, m>=0, 0<=j<=m, and one-word measure
    M_(n,m,j)(dx)=e^(-[8(n+m-j)-7]x) Q(x) g(x)^j dx.
Write k=n+m-j, a=8k-7, and C_j(a)=int e^(-ax)Q(x)g(x)^j dx.
Then M_(n+1,m,j)=M_(n,m+1,j) EXACTLY: the coordinate difference (1,-1,0) is redundant in the declared one-word field. This is the old flatness theorem, not physical time reversal. At fixed (k,j) there are exactly k addresses: n=1,...,k, m=k+j-n. Therefore the bare address volume is Phi_addr=(a+7)/8. If instead distinguish all binary words with j successes at each address, the equally weighted count is
    Phi_j(k)=sum_(n=1)^k binom(k+j-n,j)=binom(k+j,j+1).
Proof: sum the Pascal identity, or telescope binom(s+j+1,j+1)-binom(s+j,j+1)=binom(s+j,j) for s=0..k-1. At fixed j it grows as k^(j+1)/(j+1)!; at j=0 the two counts coincide. At integer k this is exact; for fixed integer j the polynomial (prod_(s=0)^j (k+s))/(j+1)! supplies a positive smooth interpolation for k>0.

Uniform counting of distinguishable addresses gives fiber entropy log k; counting distinguishable observation words gives log Phi_j(k). These are two declared ensembles, not a prior over pi nor a gravitational entropy formula. Since all one-word measures agree on a fiber, multiplying by either count changes its total mass but cancels when normalizing the conditional x law. Thus the posterior metric by itself cannot recover which of the two measures on the original history fiber was intended. This identifies a missing geometric degree of freedom and an actual measure-selection obligation.

## EX-02. Exact Oily resolvent of the old triangle (not a coincidental Gamma match)

The native Oily kernel of #766/#780 satisfies R(t)=(4-2t^3-t^4-t^5)/(16-t^8), t in (0,1). Set t=e^(-x). For j unit lags the native mass is
    Z_j(N)=int_0^infty e^(-(N+1)x) Q(x) g(x)^j/(16-e^(-8x)) dx.
Geometric expansion with positive terms and monotone convergence proves
    Z_j(N)=sum_(l>=0) 16^(-l-1) C_j(N+1+8l),
    16 Z_j(N)-Z_j(N+8)=C_j(N+1).
The original rank-j posterior is thus the source for an exact radix resolvent of the positive carrier. This also holds at N=8n, integer clocks, with N+1=8(n+1)-7 in the old triangle. Mixed non-unit lags require their own products instead of g^j. The source mass C_j(a) at integer j has the exact alternating four-pole sum in ET-2. Finite resolvent cut L gives the same identity minus 16^-L C_j(N+1+8L), retaining the exact boundary.

The source expansions Q(x)=15x(1-(59/30)x+O(x^2)), g=8x(1-4x+O(x^2)) give old triangle rank r=j+2 and first coefficient D_tri=59/30+4j. The resolvent's additional factor e^-x/(16-e^-8x)=(1/15)(1-(23/15)x+O(x^2)) changes D_tri to 7/2+4j, exactly the native Oily D of HO-03 for j unit lags. This is a genuine source-level transport of both the leading rank and first correction. The positive carrier is seed-blind; the signed arithmetic seam is separate.

## EX-03. The extrusion supplies a dilaton coefficient through Einstein–Hilbert

Declare a geometric realization of the forgotten fiber as an extra spacelike coordinate theta of coordinate length one, with proper length Phi(x)>0. At fixed j take either of the exact interpolated volume counts in EX-01 evaluated at the base rate a. This is an explicit modeling choice: counting measure does not canonically specify a metric or boundary gluing. Work locally with theta-independent fields; one can use an interval with specified boundary data or a circle of period one with an additional identification. Do not claim that the old integer fiber is intrinsically periodic. On a two-dimensional Lorentzian base g, set
    d shat^2 = g_(mu nu) dx^mu dx^nu + Phi^2 dtheta^2.
The nonzero mixed connection terms are Gamma^theta_(a theta)=partial_a log Phi and Gamma^a_(theta theta)=-Phi grad^a Phi. They yield
    Ric_hat_ab=Ric_ab-Phi^-1 nabla_a nabla_b Phi,
    Ric_hat_theta theta=-Phi Box Phi,
    R_hat=R_g-2 Phi^-1 Box Phi,
    sqrt(|g_hat|)=Phi sqrt(|g|).
Consequently the (2+1)-dimensional Einstein–Hilbert action with cosmological constant Lambda reduces, with the boundary divergence accounted for, to
    I_3=(16 pi G_3)^-1 int sqrt(|g|) [Phi R_g-2 Lambda Phi] d^2x + boundary.
For Lambda=0 this is the non-topological dilaton-curvature term sought in HO-04. With compactly supported variations, the total divergence -2 int sqrt(|g|) Box Phi does not contribute bulk equations. Boundary variation requires corresponding boundary conditions/terms; no physical normalization G_3 is assigned. Classical reduction background: the d-dimensional reduction in Appendix A of https://doi.org/10.1007/JHEP08(2022)075 and the 3D Kaluza–Klein ansatz/action at https://pure.uva.nl/ws/files/54375996/Castro_2020_Class._Quantum_Grav._37_145017.pdf . The equations here follow from the displayed metric, independently of bibliography.

The precise interpretation is that a history-counting measure, if realized as proper fiber volume, multiplies the curvature of the quotient in the reduced action. It does NOT follow that gravity is generated by ignorance or that this chosen metric is selected by BBP dynamics. Choosing address count rather than word count yields genuinely different actions. Counting is not a proof of geometric length.

## EX-04. Crucible: the original volume does not yet supply the missing matter term

The lifted Einstein tensor obeys
    G_hat_ab=Phi^-1(g_ab Box Phi-nabla_a nabla_b Phi),
    G_hat_theta theta=-(Phi^2/2) R_g,
    G_hat_a theta=0.
Here the 2D Einstein tensor vanishes identically. The theta-theta vacuum equation with any constant Lambda would require R_g=2 Lambda throughout the base. But the fixed-rank Oily curvature from HO-01 is
    R_g(y)=2r(r-1)y/[y^2-r(r-1)]^2
on y>sqrt(r(r-1)); it is nonconstant and tends to zero at large y. Hence no positive choice of warp Phi alone can make this particular Oily base a solution of vacuum 2+1 Einstein equations with constant Lambda. This is independent of whether Phi is the address volume, the word volume, or HO-04's shifted radial coordinate.

The older HO-04 model constructed a dilaton potential V(Phi) from the desired stationary metric using Phi=x(radial). EX-01 supplies DIFFERENT, time-dependent volume functions; neither is identified with that radial dilaton or asserted to reproduce the reverse-engineered potential. In fact the stationary Killing vector of the base need not remain Killing in the count-volume lift because Phi depends on clock time. The true source-derived matter/action and a symmetry-compatible volume principle are OPEN. Defining effective stress T=(G_hat+Lambda g_hat)/(8pi G_3) after choosing a metric is an identity, not a derivation of independent matter dynamics.

This locates the physical analogy's strongest legitimate next target: derive the missing effective action from source-selected causal history and signed residue couplings, not simply choose a stress tensor to fit curvature. An Einstein–Hilbert coupling is now available, while the variational principle selecting it remains open. No 3+1 GR, physical black hole, RH or pi-normality theorem.
