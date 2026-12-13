# VG-06–07 — CUCC relative vacuum information and the price of source selection

## VG-06. Two marginally white frames, one actual coupling (PROVED LOCAL)

Use VG-03, sample a marked clock N uniformly in I_B=[B,2B), and at that clock use independent conditional vacuum continuation to obtain u uniform on the local interval coordinate. Then v={u+x_N} where x_N={U_N}. Both u and v are Haar, individually independent of N. If fresh independent u_n are used at all clocks, each of the two sequences separately is iid Haar, for ANY deterministic phase tape. They are not two jointly independent sequences. Conditioning on the clock retains the deterministic displacement, while averaging over it yields joint law λ_B on T².

For any integer a,c, integrating e(a u+c v) in u gives

    λhat_B(a,c)=0 if a+c≠0;
    λhat_B(−c,c)=B^-1 sum_{n∈I_B} e(c x_n).

Thus marginal whiteness is exact at every shell, while asymptotic product-Haar joint law is equivalent to actual selected phase equidistribution. At fixed finite B the joint continuous law lies on at most B diagonal translates, singular w.r.t. product Haar. In particular it has infinite continuous mutual information, even for a tape that is normal in the limit. Do not swap the fixed-B fine-aperture and large-B limits.

### Exact one-digit information = canonical primitive energy

Let D=floor(b v), and for u=t define p_j(t)=B^-1 sum_n 1_{floor(b{t+x_n})=j}. Then D is uniform, and joint density relative to Haar(u)×uniform(D) is b p_j(t). Set

    X_B=b ∫ sum_j (p_j(t)−1/b)^2 dt = b∫sum_j p_j(t)^2 dt−1.

For any two phase marks x,y the measure of shared origins giving the same output digit equals (1−b||x−y||)_+ (short circular distance, b≥2). This follows by intersecting intervals of length 1/b and summing the b translates; boundaries have measure zero. Expanding the histogram square therefore gives exactly

    X_B=b B^-2 sum_{n,m} (1−b||x_n−x_m||)_+−1.                 (VG6a)

This is A_w(1) of the canonical proof spine, not a new unrelated Green observable. Fourier coefficient computation of the width-1/b interval (or convolution of its indicator with its reflection) yields

    X_B=sum_{h≠0,b∤h} sinc²(π h/b) |B^-1 sum_n e(h x_n)|².

The constant Fourier contribution is removed and divisible nonzero frequencies vanish. Coefficients are nonnegative, summable, strictly positive on each fixed primitive frequency. This is also uniformly comparable to IN-08's primitive inverse-Laplacian energy on the same chronological aperture (sin²(π/b)≤sin²(πh/b)≤1 for b∤h).

Write I_B^vac=I(u;D)=∫ KL(p(t)||unif_b)dt in nats, with the clock marginalized. Log t≤t−1 gives KL≤χ²; Pinsker gives KL≥(1/2)||p−unif||_1²≥(1/2)||p−unif||_2². Therefore

    X_B/(2b)≤I_B^vac≤X_B.                                      (VG6b)

So canonical TARGET PS, expressed through its fixed-width actual cloud criterion, is exactly the problem of proving asymptotic independence of one output digit and the continuous vacuum coordinate of the other frame. This equivalence is inherited in substance from the translated tent criterion; the concrete source-coupled experiment and explicit information/finite-aperture transport are the extension. It makes the author's "distributionally noise" requirement a single precise relative measurement, while individual noise statistics are already exact.

Completion transport: for z_n={b^n α}, ||z_n−x_n||≤δ_B=(8B+1)^−2. The tent in VG6a with factor b is b²-Lipschitz on the circle. Hence raw vs completed X_B differ by ≤2b² δ_B, including seams. No phase edits or erased clocks. For completed phases every fixed nonzero h has chronological shift relation h=b^j r, b∤r; its shell amplitude differs from the primitive amplitude by at most 2j/B. Therefore X_B→0 on every integer shell iff every fixed nonzero completed Weyl amplitude tends to zero (converse dominated convergence). Shell-to-prefix decomposition, up to negligible rounding endpoints, and Weyl give base-16 normality of π, as in the main proof spine. No bound X_B→0 is proved. A uniform b-grid has X_B=0 even though nonuniform on the circle; the actual orbit shift law, and the order of limits, are necessary.

### Finite FPGA readout and capacity

Let A_m=floor(m u), m≥b, and let X_(m,b) be the Pearson chi-square of the exact joint finite table of (A_m,D) against uniform product. Since both marginals uniform,

    X_(m,b)=mb sum_{a,j} P(A_m=a,D=j)^2−1.

Conditional expectation of p(t) onto the input m-cell partition is an orthogonal projection P. By Pythagoras,

    0≤X_B−X_(m,b)=b∫||p−P p||_2²≤b²/(2m).                    (VG6c)

For the upper bound, p is the average of one-hot digit vectors f_n(t). Jensen gives ∫||p−P p||²≤average_n ∫||f_n−P f_n||². Each f_n changes only at b translated cut points, so at most b input cells have internal boundaries; their total measure≤b/m. For m≥b each such cell has at most one interior boundary and mixes at most two distinct vectors, variance 1−[q²+(1−q)²]≤1/2. This proves the uniform bound, even with coincident or endpoint-aligned cuts. Exact finite joint probabilities are rational for actual raw phases and rational apertures. This is the readout algorithm in cucc_vacuum.py; validation compares the continuous tent with an independent origin-cell integration and the exact finite table.

At arbitrary output resolution q, D_q=floor(q v) is uniform. For any fixed u, its conditional support has at most B values (one per clock), giving

    I(u;D_q)≥max(0,log q−log B).

If instead A_q=floor(q u), each fixed A_q and clock allow at most two D_q cells; H(D_q|A_q)≤log B+log 2. Thus I(A_q;D_q)≥max(0,log q−log B−log 2). These are capacity bounds independent of normality, distinct from DFU's actual suffix filtration. Fine relative information cannot vanish at q≫B, even for truly normal tapes. The limit must first fix the measurement aperture or pay its growth. Do not interpret this as physical horizon entropy.

## VG-07. Entropy-budget transfer on the actual activated rails (PROVED LOCAL conditional; selection debt remains OPEN)

The following generic lemma requires no independence of individual summands. Let Q be a comparison law, F a complex observable |F|≤1 with E_Q|F|²≤1/s, s>1. For any selection law P≪Q with relative entropy D=KL(P||Q) in nats and ε=s^-1/4, Markov gives Q(|F|≥ε)≤s^-1/2. For any event of Q-mass q and P-mass p, log-sum gives

    D≥p log(p/q)+(1−p)log((1−p)/(1−q))≥p log(1/q)−log 2.

Hence

    E_P |F| ≤ s^-1/4 + 2(D+log 2)/log s.                     (VG7a)

In particular D=o(log s) suffices for vanishing selected-law mean absolute amplitude. This is a weaker requirement than a uniformly bounded L² likelihood and can be useful even for concentrated comparison distributions; it does not imply control at a specified point with unbounded entropy cost.

Applications: under a Haar random seed α, the B distinct Fourier characters e(h b^n α) are orthogonal and the shell average has second moment 1/B (SU-04); use s=B. Under CIRCUITUS CI-04, the activated square-prime characters χ_{α_n}(u) are distinct, orthogonal over the finite additive Galois bank A of the actual source, with any other units frozen. For F(u)=s^-1 sum_{n∈J} z_n χ_{α_n}(u), s=|J| and actual unit phases z_n, E_Q|F|²=1/s. Thus a source-bound choice P with entropy o(log s) and proved E_P|F(u)−F(0)|→0 would yield the desired selected cancellation, via triangle inequality. The selected embedding u=0 itself has entropy log|A|≥log s. This is a conditional transport target, not a construction of such P.

There is a sharp-order obstacle to the naive phasewise version. Put G(u)=s^-1 sum χ_{α_n}(u); its comparison second moment is 1/s by orthogonality. If a P is required to preserve individual relative phases in mean square, namely

    E_P[s^-1 sum_n |χ_{α_n}(u)−1|²]=o(1),

then E_P Re G→1. Since Re G≤1, P(|G|≥1/2)→1, while Q(|G|≥1/2)≤4/s. Binary log-sum gives D≥(1−o(1))log s. This rules out combining sublogarithmic entropy with near-identity phase preservation of almost all rails by that generic method. It is sharp in order: on the cyclic group of s elements with all s characters and constant coefficients, G=1_{u=0}, and the selected point costs log s. Such constant phase alignment is a hostile comparison, not a claim about the actual z_n. The needed witness must exploit signed AGGREGATE phase alignment or a different source-specific arithmetic estimate, not try to preserve every rail under cheap randomization. This complements CI-05's exact L² evaluation norm, and FD-10's coverage audit. No independent selected-cancellation proof imported from Galois orthogonality.
