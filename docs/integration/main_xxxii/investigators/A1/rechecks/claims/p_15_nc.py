SLUG='frob934tail/numerorum_causalium'; PACKET='research/2026-12-17/principia_numerorum_causalium'
COMMIT='8cc06862'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='circle group R/LZ, its self-covers, Haar adjoints, Bost-Connes operators, solenoids'
TESTS=['tests/test_causal_cover_arithmetic.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; NC collides with main principia_normae_cycli NC-*'
CL=[
dict(lid='NC-01',kind='theorem',line=37,st='A nontrivial compact connected 1-dim Lie group is R/LZ; its continuous based endomorphisms form the semiring Z (sum=parallel sewing, product=composition); on R, T^2, twisted seams no integer semiring arises.',
 rs='CLASSICAL ingredients / PROVED CONDITIONAL reconstruction',as_='CLASSICAL',note='End(R/Z)=Z textbook; "CRST forces N" refuted without rank-one untwisted sewing axiom.'),
dict(lid='NC-02',kind='theorem',line=98,st='Indecomposable connected oriented finite self-covers of the circle are exactly prime degrees; fiber product of f_m,f_n has gcd(m,n) components, each an lcm-sheeted cover.',rs='CLASSICAL / PROVED LOCAL',as_='CLASSICAL'),
dict(lid='NC-03',kind='identity',line=128,st='S_n f(x)=f(nx), S_n*: S_mS_n=S_mn, S_n*S_n=I, S_m*S_n=S_{n/g}S_{m/g}*, P_mP_n=P_lcm; uniform finite apertures: Cov(P_m,P_n)=(gcd(m,n)-1)/(mn); Mobius order projectors Q_t and Ramanujan sums c_t(h); biased law (mass on 0,1 mod 6) gives Cov(P_2,P_3)=1/4.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Bost-Connes isometries and Ramanujan sums are classical; identities correct.',rck=True,rn='1/lcm-1/(mn)=(g-1)/(mn) checked.'),
dict(lid='NC-04',kind='identity',line=199,st='Torsion of C is Q/Z; inverse limit of residues is Zhat=prod Z_p; continuous characters factor through finite quotients; Z dense but not all of Zhat.',rs='CLASSICAL / PROVED CONDITIONAL',as_='CLASSICAL'),
dict(lid='NC-05',kind='theorem',line=227,st='Monotone completely additive cover cost is a log n; H e_k=(log k)e_k with [H,S_n]=(log n)S_n, BC relations for E_r and S_n; Tr e^{-sH}=zeta(s) for Re s>1; archimedean D=-(2pi)^-2 d^2/dx^2 gives zeta(s)=Tr D^{-s/2} and theta reciprocity recovers completed Lambda.',
 rs='PROVED CONDITIONAL / CLASSICAL identification',as_='IMPORTED',agree=True,note='Bost-Connes 1995 concrete representation (cited); Erdos-type additive-monotone characterization of log is classical.'),
dict(lid='NC-06',kind='no_go',line=320,st='No unitary U_n on any enlargement can satisfy U_n*E_rU_n=E_{nr} while keeping E_r unchanged on H_+ (E_{1/n} would be I); minimal unitary dilation on l^2(Q_{>0}) with lifted phases F_t repairs it; the rational log-energy extension has no finite Gibbs trace.',
 rs='PROVED LOCAL, including an exact obstruction',as_='ORIGINAL_PROVED',note='No-go is a two-line argument; dilation is the classical Laca/BC dilation (not cited as such).'),
dict(lid='NC-06b',kind='theorem',line=383,st='For localized hosts C_S dual to Z[S^-1]: End=Z[S^-1], primes in S become automorphisms, degree-d maps have cyclic kernel of size d, and the count-partition function is Z_S(s)=prod_{p not in S}(1-p^-s)^-1.',rs='PROVED LOCAL conditional on rank-one localized model',as_='ORIGINAL_PROVED',note='Standard solenoid duality; useful counterfeit showing topology selection is load-bearing.'),
dict(lid='NC-07',kind='theorem',line=440,st='BC Gibbs state omega_beta: omega(P_dE_r)=d^-beta G_beta(dr), Cov(P_m,P_n)=lcm^-beta-(mn)^-beta; TV(residues mod N, uniform)<=min(1,N(beta-1)/2) and <=N/(2H_X) for harmonic cutoff; non-uniform cofinal counterexample beta_j=1+1/j, N_j=ceil(e^{j^2}) has TV->1; mixed phase covariance with P_2 at r=1/2 equals 2^{1-beta}(1-2^-beta).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='G_beta(1/2)=2^{1-beta}-1 via eta/zeta; mixed covariance and TV bound (summation by parts, zeta(beta)>=1/(beta-1)) rederived by hand.'),
dict(lid='NC-08',kind='counterexample',line=516,st='Deformed cover cost c(n)=log n+log2 v_2(n) keeps the same phase/cover algebra but partition (1-2^-s)/(1-4^-s) zeta(s): unitarity/balance does not select zeta; four next mountains (topology selection, sector selection, completed test transport, BBP/Collatz stress) OPEN.',
 rs='verdict: conditional constructive survival; refutations in stated models',as_='REFUTED',agree=True,rck=True,rn='Euler factor at 2 recomputed: sum_j 4^{-js}.'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/numerorum_causalium:NC-01','frob934tail/filorum_causalium:CRST-07','suggests_connection','integer labels from periodic sewing (CRST-07) made into semiring theorem',True),
('frob934tail/numerorum_causalium:NC-05','frob934/rigiditatis_adjunctae:AR-05','equivalent_to','same theta completion recovered via heat trace',True),
('frob934tail/numerorum_causalium:NC-03','stack935/triadis_adjunctae:TA-04','equivalent_to','S_n/D_p dilation semigroup and its co-isometric integer compression (TA-04 A_p) are the same Bost-Connes isometries',True),
('frob934tail/numerorum_causalium:NC-06','stack935/triadis_adjunctae:TA-04','generalizes','minimal unitary dilation on l^2(Q_{>0}) = TA-04 lift',True),
]
