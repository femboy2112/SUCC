SLUG='frob934/activationis_multiclock'; PACKET='research/2026-12-16/principia_activationis_multiclock'
COMMIT='9d13057b'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='completed conductor-one Weil form on intervals of length L, log3<L<2log2'
TESTS=['tests/test_multiclock_wavefront.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (AM unregistered on main)'
R5='/home/claude/scratch/A1/rechecks/am5.py'
CL=[
dict(lid='AM-01',kind='theorem',line=19,st='Divisor fan Lambda(n)=log n - sum_{d|n,d<n}Lambda(d); on [0,L] with log3<L<2log2 the cut points 0,d,c,c+d,a,a+d,b,L give an exact cell decomposition commuting with compressed +-log2,+-log3 shifts; the interacting fiber is the weighted path (w2,w3,w2) with norm (w3+sqrt(w3^2+4w2^2))/2 < w2+w3 and mixed 4th-trace contrast 8 w2^2 w3^2; no finite common partition exists once L>=log2+log3 (irrational rotation).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='char poly lambda^4-(2w2^2+w3^2)lambda^2+w2^4, lambda_max and closed-4-walk count 8w2^2w3^2 rederived by hand; 3log2<2log3 trivially.',dep=['main:research/2026-12-12/principia_quadraturae:AA-01']),
dict(lid='AM-02',kind='theorem',line=111,st='A newly activated contact has operator norm w3 for every overlap d>0 (norm-discontinuous), but on bounded Gamma-energy sets it vanishes: ||1_J f||<=sqrt((2N+1)d/P)||f||+sqrt(E(f)/log(2+N)).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary; correct.'),
dict(lid='AM-03',kind='identity',line=150,st='For P>2L: Q(f,f)=sum_n D_n|f^_n|^2 + c_P(|<u,f>|^2-|<v,f>|^2) + <f,R_P f>, D_n=gamma(t_n)-2 sum_{active} w cos(t_n k log p), c_P=(1-e^{-P/2})^{-1}, ||R_P||<=2L e^{-(5/2)(P-L)}/((1-e^{-5P/2})(1-e^{-2(P-L)})).',
 q='each finite L, all f supported in I',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='image-sum 2e^{-aP}cosh(a(x-y))/(1-e^{-aP}) and the resulting pole coefficient c_P rederived by hand (sign of image term checked).',dep=['frob934/frobenii_scaling_site:FS-03']),
dict(lid='AM-04',kind='lemma',line=224,st='All-mode reduction: Q>=(alpha-eta)I-sum_{|n|<N} d_n|e_n><e_n|+c_P(uu*-vv*); Q>=eps I follows from PSD of the finite even Schur matrix S_e=I-A^{-1}sqrt D(G_e - c_P zz*/(A+c_P||u||^2))sqrt D and odd S_o (sine bank plus v).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='Parseval reduction and rank-one inverse rederived by hand.',dep=['frob934/activationis_multiclock:AM-03']),
dict(lid='AM-05',kind='theorem',line=279,st='For every f in C_c^inf on an interval of length <=111/100 (log3<111/100<2log2; first windings of 2 and 3 present): Q(f,f)>=1e-9 ||f||^2.',
 q='all tests on any interval of that length (universal on fixed support)',pf='AM-03/04 with P=12, alpha=3, N=2500; 436-dim even/odd Schur certificates via integer Cholesky residual < delta=1e-9.',rs='PROVED LOCAL, numerical interval certificate with analytic all-mode reduction',as_='ORIGINAL_PROVED',rck=True,
 rn=R5+': independent float rebuild (complex digamma via recurrence+Stirling; exact cos phases; Gram/pole overlaps from stated formulas): gamma(t_N)-2W=3.0903129921 (matches), 436 positive deficits (matches), lambda_min(S_e)~7.86e-9 > 1e-9, lambda_min(S_o)>1e-6. Consistent, but even-sector margin is only ~8e-9 (float recheck, not interval).',
 note='Computer-assisted; gap 1e-9 is extremely thin. Supersedes CV-06 aperture. Classical literature comparison (Connes-Consani archimedean log2) absent.',dep=['frob934/activationis_multiclock:AM-04','frob934/causalis_variationalis:CV-06']),
dict(lid='AM-06',kind='obligation',line=370,st='Next mountain: uniform source-derived Hodge deficit inequality or cofinal lower-bound schedule beyond L>=2log2; no claim that positivity persists.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/activationis_multiclock:AM-05','frob934/causalis_variationalis:CV-06','generalizes','aperture 1.11 > (35/32)log2; includes prime 3',True),
('frob934/activationis_multiclock:AM-01','main:research/2026-12-12/principia_quadraturae:AA-01','requires','divisor fan identity recalled from AA-01-03',True),
('frob934/activationis_multiclock:AM-01','frob934/causalis_variationalis:CV-06','contradicts','irrational-rotation no-go shows CV-06 exact-cell method cannot extend past log2+log3',True),
('frob934/activationis_multiclock:AM-05','frob934/frobenii_scaling_site:FS-05','implies' if False else 'verifies','formal hyperbolic extension has one positive direction on this aperture',True),
]
