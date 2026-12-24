SLUG='principia_vacui_adelici'; PACKET='research/2026-12-17/principia_vacui_adelici'
M=PACKET+'/MANUSCRIPT.md'
BASE={'commit':'a2b464e5a802aee5f251b83b9b9c6bd07e1f6049','pr':949,'branch':'PR #949 head a2b464e5a8','path':M,
 'tests':[PACKET+'/test_vacui_adelici.py (not rerun)'],'rcpt':[PACKET+'/receipt.json']}
DOM='Literal zero-seed P lift with conductor H_n=lcm(H_{n-1},lcm(3,2n-1)); enlarged cyclic counting spaces Z/(16^n H_n); Galois unit labels on raw pole primes'
DEST='docs/principia (adelic carrier section); VA-05 as ensemble lemma next to BC-04 on main; VA-04 as an obstruction note next to WBT-05b'
R='A2 /home/claude/scratch/A2/va_check.py'
CLAIMS=[
dict(lid='VA-01',kind='construction',line=21,st='VA-SEW: V_n|x,j,l>=|[16 d x+c+lambda j+K l]_{16RK}> (0<=x<RH, 0<=j<d, 0<=l<16, d=K/H in {1,p}, lambda=K/g_n with gcd(lambda,d)=1) is a permutation of basis kets; the literal enlarged trajectory is the j=l=0 path.',
 hyp=['LC-01..04 (main research/2026-12-07/principia_talisman_conductor)','H odd, gcd(lambda,d)=1 at births'],q='every clock n>=1',pf='Explicit inverse: j from y mod d, l from H^{-1} mod 16, x by exact division.',sc='Native reversible (unitary) completion of the affine cofactor recurrence',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': exhaustive bijectivity in 31 random admissible (H,d,lambda,c,R).',dep=['main:research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md#LC-01']),
dict(lid='VA-02',kind='theorem',line=84,st='VA-VAC: V_n maps the uniform vacuum to the uniform vacuum; VA-GAUGE: V_n(J_{H,R}|k> x |j> x Omega_16)=J_{K,16R} S_j|k>; dyadic integer-lift gauge modes have zero expectation for any phase observable; VA-WIND: W mod 16=[-H^{-1}((k\'-c-lambda j)/d)]_16; <Omega_K|S_j Omega_H>=1/sqrt d; selected path has vacuum overlap 1/sqrt(H_n).',
 q='every clock',pf='Counting the bijection; CRT; S_j injective Z/H->Z/K.',sc='Phase-invisible dyadic gauge quotient; hex wind is not a gauge mode',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Overlap 1/sqrt d rechecked by hand (S_j injective, H of K points).',note='The "missing-information budget" reading is explicitly not thermodynamics (PHYSICAL language disclaimed).'),
dict(lid='VA-03',kind='theorem',line=156,st='VA-DIM: sector dimension polynomial D_n(T)=(1+T)^{4n} prod_p(1+(p-1)T)^{e_p(n)}, D_n(1)=16^n H_n; dyadic/ternary part (1+T)^{4n}(1+2T)^{b_n}, b_n=max(1,floor(log_3(2n-1))) with weighted Pascal laws; selected ket odd-detail mass E_n(T)=H_n^{-1}prod(1+(p-1)T)^{e_p}; for first common births p in [2B-1,4B-3] the selected full-interaction sector has squared norm prod(1-1/p)=1-O(1/log B).',
 hyp=['PNT for the O(1/log B)'],q='every n; asymptotic in B',pf='Tensor product of one-factor dimension polynomials; basis ket overlap 1/p.',sc='Selected ket is almost entirely full-order nonvacuum: vacuum invariance/Pascal counts cannot yield high-order dissipation',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Polynomial algebra and sum_{p in [2B,4B]}1/p~log2/log B rechecked by hand.',note='Counterexample to "vacuum invariance => dissipation" inference; dimension count is elementary.'),
dict(lid='VA-03b',kind='theorem',line=233,st='VA-PRICE: at a d=p birth with a=g_n rP(n), 0<2a<9/10, the normalized force cost E(j)=j^2+2aj >= j^2/10; the least mean cost of a uniform coset fill is exactly (d^2-1)/12 (balanced representatives unique minimisers); any unit psi with vacuum overlap F has F<=10 sqrt(1+E)/d; summed over births in [2B-1,4B-3] the price is ~(14/9)B^3/log B.',
 hyp=['TR-05 (0<2a<9/10, upstream stack)','declared TR force normalization'],q='every birth clock n>=4; asymptotic sum via PNT',pf='E(j+d)-E(j)=d(2j+d+2a); weighted Cauchy with sum (R^2+j^2)^-1<=5/R.',sc='Quantitative aperture-vs-vacuum tradeoff in a declared force metric',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': minimiser and mean (d^2-1)/12 exact for d in {3..13}, 4 values of a; Cauchy constant and 14/9 asymptotic by hand.',dep=['principia_rigiditatis_transversae:TR-05'],lim='Declared metric; not equated to PA action or heat.'),
dict(lid='VA-04',kind='no_go',line=289,st='For raw pole primes p>8B of P, p(U^P_l-U^Q_l) mod p=c_p 16^{l-t}!=0, so changing any unit u_p!=1 makes |Delta N|_p=p; enforcing the exact null on the intervening bank forces every unit label to 1. VA-COST: Prob_ref(C(u)<=L)<=min(1,exp(L-4h+o(B))) for C(u)=sum_{u_p!=1}log p.',
 hyp=['LC-01 Q denominators','PL-02'],q='every macroscopic pair h>=eps B',pf='Q denominators never divisible by p in horizon; counting changed subsets.',sc='Exact null conditioning freezes the whole raw Galois ensemble: ensemble bounds cannot be transferred by conditioning',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=False,rn='Q-denominator residue argument (3,7 mod 8) read, not recomputed; counting bound checked by hand.',dep=['principia_pascalis_long_range:PL-02','principia_transportus_weil_bbp:WBT-05b']),
dict(lid='VA-05',kind='theorem',line=363,st='VA-HI2: in the raw Galois reference ensemble (uniform units, other components frozen), the high-order residual A_hi of the macroscopic PA action satisfies ||A_hi||_2 <= C_B sqrt(sum_good w_j^2)+sum_good (b_{p_j}+ell_B)w_j + C_B sum_bad w_j -> 0, mean exactly 0, and Prob(|A_hi|>=u+D)<=2exp(-u^2/(8C_B^2 sum w_j^2)).',
 hyp=['reference measure = uniform Galois units (NOT the selected labels)','PNT-AP on proportional subintervals'],q='all late shells, fixed eps, eta',pf='Birth filtration martingale; VA-HI1 from PL-PROJ; Hoeffding/Azuma.',sc='High-order action cancels in L^2 and with sub-Gaussian tails in the conjugate ensemble',
 rs='PROVED LOCAL (ensemble)',as_='ORIGINAL_PROVED',rech=True,rn='Martingale/Azuma constants checked by hand (|M_j|<=2C_B w_j gives 8 in exponent).',dep=['principia_pascalis_long_range:PL-04','main:research/2026-12-03/curvatura_prime_birth_cancellation#BC-04'],lim='VA-04: the selected label set has probability 1/prod(p-1); invalid to apply to the selected source.'),
dict(lid='VA-06',kind='theorem',line=464,st='VA-HEIGHT: a common rational seed change s=a/q (gcd(q,6)=1) with v2(s)>=A, v3(s)>=C has q|s|>=2^A 3^C; PL-06 locking shadows (|s|<2*16^-B) have q>2^A3^C 16^B/2, larger than H_B (log H_B=2B+o(B)).',
 q='all such seeds',pf='2^A3^C divides a.',sc='Height discriminator of off-axis wrong-seed shadows',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Elementary; checked by hand.',dep=['principia_pascalis_long_range:PL-06']),
dict(lid='VA-07',kind='conjecture',line=504,st='Selected near-full-order residual bound transferred to the literal null-conditioned labels via a source-derived coupling (open); vacuum-invariance-only selected cancellation REFUTED as an inference.',
 q='all late shells',rs='OPEN / REFUTED inference',as_='CONJECTURE',agree=True,dep=['principia_vacui_adelici:VA-05','principia_vacui_adelici:VA-04']),
]
EDGES=[
('principia_vacui_adelici:VA-01','main:research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md#LC-01','requires','MANUSCRIPT.md:23-37',True),
('principia_vacui_adelici:VA-01','principia_quanti_causalis:AQ-02','generalizes','MANUSCRIPT.md:79-82 (coherent completion of AQ-02 sewn maps)',True),
('principia_vacui_adelici:VA-03','principia_vacui_adelici:VA-02','requires','iterates VA-SEW',True),
('principia_vacui_adelici:VA-04','principia_transportus_weil_bbp:WBT-05b','proves','MANUSCRIPT.md:324-325 "exact distinction underlying WBT-05b"',True),
('principia_vacui_adelici:VA-05','principia_pascalis_long_range:PL-04','requires','f^hi=f-f^low uses PL-LOW',True),
('principia_vacui_adelici:VA-04','principia_vacui_adelici:VA-05','contradicts','Not a contradiction of VA-05 but blocks its transfer to selected labels (invalid change of measure, MANUSCRIPT.md:456-460)',True),
('principia_vacui_adelici:VA-06','principia_pascalis_long_range:PL-06','supplies_bound_for','height debt of the PL-06 shadows',True),
('principia_vacui_adelici:VA-03','principia_pisot_adelici:HP','suggests_connection','MANUSCRIPT.md:204-206 compare adelic Collatz 3/2 slope (2026-12-16 stack packet #935, not main)',False),
]
