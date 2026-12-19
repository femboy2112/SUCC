SLUG='frob934/stress_transport'; PACKET='research/2026-12-16/principia_stress_transport'
COMMIT='ce6e8d6d'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='base-16 BBP pi digit recursion U_n=16U_{n-1}+r(n); equal-weight circle clouds with Bernoulli Green kernel K(t)={t}^2-{t}+1/6'
TESTS=['tests/test_bbp_stress_transport.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (IT collides with main principia_interioris/reconstructionis/infinity_thread IT-*; manuscript title says TRANSPORTUS INTERFERENTIAE but dir is stress_transport)'
RI='/home/claude/scratch/A1/rechecks/it.py'
OBJ='pr933:research/2026-12-15/principia_objectivitatis:'
CL=[
dict(lid='IT-01',kind='identity',line=40,st='For N equal-weight points: J=N^-2 sum K(t_j-t_i)=1/(6N^2)+(2/N)sum(t_(i)-tbar+1/2-s_i)^2; with midranks, J=2E rho^2+F, F=sum c_g^3/(6N^3), E rho=0, rho_j=(2N)^-1 sum_i k(t_j-t_i), |rho|<=1/2.',
 q='all finite clouds incl. ties',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RI+': (2) and rho=(2N)^-1 sum k verified exactly on 300 random rational clouds with ties.',note='Closely related to classical L2-discrepancy / Koksma-type rank formulas; exact tie version is a clean identity.'),
dict(lid='IT-02',kind='identity',line=68,st='K(u+delta)-K(u)=k(u)delta+delta^2-L(u,delta) with L>=0 (seam loss); W=J(mu\')-J(mu)=4Cov(f,rho)+2Var(f)-sum L; |sqrt(J\'-1/(6N^2))-sqrt(J-1/(6N^2))|<=sqrt2 sigma_f.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RI+': (3) verified exactly on all 40x79 rational grid pairs u in [0,1).',dep=['frob934/stress_transport:IT-01']),
dict(lid='IT-03',kind='identity',line=99,st='Signed rank current: rho\'_j-rho_j=f_j-fbar-N^-1 sum_i omega_ij (half-winding omega); radix step rho^T=b rho-chi with routing defect chi; J(mu)-b^-2J(T_*mu)=(4/b)E(rho chi)-(2/b^2)E(chi^2)+F-b^-2F_T.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Algebraic identities on finite clouds; (6c) not machine-rechecked by A1.',dep=['frob934/stress_transport:IT-02']),
dict(lid='IT-04',kind='lemma',line=148,st='r(n)=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)], s=8n-7 (positive); 15/(32t^3)<=-r\'(t)<=15/(4t^3); in the cone B<=n<n+l<=3B-2 kick differences are strictly negative for large B, and the refractory seam lemma bounds downward seam events by 1+floor((L-1)/(R(A)+1)).',
 dom='BBP pi recursion',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RI+': positive split checked exactly n=1..199.'),
dict(lid='IT-05',kind='theorem',line=193,st='Exact transport law S_{B,B,m}=(1-b^-2)sum J_{j,m}+b^-2(J_0-J_B+sum W_j); for 1<=m<=B^{2-eps}: total seam work O(m/(B log B)), rank innovation from source kicks sum E|rho\'-rho|^2=O(B/log B+m/B)=o(B), Green work O(m/B+m^2/B^3+m/(B log B)); variance constant (15/64)^2/3[log(4096/729)-61/36].',
 dom='BBP pi recursion',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RI+': integral int_1^2 da/(a^3(a+1)^3)=0.031647990266 matches log(4096/729)-61/36 (midpoint quadrature).',
 note='Bounds only the directly injected part; total selected stress (TARGET PS) OPEN.',dep=['frob934/stress_transport:IT-04',OBJ+'OB-58']),
dict(lid='IT-06',kind='theorem',line=274,st='Fresh primes p=1 mod 4 at BBP poles p=8t-7 or 8t-3 force p|m*den(s) for any exact scaled phase equality U_l(s)=U_n(s); with PNT in APs, tie floor sum_j F_{j,m}=o(B) for the authentic zero seed at polynomially bounded m.',
 dom='BBP pi recursion',hyp=['PNT for modulus 4 (imported)'],rs='PROVED LOCAL; classical PNT-AP for limit',as_='ORIGINAL_PROVED',note='Pays exact-collision floor only; near-collisions unpaid.'),
dict(lid='IT-06T',kind='obligation',line=330,st='Remaining selected target at m=1 equivalent (via inherited OB-45/58 and TARGET PS) to pure rank displacement sum_j E_i rho_{j,i}^2=o(B) on raw clouds before radix push.',dom='BBP pi normality',rs='unpaid inequality (OPEN)',as_='CONJECTURE',dep=['frob934/stress_transport:IT-06',OBJ+'OB-45',OBJ+'OB-58','main:docs/principia/PROOF_SPINE.md:TARGET PS']),
dict(lid='IT-07',kind='algorithm',line=340,st='Exact O(B log B)-operation Fenwick sweep computing J for all B sliding windows and OB-58 G_0; hostile root s=-b^-L U_L(0) obeys all local transport bounds but has stress ->(1-b^-2)/6 per depth, so (17) cannot be inferred from (11)-(12).',
 dom='BBP pi recursion',rs='PROVED LOCAL algorithm and countermodel',as_='ORIGINAL_PROVED',note='Countermodel is the inherited OB soft-action obstruction (acknowledged).'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/stress_transport:IT-05','pr933:research/2026-12-15/principia_objectivitatis:OB-58','requires','window pair multiplicity w_B from OB-58 (unmerged PR #933)',True),
('frob934/stress_transport:IT-06T','main:docs/principia/PROOF_SPINE.md:TARGET PS','equivalent_to','"equivalently TARGET PS" MANUSCRIPT.md:330',False),
('frob934/stress_transport:IT-07','frob934/stress_transport:IT-06T','contradicts','wrong-root countermodel blocks inferring (17) from (11)-(12) (not a refutation of (17))',True),
]
