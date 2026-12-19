SLUG='frob934/routing_rigidity'; PACKET='research/2026-12-16/principia_routing_rigidity'
COMMIT='4f62ae9a'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='base-16 BBP P/Q cofactor phases; invariant measures of x->bx mod 1; equal-weight circle clouds'
TESTS=['tests/test_bbp_routing_rigidity.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (RR unregistered on main; manuscript title RIGIDITATIS RADICIS vs dir routing_rigidity)'
RQ='/home/claude/scratch/A1/rechecks/rr.py'
OBJ='pr933:research/2026-12-15/principia_objectivitatis:'
CL=[
dict(lid='RR-01',kind='construction',line=22,st='Exact P/Q null reconstruction of the cofactor kick gamma_n=[sC^-1]_A/E_P and integer pair registers R_{n,l}; centered relative-carry digit E_{n,l}=floor(bR/h)-(b-1)/2 on the odd conductor.',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['main:research/2026-12-07/principia_talisman_conductor:LC-01','main:research/2026-12-07/principia_talisman_conductor:LC-02']),
dict(lid='RR-02',kind='identity',line=80,st='Complete-graph Hodge split A=G(d)+A_0 with E_ijk C_A C_B=3<A_0,B_0>; triangle orientation formulas (p_both-2f)/12; compensated law 2(2b<rho,chi>-||chi||^2)=2(b^2||rho||^2-||tau||^2) (orientation flip term cancels exactly).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RQ+': (2) verified exactly on random antisymmetric rational matrices N=3..6.',note='Discrete Hodge decomposition on complete graph is classical (HodgeRank); the cancellation is the new point.'),
dict(lid='RR-03',kind='theorem',line=152,st='Neutral budget 2bC-U=(b^2-1)V+(V-V_T); on literal BBP shells ||rho_next-tau||^2=O(1/log B+B^-2) per late window and sum_j(2bC_j-U_j)=(b^2-1)sum V_j+o(B): compensation is neutral, not dissipative; holds equally for same-forcing wrong origins.',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934/stress_transport:IT-04','frob934/stress_transport:IT-05']),
dict(lid='RR-04',kind='theorem',line=210,st='If an invariant probability mu of T(x)=bx mod 1 (b>=2) admits a rank-frozen stationary quantile joining (Q(v)=T(Q(u)), Q(v)-v=Q(u)-u a.s.) then mu is Haar or purely atomic; ergodic frozen atomic laws for b=16 are fixed points or equally spaced single cycles of size 3^a5^d with gcd(c,q)=1.',
 dom='ergodic theory of x16 map',q='all invariant probabilities',pf='Markov path + Poincare recurrence + local injectivity of g=Q-id where Q\'!=1; absolutely continuous invariant part is c*Haar by Riemann-Lebesgue; integral of Q\' gives c=1.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RQ+': example 3-cycle {1/45,16/45,31/45} verified; proof read in full, no gap found (measure-theoretic details trusted).',note='Genuine rigidity theorem in the spirit of Furstenberg-type x b rigidity but different hypothesis (rank-frozen joining); independent of BBP. Candidate for canonical promotion after external review.'),
dict(lid='RR-05',kind='theorem',line=274,st='Selected rigidity criterion: if raw BBP shells have temporal rank mismatch M_B->0 and no purely atomic weak-limit phase law (e.g. positive symbolic entropy rate h0>0), then every limit is Haar and pi is base-16 normal; normality implies both premises; strict (ineffective) positive mismatch gap for invariant laws with entropy>=h0 and J>=eps.',
 dom='BBP pi normality',hyp=['M_B->0 (OPEN)','no purely atomic limit / positive entropy (OPEN)','BBP/Weyl equivalence (imported)'],rs='PROVED CONDITIONAL',as_='CONDITIONAL',dep=['frob934/routing_rigidity:RR-04','frob934/stress_transport:IT-06']),
dict(lid='RR-06',kind='identity',line=373,st='Four-field Gram (rho,chi,eta,rho_next) is PSD and annihilates (b,-1,1,-1) (rank<=3); not a Lorentzian (3,1) metric; no spacetime derived.',rs='PROVED LOCAL identity; interpretation only',as_='ORIGINAL_PROVED',note='Trivial linear identity; physical reading explicitly disclaimed.'),
dict(lid='RR-07',kind='counterexample',line=395,st='Wrong-origin lock: small temporal mismatch with nonvanishing rank variance falsifies M->0 alone as a normality criterion; delta_0+(1-a)Haar mismatch (1-a)a^2(b-1)/(6b)>0.',rs='exact receipts and negative controls',as_='REFUTED',agree=True,note='Refutes M->0 as sufficient on its own.'),
dict(lid='RR-08',kind='identity',line=434,st='int_0^1 a(As+alpha)a(Bs+beta)ds = gcd(A,B)^2/(2AB) K((B alpha-A beta)/gcd); uniform-origin reference: |E V-V0|<=K_b/N^2, E M=2(1-1/b)V0+O(N^-2) with V0=(N-1)/(12N^2), K_b=b^2(b+1)/(2(b-1)^4).',
 rs='PROVED LOCAL reference',as_='ORIGINAL_PROVED',rck=True,rn='Fourier derivation of the sawtooth product integral redone by hand (only h=mB\', k=-mA\' survive; sum e^{2pi i m theta}/(4pi^2 m^2)=K/2). Coarse quadrature in '+RQ+' agrees for low frequencies.',note='Classical Franel-type integral.'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/routing_rigidity:RR-05','frob934/routing_rigidity:RR-04','requires','MANUSCRIPT.md:316',True),
('frob934/routing_rigidity:RR-03','frob934/stress_transport:IT-03','generalizes','routing covariance (6c) decomposed',True),
('frob934/routing_rigidity:RR-05','frob934/stress_transport:IT-06T','suggests_connection','alternative reduction of TARGET PS via rank mismatch + nonatomicity',False),
('frob934/routing_rigidity:RR-01','main:research/2026-12-06/interferentia_complementary_conductor:CC-03','requires','donor list',True),
]
