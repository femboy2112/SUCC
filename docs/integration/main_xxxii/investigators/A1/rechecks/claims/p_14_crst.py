SLUG='frob934tail/filorum_causalium'; PACKET='research/2026-12-17/principia_filorum_causalium'
COMMIT='3157ae35'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='split bilinear forms on H_S+H_F; 1+1 Lorentzian null-coordinate metrics; classical bosonic string'
TESTS=['tests/test_causal_rail_string.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/PHYSICS/ or wiki interpretation page (not a mathematical theorem supplement); CRST prefix unregistered on main'
CL=[
dict(lid='CRST-01',kind='construction',line=31,st='B_V(w,w\')=-Re<w,J_V w\'> with J_V=[[0,V*],[V,0]] is a split (d,d) pairing; on unit rails k=1-||Va-b||^2/2; partial isometry VP activates one hyperbolic plane per matched direction; invariance under one reciprocal dilation forces the off-diagonal (null-coordinate) form.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Canonical split form on E+E* and its eigenspaces are textbook linear algebra.'),
dict(lid='CRST-02',kind='theorem',line=139,st='A causal quadrant order plus a positive C^2 joint area density k determines the unique time-oriented Lorentzian metric ds^2=-2k du dv.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Standard (conformal structure from null cones + volume).'),
dict(lid='CRST-03',kind='identity',line=176,st='For ds^2=-2k du dv: R=(2/k)d_u d_v log k; flat iff k=f(u)g(v); cell cross-ratio log C_cell=(1/2)int R dmu telescopes under sewing; on unit rails R=-d_uv/k^2-d_u d_v/(2k^3); example k=cos(u-v), R=2/cos^3(u-v).',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Classical 2D curvature (Liouville) formula; discrete cross-ratio is a Gauss-Bonnet discretization.',rck=True,rn='R for k=cos(u-v) rederived (d_u d_v log cos(u-v)=sec^2).'),
dict(lid='CRST-04',kind='theorem',line=222,st='Pure-rail tangents X_u=(a,0), X_v=(0,b) integrate only to X=(A(u),B(v)) with X_uv=0; finite characteristic rule X_ij=X_i0+X_0j-X_00; null closure alone does not imply it (Minkowski 4-corner crucible D=(0,-1,-1)); naive discrete action admits checkerboard solutions.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='d\'Alembert solution and characteristic grid rule are classical; the crucible is a correct trivial counterexample.',rck=True,rn='four null edges and D=(0,-1,-1) checked by hand.'),
dict(lid='CRST-05',kind='no_go',line=307,st='One-time null lift E=(lambda,|a|^2/2lambda,a): k=(lambda mu/2)||a/lambda-b/mu||^2; any chiral flat-target embedding has cross matrix rank<=target dimension, so k=exp(uv) admits no fixed finite flat target (Vandermonde rank grows).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary but correct rank obstruction.'),
dict(lid='CRST-06',kind='theorem',line=388,st='Under metric-only, first-order, reparametrization-invariant hypotheses the Lagrangian is -T sqrt(-det gamma) (Nambu-Goto); mismatch cost (T/2)int||Va-b||^2 = T int du dv - T int k on fixed calibration; T is not fixed by compatibility.',
 rs='PROVED CONDITIONAL',as_='CLASSICAL',agree=False,dis='Nambu-Goto uniqueness under these hypotheses is textbook; T-scaling no-go trivial.'),
dict(lid='CRST-07',kind='theorem',line=441,st='Polyakov variation gives Virasoro constraints X_u^2=X_v^2=0; classical Witt brackets {L_+-[f],L_+-[g]}=+-L_+-[fg\'-f\'g]; periodic sewing yields integer mode labels; rotating open string J=E^2/(2 pi T).',
 rs='PROVED CONDITIONAL',as_='CLASSICAL',agree=False,dis='Standard classical bosonic string (Tong ch.1-2); packet cites it.',rck=True,rn='E=pi T L, J=pi T L^2/2 => J=E^2/(2 pi T) checked.'),
dict(lid='CRST-08',kind='identity',line=566,st='Quantum Virasoro central term D(m^3-m)/12 from (D/2)sum k(m-k); D=26 only with c=-26 ghosts in the conventional bosonic string; not a SUCC prediction.',rs='CLASSICAL / CONDITIONAL',as_='CLASSICAL',rck=True,rn='sum_{k=1}^{m-1}k(m-k)=(m^3-m)/6 algebraically.'),
dict(lid='CRST-09',kind='conjecture',line=603,st='Causal-rail reading of worldsheet geometry: physical calibration of signed pairing, time-pair selection, tension units and quantization are OPEN.',rs='OPEN',as_='PHYSICAL_INTERPRETATION'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/filorum_causalium:CRST-01','main:docs/GEOMETRY_FRONTIER.md:CT-07','generalizes','drops integer-clock requirement on adjoint swap J_V',True),
('frob934tail/filorum_causalium:CRST-01','frob934tail/triadis_adjoint:TF-05','suggests_connection','retained complement / dormant pairing',False),
('frob934tail/filorum_causalium:CRST-01','stack935/triadis_adjunctae:TA-07','equivalent_to','both posit rails/adjoint/trace as dagger-category ingredients for a string reading; TA-07 conjectural, CRST builds classical string explicitly',False),
]
