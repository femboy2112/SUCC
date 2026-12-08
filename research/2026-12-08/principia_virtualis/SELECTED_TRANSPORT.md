# Selected transport: a sharp remote boundary and the literal prime-primary word

Use the inherited #758 and CS-03 rational moment tape P_k,Y_k=16^k P_k,I_k=Y_(k+1)-16Y_k,X_k=15Y_k+I_k=Y_(k+1)-Y_k. Let x_k=16X_k mod1, mu_B=law_(B<=k<2B)(x_k), nu_(B,j)=law(x_k+c I_(k+j)) for c=10 (any fixed nonzero integer in VT-01/02), and J_B(j)=J(mu_B-nu_(B,j)). E(mu)=J(mu-Haar). Inherited drift:
    I_k=F(k)+O(k^-1),
    F(x)=A x^(3/4)+b0+f x^(-1/4)+g x^(-1/2), A>0, D0=3A/4>0.
The other needed premises are X_(k+1)=16X_k+I_(k+1)-I_k exactly, and x_k tracking 15*16^(k+1)*alpha, alpha=pi/16, within O(B^-1/4) in circle distance; #758 DIAGONAL_DRIFT and #764 CS-03. Normality of alpha in base16 iff mu_B->Haar on every integer shell, by inherited radix-invariance/factor argument. In particular no ordinary tripling invariance, independent primes or random numerator is assumed.

## VT-01 — One matching delay suffices, uniformly through C B^4

Fix any C>0. The following are equivalent:
    pi is base16 normal;
    min_(0<=j<=floor(C B^4)) J_B(j) -> 0;
    there exist integers 0<=j_B<=C B^4 with J_B(j_B)->0.
Moreover under normality, sup_(j>=0) J_B(j)->0. The single-match implication holds along arbitrary subsequences of shells in the sense that E(mu_B)->0 along that subsequence. Thus a witnessing subsequence with E>=a>0 has all delays <=C B^4 bounded away from agreement. This strictly improves the required shape of the matching gate CS-06: no need to prove many matches to obtain one sufficiently good, bounded-horizon match. It is an equivalence, not a constructed matching sequence.

Proof. For ANY nonnegative j_B, every weak joint shell limit of (x_k,I_(k+j_B) mod1) is invariant under (x,i)->(16x,i). This follows by the authentic recurrence, the uniform O(B^-1/4) bound on consecutive differences of the shifted innovations (F derivative and remainder), uniform continuity and the two endpoint losses. Thus conditional laws of x given i are radix invariant a.e. If mu_B->Haar, the joint limits have product law by VF-07, independently of the second marginal. Hence every shifted law tends to Haar along every subsequence and choice of j_B; the claimed uniform supremum follows by choosing an almost-maximizing j_B if needed.

For the reverse, if j_B<=C B^4, pass to a subsequence with j_B/B^4->lambda in [0,C]. If lambda=0, put N'=B+j_B. The first derivative estimate (monotone phase increment of fixed nonzero harmonic, of size comparable to N'^-1/4, tending to zero) bounds its exponential sum over the B clocks by O_h(N'^(1/4)), plus O_h(B/N') from the drift remainder. Dividing by B gives o(1). The second marginal is Haar. If lambda>0, pass to a further subsequence with {I_(B+j_B)}->theta. Uniformly for t=(k-B)/B in [0,1],
    I_(k+j_B)-I_(B+j_B) = D0 lambda^(-1/4) t + o(1).
This follows by integrating F' over a length <=B interval at N'~lambda B^4; its variation and the O(N'^-1) remainder vanish. The second marginal is the pushforward of uniform t under this affine map mod1, with density bounded by 1+lambda^(1/4)/D0. Thus every joint limit in the stated horizon has absolutely continuous second marginal with density bounded by K_C=1+C^(1/4)/D0.

Write g_h(i)=E[e(hX)|i] for a joint limit. Then g_(16^r h)=g_h by conditional stationarity. If the two scalar laws agree, for h!=0 their common coefficient equals
    hat mu(h)=hat mu(16^r h)=int g_h(i) e(c16^r h i) f_i(i) di.
Riemann-Lebesgue (g_h bounded, f_i a density) makes this zero as r grows. Fourier uniqueness gives Haar. J=0 iff equality by Green positivity/continuity. Every witnessing subsequence can be tested this way, proving the claims.

There is also a quantitative uniform limiting modulus: Bessel on distinct frequencies c16^r h gives sum_r |hat nu(16^r h)|^2<=int |g_h f_i|^2<=K_C. Sum Green weights and average over r, using ||A_16^r||=16^r and the triangle inequality with stationary mu, to obtain for any integer R>=1
    sqrt(E(mu)) <=16^(R-1) sqrt(J(mu-nu))+sqrt(K_C/(6R)).
By compactness, the same inequality for mu_B and ANY j<=C B^4 holds with a uniform o_(C,R)(1) additive term (otherwise take a violating convergent subsequence). This is a quantitative one-delay gate, not a new claim of generic mixing. As a consequence the parent M_B condition and existence of a single delay in the much larger controlled horizon have exactly the same selected obligation.

## VT-02 — Sharpness and actual remote transport to a rational ramp

Beyond the B^4 boundary, a match can be manufactured for EVERY input cloud. For each B choose N' arbitrarily far beyond B^4 (e.g. >=B^5) where cI_(N') is within O(N'^-1/4) of an integer: F is eventually strictly increasing to infinity, with step O(N'^-1/4), and the remainder is small, so take a crossing (if c<0 reverse sign). On the B-clock window the oscillation is O(B N'^-1/4). Thus with j_B=N'-B, all translations vanish uniformly modulo one and J_B(j_B)->0 regardless of the ordinary source. A locked ordinary input is a concrete nonnormal comparison; only the I tape is genuine in that control. This is why the growth cap cannot be dropped.

At the exact boundary choose c=10 and lambda=(cD0)^4. Take n0 within O(1) of lambda B^4+B. Across the next 3B integers, cI_n increases eventually, its derivative increment is B^-1(1+O(B^-3)) using F and remainder, and the range exceeds 2 for late B. Choose n*=the first integer at or after n0 at which cI crosses the next integer (or n0 itself if already integral). Then cI_(n*) differs from an integer by O(1/B), and with j_B=n*-B,
    sup_(B<=k<2B) ||c I_(k+j_B) - (k-B)/B||_T = O(1/B).
The derivative statement is a finite difference of F with O(B^-4) absolute remainder in I; the relative error in the increment is O(B^-3). The leading constant lambda is fixed by the literal four-lane drift. Existence can use computable approximations to the constants or exact rational crossing at the large index; one need not actually compute the remote registers to evaluate the resulting ramp. Consequently J_B(j_B) differs by O(1/B) from the signed Green distance between law(x_k) and law(x_k+(k-B)/B). Use the 1-Lipschitz periodic Bernoulli kernel, or the atomic distance, to transport. This is an explicit source-authenticated change of instrument, not agreement of the two laws.

At subcritical *local* delays j=o(B^1/4), the difference I_(k+j)-I_k vanishes uniformly, as in CS-03; the B^4 statement concerns how far the starting innovation window itself has been moved. Do not conflate these two scales.

## VT-03 — Exact terminal word, one rational gate without the remote tape

Use the original unwrapped rational BBP recurrence (Main XXVII):
    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16U_(n-1)+r(n),
    U_n+T_n=16^n alpha, 0<T_n<=O(n^-2).
Set N=2B+1, S=16^B, C_N=floor(15U_N), w_B=[C_N]_S.
For any word w in [0,S), define p_i(w)={16^i w/S} for 0<=i<B. These read all B hexadecimal digits chronologically. Define
    R_B(w)= J(law_i(p_i(w))-law_i(p_i(w)+i/B)).
It is exactly rational by B_2; it can be computed by sorting the two clouds and integrating their cumulative signed field, O(B log B) comparisons/arithmetic operations (not bit complexity). In particular
    pi normal in base16 iff R_B(w_B)->0.
For the completed cloud at k=B+i, 15*16^(k+1)*alpha equals 16^(i-B)(15U_N+15T_N). The average circular distance to p_i(w_B) is <=(1+15T_N)/(15B), by summing the geometric series; the integer quotient C_N's higher words vanish. The actual moment x_k tracks the completed cloud with uniform O(B^-1/4) error. A shift by i/B preserves this coupling distance. For empirical pairs with mean angular displacement delta_mu,delta_nu, the signed Green energies differ by <=4(delta_mu+delta_nu), by expanding the four pair terms and the 1-Lipschitz kernel. Hence R_B(w_B)=J_B(j_B)+O(B^-1/4+1/B), for the VT-02 selected delay. VT-01 gives equivalence. This is a new single exact rational gate using only the literal terminal raw recurrence and an affine integer clock, no estimate of pi or enormous remote moments.

## VT-04 — Finite DFT inverse certificate and transfer to the count

Let E_w=E(law p_i(w)), J_w=R_B(w). Choose integer R,H0>=1 with R<=B and 16^(R-1) H0<B. Define A(h,m)=mean_i e(h p_i + m i/B). For each fixed h, the B clock Fourier functions are exactly orthonormal on the finite uniform shell. The frequencies m_r=16^r h (0<=r<R) are distinct mod B whenever 1<=|h|<=H0. By Parseval, sum_r |A(h,m_r)|^2<=1. The p_i follow exact radix shift (extend beyond the terminal word by zero), so shifting the clock by r costs <=2r/B in an average of bounded unit phases. The shifted/ramp average at frequency m_r differs from e(-m_r r/B) A(h,m_r) by <=2r/B. If sigma is the signed ramp measure,
    |hat mu_w(h)| <= |hat sigma(16^r h)|+|A(h,16^r h)|+4r/B.
Average over r in the Green weighted l2 norm for |h|<=H0; Cauchy-Schwarz and the exact DFT budget give
    sqrt(E_w) <= 16^(R-1) sqrt(J_w) + 1/sqrt(6R)
                 + 4(R-1)/(B sqrt(6)) + 1/(pi sqrt(H0)).
The last term is the uniform Green tail. All arithmetic except universal weights is on the finite word; choose R,H0 to grow only within the stated paid budget. This gives a direct finite inverse bound; no generic mixing needed. The converse asymptotic implication is VT-01 or the stationary mixture argument with the ramp clock t.

For the original selected M_B(eps) on L<=B delays, the parent CS-05 supplies sum E(nu_(B,j))<=C_c B^(1/4). The triangle inequality now gives the finite conditional counting bound
    M_B(eps) >= L - C_c B^(1/4)/(sqrt(eps)-sqrt(E(mu_B)))^2
whenever sqrt(E(mu_B))<sqrt(eps). To bound E(mu_B) from any word surrogate, add to the preceding square-root bound sqrt(2 delta), where delta is its average angular transport cost to x_k (J<=2 delta by Jensen and the two-atom norm). VT-03/05 give delta->0 for the actual primary word. A bound R_B(v_B)->0 therefore forces almost all delays in any longer-than-B^1/4 bank to match at fixed tolerance. Conversely, CS-06 already gives the many-delay gate. The unknown inequality is now explicitly on the selected word, not on a marginal of the innovation.

## VT-05 — Remove the global CRT lift winding at vanishing cost

This is the new source-primary transport. Write the actual reduced rational 15 r(n)=u_n/d_n with d_n odd, and form the odd common denominator L_N=lcm_(n<=N) d_n. (Not the reduced denominator.) The formal integer
    M_N=sum_(n=1)^N 16^(N-n) u_n L_N/d_n
satisfies R_N:=15 U_N=M_N/L_N exactly, with literal zero seed. Do not construct M_N unwrapped. For each p^e||L_N compute the actual local numerator
    m_p=[sum_(n: p|d_n) 16^(N-n) u_n (L_N/d_n)]_(p^e).
Terms with v_p(d_n)<=e-s vanish modulo p^s; for s<=e only O(N/p^(e-s+1)+1) clocks can contribute (each of the original four arithmetic-progressing addresses must be divisible by that prime power; 8 is invertible mod odd p). Reduction and the weight 15 can only remove denominators. This is a sparse exact source readout, not a generic primary ensemble. Define
    c_p=[ m_p (L_N/p^e)^(-1) ]_(p^e).
Ordinary CRT says the actual fractional part of R_N is the fractional part of sum_p c_p/p^e. Let ell=floor(sum_p c_p/p^e), so 0<=ell<omega(L_N). In the binary place the old injections vanish at S=16^B, so
    b_N=[sum_(n=N-B+1)^N 16^(N-n) u_n d_n^(-1)]_S.
All inverses here exist modulo the indicated modulus. Define the SOURCE-SELECTED additive word
    v_B=[ b_N - sum_(p^e||L_N) c_p (p^e)^(-1) ]_S.
Since the integer R_N-{R_N} is C_N, reducing the preceding rational equality modulo S gives
    w_B=[v_B+ell]_S.
The CRT lift winding is a small integer, not the full (exponentially large) chronological integer winding. For each j=1..B, the circle distance between suffix readings of the two words is <=min(1/2,ell/16^j). Its average is O((1+log(1+ell))/B)=O(log B/B), since all prime addresses are <=8N. Therefore
    |R_B(v_B)-R_B(w_B)|=O(log B/B), |E_v-E_w|=O(log B/B).
In particular the exact target
    R_B(v_B) -> 0
is equivalent to normality and sufficient for the original selected count via VT-04. It requires no reduction of L_N, no CRT reconstruction of the least residue, no enormous unwrapped numerator, and no evaluation of the CRT lift floor. The actual local numerators and recent suffix are fully retained; the proof eliminates one real CRT seam, not the unknown occupation of the modular sum. The phase of each suffix of v_B factors exactly into the recent binary forcing character times the product of all selected c_p characters (reduce each inverse modulo 16^j). This is the concrete next target for prime-based cancellation; do not treat these factors as independent.

For a separate exact reconstruction, g=gcd(M_N,L_N) is known from m_p: v_p(g)=min(e,v_p(m_p)) with zero interpreted as at least e. Then q=L_N/g is the reduced odd denominator and a=M_N/g. Recover a mod S via M_N mod S times g^-1 mod S; for p^e||L_N and v=v_p(g)<e, recover a mod p^(e-v) by (m_p/p^v)*(g/p^v)^-1, with integral division exact. CRT across those primary residues gives r=a mod q in [0,q). Hence w_B=[(a mod S-r) q^-1]_S. The probe compares this separate direct CRT reconstruction to the no-floor word and the direct unwrapped recurrence. The little-o cost of omitting ell is paid independently of any digit Hamming estimate.

Another useful deterministic stability: if two B-digit words differ at d positions, the average distance of suffix readings is <=d/B, by summing 15*16^(i-j) over each changed least-significant index i and all j>i. Therefore |R_B(w)-R_B(w')|<=8d/B. A source-faithful construction approximating v_B in o(B) digits by a family with proved ramp-energy decay would suffice, but the construction is unpaid.

## VT-06 — The compatible primary field has an exact alias capacity

This controls what may be inferred if some primary coordinates are virtual/unobserved. Use reduced R_N=a/q, q odd>1, a=q C_N+r, 0<=r<q, gcd(r,q)=1. Retain the actual binary numerator residue aS=[a]_S, an odd divisor d|q, and rD=[r]_d, plus the high word floor(C_N/S). These are source-labelled observations, not the entire source. For a proposed carry word w, a compatible residual r' must satisfy
    r' equiv rD mod d, r' equiv aS-qw mod S, gcd(r',q)=1, 0<=r'<q.
Conversely every such r' gives an integer a'=q(S floor(C_N/S)+w)+r' preserving exactly those binary and primary labels and the high word, on the same reduced denominator. It need not follow the authentic forcing and is used only as a finite rival. Its real R_N change is less than S+1, hence the corresponding terminal seed value 16^-N R_N/15 changes by O(16^-B).

Without the unit restriction the r' form a length q/d progression in the unknown lift; the word map has unit step -d q^-1 mod S, and exactly min(S,q/d) distinct words. With units, let t=#{p|q:p not dividing d}, rho=product over these p of (1-1/p). Inclusion-exclusion on the CRT progression of step dS gives for each word w
    # r' = (q/(dS)) rho + O(2^t), absolute error <=2^t.
If q/d<=S the word map is injective even with units. The elementary factor bound 2^t/rho=q^o(1) holds uniformly: each sufficiently large prime has 2/(1-1/p)<=p^epsilon for any fixed epsilon>0, and finitely many small primes cost a constant. The inherited raw denominator saturation (Main proof spine, CC-03/04) yields log q~6N~12B, unchanged by the factor 15. Thus if log(q/d)>=B log16+delta B for some fixed delta>0, EVERY B-digit word is compatible for large B. In particular, before exclusion of a zero-word rival can follow from just these observations, one must retain log d at least (12-log16-o(1))B along the certifying shells. This is a capacity bound for this declared instrument, not a universal algorithmic lower bound or a restriction on proofs using the full actual recurrence.

Zero word has E=1/6 and ramp J=(1-1/B^2)/6 by exact Fourier projection of the B-grid. There also exist words with ramp J=O(log B/B): for existence ONLY use independent uniform base16 digits of a length-B word. Truncate each suffix to m=ceil(log_16 B) digits; disjoint m-digit blocks are independent uniform grids, their expected periodic Bernoulli pair value even after a deterministic ramp shift is bounded in absolute value by 16^-2m/6 by Bernoulli multiplication (or Fourier). Overlapping/short-terminal pairs cost O(m/B) in bounded kernel and truncation costs O(16^-m). This bounds expected E of each law; J<=2(E_mu+E_nu) gives an existing small-energy word. In the every-word regime both extremes share the exact same retained labels. Finite explicit zero and de Bruijn rivals in probe.py preserve the very same retained d, binary numerator residue, denominator and high word. Never substitute these for the selected word. Existence/sparsity of typical words cannot prove their selection.

## Verdict and validation scope

VT-01/02 are paper deductions from the already-authenticated drift/recurrence; VT-03/04 exact transport, Fourier algebra and inherited sieve transfer. VT-05 genuine selected prime-primary readout and paid CRT lift-floor elimination. VT-06 exact compatibility cardinality and inherited denominator asymptotic. All scopes deliberately distinguish observational zero, admissibility, and actual occupancy. Remaining source estimate R_B(v_B)->0 and thus selected M_B(eps)=omega(B^1/4) are OPEN. No new all-shell bound on the actual digit distribution. The proof's selected gate may be attacked using the full literal primary tape; the finite rivals falsify only inferences from the declared partial data.

Probe calibration: 23,744 finite alias-count checks; 19 rational coherent compression cases; 30 direct pair-energy comparisons plus 8 delayed pair comparisons on B=8; 7 exact terminal primary/direct recurrence and no-floor checks through B=512; 8 Newton vs Wronskian moment orders; all 248 delay comparisons on B=8,16,32,64,128 (each J enclosed by +/-16/2^48 after rounding each phase port down independently). Decimal displays are rounded; match lower and upper counts use exact bounds. At B=128 the certified counts at 1/100,1/200,1/500 are 128,121,55 respectively. No fitting or extrapolation. No full checkout/root/provenance/Lean campaign or independent referee. The primary word construction does not construct an authenticated remote source to numerical precision; VT-02 is the analytical transport proof. 
