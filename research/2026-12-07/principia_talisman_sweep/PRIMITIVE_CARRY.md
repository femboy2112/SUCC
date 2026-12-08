# PS-01–05 — Origin-integrated primitive carry and the shortest signed distant-pair gate

Parent #747 at a156c9bc40da0cfd4160c99a939104c230eb7072. Read #741 PRIMITIVE_COLLISIONS and ARC_DISCREPANCY at 5a629e0e50b5da87720dfe67ab8cb5cd7078d75c: its primitive projection and fixed-width normality equivalence are explicit donors, NOT new independent discoveries. This packet composes that exact instrument with #746 TA-2/3 and #747 LC-04–07, and supplies a seam-free transport and masked fast sweep. The actual selected signed upper bound remains OPEN.

## PS-01. Exact identity of the two observation charts

Use b=16, original zero seed U_0=0, U_n=b U_(n-1)+r_P(n), x_n=frac U_n on B<=n<2B, completed z_n=frac(b^n pi/16). This is a one-clock shift relative to #741/#743's U_(n+1), harmless after explicitly paying endpoint shifts. From the genuine two-chart null tape and local supports, #747 gives the common history lattice
    H_n=lcm(3, odd integers <=2n-1),
    x_n=a_n+v_n, v_n=k_n/H_n, 0<=a_n<1/H_n,
    k_n=[b(H_n/H_(n-1)) k_(n-1)+c_n]_(H_n),
    c_n=H_n(b a_(n-1)+gamma_n-a_n) in Z.
Gamma here is the local null-transduced forcing gamma_n of LC-02 (not the Gamma function). All offsets and the literal seed are retained. In the following finite experiment the cofactor is computed from the authentic P replay and H_n; the separate proof of its null-tape authentication is inherited from LC-02/04.

For an arbitrary cloud z=(z_n) and common origin u in T, let lambda be its uniform empirical measure. Write J_m(lambda)=m sum_(j=0)^(m-1) lambda([j/m,(j+1)/m))². Parent HB-05/TA-05 gives the centered predecessor energy
    E_z(q;u)=J_(bq)(tau_u lambda)-J_q((T_b)_*tau_u lambda)
where T_b(x)=bx mod1 and tau_u is translation. This identity is valid at every finite resolution, without stationarity, including q=1. A bin equality in the future coordinate is NOT equality at the next raw BBP clock.

Define the periodic function F_1=1 and for integer m>=2,
    F_m(t)=m (1-m ||t||_T)_+.
A uniform origin gives two points in the same m-bin with probability (1-m||t||)_+ for m>=2; for m=1 this probability is one. This follows by measuring the overlap of translated half-open intervals; endpoints form a null set. Also b*u is uniform. Hence
    A_z(q):=int_T E_z(q;u)du
       = B^-2 sum_(n,l) K_q(z_n-z_l),
    K_q(t)=F_(bq)(t)-F_q(bt).                         (PS-1)
More generally integrating the corresponding two signed pair kernels over ANY fixed mask of ordered pairs gives exactly the same formula restricted to that mask. No claim of positivity for a masked sum.

For m>=2 the Fourier coefficient of F_m is sinc²(pi h/m), by the autocorrelation of the interval of length 1/m; for m=1 the same coefficient formula applies (only h=0 survives). Thus
    Khat_q(h)=sinc²(pi h/(bq)) if b does NOT divide h,
              0 otherwise.
The second term cancels exactly the b-divisible modes, including zero. Absolute convergence of these coefficients follows from O_m(h^-2). Consequently A_z(q)>=0, |K_q(t)|<=K_q(0)=(b-1)q. It is exactly #741's A_B(M) with M=bq, applied to the declared cloud and clock index. It is not a new independent normality criterion. The new identification is the exact origin average of the TA predecessor branch observer, and its use with the history cofactor.

For q_j=b^j, integrate TA-3 on a fixed mask S of ordered clock pairs; the result is B^-2 sum_S (K_(q_(j+1))-K_(q_j))(z_n-z_l). All grades therefore telescope on the SAME mask:
    sum_(j<J) int I_j^S(u) du
       = A_z^S(q_J)-A_z^S(1).                       (PS-2)
Here A_z^S denotes the signed kernel sum with normalization B^-2, not renormalization by |S|. The full-cloud differences are nonnegative by TA-2 (also sinc²(pi h/(b²q))>=sinc²(pi h/(bq)), from |sin(bx)|<=b|sin x|). Masked differences need not be nonnegative. The whole refinement tower can be evaluated by two endpoints instead of enumerating its grades.

## PS-02. Uniform seam-free source transport

F_m is m²-Lipschitz in circular distance for m>=2, F_1 is constant. Hence K_q is at most (b²+b)q²-Lipschitz. If paired clouds differ by at most delta per clock in circular distance, the differences of their primitive energies, and of ANY common masked energy, are at most
    2(b²+b)q² delta.                                 (PS-3)
This follows termwise, using at most B² ordered pairs. Unlike an exceptional-origin union bound this does not multiply by B. In particular x vs v costs <=2(b²+b)q²/H_B. The authentic positive tail gives T_n<=r_P(n+1)/15<=1/(8n+1)² by LC-02's positive star split, so x vs completed z costs <=2(b²+b)q²/(8B+1)². All limits here are for the authentic chronology, not alternative seeds. There is no assumption of identical real bins, no conditioning on the exact clock label, and no need to select a good origin. For q<=B^alpha, alpha<1, both costs vanish, using the inherited log H_B=(2+o(1))B. The old common accumulated envelope G_n is not substituted for H_n.

## PS-03. A fixed-width distant-pair equivalence, and a growing-scale amplification route

Partition [B,2B) into #747's common-history prime birth blocks, starting a new block at each t>B with 2t-1 prime. Include the initial prefix and final partial block. Let M_B be the maximal size, K a nonnegative integer and S_B={ordered (n,l): |block(n)-block(l)|>K}. Define
    L_B(q)=A_v^(S_B)(q).
The omitted pair set has at most B(2K+1)M_B ordered pairs. Therefore
    |L_B(q)-A_v(q)| <= (b-1)q(2K+1) M_B/B.            (PS-4)
PNT gives M_B=o(B); hence for fixed q=1 any K_B->infinity with K_B M_B/B->0 suffices (e.g. floor(sqrt(B/M_B))). For a quantitative version inherit #747 LC-06's Baker–Harman–Pintz theorem (prime gaps O(x^0.525), DOI 10.1112/plms/83.3.532), giving M_B=O(B^(21/40)). With K=floor(B^1/5) the error at q=1 is O(B^-11/40). At q_J=b^floor((1/5)log_b B) it is O(B^-3/40).

**Fixed-width theorem.** Pi is base-16 normal iff L_B(1)->0 on all integer shells. Equivalently limsup L_B(1)<=0. Proof: PS-3/4 make L_B(1)=A_z(1)+o(1). A_z is nonnegative. For each primitive frequency h (b does not divide h), its sinc²(pi h/b)>0 so A_z(1)->0 forces its Weyl average to vanish. Each other nonzero h equals b^a times a primitive h0, with fixed a. The actual completed chronology has z_(n+a)=T_b^a z_n; the shifted shell average differs by at most 2a/B. Thus all fixed nonzero harmonics vanish, giving normality by Weyl and subdivision into geometrically decreasing shells. Conversely normality forces each fixed harmonic to vanish and dominated convergence of the summable coefficients gives A_z(1)->0. This reuses the fixed-width mechanism of #741 with the new authenticated cofactor/mask/transport. It is not a new proof of normality.

At q=q_J, LC-05/07 already establish a polynomial lower bound on the entire TA energy for each origin under any persistent primitive witness. Integrate that uniform lower bound and use PS-2/4. On a witnessing subsequence with amplitude epsilon as in LC-07,
    L_B(q_J) >= B^(13 epsilon²/(240 log b)-o(1)).
The same bound holds for L_B(q_J)-L_B(1), since L_B(1) is bounded. The source-specific subpolynomial upper bound of LC-07 therefore remains a valid sufficient route, but fixed-width L_B(1) is the preferred simpler exact equivalence. If a proof uses the growing bank, its coefficient/transport costs must still be paid. We make no claim that normality entails the prescribed moving-scale upper bound.

## PS-04. The final selected carry expression

For n<l, unroll LC-04's integer recurrence at its authentic seed:
    R_(n,l) = [(b^(l-n)-1)(H_l/H_n) k_n
               + sum_(t=n+1)^l b^(l-t)(H_l/H_t)c_t]_(H_l).
This is exactly H_l(v_l-v_n) modulo H_l; every H_t divides H_l. Let d_(n,l)=min(R_(n,l),H_l-R_(n,l))/H_l. Then
    L_B(1)=B^-2 sum_(S_B) [b(1-b d_(n,l))_+-1],
with symmetry for reversed pairs. In particular the required long-range bound can be stated as
    sum_(S_B) (H_max - b min(R,H_max-R))_+/H_max
            <= |S_B|/b + o(B²),                       (TARGET PS)
where H_max is H at the later of the two clocks and R is the corresponding nonnegative residue. Nonnegativity of the full primitive energy and PS-4 pay the lower side. This is exactly a signed arithmetic bound on the original common-history carry, not an expectation over admissible residues. The far term is sometimes negative and sometimes positive on finite genuine fixtures; do not assume universal negativity.

This is the proposed canonical short proof spine for Main XXVII: source identity -> genuine tail -> local/chronological source authentication -> exact carry -> primitive fixed-width positivity -> paid near-block term -> TARGET PS -> Weyl. #748 TF-01–05 adds an orthogonal source-selection guard (all-order binary signatures and bounded fresh lattice height), not a proof of TARGET PS. Preserve its dependency and its low-height opposite-truth controls. A theorem which reconstructs a_n or c_n cannot itself imply the selected carry distribution. Neither a proof of the weaker R0/R1 nor a cross-radix clock isometry closes this gate. No real joint invariance under multiplication by 3/5 follows. Other valid paths remain indexed, not discarded.

## PS-05. Exact subquadratic pair evaluator on a common rational denominator

For a finite cloud of residues X_i in [0,D) representing z_i=X_i/D, and a fixed integer m>=2, the D-scaled tent sum at a center X with active multiset Y is
    sum_Y D F_m((Y-X)/D).
Put R=floor((D-1)/m). In the circularly tripled sorted coordinate array (Y-D,Y,Y+D), choose two disjoint intervals [X,X+R] and [X-R,X-1]. They include each active point with nonzero tent weight exactly once, including duplicates with their multiplicities; R<D/2. Let c_+,s_+ and c_-,s_- be counts and coordinate sums on these intervals. Then the scaled answer is
    m [D(c_++c_-)-m(s_+-X c_+ + X c_- - s_-)].        (PS-5)
For m=1 use D times active count. This is exact integer arithmetic. On the full cloud use all points as active. On the near-block mask use a sliding active set of all clocks in blocks [i-K,i+K]; each clock is inserted once, removed at most once, and queried once. Coordinate-compressed Fenwick trees of counts and coordinate sums give two interval queries in O(log B) tree operations, with multiplicities and seam wrap explicitly retained. Sorting and binary search also take O(B log B) comparisons/operations per fixed m. Repeat for m=bq on X and m=q on (b X mod D); subtract to obtain A and its near part, then subtract near from all for L_B(q). Evaluating the whole bank via PS-2 needs only q=1 and q=q_J. One can also compute all individual grades at additional cost O(J B log B) operations. These are integer-operation counts after the source/common-denominator replay, NOT bit-complexity bounds in log B. The exact integers may have O(B) bits; memory and source replay costs remain material.

The sweep is directly calibrated against explicit ordered pairs and an independent exact integration over all origin boundary events. For the latter use t=m*u mod1 in units of 1/D; a bin label changes only at D-(mX mod D), sort those exact integer endpoints, and integrate the piecewise-constant masked equality count. No numerical trigonometry or sampled approximation of origin is required. See VALIDATION.md. This makes larger selected carry probes practical while leaving TARGET PS as the mathematical obligation.

Status: PS-01–05 are paper deductions within the stated inherited source theorems, with exact finite calibration. No source-selected asymptotic distant bound, proof of pi normality, R0 or RH.

