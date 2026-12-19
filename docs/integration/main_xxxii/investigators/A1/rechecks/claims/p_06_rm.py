SLUG='frob934/renormalisationis_multiclock'; PACKET='research/2026-12-16/principia_renormalisationis_multiclock'
COMMIT='99697087'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='completed Weil form on growing apertures; shortcut Collatz affine words'
TESTS=['tests/test_multiclock_renormalisation.py']; RECEIPTS=[PACKET+'/certificate.json',PACKET+'/transport_probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (RM unregistered on main; main has RMS bare prefix only)'
RR='/home/claude/scratch/A1/rechecks/rm.py'
CL=[
dict(lid='RM-01',kind='theorem',line=40,st='For F_L=AI+U_LU_L*-V_LV_L* with fixed common-parity banks on [-L/2,L/2]: F_L>=0 iff S_L=I-A^{-1}(G_--- G_-+K^{-1}G_+-)>=0; dS/dL=-A^{-1}h_Lh_L*, h_L=g_-(L)-G_-+K^{-1}g_+(L); S_{L1}=S_{L0}-J, S_{L1}>0 iff ||S_{L0}^{-1/2}JS_{L0}^{-1/2}||<1; (log det S)\'=-A^{-1}h*S^{-1}h.',
 q='fixed bank, single activation era',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='derivative of Schur complement rederived by hand (endpoint outer products, parity).',note='Standard Woodbury/Schur calculus applied to aperture flow.'),
dict(lid='RM-02',kind='theorem',line=117,st='At activation length l=k log p the torus diagonal jumps by -2w cos(t_n l) but sum_n(D_n^new-D_n^old)|f^_n|^2=0 for supp f in I_l (exact phase cancellation); truncated seam error <=2wE(f)/log(2+N); clipping x->x_- does not commute with zero-net updates (explicit witness (2,-1)->(1,0)).',
 rs='PROVED LOCAL; uniform cofinal estimate OPEN',as_='ORIGINAL_PROVED',dep=['frob934/activationis_multiclock:AM-02','frob934/activationis_multiclock:AM-03']),
dict(lid='RM-03',kind='theorem',line=200,st='At L=139/100 the endpoint closure under +-log2,+-log3,+-2log2 gives 13 cells; the 7-vertex fiber contains a phase-flat triangle (a,a,2a) with two tails; tr C^3=6w2^2w4 and inclusion-exclusion fifth trace 20 w2^2w3^2w4 (unit masks 0,0,0,0,0,30,0,50); prime-only cycle space dimension 1.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RR+': enumerated the stated 7-vertex edge list; unit fifth traces [0,0,0,0,0,30,0,50], incl-excl 20, tr^3=6.',dep=['frob934/activationis_multiclock:AM-01']),
dict(lid='RM-04',kind='lemma',line=270,st='Multi-image parity: Q=sum D_n|f^_n|^2+sum_{j>=0}c_j(u_ju_j*-v_jv_j*), c_0=(1-e^{-P/2})^{-1}, c_j=e^{-a_jP}/(1-e^{-a_jP}); higher images positive on even, negative on odd tests; odd tail eta_J bound.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934/activationis_multiclock:AM-03']),
dict(lid='RM-05',kind='theorem',line=303,st='For every f in C_c^inf on an interval of length <=139/100 (contacts log2, log3, log4=2log2): Q(f,f)>=1e-14||f||^2.',
 q='all tests on fixed support',pf='P=6, alpha=13/4, N=3300, J=4 image rungs; 337 even / 340 odd Schur matrices certified by integer Cholesky residual <delta=5e-14.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,
 rn=RR+': float rebuild: gamma(t_N)-2W=3.3679447495 (matches), 337 deficits (matches), lambda_min(S_e)~1.2e-13 (>5e-14 but at double-precision noise level), lambda_min(S_o)>=2e-12. Consistent; not independently decisive for the even sign.',
 note='Margin 1e-14 is razor-thin; certificate correctness rests on the repo integer residual verifier. Also: one-image lower model has certified negative Rayleigh vector (refutes that lower model only).',dep=['frob934/activationis_multiclock:AM-05','frob934/renormalisationis_multiclock:RM-04']),
dict(lid='RM-06',kind='theorem',line=356,st='Shortcut Collatz affine words T_w(x)=(3^k x+c_w)/2^n: commutator of T1T0 and T0T1 is translation by 1/4 (nonzero affine holonomy with flat log winding); adjacent 10->01 swap at bit j with s later odd steps changes c by 2^j3^s, invisible mod 2^h3^r iff h<=j and r<=s, sharp detection threshold h+r>n-2; odd-modulus commutator Dirichlet spectrum 4sin^2(pi r/q) has gap ->0.',
 dom='Collatz shortcut map; affine words over Q and Z/q',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary; correct.',dep=['main:research/2026-12-14/principia_pyramidis:PY-03']),
dict(lid='RM-06X',kind='counterexample',line=420,st='Legal words 01101101 (x=6390->6068, descends) and 01011101 (x=18->20, rises), (n,k)=(8,5), Delta c=108, same slope 243/256 and same source/target/offset residues mod 108: a fixed 2/3-phase bank with endpoint residues cannot decide block descent.',
 dom='Collatz',rs='REFUTED at h=2,r=3 (finite phase bank decides block descent)',as_='REFUTED',rck=True,rn=RR+': both parity gates iterated exactly; c_w=638,746; ends 6068,20; residues 18,20,98 mod 108 match.'),
dict(lid='RM-06G',kind='refutation',line=399,st='No uniform bare commutator spectral gap under odd-modulus refinement (least eigenvalue 4sin^2(pi/q)->0 along q=5^m).',dom='Collatz',rs='REFUTED',as_='REFUTED',note='Exact eigenvalues; trivial.'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/renormalisationis_multiclock:RM-05','frob934/activationis_multiclock:AM-05','generalizes','aperture 1.39 > 1.11; adds log4',True),
('frob934/renormalisationis_multiclock:RM-06','main:research/2026-12-14/principia_pyramidis:PY-03','requires','affine word formula and offsets',True),
('frob934/renormalisationis_multiclock:RM-06X','frob934/assimilatio_frobenii:AF-09','suggests_connection','both: finite spectral/phase records blind to Collatz descent',True),
('frob934/renormalisationis_multiclock:RM-01','frob934/activationis_multiclock:AM-04','generalizes','Schur capacity flow',True),
]
