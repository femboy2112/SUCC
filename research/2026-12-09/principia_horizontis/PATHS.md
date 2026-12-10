# HO-05–07. Complete precision ladder, retarded insertions, and carry mediation

Inherit #780 CA-05–08 and the earlier fixed-modulus/real phase-space Feynman donors linked there. This extends the finite conductor path sum to INCLUDE the binary winding, rather than only the odd fractional registers. No path probability or physical quantum theory is inferred.

## HO-05. Exact source-selected finite path action with binary precision

Use b=16, R_n=15 U_n, R_0=0, g(n)=15 r(n) from the four original lanes. Set D_0=1, D_n=lcm_(j<=n) den g(j), m_n=D_n/D_(n-1), c_n=D_n g(n) integer. All D_n are odd. Define K_n=b^n D_n, ell_n=K_n/K_(n-1)=b m_n, and
    x_n=[D_n R_n]_(K_n).
Then x_n=[ell_n x_(n-1)+c_n]_(K_n), x_0=0. This retains both the elapsed binary residue of R_n and all its odd-primary fractional coordinates by CRT. The actual stored angle x_n/K_n equals R_n/b^n modulo 1. The affine map on position residues is injective from Z/K_(n-1) to Z/K_n; lost binary precision in a FIXED grid is instead described by the distinct entropy theorem CA-07.

Define isometry V_n by this exact position map. In the Fourier basis |k>_K=K^-1/2 sum_x e(kx/K)|x>, character orthogonality gives
    <k_n|V_n|k_(n-1)> =
       ell_n^-1/2 e(-k_n c_n/K_n) 1_[k_n=k_(n-1) mod K_(n-1)].
The new lift count is b*m_n, not just m_n; the backward charge constraint is direct reduction, not multiplication by b as on the pure odd grid. These are distinct but consistent observations. At an odd conductor birth gcd(c_n,m_n)=1; do NOT claim primitivity at the binary factor b. The exact finite ordered position path integral sums over intermediate x_j and Fourier multipliers:
    K(x_N,x_0)=sum_(x_1,...,x_(N-1)) prod_(n=1)^N
       [K_n^-1 sum_(k_n mod K_n) e(k_n(x_n-ell_n x_(n-1)-c_n)/K_n)].
Each factor is the exact recurrence indicator. The terminal Fourier amplitude from the literal x_0=0 is K_N^-1/2 e(-k_N x_N/K_N); backward charge reduction telescopes the source phase. Splitting at any time composes the exact isometries. A uniformly spread coherent position input would be a DIFFERENT state; no such smoothing is used.

## HO-06. Causal multitime insertions and paid analytic completion

At native clock j insert the diagonal operator M_(h_j b^j)|x>=e(h_j b^j x/K_j)|x> (integer h_j). Its selected matrix element is e(h_j R_j). On the forward path these insertions multiply. In the Fourier basis they shift the charge by h_j b^j; between insertions the backward constraint is exactly HO-05. Thus the finite source-selected multitime generating functional is obtained from a true ordered coherent sum with fixed initial boundary, no fictitious histories.

The exact terminal reduction for arbitrary finitely many signed h_j is
    H=sum_(j<=N) h_j b^j,
    H R_N/b^N - sum_j h_j R_j
         =sum_j h_j sum_(k=j+1)^N b^(j-k) g(k).
This follows by unrolling the actual recurrence, and is the retarded source correction. A terminal characteristic insertion of frequency H alone is NOT the past observable unless that correction is included. The full completed orbit y_j={b^j beta}, beta=15pi/16, differs from R_j by 15T_j=O(j^-2); on a late shell j>=B the corresponding character error is O(B^-2 sum_j |h_j|). This is a source-preserving finite causal/Feynman representation of all specified signed lag correlators, with explicit boundary and resolution costs. It is not a proof of the needed large-clock selected cancellation. The path action without insertions is deterministic and factorizes at each fixed CRT lattice. Additional physical interaction terms require their own derivation and a transport theorem back to the selected source.

## HO-07. An exact winding readout channel and its reference Schmidt spectrum

On an EVEN grid K=M D, M a power of 2 and D odd, any x mod K represents x/D modulo M. Its actual arithmetic coordinates are v=[x D^-1]_M and r=[x]_D. The visible integer winding is
    k=floor(x/D) mod M = [v-D^-1 r]_M.
This is controlled modular subtraction, a reversible map (v,r)->(k,r), not a new physical Hamiltonian. The local prime coordinates of r are related by ordinary CRT, with a necessary carry if their fractions are added. See HO-08 for the exact grouped charge vertex avoiding an accumulated carry error.

A REFERENCE capacity experiment (not the actual selected basis state): fix v=0 and retain r mod F0=r0, where D=F0 E and gcd(F0,E)=1. Prepare uniform coherent superposition of r=r0+F0 j, j=0,...,E-1, with the target initially zero. Applying the controlled subtraction gives
    E^-1/2 sum_j |r0+F0 j> |[-D^-1(r0+F0 j)]_M>.
Since E is odd, the target sequence is a translate of -E^-1 j mod M. Its reduced density matrix is diagonal with eigenvalues n_s/E; every n_s is floor(E/M) or ceil(E/M), and exactly min(E,M) eigenvalues are nonzero. This gives Schmidt rank min(E,M); entropy is log E exactly for E<=M, and for E>=M lies between log M-(M/E)^2 and log M (natural logs, using KL<=chi-square). This is a sharp reference capacity of the arithmetic readout, not actual entanglement in the deterministic selected state. In that basis state the operation simply computes a residue and produces zero bipartite entanglement. A uniform reference cannot certify pi normality.

In physical QCD, gluon fusion can produce the Higgs through massive-particle loops (predominantly top quarks), not a direct tree-level massless-gluon Yukawa interaction; see ATLAS https://www.atlas.cern/updates/briefing/search-rare-higgs-boson-production-top-quarks . Our analogue is only the explicitly defined, information-bearing interaction vertex that converts hidden residue data into a scalar observed word. There is no arithmetic identification of particles or a Yang–Mills mass-gap statement.
