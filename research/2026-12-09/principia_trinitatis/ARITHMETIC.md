# TT-09–10 — Fixed-point detuning, primordial clock and the selected source

Original forcing r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_n=16U_(n-1)+r(n). Parent #832 uses R_n=15U_n, g(n)=15r(n). Do NOT confuse the two normalizations. The completed phase x_n={16^n pi/16}={U_n+T_n}, T_n=sum_(j>=1)16^-j r(n+j), obeys x_(n+1)=16 x_n mod 1. All empirical measures below are over the actual named clocks and zero boundary, not random seeds. The Green energy J(mu)=sum_(h!=0)|muhat(h)|^2/(2 pi^2 h^2)=double integral B_2({x-y}) dmu(x)dmu(y), B_2(t)=t^2-t+1/6. These classical Fourier identities and the dyadic-shell-to-prefix result are in #823 DC-02/03.

## TT-09. Unsigned fixed-point detuning is sufficient (paper proof)

Let b=16. The completed difference d_n={x_(n+1)-x_n}={(b-1)x_n}. The fixed point set of x->b x is F={j/(b-1):0<=j<b-1}, and ||d_n||_T=(b-1)dist(x_n,F). Define actual raw step D_n={U_(n+1)-U_n}={15U_n+r(n+1)}. From main docs/principia/SELECTED_PAIR_ESTIMATE.md, r>0, decreasing and -r'(u)<=15/(4u^3) for u>=2. For n>=1,
    r(n+1)-15T_n=15 sum_(j>=1)16^-j (r(n+1)-r(n+j))
    lies in [0, 1/(4(n+1)^3)].
Use the derivative bound and sum (j-1)16^-j=1/225. This proves cubic raw-step error, not just the quadratic absolute-position error. The raw step is computable after the next causal tick; no infinite tail is evaluated by the talisman. In #832's finite register read R_n at integer harmonic h, then apply the known next injection phase e(h r(n+1)) as a marked local gate; r(n+1)=g(n+1)/15 is an exact rational and the finite phase register must pay its denominator. Retain the root.

For a block [B,2B), define mu_B empirical x_n, nu_B empirical d_n, tilde nu_B empirical D_n, and symmetrization nu^+=(nu+(-id)_*nu)/2. Then the following are equivalent along dyadic B:
    (a) pi base-16 normal;
    (b) nu_B converges weakly to circle Haar;
    (c) nu_B^+ converges weakly to circle Haar;
    (d) tilde nu_B^+ converges weakly to circle Haar;
    (e) J(tilde nu_B^+)->0;
    (f) empirical ||D_n||_T converges weakly to uniform density 2 on [0,1/2].
In particular knowing just unsigned distance to the fixed point set at sufficient resolution, and the authentic dynamics, is enough. Signed phase remains necessary for more general reconstruction/causal interaction, not this particular statistical decision.

Proof and quantitative transfer: write unit feature Phi(x)=(sqrt(w_h) e(hx))_(h!=0), w_h=3/(pi^2 h^2), so ||E_mu Phi||^2=6J(mu), <Phi(x),Phi(y)>=6B_2({x-y}) (real). For integer L>=1, average L forward shifts of each block point; endpoint error <=(L-1)/B by telescoping and unit norm. Jensen on the empirical clock then gives
    sqrt(6J(mu_B)) <= (L-1)/B + sqrt(E_B ||(1/L) sum_(j=0)^(L-1) Phi(x_(n+j))||^2).
The squared term equals 1/L + (2/L^2) sum_(i<j) E_B 6B_2(k_ij d_n),
    k_ij=(b^j-b^i)/(b-1) is a nonzero integer.
This is the crucial fixed-point divisibility. Each B_2 term is even on the circle, so depends ONLY on nu_B^+. Its Haar integral is zero. Fourier Cauchy–Schwarz gives |integral F d(nu^+-Haar)|<=sqrt(J(nu^+)/2)||F'||_2 for continuous piecewise C^1 F (H1 approximation); for F=6B_2(k x) the derivative norm is 2 sqrt(3)|k|. Hence
    sqrt(6J(mu_B)) <= (L-1)/B
      + sqrt(1/L + (2 sqrt(6)/L^2) sum_(i<j) k_ij sqrt(J(nu_B^+))).
All terms are explicit; L may be fixed then sent to infinity, or grow slowly with the paid k_ij multiplier. Also
    J(nu_B^+) <= J(nu_B) <= (b-1)^2 J(mu_B)
by Fourier sampling and the square of real-part inequality. For the raw-step substitution, ||Phi(x)-Phi(y)||^2=12 d(1-d), d=||x-y||. Symmetrization is the contractive projection to the even feature part. The cubic step error therefore gives
    |sqrt(6J(nu_B^+))-sqrt(6J(tilde nu_B^+))| <= sqrt(3)/(B+1)^(3/2).
This proves the finite bound entirely with accessible raw phases. Haar convergence is equivalent to J->0 by nonzero Fourier modes and summable weights. Symmetrization gives equivalence with the unsigned distance law, since all even continuous circle functions factor through ||x||. The dyadic-to-prefix step uses #823 DC-03: whole dyadic prefix laws approach Haar; any incomplete prefix limit is dominated by a bounded multiple of Haar and invariant under T by endpoint telescoping; invariance and Riemann–Lebesgue force every nonzero Fourier coefficient zero. Conversely normality gives all shell convergence. QED.

The proof can also use only individual cosine averages: if every Re E exp(2 pi i h D_n)->0, the even measure is Haar. No need to measure imaginary harmonics for this decision. A single harmonic, mean detuning, average local positive heat, or fixed finite mode bank is not sufficient. E.g. uniform invariant grid on denominator 17 has its first sixteen Fourier harmonics zero, but mode 17 persists (b=16 permutes grid; multiplication by 15 permutes it). Any finite harmonic bank can be fooled by a larger odd grid. Exact finite source Green numbers in the receipt are rational-grid diagnostics; their finite trend does not bound the future.

## TT-10. Differential primordial clock versus actual selected state

Use the full additive solenoid S=(R x Zhat)/diag Z, as in #821, and source lift iota(r)=[r,(r at 2,0 at odd primes)] for rationals with odd reduced denominator. For X_n=b X_(n-1)+iota(g(n)), take rational character chi_q. Then
    chi_q(X_n) conjugate(chi_(b q)(X_(n-1)))=chi_q(iota(g(n))).
This exact clock readout cancels arbitrary initial state, given access to both coherently transported ports. For d=2^k and q=1/d, the right side is exp(2 pi i (g(n)-[g(n)]_d)/d). Inherited grouped forcing g(n)=15[4/(8n-7)-1/(8n-3)-(3n-1)/((2n-1)(4n-1))] is a Z_2 isometry: first two divided differences even, the last quotient odd because the denominator polynomial is odd with even divided differences. Hence g permutes every binary residue ring. Since 0<g(n)<=225/(8n-7)^2, for n>=4 its real value is <3/8. A phase error <=1/(8d) turns then still allows correct nearest-root decoding (strict total <1/(2d)); invert calibrated g mod d to recover n mod d. Actual differential separation v2(g(n)-g(m))=v2(n-m). Growing k costs finer phase resolution and does not reveal absolute integer n from a fixed finite port. This forcing clock is a current reference, not a physical radiation field. #810's negative-even zeta jet moments encode the prime-power birth journal as a distinct spectral record; no automatic dynamical coupling between the two is inferred.

The seed-cancelling reference is deliberately blind to the arithmetic decision. Same forcing comparison X_0=[-beta,0], beta=sum b^-n g(n)=15pi/16, gives projected root phase ->0, while retaining precisely the same differential clock record (#821 TL-08). The physical/geometric reference cannot be treated as the selected signed current. For the corresponding unnormalized circle source choose seed -pi/16; the completed orbit is zero and raw step tends to zero (cubic tail). The even resonator then tends to J=1/6, not a false vacuum. This is a comparison seed, not the actual pi source and not a counterexample to pi normality. The target remains the actual even detuning asymptotic or equivalently the selected complementary signed pair gate in #825. No derived asymptotic cancellation in this packet.

The fixed point set of the full rational solenoid radix automorphism is not fifteen points (torsion-free); the fifteen landmarks above belong to the projected circle. Do not mistake their geometry for full carrier topology. Extra binary ports and cofinal root reconstruction of #821 remain necessary for the full observation task.
