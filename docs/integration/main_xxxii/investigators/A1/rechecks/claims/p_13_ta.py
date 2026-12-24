SLUG='stack935/triadis_adjunctae'; PACKET='research/2026-12-17/principia_triadis_adjunctae'
COMMIT='c3f81402'; BRANCH='PR#935 (stack base of #936-#973)'; PR=935
PATH=PACKET+'/MANUSCRIPT.md'; DOM='Klein-four parameter involutions s->1-s, conj s, 1-conj s; prime characters p^{-ks}; valuation lift on Q_{>0}'
TESTS=['tests/test_triadis_adjunctae.py (per README; not opened)']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; TA collides with main TA-* (interferentia_tack_anchor, principia_tangentis, talisman); title identical to #934-tail triadis_adjoint ("TRIADIS ADIUNCTAE")'
CL=[
dict(lid='TA-01',kind='identity',line=27,st='R(s)=1-s, C(s)=conj s, J(s)=1-conj s generate a Klein four group; J fixes exactly the critical line; group invariance of a scalar implies orbit-structured zeros, not two-element orbits.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Trivial group theory; no theorem content beyond definitions.'),
dict(lid='TA-02',kind='lemma',line=51,st='For genuine marks w_a(s)=e^{-a(s-1/2)}: w_a(R s)=w_a^{-1}, w_a(C s)=conj w_a, w_a(J s)=conj(w_a)^{-1}; kinematic mismatch |w_a(Rs)-w_a(Cs)|^2=4sinh^2(a(Re s-1/2)); finite bank defect D_B(s)>=4(Re s-1/2)^2 sum c_a a^2; Chebyshev closure X_{ma}=T_m(X_a), Y_{ma}=Y_aU_{m-1}(X_a).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='2sinh(ax)e^{iay} difference checked by hand.',note='Trivially true; D_B carries no information about zeros (packet says so).'),
dict(lid='TA-03',kind='lemma',line=111,st='s->(w_log2(s),w_log3(s)) is injective on C; for epsilon<=|t|<=T: max(|e^{-it log2}-1|,|e^{-it log3}-1|)>=min(2 epsilon log2/pi, 4/((log2+log3)3^{ceil(T+1)})).',
 q='finite window',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='|log(3^m/2^n)|>=1/max(3^m,2^n) and 2pi(bm-an)=a e_b-b e_a rederived.',note='Very weak exponential bound (Baker-type would give polynomial); fine as stated.'),
dict(lid='TA-04',kind='theorem',line=148,st='On l^2(Q_{>0},W) the dilations D_p f(q)=sqrt p f(pq) are simultaneously unitary iff W(q)=W(1)q; I f(q)=q^{-1}f(1/q) and K (conjugation) realize R,C,J on formal characters q^{-s}; integer compression A_p is a co-isometry losing the nondivisible boundary.',
 rs='PROVED LOCAL under declared representation',as_='ORIGINAL_PROVED',note='Elementary.'),
dict(lid='TA-05',kind='identity',line=201,st='Theta completion Lambda(s)=1/(s(s-1))+1/2 int_1^inf(theta-1)(t^{s/2}+t^{(1-s)/2})dt/t; xi(Rs)=xi(s), xi(Cs)=xi(Js)=conj xi(s); off-axis quartet polynomial control.',rs='CLASSICAL recovery',as_='CLASSICAL'),
dict(lid='TA-06',kind='theorem',line=238,st='Positive-definite Toeplitz sequences k_n are exactly <v,U^n v> for a unitary U (GNS/Herglotz); complete trace and determinant data cannot certify unitarity: I_2 vs Jordan block [[1,1],[0,1]] have identical Tr A^n for all n but the latter is unitary for no positive metric.',
 rs='PROVED LOCAL; trace-only inference REFUTED',as_='CLASSICAL',agree=False,dis='Herglotz/Naimark dilation and Jordan-block non-unitarity are textbook; refutation control is correct but not original.',note='Same conclusion as AF-09 (spectrum blind to nilpotent/escape part).'),
dict(lid='TA-07',kind='conjecture',line=280,st='Causal-string interpretation requires a source-marked oriented bordism/rail dagger category with sewing identities; Witten Wilson-loop analogy only; no physics derived.',rs='CONJECTURED model direction',as_='PHYSICAL_INTERPRETATION'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack935/triadis_adjunctae:TA-01','frob934tail/triadis_adjoint:TF-01','equivalent_to','same R,C,J=RC involution closure (TF-01 on operators, TA-01 on parameters); independent forks of 3e93efce',True),
('stack935/triadis_adjunctae:TA-05','frob934/rigiditatis_adjunctae:AR-05','equivalent_to','same theta completion',True),
('stack935/triadis_adjunctae:TA-06','frob934/assimilatio_frobenii:AF-09','suggests_connection','trace/zeta data blind to non-unitary/escape structure',True),
('stack935/triadis_adjunctae:TA-02','frob934/rigiditatis_adjunctae:AR-02','requires','character transport underlying AR-01/02',True),
]
