SLUG='principia_pascalis'; PACKET='research/2026-12-17/principia_pascalis'
M=PACKET+'/README.md'
BASE={'commit':'e6bb70a34468538bd6ebaaa4ace7622b3c03fb39','pr':947,'branch':'PR #947 head e6bb70a344','path':M,
 'tests':[PACKET+'/test_pascalis.py (9 tests per README; not rerun by A2)'],'rcpt':[PACKET+'/probe.json']}
DOM='Literal BBP four-pole recurrence U_n (seed 0), H_n=lcm(3,1,3,...,2n-1), cofactor phases v_n, shells I_B=[B,2B); circle Green feature G=B_2'
DEST='docs/principia/SELECTED_PAIR_ESTIMATE.md companion: "four-cut Pascal action" section; PA4 belongs with the mixed-history spine (MH-01/02 on main)'
R='A2 /home/claude/scratch/A2/pa_check.py'
CLAIMS=[
dict(lid='PA1',kind='identity',line=13,st='Authentic lift: with w=W mod 16, y=v_{n+1}, z=(w+y)/16={v_n+q/16}, mu,lambda the shell laws of v and z: dG(mu,lambda)<=sqrt(Q/8)=a, dG(T lambda,lambda)<=a+1/(sqrt2 B)=e (T=x->16x); for xi=e(r/16), C_r(t)=mean_n xi^w(1[y<=t]+xi/(1-xi)), beta(lambda)=J(lambda)-J(T lambda)/256=(1/128) sum_{r=1}^{15}||C_r||^2; |beta(mu)-beta(lambda)|<=17Q/128.',
 defs=['digit mark w','fifteen twisted character currents C_r','beta branch stress (IP)'],hyp=['Q=max|q_n|=O(B^-2) (IP-04 / AS-08)'],q='identity: every finite family of (w,y) marks; bounds: every shell',
 pf='Integration by parts of jump measure against e((m+r/16)t), Parseval in shifted basis; Lipschitz const of G(t)-G(16t)/256 is 17/16.',sc='Fifteen-character Parseval form of branch stress with paid cofactor shift',
 rs='proved',as_='ORIGINAL_PROVED',rech=True,rn=R+': Parseval identity checked in floating point (max err 2e-16) on 60 random (w,y) banks; Lipschitz constant and dG bounds checked by hand.',dep=['principia_interpolationis:IP-03','principia_interpolationis:IP-04']),
dict(lid='PA2',kind='lemma',line=51,st='Pascal transport: over F2 with S|j>=|j+1 mod16>, Delta=S-I, Delta^16=0 and affine maps j->uj+t (u odd) preserve the Delta-adic flag (fix leading coefficient at each depth); bits b_i(w)=binom(w,2^i) mod 2; xi^w=prod_i (1+(xi^{2^i}-1) b_i(w)). Over C the maps are permutations, so no norm decay follows.',
 q='all w in Z/16, all odd u',pf='Lucas theorem / Frobenius (1+X)^w=prod(1+X^{2^j}) over F2.',sc='The four bits of the hex digit are four coefficients of one Pascal row; affine carry maps are unipotent on the bit flag',
 rs='proved',as_='CLASSICAL',agree=True,rech=True,rn=R+': binom(w,2^i) mod 2 == bit i checked for all w<16.',note='Lucas theorem plus unipotence of odd affine maps mod 2^k; classical. Packet itself disclaims decay.'),
dict(lid='PA3',kind='identity',line=71,st='Four binary cuts: t_i=((w mod 2^i)+y)/2^i, s_i=(-1)^{b_i(w)}, g_n=sum_i s_i h_{t_i} (h_t=1[t<=x]-1/2), nu=(lambda+D lambda+D^2 lambda+D^3 lambda)/4 (D=x->2x): K_B=||sum_n g_n||^2/(32B^2)=J(nu)-J(D nu)/4; and sqrt J(nu)<=2 sqrt K_B + e/4.',
 q='identity: every finite bank of (w,y); inequality: every shell',pf='D^{3-i}z=(b_i+t_i)/2; radix-2 version of PA1 Parseval with xi=-1; reverse triangle inequality.',sc='Single real signed field whose energy is the radix-2 branch stress of the cut-averaged law',
 rs='proved',as_='ORIGINAL_PROVED',rech=True,rn=R+': exact Fraction check on 60 random banks (N<=9), 0 mismatches; identity holds for arbitrary (w,y), not only the selected source.'),
dict(lid='PA3-U',kind='theorem',line=89,st='Quantitative unfolding: for every L>=1, sqrt J(mu)<=a+(e/L) sum_{j<L}(16^j-1)/15 + 2 sqrt(1/(6L)+16^{L-1} sqrt(J(nu)/6)); conversely sqrt J(nu)<=(15/4)(sqrt J(mu)+a). Hence K_B->0 iff all fifteen currents vanish iff (via IP-04/TR-04) base-16 pi normality.',
 hyp=['a,e->0 (Q=O(B^-2))','TR-04 for the normality equivalence'],q='every L>=1, every shell; equivalence is asymptotic over all shells',
 pf='T is 16-Lipschitz in dG; telescope seam; Jensen with lambda<=4 nu; diagonal 1/(6L); off-diagonal |int G(mx)dnu|<=|m| sqrt(J/6) by Cauchy-Schwarz on Fourier series.',sc='Equivalence of a single 4-cut real energy K_B->0 with base-16 normality of the literal selected clock (given TR-04)',
 rs='proved',as_='CONDITIONAL',agree=False,dis='The inequality chain is ORIGINAL_PROVED (I rechecked each step by hand); the final "iff base-16 pi normality" uses IP-04 which itself rests on unmerged TR-04/AS-08. As a statement about pi it is conditional on those.',dep=['principia_pascalis:PA3','principia_interpolationis:IP-04','principia_rigiditatis_transversae:TR-04'],rech=True,rn='Hand recheck of Cauchy-Schwarz constant: sum_{h!=0}1/(2pi^2h^2)=1/6; D 2-Lipschitz gives 15/4.'),
dict(lid='PA3-X',kind='counterexample',line=111,st='Crucible: i.i.d. uniform hex digits in {0,1} give a T-invariant law supported in [0,1/15] with C_8=0 but J>0, hence K>0: one unfurled parity test (C_8) can vanish without normality. The zero orbit has K=1/8 and satisfies all Pascal identities.',
 q='two explicit laws',pf='Direct.',sc='Single-cut parity vanishing does not imply decay',rs='proved',as_='ORIGINAL_PROVED',rech=True,rn='Checked K=1/8 for zero orbit: g=4h_0, ||g||^2=4, K=4B^2/(32B^2).',note='Not the selected BBP source.'),
dict(lid='PA4',kind='construction',line=118,st='Mixed history action: with unit exposure per clock and raw L^2 history, the unique antiperiodic solution X_j of d_x(X_j-X_{j-1})=source_{B+j-1}, X_0=0, is X_j=sum_{n=B}^{B+j-1} g_n, and A_B=sum_{j=1}^B ||X_j||^2=sum_{n,m in I_B}(2B-max(n,m))<g_n|g_m>, <g_n|g_m>=sum_{i,l} s_ni s_ml (1/4-|t_ni-t_ml|/2).',
 defs=['mixed history action A_B','twisted (antiperiodic) spatial inverse derivative'],hyp=['declared metric: unit exposure and raw L^2 (not a BBP theorem, packet says so)'],q='every shell B',
 pf='Prefix-sum counting: pair (n,m) appears in X_j for j>=max-B+1, i.e. 2B-max times; <h_t|h_u>=1/4-|t-u|/2.',sc='Gram form of inverse temporal difference tensor inverse twisted spatial derivative',
 rs='proved',as_='ORIGINAL_PROVED',rech=True,rn='Inner product <h_t|h_u>=1/4-|t-u|/2 and prefix count checked by hand; PL-A reproduces it (pl_check.py checks the sign/seam identity).',note='This is the "mixed history action" of the commit title. The choice of metric is declared, not derived.'),
dict(lid='PA4-B',kind='theorem',line=138,st='A_B>=R^3/16 with R=||X_B||, so K_B<=(16 A_B)^{2/3}/(32B^2); conversely K_B->0 on all integer shells gives all prefixes o(B) and A_B=o(B^3). Thus K_B->0 iff A_B=o(B^3). For every 0<=h<B the absolute contribution of |n-m|<=h to A_B/B^3 is <=4(2h+1)/B (so every sublinear lag band decays); zero lock gives A_B=4 sum j^2 (cubic).',
 q='every shell; equivalence asymptotic over all integer B',pf='||g_n||<=2; last floor(R/4)+1 prefixes have norm>=R/2; dyadic splitting P(N)=P(N/2)+o(N) halves limsup; counting pairs in lag band.',sc='Equivalence of 4-cut decay and subcubic mixed history action, with unconditional decay of all sublinear lag bands',
 rs='proved (reduction); selected bound obtained for sublinear lags',as_='ORIGINAL_PROVED',rech=True,rn='All three estimates rechecked by hand (constants 16, 4(2h+1)/B, 4 sum j^2).',note='The "selected bound obtained" for sublinear lags is a trivial counting bound (absolute values) and holds for ANY marks; it carries no arithmetic content. Label ok but the phrase "selected bound" overstates its source-dependence.'),
dict(lid='PA4-OPEN',kind='conjecture',line=152,st='For h=floor(sqrt B), limsup of the remaining (|n-m|>h) signed sum of A_B divided by B^3 is <=0 on the literal four-pole source. Equivalent to base-16 normality (via PA3-U, PA4-B).',
 q='all late shells',rs='OPEN',as_='CONJECTURE',agree=True,dep=['principia_pascalis:PA4-B','principia_pascalis:PA3-U']),
]
EDGES=[
('principia_pascalis:PA1','principia_interpolationis:IP-03','requires','README.md:15,37 uses IP beta and IP-04 Q bound',True),
('principia_pascalis:PA3','principia_pascalis:PA1','specializes','radix-2 instance of PA1 Parseval (README.md:80)',True),
('principia_pascalis:PA3-U','principia_interpolationis:IP-04','requires','README.md:104-107',False),
('principia_pascalis:PA4','principia_pascalis:PA3','requires','g_n of PA3 are the sources',True),
('principia_pascalis:PA4-B','principia_pascalis:PA4','requires','README.md:138-150',True),
('principia_pascalis:PA4-OPEN','principia_pascalis:PA4-B','requires','README.md:152-154',True),
('principia_pascalis:PA2','main:research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md#MH-01','suggests_connection','Both are binary (2-adic) Pascal/valuation structures on the literal source: PA2 on digit bits, MH-01 on lag indices. Different variables; not equivalent.',False),
('principia_pascalis:PA4','main:research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md#MH-02','suggests_connection','MH-02 gives exact signed analytic remainder of mixed differences of U_n; PA4 is a quadratic action of the phases; MH-02 is a candidate input to bound PA4 far terms',False),
]
