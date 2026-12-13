# PRINCIPIA DEBITI NORMALIZATIONIS — Oily-Macaroni, conserved signed sheets and the causal horizon

**Research continuation, 2026-12-13.** Author cues: the self-contained completed differential coupling; entropy increase; a positive probability pulse growing, peaking, and fading to whitening while its causal ramifications remain; Oily-Macaroni as the distinction between diffusion into the horizon and an ever-growing normalization debt. Steelman: use an exact conservation/refinement law and measure what additional absolute resource a signed system needs to preserve the same total. Establish a conditional passive realization theorem, an exact growth-rate discriminator, and actual source-side bounds, without assuming thermodynamic entropy applies to a mathematical refinement. Parent a7fcb44248ba55c7a9e41dd734bde4b817b76f0c on open draft PR #915; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md and docs/METHOD.md read. Additive only.

## Passport and scope

Direct read-only donors: ZETA_REFLECTED_ANCHOR.md ZR-03–07 (completed squared-anchor logarithmic germ and finite Hausdorff sheets); RECURSIVE_CAUSAL_RECTANGLE.md RR-06–09 (geometric counter-wavefront, complete source factorization, rigorous order-12 carry-eta intervals, positive artificial non-Euler control); ANALYTIC_ACTIVATION_WAVEFRONT.md AA-06–08 (prime wavefront, fixed-frontier obstruction and Euler finite part); SPECTRAL_CURVATURE_PASSIVITY.md CS-03–07 (hidden mixed information and complete passive response); REFLECTED_CUCC.md RF-04/05 (signed quadratic conservation). The exact prior interval receipt carry_eta_receipt.json has blob 60c555af96d990dc3a6fc0375ce56dc39c3fd415, fetched at the parent. This packet reuses and explicitly checks its upper endpoints, not a newly run full order-12 interval evaluation.

Classical ingredients: NIST DLMF 25.2.12 and 25.10(i), https://dlmf.nist.gov/25.2 and https://dlmf.nist.gov/25.10 (Hadamard factorization, strip and functional-equation symmetry); Riemann–von Mangoldt counting theorem N(T) ~ T log T/(2 pi), e.g. Titchmarsh, The Theory of the Riemann Zeta-function, 2nd ed., Chapter IX; A. Voros, Zeta functions for the Riemann zeros, Ann. Inst. Fourier 53 (2003), 665–699, section 3.1, https://www.numdam.org/article/AIF_2003__53_3_665_0/ . Use only the classical zero-count asymptotic, not a zero table or individual zero coordinates. The general signed Hausdorff moment theorem is classical (Hausdorff 1921; Hildebrandt–Schoenberg 1933); below a short Bernstein/compactness proof suffices. Binomial entropy, finite Fourier inversion, Cauchy estimates and trace norm are standard. Novelty of the derived CUCC interpretation and quantitative region is not a priority claim. All actual-source constructions are zero-independent; symbolic spectral variables in proofs are not numerical zero inputs. No independent SUCC proof of RH, physical realization, GR, ER=EPR, universal Collatz termination or selected BBP normality. No external RH status assumed or re-audited.

## ND-01 — the exact signed system and its normalization-debt arrow (PROVED LOCAL)

Retain xi(s)=(1/2)s(s-1)pi^(-s/2)Gamma(s/2)zeta(s), Xi(z)=xi(1/2+z), X(u)=Xi(sqrt(u)), with X entire by evenness. Fix A=9/4 unless another positive anchor is expressly declared. Define
    H_A(v)=X'(A(1-v))/X(A(1-v))=sum_(n>=0) h_n v^n
near zero. This is the completed response of ZR, not the uncompleted prime response. Define
    d_(n,k)=sum_(j=0..k)(-1)^j binom(k,j) h_(n+j),
    W_(m,k)=binom(m,k) d_(k,m-k), 0<=k<=m.
These are real numbers even without positivity. Since the even Xi has order one, X has order at most 1/2 and genus-zero factorization. Select each centered pair w,-w once, for example by Im w>0, and combine multiplicities m_w. There is no real centered zero: eta(s)>0 for real 0<s<1 by pairing the alternating terms, and zeta(s)=eta(s)/(1-2^(1-s))<0. The standard zero count implies sum |w|^-2<infinity. Define
    x_w=A/(A-w²), c_w=m_w/(A-w²)=m_w x_w/A .
The x_w are nonzero, distinct after combining repetitions, and accumulate only at zero. The sum of |c_w| is finite. Normal convergence of X'/X away from poles gives
    h_n=sum_w c_w x_w^n,
    W_(m,k)=sum_w c_w binom(m,k)x_w^k(1-x_w)^(m-k).
Conjugate terms make the coefficients real. These representations are consequences of the original source and classical factorization, not a proposal to supply zeros as a construction input.

The polynomial identity 1=x+(1-x) gives the exact conservation sum W_(m,k)=h_0>0 (the latter also follows from Re c_w>0 in the actual strip at this anchor). For all m>l define Q_(l<-m)(j|k)=binom(k,j) binom(m-k,l-j)/binom(m,l), with out-of-range binomials zero. This is positive column-stochastic by Vandermonde, and the binomial thinning identity yields W_l=Q W_m. At l=m-1 it is the ZR-05 transport. Equivalently assign each marked binary word b of length m with k ones the common signed weight d_(k,m-k). These word weights sum to h_0 and deletion of a marked coordinate is consistent. This does not assume iid stochastic arithmetic or positivity.

Define the total absolute charge C_m=||W_m||_1, negative mass N_m=(C_m-h_0)/2, and logarithmic normalization debt D_m=log(C_m/h_0). By the triangle inequality for a column-stochastic map,
    h_0=C_0<=C_l<=C_m, 0<=N_l<=N_m, 0<=D_l<=D_m.
The lost signed distinction cannot be repaired at a deeper level by hiding it in the total: if a negative entry exists at a depth, every deeper absolute total is strictly greater than h_0. For an arbitrary real consistent sheet this does not imply exponential growth. Bounded real signed measure countermodel 2 delta_(1/5)-delta_(4/5) has a negative cell at depth one and C_m<=3. Do not call D ordinary Shannon entropy, thermodynamic entropy, a physical energy or an intrinsic physical time. It is the logarithm of a minimal absolute-charge envelope in this particular completed-sheet instrument.

## ND-02 — exact all-depth growth rate, including coherent phase cancellation (PROVED LOCAL)

Put
    R_w=|x_w|+|1-x_w|=(A+|w|²)/|A-w²|,
    R_*=sup_w R_w.
For w=delta+i gamma, the algebraic identity |A-w²|²=(A+|w|²)²-4A delta² gives
    R_w=[1-4A delta²/(A+|w|²)²]^(-1/2).
R_w>=1 with equality iff delta=0. For this fixed A and the actual critical strip the denominator is bounded away from zero, and R_w->1 at infinity. In particular if R_*>1 the maximum is attained and only finitely many x_w can attain it. This is a genuine Lorentz-shaped coordinate invariant of an individual mode at a specified anchor, not a physical Minkowski energy identity for the full system.

**Theorem.** If R_*=1 then C_m=h_0 for every m. If R_*>1 there exist constants 0<c<=C<infinity, depending on the actual completed source and A, such that
    c R_*^m <= C_m <= C R_*^m
for all sufficiently large m. In particular the actual limit of C_m^(1/m) exists and equals R_*. Furthermore D_m=m log R_*+O(1) when R_*>1. This strengthens the prior informal limsup argument to a two-sided exponential comparison, without any independence or noncancellation assumption between phases.

Proof of upper bound: apply the triangle inequality and binomial theorem term by term to get C_m<=sum |c_w| R_w^m <=(sum |c_w|) R_*^m. In the all-line case x_w in (0,1), c_w>0, so equality to h_0 follows by conservation.

Proof of lower bound: form the actual generating polynomial F_m(z)=sum_k W_(m,k) z^k = sum_w c_w a_w(z)^m, a_w(z)=1+(z-1)x_w. For |z|=1, |F_m(z)|<=C_m. Choose one mode w0 attaining R_*>1. A unit phase z0 aligns x_(w0) z0 with 1-x_(w0); then |a_(w0)(z0)|=R_*. Necessarily z0!=1. At this fixed z0 the a_w are distinct (after merging equal x), and accumulate at 1, so only finitely many have modulus R_*. The remaining moduli are bounded above by some r<R_* (increase r to at least 1 if necessary). Let J denote the leading finite set of size d. Choose a polynomial P of degree at most d-1 with P(a_(w0))=1, P(a_w)=0 at the other leading points, by Lagrange interpolation; write P(t)=sum_(j=0..d-1) p_j t^j. Then
    sum_j p_j F_(m+j)(z0)=c_(w0) a_(w0)^m+O(r^m).
Indeed P is bounded on the compact set of all a_w, and sum |c_w| finite. Thus for all sufficiently large m,
    (sum |p_j|) C_(m+d-1) >= |c_(w0)| R_*^m/2,
by ND-01 monotonicity. Shift m to obtain the claimed all-large-depth lower bound. The spectral phase choice is solely in the analytic proof of a necessary property; construction of W uses original source jets and never chooses a nontrivial zero as input. This controls the TOTAL system, not merely an individual formal spectral summand.

Exact consequences for the genuine completed response:
    RH iff C_m=h_0 for all m
       iff sup_m C_m<infinity
       iff D_m/m -> 0
       iff C_m has subexponential growth.
The first equivalence is ZR-04; the others follow here. Polynomial growth of C_m is enough. A finite sign failure is a certificate of nonpassivity if it is an authenticated completed-source interval, not a toy. Finite success never proves the limit.

Hostile controls: signed finite spectral pair x=(4+3i)/8 and its conjugate, weights 1/2, has total one and R=5/4. At z0=(7-24i)/25 the two a-values have moduli 5/4 and 7/20. Thus [(5/4)^m-(7/20)^m]/2<=C_m<=(5/4)^m exactly, while each fixed-k cell is bounded by binom(m,k)(5/8)^m and fades. Another real-outside-interval pair x=-1/2,3/2, weights 1/2, has R=2 and F_m(-1)=0 at every odd depth, 2^m at even depths. This is a literal cancellation counterexample to a naive lower bound from a single Fourier observation at every depth. The finite-window argument is essential in general. These models are not zeta sources or statements about actual zero locations.

## ND-03 — causal ramifications, exact sign loss and the sampling debt (PROVED LOCAL)

At depth m prepare the probability law r_m(k)=|W_(m,k)|/C_m and the sign S_m=sign W_(m,k) on its support. This is a new, explicitly normalized positive reference instrument; zero entries have zero probability. Its mean sign is h_0/C_m=exp(-D_m). Send its count through the actual thinning Q_(l<-m); call the resulting count J and its probability law r' on depth l. Conditional sign bias is
    E[S_m|J=j]=W_(l,j)/(C_m r'(j))
when r'(j)>0. Hence
    E |E[S_m|J]|=C_l/C_m=exp(D_l-D_m).
The optimal probability of predicting the fine sign from the coarse count is exactly
    P_best(S_m from J)=(1+C_l/C_m)/2.
This follows by choosing the more probable of the two conditional signs at each observed j. In the off-line regime ND-02 shows that the advantage above chance is O(R_*^(-(m-l))) as the depth separation grows (adjust constants for finite low l). For fixed l it decays exponentially. Binary Shannon entropy obeys the corresponding conditional lower bound (in nats)
    H(S_m|J)>= (1-C_l/C_m) log 2 ,
since h_binary((1+b)/2)>=(1-|b|)log 2 by concavity. It tends to log 2 for growing depth separation in the amplifying regime. This is an explicit meaning of information fading at the aperture while the complete marked path retains sign relations. It is not a spontaneous loss of information from a reversible physical system.

If M independent samples of S_m are used to estimate its mean sign by their ordinary sample mean, the exact relative mean squared error is
    [exp(2D_m)-1]/M .
Thus achieving a fixed positive relative RMS precision epsilon requires M >=[exp(2D_m)-1]/epsilon² for THIS estimator and sampling law. Under the off-line hypothesis this is exponential in m. This is the precise sign-cancellation cost of normalizing the whole sheet. It is not a universal lower bound against exact arithmetic, coherent algorithms or other estimators.

## ND-04 — a closed total-system resource condition that actually suffices (PROVED LOCAL)

Suppose the original completed source admits a single self-adjoint trace-class operator B, on a specified Hilbert space, and positive effects E_(m,k) with sum_k E_(m,k)=I for each m, such that
    W_(m,k)=Tr(B E_(m,k))
for ALL m,k. B is not even required to be positive. Decompose B=B_+-B_- into its positive Jordan parts. Then
    C_m<=sum_k Tr((B_++B_-)E_(m,k))=||B||_1.
ND-02 implies RH. More generally one can allow B_m with ||B_m||_1=exp(o(m)) or bounded Hilbert-Schmidt norm in finite dimensions d_m with sqrt(d_m)||B_m||_2=exp(o(m)); use the Cauchy bound for trace norm in dimension d_m. If B evolves by a closed unitary conjugation its trace norm is conserved. Positive trace-preserving channels contract the self-adjoint trace norm by the same Jordan argument. These statements do not require an entropy increase assumption.

Conversely, under RH choose the countable positive diagonal measure c_w on the spectral labels and the binomial effects diag(binom(m,k)x_w^k(1-x_w)^(m-k)). They sum to identity and the same trace-class positive B=diag(c_w) with trace h_0 realizes every W_m. This is a conditional representation proof, not an actual source compiler supplied with zero values. For each finite real sheet the optimal trace norm among all such finite representations is exactly C_m, by the lower bound above and the explicit diagonal B=diag(W_(m,k)) with coordinate projections. Thus D_m measures the unavoidable signed representation resource relative to its conserved trace in this model.

The analogous classical version uses a single probability space, a signed integrable random variable g, and count readouts K_m with W_(m,k)=E[g 1_(K_m=k)]. Then C_m<=E|g|. In the finite-depth case, the least possible envelope is again C_m. General signed consistent word laws with bounded C_m extend to a finite signed measure on infinite words; one can see this by defining the consistent linear functional on cylinder functions, bounding its norm uniformly, and applying the Riesz representation theorem on the compact product. Equivalently the finite signed measures sum_k W_(m,k) delta_(k/m) have a bounded weak-* subnet; the factorial moment identity E[(K_m)_n/(m)_n]=h_n (in unnormalized signed weights) and uniform polynomial convergence identify the limit's moments. For general measures on [0,1] bounded absolute charge alone permits negative mass, as the two-real-atom control in ND-01 shows. For actual completed zeta the spectral pole obstruction in ZR-04 and ND-02 force positivity once boundedness holds.

This is the strongest faithful version of the author's closed-system intuition established here: a SOURCE-FAITHFUL full-system finite signed resource would settle the independent passivity problem. Closure as algebraic conservation does not construct that realization. No physical finite device realizing the infinitely many exact effects has been exhibited, and no physical second law is used as a number-theoretic proof.

## ND-05 — passive diffusion, information retention, and entropy (PROVED LOCAL conditional on positivity)

For a fixed x in (0,1) and k>=1 the binomial contribution b_(m,k)(x) is zero before m=k. For m>=k,
    b_(m+1,k)/b_(m,k)=(1-x)(m+1)/(m+1-k).
It grows if m+1<k/x, ties at equality and subsequently decays to zero. Total mass stays one. This is a single-mode pulse, not a claim that an arbitrary mixture has a unique peak.

Under RH let mu be the normalized probability measure sum (c_w/h_0) delta_(x_w) and draw a latent X from it. Conditional on X, sample independent Bernoulli(X) bits B_j. The marked law at depth m has precisely the positive completed weights divided by h_0, and K_m=sum B_j has the corresponding count law. By the conditional strong law, K_m/m->X almost surely. The normalized position retains the spectral parameter even as each fixed count fades. Full marked histories are retained if they are actually recorded; a count is not an invertible history journal.

The entropy of the entire binary record satisfies
    H(B_1,...,B_m)=m int h_binary(x)dmu(x)+I(X;K_m),
    0<=I(X;K_m)<=log(m+1).
Indeed the conditional word entropy is m times the binary entropy, and conditional on the count the word is uniform and independent of X. Thus the entropy per step tends to int h_binary(x)dmu(x)>0. The record entropy is nondecreasing by the chain rule. This is a specified exchangeable sampling model, not entropy of a single deterministic arithmetic itinerary or unitary state. Conditional-on-x count entropy is also nondecreasing by convolution with an independent Bernoulli bit; no such monotonicity is assumed for the unconditioned count mixture.

For a quantitative local whitening result, extend count laws by zero to all integers. A unimodal binomial pmf satisfies TV(b,b shifted by one)=max_k b(k). Fourier inversion and |1-x+x exp(i theta)|^m <= exp(-2m x(1-x) sin²(theta/2)) bound this maximum by min(1,C/sqrt(m x(1-x))) with an absolute C. Under RH, x_w=A/(A+gamma²), c_w=m_w/(A+gamma²). Split the sum of the normalized binomial contributions at gamma=sqrt(m). The zero-count bound N(T)=O(T log(T+2)), by dyadic summation, gives sum_(gamma<=sqrt m) m_w/gamma=O(log²(m+2)) and sum_(gamma>sqrt m) m_w/gamma²=O(log(m+2)/sqrt m). (The finitely many low ordinates are bounded away from zero.) Hence for every fixed integer r,
    TV(Law(K_m),Law(K_m+r))=O_A(|r| log²(m+2)/sqrt m).
Convexity and telescoping of the TV distance justify the mixture and fixed shift. This is shift-insensitivity on a growing count line, not convergence to Haar or uniform probability on all natural numbers. The full global label X remains recoverable in the limit. This gives a mathematically precise conditional diffusion/whitening version of the author's picture.

## ND-06 — an unconditional fixed-address fading theorem, even if RH were false (PROVED LOCAL)

A crucial adverse result: the far-horizon local fading of the original completed sheets does NOT require RH. At every fixed integer n>=0,
    d_(n,k) ~ Gamma(n+1/2)/(8 pi sqrt A) * log k / k^(n+1/2), k->infinity.
Consequently for each fixed count n,
    W_(m,n) ~ Gamma(n+1/2)/(8 pi sqrt A n!) * log m / sqrt m, m->infinity.
This is positive eventually and tends to zero, independent of the global debt verdict. We use the original all-zero counting law but no individual zero locations as inputs.

Proof: take w=delta+i gamma with gamma>0, |delta|<1/2, and count multiplicities. As gamma->infinity,
    x_w=A gamma^-2(1+O_A(gamma^-1)),
    log(1-x_w)=-A gamma^-2+O_A(gamma^-3)
uniformly in delta, with the local log branch for small x_w. Also
    1-|1-x_w|²
      = A(A+2 gamma²-2 delta²)/[(A+|w|²)²-4 A delta²]
      >= c_A/(1+gamma²)>0
for A=9/4, and more generally A>1/2; the numerator is then positive and the uniform inequality follows by bounding numerator below and denominator above. Thus |1-x_w|<=exp(-c'_A/(1+gamma²)). The absolute sum of |x_w|^(n+1), including multiplicities, is finite. Modes with gamma<=k^(5/12) therefore contribute O(exp(-c'' k^(1/6))) to d_(n,k); the same bound, up to constants, holds for their positive comparison below, since positive ordinates are bounded away from zero. For gamma>k^(5/12) the uniform expansions give
    x_w^(n+1)(1-x_w)^k
      = A^(n+1) gamma^(-2n-2) exp(-k A/gamma²) [1+O_(A,n)(k^-1/4)]
with a complex relative error bounded in modulus. The positive comparison and summability permit summing the relative error, with no phase-independence premise. Hence
    d_(n,k) ~ A^n sum_(gamma>0) m_gamma gamma^(-2n-2) exp(-k A/gamma²).
Here m_gamma counts all upper zeros at height gamma, not only those on the line.

Let R=sqrt(A k), f(t)=t^(-2n-2) exp(-1/t²). Riemann–von Mangoldt gives the vague rescaled counting limit dN(Rt)/(R log R)->dt/(2 pi) on t>0. To justify use of f on the whole half-line, on t>1 apply dyadic summation using N(Rt)/(R log R)<=C t(1+log t); t^(-2n-2) makes the resulting tails summable uniformly. At t<1 the exponential e^(-1/t²) beats all powers, and N(Rt)/(R log R)<=C t for Rt sufficiently large (there are no ordinates near zero). The same dyadic bound controls the small-t tail uniformly. Therefore
    sum_gamma m_gamma f(gamma/R) ~ (R log R)/(2 pi) int_0^infty f(t)dt
    int f(t)dt = Gamma(n+1/2)/2
by u=1/t². Multiplying by A^n R^(-2n-2), with log R ~ (log k)/2, proves the stated constant. The binomial factor binom(m,n)~m^n/n! for fixed n gives the second formula. No RH assumption or zero ordinates inserted.

This theorem does not prove eventual positivity uniformly in n as n moves with m. If an off-line mode exists, ND-02 forces growing absolute mass somewhere in the entire sheet, notwithstanding the positive fading of EVERY fixed count. The toy x=(4+3i)/8 control already illustrates fading at fixed counts with increasing global debt. The actual theorem shows how a real observer limited to fixed addresses could see a misleading passive horizon even in the hypothetically indefinite system. This is exactly why the total-system center and total absolute budget matter.

## ND-07 — actual source moment bounds exclude a large local sign-failure region (PROVED LOCAL from earlier rigorous intervals)

This is not a new zero computation or a proof of RH. It uses the exact completed carry-eta source certificates of RR-08 and the actual strip alone. From the pinned carry_eta_receipt.json, exact rational comparisons give
    h0 < 23023/10^6
    h1 < 82201/10^9
    h2 < 707709/10^12
    h3 < 7231849/10^15
    h4 < 7793485/10^17 .
Use A=9/4, B=A+|w|² (B here is a scalar radius, not the operator in ND-04). Set theta=arg x_w, which lies in (-pi/2,pi/2) because Re(A-w²)>0. With |delta|<1/2,
    |x_w|>=A/B,
    cos(theta)=(B-2 delta²)/sqrt(B²-4A delta²)>=1-1/(2B).
For every integer r>=1, 1-cos(r theta)<=r²(1-cos theta) (from |sin(r theta/2)|<=r|sin(theta/2)|). Suppose a global lower bound B>L is known and r²<2L. Then all terms in
    h_(r-1)=(1/A) sum_w m_w Re(x_w^r)
are positive, and each possible zero with B<=T would contribute at least A^(r-1)(1-r²/(2L))/T^r. A contradiction follows if this lower bound exceeds the certified upper h_(r-1). Start from L=2 (B>=A>2). Exact rational tests give the successive exclusions:
    r=1: L=2 -> T=32
    r=2: L=32 -> T=160
    r=3: L=160 -> T=190
    r=4: L=190 -> T=197
    r=5: L=197 -> T=198.
Thus every centered nontrivial zero has B>198. An off-critical mode has a DISTINCT conjugate squared-coordinate partner, since delta and gamma are both nonzero. Using r=3 with L=198, double the lower bound. The exact inequality
    2 A²(1-9/396)/240³ > 707709/10^12
excludes every off-critical mode with B<=240. This proof needs only five original source moments, whose finite enclosures came from a convergent arithmetic evaluator. No actual zero positions or claim about the location of the first zero are input.

**Absolute-charge bound.** For all actual modes cos theta>=395/396, so sum |c_w| <= (396/395) h_0. Off-critical modes have
    R_w² = 1/(1-4 A delta²/B²) < 1/(1-A/240²)=25600/25599.
On-line modes have R_w=1. Therefore for every m,
    C_m/h_0 <= (396/395) (25600/25599)^(m/2),
    D_m <= log(396/395)+(m/2)log(25600/25599).
In particular R_* < 50001/50000=1.00002 (if off-line, the maximum is attained). This is a rigorous original-source quantitative bound on any hypothetical amplification, not a proof that its exponent is zero. The constant is deliberately coarse and anchor-specific.

**Phase rectangle theorem.** For off-line B>240, |gamma|<=sqrt B<=B/15; hence
    |tan theta|<=B/[15(B-1/2)]<=32/479<67/1000.
Also |x|<=A/(B-1/2), since sqrt(B²-4A delta²)>=B-1/2 at these B. Thus Re(1-x)>0 and
    |arg(1-x)| <= |Im x|/(1-Re x)
                 <= [A/(B-1/2-A)] |tan theta|
                 <=288/454571<1/1500 .
The arguments of x and 1-x have OPPOSITE signs. Therefore the unreduced phase of x^(n+1)(1-x)^k is between their two oriented extremes. Its absolute value is at most max((n+1)|arg x|, k|arg(1-x)|), not their sum. For all integers 0<=n<=22, 0<=k<=2355 this is strictly less than 157/100<pi/2 (the first extreme is <=23*67/1000=1.541; the second is strictly below 1.57 for k>0). All off-line terms in d_(n,k)=(1/A)sum m_w x_w^(n+1)(1-x_w)^k therefore have strictly positive real part, as do the on-line terms. Absolute convergence allows summation. Thus
    d_(n,k)>0 for 0<=n<=22 and 0<=k<=2355.
This proves 54,188 distinct completed-source sheet entries W_(n+k,n)>0, in a rectangular region of success/failure indices, including ALL complete sheets m<=22 and selected edge entries through m=2377. They have NOT been individually evaluated; this is a consequence of the source bounds and the phase geometry. It does not assert positivity of all sheets through 2377, nor of every future depth. The asymptotic ND-06 is independent and does not fill an unspecified finite gap for arbitrary n.

## ND-08 — moving the anchor, exposing the same normalization debt (PROVED LOCAL)

The same analytic sheet construction works for any A>0: X(A) is nonzero because xi on the real axis is nonzero. For the actual zeros each nonzero off-line squared pole is nonreal. At a fixed A the absolute sum of c_w is finite, and R_w tends to one; the proof of ND-02 goes through unchanged, with h0>0 since Re(A-w²)>0 from ND-07's ordinate bound (which in particular gives gamma²>delta²). For an individual symbolic w write eta=log(A/|w|²). Then
    R_A(w)=[1-(delta²/|w|²) sech²(eta/2)]^(-1/2).
It is maximal at A=|w|² and tends to one at both very small and very large A. A finite observation can become less sensitive to the off-line defect by moving its anchor, without removing the defect. The whole-system fixed-anchor limit in ND-02 is thus important. An exact log-scale integrated diagnostic for the individual mode is
    int_0^infty log R_A(w) dA/A = 2 arcsin²(|delta|/|w|).
Proof: put k=|delta|/|w|<1 and t=eta/2. The integral is -int_R log(1-k² sech² t)dt. Differentiating for k<1 and substituting y=tanh t gives 4 arcsin(k)/sqrt(1-k²); integrate from k=0. This is a coordinate-scale diagnostic, not a physical energy, entropy or a sum over all modes; the original full-sheet criterion continues to use the maximum over actual modes and coherent sums. The choice A=9/4 in ND-07 is forced by the declared reflected -1/2 pair (-1 and 2), not by maximizing this hypothetical amplification.

## ND-09 — a source-side generating-function target for the ENTIRE sheet (PROVED LOCAL)

For a formal variable u and phase z, the generating identity is exact near u=0:
    G_A(u,z)=sum_(m>=0) F_m(z) u^m
            =(1/(1-u)) H_A(u(z-1)/(1-u)).
This follows from the binomial moment representation or direct geometric summation of the actual spectral series. It is a source identity, independent of the sign of W. The image of |u|<1, |z|=1 in v=u(z-1)/(1-u) is precisely C minus [1,infinity). Indeed for given v not zero, u=v/(v+z-1), and max_|z|=1 |v+z-1|=1+|v-1|. The strict triangle inequality |v|<1+|v-1| holds precisely away from the real ray [1,infinity). The case v=0 is immediate. With |u|<r<1 the image is |v|<r(1+|v-1|), including v=0. A pole v_w=1-w²/A has minimal accessible |u| equal to |v_w|/(1+|v_w-1|)=1/R_w. This recovers the geometric growth obstruction at the level of the source response, and no choice of phase is a construction input.

For any r>0 where G is holomorphic throughout |u|<=r for every unit z, let M(r)=sup_(|u|=r,|z|=1)|G_A(u,z)|. Cauchy's coefficient estimate and Fourier Parseval/Cauchy-Schwarz for F_m give
    C_m<=sqrt(m+1) M(r) r^-m.
In particular a source-derived bound M(r)<=C(1-r)^-p for r approaching 1 from below, with analyticity inside those circles and p fixed, would imply polynomial growth (choose r=1-1/(m+1) for m>=1), and hence RH by ND-02. Conversely RH supplies M(r)<=h_0/(1-r). This gives a concrete uniform analytic estimate to seek; it is not proved by local Taylor coefficients.

In the slit v-plane the principal root defines z_c=a sqrt(1-v) and s=1/2+z_c, a=sqrt A. RR-07 provides the exact ORIGINAL source factorization
    H_A(v)=(1/(2 z_c))[
      2/s-(log pi)/2+psi(s/2)/2
      +C_w'(s-1)/C_w(s-1)-R_w'(s-1)/R_w(s-1)] .
Here C_w,R_w are the carry and renewal Laplace transforms of RR-01/02 (the latter R_w is not the modal R_w in ND-02). Both are analytic in the required Laplace half-plane; quotient terms are initially calculated where nonzero and analytically matched through removable geometric zeros. Their difference must retain the original prime log-derivative in the absolutely convergent domain. Positivity of the two real tilted laws, equality of the first-order wavefronts or the constant log-scale shift alone does not bound the complex quotient. The missing step is precisely a uniform subexponential absolute-charge estimate on this exact completed source, equivalently a full-system finite trace-class representation as in ND-04. This connects the new resource theorem back to the earlier arithmetic rectangle, rather than selecting a geometric comparator as the true source.

## ND-10 — validation, hostile controls and next discriminator

Executed exact connector JS normalization_debt_probe.mjs using the pinned rigorous interval endpoints from carry_eta_receipt.json: five source-radius bootstraps, the off-line pair bound at r=3, the rational phase margins and pi lower bound, 516 synthetic signed/positive rows (four models, depths0..128), 33,024 exact thinning cells, 5,488 coarse sign-prediction comparisons, 129 exact destructive phase controls, 635 fixed-cell fading envelope checks. All assertions passed. The 54,188 positive authentic entries are a theorem using these exact comparisons and ND-07's analytic geometry, NOT a brute-force evaluation of those entries.

Executed independent local Python normalization_debt_independent.py with exact Fraction arithmetic: five coarse upper-bound bootstraps (the strict rational bounds were separately checked against the original receipt), 3,444 moment-difference versus direct-binomial cells (depth<=40), 3,280 thinning cells, 320 sign prediction cases, 128 synthetic strip-mode edge checks. Git blob bdeff99a5552471895e4f039a6bb1d68d85a0317 matched remote committed readback. These synthetic phases are not zeta zeros; their results do not prove the continuous phase bound or the asymptotic theorem, which are proved separately above. Independent algorithmic routes, same authoring model, not independent human review. Exact execution counts in normalization_debt_receipt.json and normalization_debt_independent_receipt.json.

Source adversaries: RR-09's explicit positive nonmultiplicative pair c_b zeta(s)(1+b 6^-s+6 36^-s), b=2,6, with identical artificial conductor36, exact reflection and common pole residue, remains a hostile counterexample to geometric positivity implying global passivity. For b=6 the added off-axis zeros necessarily cause growing debt by the same finite-leading-mode argument on its even completed entire function whenever its real anchor is nonzero and |c_w| summable; it satisfies those hypotheses as a finite exponential polynomial times Xi. The pair adds a fake composite-six logarithmic atom and alters the true prime source; it does NOT preserve the genuine conductor-one Euler product. Inherited VB-07 and RR-09 fake-six/wrong-half-density controls kept intact; no new full authentic matched-conductor non-Euler L-function experiment executed. The artificial comparison is not a substitute for that control. No numerical nontrivial zero coordinates read in this turn.

Disclosed: ND-01 conservation and monotone absolute debt; ND-02 exact two-sided exponential growth theorem and phase-safe isolation; ND-03 sign prediction, conditional sign entropy and estimator-specific cost; ND-04 finite trace resource sufficient/conditional converse; ND-05 conditional positive diffusion and record entropy; ND-06 unconditional fixed-address positive fading asymptotic; ND-07 authentic-source radius/phase rectangle and amplification cap; ND-08 anchor sensitivity; ND-09 source-side generating contour criterion. Refuted: closed total signed mass implies positivity; fixed-address fading implies global passivity; a finite selected Fourier phase cannot cancel; a positive observer law always certifies the completed sign. Open: derive a subexponential whole-system absolute-charge bound or a single finite-resource realization from the authenticated prime/Gamma/pole carrier without presupposing positivity; improve actual all-depth source analysis rather than adding synthetic damping. The next probe is to combine RR's exact carry-renewal logarithmic difference with ND-09's accessible v-domain, retaining the all-lag source phase and explicit resource cost. The user's Oily-Macaroni intuition now has an exact signed-resource discriminator; we do not identify the scalar lambda-gamma with D_m or claim a physical second-law proof.

No full repository checkout, required provenance/root unit/observer/ordinal/Lean suites run in this turn. Hosted CI checked separately. No main/core/archive/canonical-ledger modifications, merges, tags, releases or other live branch edits.
