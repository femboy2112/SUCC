# CM-05–07 — polynomial-lag source coupling and the communication band's signed Green residual

## Actual source and CRT readout

Use original zero-seed R_n, beta and completed phases of BAND.md. Fix shell B, N=2B+1, R_N=A/q reduced odd. Extract Q=Q3 Q5 with Q_p the complete p-power divisor of q, p=3,5, E=q/Q. Inherit the exact depths Q3,Q5=Theta(B) from TC-01/RV-04, and RV-INCOMPLETE (RV-05) / HO-TWO (#778 at 5f02a4eb69fbef51e788fdaea178c21b1dc80593, #783 at cb46296c49670990eadbfa1249b7b3167e8915b8). Set c_Q=[A E^-1]_Q, u=[A Q^-1]_E, z=(A-c_Q E-u Q)/q, w=[z+c_Q Q^-1]_(b^B).
For t=1,...,B,
    P(t)=[c_Q b^-t]_Q/Q, F(t)=[w]_(b^t)/b^t,
    Z(t)={P(t)+F(t)}={(z+c_Q/Q)/b^t}.
For t outside that interval use the unwrapped rational definition of Z (or extend w to the required depth). The exact actual completed phase is
    y_(N-t)=Z(t)+(u/E+T_N)b^-t mod1, T_N=b^N beta-R_N in (0,tau_N],
    tau_N=15/[(8N+1)(8N+2)].
This is HO-08/#808. The prior #815 CO-LAG used fixed lags and a fully signed Green sum. We extend the usable primary projection bounds uniformly to polynomial lags even though their real harmonics are exponentially large. No GRH assumption.

## CM-05. Polynomially separated observers and a uniform primary aperture (paper proof)

Let h be a nonzero integer, d>=1 lag, and ell=h(b^d-1). The actual selected echo is W_B(ell)=mean_(n=B+1..2B)e(h(y_(n+d)-y_n)). Its grouped primary and complement are A_d,h(t)=e(ell P(t)), F_d,h(t)=e(ell F(t)) (notation F_d,h denotes the character, not the real phase). For t>d, transporting BOTH endpoints gives phase error bounded by 2 pi |h|(1+tau_N)b^(d-t); for the first d samples use the trivial bound 2. Therefore
    |W_B(ell)-mean_t A_d,h F_d,h| <= O((d+|h|)/B).
At the all-harmonic level use B_2 directly: |B_2|<=1/6, 1-Lipschitz on circle, so the mean discrepancy in the signed Green echo costs O((d+1)/B), independently of the exponential size b^d. This also follows from the exact relation b^d Z(t)=Z(t-d) mod1 when t>d. Do not apply the ordinary |ell|/B single-harmonic transport bound.

At p=3,5 LTE gives v_p(b^d-1)=1+v_p(d). Thus if q_p=Q_p/gcd(Q_p,ell), the reduced echo conductor satisfies
    q3 q5 >= Q3 Q5/(15 |h| d).
The further autocorrelation at positive gap e<B has reduced q'_p=q_p/gcd(q_p,b^e-1), so
    q'_3 q'_5 >= Q3 Q5/(225 |h| d e).
If |h|d<=B^(1-epsilon) for fixed epsilon>0, their product >= c B^epsilon, uniformly over all such gaps, and eventually one port is nonconstant (p-power conductor >p). The conductors are always <= C_0 B. Apply the inherited RV-INCOMPLETE uniform unmodulated bound O(B^(5/6) log(2B)) to the lag correlations. Expanding same-label pair sums as in RV-06 proves
    ||Pi_(B,m) A_d,h||_2^2 <= min(1,2m/B+C_0' B^(-1/6) log(2B)),        (CM-APERTURE)
uniformly in the stated h,d and all m>=1 (use trivial bound when 2m>=B). For m<=B/2, the cell-size lower bound is B/(2m); the diagonal gives 2m/B, and at most B/m lags times the uniform incomplete bound gives the rest. Constants depend on the inherited depth bounds and the onset can depend on epsilon. Finite cases with both lag ports constant MUST be retained; the exact replay records them.

A new uniform temporal-frequency version: for every real theta and every consecutive I of length<=B,
    |sum_(t in I) A_d,h(t)e(-theta t)| << B^(5/6) log(2B).                (CM-TILT)
Proof: q3 q5 >= c B^(1+epsilon), so the combined period T=(q3/3)(q5/5) with the appropriate period-one conventions is >=c' B^(1+epsilon). In the low-product case q3 q5<=B^(5/3), complete DFT coefficients are bounded by sqrt(q3 q5) as in RV-05. Fourier inversion with arbitrary theta costs O(|I|/T+log(2T)) rather than merely the integer-grid geometric bound: choose the closest k/T, bound its geometric sum by |I|, and the remaining kth-nearest by O(T/k); divide by T. This is O(log B) since T>=c'B. In the high-product case q3 q5>B^(5/3) both q_p>B^(2/3)/C_0. Use RV-05's stride L=3^floor((2/3)log_3 B) and K=floor(B^(1/3)). The averaged Cauchy/van der Corput inequality for the zero-extended interval (length after shifts <=2B) has diagonal O(B/K); each nonzero shift jL multiplies the unmodulated lag chirp by constant e(-theta jL). Its conductors satisfy q'_3<=C B^(1/3), q'_5<=C B, q'_5>=c B^(1/3)>5, so the product <=C B^(4/3) and direct unmodulated completion gives O(B^(2/3) log B). The original RV-05 argument then gives |sum|^2<<B^(5/3) log B uniformly in theta. No assumption about an arbitrary tilt of a SMALL-period derivative: the tilt disappears from the correlations. This is the needed restriction for a valid arbitrary-real-frequency bound. If a short period were allowed, a resonant twist could give a large complete-period contribution.

Consequences: the normalized discrete B-point Fourier coefficient of the actual primary echo is <=C B^-1/6 log B at EVERY frequency, and its finite temporal spectral mass in any arc of length 2delta is <=C delta B^(2/3) log^2 B. The latter uses the definition B^-1|sum A e(-theta t)|^2 dtheta, not a putative independence assumption. For delta=B^(-5/6), e.g., the primary has a vanishing near-DC band of width still much larger than 1/B. This is an unconditional source-specific exclusion of low-frequency primary coherence on the polynomial-lag bank.

## CM-06. Exact signed Green interaction of a geometric or rectangular convoy (paper proof)

For c0>0 let s=1+c0/log B and take either m=1,...,J with J=floor(B^theta0), 0<theta0<1, or J=B-1. Give these labels weights p_m=m^-s/sum_(j<=J)j^-s. Pi_m is the empirical conditional expectation given t mod m, not the profinite Haar projector. For unit primary A=A_d,h and complement F=F_d,h define the bilinear predictable and remaining signed amplitudes
    U_(B,d,h)=sum_m p_m mean_t (Pi_m A)(Pi_m F),
    R_(B,d,h)=sum_m p_m mean_t ((I-Pi_m)A)((I-Pi_m)F).
Conditional expectation commutes with complex conjugation; the two mixed terms vanish. EXACTLY mean AF=U+R, with |R|<=1 by Cauchy-Schwarz and projection contractivity. No independent phase randomization.
By CM-APERTURE, Cauchy-Schwarz gives uniformly for |h|d<=B^(1-epsilon),
    |U| << sqrt(J/B+B^-1/6 log B)                         (CM-PRED, J=B^theta0).
For J=B-1, use sum_m p_m m/B=O_(c0)(1/log B) (numerator <=B, denominator Theta(log B) by integral comparison) in place of J/B. A subcritical polynomial cutoff therefore gives a polynomial saving, at the cost of restricting the reference modulus distribution; its probability in the full positive zeta law tends 1-exp(-c0 theta0), a nonzero fraction. Both choices are declared instruments, not a prior on the actual source.

Define all-mode residual G_(B,d)=sum_(h!=0)w_h Re R_(B,d,h), bounded in absolute value by 1/6. Its exact finite cell formula (before real zeta weights) follows by absolute Fourier summation:
    raw(d)=mean_t B_2({(b^d-1) Z(t)}),
    predictable_m(d)= (1/B) sum_cells C (1/|C|) sum_(t,t' in C)
                         B_2({(b^d-1)(P(t)+F(t'))}),
    G_(B,d)=raw(d)-sum_m p_m predictable_m(d).
Every kernel can be computed on rational CRT states exactly. This preserves the actual charge/complement interaction and both conjugate phases. Averaging the two ports independently globally would change the residual.

For rho=1-1/H, H=B^kappa (0<kappa<1, integer rounding harmless), define omega_(rho,d)=2(1-rho)rho^d/(1+rho), d>=1, and a0=(1-rho)/(1+rho). These weights plus a0 sum to one. Expand the squared causal filter in BAND.md and shift the two endpoints to the common shell. Total shift error is O(H/B): each pair of lags j,k costs O(max(j,k)/B), average max<=2(H-1). Exactly the diagonal contribution is a0/6 and the off-diagonal weights are omega_(rho,d). Similarly for H consecutive trailing windows the weights are 2(H-d)/H^2, d=1,...,H-1 and diagonal 1/(6H), as in CO-LAG. Choose kappa<kappa'<1, D=floor(B^kappa'), choose nu>0 with nu+kappa'<1, and truncate h to |h|<=B^nu for applying CM-PRED. The harmonic tail costs O(B^-nu) by summability, geometric lag tail O(exp(-D/H)), rectangular lag tail zero. All-mode terminal transport weighted by the lags costs O((H+1)/B), using their mean lag O(H). Thus for the actual source
    S_B(K_rho) = a0/6 + sum_(d>=1)omega_(rho,d) G_(B,d)
             + O(H/B + exp(-D/H) + B^-nu + E_pred),      (CM-STEADY)
where E_pred is either bound above. The formula defines the residual at any d even beyond the proved aperture; its tail is bounded by 1/6. The same conclusion holds with the rectangular weights and diagonal from CO-05. In particular vanishing of the single real weighted residual (not each lag separately) is equivalent to normality for either band, since the paid terms vanish, and S_B->0 iff normality. This is the actual signed interaction gate at the E-Tower. No theorem yet proves that residual vanishes; the proven suppression is only U.

Persistent bias requires many active signed lag channels. For fixed h with |W_B(h)|>=eta>0 on a subsequence, apply the scalar version of the past-band Jensen inequality in CM-02 and the same lag expansion with weight one rather than w_h. It yields sum omega Re R_(B,d,h)>=eta^2-o(1). The predictable and transport errors tend to zero uniformly for d<=D and geometric tails are paid. For d<=C_eta H (choose C_eta large enough that tail <=eta^2/8) the weighted sum is >=eta^2/2 for sufficiently large witnessing B. Since |R|<=1, the mass of lags there with Re R>=eta^2/4 is >=eta^2/4. Each weight <=2/H, hence at least eta^2 H/8 lags (up to rounding). For rectangular weights the whole range d<H already satisfies the same conclusion. A finite number of exceptional lags cannot sustain persistent selected bias. This is a lower bound on its required collective coherence, not the missing upper bound.

## CM-07. Temporal bandwidth and an actionable charged predictor gate (paper proof)

On t=1..B use the orthonormal discrete Fourier basis e(k t/B). For any set S of K frequencies, including adaptive sets, CM-TILT gives
    ||Pi_S conjugate(A_d,h)||^2 <= C K B^-1/3 log^2 B.
Hence if the actual complementary echo F_d,h is approximated by a K-mode predictor with empirical L2 error epsilon_(d,h),
    |mean A_d,h F_d,h| <= C sqrt(K) B^-1/6 log B + epsilon_(d,h).
No uncharged basis change: the projection of conjugate(A) handles the signed bilinear pairing. It holds uniformly for the stated large echo aperture. This extends the Fourier-predictor perspective of #776 and separation-rank perspective of #789/#804 to the polynomial-lag communication band with arbitrary temporal modulation. If K_B=o(B^(1/3)/log^2 B) and the normalized sum of actual errors with the omega and w_h weights tends to zero (truncate the already paid tails), then the normality criterion closes by CM-STEADY or the direct lag expansion. This is a sufficient predictor premise, not a derivation of such a predictor.

Conversely each of the persistent-bias lag witnesses from CM-06, with fixed h, has |mean A F|>=eta^2/8 for all sufficiently large B by CM-PRED. A temporal Fourier approximation of that F with error <=eta^2/16 needs K>=c_eta B^(1/3)/log^2 B. Thus persistent bias demands substantial complementary bandwidth over a positive density of observer lags, not merely one strong interaction. This is a mathematical lower bound in this particular decoder grammar, not a universal computational complexity result. The finite echo and shared-transcript replays show the coherent lock remains visible; they do not demonstrate vanishing approximation errors for the selected source.

Crucible: #808's moving dyadic seed lock retains Q, replaces w by [c_Q Q^-1]_(b^B), and leaves Z(t)=c_Q/(Q b^t), near zero across the shell. It changes the authentic initial boundary. Both marginal primary and conjugate-primary complement can pass the predictable aperture test while their signed residual is large. The communication channel, source shift laws and generic dissipation must not average away this comparison. Proving an actual signed high-bandwidth interaction estimate using original prebirth and carry constraints is still the verdict-changing task.
