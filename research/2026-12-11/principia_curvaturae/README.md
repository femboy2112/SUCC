# PRINCIPIA CURVATURAE — vacuum-anchored native spectral geometry

Base: Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. Read-only dependencies:
[canonical proof spine](../../../docs/principia/PROOF_SPINE.md);
[INCERTITUDINIS IN-06–07](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/SOURCE.md);
[IN-03–04](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/GEOMETRY.md);
[DYADIS #869](https://github.com/femboy2112/SUCC/pull/869), [GEMINORUM #868](https://github.com/femboy2112/SUCC/pull/868), [ANGUSTIAE #861](https://github.com/femboy2112/SUCC/pull/861), [PRAEPARATIONIS #866](https://github.com/femboy2112/SUCC/pull/866).
Author motivation (Dec 11 chat): finite exterior leaves interior virtual support; reflected SUCC/FUCC pair; false-friend cofinal refinement and the proposed scrambling rail. Interpretation below is a model, not a statement that the physical universe implements this filter.

## CV-01 — Native vacuum reference and exact susceptibility sum rule (PROVED LOCAL)

Let b=16, mu_B the equally weighted chronological cofactor cloud in the proof spine, and k positive with b not dividing k. Use either coefficients

    a_k^G = mu_hat(k)/(sqrt(2) pi k)
    a_k^T = sinc(pi k/b) mu_hat(k),

with sinc(z)=sin(z)/z. The first is the positive primitive Green ray of IN-07; the second is the positive half of the actual fixed-width primitive tent statistic, so S0^T(0)=A_v(1)/2=8p_B with p_B the origin-integrated histogram squared deviation in IN-06. These are distinct instruments, not equal norms. Let |a>=sum a_k |k>. In fact CV-01–02 hold for any square-summable sequence on positive integers. Set N|k>=k|k>, N|0>=0 and, with t>0 an attenuation coordinate, x an angular coordinate modulo 2pi,

    S_j(t)=sum k^j |a_k|² exp(-2tk),
    Z=1+S0, m=S1/Z, V=S2/Z-m²,
    |chi(t,x)>=(|0>+exp((-t+ix)N)|a>)/sqrt(Z).

The added |0> is a specified coherent reference amplitude, not an observed physical vacuum energy. All derivatives exist for t>0. Direct differentiation gives (log Z)'=-2m and m'=-2V. Since t k exp(-2tk) is uniformly bounded, dominated convergence gives t m(t)->0 at zero; exponential decay pays the infinite endpoint. Integrating by parts:

    4 integral_0^infty t V(t) dt = log Z(0).

The identity is exact also for finite cutoff, and the infinite limit uses square summability, not a finite extrapolation.

Cauchy–Schwarz S1²<=S0 S2 gives the anchor bound V>=S2/Z²>=S0/Z². Without the coherent reference a single-frequency nonzero state is a constant ray in projective space, with zero curvature despite nonzero source defect. With it V>0 for every nonzero coefficient sequence. A phase-incoherent mixture of vacuum and packet is a different state and does not realize the phase metric below.

## CV-02 — Reflected pair, relative curvature, and selected normality criterion (PROVED LOCAL)

In fixed conjugate bases and orthogonal retained chirality labels define

    |Psi(t,x,theta)> =
      (exp(i theta)|chi> tensor |+> +
       exp(-i theta)|conj(chi)> tensor |->)/sqrt(2).

Conjugation reverses the phase of the pre-specified preparation; it is not a universal antiunitary quantum gate. On the normalized positive branch, derivatives are -(N-m)chi and iN chi. The Berry form with convention -i<chi,dchi> is m dx, the real projective metric V(dt²+dx²). On the conjugate branch the Berry form is opposite. For the pair the total Berry connection cancels; averaging the within-branch centered covariance and adding the variance of opposite branch connections gives exactly

    h_B=V(dt²+dx²)+(dtheta+m dx)².
    eta=dtheta+m dx, F=d eta=-2V dt wedge dx.

The full joint ray contains the relative phase; neither marginal density spectrum determines it. The absolute curvature is insensitive to arbitrary fixed coefficient phases, so this is a norm/defect observable, NOT source authentication. The declared zero seed, equal chronology and complex coefficients remain mandatory. h_B is positive definite for t>0 and nonzero a. It degenerates in the vacuum-only case.

Over the oriented spectral cylinder C=(0,infty) x S^1, with x angular (not turns),

    integral_C t |F| = pi log(1+S0(0)).

Equivalently the response is the integrated relative curvature weighted by attenuation. For the T instrument the right side is pi log(1+A_v(1)/2); hence by Main XXVIII, its limit zero on all dyadic shells B=2^j is equivalent to pi base-16 normality. The same holds for the G instrument: every fixed primitive mode has a strictly positive weight and the weights are summable, so vanishing of one norm iff vanishing of all fixed primitive shell amplitudes iff vanishing of the other norm. The transport to completed source and dyadic theorem are inherited from the proof spine. For arbitrary clouds zero primitive norm only implies invariance under the sixteenfold rotation, not Haar. Balanced sixteen-grid and lock are opposite controls.

For either family, the coefficient bound |a_k|²<=C/k² holds with C_G=1/(2pi²), C_T=b²/pi². For any FIXED t*>0, V_B(t*)->0 iff S0_B(0)->0: the anchor bound with uniformly bounded Z forces each fixed nonzero coefficient to vanish; dominated convergence then controls the raw norm. Conversely the norm's vanishing forces pointwise vanishing, and S2(t*) tends to zero by its exponentially summable bound. Thus no diverging resolution is required for a logically sufficient source-specific observable. Finite measurements are not universal estimates.

Uniform aperture error: V<=S2<=C/(exp(2t)-1), so integral_0^delta tV<=C delta/2; integral_T^infty tV<=C exp(-2T)(T/2+1/4)/(1-exp(-2T)). In particular one can approximate the curvature norm by a finite rectangle with error independent of B. At fixed t>0, truncating at L has tails S_j bounded by C sum_(k>L) k^(j-2) exp(-2tk), j=0,1,2. At t=0 the omitted norm is <=C/L. A cofinal fixed-t gauge detector still needs calibrated non-fading sensitivity and preparation; this is an equivalence, not a proof of cancellation.

## CV-03 — Ultraviolet curvature versus finite projective distance (PROVED LOCAL)

At any fixed finite odd-denominator probability cloud, group coinciding sites; d=sum w_i²>0. For the G instrument, IN-07 gives the partial sum of primitive Fourier powers (1-1/b)d L+O_mu(1). Set c=(1-1/b)d/(2pi²). Abel summation (geometric series for the diagonal, bounded geometric partial sums for cross terms) yields S2(t)=c/(2t)+O_mu(1) and S1(t)=c log(1/t)+O_mu(1) as t down to zero. Since Z(t)->Z(0), V(t)~c/(2Z(0)t). This is an order-of-limits statement, NOT uniform in B. The unweighted relative curvature flux diverges logarithmically at t=0, while the weighted flux of CV-02 is finite. The radial projective path at fixed x,theta has length integral sqrt(V)dt finite near zero. Thus ultraviolet divergence and finite accessible state distance coexist. A finite-length path can be reparameterized with bounded speed; this does not prove that an autonomous physical detector reaches t=0, that its Hamiltonian is finite, or that gravity must prevent the path.

## CV-04 — A specified classical Einstein target; curvature-stress budget (PROVED LOCAL, CONDITIONAL)

For a FIXED B with nonzero a, take h_B as target metric of a classical wave map Phi=(t,x,theta), independently vary a four-dimensional Lorentzian metric g, and use in dimensionless units

    Action = integral sqrt(-g) [R/(2 kappa_G)
                - (1/2) g^{ij} h_AB partial_i Phi^A partial_j Phi^B] d^4x.

Here kappa_G>0, no cosmological term, and the target regulator stays t>0. Standard variation gives T=Q-(g/2)tr_g Q, Q=Phi* h_B, conserved on wave-map solutions; trace-reversed Einstein equation Ric=kappa_G Q. This uses the same classical action structure as DYADIS/IN-04, with a different directly source-derived target; neither field quantization nor physical stress expectation is claimed. For any two tangents u,v, the Gram determinant of Q is at least V²(t_u x_v-t_v x_u)². In particular

    Ric_uu Ric_vv - Ric_uv² >= kappa_G² |(Phi*F)_uv|²/4.

If u,v are null, T_uu T_vv>= |(Phi*F)_uv|²/4. Mixed Ricci is not mixed stress; the null basis is not Euclidean orthogonal. For a double-null sheet D_B covering the spectral cylinder once (or a finite rectangle, with the stated aperture error), change of variables with absolute Jacobian gives

    integral_D_B t sqrt(T_uu T_vv) du dv
        >= (pi/2) log(1+S0_B(0))

for full cover, and the truncated flux lower bound otherwise. Multiple covers do not reduce the lower bound. If such authenticated sheets exist for all dyadic shells, with total left-hand budget finite, then the right side tends to zero and pi is normal. Alternatively a budget tending to zero per covering shell suffices; uniform finite total is stronger than necessary. If finite rectangles replace the full cover, require delta->0 and T->infty or apply an independently paid fixed-t detector. One can also use a fixed nonempty rectangle at positive t: V bound forces each fixed coefficient to vanish when its flux tends to zero. This avoids a physical passage to the singular endpoint. The budget is coordinate invariant under separate monotone null reparametrizations. No derivation of its finite sum from Raychaudhuri, stress conservation, neutrality of the talisman or completeness is given. AN-04 already defeats naive focusing arguments. Different B have different targets; a shared autonomous action implementing the changing arithmetic registers is OPEN. No identification of spectral cylinder with physical spacetime is assumed.

## CV-05 — Reversible filter dilation (PROVED LOCAL)

At any finite truncation and t>=0 there is an explicit spectral controlled rotation on a two-state auxiliary record:

    |k>|0_e> -> |k>(exp(-tk)|0_e>+sqrt(1-exp(-2tk))|1_e>).

Complete each k-block to a real orthogonal 2x2 rotation. k=0 is identity. Applying to chi(0,x) and conditioning on the zero auxiliary outcome prepares chi(t,x) exactly with probability Z(t)/Z(0)>=1/Z(0). This is a bounded success probability for the abstract instrument, even at infinite spectral aperture, since Z(0) is uniformly bounded in B. The full rotation retains the complement and is reversible; the postselected attenuation alone is not unitary. A clock-controlled implementation of the rotations, amplitude preparation from the source, retention of the success record and a local energy/stress budget are not free or proved. At t=0 derivatives of the auxiliary angle may be singular. This gives a typed causal gate specification, not a native physical preparation.

## CV-06 — Steelman, crucible, verdict and next test

The author's infinite quotient / null carrier is usable as a limiting observed algebra, but quotienting out access does not produce Haar on the selected chronological output. A cofinally refinable false friend can retain its global information and still have a constant selected output. The curvature instrument specifically retains the missing amplitude relative to a vacuum reference: the lock is not hidden by a normalized single-mode ray. Exact primitive-grid null control shows why temporal transport is still essential. The phase-insensitive observable cannot distinguish two clouds with the same power spectrum; GEMINORUM's jointly marked 15/17 records and complex recovery remain needed. Neither a 15-fold fiber nor the 17-fold companion is an uncertainty product; an actual incompatible Weyl pair is supplied by IN-05. The finite \Gamma Weyl phase 2pi/R is dimensionless; no physical hbar derived. The pair of quantum rays and the classical gravity target do not establish ER=EPR; that requires a code-subspace-to-geometry map and an area/entropy relation.

Verdict: CV-01/02/03/05 proved local paper deductions, CV-04 local deduction and explicitly conditional arithmetic theorem, CV-06 physical and selected cancellation bridge OPEN. No new unconditional estimate on TARGET PS. Test independent coherent preparation of the actual Green and tent coefficients with phase-sensitive two-port readout; vary lock, source mutant, vacuum coherence, resolution, clock, and coupling. Require non-fading absolute gain and conserved total stress across the same cofinal history. A genuine finite transverse budget or direct source-selected arithmetic estimate changes the verdict; a pre-programmed schedule, entropy of an ensemble, or a fixed shell simulation does not. A successful native gate must include both chirality labels, both null constraints, compensating reaction, and measured energy of the preparation and reference. Quantization, renormalized conserved stress, controlled fluctuations, and the classical limit are separate steps. No physical SI hbar, quantum gravity or pi normality claimed.

## Validation receipt (OBSERVED)

Focused standalone Python/NumPy/SciPy replay in an isolated runtime, NumPy 2.3.5 / SciPy 1.17.0. Executed probe.py with L=4096. 679 assertions passed, including exact rational cofactor floors and pair norm controls, direct pair QGT from differentiated kets, finite-cutoff quadrature and 256 seeded two-plane tests. Max absolute numerical sum-rule error 8.881784197001252e-16; max pair-metric discrepancy 1.4210854715202004e-14. Numerical comparisons not interval certificates. Rational pair norm and Fourier tail checked at finite L. Authentic shells B=4,8,16,32,64,128; independent mutation reversed third BBP pole; exact lock, synthetic refining false friend, 16 grid, 17 odd grid and single mode control. Run "python probe.py" to reproduce full JSON stdout (all rows). Summary below, rounded to 8 decimal places; no inference of decay rate.

| Cloud | G norm squared | T norm squared |
|---|---:|---:|
| BBP 4 | 0.01413173 | 1.50000000 |
| BBP 8 | 0.00836421 | 1.01308826 |
| BBP 16 | 0.00905356 | 0.65172643 |
| BBP 32 | 0.00146692 | 0.20538111 |
| BBP 64 | 0.00059811 | 0.07902745 |
| BBP 128 | 0.00066317 | 0.06523908 |
| lock | 0.08300781 | 7.50000000 |
| synthetic false friend | 0.08300770 | 7.49997020 |
| 16-grid | 0 | 0 |
| 17-grid | 0.00028722 | 0.02595156 |
| third-pole mutant 16 | 0.00534282 | 0.45409982 |

Container git ls-remote failed DNS resolution; repository inspected via connector. No local checkout, root suite, provenance verification, Lean or hosted CI verified. No manual CI dispatch. All files additive; no changes to main, prior packets, canonical ledger or core implementation.
