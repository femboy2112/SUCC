SLUG='stack936/texturae_arithmeticae'; PACKET='research/2026-12-17/principia_texturae_arithmeticae'
COMMIT='6de0ff42'; BRANCH='PR#936 (stack)'; PR=936
PATH=PACKET+'/MANUSCRIPT.md'; DOM='exponential-family pure states psi_(a,t)=e^{(a/2+it)x}/sqrt Z(a) on l^2(N) (Gibbs/zeta) and on L^2(Phi dx) (completed xi)'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/certificate.json',PACKET+'/certificate_refined.json',PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (TEX unregistered on main)'
RT='/home/claude/scratch/A1/rechecks/tex.py'
CL=[
dict(lid='TEX-01',kind='construction',line=33,st='Marked pairing psi_(b,t)=zeta(b)^{-1/2} sum n^{-b/2-it}|n,n> with unitary phase and nonunitary tilt controls; pure forward/inverse phase clocks give rank<=1 (crucible).',rs='PROVED LOCAL for this marked preparation',as_='ORIGINAL_PROVED'),
dict(lid='TEX-02',kind='theorem',line=82,st='For exponential rays: QGT Q=V[[1/4,i/2],[-i/2,1]], metric g=V(da^2/4+dt^2), Berry curvature F=V da^dt saturates |F|=2 sqrt(det g); prime specialization mu=zeta\'/zeta, V=sum k(log p)^2 p^{-kb}.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Fubini-Study/QGT of an exponential family (Provost-Vallee 1980, cited) and saturation for complex-rank-one Q are classical; arithmetic specialization is trivial.'),
dict(lid='TEX-03',kind='theorem',line=141,st='Exterior Gaussian curvature K=-2Var_q(ell)/V<0; single prime K_p=-4 exactly (Poincare disk in lambda=p^{-a/2-it}); K=-4 sum w_p^2-(2/V)Var_w(d_p); K->-4 as b->1+; V(b) on b>1 determines the Dirichlet source among positive marked models.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RT+': K_p=-4 numerically (finite difference) at p=3,a=1.7; (log V_p)\'\'=2V_p by hand.',note='Product of hyperbolic disks with shared parameter; mixing formula is a correct elementary computation.'),
dict(lid='TEX-04',kind='certificate',line=208,st='Completed theta sheet: V_Xi(b-1/2)=V_zeta(b)+sum_{n>=1}(b+2n)^-2-(b-1)^-2 (pole cancels Euler divergence); certified 0.324814329<=K_Xi(0)<=0.5129845767 (positive at center), K_Xi(27/2)<0, K_Xi~-4/b in tails: at least one Gaussian-curvature zero in (0,27/2) and its mirror.',
 rs='PROVED LOCAL; strict center sign rigorously enclosed',as_='EXACT_FINITE_CERTIFICATE',rck=True,
 rn=RT+': Simpson quadrature of the theta kernel gives M0=0.49712077819 (=xi(1/2)), kappa4=-4.461e-4, K_Xi(0)=0.41779 (inside interval); at b=14 VV\'\'-V\'^2=9.36e-7>0, K=-0.091<0. Correction formula rederived from log xi. Float recheck.',
 note='Curvature zeros are not zeta zeros (packet says so).',dep=['frob934/rigiditatis_adjunctae:AR-05']),
dict(lid='TEX-05',kind='construction',line=346,st='Same-address matching m|n,r>=delta|n>, Delta=m*: special commutative dagger Frobenius algebra at finite cutoff; fusion m(psi_b,t (x) psi_c,u)=sqrt(Z(b+c)/(Z(b)Z(c))) psi_{b+c,t+u}; genus-one trace = N diverges.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Classical commutative Frobenius algebra/2D TQFT of a finite set (Kock, cited); fusion formula trivial.'),
dict(lid='TEX-06',kind='no_go',line=417,st='Continuum pointwise multiplication on L^2(Phi dx) is unbounded; finite-cell Frobenius handle operator diag(1/w_i) and closed genus-g sum w_i^{1-g} diverge under refinement; no bounded continuum pair-of-pants.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary.'),
dict(lid='TEX-07',kind='theorem',line=470,st='Maximum relative entropy at fixed E x selects P_a: D(Q||P_a)=S_nu(P_a)-S_nu(Q)>=0; D(P_a||P_c) formula; Fisher metric V da^2 = 4x tilt part of Fubini-Study.',rs='PROVED LOCAL conditional',as_='CLASSICAL',agree=False,dis='Gibbs variational principle / maximum entropy (Jaynes) is textbook.'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack936/texturae_arithmeticae:TEX-04','frob934/rigiditatis_adjunctae:AR-05','requires','completed theta kernel Phi',True),
('stack936/texturae_arithmeticae:TEX-04','frob934tail/triadis_adjoint:TF-01','equivalent_to','same L^2(Phi dx) exponential-state chart (TF-01 on #934 tail, independently re-derived on #936)',True),
('stack936/texturae_arithmeticae:TEX-05','frob934tail/filorum_causalium:CRST-07','suggests_connection','2D sewing skeleton vs classical string; both disclaim physics',False),
('stack936/texturae_arithmeticae:TEX-03','frob934/rigiditatis_adjunctae:AR-04','requires','triangular primitive inversion for source identification',True),
]
