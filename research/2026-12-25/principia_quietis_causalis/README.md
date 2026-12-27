# PRINCIPIA QUIETIS CAUSALIS
## The Talisman admission contract, chronological Gamma heat, vanishing frame motion, and a faithful correlated vacuum

Research-only child of [NAVIGATIONIS #1067](https://github.com/femboy2112/SUCC/pull/1067), pinned 186a4f320f5ea1725d410d7169c7347af57f5693. Original TALISMAN #746 TA-01/05/07/11/12 (probe compiler, distinct structural/statistical deficit); LOCAL CONDUCTOR #747 LC-01–04; RESONANTIAE TALISMANIS #1051 RT-04/05/06; VACUI #826/#827 VA-01/02/03/04 (root-preserving vacuum and path coverage); TRANSDUCTIONIS #832 TR-01–04 (hidden rail energy-routing model); VIATORIS #1065 VI-06/07; NAVIGATIONIS NC-01–09. Older donors are read-only and cited at actual commits in SOURCE_BLOBS.txt. Chat intent: the Talisman is coupled to hidden carrier rails; an observer can walk until its correlations appear vacuum-like, or its frame can deform until relative motion dies. The earlier hidden-oscillator model and finite quantum energy-routing model are NOT identified with the arithmetic semigroup or an actual physical heat bath.

**Steelman:** there should be a source-faithful way to trade chronological observation motion for a deformed frame which yields the same observable covariance, retaining hidden carrier information. Genuine vacuum cannot be defined by making the absolute mode inaccessible. We give an exact native Gamma polar/heat factorization, a two-rail source admission test, complete hidden-variance ledger, a precise frame-velocity estimate, and two equivalent quantitative absolute gates. No proof of actual absolute cancellation, no temperature/black-hole/quantum/thermodynamic law derived. A mathematical heat semigroup on a declared chronological index is not physical vacuum heat.

## QC-01 — Recover the original Talisman; instantaneous supports constrain a hidden historical direction

The original Talisman was a portable source-attested BBP query grammar, not an oracle (TA-01). Its full source map gives real, dyadic and odd-primary observations, with residual target ambiguity kept distinct from statistical deficit (TA-12). The local conductor construction is more specific than NAVIGATIONIS's historical-denominator class.

Let b=16 and h0=2n-1 (do not confuse with a Fourier harmonic h). Original P and Q forcings from LC-01:
```
rP = 4/(8n-7)-1/(2h0)-1/(8n-3)-1/[2(4n-1)],
rQ = 2/(4n-3)+2/(8n-5)+1/(2h0)-1/[2(8n-1)].
EP = lcm(h0,4n-1,8n-7,8n-3),
EQ = lcm(h0,4n-3,8n-5,8n-1).
g_n = gcd(EP,EQ) = lcm(3,2n-1).
g'_n = gcd(den rP,den rQ) = g_n/3^[n=8 mod9].
```
The latter two equalities are the exact LC-01 theorem, not inferred from finite tests. Keep the full exact d_n=rP-rQ (the historical difference rail), not just the common completed period. Let E=lcm(EP,EQ), A=EP/g, C=EQ/g. From the exact signed d_n alone with declared envelopes, LC-02's CRT decoder gives phase
```
gamma_n = [E d_n C^(-1)]_A / EP (zero if A=1).
```
LC-02 proves gamma_n=rP(n) for n>=2, gamma_1=rP(1)-3, using source positivity and 0<rP(n)<1/g_n. Use U^P_n=V_n+3 b^(n-1), V_0=0, V_n=b V_(n-1)+gamma_n. The original Q raw path is U^Q_n=U^P_n-Delta_n, where Delta_n is the actual accumulated signed null forcing; not another independent cofactor. Integer difference 3 b^(n-1) remains in the lift, although irrelevant to integer Fourier phases. With H_n=lcm(g_1,...,g_n), theta_n={H_n V_n}, k_n=floor(H_n {V_n}), the LC-04/RT-04 carry is exactly the NC-01 raw navigation map at n>=2. **Initialization correction:** original LC has H_1=3; NC's raw H_1=1. For n>=2 both are odd LCM through 2n-1; the integer difference above makes their selected rational phase, theta and k identical at these clocks, not a blanket equality of first-step conductors. Replay verifies both independently.

**New comparison of admissible perturbation classes.** At a nonbirth n, NAVIGATIONIS NC-08 allows a common historical edit e=d/H_n. If only P is edited while Q is authentic, the exact null force changes by e. If both are edited by e to preserve the null, simultaneous instantaneous envelope admission forces g_n e integer; actual reduced support forces g'_n e integer. Thus local edits are a strict sublattice of the historical edit register:
```
historic price |H_n e| >= H_n/g_n for every nonzero admitted shared edit,
historic price |H_n e| >= H_n/g'_n under actual reduced supports.
```
This is immediate from integrality and H_n divisible by g_n. LC-03 proved the stronger source uniqueness under the authentic tiny-force interval. For n>=2, two values in [0,1/g_n) with difference in (1/g_n)Z must agree; the local Talisman forbids every nonzero common shadow satisfying this interval. A common edit o(1/n) fails local admission eventually if nonzero, since g_n<=3(2n-1). RT-06 constructs critical O(1/n) positive locks if the tiny-force condition is dropped; do not claim support or null alone suffices.

We re-read the exact three NC-08 finite mutations from its committed receipt (NOT freshly chosen offsets), including the s=638 edit from the prior two-edit history. All violate both local integer tests g e and g' e, despite H e integral. Explicitly at s=638, g=1275, reduced g'=425 (ternary nine-clock loss). The tiny edit is below the smallest local impulse and its very large conductor price is still BELOW the smallest price of an admitted nonzero shared offset. All exact numerator/denominator costs are in the receipt. Thus the original hidden Talisman rail contract detects precisely the new NAVIGATIONIS shadow. It is not necessary to posit new physics for this discrimination. This pays a SOURCE-selection obstruction, not the STATISTICAL signed-discrepancy estimate. TA-12 already separated the two. No step infers existence of a source-admissible changed force from nonnormality of the actual source.

## QC-02 — Native chronological Gamma has an exact transport/heat polar factorization

Let X>=2 be an integer shell length, H_X=L²([X,2X), counting/X). S on this finite auxiliary matrix is the cyclic forward shift S f(n)=f(n+1) with circular wrap at 2X. S* is backward shift. This is a computational boundary convention, not a periodic BBP source; QC-05 bills the physical boundary. Use q=1/16, s>=0 the native continuous Gamma order/time parameter, NOT clock index or temperature. Set
```
G_s=(1-q)^s (I-qS)^(-s)
    = sum_(j>=0) k_s^q(j) S^j,
k_s^q(j)=binom(s+j-1,j)(1-q)^s q^j  (s>0).
```
G_0=I (point mass at zero). This is GC's normalized kernel on a declared forward aperture. Positive unit mass; all ages beyond X retain their winding label until periodization. Since q<1, operator norm series absolutely converge:
```
log G_s = s sum_(m>=1) q^m/m (S^m-I).
D_q = sum_(m>=1) q^m/m [I-(S^m+S^(-m))/2],
A_q = (1/2)sum_(m>=1) q^m/m [S^m-S^(-m)].
```
D_q is positive self-adjoint, A_q skew-adjoint, both functions of one normal unitary so commute. Positivity from <f,(I-(S^m+S^-m)/2)f>=||f-S^m f||²/2. Exact factorization:
```
G_s = exp(s A_q) exp(-s D_q),
G_s^*G_s = exp(-2s D_q).
||G_s f||²=||exp(-s D_q) f||²=<f,exp(-2s D_q) f>.   (QC-2)
```
This is a native realization of walking vs a deformed observational frame with identical QUADRATIC response. The vectors are not necessarily identical: the unitary phase exp(s A_q) remains. Signed linear/heterodyne observations must transport this phase, not discard it. On eigenvalue exp(i theta) of S,
```
d_q(theta)= (1/2) log[1+2q(1-cos theta)/(1-q)^2],
a_q(theta)=sum_(m>=1) q^m sin(m theta)/m,
G_s(theta)=exp(-s d_q(theta)+i s a_q(theta)).
```
D_q is a symmetric continuous-time jump Laplacian: jump +/-m with rate q^m/(2m); all rates summable. Thus exp(-sD_q) is a positive mass-preserving heat kernel on this declared finite chronology (compound-Poisson law). G_s itself is one-sided compound Poisson with jumps +m at rate q^m/m, equivalent to the negative-binomial law; the expectation of age is s q/(1-q), variance s q/(1-q)^2. The symmetric heat is the polar attenuation of precisely this arithmetic walker, not an arbitrary inserted smoothing model. No thermodynamic entropy, fluctuation-dissipation temperature, spacetime heat or physical frame velocity claimed. This exact result extends the normalized Gamma chronology and VA-02 root-preserving obstacle.

## QC-03 — Motion can die, yet absolute orientation survive; full heat/hidden rail ledger

For |f_n|<=1 define R_s=||G_s f||² and C_s=<G_s f,D_q G_s f>. Differentiate QC-2 on finite Hilbert space:
```
R'_s=-2 C_s,
R_s+2 integral_0^s C_u du=||f||²,
C_s=(1/2)sum_(m>=1) q^m/m ||(I-S^m)G_s f||².
```
All dissipation is a loss in the SELECTED linear projection, not destruction of source history. Kernel constants remain bright: since G_s 1=1 and G_s*1=1,
```
R_s=|mean f|²+||G_s(f-mean f)||² >= |mean f|².
```
For fixed X, D_q has kernel exactly constants (the m=1 positive term) and R_s->|mean f|² as s->infinity. Uniform spectrum gives C_s<=||f||²/(2 e s) for s>0, by max_{d>=0} d exp(-2s d). Thus relative step motion satisfies ||(I-S)G_s f||² <=2 C_s/q. The skew-frame motion generator is also quantitatively controlled: using |sin(m theta)|<=m|sin theta|, |a_q(theta)| <= q |sin theta|/(1-q), and sin² theta<=2(1-cos theta), d_q(theta)>=q(1-cos theta), 
```
||A_q G_s f||² <= [2q/(1-q)^2] C_s = O_q(1/s).
```
This supplies an explicit meaning of a deformed frame approaching rest along this operator path. For a reparameterized motion sigma(t)>=0, sigma'(t)=v(t)>=0, the path derivative is v(t)(A_q-D_q)G_sigma f. If v(t)->0 but sigma(t) remains bounded, derivative can vanish without reaching the heat limit. Even sigma->infinity does not remove the constant root. This is a statement about integrated operator action and speed, not physical geodesic motion. Do not interchange s->infinity at fixed X with the arithmetic growing-shell limit.

There is an exact hidden-age rail on the same marked carrier:
```
sum_j k_s(j)||S^j f||² = ||G_s f||²+
                        sum_j k_s(j)||S^j f-G_s f||² = ||f||².
```
The term on the right is a conditional-variance identity, which equals
```
(1/2) sum_(a,b) k_s(a) k_s(b) ||S^a f-S^b f||².
```
Proof expand squares and use the linear weighted mean and unitary shifts. It equals the integrated dissipation above, hence the complementary hidden ledger can be read either from pairwise transported differences or from the rate of attenuation. A corresponding isometric record is f -> (G_s f,(I-G_s*G_s)^(1/2) f); the physical TR battery/receiver is a distinct model. This is an exact mathematical version of the original Talisman's hidden rail: neither observing motion nor a frame deformation licenses erasing the routed variance. The observed root cannot be moved into that hidden variance by any mean-preserving convolution. A locked input f=1 yields zero motion, zero heat dissipation, zero centered covariance and retained R_s=1 for EVERY s; a true null observation must reject it. The periodic zero-mean rotor control does decay; neither is an actual BBP source. Slow nonzero Fourier modes on growing rings can have vanishing step motion and order-one R_s at s=o(X²), even with mean zero. So velocity decay is weaker even than finite-band escape. Compare VA's fixed gain condition and RT-05's forbidden-seed control.

## QC-04 — A Gamma fleet has a second hidden rail: shape interference, not independent sources

VI-06 defines genuine ages on nonnegative integers K_M(j)=1/S0 sum_(s=1)^S0 k_s^q(j), S0=floor(M(1-q)/(2q)). Its mean <=M/2 and omitted j>=M mass tau_M<=2/[M(1-q)]. Retain shape and age jointly; K_M is not claimed a shape semigroup. Define F_M=1/S0 sum_s G_s on the circular shell. It is convolution with the periodization of K_M. Exact normal-operator identity for any probability kernel K on the cyclic group:
```
F_K*F_K = convolution by C_K = reverse(K)*K,
||F_K f||² = sum_d C_K(d)<f,S^d f>,
||f||²-||F_K f||² = (1/2)sum_d C_K(d)||f-S^d f||².
```
C_K is symmetric, positive and normalized. For single Gamma, it is exp(-2sD_q); for a fleet it need not be a heat SEMIGROUP or a single exp(-2sD_q). Preserve the extra shape rail:
```
||f||² = [||f||²-mean_s ||G_s f||²]
       + mean_s ||G_s f-F_M f||² + ||F_M f||².
```
Both hidden terms nonnegative, first within-order attenuation, second between-order coherent variation. Thus neither averaging normalized heads prematurely nor interpreting the order ensemble as independent data is valid. Shape-dependent unitary phases can interfere in the fleet, so do not discard them before summing G_s. This identity differs from RT-10 which projects multiplication by the absolute phase onto an age/rail reference span; they share a Hilbert decomposition, not interchangeable energies.

**New exact age-translation control.** For j>=0,
```
K_M(j)= (1-q)/(q S0) Pr[W_(j+1) <= S0-1],
```
where W_(j+1) is a comparison negative-binomial failure count before j+1 successes of probability q (its probabilities are q^(j+1) binom(j+r,j)(1-q)^r). This follows by summing k_s after r=s-1. Couple W_(j+1) as sum of j+1 nonnegative geometric failure counts, so K_M(j) is nonincreasing in j. This comparison is about the deterministic kernel, not randomness of BBP. For zero-extension to Z, exact total shift variation:
```
||K_M - shift_1 K_M||_1=2K_M(0),
K_M(0)=(1-q)/(q S0) [1-(1-q)^S0] = O_q(1/M).
```
Hence for U_L the uniform 0,...,L-1 forward aperture, ||K_M-K_M*U_L||_1<= (L-1)K_M(0) by telescoping translations and averaging. Periodization can only decrease these l1 differences. This is a distinct improvement over a single Gamma order (whose translating width grows as sqrt(s)); it is a consequence of retaining all order labels, not bootstrapping independence. The root remains exactly protected.

## QC-05 — Authentic chronological boundary and cofactor/attention lifts

Circular wrap is not the source. For the literal phase f_n=e(hG_n) on the real ordered clock tape, at a start n the forward k_s or K_M observation uses true n+j, never reuses the opposite shell's mark. The probability-weighted fraction of starts for which a wrapped label was used is <=E[J]/X (for age j it is min(1,j/X)). For |f|<=1 the L1 discrepancy between true forward response and circular computation is <=2E[J]/X and the squared-L2 discrepancy <=4E[J]/X. Since both magnitudes <=1, the difference of their squared norms is <=4E[J]/X. The finite receipt returns this exact mean-age bound, capped by one for energy. A finite aperture that cannot query past the right endpoint marks those ages missing and uses the same budget; it is not legitimate to call the circular predecessor authentic. For the symmetric frame exp(-sD_q) analogous boundary cost uses expected absolute displacement <=sqrt(s q/(1-q)^2), from the symmetric compound-Poisson second moment. This is a declared readback/proxy using same cocycle, not backward physical access. Shape-tail tau and any input phase interval error are separate from boundary. For age/order labels retained before periodization, all hidden variance terms admit the same marked common-carrier interpretation. Cyclic heat exact algebra is sufficient to define a finite instrument, not an actual topological assumption on pi.

At every raw endpoint n>=X, LC-04/RT-04 and NC-03 give authentic phi_n=e(h k_n/H_n), 
```
|phi_n - f_n|<=7|h|[1/H_Xhist+47/(225(X+1)^2)].
```
Here H_Xhist denotes historical conductor H_n at n=X, not Hilbert shell length. For all fixed h this is small; the whole null-derived cofactor is used. Positive averaging/heat are contractions, so this error is not amplified in the filter. Source reconstruction and phase intervals remain charged; don't approximate a large unwrapped future exponent without the NC sublog bound.

For primitive h, VI-07 uses a separate common-age native Gamma fleet, same-endpoint raw deck and virtual score with opposite heads and held normalizers D_+,D_-. It gives the certified asymptotic readout b_X(n)=B_h(n)/c_h, c_h=1/(2pi²h²), with ||b_X-f||_2=O_h((log X)^(-1/3)) conditional on FO-02. Now apply the QC chronological F_M *after* this readout (different axis than its birth-age scores; do not silently collapse the two ages). Contraction preserves calibration, and mean b_X=H_X(h)/c_h exactly under cyclic convolution. Finite probes compose the actual VI heads (including signed normalizers and shared omitted tail) with a second integer Gamma on endpoint chronology, enclose dividing by c_h and propagate the phasor box error. The readout is not a unit phasor at finite X; its bound C_b/|c_h| and interval uncertainty are accounted for. The analytical statement requires only the L2 calibration; no assertion of a calibrated numerical asymptotic constant in the finite receipt.

## QC-06 — Quantitative faithful vacuum criterion from NAVIGATIONIS (conditional absolute cancellation)

Define f=e(hG) on each integer shell. Ordered path means A_L f=(1/L)sum_(0<=j<L) S^j f. The cyclic mean differs in L2 from the physical moving mean by <=2 sqrt((L-1)/X). Normality implies, for every FIXED L, ||A_L f||² -> 1/L: expand the pairs, use Weyl for each nonzero fixed integer h(b^j-b^i), and pay the circular boundary. With NC-03's exact short cofactor path P_L, good-start energy E_X(h,L), event-miss fraction rho_X, and projection error eta_X, we have
```
||A_L f||_2 <= sqrt(E_X(h,L)) + sqrt(rho_X) + eta_X
              + 2 sqrt((L-1)/X).
```
Proof true block squared magnitude on omitted starts <=rho, triangle on good subset, and the NC-03 pointwise cofactor error. Using QC-04 shift-variation and contraction,
```
||F_M f||_2 <= ||A_L f||_2 + (L-1)K_M(0)||f||_2.
```
For any M(X)->infinity this bound using FIXED L establishes that if the source is normal, limsup ||F_M f||_2 <=1/sqrt(L); then L->infinity. Converse for all integer shells and fixed primitive h by exact mean preservation and Weyl/VI-09. For the literal chronological aperture require M=o(X) to pay boundary; for NC source-word reconstruction use sublog lengths.

**Quantitative bridge:** choose L=max(1,floor((log_b X)^(1/3))), M=max(2,floor((log_b X)^(2/3))). Then sqrt(rho_X)=O(log^-1/3), L/M=O(log^-1/3), eta_X=o(log^-1/3). Combine QC-05 VI-07 calibrated b_X:
```
|H_X(h)/c_h| <= ||F_M b_X||_2
              <= sqrt(E_X(h,L))+O_h((log X)^(-1/3)).   (QC-6)
```
The left is exact (cyclic mean), the upper bound uses literal FO and NC statements. Thus vanishing the **faithful uncentered** Gamma-filtered energy of actual two-head response, for every fixed primitive h and all integer shells, is equivalent to base-16 normality. This is an equivalence of operational tests under the stated assumptions, not a proof of E_X->0 or of vanishing heat. The full hidden age/shape ledger has unit norm in the ideal f case; the vacuum condition is exhaustion of variance into the hidden rail, preserving source and absolute calibration. We have not shown that exhaustion, and merely setting detector gain or clock speed to zero cannot do it. This gate is a faithful extension of older VA-02 compatible with the quantized NC cofactor path; the whole carrier remains present.

For a single shape s(X)->infinity, the same qualitative equivalence holds when s=o(X) for physical boundary. Indeed k_s(j+1)/k_s(j)=q(s+j)/(j+1) for integer s≥1, hence unimodal and l1 translation variation=2 max_j k_s(j). The latter tends zero at O_q(s^-1/2): Fourier coefficient bound by integral of [(1-q)^2/((1-q)^2+2q(1-cos theta))]^(s/2), which is <=C exp(-c_q s theta²) on [-pi,pi] for fixed q (continuous positive ratio log(1+c(1-cos theta))/theta² extends with positive limit at zero). The integral is O(s^-1/2). Repeat fixed-L argument with that variation. The single shape heat spectral criterion is exact: write normalized temporal Fourier mass sigma_X(d) on eigenvalues of D_q, total 1 for f; for any R>0,
```
e^(-2R) sigma_X([0,R/s]) <= R_s <= sigma_X([0,R/s])+e^(-2R).
```
Thus vanishing R_s iff all fixed R scaled low-dissipation masses vanish. The source problem is low-frequency energy in the actual chronology (including zero), NOT lack of response to low frequencies. A slow frame can be stationary while this spectral mass is large. For the fleet, additional order phase variation may narrow the response: |Khat(theta)|<=2K_M(0)/|1-exp(i theta)| via the translation identity, and |1-Khat(theta)|<=E[J]|theta|. Hence a very low band persists, a band far beyond 1/M is suppressed. Do not treat the fleet as a single shape heat or infer uniform growing-mode calibration.

## QC-07 — What "correlations indistinguishable from vacuum heat" can mean

For the authentic forward orbit, f(n)=e(hG_n), G_(n+d)=b^d G_n. On full chronology, finite positive kernel K on nonnegative ages (or probability with finite first moment), the squared mean response has a genuine lag expression:
```
E_K(X,h) = sum_j K(j)^2
          +2 sum_(d>=1) C_K^full(d) Re W_X(h(b^d-1))
          + O(E[J]/X),
C_K^full(d)=sum_(a>=0) K(a)K(a+d),
W_X(m)=X^-1 sum_(X<=n<2X) e(mG_n).
```
Expand the squared mean and use exact transported charge h(b^a-b^b); factoring out b^min(a,b) shifts the true shell by min(a,b). Each shift changes the mean by <=2 min(a,b)/X (cap by 2); weight sum controls error by mean age. This proof includes the full infinite tail by absolute summability (kernel mass one). Cyclic-to-true heat adds QC-05's O(E[J]/X). The diagonal K² is the **Haar shared-origin vacuum reference**: integrating e(h(b^a-b^b)x) over uniform x gives zero off diagonal and one on diagonal, with no independent sample at each age. For K_M, diagonal O(1/M) by VI-06. The actual signed residual is exactly the lag correlation above (plus boundary), a Gamma-shaped Fejer gate complementing NC-07. Its vanishing on the original source is the unpaid arithmetic estimate. No CP-15 normalized innovation result is identified with these uncentered absolute lag moments. No uniform FO-02 for growing m=h(b^d-1) claimed: if using bridge calibrations termwise for a FIXED finite bank, pass to large X first and retain the remaining age weights. The direct raw cofactor route avoids asserting that a growing-frequency analytic estimate is known.

Higher correlations cannot be identified with independent heat noise. For any finite fixed collection (h_i,d_i), integer h_i and nonnegative shifts d_i, exact joint product on SAME endpoint:
```
prod_i e(h_i G_(n+d_i)) = e(Qword G_n),
Qword=sum_i h_i b^d_i.
```
The Haar shared-origin comparison has mean 1 for Qword=0, 0 otherwise. Zero-charge correlations must survive even in a normal orbit. Example h=(16,-1), d=(0,1), product identically one, not the product of individually vanishing means. Every fixed nonzero total charge tends zero iff normality (single h is included); for fixed words, tail and cofactor error controlled by 7|Qword|(1/H_Xhist+T_X) if joint phase computed at the starting clock. For the heat instrument, form the joint word BEFORE filtering, preserve charges and normalizers; one protected root per nonzero charge. Thus "correlations indistinguishable from vacuum heat" means indistinguishable from this *declared Haar orbit plus heat lens* on target-relevant joint tests, not independence, identical temperature, absence of microscopic information, or literal physical vacuum. A frame which loses the detector gain or discards zero-charge labels does not pass. The original chat distinction between hidden rail entropy, physical recoil and arithmetic causal relation is preserved.

## Verdict and next lamp

PROVED LOCAL: LC native two-rail admission identifies the NC shadow as illegal, exact operator polar walk/heat equivalence, variance and shape ledger, motion damping with absolute-root floor, fleet translation bound, exact Haar reference and charge conservation. PROVED conditional on pinned FO/VI and NC sources: quantitative cofactor-to-faithful-vacuum criterion; the actual cancellation remains OPEN. All equivalences use actual integer shells, fixed harmonics, explicit orientation and mass; no proof from stationary frame or thermal resemblance. Physical hidden-oscillator and TR energy routing require a separate action, detector calibration and momentum/energy ledger, not furnished by these Fourier identities. The neutral Talisman in earlier discussions neither creates energy nor makes arithmetic correlations independent; here "heat" denotes exactly the symmetric jump semigroup and conditional variance. No new canonical status or flagship proof.

Next lamp: exploit the *literal null-derived gamma_n and integer cocycle* admitted by LC-02/04 to lower-bound the actual within-age and between-order hidden variance by 1-o(1), or directly bound the signed cofactor occupation/low-temporal-frequency mass. Every proposed source inequality must fail on the NC historical-denominator shadow for an explicit local reason and on RT critical-scale O(1/n) edits for the admitted force-scale reason. Local rigidity excludes shadows, but cannot supply the distribution estimate by uniqueness alone (TA-12). Use actual selected words and pay every nonbirth carry, all age/shape and normalizer, boundary and rounding costs. This is the genuine remaining proof obligation.
