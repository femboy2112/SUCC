SLUG='frob934/pisot_adelici'; PACKET='research/2026-12-16/principia_pisot_adelici'
COMMIT='9b628577'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='shortcut Collatz affine packets over Q, Z_2; S-unit slopes 2^u3^v'
TESTS=['tests/test_adelic_pisot_anchor.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_COLLATZ_* ; PA prefix COLLIDES with main principia_acuum PA-01..04 (Weil criterion) which sibling packets AF/FS on this same branch cite as "PA-04" -> must be renamed/FQ-tagged'
CL=[
dict(lid='PA-01',kind='lemma',line=9,st='For rational packet X with LCD q and difference gcd d: LCMden(g(X))=lcm(den r, den(lambda d/q)) for affine g(x)=r+lambda(x-x0).',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary Bezout.'),
dict(lid='PA-02',kind='lemma',line=29,st='Mixed even/odd marked edges give unimodular witness -x_i+2x_{i+1}-3x_j+2x_{j+1}=1 (coefficient sum 0), forcing lambda integral when four images are integral; every positive rational cycle has d=1 and q coprime to 6; anchor-fixed S-unit deformation LCMden=q 2^max(0,-u)3^max(0,-v); legal even/odd commutation forces lambda=1,t=0.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='identity (2) checked by hand.',dep=['frob934/pisot_adelici:PA-01']),
dict(lid='PA-03',kind='theorem',line=78,st='Denominator stress kappa_p(m)=max(0,-v_p(lambda)-v_p(d_m)) is nondecreasing along an orbit prefix; d_m saturates to 1 within bit_length(x)+1 steps (e.g. seed 31: d=(16,8,4,2,1,1)).',
 dom='Collatz',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='seed 31 orbit and gcd sequence recomputed exactly.',dep=['frob934/pisot_adelici:PA-02']),
dict(lid='PA-04',kind='construction',line=111,st='Product-formula log vector L(2^u3^v) in the sum-zero plane with stereographic sphere codec; admissible anchor-fixed slopes (u,v>=0) form a pi/3 wedge (lune); omitted-prime countermodel (6m+5)/(6m+1) shows approximate three-place balance cannot detect other primes.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Product formula + stereographic projection are classical; the codec is a construction without theorem content beyond the trivial countermodel.',rck=True,rn='||L||^2 formula expanded by hand.'),
dict(lid='PA-05',kind='construction',line=144,st='Parity words w <-> (slope sphere point, Hopf fibre phase eta=exp(2pi i r_w/2^n)) is an injective codec of finite words (legal seeds form one cylinder r_w+2^nZ); it does not encode the seed (needs lift h=(x-r_w)/2^n); bare slope sphere cannot recover ordering (10 vs 01).',
 rs='PROVED LOCAL; bare-sphere ordering REFUTED',as_='CLASSICAL',agree=False,dis='Cylinder sets of Collatz parity vectors are classical (Terras/Everett); Hopf coordinates add no theorem.'),
dict(lid='PA-06',kind='theorem',line=180,st='Root-of-unity lift tower eta_{n+1}^2=eta_n with carry sign; eta_n->1 iff the 2-adic anchor lies in Z; every x in Z_2\\Z has limsup|eta_n-1|>=sqrt3, attained by -2/3.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='-2/3=2/(1-4) and chord |e^{2pi i/3}-1|=sqrt3 checked; criterion equivalent to classical "eventually constant 2-adic digits iff rational integer".',note='Related to Bernstein-Lagarias 3x+1 conjugacy (cited). Phase convergence says nothing about orbit convergence (packet says so).'),
dict(lid='PA-07',kind='obligation',line=255,st='Uniform positive-cycle / escape exclusion OPEN; needs joint offset/phase/archimedean escape obstruction.',dom='Collatz',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/pisot_adelici:PA-02','frob934/hodge_paritatis:HP-06','generalizes','"HP-06 full twists are a special case" MANUSCRIPT.md:57',True),
('frob934/pisot_adelici:PA-06','main:Bernstein-Lagarias 1996 3x+1 conjugacy','suggests_connection','cited classical antecedent',True),
]
