# RE-05/06. The signed higher-order echo and the access firewall

Pin #796 TS-01 through TS-05 (actual chronological history, pinched coset sectors, source authentication); #793 VI-06 (coherent echo); #791 APX-04 (same-screen old-charge zero-word controls); #783 HO-08 (grouped terminal phase); #781 TA-05/06 (actual signed current). These are read-only inputs. We give a new positive, source-dependent return kernel that retains the SIGNED selected phases, and an independent aperture test. A small positive return is not automatically evidence of normality.

## RE-05. A single higher-order echo-energy criterion (paper proof)

Use I_B={B+1,...,2B}, i=n-B-1 in [0,B-1]. Fix any integer k>=1, h!=0 fixed. Write z_i=e(h R_(B+1+i)) with e(s)=exp(2pi i s), W=B^-1 sum z_i, eta=|W|. The following finite inequalities in fact hold for arbitrary complex |z_i|<=1, with no distribution hypothesis. Set
    f(y)=B^-1 sum_i z_i y^i,
    E_(B,k)=int [B(1-y)]^k |f(y)|^2 mu_(B+1)(dy).
This is the phase-tagged return through the actual spectral carrier. By SEAMS.md, for v_i=z_i/sqrt(B),
    E_(B,k)=<v, B^k L^*(I-M)^k L v>
           =B^k sum_(d=0)^k (-1)^d binom(k,d)<v,K_d v>
           =B^(k-2)/g(B+1) sum_(i,j) z_i conj(z_j) (-Delta)^k g(B+1+i+j).
The sum is real nonnegative by the integral representation, not because its off-diagonal terms are positive. The operator is a source-derived positive observable, not physical energy. Define mass M_(B,k)=B^k (-Delta)^k g(B+1)/g(B+1)<=6(k+1)! by MODES.md. The operator norm is at most M_(B,k), using Cauchy-Schwarz in the finite clock sum. The unamplified branch (I-M)^(k/2)L is a contraction; its isometric dilation can record success amplitude in a flag and complementary amplitude in another register. Amplification by B^k is a numerical rescaling of the probability, not free coherent access or a source of physical energy. Estimating a probability to error epsilon/B^k by independent repetitions can cost O(B^(2k)/epsilon^2); no efficient preparation or quantum speedup claimed.

Finite lower and upper bounds:
    eta^(k+4)/[60(k+2)] <= E_(B,k) <= M_(B,k) A_B^2,       (RE-ENERGY)
    A_B=max_(1<=r<=B) |sum_(i<r) z_i|/B.
For the lower bound, |f(1)-f(y)|<= B^-1 sum_i i(1-y)<=B(1-y)/2. Set x=B(1-y). On 0<=x<=eta, |f|>=eta/2. The density of mu_(B+1) in x on 0<=x<=1 is >= x/15 for B>=2: nu density >= (15/16)(1-y) by Q(t)>=(1-t)4 and 1-y^(1/8)>=(1-y)/8; g(B+1)<=225/(64B^2) by Q(t)<=15(1-t); and (1-x/B)^B>=1/4 on this interval. Integrate x^k eta^2/4 against x/15 to obtain the lower bound. For the upper bound, summation by parts writes f(y) as a nonnegative combination of normalized prefix sums with total weight one (including the last sum); hence |f(y)|<=A_B. Integrate.

Therefore, for ANY ONE fixed k>=1,
    pi normal in base 16
       iff E_(B,k)(h)->0 for each fixed h!=0 on all dyadic B.      (RE-GATE)
If normality holds, the raw phase has the same prefix asymptotics as the completed 15-times orbit because the positive original completion tail is O_h(n^-2). All prefix sums through any r in a shell are uniformly o(B), so the upper bound applies. Conversely the lower bound gives every selected dyadic shell Weyl mean ->0. Complete dyadic shells imply the dyadic prefix laws tend to Haar by geometric weighting. Any arbitrary prefix of length between consecutive powers of two is dominated by twice the next dyadic prefix law; a subsequential limiting law is absolutely continuous with respect to Haar and radix-invariant by the two endpoint shift on the completed orbit. Its Fourier coefficients at h and b^j h agree, and tend to zero by Riemann-Lebesgue; hence it is Haar. Multiplication by 15 reflects normality via the same invariant-law argument and the finite covering (as in TA-02). This avoids falsely treating complete dyadic shell means alone as controlling arbitrary partial sums of general bounded sequences. The new gate is an equivalence, not a proof that its selected energy vanishes.

## RE-06. Coherence access and robust passage (paper proof)

In the native chronological position/clock state from TS-01, restrict to the shell and project the talisman onto its |1> phase-tagged branch. This yields the normalized pure clock-position vector B^-1/2 sum_i z_i |n,alpha_n>. Retain the position record; the native aperture j allows coherent interference only within cosets of G_j. Let C_r be those cosets restricted to the B clocks, p_r=|C_r|/B, and define
    f_r(y)=B^-1 sum_(i in C_r) z_i y^i,
    E_(B,k)^j=sum_r int [B(1-y)]^k |f_r(y)|^2 mu_(B+1)(dy),
    C_j=sum_r p_r^2.
For the ideal pinched history the energy is exactly the expectation of the block-diagonal restriction of the RE-05 operator to the coset sectors. The position erasure needed for interference between distinct cosets is not permitted. The T=1 postselection is a phase-register readout, not itself an entanglement witness. C_j is the probability that two independent local flag observations agree; it is phase-insensitive, not an entanglement measure.

Since |f_r|<=p_r, the exact firewall is
    0<= E^j <= M_(B,k) C_j,
    |E-E^j| <= M_(B,k) (1-C_j).                           (RE-ACCESS)
The second inequality follows by retaining all cross terms between different sectors and bounding the absolute sum by sum_(r!=s) p_r p_s. There is NO monotonicity claim for E^j: restoring coherence may either increase or decrease the measured energy.

Inherit TS-01's a_j<=2 ceil(log_b B)+1 exceptional late clocks. At j<=B all but <=2a_j clocks are singleton sectors, so
    C_j <= 1/B+(2a_j/B)^2.
The precise integer bound of TS-01 can replace this coarse expression. Thus for early aperture the higher-order return is universally small, even for z_i=1 at every clock. This is a rigorous false-positive obstruction to inferring cancellation from absent access. Same-forcing offsets s add the same s to every alpha_n and preserve the entire coset partition exactly, so have the same phase-independent access score. APX-04's all-zero interior-word aliases have nearly unit W and nonvanishing full E by RE-ENERGY, but indistinguishably small early E^j. At B=64 and B=256 all tested early cosets are singleton, so early E^j is EXACTLY independent of the phases. Their finite full values are very different (see validation). No arbitrary phase scrambling or averaging of the literal history.

At j=2B all clocks are admitted, C_j=1, E^j=E. More generally, with ell=|I_B intersect [0,j]|, TS-01 gives one early sector of size >=ell and at most a_j extra late clocks there; all other nonsingleton sectors have <=2a_j late clocks in total. Hence
    (ell/B)^2 <= C_j <= (ell/B)^2+2a_j/B+5(a_j/B)^2+1/B.
For ell=0 use the sharper bound above. Thus C_j->1 forces ell/B->1. This independent phase-insensitive test prevents the echo-energy criterion from passing on a prematurely truncated knowledge volume.

Robust passage for arbitrary candidate density states: use TS-04's H_src and uniform unique history Xi, L0=2B+1, Tr(H_src rho)<=epsilon_auth. The gap >=L0^-2 gives trace distance D(rho,Xi)<=D0=L0 sqrt(epsilon_auth). Condition both on the same shell and T=1 flag, with ideal probability p0=B/(2L0). If D0<p0 then the conditional trace norm distance is <=d0=3D0/p0 (TS-05 conditioning proof applies to this joint projector). Pinching and subsequent measurements cannot enlarge this trace norm. Lift the clock operator to the authenticated position/clock subspace by J|i>=|n,alpha_n>, as J K J^*, and take its coset-block restriction. This defines a positive test on the full candidate work space, with norm <=M_(B,k), zero on irrelevant orthogonal directions. Implementing it requires access to the authenticated subspace and allowed coherent gates, not a free global verifier inside a prematurely closed screen. No efficient implementation assumption. Let Ehat and Chat be its conditioned energy and collision score on rho. Then
    |Ehat-E^j|<=M_(B,k) d0,   |Chat-C_j|<=2d0.
The second follows from contractivity on flag probabilities and |sum p^2-sum q^2|<=2||p-q||_1.

If the candidate passes Ehat<=epsilon_echo, Chat>=1-xi, then
    |W|^(k+4) <= 60(k+2)[epsilon_echo+M_(B,k)(xi+3d0)].   (RE-PASS)
No truth oracle is used; the original phase recurrence and source boundary determine the authentication. For genuine entanglement in the original shell (before T measurement), TS-03 gives J_j=1-|W|^2-sum p_r |W_r-W|^2. The last variance equals (1/2)sum p_r p_s |W_r-W_s|^2<=2(1-C_j). Thus the ideal J_j is at least 1-|W|^2-2(1-C_j). For the candidate, the shell-only conditioning norm error is also bounded by d0, and TS-05's 18-Lipschitz bound for its flagged purity witness applies. Hence asymptotically vanishing epsilon_echo, xi and L0 sqrt(epsilon_auth) force actual near-unit accessible entanglement witness in the authenticated shell, not just statistical correlation. Passing still requires independently authentic preparation and enough coherent access. At the full aperture the literal ground histories pass this new contract asymptotically iff the unknown normality result holds. This is an alternative sound passage criterion with a new source-derived observable and a separate access check. The actual signed small-energy theorem is OPEN.
