SLUG='stack942/quanti_causalis'; PACKET='research/2026-12-17/principia_quanti_causalis'
COMMIT='d52d05b4'; BRANCH='PR#942 (stack)'; PR=942
PATH=PACKET+'/MANUSCRIPT.md'; DOM='Weyl clock/shift algebra on Z/K; AS common-null fiber; Green-weighted phase stiffness on l^2(Z\\0) and TEX states'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; AQ collides with main selected_finiteband AQ-* and is reused by rigiditatis_reciprocae'
CL=[
dict(lid='AQ-01',kind='identity',line=30,st='Weyl holonomy V^hU^aV^-hU^-a=e(ah/K)I on C_K=Z/L_D; PC pullback J V_K^h=V_M^{dh}J inherits ah/K; cofinal holonomy group is all of Q/Z (no least positive phase).',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Weyl/Heisenberg clock-shift commutation is textbook.',dep=['frob934tail/periodi_causalis:PC-01']),
dict(lid='AQ-02',kind='identity',line=63,st='Radix intertwiner on the AS common-null fiber S_n|k>=|[16dk+c]_M>: S U_K^a=U_M^{16da}S, V_M^h S=e(hc/M)S V_K^{16h}; loop phase inherited exactly; circle states blind to integer edits e_n vs e_n+1 and to sign flips that AS action distinguishes.',dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['stack941/actionis_stressus:AS-01']),
dict(lid='AQ-03',kind='no_go',line=100,st='Action quantization only fixes the ratio A/hbar: normalized area gives hbar_0=1/(2pi), raw count gives K/(2pi); any rescaling preserves all holonomies; positive quadratic costs (AS, CM) cannot be identified with oriented phase.',rs='PROVED CONDITIONAL / REFUTED scale uniqueness',as_='ORIGINAL_PROVED',note='Trivial scale symmetry argument.'),
dict(lid='AQ-04',kind='theorem',line=131,st='L=sum_p(log p)N_p on l^2(N); exact log-wave transport psi_(b,u)=e^{-i(u-t)L}psi_(b,t); differing b cannot be matched by diagonal phases; t!=u kets are not proportional (log2/log3 irrational).',rs='PROVED LOCAL / REFUTED prime-only inference',as_='ORIGINAL_PROVED',dep=['stack936/texturae_arithmeticae:TEX-01']),
dict(lid='AQ-05',kind='identity',line=173,st='Normalized Green density on circle modes C_0=Tr\'H^-1=zeta(2)/pi^2=1/6; Tr\'H^-1 e^{-itL_abs}=zeta(2+it)/pi^2=(1/6)<psi_(2,0)|psi_(2,t)>; gauge-minimized mismatch S_G=C_0(1-|phi|) with Hessian K_G(p,p)=(1/6)p^-2/(1-p^-2)^2 and K_log=(1/6)(log zeta)\'\'(2); no uniform lower bound over prime directions (eigenvalues ->0).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='C_0=1/6 and second derivative -q/(1-q)^2 of log|1-q|/|1-qe^{-i theta}| rederived by hand.',note='1/6 is zeta(2)/pi^2 bookkeeping; packet explicitly denies hbar/6.'),
dict(lid='AQ-06',kind='identity',line=245,st='Cycle compliance G_K(r)=(1-K^-2)/6-r(K-r)/K^2 for H_K=(K^2/2)D*D; C_K=(1-K^-2)/6, point stiffness 1/C_K->6; birth flow C_M=b^-2C_K+(1-b^-2)/6 (holds for any ratio b, not a primality detector).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='G_K(r) verified numerically against Fourier sum for K=3,7,12.',note='Duplicate (factor-2 normalization) of PC-03/PC-05b birth law r_M=b^-2r_L+(1-b^-2)/12 from #934 tail; packet acknowledges recovery.',dep=['frob934tail/periodi_causalis:PC-05b']),
dict(lid='AQ-07',kind='obligation',line=303,st='Authentic AS<->CM response transport (bridge B between innovation and mixed-sheet coordinates), absolute calibration, winding stress OPEN.',rs='OPEN',as_='PROPOSED_ROUTE',dep=['frob934tail/metricae_causalis:CM-03','stack941/actionis_stressus:AS-02']),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack942/quanti_causalis:AQ-01','frob934tail/periodi_causalis:PC-01','requires','"PC-01 uses the true divisor pulse journal" MANUSCRIPT.md:32; pinned to 40399ba0 (absent from stack tree)',True),
('stack942/quanti_causalis:AQ-06','frob934tail/periodi_causalis:PC-05b','equivalent_to','same birth renormalization law (Green trace scale x2)',True),
('stack942/quanti_causalis:AQ-07','frob934tail/metricae_causalis:CM-03','requires','CM mixed-sheet action S_CM cited at 40399ba0',True),
('stack942/quanti_causalis:AQ-06','frob934tail/metricae_causalis:CM-02','requires','"General non-scalar weights as in CM-02" MANUSCRIPT.md:297',True),
('stack942/quanti_causalis:AQ-05','stack936/texturae_arithmeticae:TEX-02','specializes','Green trace equals overlap of TEX states at b=2',True),
]
