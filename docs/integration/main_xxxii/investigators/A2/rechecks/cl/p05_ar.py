SLUG='principia_rank_adelici'; PACKET='research/2026-12-17/principia_rank_adelici'
M=PACKET+'/MANUSCRIPT.md'
BASE={'commit':'5a91c8e6d0b138489f58c1fa89d724ce808029c6','pr':950,'branch':'PR #950 head 5a91c8e6d0','path':M,
 'tests':[PACKET+'/test_rank_adelici.py (not rerun)'],'rcpt':[PACKET+'/receipt.json']}
DOM='Common-null additive label space y mod M, M=prod of primes in (B,2B-1], p>=5; phase charts theta_n(y)={theta_n+16^{n-B}y/M}; Fourier kets chi_u'
DEST='docs/principia: "common-null reference ensemble" lemma block; AR-06 into hostile-control registry'
R='A2 /home/claude/scratch/A2/ar_check.py'
CLAIMS=[
dict(lid='AR-01',kind='construction',line=19,st='AR-CHART: choosing common force changes j_p/p at clocks t_p=(p+1)/2 with j_p=[y(16^{B-t_p}M/p)^{-1}]_p leaves the exact P-Q null and all anchors a_n unchanged and gives theta_n(y)={theta_n+16^{n-B}y/M} for theta in {x,v,z}; only y=0 satisfies the literal small-force gate LC-03.',
 hyp=['LC-01..04 (main)','PNT for log M=(1+o(1))B'],q='every shell, every y mod M',pf='CRT partial fractions; p already in H_n when its change acts.',sc='Exact null-and-anchor-preserving reference family containing the literal source as y=0',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='CRT residue formula rechecked by hand.',dep=['main:research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md#LC-03']),
dict(lid='AR-02',kind='theorem',line=82,st='AR-MAT/AR-OFF: <chi_u|R_n(tau)|chi_v>=e(-h_n j_n/M)(1/M)sum_{k<N_n}e(h_n k/M)-tau 1_{u=v}, |.|<=1/(2|H(h_n)|) for r!=0; time average |<chi_u|mean_n R_n|chi_v>|<=(8/15)J/B+1/(2K) (u!=v), <=1/M (u=v), for every character pair, anchor sequence and cutoffs.',
 q='all u,v mod M, all cutoff sequences',pf='Geometric sum; no-wrap integer lift H(h_n)=16^{m-n}H(h_m) inside blocks of length L with K(K+1)<M.',sc='Uniform O(1/B) temporal bound on every individual rank matrix element',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Geometric sum bound, 16/15 and no-wrap argument rechecked by hand.'),
dict(lid='AR-03',kind='theorem',line=161,st='AR-COUNT exact floor-sum pair rank count; AR-RMS ||mean_n R_n||_{L^2(y)}<=sqrt(19J/(15B))+2sqrt((K+1)/M); ||P_S R_n||_inf<=1/M_S and low-order ANOVA sum <=exp(-eta B+o(B)) pointwise including y=0.',
 q='all cutoffs, anchors; asymptotic in B',pf='Indicator identity floor(z/M)-floor((z-R)/M); continuous-vs-grid comparison 2/b+(2b+2)/M; translated grid of size M_S.',sc='Mean-square rank discrepancy O(1/B) in the common-null ensemble; low-order rank interactions exponentially small at every label',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=False,rn='Floor-sum identity classical; RMS constants read not rederived.',note='Low-order pointwise bound has same near-vacuity as PL-04 for the selected value.'),
dict(lid='AR-04',kind='theorem',line=250,st='AR-GREEN E_y G(theta_n(y)-theta_m(y))=(g/M)^2 G((M/g)(theta_n-theta_m)), g=gcd(M,16^{m-n}-1); AR-FOLD analogous for L with g=gcd(M,s-t16^{m-n}); AR-ACTION E_y[A_B(y)/B^3]=O(1/B); AR-POS |<chi_u|A^op_B|chi_v>|<=E_y A_B/B^3; ||proj_hi(A_B/B^3)||^2_{L^2}<=4E_y A_B/B^3=O(1/B).',
 q='all shells; all character pairs; any collection of ANOVA degrees',pf='Raabe/Bernoulli multiplication on an odd uniform grid; positivity of multiplication operator.',sc='Full mixed history action (incl. high order) cancels in mean and mean square on an exact-null reference',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': AR-GREEN and AR-FOLD exact for 200 random (M,shift,cut) cases.',dep=['principia_pascalis:PA4','principia_pascalis_long_range:PL-01']),
dict(lid='AR-04b',kind='theorem',line=344,st='AR-ORDER: log gcd(M,2^h-1)=o(B) uniformly for 1<=h<=4B+3; hence AR-PAIR |E_y L(s z_n-t z_m)|<=(1/4)exp(-2B+o(B)) for (n,s)!=(m,t) and |E_y G(theta_n-theta_m)|<=(1/6)exp(-2B+o(B)); AR-TRACE E_y J_B=1/(6B)+O(e^{-2B+o(B)}), E_y A_B/B^3=(B+1)/(2B^2)+O(...); macroscopic high-order action has reference L^2 norm O(B^{-1/2}).',
 hyp=['PNT bank size'],q='uniform over h, all pairs',pf='Order counting: small orders divide prod(2^j-1); large orders via divisor bound d(h)=O(h^{1/12}).',sc='Common-null ensemble behaves like i.i.d. uniform points to exponential accuracy in all pair means',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='AR-ORDER counting and AR-TRACE diagonal (B+1)/(2B^2) rechecked by hand.',note='AR-ORDER is a standard order-of-2 counting lemma (cf. Erdos-Murty type arguments); elementary.'),
dict(lid='AR-05',kind='identity',line=435,st='For |y=0>=M^{-1/2}sum_u|chi_u> and any label-diagonal F, <0|F|0>=sum_{r mod M}C_F(r), C_F(r)=<chi_u|F|chi_{u+r}>; any o(B)-sized set of difference characters contributes o(1); a fixed bias needs a macroscopic coherent set of differences.',
 q='all F diagonal in labels',pf='Direct expansion.',sc='Selected value = full coherent sum of difference-character matrix elements',rs='PROVED identities; selected bound OPEN',as_='ORIGINAL_PROVED',rech=True,rn='Trivial identity checked by hand.',note='Coherence-debt reformulation; equivalent restatement of the target, not progress on it.'),
dict(lid='AR-06',kind='counterexample',line=475,st='Choosing y nearest -M 16^B X_N (B-dependent, violating the small-force gate) keeps null and all anchors, locks the phase near 0 for L_lock=floor(log_16(M/B)) clocks, giving shell discrepancy liminf>=1/log16-1/8>0 and liminf A_B(y)/B^3>=4/(3(log16)^3)>0 despite O(1/B) entries and O(B^{-1/2}) RMS.',
 q='each B (label depends on B)',pf='Partial sum X_N with tail O(16^-N/N^2); prefix norms >=(2-o(1))j.',sc='Small matrix entries + null + anchor do not bound the pointwise selected rank/action',
 rs='PROVED LOCAL hostile family',as_='ORIGINAL_PROVED',rech=True,rn='Constants 1/log16-1/8 and (4/3)/(log16)^3 rechecked by hand.'),
dict(lid='AR-07',kind='conjecture',line=553,st='Signed arithmetic estimate of the full coherent matrix-element sum of AR-05 at the actual zero-force mark, excluding AR-06 and TR-06.',
 q='all late shells',rs='OPEN',as_='CONJECTURE',agree=True,dep=['principia_rank_adelici:AR-05','principia_rank_adelici:AR-06']),
]
EDGES=[
('principia_rank_adelici:AR-01','main:research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md#LC-01','requires','MANUSCRIPT.md:21-28',True),
('principia_rank_adelici:AR-04','principia_pascalis:PA4','implements','A_B(y) is PA4 action on the exact-null histories (MANUSCRIPT.md:302-312)',True),
('principia_rank_adelici:AR-04b','principia_pascalis_long_range:PL-04','generalizes','MANUSCRIPT.md:425-428 refines PL-04 to exact-null bank',True),
('principia_rank_adelici:AR-04','principia_vacui_adelici:VA-05','equivalent_to','Same conclusion (ensemble high-order L^2 cancellation) on a different, null-preserving bank; AR avoids VA-04 obstruction',False),
('principia_rank_adelici:AR-06','principia_pascalis_long_range:PL-06','generalizes','same partial-sum locking idea on the common-null label space',True),
('principia_rank_adelici:AR-07','principia_pascalis_long_range:PL-07','equivalent_to','both are the selected macroscopic action bound; AR-05 recasts it as a coherent sum',False),
]
