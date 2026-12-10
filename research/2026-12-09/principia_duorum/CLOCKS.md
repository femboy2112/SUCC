# DUORUM I — causal grouping, Bernoulli finite parts, and the 2–3 observer seam

Research child of #773 at 29c33f827ea1e55e317fbe0d140498b3438e9c8b, main a050f794e65363fd52d619068240e853390bd98a unchanged. #759 BASEL_NORMALIZATION/SUCCESSOR_BASEL/TWO_THREE_OBSERVER at fbd789f2 and #769 HISTORY_SQUARE/UNIT_COUNT at bccacd19 are read-only donors. Their two-prime Basel classification, coprime entropy criterion under additional tripling, and successor counting are not claimed anew. This packet answers the author’s question about the first two heat-clock finite parts and the actual 2-adic/3-adic coupling. A new selected ternary conditional cancellation theorem is in APERTURE.md. The mathematical energy here is the declared Green norm, not physical energy or a quantum-gravity constant.

## DU-01. Grouping, clock order, and the missing finite-part cross term

Let Z(t)=sum_(n>=1) exp(-nt)=1/(exp(t)-1), t>0. Put W(t)=sum_(n>=1)n exp(-nt). Exactly
    W=-Z'=Z(1+Z).
The product counts ordered (a,c) with a>=1,c>=0 and a+c=n; there are n such ordered choices. This is a genuinely grouped clock. The two positive-coordinate count alone is n-1, i.e. Z^2. The missing singleton boundary is Z. No ordinary divergent sum is assigned a negative physical value.

With FP the coefficient of t^0 in the Laurent germ at zero,
    Z=t^-1-1/2+t/12+O(t^3),
    W=t^-2-1/12+t^2/240+O(t^4).
The finite part does NOT commute with grouping:
    FP Z^2=(FP Z)^2+2*1*(1/12)=1/4+1/6=5/12.
Hence FP W=1/4-1/2+1/6=-1/12; grouping after discarding all nonconstant Laurent coefficients would give -1/4 instead. The discrepancy is EXACTLY 1/6, the Bernoulli B_2(0) and point Green capacity J(delta_x-Haar) in OP-05. The ratio FP W/FP Z=1/6 is also that capacity. These are exact numerical identities with a shared Bernoulli normalization, not claims that physical energy is conserved or a proof of normality.

Origin is load-bearing. For a>0, Z_a(t)=exp(-at)/(1-exp(-t)) has coefficients t^-1+(1/2-a)+B_2(a)t/2+..., B_2(a)=a^2-a+1/6. Thus FP(-Z_a')=-B_2(a)/2 and FP Z_a^2-(FP Z_a)^2=B_2(a). At a=1/2 the former is +1/24, the latter -1/12. One cannot turn the constant into an invariant of every clock or a positive norm for arbitrary shifts. The clock origin and regulator must be retained.

For integer p>1 let D_p f(t)=f(pt), L=-d/dt. Then LD_p=pD_p L. In particular
    L(1-D_2)(1-D_3)Z=(1-2D_2)(1-3D_3)W.
The left undifferentiated sieve is exactly the heat count on integers coprime to 6; the right is the same sieve with n-weighted observations. FP of that first count is zero because the factors at grade zero are (1-1)^2. FP of its weighted count is (1-2)(1-3)(-1/12)=-1/6. Dilation and grouping therefore do not commute with the same weight; the stated intertwining law pays the two local factors. This explains how a one-grade change can create nontrivial prime-sensitive finite parts, rather than treating FP as a multiplicative evaluation. Prior #759 identifies the reflected positive-degree-two Euler product; this is a clock-operator explanation of its negative-degree factors.

The classical von Staudt–Clausen theorem says den(B_(2k))=product_(p-1|2k) p. At k=1 only p=2,3 satisfy the divisibility, so B_2+1/2+1/3=1, B_2=1/6. In particular v_2(B_1)=-1,v_3(B_1)=0; v_2(zeta(-1))=-2,v_3(zeta(-1))=-1. Here B_1=-1/2 and zeta(0)=B_1, zeta(-1)=-B_2/2. The second denominator is not a mystery prime from the source; the degree-two finite field multiplicative group condition picks 2 and 3. For this degree alone, sum_(j=0)^(p-1) j^2 is 0 mod p for p>3 and -1 for p=2,3, exactly the local denominator signature. Higher Bernoulli degrees can introduce more primes.

## DU-02. A literal real/2-adic/3-adic finite-part transport

Do not equate ordinary real divergence with a p-adic limit. For positive integer M,
    M^-1 sum_(j=0)^(M-1) j=(M-1)/2,
    M^-1 sum_(j=0)^(M-1) j^2=(M-1)(2M-1)/6.
On any sequence M=2^a3^b with a,b->infinity these rational polynomials converge in BOTH Q_2 and Q_3 to B_1=-1/2 and B_2=1/6. The real values diverge. Equivalently these are elementary degree-one/two Volkenborn limits (not integration against a bounded positive p-adic Haar probability). At a single p, M=p^a suffices in Q_p. Rational denominators are harmless for convergence because p-adic valuations of M tend to infinity while the degree and coefficient denominators are fixed.

There is a cell-by-cell common basis. For residue 1<=r<=m, put
    Z_(m,r)(t)=exp(-rt)/(1-exp(-mt)),
    W_(m,r)=-Z'_(m,r).
Then
    FP Z_(m,r)=1/2-r/m,
    FP W_(m,r)=-(m/2) B_2(r/m).
This follows by multiplying the Laurent expansion of 1/(1-exp(-mt)) by exp(-rt) through order t and differentiating. Both statements transport exactly to the declared adic limit of the same arithmetic progression:
    FP Z_(m,r)= -1/m lim_(M->0 adically) M^-1 sum_(j<M)(mj+r),
    FP W_(m,r)= -1/(2m) lim_(M->0 adically) M^-1 sum_(j<M)(mj+r)^2.
The polynomial moment expansions give the asserted rational limits on either 2 or 3, or simultaneously by M=2^a3^b. Here M->0 adically means positive integer cutoffs with their valuations tending to infinity, not real cutoff tending to zero. At residue zero use representative r=m: this matters in degree one; B_2(1)=B_2(0) in degree two.

For d|M, degree-two average on multiples of d is d*(M/d-1)*(2M/d-1)/6. With M=2^a3^b, a,b->infinity, inclusion-exclusion of d=1,2,3,6 gives a common p-adic limit (1-2)(1-3)B_2=1/3 for the normalized sum of j^2 over gcd(j,6)=1. Multiplication by -1/2 agrees exactly with the real weighted-clock sieve finite part -1/6 from DU-01. Degree-one average on the same sieve has limit zero. All these are common rational FORM transports and do not identify stochastic laws on distinct places.

## DU-03. Exact mixed CRT interaction of the second-order finite parts

Let K(x)=B_2({x}) be the periodic inverse-rotor kernel. On functions of x on T, P_p is the average of translations by j/p (j=0,...,p-1); these commuting orthogonal projections in L^2(T,Haar) retain Fourier harmonics divisible by p. The same notation on Green spectral kets means the diagonal projector on those harmonic labels. The multiplication identity P_p K(x)=p^-2 K(px) follows from the absolutely convergent Fourier series or direct Bernoulli polynomial expansion.

Define
    K_(2,3)(x)=(I-P_2)(I-P_3)K(x)
        =K(x)-K(2x)/4-K(3x)/9+K(6x)/36.
Its Fourier weights are the original positive Green weights on gcd(h,6)=1 and zero elsewhere. At zero K_(2,3)(0)=1/9, so exactly 2/3 of the point capacity is retained, consistent with #759's Basel result. The identity is a bra-ket matrix element:
    K_(2,3)(x)=<Phi(0)|Q_2 Q_3|Phi(x)>,
where Phi has h-th component exp(2pi i h x)/(sqrt(2) pi |h|), h nonzero, and Q_p=I-P_p. This is an exact joint primitive projector, not a probability of the selected BBP orbit.

For m divisible by 6 the signed heat finite part vector f(r)=-(m/2)K(r/m) has a binary/ternary mixed contrast
    (I-P_2)(I-P_3)f(r)=-(m/2) K_(2,3)(r/m),
where shifts on Z/m add m/p. For m=6 CRT identifies r with (r mod2,r mod3). P_2 averages the two binary values at fixed ternary value; P_3 averages ternary at fixed binary value. The values in order r=0,...,5 are
    f=(-1/2,-1/12,1/6,1/4,1/6,-1/12),
    mixed=(-1/3,-1/6,1/6,1/3,1/6,-1/6).
The six f values sum to -1/12, whereas the mixed contrast has zero total and zero marginal sums. The latter is exactly
    -(1/3)(-1)^r cos(2pi r/3).
Thus the degree-two finite part has a nonzero, signed binary-parity x ternary-character interaction even though the underlying uniform residue counting measure is a product. This is a complete factorial contrast with declared common coordinates; it is not a probabilistic correlation inferred from signed weights. Deleting primes from the HEAT SUM (DU-01) and projecting the SIGNED TABLE (here) are different maps.

The residue formula follows independently from DU-02’s quadratic adic moments. The real heat finite part, the two local moment limits and the projected Green kernel therefore meet in exactly the same six-entry rational table. No identity with quantum mechanical interference is assumed.

## DU-04. Coercivity and the hidden ternary sector of a hexadecimal observer

Let E(mu)=J(mu-Haar) with Green amplitude psi. Write V_d|h>=|dh> for an isometry, A_d=d V_d^* the pushforward operator on these amplitudes; A_d psi=Psi((T_d)_*mu-Haar), T_d(x)=dx mod1. Let Q_d be the primitive projection on d not dividing h. For any psi, decompose h into ladders d^j k with d not dividing k. The canonical fixed ladder l has components d^-j psi_k. Then
    ||l||=||Q_d psi||/sqrt(1-d^-2),
    ||psi-l||<=||(A_d-I)psi||/(d-1).
For completeness, the difference eta vanishes at primitive indices and solves (A_d-I)eta=e. On a ladder eta_(j+1)=d^-1 eta_j+d^-1 e_j. The one-sided convolution with coefficients d^-1,d^-2,... has l1 norm 1/(d-1), so the stated l2 bound follows by the triangle inequality. This is OP-07’s stable lift.

Because 16 and 3 are coprime, Q_16 commutes with A_3. Applying the stable lift first with d=16 to psi and then d=3 to Q_16 psi gives the finite bound
    ||psi|| <= ||Q_16 Q_3 psi||/sqrt((1-16^-2)(1-3^-2))
       + ||Q_16 (A_3-I)psi||/[2 sqrt(1-16^-2)]
       + ||(A_16-I)psi||/15.                         (DU-COERCIVITY)
The doubly primitive term has four binary grades:
    ||Q_16 Q_3 psi||^2
       = sum_(r=0)^3 4^-r ||Q_2 Q_3 Psi((T_(2^r))_*mu-Haar)||^2.
This is the exact harmonic change h=2^r k, k odd and prime to 3, and bivariate kernel telescoping. No assumption of T_2 invariance of a T_16-invariant law.

For the actual completed BBP shell, its stationarity error in the last term is O(B^-1); the raw shell inherits this with the paid O(B^-2) angular tail and Green norm transport. Thus vanishing of the four joint primitive readings and of the projected tripling defect is sufficient for normality by the inherited shell-to-prefix argument. No such selected estimate is asserted here. In particular joint primitive vacuum is not enough by itself. Uniform mass on {0,1/3,2/3} is T_16-invariant because 16=1 mod3, has all joint primitive readings zero, but E=1/54. All its nonzero modes are divisible by 3. Its tripling image is delta_0, so the additional term detects it. This is the sharp logical reason a ternary sector cannot be discarded simply because we observe binary time. The classical #759 Rudolph criterion with entropy under assumed tripling is a different sufficient route; the present bound uses only the declared Green projections and does not establish tripling.

## DU-05. Fixed-order causal observer hierarchy (proof of transport, not cancellation)

For n>=1 define w_k(n)=binom(n+k-2,k-1), the number of weak ordered causal tuples of length k-1 with entries in {1,...,n}. Its cumulative count W_k(N)=binom(N+k-1,k), with W_1(N)=N. The heat trace is exp(-t)/(1-exp(-t))^k. For k=1,2 recover Z and W. For bounded Hilbert-valued data v_n the mean sum v_n/N tends to zero iff sum w_k(n)v_n/W_k(N) tends to zero for each fixed k. The forward implication is summation by parts with prefix sums S_n=o(n), positive nondecreasing w_k, and sum of weights W_k. In the reverse, with T_n=sum_(j<=n)w_k(j)v_j, write S_N=T_N/w_k(N)+sum_(n<N)T_n(1/w_k(n)-1/w_k(n+1)). Exactly W_k(n)/w_k(n)=(n+k-1)/k and W_k(n)(1/w_k(n)-1/w_k(n+1))=(k-1)/k. If T_n=o(W_k(n)), these give S_N=o(N). Fixed k matters.

The normalized analytic observer on n>=0 is p_(k,q)(n)=(1-q)^k binom(n+k-1,k-1)q^n, 0<q<1. It counts k independent nonnegative unit-clock durations with sum n under geometric weights. Its mean and variance are kq/(1-q),kq/(1-q)^2; the ket with amplitudes sqrt(p) is normalized, and coupling to a fixed-n field ket and projecting back yields the p-weighted mean of the field. For fixed k this mean vanishes under zero ordinary prefix mean by Abel summation of the weighted prefix sums. Conversely on scales q=1-1/B with bounded ratios of successive B, p_(k,q)(n)>=c_(k,C)/B for n in [B,CB] (fixed C>1); positivity dominates those chronological windows as in SS-03. For the completed expanding BBP orbit, their invariant weak limits are absolutely continuous w.r.t. the Haar limit of the analytic law and hence Haar. Dyadic shells and positive prefix domination give normality. Raw-to-completion has vanishing mean error because the probabilities of any fixed finite prefix vanish and the real tail tends to zero. This justifies the clock-order invariance for the specified source and positive measures. Do not assume growing k is covered or a higher-order clock forces cancellation: an identical-forcing completed lock defeats all these positive weights.

Sources: NIST DLMF Bernoulli multiplication/difference and special values https://dlmf.nist.gov/24.4 ; zeta special values https://dlmf.nist.gov/25.6 ; von Staudt–Clausen theorem https://encyclopediaofmath.org/wiki/Von_Staudt-Clausen_theorem . Prior #759, #763, #769 and #770 cited by exact theorem labels above. The specific transport, mixed contrast and finite coercivity proofs are elementary and stated here. No claim of literature priority. The proof frontier and validation are in APERTURE.md and README.md.
