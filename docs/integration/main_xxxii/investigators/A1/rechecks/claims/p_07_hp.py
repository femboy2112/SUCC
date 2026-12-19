SLUG='frob934/hodge_paritatis'; PACKET='research/2026-12-16/principia_hodge_paritatis'
COMMIT='eb7ace9e'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='shortcut Collatz affine maps T_b(x)=(3^b x+b)/2 on finite marked directed graphs; Z, Z[1/6], Q'
TESTS=['tests/test_affine_parity_hodge.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_COLLATZ_* (HP collides with main half_power_horizon HP-*; needs FQ tag)'
RH='/home/claude/scratch/A1/rechecks/hp.py'
CL=[
dict(lid='HP-01',kind='definition',line=46,st='Integer twisted incidence (Dx)_e=2x_v-3^{b_e}x_u with forcing beta_e=b_e; Dx=beta with x in Z_{>0} is exactly authenticated Collatz path assignment (parity gates automatic mod 2); real stress ||Pi_{ker B*}y||^2; H^1_Z(G;D)=Z^E/DZ^V; a periodic word has square invertible D so real stress is 0 regardless of integral torsion (cycle 100: 1/5->4/5->2/5, coker Z/5).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='cycle 100 states recomputed by hand.',note='Repackages Boehm-Sontacchi/Lagarias cycle equation as a cochain complex; packet acknowledges antecedents.'),
dict(lid='HP-02',kind='theorem',line=127,st='Over R_6=Z[1/6], coker D ~ R_6^r/R_6 d (r=E-V+1, chord coefficients d_e=2A_v-3^bA_u); if d!=0, coker ~ R_6^{r-1}+R_6/(g), g=gcd(d_e) coprime to 6; affine commutator H_eH_fH_e^-1H_f^-1 = translation by (a_e-1)b_f-(a_f-1)b_e.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary Smith/Bezout reduction; correct as read.'),
dict(lid='HP-03',kind='theorem',line=200,st='For a strongly connected marked graph with an odd edge, H^1_Z(G;D) ~ Z^{r-1}+Z/gZ with g=gcd over a finite bank of closed words of |2^|W|-3^#1(W)|; any compatible solution collapses to a single periodic orbit; finite bank of words of length<=2V-1 decides real compatibility; E_R>=1/det(D*D) when inconsistent.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934/hodge_paritatis:HP-02','main:research/2026-12-14/principia_orbitarum:OR-03']),
dict(lid='HP-04',kind='theorem',line=313,st='Shared-root compatibility of two periodic words: x_w=x_v iff wv=vw iff [T_w,T_v]=id; commutator translation Delta=(cE-dD)/2^{n+m} with v_2(cE-dD)=first periodic parity mismatch j; exact bouquet stress E_{w,v}=(cE-dD)^2/(D^2L_v+E^2L_w).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RH+': v_2(Xi)=first mismatch verified for all 3844 word pairs of length<=5 (0 failures); commutator intercept formula checked exactly on a sample.',note='wv=vw <=> common power is classical Lyndon-Schutzenberger.'),
dict(lid='HP-04N',kind='counterexample',line=420,st='Words 10^{n-1} and 010^{n-2}: relaxed real bouquet stress 1/(2(4^n-1)/3+8)->0, so no uniform positive relaxed Hodge stress; integer residual energy >=1 at the conflicting root.',rs='REFUTED (uniform positive relaxed stress)',as_='REFUTED',rck=True,rn='c=1,2; L_v=L_w+8 rederived by hand.'),
dict(lid='HP-05',kind='construction',line=438,st='G=<T0,T1>=Z[1/6] x| <2,3>; Hurwitz exchange R(g,h)=(h,h^-1gh) satisfies the braid relation; crossed G-sets form a braided monoidal category; the braiding does not restrict to native integer rails: T1^-1T0T1(x)=x/2-1/6 is never integral.',
 rs='PROVED LOCAL MODEL',as_='CLASSICAL',agree=False,dis='Hurwitz action and crossed G-set braided category (Freyd-Yetter) are classical; only the native-gate counterexample (trivial computation) is specific.',rck=True,rn='T1^-1T0T1 computed by hand.'),
dict(lid='HP-06',kind='theorem',line=520,st='For any positive rational periodic shortcut-Collatz word with reduced denominator q, the m-th full twist conjugates intermediate anchors to x0+a^{-m}(x_i-x0) and their LCD is q3^{km} (m>0), q (m=0), q2^{n|m|} (m<0); hence no nonzero full twist of an integer cycle (incl. 1<->2: anchors 7/3, 7/4) stays integral.',
 dom='Collatz',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='1<->2 example anchors 7/3, 7/4 recomputed.',note='Shows braid invariance is the wrong requirement; does not exclude cycles.'),
dict(lid='HP-07',kind='obligation',line=596,st='No nontrivial positive integer cycles / no divergent orbits remain OPEN; next arrow: authenticated source law forcing torsion or descent in primitive sector.',dom='Collatz',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/hodge_paritatis:HP-02','frob934/renormalisationis_multiclock:RM-06','generalizes','RM-06 commutator 1/4 is a special affine commutator',True),
('frob934/hodge_paritatis:HP-03','main:research/2026-12-14/principia_orbitarum:OR-03','generalizes','"extends OR-03 from an individual directed cycle" MANUSCRIPT.md:225',True),
('frob934/hodge_paritatis:HP-04','main:research/2026-12-14/principia_cyclorum:CY-04','requires','2-adic fixed point itinerary',True),
('frob934/hodge_paritatis:HP-01','frob934/causalis_variationalis:CV-03','suggests_connection','same Hodge projector construction with twisted D',True),
]
