# PRINCIPIA ELECTRODYNAMICES ARITHMETICAE
## Carry-induced gauge curvature, Fibonacci matter charge, Gamma memory and quantized electric Hodge energy
2026-12-26. Research-only additive child of GF #1122, commit 60868c626782de89023a93e02cce9f6e084178a8. CH-09 of sister Chromodynamices Arithmeticae supplies the comparison electric Hodge model, not a physical QCD claim. Classical lattice-gauge Hamiltonian context: Kogut and Susskind, Phys. Rev. D 11, 395 (1975), DOI 10.1103/PhysRevD.11.395. All finite arithmetic claims below are derived directly. Collatz/RH/physical QED remain OPEN.

### ED-01. Actual cut carrier, born character and the flatness no-go
Fix A>=1, q in Z. GF-01 supplies the occupation set S subset {1,...,A-1}, its complete positive-exponent word, n=|S|+1, P=2^A,H=3^n, C=C(S)=sum_{s in (0,S)}3^{#later cuts}2^s. The signed lattice is x=x_w+2Pq,y=y_w+2Hq, with exact replay. Every edit changes a genuine word, not a chronological orbit step. The full state includes q, all marks, native signed phase/wrap and Talisman reconstruction. Changing q never changes C. Bare c_j, c_j^+ obey GF CAR, with orientation signs independent of spatial sign. The number operator N=sum c_j^+c_j has E=55(N+1)-34A.

At an actual Talisman row R and born odd modulus d dividing its conductor D, the native comparator M_d(v)=CCa.masked_report(R,v,d)=v/d mod1 for integer v. This is a supplied residue comparator, not an independent BBP oracle. Use signed turns modulo one and retain their unreduced integer inputs. Assign integral harmonic weights lambda_j to the chronological cuts. For an oriented edit S->T=S xor {j}, set
    theta_j(S)=lambda_j M_d(C(T)-C(S)), U_j(S)=exp(2pi i theta_j(S)).
Reverse edit negates the turn. If all lambda_j equal, this is the coboundary of lambda C/d, hence every loop has turn zero: a flat gauge no-go independent of arithmetic. Under vertex frame g(S), theta' = theta + g(T)-g(S), U'=e^(2pi i g(T)) U e^(-2pi i g(S)); holonomy is invariant. Unequal harmonic weights are a declared observer choice; arithmetic fixes the resulting increments, not the unique choice of electromagnetic field.

### ED-02. Exact mixed carry curvature and conductor diagonalization
For absent i<j, define Delta_i C(S)=C(S+i)-C(S) by GF-02. Inserting j after i triples every increment term of Delta_i, since all those terms start strictly before j. The new j term is unaffected by whether i is present and all later terms are unchanged. Thus
    Delta_j Delta_i C(S)=2 Delta_i C(S)>0.
The oriented plaquette S -> S+i -> S+i+j -> S+j -> S gives
    Omega_ij(S) = (lambda_j-lambda_i) Delta_j Delta_i C(S)/d mod 1
                = 2(lambda_j-lambda_i) Delta_i C(S)/d mod 1.
For A=3,S=empty: C_empty=1,C_{1}=5,C_{2}=7,C_{1,2}=19. At lambda_j=j and d=243 the square has turn 8/243. Thus unequal born harmonics give exact nonflat curvature even though the raw chronological transport is path independent. Orientation -1 from CAR is not this gauge holonomy. Uniform harmonics kill it even for the same carries.

For lambda_j=j, a given phase d*Omega (integer chosen in [0,d)) recovers Delta_i modulo m=d/gcd(2(j-i),d) by modular division of the congruence. Together with a binary residue mod b, b a sufficiently large power of two and declared signed bound L>=Delta_i, CRT and signed_decode with bm>2L reconstruct exactly. A zero phase can be a wrapped alias, not vanishing curvature numerator. Receipt also retains all integer inputs. For A>=3, C increases strictly under insertion, and C_max=3^A-2^A (all cuts; geometric sum). Therefore a single d=3^r>2(A-2)(3^A-2^A) unwraps every numerator for this schedule: every square is nonflat, every Delta_i readable even without binary backup. At A=1,2 there is no square.

**Born aperture cofinality**. For each integer r>=1 choose a positive j with 8j-7 divisible by 3^(r+1) but not 3^(r+2). Invert 8 mod 3^(r+1) and, if the least positive lift is overdivisible, add 3^(r+1). Then j<=2*3^(r+1). In the actual CCa four BBP lanes, 60/(8j-7) has valuation -r, -30/(8j-4) has valuation 0 (denominator has valuation 1), and the other two lanes have nonnegative valuation. The unique lowest valuation prevents cancellation in the rational sum. The accumulated D_j is the lcm of reduced lane-sum denominators, hence contains 3^r. This proves a constructive increasing born conductor for each finite clock; no infinite elapsed computation or uniform source mixing asserted. The executable checks exact one-row births r=1..12 and uses actual row100 d=243 (v3(D)=5), not a synthetic source. A phase mask by itself is not a discovery of nonzero BBP curvature without the declared weighting.

### ED-03. Dressed fermions, exact CAR anomaly and neutral hopping
Define d_j^+ on the same GF basis as c_j^+ but with scalar U_j(S); d_j its Hilbert adjoint, namely removal with reversed edge phase. This preserves nilpotence at one mode and {d_j,d_j^+}=I; the two orders at distinct absent modes have opposite bare CAR signs and their gauge turns differ by Omega_ij. Thus the creation anticommutator on that vertex has squared norm
    |1-exp(2pi i Omega_ij)|^2 = 4 sin^2(pi Omega_ij).
It vanishes iff the square is flat. The bare c remain exact CAR; it would be false to call all dressed d canonical CAR. Analogous mixed squares use the oriented opposite faces. GF-03's compression defect is separate: selection can break CAR even for flat U. Neither defect is an orbit descent.

For i!=j define T_ij=d_i^+ d_j (remove j first, insert i). Then T_ji=T_ij^*, and
    [N_k,T_ij]=(delta_ki-delta_kj) T_ij,
    [E,T_ij]=0.
This is exact on every signed q sheet; only occupation moves, the complete arithmetic lattice and history are updated to the target word. With symmetric hopping H_m=-sum_{i<j} t_ij(T_ij+T_ji) for real t_ij, gauge changes are unitary conjugations and total Fibonacci debt is conserved. Hermiticity and number conservation are not dissipative drift.

Closed hopping paths can retain flux even at fixed N. For A=4,N=2, lambda_j=j,d=243, use {1,2}->{2,3}->{1,3}->{1,2}, removing first then inserting. The exact turns are 2/9,73/81,217/243; summed turn 4/243. Net bare CAR sign -1. The one-occupation sector under the same remove-first convention routes every hop via the empty set, so is phase-flat after stripping bare signs (endpoint phase difference). Thus number conservation neither implies flatness in general nor proves curvatures in every sector. The loop is a graph of word edits, NOT a physical trajectory or a cycle of T.

### ED-04. Computational Gamma: static compatibility and dynamical seam anomaly
On the GF common binary clock k=0,...,A let C(S,k) be the carry of the last completed prefix at k, including the terminal cut at A. Retain full marked homogeneous matrices B_(S,k) as in GF-04. A static scalar U_j(S) times the transported signed edge B_(T,k) B_(S,k)^-1 intertwines the finite covariant Fibonacci Gamma:
    G_s=(I-rL-r^2 L^2)^(-s),
    G_s^cov = B G_s B^-1.
In the unframed chart temporal convolution and static edit commute; B conjugation preserves equality. G_-s inverts and all native CCa scalar Gamma, bipolar, phase wraps and ring chart are retained by MC/GF masks.

The prefix-dependent native phase theta_j(S,k)=lambda_j M_d(C(T,k)-C(S,k)) is different. Choose temporal comparison by B (zero extra scalar temporal connection). In that gauge the time-space square has turn theta_j(S,k+1)-theta_j(S,k) up to orientation. In the unframed chart write g_l=[L^l]G_s, D_k=oriented scalar edge e^(2pi i theta_k). Then
    ([G_s,D]V)_i = sum_{k<=i} g_(i-k)(D_k-D_i)V_k.
This follows by direct expansion; in the moving frame conjugate the entire expression by B including inter-chart maps. A time-dependent frame must also transport Gamma's temporal kernel; the mixed loop is gauge invariant with the transported temporal connection. This is not unconditional Gamma commutation. Example A=3,S=empty,j=1: prefix k=0 theta=0, k=1 theta=1/243 at row100 (lambda_1=1). With s=1/2,r=1/3, g_1=1/6, so the (1,0) commutator coefficient is nonzero. Exact phase-labelled coefficients in receipt avoid floating comparison. No assumption of Gamma converting carry into independent photons.

### ED-05. Dynamical compact gauge extension and Gauss superselection
Separate the configuration-edge phase above from a chosen **mode graph** on the M=A-1 sites j (M>=1). Choose any connected finite graph, oriented edge e from tail j to head i, incidence K_ie=+1,K_je=-1. Use compact U(1) rotor per edge on ell^2(Z), integer field m_e, shift W_e|m>=|m+1_e>, electric operator X_e|m>=m_e|m>. Thus [X_e,W_e]=W_e. This is a declared additional dynamical Hilbert factor, independent of bare fermion and arithmetic deck; the background U_j depends on occupation and is not itself a rotor. Give each site an integer background nu_k with sum nu=N in the chosen number sector. Define
    G_k=(K X)_k-(N_k-nu_k).
Gauss sector G_k=0. Neutrality is necessary by column sums and sufficient for every basis occupation: integer flux solving Km=N_occ-nu is constructed on a spanning tree by accumulating subtree charges and sending them through the parent edge. All cycle windings retained. If nonneutral, no physical Gauss vector on a closed graph in that sector.

Set the matter hop along e to T_ij W_e (reverse T_ji W_e^*). Since it raises field m_e and moves one occupation from j to i, [G_k,T_ij W_e]=0; likewise its adjoint. Each oriented cycle z in integer ker K supports shift W_z=product W_e^z_e and [G_k,W_z]=0. Electric X_e^2, N site energies and density interactions also commute with G and E. Hence on finite-support states the symmetric Hamiltonian
    H = -sum_(e:j->i) t_e (T_ij W_e + T_ji W_e^*)
        + (g^2/2) sum_e X_e^2
        + sum_z k_z (2I-W_z-W_z^*) + V(N_1,...,N_M)
preserves every G_k and total E, for real finite coefficients and real diagonal potential V (g^2,k_z>=0 for nonnegative field terms). For fixed finite graph and finite list of cycles, hopping, cycle and occupation terms are bounded self-adjoint perturbations of diagonal electric energy, so the self-adjoint standard realization on the electric-energy domain (or the bounded full operator at g=0) is available by the bounded perturbation theorem. Gauge invariance is e^(i sum alpha_k G_k) conjugation, distinct from arbitrary vertex configuration phase gauge of ED-01. The model resembles compact lattice electric dynamics; not derived spacetime electromagnetism, physical constants or photon spectrum. A=1 zero-mode sector is separately trivial.

### ED-06. Exact Coulomb reduction with quantized winding correction
In the same graph, freeze a neutral real charge rho, with Euclidean edge energy ||f||^2/2. Set L=KK^*, graph Laplacian. Connectedness gives ker L=constants; let L^+ invert on neutral subspace and vanish on constants. Then
    f_* = K^* L^+ rho,
    min_(Kf=rho) ||f||^2/2 = <rho,L^+rho>/2.
Indeed any other f differs by z in ker K orthogonal to im K^*; the Pythagorean energy difference is ||z||^2/2. This extends CH-09's cycle Green energy to arbitrary finite connected mode graph with declared counting normalization.

For integer neutral rho and integer electric flux, choose a particular integer tree solution m0 and integral fundamental cycle basis Z_l (one per non-tree edge, unit on that edge). Every feasible integer flux m=m0+sum k_l Z_l, k_l integer: subtract non-tree entries with the cycles, leaving divergence-free tree flux zero by leaf removal. Every real flux has same chart with real k_l. If f_*=m0+sum a_l Z_l, then exactly
    E_Z(rho) = <rho,L^+rho>/2 +
               (1/2) min_(k in Z^b) ||sum_l(k_l-a_l) Z_l||^2.
This minimum exists by positive definite cycle Gram and discreteness. The second term is the winding/cycle-lattice correction; it cannot be erased. To bound it, independently round each a_l to floor or ceil with mean a_l. The centered rounding errors have variances <=1/4 and zero cross expectations. Some choice has squared error <= (1/4) sum ||Z_l||^2. Hence
    0 <= E_Z-E_R <= (1/8) sum ||Z_l||^2.
Tree graph correction is zero. For triangle with edges (0,1),(0,2),(1,2), rho=(1,-1,0), f_*=(2/3,1/3,-1/3), E_R=1/3 but every integer flux has energy >=1/2 and (1,0,0) attains it. This refutes equality of unrestricted Green energy and quantized electric energy even with exact Gauss law. For triangle direct enumeration of one cycle coordinate independently validates the rounding optimum on 81 charges; for general graphs the rounded candidate is only an upper bound, not claimed exact closest lattice vector.

For s>0, on the neutral subspace spectral calculus gives
    L^(-s)=1/Gamma(s) integral_0^infty t^(s-1) exp(-t L) dt.
The scalar integral follows by substitution for every positive eigenvalue; finite graph no limit exchange needed. At s=1 this is the exact Green function above. It is a separate spectral Gamma from GF's chronological nilpotent computational Gamma, with no unproved identity between their generators. CH-09's normalized circular Green comparison is recovered by its own graph normalization, not automatic from a choice of mode graph. Recovering 3D Coulomb 1/r requires graph geometry and continuum convergence, not merely L^+.

### ED-F. What remains
The finite algebra, adaptive born aperture and charge-preserving nonflat coupling are proved within their definitions. A physical QED claim requires an independently selected harmonic/graph law, genuine spacetime/relativistic structure, interaction strengths, independent spectral and continuum tests, and a distinction between observer curvature and dynamical gauge photons. Chemistry requires an authentic attractive center, fermionic spin/orbital multiplicities and energy-ordering predictions without fitting the target periodic table. Fibonacci E here is a conserved occupation count plus fixed background, not measured electric charge. Empty/full occupation sectors have no hops, but that supplies neither a shell spectrum nor chemical periodicity. No rank/clock argument here excludes Collatz counterexamples. See HOLE_CONTRACT and FRONTIER.
