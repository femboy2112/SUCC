# DC-06/07 — latent signal information cost and a normality-sufficient arithmetic target

This is a quantitative bridge to the existing ACTIO/HARMONICA route. It uses the original zero-seeded BBP return, not counterfactual phase mixtures. See CONVOLUTION.md and FOURIER.md. All entropies are natural logarithms on a finite uniform sample of actual chronological indices.

## DC-06. A growing real resolution with conditional entropy nearly maximal

Fix d=16, theta=1/16, fixed address M=36 (a=2,c=0; or use fixed a,c while changing constants). In the original stride-four residue-zero shell I_B, retain n mod36 as part of Lambda, plus the plateau and all three Z_p, with bad starts singleton. Every relevant class n mod36 lies in I_B; uniform bounds from DC-04 therefore combine by their actual sample weights. The theorem for fixed a,c follows directly from the same proof, or the stated power exponents with fixed multiplicative constants. For each p, DC-4 is uniform for all 1<=|h|<=B^(1/8).

Let d_Lambda be the interval discrepancy of the conditional empirical law of X_p. The classical Erdős–Turán inequality gives
    d_Lambda <= C[1/(H+1)+sum_(h=1)^H |E[e(h X_p)|Lambda]|/h].
Take H=floor(B^(1/8)), average, and use DC-4:
    E d_Lambda=O(B^-1/8+B^-1/4 log^2 B).
(Reference: Kuipers–Niederreiter, Uniform Distribution of Sequences, discrepancy chapter; the measure version is also the standard Erdős–Turán Fourier inequality.) Fix b=16^4 and m=floor(log_b(B)/16); q=b^m. Define bin variables
    A=floor(q X_p), S=floor(q Y_p), C=floor(q V_n).
The conditional bin TV distance of A from uniform is at most (q/2)d_Lambda. Its average t_B is O(B^-1/16+B^-3/16 log^2 B). For finite distributions a coupling with uniform with mismatch probability t bounds entropy loss by h_2(t)+t log q, where h_2 is binary entropy. Jensen gives the averaged loss bound h_2(t_B)+t_B log q=o(1) (for large B use the monotonically increasing bound near zero). Therefore
    H(A|Lambda) >= log q-o(1).                        (DC-8)
This is conditional entropy in actual growing leading REAL bins of the deep carrier, despite knowing the low mantissas and time/plateau labels. It is not the corresponding entropy statement for V_n. No numerical approximation to the deep mantissa enters the paper theorem.

## DC-07. What the residual must encode to defeat the carrier

Because V_n=frac(X_p+Y_p), the exact bin carry is
    C=[A+S+c]_q, c in {0,1}.
Given C,S, A has at most two possible labels. The entropy chain rule consequently gives
    H(C|Lambda) >= H(A|S,Lambda)-log 2
                 = H(A|Lambda)-I(A;S|Lambda)-log 2.
Thus
    log q-H(C) <= I(A;S|Lambda)+log 2+o(1).            (DC-9)
No independence assumption. The information that can suppress the deep carrier is the residual's conditional mutual information with its REAL leading bins. Marginal entropy of either factor does not pay it. The bin carry costs at most one bit here; it is not deleted from the arithmetic recurrence. The exact signed product also decomposes as E[f g]=E[E(f|Lambda)E(g|Lambda)]+E[Cov_bilinear(f,g|Lambda)], where Cov_bilinear uses no conjugation; the first term is bounded by DC-4 and the second is the genuinely signed residual coupling.

Transport the raw return to R_n=frac((16^d-1)16^n pi/16) using the inherited SQ-08 O_d(B^-3) tail. Since q=O(B^(1/16)), the two q-bin labels differ by at most one circular bin for large B. Each raw label allows at most three completed labels and conversely, so the entropy difference is <=log 3. Put D_m=m log b-H(floor(q R_n)) in the same stride-four sample. DC-9 yields
    D_m <= I(A;S|Lambda)+log 6+o(1).                  (DC-10)
This avoids assuming absence of bin seams. It is a sufficient information-capacity bound at a slower depth than the original HARMONICA mesh. It does not assert it implies the stronger prescribed HARMONICA moving-resolution condition.

For fixed k<=m, the inherited AC-07 subadditivity and chronological shift argument gives
    D_m >= floor(m/k)(D_k-e_(B,k)),
    e_(B,k)=h_2(m/N)+(m/N) k log b ->0.
The needed chronological relation R_(n+4)=b R_n is exact, and the finite k-word distributions for shifted starting indices differ by TV <=m/N. No independence of successive word blocks. In particular, the new sufficient selected arithmetic target, for ANY ONE of p=5,37,73, is
    I(floor(q X_p); floor(q Y_p) | Lambda)=o(log B)
               as B->infinity on ALL integer shells.   (TARGET DC)
It forces each fixed D_k to zero and hence the actual stride-four completed return laws to Haar, giving base-16 normality of pi by the inherited SQ-07/UD-08 and ordinary radix/rational-affine normality transport. This is a sufficient gate, not claimed necessary and not yet established. The endpoint entropy argument is the same logical amplification from ACTIO, now with a proven nearly maximal conditional carrier entropy replacing an unknown pair-count estimate.

Conversely if pi is nonnormal, a fixed k has persistent D_k>=delta>0 along an infinite witnessing shell subsequence. (Otherwise all fixed cylinder frequencies on the shells converge to uniform and the inherited normality equivalence applies.) Then for EACH of the three possible deep carriers
    liminf I(A;S|Lambda)/log B >= delta/(16 k log b)
on that subsequence. Indeed m/log B tends to 1/(16 log b), and DC-10 and AC-07 give the lower bound. A persistent arithmetic defect requires positive-rate residual information about an independently delimited but NOT probabilistically independent carrier. This is a theorem about how much information must survive the specified projection, not an entropy proof that the source cannot supply it.

Controls: a uniform grid X, Y=-X yields I=log q and fully locked output; a constant residual has I=0; taking Y=X on a continuous uniform carrier gives uniform 2X with I=log q for matching bin labels. Therefore TARGET DC is sufficient but not necessary in general, and mutual information is not a truth score or a substitute for the signed product. Finite empirical I can also be inflated by sparse occupancy when the label bank is large. signal_probe.js reports actual finite certified-bin histogram diagnostics but makes no asymptotic statistical inference.

## Next discriminating arithmetic move

The residual has a known source representation, not a free random noise model: it is the exact complement to the p-primary projection of a denominator-filtered convolution, and each next valuation level is another instance of DC-01. Use the actual four signed poles, cutoff covariance under odd decimation (SL-03), and MV-03/04's exclusive/common mantissa and winding ledger to bound the residual's signed spectral alignment (DC-5/7) or its conditional information rate (TARGET DC). Any bound must survive the synthetic lock and the inherited changed-source protected-place rivals, which show why local uniformity and compatible tacks alone cannot decide it. We have proved carrier-side estimates; the source-selected residual coupling is OPEN. Do not treat the new criterion as a proof of pi normality or RH.
