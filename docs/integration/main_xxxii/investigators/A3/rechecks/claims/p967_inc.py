PACKET='principia_rigiditatis_inclusionis'; PR=967
DEST='docs/CLAIM_SUPPLEMENT_PI_* (conditional-cell contraction)'
R='/home/claude/scratch/A3/chk967.py'
CLAIMS=[
dict(local_id='I1',kind='theorem',line=71,statement='Within an active segment of depth d, for 1<=k<=d: b_m=16^{m-n}b_n+sum_{j in E_{d,k}∩(n,m]}16^{m-j}3^d r_j mod 3^k, event calendar = union of classes 8j-7,8j-3,2j-1,4j-1 = 0 mod 3^{d-k+1}; at most 4(1+3^k) events per segment; ord_{3^k}16=3^{k-1}.',
 repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': exact on window a=5 (N in [61,92)), all k=1..5, 150 checks.',deps=['principia_rigiditatis_acquisitionis:AR-01']),
dict(local_id='I2',kind='theorem',line=157,statement='Occupancy of a conditional bin by B\' progression samples of step A\' at fixed depth d: <=min{B\', B\'/3^{max(0,k-1-v3(A\'))}+5+4*3^k} for 1<=k<=d-1-r-nu.',repo_status='disclosed',audited='ORIGINAL_PROVED',deps=['principia_rigiditatis_inclusionis:I1']),
dict(local_id='I3',kind='corollary',line=181,statement='Fixed word, expanding segments: max_m n_m <<_h sqrt(B)+3^{r+nu}, uniform in v,r,t0.',repo_status='disclosed',audited='ORIGINAL_PROVED',deps=['principia_rigiditatis_inclusionis:I2']),
dict(local_id='I4',kind='theorem',line=219,statement='Conditional-cell RMS of normalized signed raw work: ||f/B||_{L2(t0,r)} <<_h w(B^{-1/4}+R^{-1/2}), R=3^{E-1-r}; conditional mean <<w/R^2; for r=floor(sigma(E-1)), <<w(B^{-1/4}+B^{-(1-sigma)/2}).',
 quantifiers='fixed word; all t0, r; B->infty',repo_status='disclosed',audited='ORIGINAL_PROVED',
 notes='Averaged/transverse cancellation over the Galois (principal-unit) group cell — NOT the literal identity embedding (R=1 gives O(1)).',deps=['principia_rigiditatis_inclusionis:I3','principia_rigiditatis_operis_relativi:R4','principia_rigiditatis_mangoldtianae:MANG-4']),
dict(local_id='INC-6',kind='counterexample',line=265,statement='Reflected support duality ||3^r 1_C|| * ||R 1_{0}|| = sqrt(Q); hostile g=1_{0} has all Fourier bins tiny, RMS R^{-1/2} in every identity cell but g(0)=1: cell contraction does not force identity evaluation.',
 repo_status='Refuted (inference); disclosed (pairing)',audited='ORIGINAL_PROVED',notes='Elementary; correctly isolates the missing arrow. local_id assigned by auditor.',deps=['principia_rigiditatis_inclusionis:I4']),
dict(local_id='I5',kind='theorem',line=342,statement='Resonant e=d+1 block: F(j)=c\'Z^j-3b\'X^j, X=16^{3A}, Z=16^{3C} (v3(X-1)=2, v3(Z-1)=3); second divided difference at any three distinct nonnegative integers has 3-adic valuation exactly 5; each relative value class mod 3^k contains <=2 residue classes of subindices mod 3^u.',
 repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': 200/200 random (H,s0,b,c,nodes) cases give valuation exactly 5.',deps=['principia_rigiditatis_inclusionis:I1']),
dict(local_id='I6',kind='corollary',line=381,statement='Relative phasor overlap A_v(t)=B^{-1}sum e^{2pi i v a_t(U_M-U_N)}: max occupancy <<B^{2/3}+sqrt(B 3^{r+nu}); ||A_v||_{L2(t0,r)} <<_h B^{-1/6}+3^{nu/4}R^{-1/4}.',repo_status='disclosed',audited='ORIGINAL_PROVED',deps=['principia_rigiditatis_inclusionis:I5','principia_rigiditatis_inclusionis:I2']),
dict(local_id='INC-DARK',kind='conjecture',line=438,statement='Bound on signed sum at identity after full contraction to R=1 (phase-sensitive control of elevated signed Fourier coefficients).',repo_status='Dark',audited='CONJECTURE',deps=['principia_rigiditatis_inclusionis:INC-6']),
]
