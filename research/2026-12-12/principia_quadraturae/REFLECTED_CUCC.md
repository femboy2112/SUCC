# PRINCIPIA REFLEXIONIS CUCC — anchored dual triangles, exponential quadratures and the odd coupling band

Research continuation, 2026-12-13. Author cues: CUCC as the point of informational parallax; extend SUCC/FUCC through the same anchor by equal distance to construct dual observers; maximize complementary information efficiency; the reflected midpoint resembles e/sin/cos. Preserve the exact prior conversation's central reflection, conditional optimization, native arithmetic reflection and three-state Weil parity split. Extend them through a unified elliptic/parabolic/hyperbolic generator, the full four-corner quadrature, an actual local completed-Weil sign theorem, odd-band source recovery and a native finite-cycle inverse Green operator. Base 76a194ce3693f97fd4b2020718e4a42a0f7da26b, open draft PR #915; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive, no canonical or historical modification.

## Passport and scope

Pinned direct donors: CAUSAL_LOGARITHMS.md CL-01/03 (dual Cayley coordinates and native marked log forcing); CAUSAL_MASS_SHELL.md CM-01–06 (actual affine lifts, grade rapidity, resolvent dispersion); ARITHMETIC_HORIZONS.md AH-01–07 (do not identify a normalized moment state with a full-label history); RADIX_FOUR_KERNEL.md R4-01–04 (R(t)=4t+1 as a cycle on each finite ternary aperture); COUPLING_BAND.md VB-03–07 and COUPLING_CONTRAST.md VC-01–02 (full completed Suzuki/Weil source, growth criterion, actual prime tape). Recovered [PARALLAXEOS #878](https://github.com/femboy2112/SUCC/blob/e09fc2fb0ff8afeaa13107ba023ae895b5cbb733/research/2026-12-11/principia_parallaxeos/README.md), PX-01–05: source-pinned prime-clock parallax, distinct displacement sectors, phase alias and wrong-anchor controls. [GANDALF #921](https://github.com/femboy2112/SUCC/blob/5290f9dd5c926741067d1133c9ec32e482a7051d/research/2026-12-13/principia_gandalf/README.md), GA-01–04: projective cotangent chart and native cycle Green trace; inspected current README, not all later continuation proofs. Donors read-only. Main CUCC common-source contract retained.

The signed completed source is exactly the VB-04 Suzuki normalization, inherited from frozen observational_succ/source_weil_hierarchy.py blob 0cc8510b71d178fc79e8d410a86d8b6014cf9178. For the all-lag equivalences use the previously proved VB-05/VC-01 with Suzuki's classical spectral theorem: M. Suzuki, Aspects of the screw function corresponding to the Riemann zeta-function, JLMS 108 (2023), 1448–1487, DOI 10.1112/jlms.12785. No nontrivial zero positions used to construct or evaluate any test. No new independent RH proof or proof replay of an external RH result. These are source-derived local sign results, further equivalent criteria, finite controls and classical algebra in explicitly specified arithmetic models. No physical gravity, ER=EPR, spacetime signature measurement, universal optimal observer, Collatz termination or selected BBP normality follows. No scholarly priority claim for elementary Euler, hyperbolic, Cayley-Hamilton, generalized trig, experimental design, finite Green or polarization identities.

## RF-01 — common parallax anchor, and which reflection survives exponentiation (PROVED LOCAL)

In a marked real or complex affine space let C be the common-source anchor, S=C+s and F=C+f. The central reflection R_C(x)=2C-x is an involution, and S*=C-s, F*=C-f. Hence (S+S*)/2=(F+F*)/2=C. It preserves affine differences up to sign and Euclidean lengths/angles where an inner product has been declared. The pair of rays is determined by the marked anchor and displacement vectors, not merely by the equality of two coordinate averages. For every affine map A, A R_C=R_(A C) A exactly. For an arbitrary nonlinear readout the average of the reflected values generally differs from the value at C.

For scalar log coordinates, exponentiation takes affine reflection to multiplicative inversion about the anchor:
    U_+=exp(C+s), U_-=exp(C-s), U_+ U_-=exp(2C).
    (U_++U_-)/(2 exp C)=cosh(s),
    (U_+-U_-)/(2 exp C)=sinh(s).
For s=i theta these are cos(theta), i sin(theta). The author's half-sum is the cosine (even) combination; the oriented half-difference divided by i is the sine (odd) combination. The geometric mean requires its marked branch in complex coordinates. The half-sum is not in general the original exponential anchor. For C=0,s=i*pi/2, U_++U_-=0 although the product is one. This is a hostile control against identifying a vanished chord midpoint with loss of the anchor. For actual affine observations, a reflected value computed from the original and a known anchor is a derived report, not a new independent measurement. No causal right to physically reverse time is obtained by a coordinate involution.

Native arithmetic realization: use the actual shortened Collatz T and a legal length-m word through a positive anchor n0, with odd count s and endpoint y0. Write X=2^m,G=3^s. For any integer h such that both n±=n0±Xh>0, the two sources have exactly the same marked parity word; their endpoints are y±=y0±Gh, by the native cylinder identity. Thus the actual source and endpoint reflections commute with that marked affine map. At height bound H>=n0, the number of positive h with both source lifts within [1,H] is max(0,min(floor((n0-1)/X),floor((H-n0)/X))). The reflected companions need not meet at the same actual future integer; the anchor is a midpoint of the lawful affine chart, not a new merger certificate. On a single one-dimensional cylinder two offsets are collinear, not automatically two independent information directions.

## RF-02 — the neutral point sits between three exact generator geometries (CLASSICAL / PROVED LOCAL)

For real kappa define
    A_k=[[0,1],[-kappa,0]], A_k²=-kappa I.
Let C_k(t)=sum_(j>=0) (-kappa)^j t^(2j)/(2j)! and S_k(t)=sum_(j>=0) (-kappa)^j t^(2j+1)/(2j+1)!.
Then exp(t A_k)=C_k(t) I+S_k(t) A_k, by the convergent series, and
    [exp(t A_k)+exp(-t A_k)]/2=C_k(t) I,
    [exp(t A_k)-exp(-t A_k)]/2=S_k(t) A_k,
    C_k²+kappa S_k²=1.
The last follows by multiplying the inverse pair. For kappa>0 use cos(sqrt(kappa)t), sin(sqrt(kappa)t)/sqrt(kappa); for kappa<0 use cosh(sqrt(-kappa)t), sinh(sqrt(-kappa)t)/sqrt(-kappa); at kappa=0 use 1,t. The bilinear matrix diag(kappa,1) is preserved because A_k^T diag(kappa,1)+diag(kappa,1) A_k=0. It is positive definite, degenerate, or indefinite respectively. At kappa=0 the exponential is exactly the translation shear on homogeneous (x,1), and its even component is I. This makes the affine midpoint a literal parabolic realization of the reflected exponential decomposition. It does not claim the nondegenerate metric of every observer must become singular, or that kappa is measured physical curvature. The parameter is declared, not fitted to zeta.

The same chart gives a generalization of Gandalf's cotangent relation. On S_k(t)!=0 put G_k=C_k/S_k. Since C_k'=-kappa S_k, S_k'=C_k,
    G_k'=-(G_k²+kappa)=-1/S_k².
The group addition law yields G_k(t+u)=(G_k(t)G_k(u)-kappa)/(G_k(t)+G_k(u)) wherever ordinary fractions are defined (extend projectively when appropriate). Thus kappa=1 gives cot t, kappa=0 gives 1/t, kappa=-1 gives coth t. GA-01 uses t=alpha/2 and an additional factor from that time parametrization; no least-action clock follows here.

For any real 2x2 M with det M=1, Cayley-Hamilton gives
    (M+M^-1)/2=(Tr M/2) I,
    ((M-M^-1)/2)^2=((Tr M/2)^2-1) I.
These are the discrete even/odd versions of the same classification. The noncentral odd part is elliptic for |Tr M|<2, nilpotent for |Tr M|=2, hyperbolic for |Tr M|>2; M=±I are trivial boundary exceptions. Actual CM-02/03 positive-diagonal affine lifts have trace sqrt(alpha)+1/sqrt(alpha)>=2, with equality precisely at slope alpha=1. Thus cross-grade actual Collatz cospans with alpha!=1 have hyperbolic lift, and nontrivial balanced shear cospans have parabolic lift. The compact circular sector must come from an actual compact character/permutation representation, e.g. R4; a formal arbitrary rotation is not a legal positive-integer affine history.

## RF-03 — paid efficiency of dual parallax under an explicit measurement model (PROVED LOCAL)

Specify an unknown real two-component source x. For each of two unit sensitivity directions u_i use actual fresh observations
    y_(i,+)=b_i+u_i^T x+epsilon_(i,+),
    y_(i,-)=b_i-u_i^T x+epsilon_(i,-),
with unknown separate even offsets b_i, independent zero-mean errors of variances 1/w_(i,+),1/w_(i,-), strictly positive precisions, and total precision W=sum all four weights. Equivalently a Gaussian linear experiment has this Fisher information; without Gaussian assumptions this is the corresponding weighted least-squares information. The half-difference cancels the unknown even offset exactly and has variance (1/w_+ +1/w_-)/4. Eliminating the nuisance b_i by the Schur complement gives effective directional information
    h_i=4w_(i,+)w_(i,-)/(w_(i,+)+w_(i,-)).
For each allocated pair precision W_i=w_++w_-, h_i<=W_i with equality iff the pair splits equally. Hence I=h_1 u_1u_1^T+h_2 u_2u_2^T has
    det I=h_1 h_2 sin²(theta)<=W²/4,
    lambda_min(I)<=Tr(I)/2<=W/2.
Both bounds attained together precisely with orthogonal directions in the declared sensitivity metric, W_1=W_2=W/2, and four equal weights W/4. This is the exact determinant- and worst-direction-optimal reflected two-observer design in this model. It also attains the minimum inverse-information trace among nonsingular designs at that budget. The half-sum may carry the offset calibration, and for unequal precisions joint covariance must be accounted for. A known even offset, correlated errors, nonlinear source, unequal acquisition costs, restricted legal directions, or computed reflections changes the experiment. In particular no new information from copying the same data or granting the desired reflected report for free. The optimum is NOT unconditional maximal efficiency of every CUCC construction. PX-02's rank-one common-clock covariance is a concrete countercontrol to assuming two synchronized observers span two independent dimensions.

## RF-04 — exact two- and four-corner exponential quadratures (PROVED LOCAL)

Let U_h denote a specified reversible translation group of observations (or integer powers of a reversible gate), preserving a Hermitian sesquilinear form B, which is not presumed positive. The algebraic identities below hold on a common invariant test space and do not require differentiability, an unbounded operator domain, or a Hilbert adjoint constructed from an indefinite form. In particular B(U_h f,U_h g)=B(f,g) and B(U_h f,g)=B(f,U_-h g). Set
    C_h=(U_h+U_-h)/2, S_h=(U_h-U_-h)/(2i).
Both are B-symmetric. They satisfy C_h²+S_h²=I by multiplication, and hence
    B(C_h f,C_h f)+B(S_h f,S_h f)=B(f,f).
This is a signed quadratic conservation law; neither summand is automatically positive. In a genuine unitary Hilbert representation with U_h=exp(i h K) for self-adjoint K, these are cos(hK), sin(hK), positive quadratic channel energies. In that case the generator can be unbounded but both filters are bounded. In the reflected off-critical pair of VB-01, U_h has dilation exp(±delta h) with shared phase; the same algebraic cosine/sine filters are B-symmetric, but one channel can have negative square. The toy real even kernel K(t)=1+t² has constant positive diagonal, a negative odd channel at every nonzero displacement, and exact signed conservation.

For two directions h,k, suppose both reversible actions and their inverses commute (as for one log translation group). The four corners U_(±h±k) f have orthogonal discrete Walsh coefficient patterns. Their equal, once-odd and twice-odd combinations with the powers of i retained are C_h C_k f, S_h C_k f, C_h S_k f, S_h S_k f. For example
    S_h S_k f= -(U_(h+k)-U_(h-k)-U_(-h+k)+U_(-h-k))f/4.
The sum of the four signed quadratic values equals B(f,f), by applying the two-way identity twice, or by Walsh orthogonality. Without commutation the successive splitting still conserves the signed total for a prescribed order, but swapping gate order need not reproduce the same four corner states. The mixed-odd channel is a finite mixed contrast: it kills an additive separable report A(h)+B(k), with both directions varied in the same marked experiment. Nonzero mixed contrast does not alone establish a dynamical interaction, and its disappearance at selected scales does not establish independence. The channels can overlap in the state Hilbert space; Walsh orthogonality refers to their coefficient patterns. Fresh joint access and preserved phase are required.

## RF-05 — reflected Weil observer and the odd cross-band (PROVED LOCAL)

Fix the genuine completed band K_l(t)=2g(t)-g(t+l)-g(t-l) from VB-04, for a real width l>0. Let b_l be the centered box of width l and |t> denote its translated report. On finite linear combinations use the inherited completed sesquilinear form B(|a>,|b>)=K_l(b-a), even and real. This is also a legitimate algebraic test representation even when positivity is not established, using the continuous tent pairing of VB-04; no zero location used. Translation is an isometry of this signed form. Parity t->-t fixes |0>, so symmetric and antisymmetric combinations separate exactly.

On |0>, (|h>+|-h>)/sqrt2, (|h>-|-h>)/sqrt2 the Gram matrix is
    [[K0, sqrt2 K(h), 0],
     [sqrt2 K(h), K0+K(2h), 0],
     [0, 0, K0-K(2h)]].
For the half-normalized filters in RF-04, the two-bank cross-couplings are
    B(C_h b_l,C_k b_l)=[K_l(h-k)+K_l(h+k)]/2,
    B(S_h b_l,S_k b_l)=[K_l(h-k)-K_l(h+k)]/2,
    B(C_h b_l,S_k b_l)=0.
This follows directly from bilinearity and evenness; the sine's factor 1/i does not change its Hermitian diagonal. Denote the second kernel O_l(h,k). In particular
    B(S_h b_l,S_h b_l)=[K_l(0)-K_l(2h)]/2.
The even and odd quadrature energy sum is exactly K_l(0). By VC-01/02, nonnegativity of just this odd diagonal for all h is equivalent to RH. Half-log-prime displacements (a log2+b log3)/2 with integers a,b suffice by continuity. This is the previous coherent-difference criterion exposed by the dual triangle, not an independent proof of the global sign.

A further equivalent criterion uses only a SINGLE fixed nonzero reflected FUCC baseline k>0: the cross-odd band O_l(h,k) is bounded in absolute value for all h iff RH. Necessity follows from VB-05's bounded K. Conversely if |O_l(h,k)|<=M then |K_l(t)-K_l(t-2k)|<=2M by h=t-k. Telescoping from t mod 2k, using continuity on [0,2k] and evenness, gives |K_l(t)|<=max_[0,2k]|K_l|+2M(1+|t|/(2k)). This is subexponential, so VB-05's exact growth theorem implies RH. A dense two-prime h group is sufficient for the bound, without requiring b_l to separate every on-line frequency. In particular this special criterion retains the entire signed prime-power source; mere positivity of a finite observation bank is not its hypothesis.

If two continuous even kernels yield identical O_l(h,k) at every h for one fixed k, their difference is 2k-periodic. Two fixed baselines of irrational ratio remove this ambiguity: the difference is continuous and invariant under a dense subgroup of translations, hence constant. The shared diagonal K_l(0) fixes the constant. For an arbitrary continuous kernel this establishes exact two-band identifiability, not a stable finite-noise inversion. For the particular complete source, the preceding boundedness theorem needs only one baseline, since an off-critical exponential cannot be hidden by such a bounded periodic ambiguity.

## RF-06 — the original prime tape survives even the odd–odd projection (PROVED LOCAL)

Choose rational 0<l<log2 and a positive rational baseline k with 2k!=l (e.g. k=l=1/4). Use the complete VB-04 source, including poles, contact, archimedean series and genuine half-density weights. From VB-06 the one-sided derivative jump of K_l at t=log n is 2 Lambda(n)/sqrt n. All its other possible corners are 0,±l and signed log m centers and their ±l side shifts. At h=log n+k, the first argument h-k=log n is the specified center, while h+k=log n+2k is no corner. Indeed the latter is positive and above l; equality to another positive center or side would force log(m/n) to be a nonzero rational (2k or 2k±l), impossible by Lindemann's theorem that exp(nonzero algebraic) is transcendental. Negative prime corners are negative since l<log2. The same separation argument applies to the first center. Consequently
    partial_h O_l(log n+k+0,k)-partial_h O_l(log n+k-0,k)
       = Lambda(n)/sqrt n, n>=2.
The formula includes composites that are not prime powers, for which the jump is exactly zero. The prime labels reside in the mixed coupling of the two reflected observations, even after their individual even channels have been discarded. This is a direct further consequence of VB-06, not a new primality algorithm or claim that the band can be evaluated with no prime data. Exact infinite-resolution differentiation and correct anchor labels are part of the instrument.

The inherited VB-07 rigorous fake-six and wrong-half-density controls remain relevant. For this new odd projection the same derivative formula gives the nonzero fake-six jump log(6)/sqrt(6) when that atom is added, whereas the genuine tape has zero there; under a wrong 1/n density the jump is log p/n rather than log p/sqrt(n). This discrimination is exact analytically, not a new executed full non-Euler L-function comparison. The coupling band still needs authentic weights, Gamma and pole; the new local sign theorem below is in a prime-free short-support range, so it deliberately cannot detect such mutations there.

## RF-07 — an actual continuum local positivity theorem, and the J*0 cusp (PROVED LOCAL)

This is a new source-side sign bound, not an interpolation of the finite VB-07 grid. Use the frozen completed even primitive g(r) of VB-04, r>0. For 0<r<log2 no prime term is active, and
    g(r)=-8(cosh(r/2)-1)+(C0/2)r
          -sum_(j>=0) 4/(4j+1)^2 [1-exp(-(4j+1)r/2)],
    C0=gamma+pi/2+3 log2+log pi.
Here gamma is Euler's constant. Uniform convergence of the primitive at 0 follows from the summable d^-2 majorant; for r>0 derivatives converge normally on compact subintervals. Put q=exp(-r/2). The identity sum_(j>=0) q^(4j+1)/(4j+1)=(atanh q+atan q)/2 follows by adding their power series. Thus
    g'(r)=C0/2-4 sinh(r/2)-atanh(q)-atan(q),
    g''(r)=exp(-r/2)/(1-exp(-2r))-2 cosh(r/2).
Define L(r)=(r/2) log r + (r/2)(gamma+log(2 pi)-1). Substituting atanh(q)=(1/2)log coth(r/4) gives the exact derivative residual
    g'(r)-L'(r)=
       -(1/2)log[(r/4)coth(r/4)]
       +(pi/4-atan(exp(-r/2)))-4 sinh(r/2).
For x>0, x coth x>=1 (differentiate x cosh x-sinh x). The middle term vanishes at r=0 and has derivative 1/(4 cosh(r/2))<=1/4. The last term is <=-2r by sinh x>=x. Thus g'(r)-L'(r)<=-7r/4. Both primitives vanish at zero and the logarithmic derivative is integrable there. Integrate to obtain the unconditional exact bound
    g(r)<=L(r)-7r²/8     (0<r<log2).
Also for 0<r<=5/8 the second derivative satisfies g''(r)>=-3, since cosh(r/2)<=1/(1-(5/16)^2/2)<3/2 by its positive series, and the Gamma term is positive.

**Continuum bound.** For EVERY real l in [1/8,1/2] and EVERY 0<t<=min(l/2,1/8),
    K_l(0)-K_l(t)> t/8.
Proof: t,l±t all lie inside the prime-free interval (5/8<log2), with l-t>0. Evenness of g yields
    K_l(0)-K_l(t)=-2g(t)+g(l+t)+g(l-t)-2g(l).
The central difference of g about l is the integral of g''(l+u) against (t-|u|) on [-t,t], hence >=-3t². Using merely g(t)<=L(t) gives the lower bound
    t[log(1/t)+1-gamma-log(2 pi)]-3t².
Elementary certified inequalities gamma<3/5, log(2 pi)<19/10 and log8>2 give the bracket strictly >1/2. Therefore the lower bound >t(1/2-3t)>=t/8. The constants follow, for example, from H_32-log32<3/5, pi<22/7 and the first six positive Taylor terms for exp(19/10)>44/7, and log2>2/3 via the atanh series. The independent rational probe verifies the constant estimates and directly encloses genuine primitive differences with the entire Gamma tail for 40 test cases. The interval continuum proof is the analytic inequality above, not the tests.

The precise neutral-origin asymptotic follows from expanding the exact residual: log(x coth x)=O(x²), pi/4-atan(exp(-r/2))=r/4+O(r³), sinh(r/2)=r/2+O(r³). Hence
    g(r)=L(r)-7r²/8+O(r³), r down to0.
For the displayed width interval, uniformly in l (since g is smooth on a larger compact neighborhood of that interval),
    K_l(0)-K_l(t)
       = t log(1/t)+(1-gamma-log(2 pi))t
         +(g''(l)+7/4)t²+O(t³), t down to0.
By symmetry use |t| for a signed lag. Thus the odd-channel self-square at small h>0 is
    B(S_h b_l,S_h b_l) = h log(1/(2h))+(1-gamma-log(2 pi))h+O(h²).
This is positive locally, with a logarithmic cusp rather than a finite quadratic local metric. In any faithful positive Hilbert realization of this fixed sharp-box translation family the norm of the difference of the reflected observations divided by h diverges, so the vector path does not possess an ordinary norm derivative at the anchor. The sharp-box observer is not a smooth generator-domain vector. Smooth windows can change the sensitivity law and must be treated separately. No infinite operational information follows from the mathematical cusp; finite precision, noise and acquisition cost remain. The bound is entirely archimedean in this narrow range, so the hard source-specific all-lag prime-window estimate remains unpaid. It proves one continuous region of the one-sided contrast criterion, not the absolute two-sided bound for all lags or full positive definiteness.

## RF-08 — native sine susceptibility and doubled-clock Gandalf (PROVED LOCAL)

Let U be the unitary permutation of a cycle of N marked addresses, with normalized or counting inner product (use consistent adjoint). On that finite space C_h,S_h of RF-04 give
    S_h²=(2I-U^(2h)-U^(-2h))/4=Delta_(2h)/4.
Let d=gcd(N,2h) (including h=0, d=N), L=N/d. The permutation U^(2h) has exactly d disjoint cycles of length L, so rank S_h=N-d and the kernel is constant on each such cycle. The Moore-Penrose inverse on the orthogonal complement, extended by zero on the kernel, is
    (S_h²)^+=4 Delta_(2h)^+=2 chi_(2h),
where chi_(2h)=2 Delta_(2h)^+ is precisely the GA-03 inverse Green susceptibility for the doubled-clock permutation, with its full kernel removed. On a component, use the actual U^(2h) cyclic coordinate j=0,...,L-1. Its inverse column is
    G(j)=[L²-1-6j(L-j)]/(3L).
Summing gives zero, and direct finite difference gives [2G(j)-G(j-1)-G(j+1)]/4=1_(j=0)-1/L, including L=1 and the repeated adjacency for L=2. Thus this is the inverse column without appealing to unverified Fourier numerics. The exact trace is
    Tr (S_h²)^+ = d(L²-1)/3.
Equivalently this follows from GA-04 on each cycle. A positive Hilbert-space correction to an odd-channel signal must pay the inverse on its accessible complement; directions in the kernel cannot be recovered through that odd probe. For the actual R4 residue cycle N=3^m with h=1, doubling is invertible modulo N, so there is just the one constant dark mode and trace (N²-1)/3. For even N the alternating (Nyquist) mode is dark for all integer sine shifts; changing the odd lag alone cannot recover it. The anchor difference I-C_1 detects it, with exact identity
    (I-C_1)^2+S_1²=2(I-C_1)=Delta_1.
The combined readout misses exactly the invariant constant for a single full cycle. Even on odd N, small sine near the Nyquist angle can be poorly conditioned, and the complete inverse trace grows quadratically. To pass to the continuum inverse Hamiltonian one must transport the doubled cyclic coordinate; do not silently identify the two frequency labels or claim a uniform gap. This is a concrete operational refinement of the Gandalf aperture: the reflection measures directional distinctions, and its inverse weights their recovery in a specified cyclic instrument. It is not a proof that the physical or selected BBP carrier follows this idealized circle.

## RF-09 — validation, limitations and next test

Executed exact connector JS reflected_cucc_probe.mjs: 2628 actual cycle/orbit decompositions (N=1..72, all h modulo N), 127020 inverse-column finite difference checks, 2628 two-way and 2628 four-way positive cyclic norm checks, 900 signed cross-parity coupling checks and 900 signed four-way splits with 900 negative-odd hostile examples K(t)=1+t², 12285 actual reflected positive-integer source pairs (m=0..11, anchor in [4*2^m,5*2^m), h=1,2,3; 36855 history replays counted with repeated anchors), 625 exact integer SL2 inverse/even/odd matrix cases, 5184 positive-precision allocation cases checked for a fixed nonorthogonal rational unit direction. All passed. The continuous optimum is proved in RF-03, not inferred from those sampled designs.

Independent local Python reflected_cucc_independent.py executed at /mnt/data/succ_reflection; Git blob 6790f38655f285c3ab277b6ee92e3d277bddb059 matched remote committed readback. 105 exact Gauss-Jordan inversions on original full sine-square matrices (N<=14, all h), verifying the projection and trace independently of the closed inverse column. Forty direct completed-source interval contrasts at l=1/8,1/4,1/2 and t=j/128 inside the RF-07 domain, all lower bounds >t/8. The genuine primitive is evaluated with outward rational arithmetic (grid10^-30); finite Gamma sum J=512 has one-sided negative remainder bounded in magnitude by 4/(4J+1)^2+1/(4J+1), from the integral comparison. The intervals include contact, pole and full Gamma error. The log2 guard proves NO prime powers are active at those support points; this is a consequence of the complete source, not a truncated fake source. Euler-Maclaurin, Taylor/Machin and geometric log remainders are explicit. Raw receipt stores counts and selected exact interval endpoints. Both methods authored by the same model; not independent human review. No nontrivial zero locations or independent RH theorem used to pass signs. Theorems are scoped algebraic/analytic deductions, not universal conclusions from finite validation.

**Disclosed:** RF-01 actual reflection and exponential distinction; RF-02 common generator family and native affine lift classification; RF-03 paid conditional optimum; RF-04 complete reflected quadratures and signed conservation; RF-05 equivalent fixed odd diagonal and bounded cross-band criteria (classical Suzuki and VB/VC inputs); RF-06 original prime jump identification after odd projection; RF-07 continuum local bound and logarithmic cusp; RF-08 finite native sine inverse trace. **Refuted:** a computed reflection gives independent new information; fixed affine average survives exponentiation as the same additive anchor; normalized positive observer diagonals or a conserved quadratic sum imply positive odd sector; every sine probe on any finite cycle separates all nonconstant modes; the sharp box has a finite quadratic information metric at zero. The cited source-side local positivity is prime-blind, as predicted, not proof that arithmetic couplings enforce all-lag positivity.

**Next proof frontier:** use the odd–odd source kernel outside the archimedean-only range, explicitly resolving all prime activation corners and the pole growth. Seek a uniform boundedness estimate of RF-05 for one fixed nonzero reflected baseline, or a global nonnegative odd diagonal, without assuming a positive Hilbert representation. Test actual complete-source fake-six, wrong half-density and matched-conductor non-Euler controls at prime-active lags before any global source conclusion. For the native Collatz/FUCC problem, identify actual phase-carry-dependent independent sensitivity directions and a paid common-source observation law; the finite cycle filters and optimal abstract linear design are not an all-history estimate. For BBP preserve original-zero anchor, all four signed poles and exact phase marks; a reflected clock code can survive a wrong digit tape. For GR/ER=EPR distinguish arithmetic parabolic/elliptic/hyperbolic coordinates, selected state, metric, stress dynamics and operational covariance; no physical geometry established by this packet.

Full repo checkout and required provenance/root unit/observer/ordinal/Lean suites not executed locally. Hosted CI checked separately. No main/core/archive/canonical-ledger updates, merges, tags, releases or manual CI dispatch.
