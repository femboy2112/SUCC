PACKET='principia_rigiditatis_quadraticae_adelicae'; PR=961
DEST='docs/CLAIM_SUPPLEMENT (new AQ namespace) — algebra; physical binding to model appendix'
R='/home/claude/scratch/A3/chk961.py'
CLAIMS=[
dict(local_id='AQ-01',kind='identity',line=30,statement='Haar average over t mod q of D_{W_t}(psi)=(1/2)||(I-W_t)psi||^2 equals ||(I-P)psi||^2 where P=(1/q)sum_t W_t is the diagonal-matching projector; normalized mismatch operator is exactly I-P (unit nonzero eigenvalue).',
 domain='finite pair sector l2(Z/M)^2',quantifiers='all psi; every active conductor',repo_status='DISCLOSED / PROVED LOCAL',audited='CLASSICAL',agrees=False,
 disagree='Averaging a unitary representation over a finite group gives the projector onto invariants (orthogonality of characters). Correct, classical; label PROVED LOCAL fine but nothing original.',deps=['principia_oleo_chemiae:OC-06']),
dict(local_id='AQ-02',kind='no_go',line=94,statement='Equal-differential action A=(2-T1-T1*)+(2-T2-T2*)+(I-P) gives H=A-I with g=1 conditionally; family A_c, c>=0, shares all source labels so source-sewing alone does not force g (REFUTED in class); integral rank-two lattice reversibility with spectrum 4+-sqrt(16+g^2) forces det=-g^2=+-1 => g=1, C=[[0,1],[1,8]]; two-place (2,3) constraint admits g=5,7,11.',
 hypotheses=['declared equal-cost accounting OR global integral lattice reversibility'],repo_status='DISCLOSED conditional; source-only determination REFUTED',audited='CONDITIONAL',
 notes='g=1 characterizations are conditional; the countermodel A_c is a valid receipt for non-selection.',deps=['principia_rigiditatis_quadraticae_adelicae:AQ-01','principia_oleo_chemiae:OC-07']),
dict(local_id='AQ-03',kind='theorem',line=169,statement='For g=1: E_inf=4-sqrt(17)=-delta, delta=[0;8,8,...]; finite secular equation sqrt(x_M^2-16)=g(1+R^M)/(1-R^M), R(x)=(x-sqrt(x^2-16))/4; 0<E_inf-E_M<=2g r^M/(1-r^M), r=(sqrt17-1)/4.',
 quantifiers='all M>1',repo_status='DISCLOSED conditional (PROVED for AQ-2)',audited='CONDITIONAL',rechecked=True,
 recheck=R+': float diagnostic M=3,9,27,81: E_inf-E_M = 0.249,0.0427,6.0e-4,9.6e-10 all positive and below bound 1.82,0.242,2.5e-3,3.9e-9 (float, not certificate).',
 notes='Poisson summation over M-th roots of a geometric Fourier series: classical. "Squared-energy anchor equals BBP radix 16" is numerology the repo itself disclaims.',deps=['principia_rigiditatis_quadraticae_adelicae:AQ-02']),
dict(local_id='AQ-04',kind='theorem',line=229,statement='K=Q(sqrt17); X^2-8X-1 irreducible; K splits at 2 (sqrt17 in Z2, s=1 mod 8), inert (unramified quadratic) at 3 with residue field F9; minimal rational representation dimension 2.',
 repo_status='DISCLOSED / exact algebra',audited='CLASSICAL',agrees=False,disagree='Splitting of 2 (17=1 mod 8) and inertness of 3 (17=2 mod 3 non-square) in Q(sqrt17) are textbook facts.',rechecked=True,recheck=R+': 2-adic root lifted to 2^42.',deps=['principia_rigiditatis_quadraticae_adelicae:AQ-02']),
dict(local_id='AQ-05',kind='theorem',line=280,statement='lambda=4+sqrt17: lambda^4=2177+528t, lambda^8=9478657+2298912t; ord_{3^a}(lambda)=8*3^{a-1}; eta=lambda^8 has order 3^{a-1}=ord(16) and generates principal norm-one group G_a of size 3^{a-1}; isomorphism f_a:16^j->eta^j; projective order 4*3^{a-1}.',
 quantifiers='all a>=1',repo_status='DISCLOSED / PROVED in K',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': exact for a=1..7 (orders, |G_a|).',
 notes='Content is standard local unit-group structure; the specific matching is new combination.',deps=['principia_rigiditatis_quadraticae_adelicae:AQ-04']),
dict(local_id='AQ-06',kind='construction',line=345,statement='Binary: lambda_2=4+s=5 mod 8, v2(eta_2^j-1)=5+v2(j); CRT exponent e mod 2^B M with e=z (U_N mod 2^B), e=J mod M gives AQ-SEAM pair (eps eta_2^e mod 2^{B+5}, eps eta^e mod 3^a) faithfully encoding (z,eps,J); raw lambda exponent cannot encode U_1 odd (N=1 obstruction).',
 repo_status='DISCLOSED / exact finite coding (conditional on unit transfer)',audited='NEW_COMBINATION',rechecked=True,recheck=R+': v2(l2^j-1)=2+v2(j) for j<60.',
 notes='CRT encoding of two independent residues — any coprime-order generators would do; carries no dynamical content (repo says so).',deps=['principia_rigiditatis_quadraticae_adelicae:AQ-05','principia_oleo_chemiae:OC-05']),
dict(local_id='AQ-07',kind='obligation',line=426,statement='Next: pull back DU signed Gram and DY action to AQ clock; derive dynamics of e_N; physical unit coupling and role in BBP current decay open.',repo_status='OPEN',audited='PROPOSED_ROUTE'),
]
