# IN-06–07 — A source-calibrated Fourier entropy detector and the ultraviolet preparation obstruction

## An exact finite complementary detector from actual chronological histograms

For the literal zero-seeded four-pole BBP cofactor v_n=floor(H_n frac U_n)/H_n of the proof spine, shell [B,2B), shared origin u, let q_j(u) be the equal chronological fraction of digit labels floor(16 {v_n+u}) equal to j. Set b=16 and e(q)=sum_j(q_j-1/b)^2. The canonical p_B is the integral of e(q(u)) over u. Prepare a coherent NONNEGATIVE square-root amplitude ket
    |q^1/2>=sum_j sqrt(q_j)|j>.
This is a specified preparation from an actual histogram, not the density diag(q), not the raw ordered-history ket, and not the Γ inverse-spectrum resource. Apply b-point DFT with matched phase to obtain a Fourier probability law r_k. The zero Fourier port has probability
    F=r_0=(sum sqrt(q_j))²/b.
Let d(q)=1-F be the nonzero port probability. Since sqrt(q_j)>=0, triangle inequality gives r_k<=r_0 for every k. Exactly:
    e(q)/4 <= d(q) <= b e(q).
Proof of lower: ||q-u_b||_2²<=||q-u_b||_1² <=4(1-F), since Cauchy–Schwarz applied to |sqrt(q)-sqrt(u_b)| |sqrt(q)+sqrt(u_b)| gives 4(1-F). For upper, d=(1+sqrt F)(1-sqrt F)<=2(1-sqrt F)=sum(sqrt(q_j)-1/sqrt b)^2 <= b e(q), using the rationalization denominator sqrt(q_j)+1/sqrt b>=1/sqrt b. Thus p_B/4<=mean d<=b p_B. The Fourier Shannon entropy obeys
    d <= -log(1-d) <= H(r) <= h_2(d)+d log(b-1),
since max r=r0 and splitting off the zero port gives the upper bound. By concavity of h_2, the same upper bound holds after replacing d by its mean. The lower bound gives mean H(r)>=p_B/4. It follows from the canonical primitive-tent equivalence that
    pi base-16 normal
       iff averaged d_B->0 on covering dyadic shells
       iff averaged Fourier entropy ->0.
This is the author's complementarity intuition in a precise source statistic: when the chronological digit marginal becomes maximally uniform, the coherently prepared conjugate receiver becomes sharp on the calibrated uniform mode. Conversely the locked input is a single record basis vector with a uniform conjugate spectrum. The finite dimension and continuous entropy justify the limits, not a claim of statistical sampling from arbitrary seeds. Maassen–Uffink also gives H(q)+H(r)>=log b. This is a new operational form of the existing criterion, not an asymptotic estimate.

Controls: diag(q) is an incoherent mixture and has uniform Fourier marginal for EVERY q; it fails this preparation contract. A coherent uniform q with an extra phase ramp exp(2pi i 3 j/b) has Fourier entropy zero at port 3, not the zero port; entropy-only equivalence requires the declared nonnegative phase preparation. Uniform digit cloud on the exact b-grid gives primitive p=0 even at finite aperture, and lock gives p=15/16; these are controls. No arbitrary amplitudes can be substituted for the equal chronological histogram. The preparation requires certified source acquisition, weights, square-root gate and its phase reference/uncomputation, not assumed free. Coherent state count compression may leave history records that must be included.

Replay: exact BigInt source to clock 127, shared-origin seam split. At common denominator H and t=b H u in [0,H), events occur at -b k_n mod H where v_n=k_n/H; within each interval histogram constant. Entropies and F invariant under cyclic permutation from u->u+1/b, so interval-weight mean is full origin mean. Exact rational e mean checked independently by pair tent. Numerical sqrt and DFT used only for finite entropy/overlap values, not rigorous interval bounds. Actual B=2,4,8,16,32,64. No fitted source. The new diagnostic does not control the selected limit or prove a physical detector's energy budget. In particular a common source law and arbitrarily good entropy observations do not give a proof by finite sampling.

## IN-07. Why the affine Berry coefficient cannot simply be read from the raw Green state

AN-55/56 already established positive kinetic energy and conditional preparation obstructions for inverse-spectrum Γ/circle resources. Here the first-moment problem is even more specific to our proposed curvature calibration. Let mu=sum_i w_i delta_(x_i), finite real probability, distinct sites after grouping; d=sum_i w_i²>0. Use authentic odd-denominator grid (so multiplication by b=16 is injective on its sites). For integer k>=1, Fourier power expands as diagonal d plus finitely many geometric cross terms. For x_i!=x_j the geometric partial sums are bounded in k. Therefore by summation by parts
    sum_(k<=L) |mu_hat(k)|²=d L+O_mu(1);
    sum_(k<=L) |mu_hat(k)|²/k=d log L+O_mu(1).
On multiples of b use T_b mu; injectivity keeps the same diagonal d. Subtracting them gives
    sum_(k<=L,b not|k) |mu_hat(k)|²/k
       =(1-1/b)d log L+O_mu(1),
and similarly the unweighted sum is (1-1/b)d L+O_mu(1). Constants here depend on the fixed cloud and need not be uniform in B. In particular every actual finite odd cofactor cloud has nonzero J_prim, since zero would annihilate all primitive powers and contradict the latter asymptotic.

For the positive primitive Green ket with coefficients mu_hat(k)/(sqrt(2) pi k), normalize its cutoff k<=L when nonzero. Its norm² tends to J_prim/2 with O(1/L) tail bound. Hence expectation of the dimensionless mode index is
    <k>_L = (1-1/b)d/(pi² J_prim) log L+O_mu(1),
and <k²>_L=(1-1/b)d/(pi² J_prim) L+O_mu(1) (O(1/L) denominator error paid). Thus not even the first momentum moment of the unsmoothed positive primitive atomic Green ray is finite. For angular circle momentum multiply index by 2pi. This proof uses the actual odd-denominator property, not a statement about every circle measure. A finite balanced even-denominator grid can have J_prim=0. The order of limits is at fixed B, then L->infinity, not a uniform estimate over growing shells. There is no exact continuous affine dilation K on these circle Fourier modes without a new representation. This is a warning about attempting to identify the mean generator of IN-03 with a native chiral packet: regularization and transported mode units, and an actual circle-to-affine intertwiner, must be paid before finite beta can be claimed.

Gedanken experiments: pin a narrow log-scale wavepacket versus a broad one, compare gamma state with its reflected coherent pair and incoherent mixture; vary h0 and phase units without altering probabilities; compare the two 15/17 classical ports with a noncommuting Weyl pair; compare exact pinned Γ suffix, retained quantum memory and inaccessible suffix. Test equal and opposite chirality means (ordinary signed commutator vanishes, log-|P| remains canonical). For arithmetic, compare actual cofactor/lock and correct/wrong phase preparation, finite resolution and rising spectral cutoff. Demand an independent native transducer that realizes the source amplitude, phase and bounded physical action on one cofinal trajectory. Only then combine IN-04 stress with AN-22/PP-04 budgets and the selected entropy condition. Uncertainty alone holds for the false friend too. TARGET PS remains OPEN.