# EX-04–05 — The unfolded arithmetic geometry has a local/nonlocal continuum limit

We work on the actual marked address bank 1,...,N with the unit conductance form derived in UNFOLDING.md. The source lift did not introduce an independently calibrated CJ-02 metric. This note proves a distinct interval-address limit and a sharp obstruction to unscaled full-fan infinite counting dynamics.

## Counting-measure obstruction

On l2(N,counting) suppose a function has finite full unweighted divisor energy sum_(d>=2,j>=1)|f(dj)-f(j)|^2. If f(j) !=0 for any j, then f(dj)->0 as d->infinity since f is square summable. The terms with this fixed j are bounded below eventually by |f(j)|^2/4, contradiction. Thus the maximal finite-energy domain is {0}, not dense, even if only infinitely many genuine prime multipliers p are used. In particular simply removing the inverse factorial mass and retaining every unit-strength FUCC channel does NOT give a densely defined counting-space Laplacian. A sparse/attenuated/scaled channel bank or a further local mediator realization is necessary. This does not contradict AC-06 (weighted measure) or CV-06 (independently calibrated finite spatial geometry).

## Finite rescaled address forms

Let x_n=n/N, cells ((n-1)/N,n/N] with norm (1/N) sum |f_n|^2 (embedding as cell-constant functions in L2(0,1)). Separate the local SUCC and all-derived-divisor parts:
    S_N=N sum_(n=1)^(N-1)|f_(n+1)-f_n|^2,
    B_N=sum_(d=2)^N sum_(j<=N/d)|f_(dj)-f_j|^2,
    F_N=B_N/(N log N) for N>=2.
The cell scale 1/N defines a declared co-moving address chart; these factors are mathematical choices whose consequences are proved, not physical time/energy calibrations inferred from Gamma. The logarithm is the actual mean growth scale of the all-divisor fan, not a freely fitted exponent.

For smooth or continuous f sampled at x_n, the positive edge sum satisfies
    F_N -> integral_0^1 |f(x)-f(0)|^2 dx.
Proof: #edges = sum_(d=2)^N floor(N/d)=N log N+O(N), by harmonic sum and floor bound. Fix D large and epsilon>0 small. For d<D the contribution is O_D(N), negligible after N log N. For d>=D, j/N<=1/D, so replacing f(j/N) by f(0) has uniform error in each squared difference <=4||f||_infty omega_f(1/D) (the same bound works complex), where omega_f is the modulus of continuity. The total normalized replacement error is bounded by this quantity times bounded edge density. For d>epsilon N the contribution after replacement is at most C N log(1/epsilon)+O(N), negligible after normalization. In the middle range D<=d<=epsilon N, (d/N) sum_(j<=N/d) G(dj/N) is the right-endpoint Riemann sum for G(x)=|f(x)-f(0)|^2 with missing last interval length <=epsilon; its error <=omega_G(epsilon)+epsilon ||G||_infty. The prefactor sum_(d=D)^(epsilon N) 1/d divided by log N tends to one for fixed D,epsilon. First let N->infty, then D->infty and epsilon->0. This proves the result with the precise constant one. The same statement holds if sample arrays converge uniformly to f at the nodes: the difference is bounded by the uniform discrepancy times bounded amplitudes and the normalized edge count. This is an actual operator-family average over the arithmetic divisor labels, not a random-prime assumption.

For a fixed genuine p, the corresponding weaker bank gives instead
    (1/N) sum_(j<=N/p)|f_(pj)-f_j|^2
       -> (1/p) integral_0^1 |f(x)-f(x/p)|^2 dx.
This is a Riemann sum at spacing p/N. It distinguishes individual multiplicative scales from the cumulative all-divisor origin term. Composite d are retained as derived actual products, one map each, not counted as independent primitive primes.

## Mosco theorem and exact operator boundary

For any sequence gamma_N>=0 with gamma_N->gamma finite, the forms
    E_N=S_N+gamma_N F_N
on the cell subspaces (infinite off them) Mosco-converge to the closed form
    E_gamma(f)=integral |f'|^2 + gamma integral |f-f(0)|^2, f in H^1(0,1).
Liminf: if a weakly L2-convergent sequence has bounded energy, its piecewise linear interpolation on nodes x_n, extended constantly to [0,1/N], has derivative squared integral exactly S_N, and L2 difference from the cell interpolation bounded by S_N^(1/2)/N. Its H1 norm is bounded, hence on the compact interval it has uniformly convergent subsequences (Cauchy-Schwarz gives equicontinuity and norm bounds give uniform boundedness). The limit is the weak L2 limit. The local derivative lower bound follows by weak lower semicontinuity in H1. The divisor term converges by the uniform-array result above. Recovery for smooth f by node samples has S_N->integral |f'|^2 and the same divisor limit; smooth H1 approximation and diagonal choice extend to all H1, since point evaluation at 0 is continuous in H1. Thus the proof is not a numerical extrapolation.

If gamma_N->0 the same argument gives the pure Neumann derivative form. If gamma_N->infinity a bounded-energy sequence must have F_N->0 and its uniform limit has f=f(0) everywhere. Recovery for constants has exactly zero energy. The limiting extended form is zero on constants and infinite elsewhere, with nondense domain; its resolvents project onto constants divided by alpha. In particular applying the SAME local derivative scaling N to both unit-weight rails corresponds to gamma_N=N^2 log N and collapses all nonconstant macroscopic modes. The critical balance is a genuine consequence of the divisor activation count. A naive equal local energy calibration is refuted.

For gamma finite and alpha>0, the minimizers of E_N(v)+alpha||v||^2-2 Re<F,v> converge strongly to the unique continuum minimizer, by the above weak liminf, recovery, exact variational identity and strict positive mass term (the same proof as CV-06). This is strong convergence of embedded compressed resolvents, with the mass measure included. The associated operator acts on sufficiently smooth f (equivalently its form operator domain H^2 with the following conditions):
    L_gamma f=-f''+gamma(f-f(0)),
    f'(1)=0, f'(0)=-gamma integral_0^1 (f-f(0)) dx.
Indeed integration by parts in the form pairing gives the two displayed boundary coefficients. Conversely these conditions give the form identity for all H1 tests; distributional operator identity implies H2 since f-f(0) is L2. The anchoring term is not an ordinary local mass: constants remain null, and the origin trace and global mean are coupled. This is an exact limiting nonlocal response, not spacetime curvature.

## What this means for an internal observer

The complete unfolded volume resolves the factorial count, but now all FUCC rails carry abundant distant causal labels. At the critical mathematical scaling they become a finite origin-dependent virtual response in the interval chart, with the local SUCC derivative surviving. Other weighted banks can have other limits; the choice is part of the model. This establishes one source-derived differential/nonlocal limit without prescribing the answer by setting each edge to the CJ-02 metric. It does not make this 1D graph the full native spatial slice, fix physical spatial dimension, or produce its causal light cones. A spatial Laplacian and a nonlocal static response do not define Lorentzian propagation. Any physical local mediator whose elimination yields the nonlocal term must account for delays, independent field dynamics, source coupling and stress (see Compressionis #844; its static rank/dynamic memory distinction applies). No instantaneous signaling across arithmetic long edges is asserted. The actual BBP phase word is orthogonal to this choice of counting chart, and is not proven to equidistribute by any of these form limits.
