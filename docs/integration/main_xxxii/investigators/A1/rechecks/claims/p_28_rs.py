SLUG='stack943/rigiditatis_reciprocae'; PACKET='research/2026-12-17/principia_rigiditatis_reciprocae'
COMMIT='afc6d688'; BRANCH='PR#943 (stack)'; PR=943
PATH=PACKET+'/MANUSCRIPT.md'; DOM='one-sided Green sectors of L^2_0(T); BBP P/Q seam; cyclic Green on Z/K and the AS affine isometry'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; RS collides with main RS-* (principia_restitutionis, carrier_realization_quotient, adelic_return_bridge) and is reused by tenacitatis'
RR='/home/claude/scratch/A1/rechecks/rs.py'
CL=[
dict(lid='RS-01',kind='theorem',line=28,st='Tr G_+=Tr G_-=zeta(2)/(2pi^2)=1/12, Tr G=1/6; antiunitary C=RK_+ maps S(x) to F(x); no bounded complex-linear W can satisfy WS(x)=F(x) for all x; marked anchor + full support fixes W=R; traces alone do not.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary Hilbert-space facts.'),
dict(lid='RS-02',kind='identity',line=97,st='K_+ + K_- = B_2({y-x}); real measures have ||S_mu+F_mu||^2=2||S_mu||^2 vanishing iff mu is Haar; matched/differential split RS-SEW with Green trace 1/12 per graph.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Bernoulli Fourier series and Pythagorean splitting; textbook.'),
dict(lid='RS-03',kind='theorem',line=163,st='RS-NULL: |U^P_n-U^Q_n|<=11/[40(n+1)]; ||S(x)-S(y)||^2=d(1-d); shell differential ||d_B||^2<=11/[80(B+1)] unconditionally, so pi is base-16 normal iff the matched common energy ||m_B||^2->0; fixed-prefix common-edit lock has d_B->0 but ||m_B||^2->1/6.',
 dom='BBP pi',rs='PROVED LOCAL / stronger inference REFUTED',as_='ORIGINAL_PROVED',rck=True,rn=RR+': RS-NULL holds for all n<=130 with exact Fractions (max ratio 0.277).',note='Reformulation of TARGET PS in matched sector.',dep=['stack939/fibri_nullius:HNR-01','stack938/transportus_weil_bbp:WBT-03c']),
dict(lid='RS-03X',kind='counterexample',line=225,st='Literal-prefix common-edit history (e_n=j_n/g_n) keeps zero roots, lattice and exact null, has vanishing differential energy and maximal matched energy 1/6: reciprocal sewing does not imply normality.',dom='BBP pi',rs='stronger inference REFUTED',as_='REFUTED',agree=True),
dict(lid='RS-04',kind='identity',line=245,st='C_K^+=C_K^-=(C_K-N_K)/2 with Nyquist term N_K=1/(2K^2) for even K; per-side pullback birth flow C_M^+=d^-2C_K^++(1-d^-2)/12-(N_M-d^-2N_K)/2.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['stack942/quanti_causalis:AQ-06']),
dict(lid='RS-05',kind='theorem',line=283,st='Affine BBP isometry S commutes with conjugation and transported anchored reflection, but RS-ALIAS <l;M|S|h;K>=d^{-1/2}e(-lc/M)1_{16l=h mod K} splits every inherited mode across both signs for d>=3 (sign flip possible at d=1, e.g. K=45045, h=22522, l0=40822): strict sign intertwiner refuted.',
 dom='BBP pi',rs='PROVED LOCAL / fixed sign intertwiner REFUTED',as_='ORIGINAL_PROVED',rck=True,rn='16*40822 mod 45045=22522 checked.'),
dict(lid='RS-06',kind='identity',line=330,st='Affine compression S*G_MS=(1/d)A_16*G_KA_16+((C_M-C_K)/d)Q_0 (inherited response suppressed by 1/d, not the pullback 1/d^2); per-side trace sewing C_M^+=C_K^+/d+(1-1/d)/12+(d-1)/(12d^2K^2).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RR+': operator identity verified exactly entrywise for (K,d,c)=(9,3,5),(15,5,7),(21,3,2),(5,7,3).',dep=['stack942/quanti_causalis:AQ-02','stack942/quanti_causalis:AQ-06']),
dict(lid='RS-07',kind='obligation',line=378,st='Independent bound on literal common matched mode m_B with preserved winding and all-history action OPEN.',dom='BBP pi normality',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack943/rigiditatis_reciprocae:RS-03','stack940/rigiditatis_transversae:TR-04','equivalent_to','matched-sector reformulation of TARGET PS',True),
('stack943/rigiditatis_reciprocae:RS-04','frob934tail/periodi_causalis:PC-05b','specializes','one-sided version of PC birth flow; PC pinned at 40399ba0 (absent from stack tree)',True),
('stack943/rigiditatis_reciprocae:RS-06','frob934tail/periodi_causalis:PC-05','suggests_connection','affine compression 1/d differs from PC chronological pullback 1/d^2 -- different maps, not a contradiction of either statement',True),
('stack943/rigiditatis_reciprocae:RS-03X','stack941/actionis_stressus:AS-07','equivalent_to','common-edit lock mutants (AS-07 has smaller action)',True),
('stack943/rigiditatis_reciprocae:RS-07','frob934tail/metricae_causalis:CM-02','requires','CM exposure comparison cited at 40399ba0',False),
]
