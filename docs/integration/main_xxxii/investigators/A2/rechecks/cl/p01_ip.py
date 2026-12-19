SLUG='principia_interpolationis'; PACKET='research/2026-12-17/principia_interpolationis'
M=PACKET+'/MANUSCRIPT.md'
BASE={'commit':'1f7035c1d214c8cd787ff9dcf704b9532176214c','pr':946,'branch':'PR #946 head 1f7035c1d2','path':M,
 'tests':['tests/test_principia_interpolationis.py (6 tests per VALIDATION.md; not rerun by A2)'],'rcpt':[PACKET+'/probe.json',PACKET+'/probe.py']}
DOM='Unit circle R/Z with Haar/Lebesgue probability; finite atomic probability measures; integer radix b>=2; mean-zero H^1 primitives'
DEST='docs/principia (BBP selected-phase spine) as a lemma block under TR/TD Green-energy section; IP-06 into the hostile-control registry'
RCH='A2 /home/claude/scratch/A2/ip_check.py: 300 random rational clouds x radices {2,3,16}; exact Fraction agreement'
CLAIMS=[
dict(lid='IP-01',kind='identity',line=27,st='G(x)=B_2({x})={x}^2-{x}+1/6=-2 zeta(-1,{x})=sum_{h!=0} e(hx)/(2 pi^2 h^2); H G=delta_0-1 for H=-1/2 d^2/dx^2; for finite circle probability mu with centered primitive D_mu (D_mu\'=mu-dx), J(mu)=int int G(x-y) dmu dmu = 2||D_mu||^2.',
 defs=['G (reflected Bernoulli Green kernel)','D_mu centered periodic primitive','J(mu) Green energy'],hyp=['mu finite atomic probability on circle'],q='all finite atomic probability measures (and signed differences by linearity)',
 pf='Fourier series of B_2 (DLMF 24.8, 25.11.14); Parseval on D_mu whose Fourier coefficients are mu_hat(h)/(2 pi i h).',sc='Classical Bernoulli/Hurwitz Green identity and Parseval form of Green energy',
 rs='CLASSICAL / PROVED LOCAL',as_='CLASSICAL',rech=True,rn=RCH+' (J vs 2||D||^2 via gap integral)',dest=DEST,note='Packet itself disclaims priority; same identity as upstream IT-01/TR-RANK in different coordinates.'),
dict(lid='IP-02',kind='theorem',line=66,st='[IP-GAP] For mu=sum p_i delta_{x_i} with distinct ordered support and cyclic gaps l_i: J(mu)=J(mu*)+||Psi(mu)-Psi(mu*)||^2 = sum_i l_i^3/6 + 2 sum_i l_i a_i^2 = sum_i l_i^3/6 + dp^T L_l^+ dp, where p_i*=(l_{i-1}+l_i)/2 (Voronoi masses), dp=p-p*, a_i mean of D_mu on gap i, u^T L_l u=sum (u_{i+1}-u_i)^2/(2 l_i). Voronoi weights uniquely minimise J on fixed support; J>=1/(6M^2) for M points with equality iff equal gaps and weights.',
 defs=['Voronoi masses p*','cycle Laplacian L_l (Dirichlet-to-Neumann Schur complement)','a_i gap means'],hyp=['finite support, ties merged','support fixed (weights vary)'],q='all finite atomic probabilities on the circle; M>=1',
 pf='D_mu affine slope -1 on each gap; integrate D^2 on gap = l a^2 + l^3/12; solve L u = dp with u_{i+1}-u_i=-2 l_i a_i; Jensen for floor.',sc='Exact Pythagorean split of Green energy into mesh floor and graph-inverse mass imbalance',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=RCH+'; gap form equals pair-Bernoulli J and u.dp equals 2 sum l a^2 in all trials',
 note='Mathematically elementary (piecewise-linear finite element on a cycle); classical in spirit (discrepancy/Voronoi quantization) but no textbook statement located; label ORIGINAL_PROVED with low novelty.',lim='No upper bound for J from mesh; bulk term is the obligation.'),
dict(lid='IP-03',kind='identity',line=115,st='[IP-CHART/IP-CURRENT] For T(x)={bx}, U f=f o T, P=UU*: D_{T_*mu}=b U* D_mu; R_mu=(I-P)D_mu, beta(mu)=2||R_mu||^2; J(mu)=beta(mu)+b^-2 J(T_*mu). Chart residual r_j(y)=D_mu((j+y)/b)-mean_k D_mu((k+y)/b)=alpha_j+F_j(y)-F(y)/b with alpha_j=M_<j - b^-1 sum_k M_<k - [j-(b-1)/2]/b; beta=(2/b) sum_j int r_j^2.',
 defs=['transfer U, adjoint U*','branch stress beta','chart masses m_j, prefix M_<j, chart CDFs F_j'],hyp=['finite atomic mu','integer b>=2'],q='all finite atomic mu, all b>=2',
 pf='Fourier: T_*mu_hat(h)=mu_hat(bh); split h by b|h. CDF at (j+y)/b equals M_<j+F_j(y).',sc='Exact finite rank-current decomposition of Green energy by inverse branches',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=RCH+'; IP-CURRENT checked 200 random clouds x b in {2,3,4,16} x 6 chart points, 0 mismatches after fixing a float artefact in my own script',
 note='Fourier split is classical (Kolmogorov-type multiscale decomposition); the explicit rank-current form is the packet\'s own.'),
dict(lid='IP-04',kind='theorem',line=156,st='[IP-SEAM/IP-INV/IP-STABLE] D=sum_{j>=0} b^-j U^j R + sum_{j>=0} b^{-j-1} U^{j+1} Z (Z=D_{T_*mu}-D_mu); |sqrt J(mu) - sqrt(beta/(1-b^-2))| <= ||sqrt2 Z||/(b-1). On the literal CUCC chronology (b=16, v_n={C_n}) shell [B,2B): delta_B<=sqrt(2 max|q_t|)+1/(sqrt2 B)=O(1/B), so |sqrt J(mu_B)-sqrt(256 beta(mu_B)/255)|<=delta_B/15. With TR-04, every-shell J(mu_B)->0 iff base-16 pi normality, hence the selected target is equivalent to beta(mu_B)->0.',
 defs=['literal CUCC chronology V_n, C_n, v_n, q_n (upstream LC/TR-01/AS-08/TD-04)'],hyp=['q_n=O(n^-2) from AS-08','TR-04 equivalence (upstream, stack-only)'],q='abstract part: all finite mu, b>=2; literal part: all shells B (asymptotic O-constant from AS-08)',
 pf='D=R+PD and PD=b^-1 U(D+Z); Neumann series since ||b^-1 U||=1/b; U^j R orthogonal as U*R=0. Seam: pair T v_n with v_{n+1}, feature distance sqrt(2d(1-d)), one insertion/deletion.',sc='Reduction of base-16 pi normality (every shell) to vanishing of branch stress beta(mu_B), with O(1/B) paid transport error',
 rs='PROVED LOCAL / OPEN upper bound',as_='CONDITIONAL',agree=False,dis='The abstract Neumann/stability inequality is ORIGINAL_PROVED (I rechecked the algebra), but the literal equivalence to pi normality depends on upstream TR-04 and AS-08 which are themselves unmerged stack claims outside main; as a statement about pi it is conditional on those upstream packets. Split recommended: IP-04a (abstract, ORIGINAL_PROVED) and IP-04b (literal reduction, CONDITIONAL on TR-04/AS-08).',
 dep=['principia_rigiditatis_transversae:TR-04','principia_actionis_stressus:AS-08','principia_tenacitatis:TD-04'],rech=True,rn='Algebra of IP-INV and orthogonality rechecked by hand; numeric literal shells not rerun.'),
dict(lid='IP-05',kind='theorem',line=208,st='[IP-TENT] G(x)-[G(x+a)+G(x-a)]/2=(a-d)_+ - a^2 (a=1/b, d=||x||); K_b(x)=b(1-bd)_+ -1 = b^2 times that; G_pr(x)=G(x)-b^-2 G(bx) is piecewise affine and beta=int int G_pr; for all probability clouds 2 b^2 sin^2(pi/b) beta <= K <= 2 b^2 beta, in particular 8 beta <= K <= 2 b^2 beta.',
 defs=['fixed signed tent K_b (PS-04)','primitive kernel G_pr'],hyp=['probability measures on circle; full pair mask (diagonal included)'],q='all probability measures, all b>=2',
 pf='Fourier weights of K = G weights times b^2(1-cos 2pi h/b), vanishing iff b|h; bound ratio on b not dividing h; sin(pi/b)>=2/b.',sc='Uniform spectral equivalence of fixed-width signed tent energy and branch stress',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=RCH+'; central difference at random rationals and 8beta<=K<=2b^2 beta checked exactly',
 lim='Holds for full unmasked pair sum only; chronological far mask (PS-04) changes K by o(1) only if omitted pair mass is o(B^2).',note='Classical Fejer-type kernel comparison; new is the identification with the repo\'s PS tent.'),
dict(lid='IP-06',kind='counterexample',line=248,st='For any radix b>=2 and order k, the word w_k=h_k complement(h_k), h_k=0^{L_k} d_k (d_k linearised de Bruijn word, L_k=n_k+k), gives equally weighted cyclic-rotation phases that are T-invariant, invariant under x->1-x, pairwise distinct, with mesh<=2 b^-k; their weak limit is (dx+delta_0)/2 so J->1/24 and beta=(1-b^-2)J stays nonzero. Hence density + no ties + exact stationarity + reflection symmetry do not force Green decay.',
 hyp=['off the literal BBP passport (not a solution of the literal recurrence)'],q='all b>=2, k>=2 (paper proof); finite instances checked',
 pf='Complement equals shift by |h_k|; primitivity from unique longest zero run; de Bruijn r-digit uniformity; constant blocks concentrate at 0 with total fraction 1/2.',sc='No-go: geometric density + stationarity + reflection does not imply vanishing branch stress',
 rs='REFUTED shortcut / PROVED LOCAL family',as_='ORIGINAL_PROVED',agree=True,rech=True,rn='A2 ip06.py: b=2,k=2..10 and b=3,k=2: distinct atoms, T- and reflection-invariance exact, beta=(1-b^-2)J exact; J(k=9)=0.0431 decreasing toward 1/24=0.04167 (non-monotone: rises to 0.0483 at k=5 then decreases). Near-zero fraction ->1/2.',
 note='Counterexample is to an inference (shortcut), not to any repo theorem; repo label consistent.'),
dict(lid='IP-07',kind='obligation',line=298,st='TARGET IP: beta(mu_B)=(2/16) sum_{j=0}^{15} int |alpha_j+F_j(y)-F(y)/16|^2 dy -> 0 on the literal selected shells (equivalently, via IP-04/TR-04, every-shell base-16 equidistribution of the selected clock).',
 q='all late shells B',rs='OPEN',as_='CONJECTURE',agree=True,dep=['principia_interpolationis:IP-04','principia_interpolationis:IP-03'],lvl='read_full',note='Open frontier target; equivalent to pi base-16 normality modulo upstream TR-04.'),
]
EDGES=[
('principia_interpolationis:IP-02','principia_interpolationis:IP-01','requires','MANUSCRIPT.md:66-95',True),
('principia_interpolationis:IP-03','principia_interpolationis:IP-01','requires','MANUSCRIPT.md:115-125',True),
('principia_interpolationis:IP-04','principia_interpolationis:IP-03','requires','MANUSCRIPT.md:177-193',True),
('principia_interpolationis:IP-04','principia_rigiditatis_transversae:TR-04','requires','MANUSCRIPT.md:202-204 (equivalence to normality)',False),
('principia_interpolationis:IP-04','principia_actionis_stressus:AS-08','requires','MANUSCRIPT.md:171-175 (q_n bound)',False),
('principia_interpolationis:IP-05','principia_interpolationis:IP-03','requires','MANUSCRIPT.md:216-228',True),
('principia_interpolationis:IP-05','main:docs/principia/SELECTED_PAIR_ESTIMATE.md#PS-04/SP3','equivalent_to','IP-TENT: unmasked fixed tent K_b energy ~ branch stress; SP3 far-mask tent on main',True),
('principia_interpolationis:IP-06','principia_interpolationis:IP-04','contradicts','IP-06 refutes the shortcut "density+stationarity+reflection => beta->0", not IP-04 itself',True),
('principia_interpolationis:IP-07','principia_interpolationis:IP-04','requires','MANUSCRIPT.md:311-314',True),
('principia_interpolationis:IP-01','principia_tenacitatis:TD-GREEN','equivalent_to','MANUSCRIPT.md:62-64, 245-246 (same Green identity, different coordinates)',True),
]
