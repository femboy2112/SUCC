SLUG='stack938/transportus_weil_bbp'; PACKET='research/2026-12-17/principia_transportus_weil_bbp'
COMMIT='68574a10'; BRANCH='PR#938 (stack)'; PR=938
PATH=PACKET+'/MANUSCRIPT.md'; DOM='Riesz-weighted prime sums; zero-seeded BBP rational registers U_n and their cyclotomic (Galois) images; pair-sewn determinants'
TESTS=['tests (per README)']; RECEIPTS=[PACKET+'/certificate.json',PACKET+'/gram_probe.json',PACKET+'/factorial_probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (WBT unregistered on main); TRIANGULATION.md external-RH review belongs in docs/RH_HANDOFF.md context, not a claim'
CL=[
dict(lid='WBT-01',kind='theorem',line=50,st='With S(x)=sum_{n<=x}Lambda(n)(1/n-1/x), R(x)=S(x)-log x+1+gamma: int_1^inf S x^{-s-1}dx=[-zeta\'/zeta(1+s)]/(s(s+1)); RH iff for every eps>0, R(x)<=C_eps x^{-1/2+eps} eventually (one-sided), via Landau\'s singularity theorem; RH gives |R|=O(x^{-1/2}log^2 x).',
 rs='PROVED LOCAL; classical inputs',as_='REDISCOVERY',agree=True,rck=True,rn='Mellin transform of (1/n-1/x)_+ and the s=0 pole cancellation rederived by hand.',note='Landau-type one-sided criterion; packet cites Rubinstein exposition for the closely related reduction.'),
dict(lid='WBT-02',kind='identity',line=93,st='Fresh primes p=1 mod 4 in (8B,16B-8) occur exactly once in the BBP pole lcm with coefficient c_p=4 (p=1 mod 8) or -1 (p=5 mod 8) at clock j_p=floor(p/8)+1, giving the CRT seam U_n=V_n+sum_{j_p<=n}(c_p 16^{n-j_p} mod p)/p mod 1.',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='pole/residue class bookkeeping (8j-7, 8j-3) and j_p checked by hand.',dep=['frob934/stress_transport:IT-06']),
dict(lid='WBT-03',kind='theorem',line=142,st='Over the uniform law on fresh p-units (any fixed complement a_Q): P(|W_h(a)|>=eta)<=4exp[-(eta-m0/B-1/(8B-1))^2 B/(16M_B)] (Azuma on prime-birth blocks); PNT in progressions gives M_B=o(B); RH+mod-4 GRH gives M_B=O(sqrt B log^2 B).',
 dom='BBP pi (Galois ensemble, not a=1)',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Ensemble concentration of Galois images; says nothing about the canonical embedding a=1 (packet explicit).',dep=['stack938/transportus_weil_bbp:WBT-02']),
dict(lid='WBT-03b',kind='theorem',line=194,st='Mixed P/Q chart (RR-01 complementary source): every prime in (8B,16B-8) gives a nonzero fresh coefficient (4, 2, -1, -2^{-1} by p mod 8) for any fixed nonzero (h,k); under classical RH M_joint=O(sqrt B log^2 B) and mixed exceptional Galois mass is exp(-c sqrt B/log^2 B).',
 dom='BBP pi',hyp=['RH for the rate (unconditional vanishing by PNT)'],rs='PROVED LOCAL conditional rate, not selected',as_='CONDITIONAL',agree=True,dep=['frob934/routing_rigidity:RR-01']),
dict(lid='WBT-03c',kind='identity',line=245,st='(CP-CQ)/(16-x^8)=d/dx[(1/4)log((2-x^2)/(x^2-2x+2))] so alpha_Q=alpha_P=pi/16 and U^P_n-U^Q_n=T^Q_n-T^P_n=O(1/n): the literal P/Q null is a no-go control (selected average ->1); Y_n=2U^P_n-U^Q_n is BBP-equivalent with nonzero fresh coefficients at every prime.',
 dom='BBP pi',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='rational identity verified exactly at 39 rational points in (0,1); BBP integral representations checked.',dep=['main:research/2026-12-06/interferentia_complementary_conductor:CC-03']),
dict(lid='WBT-04',kind='identity',line=286,st='Pair-sewn Gram G=(I-rJ)*(I-rJ), J=V(a)(x)conj V(a): -log det G/(2B^2)=sum_h r^h|W_h(a)|^2/h; log det G_{B,r}(1)>=-o(B^2) on all shells is equivalent to base-16 normality of pi; Galois-averaged log det via cyclotomic Phi_m(q) norms.',
 dom='BBP pi normality',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='log|1-rz|^2 series and double-sum identity rederived by hand.',note='Reformulation (equivalent target), not progress on normality.'),
dict(lid='WBT-05',kind='theorem',line=358,st='Selection-cost transport: if laws Q_B on fresh coordinates satisfy D(Q_B||P_B)=o(B/M_B) and mark fidelity |E(1)-E_Q E(a)|=o(1), then pi is base-16 normal; the point law delta_1 has KL ~4B (P) or ~8B (Y), so exact mark copying supplies no estimate.',
 dom='BBP pi normality',hyp=['cost premise (OPEN)','mark fidelity premise (OPEN)'],rs='PROVED CONDITIONAL, missing premise OPEN',as_='CONDITIONAL',agree=True,dep=['stack938/transportus_weil_bbp:WBT-03','stack938/transportus_weil_bbp:WBT-04']),
dict(lid='WBT-05b',kind='no_go',line=404,st='Any Q_B preserving the true P/Q null in mean has D(Q_B||P_B)>=c B/M_joint: null-preserving cheap transport relative to the unconditioned Galois reference is impossible; null-conditioned ratio P(E^Y>delta|N_B)->0 is the open target, with |W_h^Y-W_h^P|<=|h|sqrt(2 eps) on N_B.',
 dom='BBP pi',rs='PROVED obstruction; conditional ratio OPEN',as_='ORIGINAL_PROVED',dep=['stack938/transportus_weil_bbp:WBT-03c']),
dict(lid='WBT-06',kind='counterexample',line=446,st='Zero-seeded dyadic mutation with literal prefix, unchanged odd-prime birth marks, exact P/Q null and arbitrarily small force errors has selected phases ->0 and maximal determinant deficit while satisfying all WBT-03/03b concentration bounds.',dom='BBP pi',rs='PROVED LOCAL',as_='REFUTED',agree=True,note='Extends IT-07/XB-05/CSS-05 wrong-anchor controls.'),
dict(lid='WBT-07',kind='obligation',line=497,st='Two-sided lift accounting: Hadamard upper + product-formula lower Gram bounds would give R<=(E_U+E_L)/m; with E_U+E_L=O(x^eps(1+m^2/x)) at m~sqrt x, WBT-01 proves RH. Both costs are hypotheses.',rs='PROVED LOCAL algebra; applications OPEN',as_='PROPOSED_ROUTE',note='Modelled on the externally reported Alpoge-Claude RH architecture (TRIANGULATION.md, external claims not audited by A1).'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack938/transportus_weil_bbp:WBT-02','frob934/stress_transport:IT-06','generalizes','same fresh-prime birth valuation argument, now as martingale coordinates',True),
('stack938/transportus_weil_bbp:WBT-03b','frob934/routing_rigidity:RR-01','requires','complementary Q source r_Q',True),
('stack938/transportus_weil_bbp:WBT-01','frob934/assimilatio_frobenii:AF-07','equivalent_to','both are RH-equivalent targets (one-sided prime error vs completed Weil positivity)',True),
('stack938/transportus_weil_bbp:WBT-06','stack937/campi_gaussiani:GCF-06','generalizes','fixed zero-seed mutation vs seed shift',True),
('stack938/transportus_weil_bbp:WBT-04','frob934/stress_transport:IT-06T','equivalent_to','alternative exact reformulation of base-16 normality (determinant vs rank displacement)',False),
]
