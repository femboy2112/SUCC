# VINCULI II — a single coherent contrast and one-sided prime-band transport

**Research addendum, 2026-12-13.** Predecessor COUPLING_BAND.md VB-01–08 at 478d1584dfc26b4bb0224148723c4280d1d488b0, draft PR #915. Same original completed conductor-one zeta source, same fixed box, same Suzuki spectral theorem and no nontrivial zero data. This sharpens the all-displacement criterion; no independent SUCC proof of RH. The external formal RH status is documented in the predecessor. Standard Landau positivity principle for Laplace transforms proved below in the needed form. Suzuki 2023 Theorems 1.6 and1.7 already establish analogous boundedness and one-sided sign criteria for the primitive; no scholarly priority claim for this finite-difference consequence.

## VC-01 — one-sided exponential order is itself the hyperbolic obstruction (PROVED LOCAL)

Retain K_l(t) and A_l(w) of VB-04/05 for any fixed l>0. Denote K_+=max(K,0), K_-=max(-K,0), and beta=max(0,sup_rho Re(rho-1/2)). Then
    limsup_(t->infinity) log(1+K_+(t))/t
      = limsup_(t->infinity) log(1+K_-(t))/t
      = beta.
In particular each of the following conditions alone is equivalent to RH: K bounded above; K bounded below; K(t)<=K(0) for all t in R; the latter inequality just on the dense two-prime log group. This strengthens VB-05's two-sided bound without making it a finite sampling theorem.

Proof: the zeta function has no nontrivial real zero. Indeed for real 0<s<1 the alternating eta series, grouped as pairs of decreasing positive terms, is strictly positive and equals (1-2^(1-s)) zeta(s); the factor is negative. Thus the centered nontrivial spectrum has no real w>0. Use the meromorphic Laplace function R_l(z)=sum A_l(w)/(z-w), as in VB-05. It has no positive-real pole, but a nonzero pole at every off-critical w. On RH the desired assertions follow from the finite positive spectral measure of VB-05. Generally the upper order bounds follow from the absolute order bound there.

Suppose beta>0 and one of the two claimed lower order bounds fails. Choose a real c strictly between that smaller nonnegative limsup and beta. Continuity of K on compact intervals supplies a finite C>0 such that either F(t)=C exp(ct)-K(t)>=0 for all t>=0 (positive side) or F(t)=C exp(ct)+K(t)>=0 (negative side). The Laplace transform is initially C/(z-c) minus or plus R_l(z), in Re z>1/2. This meromorphic function is holomorphic in a neighborhood of the real point beta, as c<beta and there are no positive-real w. It has nonzero poles of real parts arbitrarily close to beta from below or at beta. The abscissa a of convergence of the Laplace transform of F is therefore exactly beta: a<=beta by the absolute growth bound, and a<beta would make the integral holomorphic at some off-critical pole with real part greater than max(a,c), contradicting the meromorphic equality. This uses local uniform absolute convergence in the right half-plane, valid for a nonnegative F with convergence on the real axis above a.

Here is the needed Landau argument, including the analytic boundary. A nonnegative continuous F of finite abscissa a cannot have its Laplace transform analytically extend through the real point a. If it could, choose r>0 with the extension holomorphic on |z-a|<r. Center at b=a+r/4. For |h|<r/2 the Taylor expansion of L(b-h) is convergent (the disk centered at b of radius r/2 lies inside the extension disk). Its coefficients are nonnegative, namely integral t^k exp(-bt) F(t) dt/k!, obtained by differentiation in the original convergence half-plane. Choose real h=r/3, which exceeds b-a. The convergent Taylor sum equals the integral of exp(-(b-h)t)F(t) by monotone convergence of the nonnegative exponential series, contradicting b-h<a. Apply this with a=beta to the meromorphic transform above: it is analytic at beta, contradiction. Thus both signs attain exponential order beta. For beta=0 the lower bounds are automatic from the nonnegative logarithms. If either side is bounded, its order is zero, forcing beta=0 and RH by reflection. All-lag upper bound on the dense group extends by continuity. This proof requires no isolated largest real part, no independence among phases, and no selected zero as construction data. It also rules out a hypothetical off-critical sector that is invisible by having only one sign at large displacements.

The no-real-pole assumption is load-bearing. The source-free even function -cosh(t) has positive-real and negative-real exponential poles, is upper bounded but not bounded below. No analogous one-sided theorem holds for arbitrary indefinite forms or arbitrary fake completed sources.

## VC-02 — the actual single difference, the band and the weighted prime frontier (PROVED LOCAL)

For two translated copies of the same fixed-width probe the coherent difference (-1,1) has completed Weil square
    Q_diff(t)=2[K_l(0)-K_l(t)].
By VC-01 nonnegativity of this SINGLE family of contrasts for every t in the two-prime dense log group suffices for RH. It is not necessary to separately require the sum contrast or larger finite banks as an independent hypothesis in this specialized source. Once RH holds, their positivity follows from VB-05. This is the exact arithmetic analogue of the Lorentz observer difference in VB-02, with the completed source paid. The individual boxes have no displacement information.

For t>l, the contact vanishes and the negative-side prime tents vanish. Put
    S_l(t)=sum_(n=p^k) (log p)/sqrt(n) (l-|t-log n|)_+,
    P_l(t)=16 cosh(t/2)(cosh(l/2)-1).
Then
    K_l(t)=P_l(t)-S_l(t)+G_l(t),
    G_l(t)=-8 sum_(j>=0) exp(-d_j t/2)(cosh(d_j l/2)-1)/d_j²,
    d_j=4j+1.
For t>l, G_l<=0 and |G_l(t)|<=5 exp(-(t-l)/2). Indeed cosh u-1<=exp(u)/2 for u>=0; bound the sum of d_j^-2 by1+1/4 using the integral comparison. Hence RH is equivalent to a one-sided lower bound
    S_l(t)>=P_l(t)-O_l(1) as t->infinity.
Under RH VB-05 yields the two-sided O_l(1) difference. More weakly, for EVERY epsilon>0 a bound S_l(t)>=P_l(t)-O_(l,epsilon)(exp(epsilon t)) suffices, by the positive-side order theorem; the sign-reversed upper bound likewise suffices. The arithmetic source must still produce that estimate. This is an original-prime-weighted tent statistic over a multiplicative window, including genuine prime powers and the half density. It is not a claim that a PNT asymptotic or finite positive window passes the required absolute/subexponential error. It specifies exactly where the pole growth must be cancelled; it does not derive the cancellation from a chosen positive norm.

## VC-03 — coherent transport tests and limits (PROVED finite controls)

An oscillatory reciprocal mode can have both signs at large displacement and nevertheless hide in any specified finite normalized observer bank. For integer sample times k, let K_fake(k)=(1-eps)2^-|k|+eps (-1)^k cosh(k log2), with eps=1/(12 n 2^n) for a bank of n consecutive times. The same Poisson-kernel lower bound and absolute row-sum estimate as VB-07 ensure strict finite PSD; the diagonal is1. At arbitrarily large even and odd k it violates the opposite bounds. This is a symmetric complex growing-mode toy source, not an implementation of an actual non-Euler L-function. For the real-pole countercontrol use -cosh(t), or add a bounded decaying baseline: upper boundedness can then coexist with a negative unbounded mode. These distinguish the hypotheses in VC-01.

Actually executed exact JS coupling_contrast_controls.mjs:39 finite matched oscillator-bank margin and normalization controls for n=2..40, with explicit large even/odd witnesses and negative real growing-mode controls. All passed. They do not simulate zeta zeros or prove the Landau argument; that is the analytic proof above.

**Disclosed:** the stated one-sided contrast and growth equivalences, exact prime-tent reduction and scoped controls. **Independent proof debt:** derive the one-sided prime-window bound directly from the source, or reconstruct an explanatory link to the external verified proof's one-sided estimates. No full repository checkout, formal validation or external theorem replay in this addendum. No main, existing source, canonical ledger or workflow changes.
