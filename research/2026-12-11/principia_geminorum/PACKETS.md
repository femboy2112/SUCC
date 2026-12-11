# GE-01–03 — Chiral step packets and the actual knowledge volume

## Exact Hilbert transform and reflection

Circle T=R/Z, e_k(x)=exp(2pi i kx), inner product with normalized Haar dx. Remove k=0; H=-(1/2)d²/dx² on the usual self-adjoint domain, H e_k=2pi²k² e_k. For any finite real signed measure mu, define psi_mu by Fourier coefficients mu_hat(k)/(sqrt(2) pi |k|) for k!=0, zero at 0. This is H^-1/2(mu-mu(T)Haar) in distributional notation, a genuine L² vector. Define the circular Hilbert transform R by multiplier -i sgn(k) on k!=0, parity P by (Pf)(x)=f(-x). Then R unitary on centered L², R²=-I, P²=I, PRP=-R, (PR)²=I. These identities are elementary Fourier calculations (R is an ordinary Hilbert transform, not the modular conjugation in PAIR.md). A second quarter-turn returns the original ray, with relative sign -; a reflected quarter-turn repeated returns exactly. The global sign of an isolated odd ray is unobservable, but a coherent even or reference component distinguishes the relative sign. A Fourier or spatial reflection is not in itself reversal of physical causal time.

Let h(x)=+1 for 0<x<1/2 and -1 for -1/2<x<0, extended periodically, with arbitrary endpoint conventions (all L² identities a.e.). This is the periodic centered Haar-like packet; not the Haar probability measure or the full localized Haar basis. For j>=0 let h_j(x)=h(2^j x), f_j=h_j*mu, where convolution against finite measure is defined in L². Direct integration gives h_hat(k)=2/(pi i k) for odd k, zero for even k and zero mode. Thus h_j_hat(k)=2/(pi i l) iff k=2^j l, l odd; otherwise zero. Each f_j belongs to exactly that disjoint frequency grade. Let E_j project onto these modes. Then exactly

    2^-j f_j/sqrt(8) = R E_j psi_mu,
    R psi_mu = (1/sqrt(8)) sum_(j>=0) 2^-j f_j,
    J(mu)=||psi_mu||²=(1/8) sum_(j>=0)4^-j ||f_j||².

The sum converges in L² by orthogonality, not by a physical assertion of infinite operations. The phase-bearing grade fields, translated over x, reconstruct the entire centered measure: apply -R then H^1/2 as a distribution, or divide each nonzero Fourier coefficient by its known h_j coefficient. Mass must be separately supplied. Inversion at unbounded frequency is unbounded in the plain L² norm (the multiplier scales as |k| after assembling), so exact recovery does not give uniform noisy recovery. A single packet at one fixed translate or just a norm is not full tomography.

## The -1 to 2 normalization and finite exact identity

B_2({t})={t}²-{t}+1/6 has Fourier coefficients 1/(2pi² k²), k!=0. Thus J(mu)=int int B_2({x-y}) dmu(x)dmu(y). This is the existing -1 to 2 selected-gap reflection in BASEL_TWO_THREE; no new functional equation asserted. DLMF https://dlmf.nist.gov/24.8.E3 and https://dlmf.nist.gov/25.6.E3 give the classical constants. Autocorrelation of h under translation is 1-4||t|| on the circle (two step boundaries); integrate the four constant pieces. The exact pointwise identity

    B_2({t})-(1/4)B_2({2t})=(1-4||t||)/8

also follows by expanding the quadratics on 0<=||t||<=1/2. Hence for ANY finite real signed mu, J(mu)-J((times2)_*mu)/4=||h*mu||²/8, an alternative elementary derivation of the full grading. Iteration gives for every K>=1

    J(mu)=(1/8)sum_(j=0)^(K-1)4^-j||f_j||² +4^-K J((times 2^K)_*mu).

For probability mu the remainder lies in [0,4^-K/6] because point norm²=1/6 and Jensen. For signed mu multiply upper bound by ||mu||_TV². At the point mass delta_0 each f_j has norm²=1 and J(delta_0)=1/6=zeta(2)/pi²=-2 zeta(-1). This gives the precise Haar-packet reading of that constant. For a general selected source the actual finite J varies with the gap distribution. The ordinary negative zeta argument, negative Fourier frequency, negative physical time and opposite causal boundary condition are different types.

## GE-02. Four grades suffice for the primitive statistic

For b=16 and primitive modes k not divisible by b define J_prim=sum_(k!=0,b not|k)|mu_hat(k)|²/(2pi² k²). Then

    J_prim=J(mu)-b^-2 J((times b)_*mu)
          =(1/8)sum_(j=0)^3 4^-j||f_j||².

For probabilities, the canonical primitive tent p(mu)=int int [(1-b||x-y||)_+-1/b] dmu(x)dmu(y). Fourier coefficients for k!=0 are b sin²(pi k/b)/(pi² k²); derive by convolution of the interval indicator of width 1/b with its reflected copy and multiplying by b. Zero at b|k. Hence

    2b sin²(pi/b) J_prim <= p(mu) <= 2b J_prim.

The inequalities apply also to the corresponding signed-measure kernel form. For exact selected cofactor mu_B of the proof spine (literal zero seed and paid tail), the canonical equivalence p(mu_B)->0 on dyadic covering shells iff pi base-16 normal now says iff every one of the four translated packet L² norms tends to zero. This is a new filter-bank realization of the known criterion, NOT four scalar finite samples or a new selected bound. Fixed phase/translate, magnitude-only sampled data and independent origin averaging before squaring can hide defects. A uniform 16-grid has primitive p=0 but full J=1/(6*256); that distinction is essential at a finite aperture. An invariant T16 limiting measure has periodic grade norms ||f_(j+4)||=||f_j|| and hence J=J_prim/(1-1/256); this is an exact stationary statement, not stationarity of the finite cloud.

The actual finite probes use U0=0, U_n=16U_(n-1)+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), v_n=floor(H_n frac U_n)/H_n, H_n=lcm(3, odds<=2n-1). Exact pair Bernoulli and tent versus independently integrated translated step functions at seam intervals; no imported pi digits, fitted phase or stochastic replacement. Shells B=2,4,8,16,32 and controls.

## GE-03. What is recoverable from the negative spectrum?

For real signed mu, mu_hat(-k)=conj(mu_hat(k)); the entire COMPLEX negative Fourier spectrum with the mass determines the positive spectrum and the measure by Fourier uniqueness. If mu^- is the parity pushforward, f_j[mu^-]=-P f_j[mu] and psi_(mu^-)=P psi_mu. Known orientation and phase therefore let a reflected packet bank reconstruct the original state. Negative Fourier frequencies are not independently identified with negative causal time; the required intertwiner remains open.

Power spectra alone determine autocorrelation, not the state, even up to rotation/reflection. On the odd rational grid Q=101 take A={0,1,4}, B={0,10,22}, X=A+B and Y=A-B modulo Q. Both have nine distinct labels; X={0,1,4,10,11,14,22,23,26}, Y={0,1,4,79,80,83,91,92,95}. Their uniform laws have equal power spectra at EVERY integer frequency because |A_hat B_hat|=|A_hat conj(B_hat)|. The exact ordered-difference histograms agree. They are not translates or reflected translates: their cyclic gap multisets/order differ under every one of the 202 dihedral maps (explicit finite exhaustive check in probe). Thus every Green-energy grade and full J agrees although the states differ. A zero full power defect still certifies Haar; equality of two nonzero defects cannot reconstruct their state. The same obstruction affects negative-causal power-only claims. Full signed phase access plus a common calibrated basis, not just spectral eigenvalues, is load-bearing.

A further boundary: the actual opposed real future tail -T_n of the BBP source solves the same affine recurrence as U_n; separation U_n-(-T_n)=16^n pi/16, and T_n->0. It is not the parity reflection of the observed phase. Arbitrarily changed homogeneous seeds alter U_n while leaving T_n unchanged. The tail alone does not select the positive history; the original boundary and source passport do. No backward causal influence is assumed.
