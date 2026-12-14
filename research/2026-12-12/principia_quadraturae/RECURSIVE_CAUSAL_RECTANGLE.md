# PRINCIPIA RECTANGULI RECURSIVI — arithmetic carry, Gamma smoothing, and the differential geometry of zeta normalization

Research continuation, 2026-12-13. Author cues: actualized values normalize by sqrt(2); log(2)/2-gamma as completion of a binary causal square; inverse-golden minus gamma (Oily-Macaroni) as a recursive affine rectangle; recursively applying a zeta-like shape to itself. Steelman: find a single source-preserving arithmetic recursion in which the binary and golden shapes have exact distinct normalizations, link their positive carriers to the historical Gamma(2) Oily boundary, and test what their comparison establishes about the original completed-zeta passivity problem. Parent 02f7ad5da71d812d0414cc69ff19599f4f0ed90b on open draft PR #915. Main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive only.

## Passport, provenance and mathematical boundaries

Direct donors: ANALYTIC_ACTIVATION_WAVEFRONT.md AA-01–08 (literal divisor and binary-slot source, reflected derivative-order wavefront, Euler–Mascheroni boundary); ZETA_REFLECTED_ANCHOR.md ZR-03–07 (complete xi at s=2, reflected squared-coordinate probability sheets and finite-jet control); SPECTRAL_CURVATURE_PASSIVITY.md CS-01–07 (binary variance and positive-real criterion); REFLECTED_CUCC.md RF-01/02 (retained origin and exponentiation). Read-only historical [FIBONACCII RECURSIVA #916](https://github.com/femboy2112/SUCC/blob/65e66262f6e496cab727d37e60b60adb78efdd51/research/2026-12-12/principia_fibonacci_recursiva/README.md), blob c825c89162b53f67d8848f6fd6c0b0da1e61d3f9, FR-01–04 actual Beatty partition, its entropy excess and recursive affine intervals; [original Oily #307](https://github.com/femboy2112/SUCC/blob/c41af6b0a1e96a7758cbf891cd56014be743beb0/research/2026-10-26/OILY_MACARONI_SOURCE_MELLIN_HILBERT.md), blob 593e08ffbc0220d546d7b7dabc58d3244b831eda, factorial exponential fixed point and original BBP Gamma(2) boundary; main docs/wiki/The-Oily-Macaroni-Principle.md, blob b33e84d8cbffc3e8bf6a1d1bbdb28f89f8dc8b60, original rank-two branching and fixed-golden firewall. No claim that the independent Beatty, Gamma and BBP source processes are identical. The new floor-carry identity does not rely on the existence of a Beatty partition for arbitrary branch weights; the original golden Beatty tree remains a separate labelled integer instrument.

Classical inputs checked: NIST DLMF 25.2, 25.5, 25.6, 5.7, 5.8.3 and 24.2.1 (https://dlmf.nist.gov/25.2, https://dlmf.nist.gov/25.5, https://dlmf.nist.gov/25.6, https://dlmf.nist.gov/5.7, https://dlmf.nist.gov/5.8, https://dlmf.nist.gov/24.2): Dirichlet and Mellin series, simple zeta pole and Laurent expansion, Euler product in Re s>1, Gamma products and log series, Bernoulli generating function. Euler transformation of alternating series is classical; the proof and rigorous tail needed here are supplied below. The general floor carry and Gamma smoothing identities are elementary deductions; no academic priority claim. No nontrivial zero locations used in a construction, computation or proof of a finite sign. The original completed source, including conductor one, Gamma and both rational pole factors, remains unchanged. No independent SUCC proof of RH, physical passivity, gravity, ER=EPR, universal Collatz or selected BBP normality. Older external proof-status statements are not relied upon or re-audited here.

## RR-01 — actual floor-carry recursion and positive Mellin carrier (PROVED LOCAL)

Fix m>=2 and real w_i>0 with sum w_i=1. In particular all w_i<1. Let rho_w(s)=sum_i w_i^s, D_w(s)=1-rho_w(s), E_w(s)=D_w(s) zeta(s), L_i=-log w_i, H_w=sum_i w_i L_i>0, M_j=sum_i w_i L_i^j, B_w=M_2/(2H_w). Here H_w is a branch entropy, not the reflected-zeta response H(v).

For t>=0 define
    K_w(t)=floor(t)-sum_i floor(w_i t).
Then K_w(t)=sum_i {w_i t}-{t} is an integer between 0 and m-1. The elementary floor inequality and fractional sum prove this without any number-theoretic randomness. For 0<=t<1 every floor vanishes. If omega is a finite word of branch indices, let w_omega=prod_i w_i along the word, including w_empty=1. Iterating the identity floor(t)=K_w(t)+sum_i floor(w_i t) yields, exactly,
    floor(t)=sum_(|omega|<J) K_w(w_omega t)+sum_(|omega|=J) floor(w_omega t).
Choose J with (max_i w_i)^J t<1; the last sum is zero. Hence the sum over all finite words is actually finite for each fixed t. This recursively accounts for the original number-line counting function. It is a count identity, not a unique address or primality algorithm for arbitrary branch weights. For equal b branches w_i=1/b, K(t)=floor(t)-b floor(t/b), the units digit of floor(t) in base b; grouping by depth gives its ordinary base-b expansion. For the golden weights (lambda,lambda²), group by total cost j (branch costs 1 and 2) to get
    floor(t)=sum_(j>=0) F_(j+1) K_g(lambda^j t),
where F_1=F_2=1. This is an exact Fibonacci-weighted count recurrence on the original real/positive integer observation line, separate from FR-01's unique labelled Beatty tree.

For Re s>1, integrate floor(t) against t^(-s-1) on [1,infinity) and use sum_n int_n^infty t^(-s-1)dt=zeta(s)/s. The analogous floor(w_i t) transform is w_i^s zeta(s)/s by substitution and vanishing below 1. Thus
    int_1^infty K_w(t)t^(-s-1)dt = E_w(s)/s.
The integral is holomorphic throughout Re s>0 since K is bounded. The apparent pole of E at s=1 is removable; by analytic continuation the identity holds on Re s>0. For any T>=1 its absolute complex tail is <=(m-1) T^(-Re s)/Re s. At real s>0 the integral is strictly positive (on a nonempty interval just above 1, K=1).

At s=1, E_w(1)=H_w and E_w'(1)=H_w gamma-M_2/2 by Laurent expansion. In logarithmic coordinates y=log t the normalized carry law is
    dC_w(y)=H_w^-1 K_w(exp y) exp(-y) dy, y>=0.
Its Laplace transform, using the same letter C_w(x) for the transform only when the argument is a scalar, is
    C_w(x)=E_w(1+x)/[(1+x)H_w], Re x>-1.
Its mean is 1-gamma+B_w. All log moments are finite; an explicit log-tail bound for the density is (m-1)e^-y/H_w. This is a source-derived positive carrier, not a finite rearrangement of a divergent sum.

## RR-02 — positive recursive convolution and all-order normalization (PROVED LOCAL)

Define
    R_w(x)=D_w(1+x)/(x H_w)
          =(1/H_w) sum_i w_i int_0^(L_i) exp(-x u)du .
The second formula proves R_w is entire, R_w(0)=1 and positive for real x. It is the Laplace transform of a bounded nonnegative variable U: first select branch i with probability w_i L_i/H_w, then select uniformly in [0,L_i]. Consequently E U=B_w, E U^k=M_(k+1)/[(k+1)H_w]. This is a length-biased uniform residual position, not the branch distribution itself.

Write Z(x)=x zeta(1+x)/(1+x), with removable value at x=0. The exact source identity C_w(x)=Z(x) R_w(x) follows from RR-01. For every integer d>=1 and any chosen finite collection of d branch profiles,
    Z(x) prod_(j=1..d) R_(w_j)(x)
        = C_(w_1)(x) prod_(j=2..d) R_(w_j)(x).
Thus it is the Laplace transform of the carry log position plus independent bounded residual positions, with genuine positive convolution and no resetting of the zeta source. Every recursive geometry choice is declared. The mean is 1-gamma+sum_j B_(w_j); higher cumulants add. With all profiles equal, the d-fold mean grows linearly and variance grows by (d-1) Var U. The variance is strictly positive, so the usual iid central limit theorem gives normalized Gaussian behavior of this observer-convolution family as d->infinity. This does not whiten an actual selected arithmetic orbit. Such observer-induced whitening can occur on a counterfeit source.

For the *undivided* function x zeta(1+x) R_w(x)^d, the exact logarithmic first derivative is the previous dialogue identity
    -partial_x log[x zeta(1+x) R_w(x)^d] at 0 = d B_w-gamma.
But it need not itself be a probability Laplace transform. Already for binary d=1 it equals eta(1+x)/log 2, tends to 1/log2>1 as x->+infinity, while its value at zero is one. The factor 1/(1+x) in Z is load-bearing for the positive convolution construction. Likewise Z alone is not a probability Laplace transform on [0,infinity): it starts at one, initially decreases (gamma-1<0) and returns to one at positive infinity. This distinguishes formal renormalization from actual positivity.

## RR-03 — the exact Gamma(2) bridge, binary sqrt(2), and the common J*0 jets (PROVED LOCAL)

Let Y have the carry law dC_w(y) from RR-01, and independently G have density g exp(-g) on g>0 (Gamma(2,1)). Set T=G exp(-Y). Equivalently X=exp(Y) has density K_w(x)/(H_w x²) for x>=1. Given X=x, the density of T is x² t exp(-xt), t>0. Therefore
    f_T(t)=(t/H_w) int_1^infty K_w(x) exp(-tx)dx
          = k_w(t)/H_w,
    k_w(t)=1/(exp t-1)-sum_i 1/(exp(t/w_i)-1).
The last identity follows by integrating each floor as a sum of step functions, e.g. t int floor(x) e^-tx dx=sum_(n>=1)e^-nt. This proves positivity from an explicit positive conditional law, and also follows directly from convexity of exp: each summand <=w_i/(exp t-1). The kernel is strictly positive at t>0. Its Mellin transform is
    E[T^(s-1)] = Gamma(s+1) C_w(s-1)
               = Gamma(s) E_w(s)/H_w, Re s>0.
This is a precise integer-carry-to-continuum Gamma smoothing. Gamma(2) is the same distributional *shape* as the original Oily BBP limiting reference; their joint source variables and selection laws have NOT been identified. The shape two here follows from the x^-2 carry measure and conditional scaled Gamma density.

At the logarithmic first jet,
    E log G=psi(2)=1-gamma,
    E log X=1-gamma+B_w,
    E log T=-B_w,
    geometric_mean(T)=exp(-B_w).
For binary weights (1/2,1/2), H_w=log2, B_w=log2/2, k_w(t)=1/(exp t+1). Thus the genuine positive Fermi kernel has geometric mean 1/sqrt2 exactly. The original comparison with Exp(1) is E log Exp - E log T=B_w-gamma. The geometric half-scale is consistent with the diagonal of a square or a halved-and-rotated sqrt2 rectangle; that is a separate declared geometry, not a deduction that every physical realized value must be scaled by sqrt2. For equal b branches the geometric mean is 1/sqrt b. For a d-fold positive recursive convolution in RR-02, multiply its Mellin transform by Gamma(s+1); this yields the same conditional Gamma smoothing with an additional independent scale exp(-sum U_j), and geometric mean exp(-sum_j B_(w_j)).

There is an exact retained-origin theorem for the *unnormalized* smooth kernel k_w. The Bernoulli expansion gives
    k_w(0)=(m-1)/2,
    k_w'(0)=(1-sum_i 1/w_i)/12,
    k_w^(2r-1)(0)= [sum_i w_i^(1-2r)-1] zeta(1-2r), r>=1.
Indeed the t^-1 poles cancel since sum w_i=1, and the coefficient of t^(2r-1) in the Laurent difference is B_(2r)/(2r)! times (1-sum w_i^(1-2r)). Alternatively split its Mellin integral at 1 and subtract finitely many Taylor coefficients at zero: the residue at s=1-2r equals that coefficient, while the residue of Gamma(s) E_w(s) equals -E_w(1-2r)/(2r-1)!. Comparing proves the normalized negative zeta jet, using the classical Gamma residues and continuation, without assuming a value to calibrate a finite integral. The Bernoulli evaluation agrees with DLMF 25.6. This generalizes the common finite correction of the reciprocal Green trace in ZR-01:
    zeta(-1)=k_w'(0)/(sum_i 1/w_i-1)=-1/12.
For binary k(0)=1/2,k'(0)=-1/4; for golden weights k(0)=1/2,k'(0)=-phi/6 because sum_i w_i^-1-1=2 phi. Thus the origin values agree, the derivatives retain their branch geometry, and the normalized invariant is the same zeta(-1). This is an exact retained-germ version of J*0. It supplies all negative odd values as normalized analytic derivatives, not the nontrivial-zero spectrum or a physical negative energy.

## RR-04 — the same golden matrix has projective, spectral and return-law readouts (PROVED LOCAL)

Put lambda=(sqrt5-1)/2, phi=1/lambda=1+lambda and ell=log phi. The historical Oily exponential Laplace map x->1/(1+x) is the projective action of
    M=[[0,1],[1,1]]
on (x,1), after dividing by its second coordinate. Its positive fixed point is lambda; its other fixed point is -phi. The exact cross-ratio relation is
    (F(x)-lambda)/(F(x)+phi) = -lambda² (x-lambda)/(x+phi).
Hence its projective convergence rate is the subleading eigenvalue ratio -lambda². The spectrum of M is phi,-lambda. Its determinant readout gives the golden branch zeta factor
    det(I-lambda^s M)=1-lambda^s-lambda^(2s)=D_g(s).
The factorization (1-phi lambda^s)(1+lambda lambda^s) makes the two spectral sectors explicit. These are two exact readouts of one matrix. They do not assert an arbitrary golden physical carrier.

Let D=diag(lambda,1). The Perron normalization P=lambda D^-1 M D is the row-stochastic matrix
    P=[[0,1],[lambda²,lambda]],
whose stationary law is pi_0=lambda²/(1+lambda²), pi_1=1/(1+lambda²). The first return from state 1 is after one step with probability lambda (self-loop), or two with probability lambda² (visit state 0 then return). Thus the golden partition is the exact return-time law of this Markov chain, with time lengths ell and 2ell. Also P^j=1*pi+(-lambda²)^j(I-1*pi), where 1*pi denotes the stationary row projection. The eigenvalue ratio that contracts the projective map is precisely the nontrivial Markov mode. Its residual-life logarithmic mean is
    B_g = ell (lambda+4 lambda²)/[2(lambda+2 lambda²)]
        = ell(1/2+pi_0).
This is the true golden determinant boundary, not lambda.

The original Oily auxiliary rank-two branching law is g(q)=(2-q)^-2 from the limiting BBP Gamma–Poisson transform. Its least fixed point is q*=lambda² (the other [0,1] fixed point is 1). The original scalar is
    Omega_Oily=psi(2)-q*=(1-gamma)-lambda²=lambda-gamma.
In our shared matrix P, q*=P_10 and lambda=P_11 are the numerical return weights; the original Gamma–Poisson branching and projective/Markov process remain distinct. The equality of scalars is now embedded in a common finite algebra, not an identification of branching processes.

The three boundary defects, approximately,
    Omega_2=log(2)/2-gamma=-0.23064207462156,
    Omega_g=B_g-gamma=-0.20360607508293,
    Omega_Oily=lambda-gamma=+0.04081832384836.
Their differences are not arbitrary arithmetic errors. Golden B_g uses stationary residual *time*, Oily lambda uses the projective fixed point (equivalently the original auxiliary survival weight). Since ell=log(1+lambda)<lambda and 1/2+pi_0<1, B_g<lambda strictly. A deterministic extra log delay delta=lambda-B_g>0 would align the first jets by multiplying by exp(-delta x). Such a chosen delay is a lawful positive convolution, but it does not follow from the original prime tape or uniquely identify Oily, and it leaves every higher cumulant of the delayed variable unchanged. In particular the new exact matrix connection is stronger than equating golden constants, and does not erase their different readout rules.

## RR-05 — geometric activation counter-wavefront and the Oily/Euler boundary (PROVED LOCAL)

For Re s>1 put P_prime(s)=-zeta'/zeta(s)=sum_(n>=2) Lambda(n)n^-s, the original tape of AA. Define the branch renewal log response
    P_w(s)=D_w'(s)/D_w(s)
          =-rho_w'(s)/(1-rho_w(s)).
On this half-plane expand -log(1-rho)=sum_(j>=1) rho^j/j and differentiate absolutely. If L_omega=-log w_omega then
    P_w(s)=sum_(omega nonempty) (L_omega/|omega|) exp(-s L_omega).
The positive comparison measure on log addresses is locally finite (minimum L_i>0). This is not the actual prime tape. For binary equal b branches it equals sum_(k>=1) log(b) b^k exp(-s k log b). For golden branches, the determinant and trace expansion give
    P_g(s)=ell sum_(k>=1) Tr(M^k) exp(-s k ell)
          =ell sum_(k>=1) Lucas_k exp(-s k ell),
where Lucas_k=phi^k+(-lambda)^k are positive integers. Thus the golden reference consists of actual closed-walk counts of M at logarithmic positions k log phi. The corresponding positive real addresses phi^k are generally not integers. They are an explicitly marked geometric comparison, not replacements for prime addresses. In particular D_g(s) has zeros on Re s=1 or Re s=-1; no artificial zero lies in 0<Re s<1. Similarly the equal-b factor has zeros only on Re s=1. Neither filter conceals a hypothetical nontrivial zero in the open critical strip.

The exact arithmetic-reference difference is
    P_prime(s)-P_w(s)=-E_w'(s)/E_w(s).
Near s=1, P_prime(s)=1/(s-1)-gamma+O(s-1) and P_w(s)=1/(s-1)-B_w+O(s-1). Thus the common pole cancels and the difference tends to B_w-gamma. This is an original-prime activation versus a recursive geometric activation, producing precisely the square/rectangle logarithmic finite part; the Oily fixed-point boundary uses the extra projective rule in RR-04. The recurrence geometry does not generate the primality sequence. The ratio C_w(x)/C_v(x)=R_w(x)/R_v(x) wherever defined cancels the entire common zeta source; by meromorphic continuation the equality persists. Hence agreement of *only* that relative geometry is a source-blind test. An absolute readout or authenticated prime information is essential.

## RR-06 — exact leading wavefront matching but almost disjoint support (PROVED LOCAL)

Keep ZR/AA's a=3/2, A=a²=9/4, z(v)=a sqrt(1-v), s(v)=1/2+z(v), principal root near v=0. Define B_n^w(tau)=[v^n] P_w(s(v)-tau)/(2z(v)), and B_n^prime analogously. The AA-05 reverse-Bessel coefficients c_n(x)>0 give for the branch law
    B_n^w(tau)=(1/(2a)) sum_(omega nonempty)
       (L_omega/|omega|) exp(-(2-tau)L_omega)c_n(a L_omega).
This is a genuinely positive reference activation law on marked words, or their pushforward to log addresses. Normalize at tau=0 to obtain a random log address L_n^w. The analogous original prime law L_n^prime of AA-06 is retained. No independence of selected prime trajectories is assumed.

The following common asymptotic is unconditional: for each fixed branch profile there are r>8/9, r<1 and delta>0 such that for complex |tau|<=delta,
    B_n^w(tau) = 1/[A v_tau^(n+1)] + O(r^-n),
    B_n^prime(tau) = 1/[A v_tau^(n+1)] + O(r^-n),
    v_tau=1-(1/2+tau)^2/A.
Proof: on |v|<=8/9 we have Re sqrt(1-v)>=sqrt(1-|v|), with equality at v=8/9 for the minimum. Therefore Re s>1 except at this real boundary point, where s=1. The Euler product is zero-free in Re s>1; rho_w has modulus <1 there, so D_w is nonzero. At s=1 both logarithmic responses have the same simple pole with residue one. Write b=1/2+tau. The elementary pole split
    1/[2z(z-b)]=1/[A(1-v)-b²]-1/[2z(z+b)]
removes their common simple pole. The residuals are jointly holomorphic on a neighborhood of the closed v-disk and tau=0; by compactness enlarge to r>8/9 and a small closed tau-disk with |v_tau|<r. Cauchy's coefficient bounds give the formula. This proof imports no RH, zero coordinates or prime-number error estimate, and supplies existence, not an optimized explicit radius.

The difference of the two normalized moment-generating functions is exponentially small uniformly in a sufficiently small complex tau-disk. Indeed B_n(0) equals its pole prediction times 1+O((v_0/r)^n); on a smaller tau-disk bound |v_0/v_tau| by a constant smaller than (r/v_0)^(1/2). Divide the two expansions; the common principal terms cancel and the residual is O(c^n) for some c<1. By Cauchy, ALL fixed-order log moments agree up to exponentially small error. The same is true of each fixed-order cumulant after paying its polynomial dependence on the moments (which grow at most polynomially by the same expansions). Both laws therefore have mean (n+1)/2+O(c_1^n), variance 5(n+1)/4+O(c_1^n), the AA-06 Gaussian moving-front limit and exponential concentration for fixed fractional deviations. This is a precise shared continuum wavefront: it is forced by the common pole, not the detailed prime locations.

Nevertheless the golden law's log support is {k log phi:k>=1}. Every phi^k is irrational (phi^k=F_k phi+F_(k-1), F_k>0), while actual prime-power addresses are integers. Their log-support measures are mutually singular, so total variation distance is exactly 1 at every n. In the binary b=2 comparison the support is powers of 2, and the original prime law's weight at powers of 2 is exponentially small in n. The fixed-prime contribution log 2/(2^s-1) is holomorphic for Re s>0, so its transformed coefficients are O(r'^-n) for any fixed r'<1; choose r'>8/9. Thus the total variation distance between the two laws is at least 1-O(c_2^n). In both examples exact asymptotic log-moment agreement and an identical leading activation front do NOT authenticate the actual prime tape. The signed residual, retaining literal source labels, is the missing discrimination.

## RR-07 — an exact source-preserving factorization of the full xi response (PROVED LOCAL)

RR-01/02 gives zeta(s)=[s/(s-1)] C_w(s-1)/R_w(s-1) on the convergent Euler domain and by meromorphic continuation on Re s>0. In particular the *completed* xi is
    xi(s)=(s²/2) pi^(-s/2) Gamma(s/2) C_w(s-1)/R_w(s-1).
There is no dropped pole or conductor; the original pole cancellation has moved into the carry/renewal ratio. For real s>0 C_w(s-1) and R_w(s-1) are positive. Tilt the respective probability laws Y and U by exp(-(s-1) times the variable), with their true normalizers. Then
    xi'(s)/xi(s)=2/s-(log pi)/2+psi(s/2)/2
                   -E_s[Y]+E_s[U].
For all derivative orders j>=1 the completed log derivatives are obtained exactly as
    partial_s^j log xi(s)
      =2(-1)^(j-1)(j-1)!/s^j + 2^-j psi^(j-1)(s/2)
        +(-1)^j(kappa_j(Y_s)-kappa_j(U_s)) - 1_(j=1) log(pi)/2.
Cumulants are in their usual moment-generating convention. This follows by ordinary differentiation of the positive normalized Laplace transforms and is valid at the real s=2 anchor. It gives an explicit new source representation of the completed probability sheets of ZR, including all higher differential corrections, not a bound on their sign. In terms of the original wavefront, P_prime-P_w is the remaining source interaction; one may replace the continuum pole term by the exact recursive counter-wavefront and keep this signed residual.

In particular H(v) of ZR is xi'(s(v))/(2z(v) xi(s(v))). Its all-order Hausdorff sign criterion is unchanged. The individual carry and renewal laws are positive, but a difference of log cumulants of positive laws is not automatically a Hausdorff moment sequence. Treating the positive numerator as proof of positive-real completed response would be circular. There is a precise countermodel below, even with reflected analytic symmetry and a positive Dirichlet tape.

## RR-08 — rigorous binary-carry evaluation extends the completed probability scoreboard (PROVED finite certificates)

A new exact source-only evaluator uses the binary Fermi kernel rather than ZR-06's Euler–Maclaurin source derivative. For Re s>0 the Mellin representation Gamma(s) eta(s)=int_0^infty t^(s-1)/(exp t+1)dt follows from RR-03 and the binary D_w. Expand the kernel by a finite geometric series in (1-exp(-t))/2:
    eta(s)=sum_(j=0..J-1) 2^(-j-1) sum_(k=0..j) (-1)^k binom(j,k)(k+1)^(-s) + R_J(s).
The exact remaining integrand is 2^-J (1-exp(-t))^J/(exp t+1), bounded above by 2^-J exp(-t). Hence
    |R_J(s)| <= 2^-J Gamma(Re s)/|Gamma(s)|.
On the circles |s-s0|=1/4 for integer s0>=1, put sigma=Re s>=3/4 and t=Im s, |t|<=1/4. DLMF 5.8.3 or the Euler Gamma limit yields
    log[Gamma(sigma)/|Gamma(sigma+it)|]
       <= (t²/2) sum_(n>=0)(sigma+n)^-2
       <= (t²/2)(sigma^-2+sigma^-1)<=7/72<log2.
The first inequality is log(1+u)<=u. Thus the Taylor coefficient error of order k at s0 is bounded by 2^(1-J) 4^k by Cauchy. This is rigorous for all indicated orders and entails no zeta zero input.

The executed carry_eta_intervals.mjs uses J=400, outward BigInt fixed-grid intervals at 10^-125, exact combined integer binomial weights, 160-term atanh logarithm with geometric remainder and alternating Machin arctangent intervals for pi. Gamma's constant is derived FROM THE BINARY SOURCE rather than supplied numerically: at s=1, eta(1)=log2 and eta'(1)=gamma log2-(log2)^2/2, so gamma=eta'(1)/log2+log2/2. At s=2 compute the Taylor coefficients of eta through order13, convert to the exact completed log derivative
    xi'/xi(s)=1/s+1/(s-1)-(log pi)/2+psi(s/2)/2
                        +eta'(s)/eta(s)-D_2'(s)/D_2(s),
    D_2(s)=1-2^(1-s).
For the digamma coefficients at s=2+x use psi(1+x/2)/2=-gamma/2+sum_(j>=1)(-1)^(j+1) zeta(j+1)x^j/2^(j+1); evaluate each required zeta(j+1) by eta(j+1)/D_2(j+1). Both rational pole terms and the real Gamma/log pi term retained. All series arithmetic is finite formal Taylor arithmetic with outward interval coefficients. Substitute the binomial series x=(3/2)(sqrt(1-v)-1) and multiply by (1-v)^-1/2/3 to recover H(v). A second formal route integrates the completed log derivative in x and differentiates after substitution, with intervals overlapping. These routes share the computed source jets, and are not independent data. The unused final order in the derivative is not certified. The Euler expansion and digamma series justify every coefficient used; no evaluated Euler product outside its half-plane and no zero-position list.

Results: all 91 inequalities sum_(j=0..k)(-1)^j binom(k,j)h_(n+j)>0 for n+k<=12 certified strictly by outward interval comparison. All 13 shifted/unshifted Hankel squares [h_(i+j+shift)] using these orders (including size-one cases, largest dimension7) have strictly positive interval LDL pivots; the last pivot of dimension7 is about 8.12255e-36. h_12 is about 1.80097423843057e-26. Exact scaled integer endpoints in carry_eta_receipt.json. The first seven new intervals overlap the earlier rigorous ZR-06 intervals (exact cross multiplication of scales), so this is a second computational route with a different source acceleration and tail proof. The new local Python script independently evaluates the completed log xi germ at 80 decimal digits and reports all thirteen moments; the rounded diagnostic decimals agree with the rigorous intervals within two units of their last displayed digit. That numerical route is NOT a second rigorous interval certificate. This is stronger finite source evidence, not the missing all-depth theorem.

## RR-09 — a matched-geometry, matched-artificial-conductor positive non-Euler counterexample (PROVED LOCAL)

To isolate the global inference, use the explicit artificial Dirichlet polynomial A_b(s)=1+b*6^-s+6*36^-s for b=2 or 6, with Z_b(s)=c_b zeta(s) A_b(s), c_b=6/(7+b). The uncompleted pole residues at 1 are equal to one, by exact evaluation. The normalized-to-first-coefficient Dirichlet coefficients are 1+b*1_(6|n)+6*1_(36|n), all positive; at n=6 they are 1+b while at n=2 and 3 they are one. Thus these are genuinely nonmultiplicative positive Dirichlet tapes, not the original Euler product. The added log-derivative coefficient at the counterfeit composite birth 6 is b log6, as follows from the first Taylor coefficient of x A_b'(x)/A_b(x) with x=6^-s. This explicitly breaks the true prime-power tape.

For any branch profile w, the renormalized Mellin numerator of Z_b is still positive:
    D_w(s) Z_b(s)/s =
       c_b int_1^infty [K_w(t)+b K_w(t/6)+6 K_w(t/36)] t^(-s-1)dt.
Use t=m u substitution and K=0 below1. The same branch recursion and positive Gamma smoothing survive; the normalized value at s=1 is still H_w. The completed artificial pair
    Xi_b(s)=c_b 6^(s-1/2) A_b(s) xi(s)
has the same real Gamma factor and the same artificial conductor 36 in both cases (distinct from conductor one of actual zeta). It satisfies Xi_b(1-s)=Xi_b(s) exactly: for x=6^-s, reflection sends x to 1/(6x), and polynomial A_b(1/(6x))=A_b(x)/(6x²). It is entire, as a finite exponential polynomial times xi. This comparison keeps analytic reflection and positivity of the geometric numerator, rather than just assigning a fake spectrum.

For b=2 the two roots of 1+2x+6x² are complex conjugates with modulus 1/sqrt6; all zeros added by that factor are on Re s=1/2. No assertion about the remaining genuine xi zeros is necessary. For b=6 the polynomial is positive at x=-1/6, negative at -1/3, and positive at -1. Hence a real negative root has |x| between 1/6 and 1/3, giving infinitely many added zeros with 1/2<Re s<1; the reflection supplies the counterparts. The positive geometric numerator has survived, but the added right-half-plane poles of the completed logarithmic derivative obstruct passive realization. The all-depth Hausdorff criterion cannot hold for the resulting entire even function in squared centered coordinates, since the added zeros have genuinely complex squared values and hence nonreal poles of the transformed response (same necessity obstruction as ZR-04). No multiplication cancels an entire zero.

This is a paired, matched-artificial-conductor non-Euler control with exact common pole residue and Gamma type. It does NOT have conductor one or the original Euler product, and is not an actual matched Davenport–Heilbronn or Hecke L-function. The required comparison with such an authentic matched-conductor L-function remains unperformed; no assertion about its sign. The original true prime tape is never replaced in the actual source evaluator. A second simpler auxiliary polynomial at base9 was checked in recursive_rectangle_probe.mjs (it modifies a local Euler factor rather than being genuinely nonmultiplicative); do not confuse the two controls. The explicit b=6 artificial construction proves that recursive geometric positivity, positive Dirichlet coefficients, common pole normalization and a functional-equation reflection of this type do not by themselves entail spectral passivity. It does not refute RH.

## RR-10 — receipts, verdict and next discriminator

Actual execution this turn:
* recursive_rectangle_probe.mjs, exact BigInt rational and quadratic field Q(lambda): 66 rational two-branch partitions, 8250 floor-carry checks, 1650 full recursive floor counts; 771 golden grouped counts with 7689 active layers; 65 Lucas trace checks, 64 projective cross-ratio checks, 40 exact golden Markov powers, 200 reciprocal and 200 carry checks of auxiliary base9 polynomial.
* gamma_carry_jet_probe.mjs, exact formal rational series: 2178 Laurent coefficients across 66 branch profiles, 1056 normalized negative-zeta jets, 32 Bernoulli recurrence comparisons and 32 binary Fermi identity checks. This checks the classical generating function identities, not nontrivial zero information.
* rectangle_non_euler_controls.mjs: 720 exact reciprocal identities, 2160 positive carry comparisons on the artificial common-conductor pair, two equal pole-residue checks, two nonmultiplicativity checks and two fake-composite first-log checks. The actual off-axis existence follows from the analytic polynomial root brackets, not a finite spectral sample.
* carry_eta_intervals.mjs: the rigorous 91 inequalities and 13 Hankel matrices of RR-08, with all earlier seven intervals overlapping exactly. All source checks passed.
* rectangle_independent.py executed locally, Git blob d392ca378fb46b9952a022e1a32806563bea69c3 matched remote committed readback. Exact Fraction integrals of the floor carry on 424 finite cells from three rational profiles at cutoff128, rigorous integral-tail formula; comparisons with mpmath pi²/6 are numerical diagnostics only. Independent 80-digit completed log xi computation through order13, with thirteen reflected moment decimals agreeing to reported rounding. All output assertions passed. Compact actual results in rectangle_independent_receipt.json. Both computational routes authored by the same model, not independent human peer review. No nontrivial zero coordinates used. Analytic deductions above, not extrapolation from finite tests, support the unbounded quantifiers.

Disclosed within scope: RR-01/02 actual finite carry recursion and repeated positive Mellin convolution; RR-03 exact Gamma(2) coupling, all common negative-odd zeta jets and binary reciprocal square-root geometric mean; RR-04 shared golden projective/spectral/Markov matrix with distinct readouts; RR-05 actual-vs-geometric renewal difference and exact finite part; RR-06 unconditional matching moving wavefronts and fixed-order log moments despite near/complete support separation; RR-07 exact completed source factorization and cumulant hierarchy; RR-08 improved finite source interval certificates; RR-09 exact hostile countermodel. Refuted: all positive renormalizations imply completed passivity; a common neutral origin or matched geometric wavefront determines prime locations; golden logarithmic normalization equals Oily simply because both use phi; arbitrary iteration x zeta(1+x) R^d gives a probability Laplace transform without its necessary factor. Open: sign of every completed probability sheet from original source, actual matched-conductor non-Euler comparison and physical source realization.

Next proof instrument: apply the signed binomial sheet functional of ZR directly to the difference of two positive tilted log cumulant sequences in RR-07 and the original archimedean terms. Use actual source activation labels and an authenticated remainder estimate; the geometric comparator cancels the common leading wavefront but its near-total variation mismatch forbids treating it as the prime law. Compare uniform equal-branch, golden first-return, and independent true prime readouts with fixed normalization. Increase rigorous eta carry order adaptively; finite verification never pays the all-depth sign. A future derivation has to explain the residual, not impose positive passivity as an assumption. Full repository checkout, required provenance/root unit/observer/ordinal/Lean suites not run here; hosted CI checked separately. No main, archive, core, canonical ledger, other live branches, merges, tags or releases.
