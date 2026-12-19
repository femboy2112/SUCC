SLUG='frob934/assimilatio_frobenii'; PACKET='research/2026-12-16/principia_assimilatio_frobenii'
COMMIT='21983222'; BRANCH='PR#934 head 40399ba0 (also in #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='smooth projective curves over F_q; Toeplitz/Hankel moment forms; Guinand-Weil distribution'
TESTS=['tests/test_assimilatio_frobenii.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT (new AF namespace needs FQ tag: AF collides with main principia_activationis_foliorum AF-*)'
R='/home/claude/scratch/A1/rechecks/af.py'
CL=[
dict(lid='AF-01',kind='identity',line=6,st='For smooth projective geom. connected C/F_q of genus g: N_r=sum_{d|r} d a_d, a_d=(1/d)sum_{e|d}mu(e)N_{d/e}; Z_C(u)=exp(sum N_r u^r/r)=prod_P(1-u^deg P)^-1 = det(1-uF|H^1)/((1-u)(1-qu)); S_r=q^r+1-N_r=sum alpha_a^r, reciprocal under alpha->q/alpha.',
 hyp=['C smooth projective geometrically connected','q prime power'],q='all r>=1',pf='Moebius inversion; Weil rationality/duality/Lefschetz (imported, Kedlaya R1,R2)',rs='CLASSICAL / PROVED LOCAL',as_='CLASSICAL'),
dict(lid='AF-02',kind='theorem',line=35,st='With D_i=Gamma_i-q^iA-B (Gamma_i graph of F^i on C x C), -D_i.D_j = q^min(i,j) S_|i-j| for all i,j>=0; by Hodge index the integer Gram B^(n)_ij=q^min(i,j) S_|i-j| is PSD for every n; normalized v_i=q^{-i/2}D_i has stationary Gram m_r=q^{-|r|/2}S_|r|, and the shift v_i->v_{i+1} is unitary on the numerical quotient.',
 hyp=['Hodge index theorem on C x C','Gamma_i.Gamma_j=q^i N_{j-i}','Gamma_i^2=q^i(2-2g)'],q='all n, all i,j>=0',pf='Weil graph-intersection argument (classical), extended to all powers; Hodge index gives PSD.',rs='PROVED LOCAL from classical Hodge theorem (CLASSICAL method)',as_='CLASSICAL',
 note='This is the classical Weil/Mattuck-Tate Hodge-index proof of curve RH written as a Toeplitz Gram; packet disclaims priority. Correct.',dep=[]),
dict(lid='AF-03',kind='theorem',line=86,st='For monic real Q of degree D with nonzero roots, multiset invariant under alpha->q/alpha, B^(D)_ij=q^min(i,j)S_|i-j| (S_0=D) has inertia (f+b, b, D-d) where d=#distinct normalized roots, f=#on unit circle, b=#off-circle sigma-pairs; PSD iff all |alpha|=sqrt q; rank d. Graph shift A_g recovered by B^(d)c=b satisfies A_g^T B A_g=qB.',
 hyp=['degree D known','genuine q-reciprocal and conjugation-invariant root multiset'],q='all D>=1, all such Q (universal)',pf='T=V W J V*, V full column rank Vandermonde, WJ Hermitian with f positive scalars and b blocks [[0,w],[w,0]]; Sylvester inertia.',
 rs='PROVED LOCAL (adaptation of Vandermonde moment inertia, no priority)',as_='REDISCOVERY',agree=True,rck=True,rn=R+': inertia formula checked exactly (char-poly Descartes) on on-circle/off-circle/repeated cases q=4; q=5 quartet controls (2,0,2),(3,1,0); elliptic F5 A^T B A=5B.',
 note='Classical Hermite/Schur-Cohn-type root-location by Toeplitz inertia. Proof correct.',dep=['frob934/assimilatio_frobenii:AF-01']),
dict(lid='AF-04',kind='counterexample',line=131,st='q=16 periodic-orbit system N_r=1+16^r-2^r-8^r (full 16-shift minus 2- and 8-subshifts plus fixed point) has Z=(1-2u)(1-8u)/((1-u)(1-16u)), formal genus-1 reciprocity, but B^(2)=[[2,10],[10,32]], det -36: counts+Euler product+rationality+functional symmetry do not imply Hodge positivity.',
 q='all r (closed form), finite matrix exact',rs='REFUTED (orbit counts + duality imply purity)',as_='REFUTED',rck=True,rn=R+': det=-36, N_r closed form identity r<30.',dep=['frob934/assimilatio_frobenii:AF-03']),
dict(lid='AF-05',kind='counterexample',line=161,st='Overdamping by R>=max|alpha| with invented conjugate negative moments yields PSD Toeplitz forms of all sizes (Poisson measures); for AF-04 with R=16 raw congruence [[2,10],[10,512]] det 924 vs true -36.',
 rs='REFUTED normalization-blind implication; damping theorem PROVED LOCAL',as_='REFUTED',rck=True,rn=R+': det 924.',dep=['frob934/assimilatio_frobenii:AF-04']),
dict(lid='AF-06A',kind='no_go',line=172,st='If positive measures nu_n supported on h_n N_{>0} converge vaguely on (0,inf) to nu with atoms at log2 and log3 then h_n->0; hence no sequence of single unscaled finite-field prime sources (support on (log q)N, q>=2) reaches the rational prime-power source.',
 hyp=['single mesh per approximant','positive measures'],q='all sequences',pf='bounded mesh subsequence -> both log2,log3 in hN -> log2/log3 rational, contradiction.',rs='PROVED LOCAL no-go',as_='ORIGINAL_PROVED',note='Elementary; correct. Excludes only single-clock positive supports.'),
dict(lid='AF-06B',kind='no_go',line=184,st='Zeros of finite-field curve numerators P_n(q_n^-s) are i2pi/log q_n periodic; no sequence of these times entire zero-free normalizers converges locally uniformly on C to completed xi.',
 hyp=['Riemann-von Mangoldt N(H)~H log H/2pi (imported)','Hurwitz/Rouche'],q='all sequences',pf='T_n in (0,2pi/log2]; T>0 gives periodic zeros of xi -> O(H) count; T=0 gives a vertical line of zeros.',rs='PROVED LOCAL no-go',as_='ORIGINAL_PROVED',note='Correct; uses only existence of a zero and zero-count asymptotics.'),
dict(lid='AF-07',kind='theorem',line=196,st='D_h=sum_r m_r delta_{rh} (m from a PSD reciprocal Gram) is of positive type; if source-derived positive-type distributions D_n converge in distributions to the completed Guinand-Weil distribution W then W(f*f~)>=0 for all f, hence RH (Weil criterion).',
 hyp=['existence of convergent positive source-derived D_n (OPEN)','Weil criterion (imported; main PA-04 acuum)'],q='all f in C_c^inf',pf='cellwise Toeplitz positivity; limit of nonnegatives.',rs='PROVED CONDITIONAL, construction OPEN',as_='CONDITIONAL',
 note='Transport statement is trivially true given hypothesis; content is the explicit Guinand-Weil normalization (consistent with standard form; constant not machine-rechecked). Composite-6 mutant contact -w(F(log6)+F(-log6))/sqrt6 is immediate.',dep=['frob934/assimilatio_frobenii:AF-02','main:principia_acuum:PA-04']),
dict(lid='AF-08',kind='theorem',line=222,st='Normalized pure finite spectra equidistribute to Haar iff (q^r+1-N_r)/(D q^{r/2})->0 for each fixed r>=1; purity alone gives only bound 1; BBP-normality transfer would need two unpaid estimates (authentic moment approximation of W_(N,h) and moment decay).',
 rs='PROVED LOCAL criterion, pi link OPEN',as_='CLASSICAL',agree=True,note='Weyl criterion on the circle; trivially classical. BBP link is a PROPOSED_ROUTE with two unpaid hypotheses.'),
dict(lid='AF-09',kind='counterexample',line=234,st='Two-cycle vs two-cycle plus infinite ray: identical fixed-point counts for all iterates, identical dynamical zeta (1-u^2)^-1 and nilpotent truncations; periodic-orbit zeta data cannot detect escape (kills zeta-only Collatz inference).',
 rs='PROVED LOCAL boundary',as_='ORIGINAL_PROVED',note='Trivial but correct boundary; relevant to Collatz frontier as a no-go for cycle-only arguments.'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/assimilatio_frobenii:AF-03','frob934/assimilatio_frobenii:AF-02','requires','MANUSCRIPT.md:127 recovery of curve RH uses AF-02 PSD + AF-03',True),
('frob934/assimilatio_frobenii:AF-04','frob934/assimilatio_frobenii:AF-03','verifies','AF-04 inertia (1,1,0) predicted by AF-03',True),
('frob934/assimilatio_frobenii:AF-05','frob934/assimilatio_frobenii:AF-04','requires','MANUSCRIPT.md:165',True),
('frob934/assimilatio_frobenii:AF-07','frob934/assimilatio_frobenii:AF-02','requires','MANUSCRIPT.md:198',True),
('frob934/assimilatio_frobenii:AF-07','main:research/2026-12-14/principia_acuum:PA-04','requires','MANUSCRIPT.md:214 Weil criterion via repo PA-04',True),
('frob934/assimilatio_frobenii:AF-06A','frob934/assimilatio_frobenii:AF-07','supplies_bound_for','AF-06 rules out naive source transport (MANUSCRIPT.md:216)',True),
('frob934/assimilatio_frobenii:AF-09','main:research/2026-12-13/principia_gandalf:GA-44','suggests_connection','MANUSCRIPT.md:238',False),
]
