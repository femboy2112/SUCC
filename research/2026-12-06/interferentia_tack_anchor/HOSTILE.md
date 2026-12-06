# TACK — precision debt and the indispensable source coupling

## TA-06. Exact conditioning of the naive spectral anchor decoder

The formula TA-1/2 can be evaluated in several ways. The straightforward alternating binomial evaluation is badly conditioned; do not silently convert the full spectral logarithmic derivative to a small finite numerical witness.

For n>=1 set m=8n. F(k)>0 for real integer k>0 by the positive odd-kernel formula (RHF-03). Let
    Delta_n=-sum_(k=1)^m binom(m,k)2^(m-k)(-sqrt2)^k F(k)>0,
    S_n=sum_(k=1)^m binom(m,k)2^(m-k)(sqrt2)^k F(k).
Here S_n is the absolute weight sum of the original formula, not an energy. If each nonzero F(k) is independently perturbed by relative error of magnitude <=epsilon, the worst absolute error of the linear binomial evaluation is EXACTLY epsilon S_n (choose signs aligned with the binomial coefficients). Its componentwise relative condition number is S_n/Delta_n. This error model concerns the unnormalized F samples; errors constrained by a common analytic field need not be independent.

Since omega_Y=(1/4)d log G and log G vanishes at both t endpoints,
    Delta_n=2n int_0^1 t^(8n-1) log G(t)dt.
This is a positive integral. log G(t)=2(1-t)+O((1-t)^2) uniformly near t=1, with bounded quadratic remainder on the whole interval (G smooth positive there). Beta integration gives
    Delta_n=1/[2(8n+1)]+O(n^-2).
In contrast,
    S_n=int_-L^L (2+sqrt2 exp(y))^m d(y)dy
       =int_1^2 (2+w)^m d(log(w/sqrt2))dw/w.
The smooth amplitude at w=2 is d(L)/2=1/4, because g(L)=2 in #712. Write the amplitude as 1/4+O(2-w); integrate the constant exactly and the remainder against (2+w)^m. The constant contributes (4^(m+1)-3^(m+1))/(4(m+1)), the remainder O(4^m/m^2) by direct beta integral. Hence
    S_n=(1+O(1/n))4^(8n)/(8n+1),
    S_n/Delta_n=(2+O(1/n))4^(8n).                       (TA-8)
The ratio is exponentially large. This is the sharp asymptotic for the stipulated independent relative sample error model, not a computational lower bound for all algorithms. The positive real integral for Delta_n avoids that alternating cancellation. The dyadic polynomial method TA-04 avoids numerical spectral samples entirely.

For the simple integer quantization TA-2, sufficient independent relative spectral precision is epsilon S_n<1/(2 Lunion_n). By #709 the union envelope has log Lunion_n=(8+o(1))n. Consequently this particular uniform-error rounding certificate requires about (16+8/log2+o(1))n bits of componentwise relative precision (with strict slack); this number combines the binomial error and the denominator envelope. It is not a lower bound on the information content of pi nor a speed claim. In particular, the positive-real sign of F'/F alone is far weaker than full exact sample information, and numerical zero product truncation cannot be asserted to recover anchors without rigorous error control.

## TA-07. Same entire radial logarithmic derivative, opposite truths if angular coupling is relaxed

Here is a matched-carrier firewall to the tack strategy. It is in an explicitly enlarged real positive moment-density class, NOT the exact rational eight-lane grammar or the fixed P,Q source. Define t(y)=2-sqrt2 exp(y), y in [-L,L], and increasing-y densities p=(a+d)/2, q=(a-d)/2. These are strictly positive in the interior by the known source polynomials; endpoint vanishing does not matter. Reflection exchanges p and q. For a signed even continuous bump b(y) compactly supported strictly inside (-L,L), replace p,q by p+b,q+b. Small enough bumps preserve positivity. The entire radial field F, its entire log derivative wherever defined, every derivative at zero, and all radial state differences including Delta_1 are EXACTLY unchanged. The original angular/radial relation h a=(2-c)d generally fails, because a changes by 2b while d stays fixed.

For every finite N we can also match the first N actual P and Q forcing values while changing their common completed endpoint through a nonempty interval. In the source moment convention, the nth forcing is the integral of (16-t^8)t^(8(n-1)) against p or q. Set w=2-t and
    K_j(w)=(16-(2-w)^8)(2-w)^(8(j-1)), 1<=j<=N.
For even b only the evenized functions K_j^+(y)=[K_j(w)+K_j(2/w)]/2 matter. The constant 1 is NOT in their finite linear span: they are Laurent polynomials in w, with largest positive degree exactly 8j and nonzero leading coefficient, so in a nontrivial combination the highest degree cannot cancel. Choose a continuous even nonnegative weight chi supported on [-a0,a0], 0<a0<L, positive on the interior and vanishing at endpoints. Orthogonally project 1 in L2(chi dy) onto the span of K_j^+, and let h0 be the residual. Independence implies h0 is nonzero, continuous and even. Set b=epsilon chi h0. All first N forcing moments of both charts agree exactly with the original; the endpoint difference is epsilon int chi h0 dy=epsilon ||h0||^2. For small signed epsilon positivity holds and the common endpoints fill an interval about pi/16. Both perturbed carriers use literal zero seed, and their state differences are exactly those of the original pair at all clocks. Their individually completed orbits approach their corresponding endpoints by the geometric Green-tail argument. Pick an endpoint normal in base 16 and another nonnormal (e.g. a rational in that interval, or an irrational with square-position sparse nonzero digits as in #706). Thus the two variants have opposite endpoint normality but identical retained radial field, logarithmic derivative, calibration and prescribed finite forcing history.

This extends the #706 matched observation controls to the actual reflected log derivative: even the complete radial spectral information is insufficient unless the exact angular coupling is retained. These real perturbations do NOT in general have rational forcing at every clock, so their arithmetic lattices are not claimed to be #709's CRT lattices. They do not satisfy TA-3 or literal four-pole source identity, and are not a counterexample to an original-source normality theorem. They specifically falsify any inference of selected normality based only on the radial log derivative and the one tack. The fixed kernel relation is a genuine extra source constraint.

There is also the established changed-seed control: on the original forcing choose a common non-authentic seed -pi/16 for P,Q. Every radial observable, exact null state and spectral forcing identity is unchanged, while the completed orbit locks. This does not preserve the literal zero seed or the rational-state lattice; it shows why source data or cancellation without the selected initial condition is inadequate. No proof based solely on the sign of F'/F can resolve these rivals.

## Next discriminating target

Use the actual TA-7 rational boundary forcing and the retained TA-2 anchors (including #712's fixed-q triple anchors) to derive a new inequality on the selected residual integer chronology. The meaningful output would be a source-sensitive all-shell bound on HARMONICA heavy-arrival prevalence or the existing signed gate, not another proof that the same source reconstructs pi. Test it against the even-bump matched rivals, changed seed, and #708 moving null. A positive result must keep the mixed angular/radial relation and literal zero seed, and pay real precision and winding. TA-06/07 are scoped paper results; no selected-source asymptotic bound, normality or RH proof.
