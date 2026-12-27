# PRINCIPIA ENTROPIAE RECIPROCAE
## Marked reciprocal entropy, common-place random attractor, and chronological compensation

Research child of PRINCIPIA SUSTENTATIONIS VIRASORIANAE (SV #1131, cc230a88c45414b093845d45001e0a258b3a799c). All finite constructions reuse the actual chronological Gamma, Talisman masked seam and signed CUCC/Fibonacci event; no independent surrogate carrier is substituted. Theorems distinguish the finite signed history, the Haar ensemble, the ordinary-integer source selection and the formal Virasoro module. In particular, the following is **not** a proof of Collatz, integer orbit mixing, physical string theory or an upper compensation law.

### 1. Marked binary cylinder and reciprocal law (ER-01)

For the accelerated odd map, put a_i=v_2(3x_{i-1}+1), x_i=(3x_{i-1}+1)/2^{a_i}, V_i=sum a_j, P_i=2^{V_i}, H_i=3^i. Retain the signed numerator C_0=0, C_i=3C_{i-1}+P_{i-1} so P_i x_i=H_i x_0+C_i. This is GT.mark and the actual CV/SV event, including the original deck, E,L,L1 and all prefix ports. Singular x=-1/3 is not assigned a finite valuation. On odd Z_2 a word determines one odd cylinder mod 2^{V_n+1} by the native prefix lift; normalized odd Haar mass is 2^{-V_n}. Thus the valuations A_i are iid with P(A=a)=2^{-a}, a>=1, and H(W_n)=2n bits, where W_n=(A_1,...,A_n). This ensemble is an explicit assumption, not a substitute for any positive integer seed.

Set c_i=C_i/P_i. Then c_i=(3c_{i-1}+1)/2^{a_i}, and Y_n=c_n mod 3^n=x_n mod 3^n even for signed integer histories. Reversing the iid word gives the equally distributed endpoint
\[
 R_n=\sum_{j=1}^n 3^{j-1}2^{-(A_1+\cdots+A_j)}\pmod{3^n}.
\]
These R_n are nested on a most-recent-first tape, whereas chronological Y_n need not be nested on a forward tape. The law p_n of either is projectively consistent. This is precisely Tao's Syracuse random variable (eq. (1.29), cited below), not a new random model for the Collatz map.

Exact cyclic resolvent. On Z/3^n, let T be pushforward by multiplication by 2^{-1}, f(x)=3x+1, nu=f_*p_{n-1}. Then p_n=sum_{a>=1}2^{-a}T^a nu, so 2p_n=T(p_n+nu). Since ord_{3^n}(2)=L=2*3^{n-1} (induction from v_3(4^{3^k}-1)=k+1 via binomial expansion), the unit orbit of 1 is a single cycle. The infinite geometric weight of exponent a=r mod L, r=1,...,L, is 2^{L-r}/(2^L-1). Therefore the resolvent computes the exact rational law using a single cyclic integer recurrence, with no valuation-tail truncation. The independent implementation directly pushes each source residue through all L exponent classes. In particular p_1=(0,1/3,2/3); parity bias persists at the lowest ternary digit at every depth.

### 2. Entropy deficit and maximal asymptotic scrambling (ER-02, ER-03)

All logs in entropy expressions have base 2. Write H_n=H(Y_n), h_n=H_n-H_{n-1}, D_n=n log_2(3)-H_n, c=2-log_2(3)=log_2(4/3). Conditional on A_1=a, the affine map from the remaining nested R_{n-1} into R_n is injective, so H(R_n|A_1)=H_{n-1}. Chain rule yields h_n=2-H(A_1|R_n). The nested filtration makes h_n nondecreasing; each increment is at most log_2(3), being the entropy of a ternary refinement conditional on its coarse address. h_1=log_2(3)-2/3>0. Thus D_n increases, with nonincreasing increments, and the exact all-carry loss is
\[
 \Lambda_n=H(W_n|Y_n)=2n-H_n=nc+D_n.
\]
This is a lower bound by capacity at every finite depth, not a flat uniform posterior.

In fact h_n<log_2(3) for every finite n. If equality occurs at n, monotonicity implies equality at all later n, hence every later refinement is conditionally uniform. The stationary ternary measure would then have a Haar density constant on cylinders of depth N=n-1. The same measure solves 2p=T(p+f_*p). Both p and T^{-1}p would be level-N densities; so would f_*p=2T^{-1}p-p. For N>=1, pullback by f (a bijection onto 1+3Z_3) forces p to have a level-(N-1) density. Iterate to level zero, impossible for a probability supported on the units. The N=0 case is already impossible. In particular D_n>2/3 for n>=2.

**Explicit external theorem dependency:** Terence Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi 10 (2022), e12, DOI 10.1017/fmp.2022.8, equation (1.29) and Proposition 1.14 (fine-scale mixing of Syracuse random variables). [Primary published article](https://www.cambridge.org/core/journals/forum-of-mathematics-pi/article/almost-all-orbits-of-the-collatz-map-attain-almost-bounded-values/1008CC2DF91AF87F66D190C5E01C907F). Proposition 1.14 supplies, uniformly n>=m, the L1 error between p_n and the uniform lift of p_m to depth n, O_A(m^{-A}) for every fixed A>0. We import this theorem, not the paper's almost-all-integer conclusion or a new proof of mixing.

Let epsilon be half that L1 error for m=n-1. The two joint laws have identical coarse marginals; couple their ternary refinements conditional on the coarse address by maximal coupling. Conditional Fano's inequality on three symbols gives 0<=log_2(3)-h_n<=h_2(epsilon)+epsilon, with h_2 binary entropy, by conditioning and Jensen. Taking arbitrarily large A in the imported bound implies this deficit decays faster than every inverse power. Summation gives a finite D_infty>2/3 and, for every fixed A>0,
\[
 H_n=n\log_2(3)-D_\infty+O_A(n^{-A}),\qquad
 \Lambda_n=nc+D_\infty+O_A(n^{-A}).
\]
The asymptotic ternary entropy rate is exactly maximal in this Haar ensemble, despite demonstrably nonuniform finite endpoints. Neither the finite-depth deficit nor its limiting value is presently identified with Euler's constant.

Interpretation: for normalized Haar m_3 on Z_3, let f_n(y)=3^n p_n(y mod 3^n). The mixing theorem gives summable L1 increments of f_n, hence a positive-integral nonnegative L1 limit f, with integral 1 and measure p=f m_3. By projective consistency f_n is the conditional mean of f on level-n cylinders. Jensen and Fatou along an almost-everywhere convergent subsequence give D_infty=int f log_2(f) dm_3 (taking 0 log 0=0; integrand bounded below). This is a finite stationary entropy defect, not a fit to a few digits.

### 3. Pathwise hidden carry and rank fibre (ER-04)

The posterior of the full word conditional on Y_n=r is 2^{-V_n}/p_n(r). Its realized surprise I_n=V_n+log_2 p_n(Y_n). To upgrade ensemble averages to forward-path assertions, use the imported uniform mixing theorem, not falsely nested chronological endpoints. For any epsilon>0,
P(f_n(Y_n)<2^{-epsilon n})<=2^{-epsilon n}.
For the large-density set f_n>2^{epsilon n}, take m=floor(sqrt(n)), q_n the uniform lift of p_m. On that set q_n(y)<=3^{m-n}<=3^m 2^{-epsilon n}p_n(y). Thus for sufficiently large n the probability of the set is at most 2||p_n-q_n||_1, summable by Tao's theorem. Borel-Cantelli then implies log_2 f_n(Y_n)/n -> 0 almost surely for all rational epsilon>0. The iid SLLN gives V_n/n -> 2. Consequently I_n/n -> c almost surely; its mean tends to c by Section 2.

Even supplying V_n does not repair the missing carry. Let J_n=-log_2 P(W_n|Y_n,V_n)=I_n+log_2 P(V_n|Y_n). For V_n<=3n, probability of P(V_n|Y_n)<2^{-epsilon n} is at most (3n+1)2^{-epsilon n} by conditioning on Y_n and counting rank labels; eventually V_n<=3n almost surely. Another Borel-Cantelli gives J_n/n -> c. H(V_n)<=log_2(2n+1)+log_2(e), by comparison with the geometric distribution on nonnegative integers of mean 2n. Hence
\[
 H(W_n|Y_n,V_n)=nc+D_\infty-H(V_n|Y_n)+O_A(n^{-A})=nc+O(\log n).
\]
Given (V_n,Y_n), every legal word has identical weight 2^{-V_n}. The conditional posterior is exactly the uniform count on its rank fibre, and J_n is its log_2 cardinality. The native signed carry reconstruction identifies the full word from (n,V_n,C_n); thus this is also H(C_n|V_n,Y_n). Retaining C with rank is essential. Example: (1,7) and (7,1) both have V=8, Y_2=8 mod 9, but C=5 and 131 respectively; the fibre has two words, each conditional probability 1/2. All signed deck information remains in the event; the probability law on words does not claim to recover an integer seed or its quotient.

Implementation: exact integer count DP over rank/residue; the recurrence appends a letter a, mapping (V,r) to (V+a, (3r+1)2^{-a} mod 3^{n+1}); the old r modulo 3^n suffices. Rank-bounded counting is exact at that rank, not a truncation of the unconditional law.

### 4. Common rational affine tape and critical causal attractor (ER-05)

On a two-sided iid Haar-valuation tape define A=3/2^a (here A denotes the multiplier), M_j=product_{k=1}^j A_k in reverse chronological order and common rational partial sums
\[
 Z_N=\tfrac13\sum_{j=1}^N M_j.
\]
They are exactly the reversed marked C_N/P_N. The series in Q_3 converges for every positive-letter tape because each summand has valuation j-1, and its reduction mod 3^n is R_n. In R the SLLN gives mean ln A=ln(3/4)<0, hence Z_N converges almost surely to a positive finite Z. These are two completions of the same rational partial sums, not equality of a real and a 3-adic value. Shift the two-sided tape to define the stationary pullback solution Z_t=(3Z_{t-1}+1)/2^{a_t} in each place. Forward coupled solutions contract exactly by M_n in R and by 3^{-n} in Q_3 (relative to their initial distance). This is a random causal attractor graph, not evidence of a deterministic strange attractor.

The pressure function m(p)=E A^p=3^p/(2^{p+1}-1), p>-1, has m(0)=m(1)=1, strictly log-convex because ln A is not constant, and m(p)<1 on (0,1). Monotone convergence gives EZ=(1/3)sum E M_j=infinity. For 0<p<1, subadditivity gives E Z^p<=(1/3)^p m(p)/(1-m(p)); all p>=1 moments diverge. The geometric contraction is exactly the entropy loss:
\[
 -E\log_2 A=\log_2(4/3)=c,\qquad E A=1.
\]
A negative typical exponent and a critical first moment coexist without contradiction.

Tail proof without a fitted slope. Tilt letter mass to P_*(a)=3/4^a; normalization is exact, and the Radon-Nikodym factor of the stopped n-cylinder is M_n. Under the tilt E_* a=4/3, and E_* ln A=ln3-(4/3)ln2>0. For u>1 let tau=inf{j:M_j>=u}. It is finite almost surely under the tilted law; at crossing M_tau lies in [u,3u/2). Summing the disjoint finite stopped-cylinder events gives
2/(3u)<=P(tau<infinity)=E_*[1/M_tau]<=1/u.
Since Z>=M_tau/3 at every crossing, P(Z>=t)>=2/(9t) for t>1/3. Fractional moments yield P(Z>=t)<=E Z^p/t^p for any p<1. Therefore lim_{t->infinity} log P(Z>=t)/log t=-1. This proves the log-tail exponent, not an exact regular-variation coefficient or equality of the real law and its ternary density.

### 5. Gamma and Talisman: preserve the marked entropy, not merely its scalar (ER-06)

Use the actual GC.apply kernel g_j=(s)_j rho^j/j!, s>0, 0<=rho<=1, inherited through SV. Let G be its triangular convolution, M_n^G=(G1)_n and R_n^G=(G id)_n (id_i=i including zero). Exact finite relation:
\[
 (G\Lambda)_n=c R_n^G+(GD)_n.
\]
Because D_n->D_infty, (GD)_n/M_n^G->D_infty. For rho<1, the kernel is summable and contributions from any finite early segment vanish; for rho=1, M_n^G=(s+1)_n/n! and any early coefficient divided by mass tends to zero; rho=0 is identity. The same elementary weighted splitting using positive ramp shows (GI)_n/R_n^G and (GJ)_n/R_n^G -> c almost surely, since I_n/n,J_n/n tend to c and finite early coefficients divided by ramp vanish. Thus the entropy offset survives the native chronological normalization. It is not a computation of Euler-Mascheroni gamma.

Exact finite Talisman lifts use SV.port_event for every signed prefix and DB.masked_seam for the new probability numerator, denominator, p_n count, residue, dyadic cylinder denominator, posterior numerator/denominator and rank-fibre count; aperture scales with actual integer size, no hidden fixed-length coding. Real-valued entropy is not encoded as a finite irrational: retain its rational log tokens (rational coefficient times log_2 of rational argument), transport each token coefficient through GC and invert with shape -s, then rigorously enclose the evaluated scalar. Token independence is not assumed. Bounds use a dyadic-normalized rational atanh series and its geometric remainder. Talisman receipts do not assert leakage-free encryption or source independence.

### 6. Stationary Gamma domain is reciprocal, not a real-only discount (ER-07)

For 0<=rho<1, the real filtered stationary coordinate sum g_j Z_{t-j} is finite a.s.: for each 0<p<1, sum g_j^p is finite and E Z^p finite, so the p-subadditive bound applies even with correlated time samples. Its mean is infinite because g_0=1 and all terms nonnegative. It inherits the same log-tail exponent by the lower bound Z_t and upper fractional moment. Absolute a.s. inversion follows by the same p-bound on the double sum of |(-s)_j|rho^j/j! times g_k Z_{t-j-k}; coefficientwise |(-s)_j|<=(s)_j. For rho=1 in R, the stationary positive series diverges: on a_t=1 (density 1/2 by iid SLLN) Z_t>=1/2; g_j is asymptotic to j^{s-1}/Gamma(s), and the contributions on successive dyadic blocks of positive density have divergent sum for s>0. None of this invalidates finite inverse.

In Q_3, rational s in Z_3 gives binom(s+j-1,j) in Z_3 by approximating s by nonnegative integers (and likewise shape -s). Thus |rho|_3<1 guarantees uniform summability of the terms and inverse on these bounded tapes. For example s=1/2,rho=3/4 obey the real and ternary discounts simultaneously. In contrast s=1,rho=1/3 is a real discount but g_j Z_{t-j} has 3-adic norm 3^j, since the stationary coordinates are units; the infinite filter fails even the term test. The finite exact Gamma is still invertible there. This reciprocal domain restriction is separate from a universal classification of permissible (s,rho).

### 7. Virasoro budget: exact match and a decisive obstruction (ER-08)

SV's gross compensation innovations b_i=5*(2-a_i)_+, f_i=5*(a_i-2)_+ and signed u_i=b_i-f_i are retained as separate lanes. The exact asymptotic compensation price in the parent is kappa_infty=5 log_2(4/3). Therefore
\[
 \kappa_\infty=5c=5\lim_{n\to\infty}H(C_n|V_n,Y_n)/n.
\]
It is a genuine equality of the native asymptotic price and five times the missing-carry entropy rate, conditional on this Haar ensemble and the imported mixing theorem. It does NOT identify the price with an observed compensation expenditure.

Indeed E b=E f=5/2, E u=0, E(b+f)=5; Var b=25/4, Var f=125/4, Cov(b,f)=-25/4, Var u=50. Here B_total and F_total are cumulative gross lanes (the code moment keys refer to single-turn b and f). These follow by the geometric sum, or Var(a)=2 and b*f=0. SLLN gives B_total/n -> 5/2, exceeding kappa_infty approximately 2.07519 (and the SV 2.07 finite root gate). Under the same authentic Gamma, E(G B_total)_n=(5/2)R_n^G and sum of expected squared filtered innovations through n equals 50 sum_{j=0}^{n-1}(n-j)g_j^2. Zero signed drift is not a positive gross budget bound. Quantitatively P(B_total/n<=207/100)<= [(7/8)/(3/4)^{207/500}]^n<1 by the Bernoulli Chernoff inequality (q=3/4 and (7/8)^500<(3/4)^207); this decays exponentially. Read-only sister OM #1130's clipped signed orientation statistics are a different observable, not a contrary gross-bound proof.

The sharp obstruction: generic Haar mixing with complete signed carry, even exact maximal asymptotic entropy rate, cannot imply the SV subcritical upper budget. Selected positive integer histories constitute a countable Haar-null set. Closing the root gate needs a separate, source-derived inequality on the selected actual histories, perhaps conditional finite source-height and complementary history across refinement; not a claim that typicality alone controls them. Finite CV formal BRST/Virasoro algebra provides neither that inequality nor physical anomaly cancellation dynamics.

### 8. Reproducibility and next discriminator

Run er_probe.py and the accompanying unittest within the inherited repository source layout. Exact per-depth law hashes, rational interval endpoints, independent residue pushforward, literal binary cylinders, signed histories, rank fibres, typed full ports, Gamma inverses and tilted stopped events are in receipt.json. Finite tests verify constructions and falsify uniformity and rank-only reconstruction; they do not prove the imported theorem. See CLAIMS.md, FRONTIER.md, SOURCE_BLOBS.txt and VALIDATION.md.
