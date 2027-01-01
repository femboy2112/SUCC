# PRINCIPIA ANCORAE CAUSALIS
## Original-zero anchor rigidity and complementary angular renewal coercivity
2027-01-01 — SUCC / FUCC / CUCC. Research packet, not a promotion of RO-R or OT-08.

### 0. Dependency and boundary

Base main inspected at 16ba82a97f33b4ef6ca92f54116008b558125583. This packet continues the local Principia intake (draft PR #1252, predecessor 9659fe8e3b3ba9672ac19a772597b3da9bdf1cd4) and specifically its PRINCIPIA INCIDIENTIAE TRANSVERSALIS (IT-01–07), COERCIVITATIS TRANSVERSALIS, MODULATIONIS ELLIPTICAE and INVARIANTIAE CAUSALIS. Upstream Gamma/Talisman/RO-R/OT-08 supply the signed complementary C/D decomposition, chronological cell atlas, two-stage bank, paid diagonal and fixed-source selection problem. No theorem in this packet promotes a projective separation or finite arithmetic test to a uniform density theorem.

The previous exact projective decoder recovers cross-birth lag from prime rays; it cannot distinguish a wrong historical-grid entry with the same force tape and primitive rays. We now independently determine the **unwrapped original-zero entry** on its entire historical conductor, then use its reflected component to exclude persistent angular return cylinders. The novel edge is a source-sensitive certificate, not another prime-bank rank. It is classical rational approximation attached to the native signed Gamma atoms; no new irrationality measure of pi or log 2 is claimed.

### AC-01. Complete the original-zero rail, before projecting (proved)

Use clocks n>=1 with original U_0=A_0=0 and forces

    r_S(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
    r_A(n)=-2/(8n-6)-1/(8n-4)-1/[2(8n-2)]-1/[4(8n)]
    U_n=16 U_(n-1)+r_S(n), A_n=16 A_(n-1)+r_A(n).
    C=A, D_lane=U-A, V=U+4A.

To avoid confusing D_lane with a conductor, denote the latter by d. The exact phase projection comes *after* these recurrences. For aligned words, q_S=floor(M U), q_C=floor(M A), q_D=floor(M(U-A)), epsilon=q_S-q_C-q_D in {0,1}. Its impulse is epsilon_n-16 epsilon_(n-1). A K-prefix is floor(K A) modulo K, not an identification with the K low bits of an M-prefix. All floors are signed, including negative A.

Let

    R_A(x)=-x/[4(2-x^2)],
    R_S(x)=(1-x)/[(2-x^2)(x^2-2x+2)],
    T_i(n)=int_0^1 x^(8n) R_i(x) dx.

The force is 16 T_i(n-1)-T_i(n); polynomial division verifies this directly. The reflected factor follows from (16-x^8)/(2-x^2)=8+4x^2+2x^4+x^6. For the scalar factor,

    R_S(x)=-x/[4(2-x^2)] + (2-x)/[4((x-1)^2+1)].

Hence T_A(0)=-log(2)/8 and T_S(0)=pi/16 by elementary integration; the log terms in T_S cancel. Exact completed rails are therefore

    X_n=U_n+T_S(n)=16^(n-1) pi,
    Y_n=A_n+T_A(n)=-2^(4n-3) log(2)  (n>=1).

These are forced by original zero, not freely chosen homogeneous modes. At a wrong entry with offsets e_U,e_A the completed rails gain 16^(n-B)(e_U,e_A) on n>=B. The signed tails do not change. This is the missing horizontal coordinate in the projective chart.

### AC-02. Positive integral anchor certificate (proved)

For k>=1 put

    I_k=int_0^1 [x(1-x)]^k/(1+x)^(k+1) dx,
    d_k=lcm(1,...,k),
    A_k=[t^k]((-t^2+3t-2)^k)
       =sum_{i=0}^k binom(k,i)^2 2^i.

Here A_k in AC-02 denotes a coefficient, not the clock lane A_n. Substitute t=1+x. The Laurent term t^(-1) contributes A_k log 2. Every other coefficient integrates to a rational with denominator dividing d_k: for r>k the term is c_r (2^(r-k)-1)/(r-k), and for r<k the factor 2^(k-r) divides c_r because c_r comes from (t-1)^k(2-t)^k. Thus P_k,Q_k are explicitly constructible integers with

    Q_k=d_k A_k,  Q_k log 2 - P_k=d_k I_k >0.
    0 < log 2 - P_k/Q_k = I_k/A_k < (7/40)^k/A_k = rho_k.

The maximum of x(1-x)/(1+x) is 3-2 sqrt(2)<7/40, and the remaining integral of 1/(1+x) is log 2<1. A_k>=2^k and A_k<6^k: the upper bound is the square of sum_i binom(k,i)(sqrt 2)^i=(1+sqrt 2)^k. Also A_k>=5^k/(k+1) by Cauchy and (1+sqrt 2)^2>5.

For reproducibility the integral polynomial has an exact O(k)-step coefficient recurrence (as integer operations, not bit complexity):

    c_0=(-2)^k, c_(-1)=0,
    -2(r+1)c_(r+1)=3(k-r)c_r+(r-1-2k)c_(r-1).

It follows by differentiating (-t^2+3t-2)^k. Multiplication of the basic polynomial is independently checked. No use of pi digits, log 2 digits or the desired BBP return census enters P_k,Q_k.

A coarse global irrationality estimate follows without importing an irrationality measure. d_k<=4^k: by prime powers, d_k/d_ceil(k/2) divides binom(k,floor(k/2)); for an odd k the binomial is at most 2^(k-1), for even k at most 2^k. Induction gives the bound. So 0<Q_k log 2-P_k<(7/10)^k and Q_k<24^k. The ratios P_k/Q_k are strictly increasing (I_k strictly decreases, A_k increases). Given q>=1 and any integer p, select k=ceil(log(2q)/log(10/7)), then use either k or k+1 for which qP_t-pQ_t is a nonzero integer. It follows that

    ||q log 2|| >= c q^(-mu),
    mu=log(24)/log(10/7) , c=1/(2*24^2*2^mu).

This is deliberately crude, enough to exclude exact nonzero completed transverse returns and infinite persistent locks. It is not a polynomial-in-clock equidistribution estimate: q includes 2^(4a-3), exponentially large even at unit lag.

### AC-03. Full original-zero anchor reconstruction on the Gamma conductor (proved)

For any B>=1 let d be any positive multiple of the lcm of both force denominators through B. No numerator is needed to compute this conductor. Thus dU_B,dA_B are integers.

For tail bounds choose m>=1, grid G=16^m; compute floor(G*16^(-i)*r(B+i)) for i=1..m, add the floors and divide by G for a lower bound t^-; add (m+1)/G to obtain t^+. The remaining force magnitudes are <1, with geometric tail <1/G. This is a signed bound even when the reflected force is negative.

Choose k sufficiently large that 2^(4B-3)rho_k <1/(4d), for instance using rho_k<(7/80)^k, and m sufficiently large that (m+1)/16^m<1/(4d). Then

    dA_B in d[-2^(4B-3)P_k/Q_k - 2^(4B-3)rho_k - t_A^+,
              -2^(4B-3)P_k/Q_k - t_A^-].                    (AC-1)

The interval length <1/2, so it contains exactly one integer, by existence from the native identity. Its ceil(left)=floor(right) is an explicit independent reconstruction of the original unwrapped reflected entry, including its sign and high quotient. It rules out *every* nonzero d-grid change of that component, not just the particular old-grid lock.

For the scalar component use the exact Machin identity pi=16 atan(1/5)-4 atan(1/239), verified by the tangent addition formula (tan(4 atan(1/5))=120/119; the difference angle lies in (0,pi/2) and has tangent 1). Alternating atan series give rational pi^-<=pi<=pi^+ with width <=20/5^(2k+1) after k terms. Choose k so 16^(B-1)(pi^+-pi^-)<1/(4d). Then

    dU_B in d[16^(B-1)pi^- - t_S^+, 16^(B-1)pi^+ - t_S^-]. (AC-2)

Again the unique integer is recovered, hence also dV_B=dU_B+4dA_B. This is joint exact anchor rigidity; the proof neither uses measured digits nor assumes the downstream collision bound. Degrees and number of terms O(B+log d) suffice, by exponential error decay. Bit complexity and arithmetic height are large, not constant-time decoding. The same argument works independently at every cut; it is not a loop that rechooses the source.

In the two-stage bank p=8u+1, rho_U=4*16^(n-u-1), rho_A=0 before b_p=2u+1, thereafter rho_A=-rho_U/4 (mod p), rho_V goes from rho_U to zero. The determinant-one shear carries the recovered anchor back to the projective decoder and preserves its oriented labels. Primary residues and low signed overflow do not constrain an old-grid edit whose numerator is divisible by the bank product; AC-1/2 do. The projective decoder is not itself a replacement for the entry certificate. AC-1/2 select the physical/mathematical original-zero history, not a new causal law.

### AC-04. Angular anchor margin and exact renewal exclusion (proved)

For the lag ell>0 from clock a>=1 define

    q_(a,ell)=2^(4a-3)(16^ell-1),
    r_(a,ell)=(q_(a,ell) P_k) mod Q_k,
    delta_(a,ell)=min(r,Q_k-r)/Q_k.

(The fraction can be reduced first.) The actual angular gap is ||Y_(a+ell)-Y_a||=||q log 2||. Circle distance is 1-Lipschitz; so

    max(0,delta-q rho_k) <= ||q log 2|| <= min(1/2,delta+q rho_k). (AC-3)

Choose k for an entire epoch [B,2B) with uniform eta=2^(8B-3)rho_k sufficiently small (e.g. <B^-8). Since q<2^(8B-3), this is conservative. With k=2B and A_k>=5^k/(k+1), eta decays exponentially and the chosen test is certified at each finite epoch. The exact integer residue is a source-selected angle; a wrong history with identical bank may fail AC-3. A positive integral phase error has been conservatively symmetrized; there is no ignored winding.

Use the inherited disjoint atlas L, scalar M=16^H, transverse K=2^r. The parent tail inequality gives

    w_A=1/K+2L/[(8B+2)(8B+3)].

Indeed -R_A<=x/4 and 1-x^8<=8(1-x), so the difference for two clocks separated by <=L is bounded by 2L/[(8B+2)(8B+3)]. A raw rectangular hit (same U-word and A-prefix) implies angular completed distance <=w_A. If w_A<1/17 then consecutive raw hits on a fixed lag force exact centered gap multiplication by 16: the difference of the integer translates has absolute value <=17w_A<1. In particular j+1 consecutive raw hits imply the first angular gap <=eps_j=w_A/16^j. No scalar width assumption is needed for this one-coordinate renewal certificate. Take R_raw as maximal consecutive *raw joint* runs, not the parent's completed-proximity runs. They can differ at bin seams. Each run of t has exactly max(t-j,0) start positions with j more joint hits.

Define eligible a,ell by same cell and a+ell+j<cell_end, ell>H. Let

    P_j=sum_{eligible a,ell} 1[delta_(a,ell) <= eps_j+eta].

This counts only the independently generated angular residue shadow, no scalar return test. Therefore the total paid raw rectangular hits N_rect satisfies N_rect<=j R_raw+P_j. An explicit exclusion immediately follows for any start and lag where delta>eps_j+eta; at all j with P_j=0 there is no actual raw joint run longer than j. P_j can also exclude persistent *angular-only* raw runs by the same proof. Strict inequalities distinguish excluded, certified inner proximity and an uncertain band; possible does not mean an actual raw same-bin hit. The global irrationality bound additionally yields a finite per-lag cutoff j<=log_16(w_A/c)+mu log_16(q), only linear in B+ell and too large to imply native dispersion.

### AC-05. Short-difference complementary angular packing (proved)

Now remove the need to enumerate long angular return candidates for a separate upper bound. At a fixed a and j, set y={Y_a}, D_l=16^l-1. The reflected phase satisfies D_m=16^(m-l)D_l+D_(m-l). If l,m are both true thin hits, m>l, then

    ||D_(m-l)y|| <= (16^(m-l)+1) eps_j.

The same reasoning applies to the *rational shadow possible set*: if both shadow residues are within eps_j+eta of zero, their difference satisfies the right side with eps_j+eta in place of eps_j. For a block of d consecutive eligible lags define

    b_a(d)=#{1<=t<d : delta_(a,t) <= (16^t+1)(eps_j+eta)+eta}.

The extra eta is harmless/conservative; both the true thin set and the possible shadow set are controlled, even including ambiguous points. Fix the smallest hit lag within a block. Each other hit maps injectively to an allowed positive difference t. Thus that block contains at most 1+b_a(d) thin starts. If N_a=max(0,exclusive_cell_end-a-j-1-H) eligible lags, partition into consecutive blocks:

    C_(a,j)=min_{1<=d<=N_a} min(N_a,ceil(N_a/d)*(1+b_a(d))). (AC-4)

We use only a predetermined dyadic list plus N_a in the executable; that gives a valid (possibly larger) cap. Empty rows have cap zero. If all d-1 short distances excluded, at most ceil(N_a/d) thin starts. This is an angular *difference packing* observable, independent of the long raw joint census, and more informative than rank equality alone.

A second finite packing constraint acts on lag panels H<l<=min(j,top). If two true thin hits exist at l,m<=j, with nearest integers k_l,k_m to D_l y,D_m y, then

    |D_m k_l-D_l k_m| <= (D_l+D_m)eps_j <1.

Consequently their rational centers coincide. All actual hits in such a panel (one included) share a reduced denominator dividing gcd(D_l)=16^g-1, g=gcd of occupied lags, using the elementary Euclidean algorithm for radix powers. If m is the maximum occupied lag then

    ||D_g y|| <= (D_g/D_m) eps_j.

Hence possible gcd values are filtered by AC-3 at short g, for any multiple m in the panel. The number of occupied lags is at most the number of multiples of a surviving g in the panel (zero if no g survives). This certifies a second cap G_(a,j), with l>j charged unrestricted. The code checks a conservative panel cap by maximizing over all possible g, not imposing a conjectured order or gcd. In particular this is not a density assertion for small j and very long lags.

### AC-06. Complementary budget toward RO-R and OT-08 (proved implication; endpoint open)

Let T_j=sum_a min(P_(a,j), C_(a,j), N_a-panel_size+G_(a,j)), using the exact counts and caps above. Alternatively omit P_(a,j) and use the short-only cap to avoid scanning long lags. All are charged inside the same original cells. Hitherto the projective decoder provides independent exact direction and radial caps; where those apply, intersect the eligible sets or take the minimum of independent *upper* bounds, not their products.

Using the parent's prefix-Haar inequality F_B<=F_r+E_r-E_0, where F_r=2MK N_rect/(BL) and E is the actual short/diagonal census, we have

    F_B <= (2MK/(BL)) (j R_raw+T_j) + E_r-E_0.         (AC-5)

This retains all short/diagonal debt. On the prescribed scales K<=B^(1/20-delta) with fixed delta>0, E_r<=MK(2H+1)/L=B^o(1) (indeed it decays up to atlas constants for strict delta). A sufficient next cut is a schedule j(B)>=1 with

    2MK j R_raw/(BL)=B^o(1),
    2MK T_j/(BL)=B^o(1).                                (AC-R)

In the standard sufficient-upper-bound convention, B^o(1) means at most B^epsilon eventually for every epsilon>0, not a lower bound. Together AC-R gives RO-R through the inherited Talisman/OT-08 bridge. Neither AC-R inequality is established uniformly here. This is a genuine decomposition into renewal innovation plus independent original-zero angular packing. The finite exact original-zero selection and upper bounds are proved without first assuming RO-R.

**Why AC-5 alone does not close it.** The worst-case short-difference cap is of order BL. Only differences t roughly <=j+log_16 K can be excluded by this test (beyond that the bound can reach 1/2). To obtain the ideal spacing rate using AC-4 alone would require spacing on order MK, at least B^(2/5-o(1)); a renewal depth j that large would make the innovation budget extremely demanding. The global irrationality bound is exponentially weak in B. Also even perfect persistence exclusion leaves arbitrarily many isolated returns at the formal level. R_raw must be bounded using genuinely new selected scalar/angular coupling or a charge for initiation. The finite certificate is a lamp, not an asymptotic proof.

### AC-07. Adversarial calibration and provenance

Independent directed Taylor intervals validate the anchor shadow on the complete finite test atlas (see validate.py). The probe constructs both exact signed lanes from their four-/six-tap native forces at the true origin, with common historical conductor d; it also constructs a same-force old-prime-grid alternate entry by rounding the negative completed phase at B from exact tail bounds. That alternate passes all recorded two-stage bank primary residues and signed low overflow, including the shear, yet has every raw rectangular same-bin hit in the eligible cells. The strong anchor intervals AC-1/2 explicitly exclude any nonzero edit on that entry grid; AC-3 directly excludes persistence cylinders of those counterfactual trajectories at the original anchor. This is expected and is not evidence against native rigidity. Both histories retain the full signed word impulses, seam bits and bank overflow. The full source force formula, conductor, initial checkpoints, edit magnitudes, bank and carry tape allow exact reconstruction. No per-cell reinitialization.

Positive controls of period 1, 2 and 3 in rational shadows calibrate allowed spacing and gcd; zero is a deliberately degenerate control; a forced exclusion of a true even spacing produces an incorrect cap and is rejected. Coefficient recurrence validated against direct polynomial multiplication; independent log-series and scalar bracket calibrations; exact reconstruction at held-out non-dyadic B=257. The scope of the finite computation is the listed epochs only; all K=32 are diagnostic stress apertures, outside the asymptotically admissible K range at these small clocks. No finite result is extrapolated. The implementation uses no network, floats, external digit oracle, or third-party packages; all comparisons are exact integers/fractions.

See CLAIMS.md, HOLE_CONTRACT.md, HANDOFF.md, VALIDATION.md, receipt.json, validation_receipt.json and carry_tape.json.gz. Prior packet hashes are unchanged. No full Lean or repository CI run is claimed.
