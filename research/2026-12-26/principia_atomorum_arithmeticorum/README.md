# PRINCIPIA ATOMORUM ARITHMETICORUM
## Rooted integer Gauss confinement, square-partition excitation shells and exact Talisman spectral splitting
2026-12-26 | Research-only additive child of ED #1124 at abfe8c46de36a51cbddcc787a0fda90b56bf5b80. Read-only sisters FR, CA and DT (source pins). No physical QED, atomic spectra, periodic table, Collatz or RH proof. Classical precedent for eliminating 1D gauge links using Gauss law at open boundaries: Martinez et al., arXiv:1605.04570, https://arxiv.org/abs/1605.04570. Here a chosen chronological path and neutral root yield a new shell-counting law on the existing GF/ED signed arithmetic carrier. The physical graph, charge normalization, and coupling are explicit modeling choices. No target atomic data used.

### AT-01. Neutral arithmetic center and exact integer electric energy
Fix clock A>=1; let M=A-1 modes plus root site 0 (no matter occupation at 0). A basis S={s_1<...<s_N} subset {1,...,M} corresponds to the GF word from successive differences of (0,S,A), n=N+1, marks (n,A,C), P=2^A,H=3^n, signed deck q in Z with x=x_w+2Pq and y=y_w+2Hq. C=sum_{s in (0,S)}3^{#later cuts}2^s is independent of A once S fits; x,y,q, full word, all prefix marks, Gamma and Talisman tapes are retained. Each basis state replays an authentic signed odd accelerated integer history, not a particular forward iteration for hops. Signs of integer and CAR independent.

Choose the rooted path graph 0--1--...--M, with every edge j oriented from j-1 to j. Place a declared background charge -N at site 0 and +1 at each occupied site. This is a neutral atom-like model, not a fixed-nucleus ion family. ED-05 Gauss law Kf=rho then uniquely requires the integer flux
    f_j(S)=#{s in S:s>=j}, j=1,...,M.
Indeed the divergence at 0 is -f_1=-N, at interior j is f_j-f_(j+1)=1_{j in S}, and f_M is the final charge. The tree has no winding kernel; ED-06's real Green minimum equals the unique integer solution. In units kappa>0 of electric energy g²/2,
    V(S)=sum_j f_j²
        =sum_(s,t in S) min(s,t)
        =sum_(i=1)^N [2(N-i)+1] s_i.
This is exact on each signed q sheet. No 1/r Coulomb law: electric energy grows linearly in separations from the center. It is confining after imposing neutrality. For N=0 the only state has zero flux, energy zero. At M=N the filled state is the only available configuration.

Adding a site j not in S with the compensating new root charge changes V by
    Delta_j V=j+2 sum_(s in S) min(j,s).
Deleting reverses it. This is an exact interaction involving every existing occupied cut, not an independently assigned orbital energy. Both V and the complete carry C can be evaluated on the same marked history; equality of one does not imply equality of the other.

### AT-02. Exact square-partition shells (no orbital labels supplied)
Write s_0=0, g_i=s_i-s_(i-1)-1>=0. These gap variables bijectively encode S. Define
    B_N=sum_(k=1)^N k²=N(N+1)(2N+1)/6.
Substitute s_i=i+sum_(j<=i)g_j into AT-01. The coefficient of g_i is the sum of the first N-i+1 odd numbers:
    V(S)=B_N+sum_(i=1)^N (N-i+1)² g_i.
Thus the unique electric ground configuration is S=(1,...,N), and all excitations are partitions into squares 1²,...,N². This counting is a consequence of Gauss conservation plus exclusion and ordering, not hydrogenic degeneracy. On the finite M clock:
    Z_(N,M)(z)=sum_(g_i>=0, sum g_i<=M-N) z^[sum_i (N-i+1)² g_i].
For fixed N and infinite occupation path the formal excitation series is
    Z_N(z)=prod_(k=1)^N (1-z^(k²))^-1.
Finite coefficients count exact shell multiplicities, not physical electron capacities. For energy index l, if M-N>=l, every relevant gap vector fits; if additionally N>=floor(sqrt(l)), larger N cannot alter that coefficient. Consequently square-partition shell multiplicities stabilize coefficient by coefficient, giving product over all k>=1 formally. These are integer excitation energies in units kappa, not the usual 2n² shell occupation rule. All occupied modes are spinless. At N=2 the multiplicity of excitation l on the infinite path is floor(l/4)+1; root configurations counted separately.

This differs from CA/DT's declared paired chiral Fock module (linear frequency grading with independent colors). A gap variable behaves combinatorially like a bosonic excitation mode of energy k², with cutoff N, but the construction does not identify its commutators with physical Virasoro operators or change the number of dimensions. It supplies a new exact auxiliary spectral grading.

### AT-03. Gauge-invariant Gamma hopping and band rigidity
Fix a born Talisman row, odd divisor d of D, weight lambda_j=j (flat control lambda_j=1), and r=1/3. Use the ED remove-first hop T_ij (background phase and CAR sign). The physical Gauss basis includes f(S) above. When moving j->i, shift integer flux by +1 on each edge j+1,...,i if i>j, or -1 on i+1,...,j if i<j, which is the Wilson string on the rooted path. Its divergence is precisely delta_i-delta_j, hence the combined operator preserves all local Gauss constraints and total occupation. There are no missing dynamical circulation variables on a tree. The path is chosen; the ED configuration-space phase can still have nonflat closed hopping loops.

Use the native Fibonacci Gamma s=1 coefficients as symmetric hopping amplitudes:
    gamma_l=[z^l](1-r z-r² z²)^-1=r^l F_(l+1), l>=0.
Set t real and
    H_(M,N,q)=kappa V - t sum_(i<j) gamma_(j-i) (W_path T_ij + adjoint).
Work in Gauss-invariant basis |S,q;f(S)>, so string shifts are implicit in reduced matrix entries. Termwise Hermitian. At every fixed A, [E,H]=0, E=55(N+1)-34A. On all q copies the spectral matrices identical: complete labels are retained, not integrated away. Static common-clock B Gamma conjugation intertwines ED operators as in GF/ED-04; this is the stated gamma-lag choice for the new Hamiltonian, not a derivation of hopping strength or time evolution from temporal convolution. Prefix varying gamma seam remains noncommuting as in ED.

For each row, at most N occupied removals and at most two available sites at each positive distance l. Since |phase|=1 and CAR orientation has modulus 1, the sum of off-diagonal absolute entries <= 2N|t| sum_(l>=1) gamma_l. For r=1/3 this sum is 4/5. The symmetric column bound is the same, so Schur test (or basic matrix norm inequality) gives
    ||H-kappa V|| <= b_N=8N |t|/5.
The finite min-max principle gives |lambda_j(H)-lambda_j(kappa V)|<=b_N in sorted eigenvalue order. Whenever 2 b_N<kappa, every band
    [kappa(B_N+l)-b_N, kappa(B_N+l)+b_N]
contains exactly the multiplicity in Z_(N,M) for l (and no eigenvalues for missing l). Adjacent nonempty bands are separated by at least kappa-2b_N. Ground simple in this regime, gap >=kappa-2b_N whenever excited states exist. This is a proved shell rigidity under genuine interacting phases, not exact preservation of degeneracy inside a band.
Example kappa=1,t=1/64 (declared weak hopping, no fit): b_N=N/40, disjoint bands for 1<=N<=19. For N>=20 this particular norm bound cannot certify isolation (no assertion that it fails). Full and empty cases no hopping.

### AT-04. Fixed-charge bound-state theorem and finite spectral window certificate
Fix N>=1,q,d,r,t,kappa, and compare finite M>=N via shared labels S. Under fixed d and weights lambda_j=j, endpoint carry C and all retained-mode hops are independent of M; the changing terminal A and attached signed state tape are *not* identified with the same integer. Let H_infty act on ell²(N-element subsets of positive integers) using AT-03's same matrix rules. This is an occupation-model limit, not an infinite chronological integer computation or a compact operator on the entire q-deck direct sum.

V>=B_N+(max S-N) and only finitely many S have bounded max. Therefore the diagonal kappa V has compact resolvent; H_infty is self-adjoint on its natural diagonal domain by bounded self-adjoint perturbation. Its resolvent is compact by the resolvent identity (bounded perturbation times compact resolvent). It has only isolated eigenvalues of finite multiplicity tending to +infinity, i.e. genuine bound states in the declared confining geometry. The same spectral min-max and band bound hold on this fixed(N,q) limit. The entire direct sum over q has infinite multiplicity; not compact resolvent globally.

For finite M let P project onto configurations max S<=M, Q=I-P. Then P H_infty P = H_M and
    Q H_infty Q >= b_out I,
    b_out=kappa(B_N+M+1-N)-b_N.
Only hopping couples P and Q, with norm <=b_N. Pick Lambda<b_out. Completing the square on the two blocks gives the quadratic form lower bound
    H_infty >= (H_M-epsilon I) direct_sum Lambda I_Q,
    epsilon=b_N²/(b_out-Lambda).
Indeed use |<u,PHQ v>|<=b_N||u||||v|| and the positive Q excess b_out-Lambda; Young's bound cancels it. By min-max and Rayleigh-Ritz every indexed eigenvalue with lambda_j(H_M)<=Lambda satisfies
    lambda_j(H_M)-epsilon <= lambda_j(H_infty) <= lambda_j(H_M).
This explicit finite-to-infinite bound tends to zero for fixed spectral window. It is not an approximation reliant on numerical eigensolver convergence. No collective claim across unbounded N or q. For N=2, kappa=1,t=1/64,Lambda=9, M=22, epsilon=1/6780 (exact). See receipt for multiple windows.

### AT-05. Exact Talisman modifies the spectrum (not just gauge conventions)
Use M=3,A=4,N=2, d=243 born at authentic row100, kappa=1,t=1/64. The states S={1,2},{2,3},{1,3} have V=5,9,6. The ED oriented triangle of hops has gauge turn 4/243 and bare CAR sign -1. The same loop is flat for equal harmonic weights. With hopping matrix sign included, the product of the three off-diagonal amplitudes (excluding loop phase) is
    a=t³ gamma_1² gamma_2>0.
For the two 3x3 Hermitian matrices the diagonals and absolute off-diagonals agree; their characteristic determinant contains a loop contribution -2a cos(8pi/243) in det(xI-H), versus -2a in the flat case. All other coefficients identical. Equivalently,
    tr(H_curved³)-tr(H_flat³)=6a(cos(8pi/243)-1)!=0.
This refutes gauge-equivalence/isospectrality even in a fixed-debt neutral sector and with the same electric shell centers. There is no physical calibration of these dimensionless energies. Exact check: Q(zeta_243) has relation z^162+z^81+1=0, and the loop moment difference is a nonzero reduced polynomial. Also isolate all six eigenvalues in disjoint rational brackets with width <10^-13. Compute pi interval via Machin identity 16 atan(1/5)-4 atan(1/239), using the alternating rational arctan series; evaluate cosine on its small positive interval using alternating factorial bounds and monotonicity on [0,1]. The characteristic polynomial has strict interval-certified opposite endpoint signs in each band; there is exactly one real root per band by AT-03. Rational bisection with certified signs narrows the roots. No numerical eigensolver is used. Display decimals are not the certificate.

**Aperture no-go**. If we increase d indefinitely while keeping lambda_j=j and all finite cut labels fixed, every individual phase goes to zero: the numerator is independent of d. Coarse nonzero holonomy can disappear in the cofinal spectral limit; diagonalization alone does not preserve interactions. On the fixed-N infinite path the column vectors of hopping converge in ell² by termwise phase convergence and the summable gamma envelope; on the dense span of basis states this and the uniform b_N bound prove strong operator convergence of the bounded hopping to the equal-zero-phase limit (flat equal-harmonic control is gauge-equivalent). Uniform AT-04 cutoffs then imply indexed low eigenvalues converge to the flat model, by first taking finite M and then d large. One can preserve old phases when d divides d' by lifting lambda'_j=(d'/d)lambda_j (exact equality of native comparator phases); this transports rather than discovers new curvature. Verify this in the actual born moduli 9,27,81,243. Strong curvature limit requires a source-derived coherent weight/graph law, not merely growing conductor. All raw carry remains recoverable irrespective of phase alias.

### AT-06. Sister string-rank coupling and the vacuum adversary
In the pinned DT's explicitly declared chiral matter/ghost sector assignment, c(w)=10(A-2n), L1=5A+3n, n=N+1. In our fixed-charge sector these labels and E commute with number-conserving hopping. Selecting c=0 (conditional on DT model) gives
    A=2(N+1), M=2N+1, E=-13(N+1), L1=13(N+1).
This is a precise connection between neutral occupation budget and the sister 13-loop rank: the anomaly-neutral sector is slightly below half occupation, not a physical shell closure, and the Virasoro module assignment is not derived from the graph. Full cut positions and carry distinguish all histories of the same rank. The positive arithmetic vacuum word (2 repeated N+1) occupies S=(2,4,...,2N), with q=0 giving x=1. It has exactly the same rank/debt as the compact electric ground configuration S=(1,2,...,N), but V_vacuum=2B_N instead of B_N. For N>=1 the root basis state's Rayleigh energy 2 kappa B_N is strictly higher than the compact basis expectation kappa B_N, independently of hopping, because off-diagonal expectation on a basis vertex vanishes. Thus arithmetic root is not selected as lowest state by this proposed center. This refutes automatic transfer of the electric ground state to Collatz descent, including in DT anomaly-neutral sectors. Do not confuse equal rank with equal carry or actual integer.

Another hostile chemical control: comparing successive *neutral* sectors (root charge changes with N, not a fixed-nucleus ionization energy), unperturbed ground E_N^0=kappa B_N, marginal increase kappa N². For M large enough, ground min-max bounds give
    E_(N+1)-2E_N+E_(N-1) >= kappa(2N+1)-4 b_N.
In particular strictly convex for b_N/N<=kappa/2. The baseline yields smooth increasing neutral-sector cost rather than a proof of physical magic numbers or periodicity. Excitation square shells are actual theorem; chemical shell filling and physical periodicity remain open.

### AT-F — Next dependency cut
A source-selected graph (space and root), spin and angular momentum, a charge-varying boundary or fixed nucleus with appropriate external flux, and prediction of orbital occupation ordering remain missing. The current path center yields exact confinement and shell rigidity but no 3D Coulomb law, periodic table or spectroscopy match. Retain the all-carry signed source tapes, rotor flux, cutoff certificates, and Talisman aperture no-go. Next: compare source-derived alternative mode geometry and external-flux ion sectors against this path baseline; demand spectral prediction without using target atomic labels or orbital capacities. See FRONTIER/CLAIMS.
