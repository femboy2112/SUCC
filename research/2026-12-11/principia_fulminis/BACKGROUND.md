# FL-06–08 — Expanding virtual statistical fields and the two different vacua

## Physical boundary of the analogy

Author's shorthand links SUCC activation wavefront, inflation and the CMB to virtual-field distributions. In standard cosmology inflation is an early accelerated-expansion hypothesis; the observed CMB photons last scattered much later, about 380,000 years after the Big Bang, and retain earlier statistical information. NASA: https://science.nasa.gov/astrophysics/programs/physics-of-the-cosmos/big-bang-and-the-evolution-of-the-universe/ and https://science.nasa.gov/universe/glossary/. The CMB is neither a featureless iid field nor the primordial vacuum itself. Do not identify the repository's arithmetic carrier with actual microwave photons, or equate inflation, reheating, recombination and observer projection. FL-06 is an exact, deliberately simple expanding radiation countermodel; not a derivation of the CMB power spectrum, reheating or the physical inflaton.

## FL-06. Expansion dilutes stress without necessarily erasing structure

Use flat FLRW ds²=-dt²+a(t)² d x², a>0. The covariant spatial momenta q_i=a² dx_i/dlambda of a massless geodesic are conserved by the spatial translations. Put q=|q_i|, n=q_i/q; the orthonormal physical energy p=q/a and direction n. For homogeneous collisionless radiation the distribution F(q,n)>=0 is constant along the geodesic flow (Liouville), and

    f_t(p,n)=F(a(t)p,n).

The comoving distribution, not the physical momentum scale, retains its structure. A Planck occupation F(q)=[exp(q/T_c)-1]^-1 yields a Planck spectrum with T(t)=T_c/a(t); arbitrary initial distributions remain their own comoving distributions. More generally relative entropy of two normalized finite distributions is unchanged by any common invertible pushforward: if mu<<nu, d(g_*mu)/d(g_*nu)=(dmu/dnu) composed with g^-1, so KL is invariant. Coarse or uncalibrated physical observations can lose distinctions, but the invertible expansion is not their erasure. These are collisionless statements, not thermalization by interactions.

Take finite energy moment integral and normalization constant C>0 (absorbs species and measure factors). In the local orthonormal frame the contravariant stress is

    T^00=C a^-4 int q³ F(q,n) dq dOmega,
    T^0i=C a^-4 int q³ n_i F(q,n) dq dOmega,
    T^ij=C a^-4 int q³ n_i n_j F(q,n) dq dOmega.

This follows from invariant measure d³p/p and massless p^mu=p(1,n). If F is isotropic, rho=A/a⁴, P=rho/3. Distinct F can have exactly the same A. Example: F1(q)=1 on [0,1], zero otherwise, F2(q)=1/16 on [0,2], zero otherwise, both int q³F=1/4 but int q²F respectively 1/3 and 1/6. These are collisionless nonnegative occupations, not actual equilibrium photon states. Alternatively a thermal radial F_P=(exp(q)-1)^-1 and the smooth nonthermal F_N=(pi^4/90)exp(-q) both have int q³ F=pi^4/15, by the Bose integral and int q³ exp(-q)=6. Stress is insensitive to their different spectral shape.

A stronger exact same-spectrum and same-stress family: choose any radial F0 with positive finite energy and suitable finite number moment, including Planck F0, and

    F_epsilon(q,n)=F0(q)[1+epsilon P4(n_z)], |epsilon|<1,
    P4(z)=(35 z^4-30 z²+3)/8.

Legendre orthogonality gives int_-1^1 P4(z) z^j dz=0 for j=0,1,2, while int P4² dz=2/9. Bound |P4|<=1 (from polynomial extrema or Legendre property). Integration over azimuth shows all angular moments of degree <=2 are unchanged; hence every local stress component is identical to the isotropic F0. Both distributions are homogeneous and exactly preserved in comoving momentum coordinates. They have identical angle-averaged spectrum and all radial moments, but energy-weighted normalized angular observable P4 equals epsilon/9 permanently, not zero. The anisotropic state is not an isotropic Planck sky. No gravitational observable determined solely by the common metric distinguishes these stress-isospectral models. A full angular photon instrument distinguishes them immediately. This is a higher-order directional countermodel to the claim that a smooth expanded geometry plus a thermal-looking background implies no residual accessible structure.

## A self-consistent geometry shared by the countermodels

With flat FLRW, Lambda>=0, let A=constant>0 from the common stress. Einstein equations yield H²=Lambda/3+kappa A/(3a⁴) and accel a''/a=Lambda/3-kappa A/(3a⁴). For Lambda=0 on the expanding branch,

    a²(t)=a0²+2 sqrt(kappa A/3)(t-t0), t>=t0.

For positive Lambda set L=sqrt(Lambda/3), D=kappa A/3:

    a²(t)=(sqrt(D)/L) sinh(2 L (t-t_B)).

On the positive expanding branch the acceleration becomes positive once a⁴>kappa A/Lambda and remains positive thereafter. This is an exact accelerating Lambda+radiation model, not realistic primordial inflation with exit/reheating. Every one of the distributions above with the same A solves collisionless matter transport with exactly this same metric. The anisotropic F_epsilon is allowed: the momentum distribution is anisotropic but its stress is isotropic. The model is an exact Einstein–collisionless-radiation counterexample, not merely a fixed-background prescription.

Along a radial null ray the conserved magnitude K of comoving momentum gives dt/dlambda=K/a, future affine length int a dt/K divergent. Since T_kk=(rho+P)K²/a², for t>=t0,

    int kappa T_kk d lambda = (4 kappa A K/3) int a(t)^-5 dt < infinity.

The integral converges even for the Lambda=0 radiation solution. On a flat expanding radial future cone away from the apex, the transverse areal radius is a(t) times the increasing comoving radius; the angular congruence has no future zero. These facts do not supply DM-08's separately calibrated detector contribution. The positive finite integrated curvature and cofinal expansion can coexist with a constant nonzero normalized angular mode. Diminishing physical energy is not proof of statistical scrambling. This complements CALORIS's static-vacuum false friend using an independently expanding, genuinely reacting geometry.

## FL-07. Pure global activation state with a thermal local sector

For two bosonic modes (R,C), let 0<=z<1 and theta real. The standard two-mode squeezed-vacuum form, up to phase convention, is

    |Psi_z,theta>=sqrt(1-z) sum_(n>=0) z^(n/2) exp(i n theta)|n>_R |n>_C.

This is normalized and globally pure; z=tanh²(squeezing parameter). Tracing out C gives exactly

    rho_R=(1-z) sum z^n |n><n|.

For a chosen oscillator gap omega>0 (hbar=1), this is Gibbs with inverse temperature -log(z)/omega when z>0. At z=0 it is the vacuum limit. The common number distribution has mean z/(1-z), variance z/(1-z)², and Cov(N_R,N_C)=z/(1-z)². For finite z<1 its entropy is -log(1-z)-z log(z)/(1-z), while S(global)=0. Joint phase can change without changing either local distribution; for example <a_R a_C>=sqrt(z) exp(i theta)/(1-z) with the above phase convention. A product of the same two local Gibbs states has zero cross covariance and no such anomalous expectation. This is exact global conservation with thermal marginals and nontrivial relational structure. It is an illustrative bosonic state, not a calculation of the actual inflationary mode functions. Inflationary perturbations can be studied via squeezed/entangled states, but actual interactions and reduction matter (e.g. Brahma, Alaryani, Brandenberger 2020, https://doi.org/10.1103/PhysRevD.102.043529). Neither thermal marginals nor quantum entanglement alone imply all-order independence of native arithmetic digits.

## FL-08. The arithmetic transport contract remains load bearing

Let p_B be the mean dark-port probability of CH-01/RC-01, built from the actual four-pole original-zero cofactor and shared origin, not from a generic thermal distribution. Canonical proof spine and RC-01 give p_B->0 along covering dyadic shells iff pi is base-16 normal. Passing its coherent terminal receiver through the label-independent FL-04 erasure rail (known U compensated), without renormalizing failed receptions, gives dark probability eta_B p_B. If eta_B>=eta0>0 eventually and the coherent transport contract holds, convergence to zero is equivalent. If eta_B->0, even a locked digit cloud goes dark. Conditioning on a successful reception gives the original dark probability when eta_B>0; the repetition and resource cost can diverge as eta_B->0. A pure unitary rail transmits the actual source bias too; it cannot by itself turn a locked source into a Haar source.

Crucial additional mark: if the rail radiates a record of chronological arrival or phase even though its complementary state is independent of the internal code label at each individual tick, the inter-clock Gram overlaps need not be 1. The whole CH-03 coherence test remains compulsory; a succession of locally pure label transfers need not implement a globally coherent receiver. An uncalibrated phase rotation can make the constant lock dark, as in CH-03. For arbitrary Gram deviation bounded by delta_B=B^-2 sum|G_ij-1|, the difference in dark probabilities is <=delta_B by the CH-03 formula and |delta_label-1/b|<=1. Thus the actual dark detection needs vanishing delta_B (or a separate faithful inverse) in addition to throughput.

If the surrounding virtual field is to be a primordial statistical background, give it an actual state algebra, evolution and coarse-graining map. It must distinguish global pure/thermal reduced/kinetic occupation/empirical digit laws; the preceding proofs concern different objects. In particular, no proof from mere stretching, a finite stress integral, perfect transport, thermal occupation or finite-order whiteness can imply pi normality. Positive-threshold rail detection plus the finite focusing budget in DM-08 would suffice, but the present local model does not establish global continuation, selected coupling, cofinal gain or resource. Direct TARGET PS remains OPEN.

Next discriminators: (1) choose a native arithmetic coupling for the signed complementary winding, feed selected and wrong-seed/deleted-winding controls through the same activation and receiver; (2) derive a transversely localized reacting guide with independently measured eta, lateral leakage and chronological Gram; (3) determine which global/comoving correlations survive the actual wavefront expansion/reduction, test the FL-06 same-stress anisotropy and FL-07 thermal pair; (4) try a genuine reheating/interaction model rather than free redshift, preserving the authenticated decoder. Pass if an independently derived property forces decay only on actual selected source, not all cofinal locked controls. Finite local success or arbitrary Haar masking is ambiguous for the asymptotic target.