SLUG='principia_pascalis_long_range'; PACKET='research/2026-12-17/principia_pascalis_long_range'
M=PACKET+'/MANUSCRIPT.md'
BASE={'commit':'9f16b4ed06ef3a091910ea1428ebda70bd6d854c','pr':948,'branch':'PR #948 (9f16b4ed + 40877bb4 validation note)','path':M,
 'tests':[PACKET+'/test_pascalis_long_range.py (7 tests per VALIDATION; not rerun)'],'rcpt':[PACKET+'/receipt.json']}
DOM='Literal BBP four-pole source, raw x_n={U_n} and corrected chart z_n; primes p=1 mod 4 in (8B,16B); Galois unit labels of D-th roots of unity, D=lcm(1..16B)'
DEST='docs/principia/SELECTED_PAIR_ESTIMATE.md (long-range section) + hostile-control registry for PL-06'
R='A2 /home/claude/scratch/A2/pl_check.py'
CLAIMS=[
dict(lid='PL-01',kind='identity',line=16,st='L(t)=2[G(t)-G(2t)/4]=1/4-||t|| (Fourier weights 1/(pi^2h^2) on odd h, total 1/4); (-1)^{b+d}(1/4-|y-w|/2)=L(u-v) for u=(b+y)/2,v=(d+w)/2; hence A_B/B^3=B^-3 sum_{n,m}(2B-max) sum_{s,t in {1,2,4,8}} L(s z_n - t z_m) (PL-A). Replacing z by x costs <=120 max||z_n-x_n||=O(B^-2). Two-clock transport W_{n+1,m+1}=e(delta)W^16 is the Chebyshev map (T_16(X),Y U_15(X)).',
 q='all shells; all lag masks',pf='Bernoulli substitution; case split b=d / b!=d; 1-Lipschitz L.',sc='Phase-sensitive Chebyshev form of the PA mixed history action',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': L=2[G-G(2t)/4] at 997 rationals; sign/seam identity at 200 random cases; constant 120=sum_{s,t}(s+t) by hand.',dep=['principia_pascalis:PA4'],note='Chebyshev transport is classical (cos 16u); new content is the bookkeeping.'),
dict(lid='PL-02',kind='theorem',line=90,st='PL-PULSE: for n<m in I_B and each prime p in P_(n,m) (p=8j-7 or 8j-3, n<j<=m), p U_l mod p = 0 (l<j_p), c_p 16^{l-j_p} (l>=j_p), c_p in {4,-1}; so alpha_p=p theta mod p=-t c_p 16^{m-j_p} != 0 for raw theta=s x_n - t x_m. For h=m-n>=eps B: sum_{p in P} log p=4h+o_eps(B), |P|=O(B/log B).',
 hyp=['PNT in progression 1 mod 4 (classical)'],q='all pairs in shell; asymptotic in B uniformly for h>=eps B',pf='Only one pole denominator <2p is divisible by p; p-adic expansion of U_l.',sc='Exponentially large relative denominator of every macroscopic pair phase',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Pole-divisibility and numerator c_p checked by hand; PNT-AP is IMPORTED classical.',note='Height statement only (packet says so).'),
dict(lid='PL-03',kind='theorem',line=134,st='PL-PROJ: averaging over Galois units of the p-primary registers, ||P_S L(theta(u))||_inf <= (1/4) prod_{p in S}(p+2)/p^2 uniformly in frozen labels; for the full bank |P_P L(theta)|<=(1/4)exp(-4h+o(B)). Exact quadrature P_{S0}L(theta)=[sum_{S subset S0}(-1)^{|S0|-|S|} L(M_S theta_{S0\\S})/M_S]/prod(p-1).',
 q='all finite prime banks; all frozen labels',pf='Character factor 1 if p|h else 1/(p-1); sum of odd-harmonic weights over multiples of M is (1/4)/M^2.',sc='Exponential decay of Galois-averaged long-range kernel (ensemble, not selected)',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': quadrature formula equals direct unit average and bound holds on 40 random banks of primes from {3,5,7,11,13} (exact Fractions).',lim='Signed expectation over conjugates; not a bound on the selected action.'),
dict(lid='PL-04',kind='theorem',line=193,st='PL-LOW: Boolean (ANOVA) decomposition f=sum_A f_A over the commuting projections P_p; ||sum_{|A|<=d} f_A||_inf<=(1/4) sum_{|A|<=d} 2^{|A|} prod_{p not in A}(p+2)/p^2; with d=floor((1-eta)m), this is <=exp(-4 eta h+o(B)) at ALL labels including the literal one.',
 q='all macroscopic pairs h>=eps B; fixed eta in (0,1)',pf='PL-PROJ on complement, ||I-P_p||<=2, count 3^m=exp(o(B)).',sc='All interactions omitting a fixed fraction of intervening prime births are exponentially small pointwise',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Constants checked by hand: b+(1-b)/p^2=(p+2)/p^2 for b=1/(p-1).',note='Correct but nearly vacuous for the selected value: f(1)=high-order part + exp-small; the packet itself states PL-LOW does not bound the high-order sum. The relevant obligation is moved, not reduced.'),
dict(lid='PL-05',kind='theorem',line=243,st='PL-CONTACT: with F_B all rationals of denominator<=B^{1/3}, B^-2 #{(n,m,s,t): ||s z_n - t z_m - f||<=c B^{-9/4} for some f in F_B} = O(1/log B + B^{-1/4}).',
 hyp=['r(u)=kappa/u^2+O(u^-3), kappa=15/64','LC-04 exponential H growth (upstream)'],q='all shells, any lag restriction, all four cut pairs',
 pf='Exclude ridge |R|<=B^{7/4} where R=s(m+2)^2-t(n+2)^2; on diagonal advances drift has one sign and size>=c0 B^{-9/4}; no second hit to any center within L0=log_16 B advances.',sc='Refractory (narrow-contact) estimate for mixed cut pairs on the selected source',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn=R+': star split of r(u) exact for u<200; u^2 r(u)->15/64 numerically; refractory argument re-traced by hand (constants plausible, not every O() re-derived).',dep=['main:research/2026-12-11/principia_talisman_conductor#LC-04','main:docs/principia/SELECTED_PAIR_ESTIMATE.md#XXVII-SP1'],lim='Shrinking-contact only; no fixed-width tent bound.'),
dict(lid='PL-06',kind='counterexample',line=311,st='Changed rational seed s_B (0<s_B<2*16^-B, denominator Q=1+M D 16^N coprime to D) keeps the entire four-pole force and all p-primary jets (PL-PULSE marks) in the shell, yet z_n=O(B^-2) and A_far/B^3 -> (4/3)(1-eps)^3 for |n-m|>=eps B.',
 q='each B separately (B-dependent seeds)',pf='16^n(X+s_B) within O(16^{2B-N}) of integer; Riemann sum 2 int_eps^1 (v-eps)(1-v)dv=(1-eps)^3/3 times 16 x 1/4.',sc='Any proof of PL-07 must use the exact zero origin quantitatively',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rech=True,rn='Riemann-sum limit and coprimality checked by hand.',note='Adaptation of main BC-09 wrong-seed shadow.',dep=['main:research/2026-12-03/curvatura_prime_birth_cancellation/SHADOWS.md#BC-09']),
dict(lid='PL-07',kind='conjecture',line=366,st='Nonpositive limsup, for each eps>0, of the selected macroscopic high-interaction residual B^-3 sum_{|n-m|>=eps B}(2B-max) sum_{s,t} sum_{|A|>floor((1-eta)|P|)} f_A(1); proved equivalent (for all fixed eps) to whole-action decay, i.e. to base-16 normality.',
 q='all eps>0, all late shells',rs='OPEN',as_='CONJECTURE',agree=True,dep=['principia_pascalis_long_range:PL-04','principia_pascalis:PA4-B']),
dict(lid='PL-OBS',kind='refutation',line=None,path=PACKET+'/VALIDATION.md',st='At B=32 and B=64 the exact selected raw macroscopic sum (|n-m|>=B/4) exceeds the entire low-half-order upper bound, so its high-order contribution is strictly positive there; the rule "high-order action is nonpositive at every B" is refuted.',
 q='two finite shells',rs='finite exact observation',as_='EXACT_FINITE_CERTIFICATE',agree=True,rech=False,rn='receipt.json values read (B=32 selected_macro_ppb 7714538 vs low_half_order_bound_ppb 1456); not recomputed.',note='Refutes only a per-B nonpositivity rule, not the asymptotic PL-07.'),
]
EDGES=[
('principia_pascalis_long_range:PL-01','principia_pascalis:PA4','equivalent_to','PL-A rewrites A_B (MANUSCRIPT.md:40-49)',True),
('principia_pascalis_long_range:PL-01','main:research/2026-12-14/principia_chebyshevi/THEOREMS.md#CH-02','suggests_connection','MANUSCRIPT.md:83-85 (Chebyshev phase mechanism reused on BBP pair)',False),
('principia_pascalis_long_range:PL-03','principia_pascalis_long_range:PL-02','requires','PL-PULSE gives nonzero alpha_p',True),
('principia_pascalis_long_range:PL-04','principia_pascalis_long_range:PL-03','requires','MANUSCRIPT.md:211-214',True),
('principia_pascalis_long_range:PL-05','main:docs/principia/SELECTED_PAIR_ESTIMATE.md#XXVII-SP1','generalizes','MANUSCRIPT.md:303-306 (same-cut refractory -> mixed cuts)',True),
('principia_pascalis_long_range:PL-06','main:research/2026-12-03/curvatura_prime_birth_cancellation/SHADOWS.md#BC-09','generalizes','MANUSCRIPT.md:317-319',True),
('principia_pascalis_long_range:PL-06','principia_pascalis_long_range:PL-07','contradicts','PL-06 refutes origin-free versions of PL-07 (not PL-07 itself)',True),
('principia_pascalis_long_range:PL-07','principia_pascalis_long_range:PL-04','requires','MANUSCRIPT.md:366-390',True),
('principia_pascalis_long_range:PL-02','main:research/2026-12-03/curvatura_prime_birth_cancellation/CANCELLATION.md#BC-02','generalizes','MANUSCRIPT.md:130-132 (moving macroscopic lag vs fixed-lag births)',True),
]
