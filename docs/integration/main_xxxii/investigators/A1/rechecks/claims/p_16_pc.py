SLUG='frob934tail/periodi_causalis'; PACKET='research/2026-12-17/principia_periodi_causalis'
COMMIT='29efa423'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='divisor-pulse quotients Z/L_D Z, L_D=lcm(1..D); cycle Green operators; compact hulls of real phase clocks'
TESTS=['tests/test_causal_period_selection.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; PC collides with main PC-* (principia_quadraturae, pi_carrier_collision, principia_curvatura, ...) and is reused on this same branch by campi_virtualis/metricae_causalis cross-refs'
CL=[
dict(lid='PC-01',kind='theorem',line=27,st='Translated-report closure of divisor pulses I_d (2<=d<=D) has exact quotient C_D=Z/L_DZ; inverse limit is Zhat; consecutive-sample residue TV is exactly r(L-r)/(NL)<=L/(4N) (N=qL+r), =1-N/L for N<L.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='TV formula checked exactly on three (N,L) cases incl. N<L.',dep=['main:research/2026-12-12/principia_diagonalis:DG-111']),
dict(lid='PC-02',kind='identity',line=104,st='log L_D=psi(D); L_D/L_{D-1}=p iff D=p^a else 1; cumulative cover entropy telescopes to log L_D with increment Lambda(D).',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='lcm(1..D)=e^{psi(D)} is classical (Chebyshev).'),
dict(lid='PC-03',kind='identity',line=128,st='Cycle Green kernel g_L(j)=(L^2-1)/(12L)-j(L-j)/(2L) inverts 2I-U-U* on zero mean; Tr G_L=(L^2-1)/12; Z_M+1/12=b^2(Z_L+1/12); Delta log(Z_{L_D}+1/12)=2Lambda(D); Dirichlet series of increments = -2zeta\'/zeta (Re s>1); max inverse response 1/(4sin^2(pi/L)).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='g_L second-difference identity, mean zero and trace verified exactly L=2..29.',note='Cycle-graph Green function is classical; the arithmetic re-indexing is trivial (log of L_D^2).'),
dict(lid='PC-04',kind='theorem',line=193,st='Two inequivalent limits of the same cycles: reductions commuting with +1 give Zhat (profinite), subdivisions a->ba with calibrated arc metric complete to the circle R/Z; continuous minimal-frequency lift gives the universal solenoid; discrete samples do not determine the lift.',
 rs='PROVED LOCAL / CONDITIONAL',as_='CLASSICAL',agree=False,dis='Standard Pontryagin-duality pictures (Zhat, Q/Z, solenoid); no new theorem.'),
dict(lid='PC-05',kind='theorem',line=246,st='Renormalized Green R_L=L^-2 G_L has trace (1-L^-2)/12 -> 1/12=-zeta(-1); sampled kernel r_L(j)=r(j/L)-1/(12L^2) with r(x)=1/12-x(1-x)/2 (Bernoulli), uniform interpolation error <=1/(12L^2); phase debt R_MJ=b^-2JR_L: no single calibrated Green operator intertwines all native pullbacks; finite nonzero trace limit forces scale c_L~L^2.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Bernoulli kernel classical; debt statement elementary.',dep=['frob934tail/periodi_causalis:PC-03']),
dict(lid='PC-05b',kind='theorem',line=320,st='Reciprocal energy boosts T^S=b^-1J, T^F=bJ are isometries in Dirichlet/Green norms preserving the cross pairing; born normalized stress at a birth of degree b is (1-b^-2)/12 split into deck characters 1/(4b^2 sin^2(pi r/b)) (b=2: 1/16; b=3: two of 1/27); associative nested transport C_{N,L}=C_{N,M}+c^-2 C_{M,L}.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='deck stress sum equals (1-b^-2)/12 numerically for b=2,3,5,7.',dep=['frob934tail/periodi_causalis:PC-05']),
dict(lid='PC-06',kind='theorem',line=438,st='For a common real clock with reversible unit phase channels closed under products/conjugation (frequency group Gamma): uniform Poincare bound <=> inf|gamma|>0 <=> Gamma=deltaZ <=> hull is a circle with exact period <=> finite Green trace <=> some time average M_T has norm<1 on mean-zero; without a gap TV(time sample, Haar)=1.',
 rs='PROVED CONDITIONAL / classical character framework',as_='CLASSICAL',agree=True,note='Equivalences are standard (discrete subgroups of R, Kronecker hull); correct.'),
dict(lid='PC-07',kind='counterexample',line=520,st='Mixed beats: commensurable activation divides gap by b and multiplies trace by b^2; irrational activation gives beats <delta/B (Dirichlet box), so no uniform budget; Z+sqrt2 Z hull with Pell beats; for any r a torus-hull kernel matches the circle kernel through jet order 2r+1 within epsilon; integer sampling aliases alpha vs alpha+n; equivariant rules cannot leave an invariant null state.',
 rs='PROVED LOCAL / countermodels',as_='REFUTED',agree=True,note='Refutes topology selection from finite local covariance/jet data; constructions elementary and correct.'),
dict(lid='PC-08',kind='obligation',line=607,st='Topology selection requires a new operational axiom or derivation of uniformly bounded response; transport of dual-norm phase packets into the signed completed Weil test OPEN.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/periodi_causalis:PC-06','frob934tail/numerorum_causalium:NC-01','suggests_connection','conditional substitute for assuming the circle seam of NC-01',True),
('frob934tail/periodi_causalis:PC-05b','frob934tail/filorum_causalium:CRST-01','specializes','finite analogue of reciprocal calibration a->lambda a, b->b/lambda',True),
('frob934tail/periodi_causalis:PC-04','frob934tail/numerorum_causalium:NC-04','equivalent_to','same profinite/solenoid completions',True),
('frob934tail/periodi_causalis:PC-01','main:research/2026-12-12/principia_diagonalis:DG-111','requires','divisor activation pulse',True),
('frob934tail/periodi_causalis:PC-02','frob934/activationis_multiclock:AM-01','equivalent_to','both express the von Mangoldt fan as activation increments',True),
]
