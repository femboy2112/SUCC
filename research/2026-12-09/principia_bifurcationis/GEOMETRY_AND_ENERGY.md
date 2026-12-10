# BF-08–10. Source information geometry, spectral seam energy and the native Einstein boundary

## BF-08. Exact Fubini–Study geometry and FUCC overlap

Use the October Oily source rather than a chosen metric: Q(x)=4-2 exp(-3x)-exp(-4x)-exp(-5x)>0 for x>0, R(a)=integral_0^infty exp(-ax)Q(x)dx, r(n)=R(8n-7). On L²((0,infty),dx) define normalized f_(a,xi)(x)=exp(-ax/2+i xi x)sqrt(Q(x)/R(a)), a>0. For real coordinates, tangent derivatives are (E x-x) f/2 and i x f. Project off the ray and take real Gram to get
\[
ds_{FS}^2=(\log R)''(a)(da^2/4+d\xi^2)
\]
in the convention without the factor 4; mixed real coefficient zero. Q(x)=15x+O(x²), so R(a)=15/a²+O(a^-3) with termwise derivatives (R is the explicit rational Laplace integral). Hence (log R)''(a)=2/a²+O(a^-3). In y=a/2 the metric is asymptotic to (dy²+d xi²)/(2y²); from the conformal curvature formula K=-1/(2 Omega) Delta log Omega, Omega=(log R)''(2y), the rational expansion with derivatives gives K->-2. This is a Riemannian information metric, NOT a Lorentzian Einstein solution.

For the exact limiting source Q=15x, the complex overlap is the Laplace integral ab/(((a+b)/2-i Delta xi)^2); its modulus is 4y1 y2/((y1+y2)^2+(Delta xi)^2)=sech²(d_H/2), for unit-curvature hyperbolic distance d_H. For the original source at xi=0 and a=8pn-7,b=8qn-7,
\[
\langle f_a|f_b\rangle
=R((a+b)/2)/\sqrt{R(a)R(b)}
=\frac{4pq}{(p+q)^2}+O_{p,q}(1/n).
\]
Thus two source-embedded clock vectors Psi_p=N^-1/2 sum a_h(pn)|n> tensor |f_(8pn-7,0)> have inner product K(p,q) C_(p,q,h)(N)+O(log(2N)/N), K=sech²(log(p/q)/2)>0. The geometry reweights an actual signed overlap by a nonzero calibration; it neither creates nor proves cancellation. A matched lock has the same positive clock geometry and nonzero cross-coherence. The logarithmic scale is naturally the axis of BF-01, not generic circuit complexity.

## BF-09. Two-oscillator Casimir-shaped seam: an exact energy/coherence relation

This is a DECLARED finite Hamiltonian model; it is not the electromagnetic Casimir effect, a native BBP coupling, or a stress-energy tensor. Put mass=1 and H_g=(p1²+p2²+omega²(q1²+q2²)+2g q1 q2)/2, |g|<omega². Normal-mode frequencies w_±=sqrt(omega²±g). Let |G_+>,|G_-> be the respective ground states of H_g,H_-g. Under sign reversal the two mode frequencies swap. Elementary normalized Gaussian integrals yield
\[
\gamma=\langle G_-|G_+\rangle=\frac{2\sqrt{w_+ w_-}}{w_++w_-}.
\]
Indeed the one-mode overlap is sqrt(2 sqrt(w_+w_-)/(w_++w_-)); multiply the two factors. The two-mode ground wavefunction in the original coordinates has quadratic exponents with self coefficient (w_++w_-)/(4hbar) and cross coefficient (w_+-w_-)/(2hbar). Mehler expansion (or diagonalizing this two-mode pure Gaussian) gives Schmidt amplitudes sqrt(1-t²)|t|^j, where |t|=|sqrt(w_+)-sqrt(w_-)|/(sqrt(w_+)+sqrt(w_-)). The squared sum of Schmidt amplitudes is (1+|t|)/(1-|t|). Thus log negativity, with natural logarithm, is E_N=|log(w_+/w_-)|/2 and gamma=sech E_N. Both sign branches have identical marginal spectra and energy; their fixed relative ground-state overlap distinguishes them. This requires conditional ground-state preparation or an appropriate slow-control limit; an arbitrary sudden switch does not implement that preparation.

The vacuum shift relative to g=0 is Delta E=(hbar/2)(w_++w_--2omega). Eliminate frequencies using w_+²+w_-²=2omega²:
\[
\boxed{\Delta E=\hbar\omega\big((2-\gamma^2)^{-1/2}-1\big).}
\]
Consequently the negative vacuum shift, observer branch decoherence and internal oscillator entanglement are exactly related in this restricted model, without asserting any equality to gravitational energy. For a branch-controlled seam initially (|S>+|F>)/sqrt(2), ground-state conditioning gives gamma as its residual visibility (BF-03), distinct from E_N of either oscillator pair. For small g, Delta E=-hbar g²/(8omega³)+O(hbar g^4/omega^7) and -log gamma~g²/(8omega^4). With g=g(ell) and fixed omega, the force is -d Delta E/d ell = -(hbar/4) g'(ell)(1/w_+-1/w_-); force sign depends on the coupling gradient. This is an explicit spectral response, not an automatically attractive gravitational law.

**Gap/no-go and multi-rail cost.** If |g|<= (1-epsilon)omega², epsilon>0, gamma has a strictly positive lower bound depending only on epsilon. Matching arbitrarily small native selected visibility by a single such oscillator would force a closing frequency gap (or violate the model). The gap-closing limit has gamma->0, E_N->infinity but Delta E->hbar omega(1/sqrt 2-1), finite: complexity/coherence deficit need not entail divergent energy.

For independent such pairs j prepared in branch-conditional product ground states, write D_j=-log gamma_j>=0. Their global visibility is exp(-sum_j D_j) and total vacuum shift is sum_j Delta E_j. With F(D)=1-(2-exp(-2D))^-1/2 we have |Delta E_j|=hbar omega_j F(D_j). Derivative F'(D)=exp(-2D)/(2-exp(-2D))^(3/2) is positive and <=1. For 0<=D<=D_* finite it is bounded below by c_*=exp(-2D_*)/(2-exp(-2D_*))^(3/2)>0. If omega_j>=omega_min>0 and D_j<=D_*, then
\[
\sum_{j\le L}|\Delta E_j|\ge \hbar\omega_{\min}c_*\sum_{j\le L}D_j.
\]
So in this calibrated independent gapped/weakly bounded regime, divergent cumulative separation forces divergent total magnitude of spectral shift. Without the uniform frequency bound it fails: choose omega_j=2^-j, g_j=t omega_j² with fixed 0<t<1; D_j constant >0 while total |Delta E_j| finite. Without independent fresh records, recoherence can occur. Neither divergent shift magnitude nor an unrenormalized vacuum sum is physical stored energy, and no gravitational force follows from this inequality without a reciprocal coupling and subtraction prescription.

## BF-10. Connecting to the native geometry, no shortcut

PONTIS PO-07 constructs a two-ended CJ-02 Einstein–scalar–magnetic extension, with a genuine minimal sphere on the time-symmetric slice and a nontraversable domain. PO-08 applies a fixed-background free-field HHI theorem and exhibits a same-marginal sign twist incompatible with global Hadamard regularity. PONTIS PO-05/IC-07 also relates a selected finite phase statistic to a calibrated curvature Hessian of a DIFFERENT classical emitter model. Do not conflate these three levels: finite state preparation, classical coupled field, fixed-background quantum state. No quantum geometry or full ER=EPR has been derived.

Candidate next action on the inherited classical geometry: couple two covariant internal multiplets representing SUCC/FUCC via a locally specified scalar/oscillator mediator and compare different histories with the same energy/marginal preparations. Source operators must actually implement F_{n,pn} with a paid successor-depth or declared alternate gate cost; their phase dressing is flat until a new physical interaction is specified. Use a relational local clock with proper causal access; the future terminal used in BF-05 is a mathematical transport device, not a superluminal measurement. Vary one common action with respect to the metric and matter; verify Ward identity, total stress exchange, same-marginal controls, horizon regularity and independently calibrated sensitivity. If tracing out the hidden mediator yields an influence functional, its real effective action may govern induced forces and stress while its imaginary component governs reduced coherence. A local covariant quantum field and renormalized stress prescription, not a fitted oscillator frequency, must justify any Einstein identification.

The exact clock algebra, overlap criterion, polynomial primary bound and toy oscillator relation are tools for this task. The high-resolution arithmetic residual and the physical/native geometry dictionary are logically separate open obligations. No complex computation by itself forces entanglement geometry: a shared deep circuit can be cancelled in the relative operator; a single distinguishing gate can dephase. A convincing law needs a source-constrained relative record production and physical energy/clock calibration.
