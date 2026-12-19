SLUG='frob934tail/automatorum_causalium'; PACKET='research/2026-12-17/principia_automatorum_causalium'
COMMIT='f96b422e'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='finite seam-anchor automata over conductor chains L_j with Euclidean weights exp(-beta A)'
TESTS=['tests/test_holographic_causal_automata.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; HA collides with main interferentia_harmonica HA-*'
CL=[
dict(lid='HA-01',kind='construction',line=33,st='Seam-anchor automaton on Z/q_j with deviation d_j=s\'-kappa_j s, cost A_j=a_j^0+L_j^-2 chi(d/q_j), chi(t)=t(1-t); history action (1-L_m^-2)/12+sum v_j(d_j) with unique zero-surplus path d_j=0.',rs='PROVED LOCAL / CONDITIONAL model',as_='ORIGINAL_PROVED',dep=['frob934tail/campi_virtualis:CVF-05']),
dict(lid='HA-02',kind='identity',line=117,st='Endpoint partition Z_m(e;s0) as transfer-matrix product, Fourier form with exact integer multipliers kappa_{m:j}; Gibbs law = independent increments; bridge probabilities via backward weights; Gibbs variational principle.',rs='PROVED LOCAL / Euclidean model, standard finite sums',as_='CLASSICAL'),
dict(lid='HA-03',kind='theorem',line=201,st='At a common fixed grid: min endpoint action (1-L_m^-2)/12+chi(e/Q)/L_m^2, uniquely attained by locking all but the last stage; weights have nonnegative Fourier coefficients so P(e)<=P(e=0) and 1/Q<=P(e=0); bounds [prod z_j]^-1<=P(lock|e=0)<=min(1,Q/prod z_j).',rs='PROVED LOCAL',as_='ORIGINAL_PROVED'),
dict(lid='HA-04',kind='no_go',line=290,st='Unscaled action surplus is uniformly <=1/12 over all histories, so with bounded beta and >=2 rivals per stage P(lock|e=0)<=e^{beta_max/12}2^{-(m-1)}->0: unconditional energy dominance of the locked history is refuted.',rs='REFUTED unconditional dominance; PROVED counterexample',as_='REFUTED',agree=True),
dict(lid='HA-05',kind='theorem',line=335,st='For q>=2, alpha>=1: e^{-alpha}<=R<=C e^{-alpha}, C=2/(1-e^{-1/4}); P_free(all locked)=prod(1+R_j)^-1; infinite chain locks at every stage with positive probability iff sum exp(-alpha_j)<inf; sufficient stiffness beta_j>=L_j^2 q_j^2/(q_j-1)[(1+eta)log(j+1)+c].',rs='PROVED LOCAL / conditional dominance theorem',as_='ORIGINAL_PROVED',note='Borel-Cantelli-type; correct.'),
dict(lid='HA-05b',kind='theorem',line=468,st='Two calibrations beta=beta0 L_j^2 vs beta0 K_j^2 give opposite resolution dependence; an explicit power-of-two q_j schedule achieves summability under the second.',rs='PROVED CONDITIONAL operational comparison',as_='CONDITIONAL'),
dict(lid='HA-06',kind='theorem',line=525,st='Resolution limits: at fixed lambda, q->inf gives continuous density with no lock atom; double scaling lambda/q->a gives two-sided geometric law with lock probability tanh(a/2); lambda->inf gives Exp(1) for lambda*min(t,1-t).',rs='PROVED CONDITIONAL / local asymptotic theorem',as_='ORIGINAL_PROVED',rck=True,rn='sum_d e^{-a|d|}=(1+e^-a)/(1-e^-a) => tanh(a/2).'),
dict(lid='HA-07',kind='counterexample',line=610,st='2/3 refinement square (K=12, y=1/2) gives route-dependent endpoint laws: route (2,3) Z=(1065/1024,291/512), P(0)=355/549; route (3,2) Z=(19/16,25/32), P(0)=38/63: Euclidean transfer is not flat although locked seam maps are; locked route count binomial(I+J,I).',
 rs='PROVED LOCAL / countermodel',as_='REFUTED',agree=True,rck=True,rn='all four partitions and both probabilities recomputed exactly by hand.'),
dict(lid='HA-08',kind='obligation',line=725,st='Source-derived restriction or stiffness budget for phase alternatives OPEN; Euclidean positivity does not give signed Weil positivity.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/automatorum_causalium:HA-01','frob934tail/campi_virtualis:CVF-05','requires','local mismatch cost',True),
('frob934tail/automatorum_causalium:HA-04','frob934tail/campi_virtualis:CVF-05','contradicts','variational locking does not imply probabilistic dominance under rival entropy',True),
('frob934tail/automatorum_causalium:HA-07','frob934tail/filorum_causalium:CRST-03','suggests_connection','sheet sewing anomaly vs exact curvature sewing',False),
]
