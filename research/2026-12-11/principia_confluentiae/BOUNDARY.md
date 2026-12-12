# CF-04–06 — Vacuum boundary, FUCC transfer and the selected moment test

## CF-04. Sharp clock-bank repacking obstruction (PROVED LOCAL)

For an arbitrary event B of measure alpha on an atomless space with an equiprobable b^n-cell partition, write p_w=P(B|w), so sum p_w=b^n alpha. The unresolved conditional variance is
    ||1_B-E[1_B|F_n]||²=b^-n sum_w p_w(1-p_w).
Writing m=floor(b^n alpha), z={b^n alpha}, its minimum over conditional profiles is exactly b^-n z(1-z). Indeed if two coordinates lie in (0,1), transfer mass between them toward an endpoint to increase their sum of squares (or maximize the convex sum of squares at an extreme point). A minimizer has m ones, one z if z!=0, rest zero. Such a profile is realizable by atomlessness; for uniform [0,1] and radix cylinders the threshold B=[0,alpha) realizes it for all n. For z nonzero a minimum has exactly one partial cell. This proves minimality, not normality of the boundary.

Now use CF-01's **separate K bank**, F_n reads only the n clock digits, not auxiliary coin comparisons. Its event A has conditional profiles q_k on each cylinder with K=k<n and T_n on the all-zero cylinder. Every cell has positive probability <1, and maximum q0=r(1)/15=47/225. (q_k decreases, T_n is conditional average of q_k.) At n>=1 at least 15*16^(n-1) cells have q0. As alpha=pi/16<1/4, this is more than the m+1 cells needed for a packed event. Thus no measure-preserving automorphism mapping this clock partition to itself, even by arbitrary cell permutation, can turn A into a minimum-variance threshold profile. Conditional probabilities are simply permuted. Nor can a single such automorphism preserve the clock filtration at every depth while carrying A to a one-boundary threshold on the same bank.

**Exact cost in unchanged bank.** Let B vary over packed events of measure alpha in this partition (m full, one partial z, rest empty). Then P(A∩B)<=16^-n(m q0+min(z,q0)). Equality: select m full q0 cells and, if needed, another q0 cell; inside it take a subset of A of measure z*16^-n if z<=q0, or include A and fill the rest by atomlessness. Therefore
    min_B P(A △ B)=2alpha-2*16^-n(m q0+min(z,q0))
                   -> 2alpha(1-q0)=89pi/900.
This is a sharp mass-reassignment price for packing **while keeping the original clock bank**. It does not contradict CF-02, whose isomorphism can rearrange across bank cells. It is not a universal thermodynamic erasure cost. For the full fair-bit prefix of the #893 sampler (where comparison outcomes are gradually read), the conditional profile is different and may become nearly resolved. #893 proves an O(n)-cell full-bit boundary and exponentially vanishing unresolved variance, not this clock-only obstruction. Scope matters. Exact V8 checks on arbitrary rational threshold profiles, packing inverses and 256 small profile overlap optimizations accompany the analytic proof.

## CF-05. FUCC renormalized threshold transfer and signed Green ledger (PROVED LOCAL)

For z in [0,1), set f_z(x)=1_{[0,z)}(x)-z in L²(T,Haar). Let U_b f(x)=f(bx mod1), L_b=U_b* the averaging transfer
    (L_b f)(x)=b^-1 sum_(j=0..b-1) f((x+j)/b).
Counting the inverse branches below alpha yields, a.e. for any alpha∈[0,1),
    b^n L_b^n f_alpha=f_{z_n},  z_n={b^n alpha}.
Proof: write b^n alpha=m+z_n. For x∈(0,1) exactly m+1_{x<z_n} integers j=0,...,b^n-1 obey (x+j)/b^n<alpha. Subtract b^n alpha. Thus the renormalized vacuum threshold susceptibility has norm
    b^(2n)||L_b^n f_alpha||²=z_n(1-z_n).
Together with CF-04, this also equals b^n times minimal unresolved conditional variance at depth n. A fixed positive scalar susceptibility limit does not follow; the orbit is precisely the actual one. The transfer uses the true boundary alpha obtained by CF-02, not repeated independent resampling of alpha. Its identity is analytic; implementing a finite threshold may require more bits than accessible at a given clock.

Let I_B=[B,2B), g_0(x)=1/2-x (the centered mean of f_z over uniform z) and
    R_B=B^-1 sum_(n∈I_B) f_{z_n}-g_0.
For any finite phase law, <f_z,f_w>=min(z,w)-zw, <f_z,g_0>=z(1-z)/2, ||g_0||²=1/12. Expanding:
    ||R_B||² = (1/B²)sum_(n,m) [min(z_n,z_m)-z_n z_m]
                  -(1/B)sum_n z_n(1-z_n)+1/12
              = (1/(2B²))sum_(n,m) B_2({z_n-z_m}),
where B_2(t)=t²-t+1/6. The second equality follows by ordering z,w and expanding. This is exactly the full inverse-Laplacian energy in INSTRUCTIONIS IN-08, with its specified normalization: Fourier coefficient of f_z at nonzero k is (1-exp(-2pi i k z))/(2pi i k), that of g_0 is 1/(2pi i k). Hence
    ||R_B||²=(1/(4pi²))sum_(k!=0)|W_B(k)|²/k²,
    ||P_b R_B||²=(1/(4pi²))sum_(b does not divide k)|W_B(k)|²/k²,
    P_b=I-U_b L_b.
The latter is primitive FUCC Green energy. L_b g_0=g_0/b, and ||P_b R_B||²=||R_B||²-||L_b R_B||². On the completed orbit, L_b R_B is 1/b times the same centered mean on [B+1,2B+1); on a raw arbitrary law, it is 1/b times the centered mean of the pushed-forward phase law. Normality iff this primitive energy tends to zero on every integer shell: necessity dominated convergence in summable k^-2, sufficiency control each fixed primitive Weyl mode, then any divisible mode by a fixed chronological shift, then prefix by shell decomposition. This is a new threshold-event realization of an existing normality criterion, not a claimed improvement of selected cancellation. The cyclic-vector series sum_(n>=0) q^n b^n L_b^n f_alpha converges in L² for |q|<1 (norm of each renormalized term <=1/2); do not claim a bounded full operator resolvent (I-q b L_b)^-1 for that whole disk.

Actual raw BBP phases x_n={U_n}, completed z_n={U_n+T_n}. For any a,c, ||f_a-f_c||²=d(1-d) with d={a-c}, by the same covariance expansion. Thus ||f_{x_n}-f_{z_n}||²=T_n(1-T_n) exactly for the actual 0<T_n<1, even across wrap. Consequently the norm difference of the raw and completed R_B (also after the primitive projector) is <= B^-1 sum sqrt(T_n) <=1/(8B+1) by CF-03. This supplies an explicit source transport error, not selected cancellation. V8 and independent Python compute the rational raw R_B energy by independent covariance/Bernoulli kernel and piecewise integral algorithms for B=2..64; both agree at displayed precision, and each implementation separately verifies exact identities. Independent Machin enclosure certifies actual completed carries through n=128 and their source interval containment.

## CF-06. Normality as the full scalar vacuum-variance law (PROVED LOCAL equivalence)

Let Y(z)=4 z(1-z)∈[0,1], continuous as a periodic function, and Y_n=4 b^(2n)||L_b^n f_alpha||²=Y(z_n). Uniform Haar reference has moments
    m_k=integral_0^1 [4z(1-z)]^k dz=4^k(k!)²/(2k+1)!  (k>=0).
The identity follows by the beta integral (or repeated integration by parts). Then **alpha is base-b normal iff** for every fixed k>=1, B^-1 sum_(n∈I_B) Y_n^k -> m_k. Equivalently the single nonnegative aggregate sum_(k>=1) 2^-k (mean Y^k-m_k)^2 tends to zero, by summability/dominated convergence and nonnegativity. The full distribution of this symmetric scalar vacuum susceptibility suffices because the underlying deterministic chronology is the radix orbit. It does not by itself identify every arbitrary phase law.

Proof: normality implies all continuous test averages. Conversely cos(2pi h z)=(-1)^h cos(pi h sqrt(1-Y(z))) for any integer h. Moment convergence yields vanishing of every nonzero real Weyl mode by polynomial approximation of this cosine. More explicitly, truncate its Taylor series in (1-Y) at degree M. Uniform remainder <=(pi |h|)^(2M+2)/(2M+2)!, using even cosine Taylor with the odd term zero. If Δ_k denotes moment error on the shell and Δ_0=0, then
    |Re W_B(h)| <= sum_(j=0..M) (pi |h|)^(2j)/(2j)! * sum_(k=0..j) binom(j,k)|Δ_k|
                         + 2(pi |h|)^(2M+2)/(2M+2)!.
First choose M then large B. Imaginary mode control uses the actual radix relation: for J>=1, G(x)=J^-1 sum_(i=0..J-1) sin(2pi h b^i x). Endpoint shift gives |Im W_B(h)-mean G(z_n)|<=(J-1)/B. If all real modes at 1<=k<=2|h|b^(J-1) have magnitude <=ε on this shell, expand G² using sin A sin B=(cos(A-B)-cos(A+B))/2. Diagonal contributes 1/(2J); all nonzero cosine terms together have absolute contribution <=ε. Jensen/Cauchy–Schwarz gives
    |Im W_B(h)| <= (J-1)/B + sqrt(1/(2J)+ε).
Fix J then B→∞ then J→∞. Thus all Weyl modes vanish, prefix Weyl follows, normality by Weyl. This quantitatively prices finite moment-to-phase transfer. An alternative qualitative proof: any weak shell limit μ is invariant under multiplication by b by endpoint discrepancy, and vanishing cosines gives (μ+reflected μ)/2=Haar. Hence μ absolutely continuous, invariant, and equals Haar (Fourier Riemann–Lebesgue plus invariance). The quantitative proof does not require invoking that additional fact.

For actual raw BBP Y(x_n), Y is 4-Lipschitz in circle distance, powers on [0,1] are k-Lipschitz, hence moment error from completion <=4k/[(8B+1)(8B+2)] on shell. This makes CF-06 an exact rational raw source target: prove all fixed moments tend to explicit rational beta moments. It is equivalent in strength to selected normality, not an unconditional estimate of those moments.

**Scalar-energy false friend.** In base 16, μ=(37/112)δ_0+(75/112)δ_(7/15) is invariant (both points fixed by multiplication by 16) and has mean Y exactly 2/3, the Haar mean, because Y(7/15)=224/225. Its second moment is (75/112)(224/225)^2≠8/15, and it is not Haar. It is realized as the empirical limiting phase law of a deterministic tape: concatenate rounds consisting of 37r zeros followed by 75r sevens for r=1,2,... . For every fixed block length the fraction touching a boundary is O(r)/(sum_{j<=r}112j)→0; a partial round has length O(r) versus preceding O(r²); hence limiting block and phase laws are the stated mixture. It has positive density of only two symbols and is nonnormal, despite exactly the right limiting scalar vacuum mean. This also illustrates that an invariant limit can be nonergodic. The prior #893 exact shadow is stronger for matching the literal initial arithmetic forces; do not confuse these controls.

Next discriminator: using the source-derived carry recurrence and #893 sparse unresolved prefix boundary, establish quantitative control of a growing, independently fixed finite moment bank or a signed primitive projection. The beta/Gamma limit of CF-03 pertains to a different conditional variable. It cannot be inserted in CF-06 without a justified map of its chronology and law.
