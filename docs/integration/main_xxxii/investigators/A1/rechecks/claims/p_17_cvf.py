SLUG='frob934tail/campi_virtualis'; PACKET='research/2026-12-17/principia_campi_virtualis'
COMMIT='21cbd672'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='L^2(R/Z) sawtooth/Bernoulli fields, transfer operators T_b, seam combs and cyclic finite charts'
TESTS=['tests/test_virtual_field_resolution.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (CVF unregistered on main; reused by automatorum_causalium on same tail)'
CL=[
dict(lid='CVF-01',kind='theorem',line=37,st='For alpha>1/2, simultaneous L^2 mean-zero solutions of b^alpha T_b f=f for all primes b are exactly fhat(+-n)=c_+-/n^alpha; for a proper subset of primes many more solutions exist; at alpha=2 the real even normalized solution is r(x)=B_2({x})/2=1/12-x(1-x)/2, unique mean-zero solution of -r\'\'=delta_0-1.',
 rs='PROVED CONDITIONAL, classical periodic Bernoulli ingredients',as_='ORIGINAL_PROVED',note='Classification is elementary multiplicative-function argument; Bernoulli multiplication classical.'),
dict(lid='CVF-02',kind='theorem',line=103,st='Oriented primitive g_theta(x)=1/2-{x-theta} is the unique mean-zero L^2 solution of Dg=delta_theta-1 with phase law arg ghat(n)=-2pi n theta-(pi/2)sgn n; any all-pass multiplier u_n gives the same autocorrelation r (e.g. real even 1/(2pi|n|) obeys all prime fixed-point equations) but only u_n=e^{-2pi i n theta} realizes an oriented translated source.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Phase non-identifiability from autocorrelation is classical; the all-prime fixed-point example is a nice explicit counterexample.'),
dict(lid='CVF-02X',kind='counterexample',line=140,st='Real even coefficients 1/(2pi|n|) satisfy T_b f=b^-1 f at every prime and have autocorrelation r, yet are not the oriented primitive: covariance + all-prime renormalization do not fix amplitude phase.',rs='countermodel',as_='REFUTED'),
dict(lid='CVF-03',kind='identity',line=168,st='Finite native amplitude u_L(a)=(L-1-2a)/(2L) solves (I-U_L)u=1_{a=0}-1/L; DFT phase -pi/2+pi k/L (half-cell convention); autocorrelation r_L(t)=r(t/L)-1/(12L^2); for M=bL two orthogonal digit reshapes (angular vs chronological) give inherited/born variances (v_L, L^-2 v_b) vs (b^-2 v_L, (1-b^-2)/12).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934tail/periodi_causalis:PC-05b']),
dict(lid='CVF-04',kind='identity',line=241,st='Mixed-radix resolution of the ramp: h_j=L_{j-1}^-1 d_{b_j}(L_{j-1}x) with disjoint Fourier bands; partial sums equal cell averages u_{L_m}(floor(L_m x)); ||g-partial||_2^2=1/(12L_m^2); band energies (L_{j-1}^-2-L_j^-2)/12.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Mixed-radix (Cantor) digit expansion of the sawtooth; textbook.'),
dict(lid='CVF-05',kind='theorem',line=325,st='For seam combs mu_{L,theta}, mu_{M,phi} (M=bL): zero leakage into the persistent tail <=> M(phi-theta) in Z <=> coarse grid inside fine grid; exact leakage ||P_M h||^2=t(1-t)/M^2 with t={M(phi-theta)}; total cost (L^-2-M^-2)/12+t(1-t)/M^2; cumulative action is minimized iff every stage is locked while endpoint fixed points cannot certify the path.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='t(1-t)/M^2=2M^-2[r(0)-r(t)] checked by hand.',note='Phase locking is a conditional variational selection, not a dynamics theorem (packet says so).'),
dict(lid='CVF-05b',kind='certificate',line=429,st='Exact finite seam compiler on C_K (L|M|K): discrete h coefficients and norms equal the continuum values with no quadrature error.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934tail/campi_virtualis:CVF-05']),
dict(lid='CVF-06',kind='identity',line=500,st='Aliased spectral weights sigma_L(k)=sum_{n=k mod L}1/(4pi^2n^2)=|uhat_L(k)|^2, zero bucket 1/(12L^2); normalized Prob(N=n)=3/(pi^2 n^2) has Prob(L|N)=L^-2 and scale self-similarity (=NC-05/07 Gibbs at beta=2); W_L|n>=|n mod L>|floor(n/L)> isometric encoder.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Partial-fraction identity sum 1/(n+x)^2=pi^2/sin^2(pi x) and zeta(2)=pi^2/6 are classical; packet acknowledges classical identity.'),
dict(lid='CVF-07',kind='obligation',line=590,st='Authenticate local inverse-response action and channel orientation under SUCC/FUCC continuation, incl. selected BBP phases and completed signed Weil test.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/campi_virtualis:CVF-03','frob934tail/periodi_causalis:PC-05b','proves','recovers PC-05b stress law from literal amplitude (MANUSCRIPT.md:225)',True),
('frob934tail/campi_virtualis:CVF-06','frob934tail/numerorum_causalium:NC-07','equivalent_to','n^-2/zeta(2) Gibbs state',True),
('frob934tail/campi_virtualis:CVF-01','frob934/stress_transport:IT-01','suggests_connection','same Bernoulli kernel K(t)=2r(t) used as Green energy in IT-01',True),
]
