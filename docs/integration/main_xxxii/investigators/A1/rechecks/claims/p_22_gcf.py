SLUG='stack937/campi_gaussiani'; PACKET='research/2026-12-17/principia_campi_gaussiani'
COMMIT='18f3c33b'; BRANCH='PR#937 (stack)'; PR=937
PATH=PACKET+'/MANUSCRIPT.md'; DOM='l^2(Z) heat carrier H=pi D^2 with integer-comb (zeta) and BBP-mask (a_{8k+j}=16^-k c_j) boundary functionals; BBP tail T_N'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/certificate.json',PACKET+'/fourier_probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; GCF unregistered on main (main has GKR/GPK etc.)'
CL=[
dict(lid='GCF-01',kind='identity',line=43,st='One heat carrier exp(-uH) on l^2(Z): integer comb gives theta and completed Lambda (classical); BBP mask M_B gives B(u)=sum a_n e^{-pi u n^2}, Z_B(1)=pi, T_N=(1/16)Tr[M_B(A+8N)^-1], Tr(M_B e^{-vA})=C(e^-v)/(1-e^{-8v}/16), C(z)=4z-2z^4-z^5-z^6; heat readout faithful on even polynomially bounded marks.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Repackaging of BBP series and theta; subordination identity classical.',dep=['main:research/2026-12-12/principia_bifurcationis_bbp:BF-08']),
dict(lid='GCF-02',kind='theorem',line=123,st='BBP mask has sum a_n=0, sum a_n n^2=-112, so B(u)=112 pi u+O(u^2), Fourier transform 224pi^2x^2+O(x^4); completed BBP Mellin transform has a simple pole at s=-2 (residue 224pi), Z_B(0)=0, Z_B(-2)=-112; hence no conductor-one s<->1-s self-reflection.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='sum j c_j=-15, sum j^2 c_j=-89, geometric sums 16/15,16/225 give -112 (by hand).'),
dict(lid='GCF-03',kind='theorem',line=157,st='Exact factorization C(z)=(1-z)(4z+4z^2+4z^3+2z^4+z^5) gives T(x)=int (x+a)^-2 dnu(a) with nu the law of a=8G+J+U (P(G=k)=15*16^{-k-1}, P(J=j)=d_j/15, U uniform), equivalently a positive 4D radial Gaussian mixture int_{R^4} exp(-(x+a)|z|^2)d^4z/pi^2; T(8N)=T_N.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='polynomial factorization expanded by hand; T(8N) from nu matches direct BBP tail sums to 1e-17 for N=0..5 (T_0=pi/16).',note='Clean exact identity; positivity is of the tail kernel, not of any signed prime form.'),
dict(lid='GCF-04',kind='theorem',line=221,st='E a=7/2, E a^2=55/3; (x+7/2)^-2<=T(x)<=(x+1)^-2; T(x)=x^-2-7x^-3+55x^-4+O(x^-5); effective dimension 4x/(x+7/2)<=d_eff<=4x/(x+1); rescaled law is accepted Gamma(2,1) with TV<=7/x.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='E G=1/15, E J=37/15, E a=7/2 by hand.',dep=['stack937/campi_gaussiani:GCF-03','main:research/2026-12-12/principia_bifurcationis_bbp:BF-10']),
dict(lid='GCF-05',kind='identity',line=276,st='Unitary W f=e^{i theta} r f maps radial L^2(R^4) onto the m=1 sector of L^2(R^2), intertwining the radial Laplacian with the planar Laplacian plus 1/r^2.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Standard dimension-shift of radial Laplacians.'),
dict(lid='GCF-06',kind='counterexample',line=307,st='Controls: comb perturbation at +-2 invisible to BBP readout breaks self-sewing; mutated polynomials z or (1-z)^2 z give dimensions 2 or 6; seed shift U_0=b leaves all radial invariants while changing the selected phase (b=-alpha locks to zero): radial weight cannot imply pi normality.',rs='PROVED LOCAL countermodels',as_='REFUTED',agree=True),
dict(lid='GCF-07',kind='obligation',line=340,st='Boundary-specific signed/phase-sensitive completion in the shared carrier OPEN (RH: signed Weil; BBP: Cesaro decay of e(h 16^N alpha)).',rs='CONJECTURED research pathway',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack937/campi_gaussiani:GCF-01','frob934tail/triadis_adjoint:TF-03','requires','"integer-comb restriction of TF, read-only sibling at 3157ae35" MANUSCRIPT.md:18 (target absent from stack tree)',True),
('stack937/campi_gaussiani:GCF-06','frob934tail/triadis_adjoint:TF-02','requires','"see AR and TF-02" MANUSCRIPT.md:317',True),
('stack937/campi_gaussiani:GCF-05','frob934tail/filorum_causalium:CRST-01','suggests_connection','CRST cited as separate read-only sibling (MANUSCRIPT.md:303)',False),
('stack937/campi_gaussiani:GCF-04','main:research/2026-12-12/principia_bifurcationis_bbp:BF-10','generalizes','quantifies BF-10 Gamma(2) endpoint',True),
('stack937/campi_gaussiani:GCF-06','frob934/stress_transport:IT-07','equivalent_to','seed-shift/wrong-root countermodel to normality inference',True),
]
