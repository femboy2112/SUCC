# QUADRATURAE / DESCENSUS continuation — native logarithms, dual Cayley clocks and harmonic transport

Author cue: logarithms as forward causal structure reflected between 0*J and 1*J, simultaneously dilation and multiple rotations. Additive continuation of CUCC_DESCENT.md CD-01–07 at 6d82ae52e291b21251d4833839ce4ec52fad5566 on draft PR #915. AGENTS.md read. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. Recovered historical donor PRINCIPIA ORIENTATIONIS #799 at 63c60e25323190799a8c66b75da906e0c4f11c8c, RAILS.md OT-01/03: original J*0 Cayley germ, hyperbolic counterpart, distinct signatures and Gamma recurrence. Inherited QD-04/05 harmonic/Abel comparison, QD-10 beta-normal form, QD-17 marked arithmetic rays, QD-22–28 original-carrier cones, CD-04/05 inverse-port certificate and sparse sufficient residual. The exact historical meaning of 1*J is not independently established here; the identity-to-quarter-turn chart is a specified new interpretation. No literal nonzero product J times zero, physical boost/time identification, independent stochastic prime clocks, pi normality, RH or Collatz proof. No priority claim for classical Cayley, logarithm or Gamma identities. NIST DLMF 5.8.2 (https://dlmf.nist.gov/5.8) and 5.11.12 (https://dlmf.nist.gov/5.11) checked for the standard Gamma product and ratio asymptotic.

## CL-01 — native reflected dilation and compact angular reading (PROVED LOCAL)

For x>0 put t(x)=(x-1)/(x+1) in (-1,1). Then t(1/x)=-t(x), t(1)=0, and t(x)->1 as x->infinity. Its multiplicative composition is t(xy)=(t(x)+t(y))/(1+t(x)t(y)). Let J=[[0,-1],[1,0]], J²=-I and L=diag(1,-1), L²=I. The common Cayley parameter gives
    C_J(t(x))=(2x I+(x²-1)J)/(x²+1),
    B_L(t(x))=diag(x,1/x)=exp((log x)L).
The first is a Euclidean rotation with angle theta=2 atan t(x) in (-pi/2,pi/2); the second is the reciprocal dilation on the declared null-coordinate plane. At x=1 both maps are I, with different tangent generators at t=0 (2J and 2L). As x grows, the compact rotation approaches J, while log x is unbounded. For ell=log x, sin theta=tanh ell and cos theta=sech ell. This is an exact classical circular/hyperbolic angle relation. The normalized parameter is not a causal clock and the endpoint t=1 is not an ordinary positive source. C_J uses the distinct addition law (t+u)/(1-tu), wherever the denominator is nonzero; the two operators are not real-similar. In particular multiplying local rotations and evaluating the compact rotation of the full arithmetic ratio are different operations.

Literal native successor n->n+1 has ratio r_n=(n+1)/n and parameter u_n=1/(2n+1). Multiplying the reciprocal dilations telescopes to diag(N+1,1/(N+1)). Taking the additive logarithmic generator yields
    log(N+1)=2 sum_(n=1)^N atanh(u_n).
This is a finite identity on actual integer addresses; no actual infinite process or additional carrier points are required.

## CL-02 — cumulative angular history and calibrated Gamma response (PROVED LOCAL)

In the declared complex identification J=i, the ordered local angular product is
    R_N=prod_(n=1)^N (1+i u_n)/(1-i u_n)=exp(i Theta_N),
    Theta_N=2 sum atan(u_n) (unwrapped real angle).
The total boost angle is ell_N=log(N+1). The discrepancy is a positive finite sum:
    ell_N-Theta_N=4 sum_(n=1)^N sum_(j>=0) u_n^(4j+3)/(4j+3).
For u_n<=1/3 this is bounded termwise by 4u_n³/[3(1-u_n^4)] <=27/(160 n³), so the discrepancy converges to a finite constant, with tail after N at most 27/(320 N²). The exact Gamma recurrence telescopes the complex product:
    R_N=Gamma(N+3/2+i/2) Gamma(3/2-i/2)/
        [Gamma(N+3/2-i/2) Gamma(3/2+i/2)].
The standard ratio asymptotic gives (N+1)^(-i) R_N -> Gamma(3/2-i/2)/Gamma(3/2+i/2). This is a finite renormalized unit phase; the positive unwrapped discrepancy specifies its orientation rather than an arbitrary logarithm branch.

Separately use a harmonic-frequency comparison u_n(omega)=omega/(2n) for real omega. This is a declared harmonic calibration, NOT the exact successor-ratio chart above. Euler's Gamma product gives
    lim_N (N+1)^(-i omega) prod_(n=1)^N (1+i omega/(2n))/(1-i omega/(2n))
    =Gamma(1-i omega/2)/Gamma(1+i omega/2).
Proof: subtract i omega/n from the logarithm of each factor using its continuous branch in omega; the remainders are O_omega(n^-3) uniformly on bounded omega intervals. The sum of i omega/n minus i omega log(N+1) tends to i omega gamma; compare DLMF 5.8.2. Its derivative at omega=0 is i gamma, either by this locally differentiable product or psi(1)=-gamma. Thus Euler–Mascheroni is an oriented first-jet finite part of a renormalized angular comparison, not an eigenvalue of J or L. The different native and harmonic charts have different finite phase offsets. The inherited Oily reference lambda-gamma is a calibrated comparison with this derivative, not a forced equality to the finite phase at omega=1.

## CL-03 — exact binary/ternary log rotations with literal forcing (PROVED LOCAL)

Use T(x)=(3^e x+e)/2, e=x mod2, on positive integers. Then
    log T(x)-log x= -log2+e log3+delta(x),
    delta(x)=e log(1+1/(3x)).
For theta_b(x)=log_b x mod1, b=2,3, the two-torus report updates by
    theta(Tx)=theta(x)+(e log_2 3,-log_3 2)+delta(x)(1/log2,1/log3) mod Z².
This is an exact rotation-plus-source correction, not a constant torus translation and not a stochastic independence assumption. Pure factor2 and factor3 dilations rotate one coordinate while leaving the other invariant. The pair of exact phases on positive reals separates points: equality would give x/y=2^a=3^b, with a,b integers, hence a=b=0 by unique factorization. Finite accuracy is different: simultaneous near-returns on the two circles are possible. Retain source height and the unwrapped log rather than inferring exact equality from approximate coherence. This is not an independent dynamical witness for the Collatz sign, since both coordinates are functions of the same x.

For a marked word of length m and weight s use X=2^m, G=3^s, B its literal convolution, A=B/G and beta=X/G. On an actual matching trajectory x_j,
    sum_j delta(x_j)=log(1+A/x_0),
    log x_m-log x_0= -log beta+log(1+A/x_0).
Proof: the product of actual multiplicative ratios is X x_m/(G x_0)=1+B/(G x_0) by the affine decoder. This explicitly retains the positive injection, even when delta per step is small. A coordinate change or normalization is not an estimate of the selected odd-event counts or their cancellation.

## CL-04 — exact logarithmic transport on native source rays (PROVED LOCAL)

On a fixed word use the actual ray n=r+X h, y=z+G h, 0<=r<X, 0<=z<G, Xz=Gr+B, h>=0, n>0, y>0. Under the affine interpolation y=(n+A)/beta, the source cell [n,n+X) maps to the endpoint cell [y,y+G). These cells encode logarithmic height intervals, NOT additional admissible sources of the marked word. Their logarithmic lengths satisfy
    log((n+X)/n)-log((y+G)/y)
    =log((n+X)(n+A)/(n(n+X+A)))
    =log(1+X A/[n(n+X+A)]) >=0.
Equality iff A=0. Summing over H consecutive cells on one ray, n0>0, n1=n0+HX, gives exact telescoping defect
    log(n1/n0)-log((n1+A)/(n0+A))
    =log(1+A/n0)-log(1+A/n1).
It lies in [0,log(1+A/n0)]; the limit for fixed ray with n1->infinity is log(1+A/n0). This is an exact geometric log-measure change under literal affine transport. It is not an assertion of measure preservation for an arbitrary source-dependent selection of words. The actual discrete natural successor log mass is nu(n)=log(1+1/n). Since 0<=1/n-nu(n)<=1/(2n²), its total differs from harmonic mass by a bounded amount, and both give the same logarithmic density whenever it exists. This supplies the native measure for comparison with almost-everywhere logarithmic statements.

## CL-05 — exact harmonic transfer kernel and the selected compression gap (PROVED LOCAL)

For a fixed shortened aperture m, define the nonnegative integer multiplicity
    M_(m,s)(z)=# {words w of length m, weight s, endpoint remainder z_w=z},
where z_w=T^m(r_w) in [0,3^s), r_w the least binary word residue. Define
    W_m(y)=2^-m sum_(s=0)^m 3^s M_(m,s)(y mod3^s).
Modulus1 means the unique residue0. The marked affine inverse for y>0 in its residue class is n=(2^m y-B_w)/3^s>0 with exact word: equivalently n=r_w+2^m h where h=(y-z_w)/3^s>=0. Thus the exact harmonic transfer is
    y sum_(n:T^m(n)=y) 1/n
    =2^-m sum_(compatible w) 3^s/(1-B_w/(2^m y)).
Every actual inverse occurs once, distinguished by its word; positivity avoids zero. Since 0<=B_w<2^m 3^s, for y>3^m the leading kernel is bounded by
    W_m(y) <= y sum 1/n <= W_m(y)/(1-3^m/y).
This is a fixed-aperture estimate; it is not a uniform near-native-aperture limit. The leading kernel is exactly periodic modulo3^m. Over one complete period it has mean1, by summing each word's indicator (fraction3^-s). Equivalently
    W_0(y)=1,
    W_(m+1)(y)= (1/2) W_m(2y)
       +(3/2) 1_(y=2 mod3) W_m((2y-1)/3).
Proof: prepend the two possible last-step inverse branches, transporting the density 1/n with their leading affine scale. Alternatively apply the exact compatible-word enumeration; modulo3^m the displayed arguments are defined by the integral guard on the odd branch. This is a deterministic positive transfer operator on finite residue tables. It is not an independent random choice of bits. Hostile control: W_m(y)=2^-m on multiples of3, and W_m(-1)>=(3/2)^m by the recurrence, where -1 is a residue label; the same weight occurs at arbitrarily large positive y=-1 mod3^m. Thus exact mean1 does not imply a uniform sup bound or automatic mixing.

The actual native shell [X,2X), X=2^m, gives an even simpler finite transfer. Every source therein has h=1 in its own marked word chart. Its endpoint belongs to [G,2G), G=3^s, and these intervals for distinct s are disjoint. For y=G+z in this interval, its number of preimages IN THE SHELL equals M_(m,s)(z). Their harmonic mass is between M_(m,s)(z)/(2X) and M_(m,s)(z)/X. This is an exact selected-source ensemble, not extrapolation of a trajectory. DG-135's distinct carries and carry range less than 2^(m-s) G give the elementary bound M_(m,s)(z)<=2^(m-s) (including the s=0 case). For a target set E with #E intersect [1,H]=O(H^eta), its native-shell preimage fraction is bounded by
    X^-1 sum_s sum_(z:G+z in E) M_(m,s)(z)
    <= const * X^-1 sum_s G^eta max_z M_(m,s)(z),
with the exact expression on the left. On a restricted typical-weight band s=(1/2+o(1))m, one possible sufficient anti-concentration target is
    max_z M_(m,s)(z) <= C X G^(-eta-epsilon)
for some fixed epsilon>0, uniformly on a declared band containing all but an o(1) fraction of the source shell. Then the preimage fraction of every such sparse set tends to zero exponentially on the band; outside it add the actual binomial tail, whose decay depends on the chosen band. The mean/elementary cap does not establish that bound for the CD-05 eta~0.94996 (cap gives exponent log_3 2 only). The inverse port from CD-04 has finite length<=24, z<120y; pulling back a sparse lane target through this port to y changes its counting bound by at most the fixed factors25 and 120^eta, since a given lane source can yield at most25 distinct shortened endpoints in that length range. Thus this is a concrete next discriminating estimate for iterating compression through the CD-05 residual. It would still require control of the source-selected variable apertures and accumulated errors for an unbounded number of iterations before claiming a Tao-scale result. No implication from a fixed word identity, mean1, torus separation, or density-one first-stage compression to arbitrarily slowly growing terminal bounds has been proved.

## CL-06 — validation and boundaries

Actual exact JS BigInt execution causal_log_probe.mjs before commit: 400 rational reflected boost/rotation checks, 1200 dual composition checks, 100 exact native ratio product checks, 12288 actual Collatz prefix multiplicative correction comparisons (seeds1..1024, twelve clocks), 2046 word cylinders through length10, 6138 positive cell-defect ratio checks, 6138 telescoping ray comparisons, 88572 direct finite transfer-weight comparisons between marked-word enumeration and inverse recurrence, ten mean-one checks on complete ternary tables. The same enumeration checked the carry multiplicity cap. All passed. Analytic estimates and Gamma limits are proved in prose, not claimed from finite numeric measurements. A separate Python implementation, full checkout/root/provenance/observer/ordinal/Lean suite and hosted CI completion are NOT asserted in this round. Verify committed source readback. The prior CD-05 residual bound is used at its stated scope; no priority or universal Collatz claim. The choice of 0*J to 1*J interpretation, two log phase coordinates, and harmonic-frequency calibration is explicit. No main/core/archive/canonical-ledger edits, merge, release or manual workflow dispatch.
