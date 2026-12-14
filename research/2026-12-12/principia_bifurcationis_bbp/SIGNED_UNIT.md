# BF-08–10 — The signed complementary unit and its exact radial transport

Addendum to BF-01–07 at 786fa72a5b07ef916a7f435136f0513c42e96de7. Author interruption: the two integrated sectors say "x, 1-x, where x is our observational basis, and 1 is pi filtered through our observational basis." Steelman: normalized signed endpoint components preserve a unit, with identical positive radial mass in different charts and a nontrivial defect for nonconstant observations. Original source and marks unchanged. This is not a universal physical conservation law or a selected phase-decay theorem.

## BF-08 — signed unit, one radial measure in two charts (PROVED LOCAL)

Use BF-01's literal reduced kernel, and write its positive-four component as -P0, and its negative-four component as A+Q:
    P0(t)=t/[4(2-t²)],
    Q(t)=(1-t)/[4(t²-2t+2)],
    A(t)=1/[4(t²-2t+2)].
All three are nonnegative on [0,1]; g=A+Q-P0. Put alpha=pi/16, kappa=log(2)/8. Their integrals are alpha for A, kappa for both P0,Q. Hence the normalized two-component readout is
    (x,1-x)=(-kappa/alpha,1+kappa/alpha)
            =(-2 log(2)/pi,1+2 log(2)/pi).
The unit is the genuine endpoint normalized by itself, not a prior or a free integration constant. x is negative in this sign convention, so this is a signed decomposition, NOT two probabilities. The positive component has compensating excess. The actual origin and kernel fix x, rather than granting arbitrary x.

The exact increasing transport tau:[0,1]->[0,1] is
    tau(t)=1-sqrt(1-t²).
It satisfies t²+(1-tau(t))²=1, 2-t²=tau(t)²-2tau(t)+2, tau(t)<=t. Differentiation on (0,1) gives
    Q(tau(t)) tau'(t)=P0(t).
Endpoints by continuity of the distribution functions; the derivative may diverge at the endpoint, but the weighted pullback has the displayed finite density. Thus tau pushes P0(t)dt exactly to Q(t)dt. No mass is created; these are explicitly transported readings of one positive radial measure. In a common logarithmic coordinate u in [0,1],
    u=-log((2-t²)/2)/log2
     =-log((tau(t)²-2tau(t)+2)/2)/log2.
Both normalized radial measures push forward to the uniform law on u (this is a derived coordinate Jacobian, not a uniform law on the original integer phase). The inverse coordinates are t=sqrt(2-2^(1-u)), s=1-sqrt(2^(1-u)-1). The rational Pythagorean parametrization t=2v/(1+v²), s=2v²/(1+v²) for 0<=v<=1 gives an exact rational transport on the represented points; arbitrary rational t does not necessarily yield rational s.

Consequently for every bounded measurable f,
    integral f g = integral f A + integral [f(tau(t))-f(t)] P0(t)dt.
This is the exact paired-probe identity. At f=1 the radial contribution is zero. At nonconstant f it need not vanish. Retaining the basis and both actual evaluations is mandatory; discarding the transported difference is not source-preserving in general.

## BF-09 — exact discrimination and transport cost (PROVED LOCAL)

The primitive of Q-P0 is the inherited boundary coboundary
    G(t)=(1/8) log[(2-t²)/(t²-2t+2)].
It is zero at both endpoints and positive in between. Its derivative is
    G'(t)=(t²-4t+2)/[4(2-t²)(t²-2t+2)].
It increases up to t*=2-sqrt(2) and decreases afterwards. Substitution gives the exact maximum G(t*)=log(2)/16=kappa/2. Hence the total variation (half L1 convention) of the two normalized positive radial laws is precisely 1/2; the total variation between the two positive, normalized, equal-total-mass kernels g/alpha and A/alpha is precisely
    TV(g/alpha,A/alpha)=max G/alpha=log(2)/pi.
Thus endpoint cancellation is compatible with substantial local distinguishability; for this specific pair the normalized difference is about 0.2206356. This statement does not contradict TD-01: changing a readout is not introducing a new source. The signed pair is not in itself a negative physical energy.

The monotone transport tau has tau(t)<=t, so its mean absolute displacement is the difference of the two means. Any coupling has cost at least the absolute difference of means by the triangle inequality. Thus it attains the minimum W1 transport cost on [0,1] with the ordinary absolute-distance metric:
    W1(P0/kappa,Q/kappa)=kappa^-1 integral G(t)dt
     =[2sqrt(2) log(1+sqrt(2))-log(2)-pi/2]/log(2).
The first equality follows by integrating t(P0-Q) by parts; the second by integrating both logarithms in G. This is a declared mathematical transport cost, not a physical work calculation. In particular |integral f(g-A)|<=kappa W1 Lip(f). This is an exact calibrated distinction between an endpoint-insensitive observation and a nonconstant one.

## BF-10 — the cancellation changes the order of the deep source response (PROVED LOCAL)

Take the actual BBP moment aperture f(t)=t^m, m>0. Define A_m=integral t^m A, G_m=integral t^m g, R_m=integral t^m(P0-Q). Then
    G_m=A_m-R_m,
    R_m=m integral_0^1 t^(m-1) G(t)dt>0.
By log(1+z) bounds, for 0<=t<=1,
    t(1-t)/8 <= G(t) <= t(1-t)/4,
since both denominators 2-t² and t²-2t+2 are between 1 and 2. Hence
    m/[8(m+1)(m+2)] <= R_m <= m/[4(m+1)(m+2)].
The exact endpoint values are A(1)=P0(1)=1/4, Q(1)=0, g(t)/(1-t)->1, and G(t)/(1-t)->1/4. Scaling y=m(1-t), dominated convergence using (1-y/m)^m<=exp(-y), A<=1/4, g<=1-t gives
    m A_m -> 1/4,
    m² G_m -> 1,
    m R_m -> 1/4.
At m=8n, G_m=T_n is the genuine BBP completion, reproducing the prior endpoint asymptotic T_n~1/(64 n²). The radial compensation removes the entire leading order 1/m angular tail, not merely a constant offset. For the angular-only kernel, this tail is ~1/(4m). Both kernel integrals at m=0 give the same alpha, but their finite moment laws differ.

More sharply, normalize the two positive endpoint measures t^m A(t)dt/A_m and t^m g(t)dt/G_m. Under the SAME y=m(1-t) coordinate, their densities converge in L1 to exp(-y) and y exp(-y), respectively, on y>=0. Proof: the scaled unnormalized densities converge pointwise after multiplying by the powers of m in the normalizer; the foregoing integrable bounds and positive normalization limits give dominated L1 convergence. Therefore the TV between the two finite-depth probability laws tends to the exact TV between Gamma(1,1) and Gamma(2,1), namely exp(-1) (integrate (1-y) exp(-y) from 0 to 1). The previous project Gamma(2) endpoint law for the full source is inherited in substance, not claimed newly discovered; the exact paired radial transport, TV at m=0 and direct angular/full contrast are the extension. The chosen scale m(1-t) is equivalent asymptotically to the earlier logarithmic endpoint scale on compact y, but no finite exact equality of those coordinates is asserted.

This is the precise sense in which the radix-coupled signed source is not simply the angular constant alone: exact integrated normalization coexists with an observation-dependent and even asymptotically persistent difference of normalized endpoint laws. It does not imply normality, nor nonnormality. These are endpoint measures, not the law of the original selected fractional orbit {16^n alpha}. The next needed discriminator is a genuinely source-bound estimate on that orbit's Green response; the coordinate transport and exact moment cancellation alone cannot give it. A wrong seed leaves all kernel identities intact, as already proved in TD-07 and BF-07.

## Executed validation

radial_probe.py executed locally: 5,150 exact Fraction checks on the rational quarter-circle parametrization, Jacobian, source decomposition and primitive derivative. Separate 45-digit numerical quadrature checks the integrals, TV formula, W1 formula, moment bounds and identity at m=4,8,16,64,256,1024, including the finite endpoint-TV values. These are numerical smoke tests, not rigorous intervals; the displayed analytic identities and convergence proofs stand independently. At m=1024 the observed scaled A_m and G_m are 0.24975562351183 and 0.99321596809738; endpoint TV is 0.36698851346696, compared with 1/e. Git blob 1d3e634f9608f0e1fc3d11d718d9ad37028efc7b matches the executed local file. Same researcher, different exact arithmetic and numerical methods; no blind witness claim. No full root suite, Lean or CI certified.

BF-08–10 PROVED LOCAL in the stated domain. Physical and selected-source claims OPEN.
