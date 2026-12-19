SLUG='stack940/rigiditatis_transversae'; PACKET='research/2026-12-17/principia_rigiditatis_transversae'
COMMIT='61b9c4d2'; BRANCH='PR#940 (stack)'; PR=940
PATH=PACKET+'/MANUSCRIPT.md'; DOM='BBP P-cofactor dynamics v_n=k_n/H_n on Z/H_n; prime-birth perturbation directions j/p; circle Green feature Psi'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/certificate.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; TR collides with main TR-* (arithmetic_barrier, trinitatis, transductionis...) and is reused by actionis_stressus/tenacitatis'
CL=[
dict(lid='TR-01',kind='construction',line=6,st='Selected cofactor transducer S_n|k>=|[b d_n k+c_n]_{H_n}> is an isometry (coset image); Fourier pullback mu_new(h)=e(hc_n/H_n)mu_old(bh): a delta stays a delta; prime-birth common force variation j/p transports v_n(j)=v_n+1_{n>=t}b^{n-t}j/p, preserving the null.',dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='gamma_1=r_P(1)-3=2/15 checked exactly.',dep=['main:research/2026-12-07/principia_talisman_conductor:LC-04','stack939/fibri_nullius:HNR-01']),
dict(lid='TR-02',kind='identity',line=14,st='For one birth p (h not divisible by p, D_p=ord_p 16): p^-1 sum_j |S_{t,h}(j)|^2 = B^-2 sum_{D_p|n-l} e(h(v_n-v_l)) <= 1/B+1/D_p, for any base phase cloud.',dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED'),
dict(lid='TR-03',kind='theorem',line=26,st='TR-GREEN: averaged over prime births p in [2B-1,4B-3], the transverse inverse-Hamiltonian stress R_B=O(B^{-1/2}) unconditionally (PNT + #{p: ord_p 16<=X}=O(X^2/log B)); exact rational Green kernel via Bernoulli multiplication.',dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary order counting; standard technique (e.g. Erdos-Murty-type order bounds).',dep=['stack940/rigiditatis_transversae:TR-02']),
dict(lid='TR-04',kind='theorem',line=56,st='TARGET TR: limsup Sigma_B<=0 for the selected signed transverse stress sigma_{B,p}=||F_t(0)||^2-R_{B,p} averaged over prime births is equivalent to TARGET PS (base-16 normality of pi); persistent bias forces liminf Sigma_B>=eta^3/(8C).',dom='BBP pi normality',rs='PROVED equivalence; OPEN upper bound',as_='ORIGINAL_PROVED',agree=True,note='Equivalent reformulation; not progress on the target.',dep=['stack940/rigiditatis_transversae:TR-03','main:docs/principia/PROOF_SPINE.md:TARGET PS']),
dict(lid='TR-04b',kind='theorem',line=71,st='Mixed P/Q stress differs by O(B^-1/2) (||Psi(x)-Psi(y)||^2=2d(1-d)); exact chronological flux identity Sigma_B+R_B=sum w_n(E_n-E_{n+1}); TR-RANK: Sigma_B=(2/m_B)sum((2B-t)/B)^2||rho_{t,2B}||^2+O(1/log B) using IT-01 and SP1 tie bound, hence liminf Sigma_B>=0.',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',dep=['frob934/stress_transport:IT-01','frob934/routing_rigidity:RR-03','main:docs/principia/SELECTED_PAIR_ESTIMATE.md:SP1']),
dict(lid='TR-05',kind='lemma',line=90,st='Small-force passport: for n>=4, 2g_n r_P(n)<9/10 so g_n^2[(r_P+j/g_n)^2-r_P^2]>=j^2/10; at n=3 (g_3=15) r_P(3)g_3>1/2 and j=-1 lowers the signed quadratic cost (no all-clock signed least-action principle).',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='2g_n r_P(n) computed exactly n=2..8: n=4 0.8717<0.9; n=3 r_P g=0.633>1/2.'),
dict(lid='TR-06',kind='counterexample',line=102,st='A fixed infinite mutated source with literal poles plus common prime-birth additions e_t=j_q/q (preserving exact P-Q null, zero seeds, all local envelopes, any prefix) has infinitely many biased shells (liminf shell character mean >=4/log16-1~0.4427): envelope-only theorems are refuted.',dom='BBP pi',rs='PROVED LOCAL',as_='REFUTED',agree=True,rck=True,rn='4/log16-1=0.44270 recomputed.'),
dict(lid='TR-07',kind='obligation',line=116,st='Load-bearing sign on the small-force ground state (Sigma_B<=o(1)) OPEN; need numerator/height-sensitive calibration.',dom='BBP pi normality',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack940/rigiditatis_transversae:TR-04b','frob934/stress_transport:IT-06T','equivalent_to','TR-RANK identifies TARGET TR with weighted rank displacement (IT (17)) modulo paid tie floor',True),
('stack940/rigiditatis_transversae:TR-04','frob934/stress_transport:IT-06T','equivalent_to','both equivalent to TARGET PS',True),
('stack940/rigiditatis_transversae:TR-06','stack938/transportus_weil_bbp:WBT-06','generalizes','envelope-preserving common-prime mutant (stronger than dyadic)',True),
('stack940/rigiditatis_transversae:TR-04b','frob934/routing_rigidity:RR-03','requires','neutral temporal budget cannot close bulk term',True),
]
