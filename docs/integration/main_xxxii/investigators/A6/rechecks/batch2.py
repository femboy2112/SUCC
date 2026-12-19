import sys; sys.path.insert(0,'/home/claude/scratch/A6')
from lib import *
FR='docs/PI_NORMALITY_FRONTIER.md'
R='research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md'
cl=[]
cl.append(C('zero_anchored_lambda_haar:OVERLAP-ID','research/2026-11-10/zero_anchored_lambda_haar/CONSTRUCTION.md','identity',
 "With H_nu=F_nu-F_{Q nu}, D(nu)=int|H_nu|, adjacent blocks mu^-_M, mu^+_M: D_{2M}=(D(mu^-)+D(mu^+))/2-Omega_M, Omega_M=int min(|H_-|,|H_+|)1[H_-H_+<0]; weighted odd-length version D_N=pD_-+qD_+-2int min(p|H_-|,q|H_+|)1[H_-H_+<0].",
 'exact signed identity (decomposition, not a gain)','CLASSICAL',True,'(see coverage)','research/2026-11-10/zero_anchored_lambda_haar/CONSTRUCTION.md',line=145,
 quant='every pair of adjacent blocks; exact',proof='|a+b|=|a|+|b|-2min(|a|,|b|)1[ab<0] applied pointwise to the linear CDF defect.',
 rechecked=True,recheck='A6: pointwise L1 triangle-equality identity verified by hand; trivially exact.',
 strongest='Two-scale (M vs 2M) L1 telescoping in the time/radial direction',
 apps='L1 analogue of the LR parallelogram (radial leg of M(r,q)); Omega lower bound would be a sufficient route (open)',notes='Elementary identity; original application.',dest=FR+' sec 5'))
cl.append(C('basel_tauberian:BASEL-GATE','research/2026-11-10/basel_crt_omega_phasebridge/SIGNED_BASEL_TAUBERIAN.md','theorem',
 "F_h(A)=sum_{n>=A}e(hY_n)/n^2, B_A(h)=(F_h(A)-F_h(2A))/omega_A: (1/A)sum_{A<=n<2A}e(hY_n)->0 <=> A F_h(A)->0 <=> B_A(h)->0.",
 'exact equivalent gate','CLASSICAL',True,'(see coverage)','research/2026-11-10/basel_crt_omega_phasebridge/SIGNED_BASEL_TAUBERIAN.md',
 quant='each fixed h, bounded phases',proof='Signed summation by parts (Abel) between dyadic shell means and n^-2-weighted tails.',
 strongest='Restatement of the Weyl gate with Archimedean weight',level='read_statement',
 apps='Two-scale (A,2A) telescoping/summation-by-parts template',notes='Classical Abel summation; no estimate.',dest=FR+' sec 4'))
cl.append(C('selected_current_front:MARTINGALE-ENERGY','docs/PI_BRANCH_CURRENT_FRONTIER_2026-11-03.md','identity',
 "E_K(A)=16^K sum_{|w|=K}mu_A(w)^2 satisfies E_K-1=sum_{l<K}16^{l+1}sum_{w,j}(mu_A(wj)-mu_A(w)/16)^2.",
 'inherited PR #488 (elementary 16-ary martingale identity)','CLASSICAL',True,'(see coverage)','docs/PI_BRANCH_CURRENT_FRONTIER_2026-11-03.md',line=13,pr=488,
 quant='every finite probability, every depth K',proof='Pythagoras for child masses around uniform split of parent (sum_j mu(wj)=mu(w)).',
 rechecked=True,recheck='A6: rederived: E_{l+1}-E_l=16^{l+1}sum(mu(wj)-mu(w)/16)^2 since cross term vanishes; E_0=1. Exact.',
 strongest='Earliest main occurrence of the cross-resolution Haar telescoping later used by HB-05/TA-2/MR-03',
 apps='q-direction telescoping in M(r,q)',dest=FR))
cl.append(C('selected_current_front:SUFFICIENT-ENERGY','docs/PI_BRANCH_CURRENT_FRONTIER_2026-11-03.md','obligation',
 "E_{K_A}(A)=o(K_A) on all large dyadic epochs with K_A=floor(log_16 log A) implies pi normal (#476, conditional); sufficient open bound J_{A,m_A/2}=o(K_A).",
 'CONDITIONAL / OPEN','CONDITIONAL',True,'(see coverage)','docs/PI_BRANCH_CURRENT_FRONTIER_2026-11-03.md',line=17,pr=476,level='read_statement',
 notes='Superseded front door (navigation note); status consistent.',dest='docs/archive'))
cl.append(C('osp:CONDUCTOR-FLAT','docs/PI_FRONTIER_CONTRACT.md','theorem',
 "Conductor-growth times (Q_{m+1}>Q_m, Q_n=lcm den r(j)) contribute o(1) to the signed purity defect: (2/(N^2H_N))sum_{growth m} m|q_{m,H_N}-H_N|<=2(H_N-1)B_N/N=o(1); surviving gate is the signed flat-timeline sum <=0 (OPEN).",
 'unconditional PAPER-PROVED partial-timeline saving; boxed estimate OPEN','ORIGINAL_PROVED',True,'(see coverage)','docs/PI_FRONTIER_CONTRACT.md',line=106,
 quant='prescribed width H_N~sqrt(log_2 N)',strongest='Prime-birth (conductor-growth) clocks are paid unconditionally; flat clocks carry the obstruction',
 apps='Ancestor of LC-06/RP prime-birth block partition used in MR-03/04',level='read_full',dest='docs/PI_FRONTIER_CONTRACT.md'))
cl.append(C('bifurcationis_bbp:BF-04','research/2026-12-12/principia_bifurcationis_bbp/README.md','identity',
 "For a^r=16 (a=4,-4,r=2; a=2,r=4), A_l=r^{-1}sum_j e(-lj/r)psi((T_a^j)_*mu): sum_l||A_l||^2=r^{-1}sum_j J((T_a^j)_*mu), ||A_0||^2=J(nu); r=2: [J(mu)+J(T_a mu)]/2=J(nu)+||(psi(mu)-psi(T_a mu))/2||^2.",
 'PROVED LOCAL','CLASSICAL',True,'(see coverage)','research/2026-12-12/principia_bifurcationis_bbp/README.md',line=102,pr=920,
 quant='any finite cloud; exact',proof='Finite Fourier (DFT) Parseval in Green Hilbert space.',
 rechecked=True,recheck='A6: parallelogram/DFT Parseval; Green feature norm^2=sum_{h!=0}1/(2pi^2h^2)=1/6 checked.',
 strongest='Two-rate (a vs a^r=16) exact parallelogram identity',apps='Two-rate bridge for the radial/clock leg of M(r,q)',dest=FR))
cl.append(C('bifurcationis_bbp:BF-05','research/2026-12-12/principia_bifurcationis_bbp/README.md','theorem',
 "sqrt(J(mu))<=C(K-1)/B+sqrt[r/(6K)+r L_K sqrt(J(nu)/2)], C=1/sqrt6, L_K=(2/(sqrt3 K^2))sum_{i<j<K}(16^j-16^i); hence J(nu)->0 <=> J(mu)->0 on the actual completed orbit; rate J(mu)=O(1/log(1/J(nu))).",
 'PROVED LOCAL; decay OPEN','ORIGINAL_PROVED',True,'(see coverage)','research/2026-12-12/principia_bifurcationis_bbp/README.md',line=120,pr=920,
 quant='every B,K',proof='Positivity mu<=r nu, Lipschitz test G_K with Haar mean 1/(6K), consecutive-orbit shift.',
 rechecked=True,recheck='A6: int G_K dm=1/(6K) (B2(0)=1/6, off-diagonal dilations mean zero) checked; rest read.',
 strongest='Nonlinear (logarithmic) inverse two-rate transport; criterion only',apps='candidate bridge: converts a pooled (coarse-rate) bound into a fine-rate bound with explicit loss',
 controls=['BF-06 stationary countermodel to linear inverse'],dest=FR))
cl.append(C('bifurcationis_bbp:BF-06','research/2026-12-12/principia_bifurcationis_bbp/README.md','counterexample',
 "Alternating base-4 Bernoulli measures mu_+-, T_4 mu_+=mu_-, give pooled J tiny vs individual J of order eps^2: no linear inverse transport.",
 'PROVED LOCAL','ORIGINAL_PROVED',True,'(see coverage)','research/2026-12-12/principia_bifurcationis_bbp/README.md',line=149,pr=920,level='read_statement',
 strongest='No linear two-rate inverse; any M(r,q) bound via pooling must be nonlinear',dest=FR))
cl.append(C('reditus:XB-01',R,'no_go',"Seed-covariant statements hold at every seed; finite observational data cannot certify normality (non-normal seeds comeager); exact U_0=0 pins the seed.",'BOUNDARY (PROVED)','ORIGINAL_PROVED',True,'(see coverage)',R,line=91,pr=None,level='read_statement',
 strongest='Any proof must use U_0=0 non-covariantly',dest=FR))
cl.append(C('reditus:XB-02',R,'theorem',"Rational mutation c=a/(2^e q): exact AP-energy invariance E_P(I;x+c)=E_P(I;x), J(mu_I(x+c))<=E_P(I;x); masking family shows no linear transfer (P=2,c=1/17); power inverse E_P<=C J^theta open with theta<=1/2.",'PROVED / PROVED-FINITE','ORIGINAL_PROVED',True,'(see coverage)',R,line=129,
 rechecked=False,recheck='periodicity proof (a) checked by hand: 16^{n+P}c-16^n c in Z since q|16^P-1.',dest=FR))
cl.append(C('reditus:XB-03',R,'theorem',"Every P-periodic hex stretch of pi/16 starting after position n>=1 has length k<=41n+42P-42 (Mahler 1953); asymptotically kappa_P(alpha)<=mu(pi)-1<=6.103205334137 (Zeilberger-Zudilin 2020).",
 'CONDITIONAL on Mahler 1953 / Zeilberger-Zudilin 2020','IMPORTED',True,'(see coverage)',R,line=183,
 hyp=['Mahler 1953: |pi-p/q|>q^-42, q>=2','Zeilberger-Zudilin 2020: mu(pi)<=7.103205334137'],
 rechecked=True,recheck='A6: exponent arithmetic 1-n-k>-42(n-1)-42P => k<41n+42P-41 <=> k<=41n+42P-42 rechecked; frontier wording (k<41n+42P-41) and manuscript (<=41n+42P-42) agree for integers.',
 notes='Audit rival reading accepted in repo: this is Mahler restricted to denominators 16^{n-1}(16^P-1); BBP enters only via 16 alpha=pi. Repo label CONDITIONAL is honest; audited IMPORTED (classical theorem specialization).',dest=FR))
cl.append(C('reditus:XB-05',R,'no_go',"For every q>=2 the Shallit seed y, x_N and x*_M collapse t_{B,q}->delta_0 while satisfying forcing, any N certified digits, Mahler's inequality, mu=2, transcendence and XB-03; non-collapse inequality t_{B,q}(0)<=1-min(1,q/256)*(hex digit-change density); every lock bound g->inf is compatible with collapse. Minimal missing input is a density statement such as (CH).",
 'BOUNDARY (PROVED given named imports)','CONDITIONAL',True,'(see coverage)',R,line=283,
 depends=['gandalf:GA-22'],strongest='Wall: no pointwise/Diophantine input gives the diagonal; density needed',
 apps='Hostile control set any M(r,q) bound must fail on: y-alpha, x_N-alpha, W1-alpha, TM-alpha, dyadic shell lock',dest=FR))
cl.append(C('gandalf:GA-22','research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md','theorem',
 "Selected cyclic diagonal reduces to the tent law t_{B,q} of the actual sum; ||t_{B,q}-u_q||_1->0 for every fixed q is equivalent to selected equidistribution.",
 'PROVED LOCAL (donor); Main XXX audit: conditional on Bourgain-Chang Thm 2.5 and PE-05/06','CONDITIONAL',True,'(see coverage)','research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md',line=96,pr=921,
 hyp=['Bourgain-Chang short-sum theorem (imported, PDF not re-opened per audit)','PE-05/06'],level='read_statement',
 notes='Donor text CUCC_RESONANCE.md:41,225 still calls GA-19 "unconditional"; integration audit docs/integration/main_xxx/CLAIM_AUDIT.md:42 corrects to conditional. Donor unchanged by policy -> standing internal inconsistency.',dest=FR))
cl.append(C('gandalf:GA-19','research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md','theorem',
 "Any fixed number of distinct good prime rails (4B<p<=8B, ord_p(16)>=p^{1/3}) jointly equidistribute on T^r on the shell, uniformly in the primes.",
 'donor: "unconditional selected result"; audit: PROVED LOCAL conditional on Bourgain-Chang','CONDITIONAL',False,'(see coverage)','research/2026-12-13/principia_gandalf/CUCC_RESONANCE.md',line=13,pr=921,
 disagree='Donor says unconditional (line 41, 225); Main XXX CLAIM_AUDIT says conditional on imported Bourgain-Chang; frontier follows audit. A6 agrees with audit.',level='read_statement',dest=FR))
cl.append(C('unitatis:UK-2','research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md','theorem',
 "D(0)>=min_s D(s)=15(3-4 log 2)/(1024 B^2)+O(B^-3) on the common line; minimum at a weighted median of rational slopes.",
 'DISCLOSED / PROVED','ORIGINAL_PROVED',True,'(see coverage)','research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md',line=57,pr=926,
 rechecked=True,recheck='A6: the coefficient integral int_{[1,2]^2}|u^-2-v^-2|=2(3/2-2log2)=3-4log2 rechecked numerically; identical Riemann sum to SP3.',
 notes='DUPLICATE/REDISCOVERY inside repo: same locked-seed constant 3-4log2 (=(12-16log2)/4) as XXVII-SP3 (SELECTED_PAIR_ESTIMATE.md) without citing SP3. Normalizations differ (15/1024 vs 4).',dest=FR))
cl.append(C('unitatis:UK-3','research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md','refutation',
 "Rounding the optimal seed to multiples of 3^-m keeps every bank primary and changes D by <=15/(32B^4): no fixed improvement of the leading loss coefficient follows from bank + local forcing.",
 'REFUTED route (with Main XXX correction: seeds shell-dependent, violate XB-03 for B>=22)','REFUTED',True,'(see coverage)','research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md',pr=926,level='read_statement',dest=FR))
cl.append(C('seinfeld_phase:SPH-06','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md','theorem',
 "An all-prime edge-phase family whose every prime multiplication square commutes is a gradient chi_p(n)=f(pn)-f(n) for a unique potential f up to constant.",
 'CLASSICAL / PROVED PAPER','CLASSICAL',True,'(see coverage)','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md',line=12,pr=294,
 strongest='Discrete Poincare lemma on the multiplicative lattice: zero curvature (all mixed differences vanish) <=> potential exists',
 apps='Exact potential criterion for a mixed difference: M=0 cellwise iff U separable/gradient',level='read_statement',dest='docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md'))
cl.append(C('seinfeld_phase:SPH-05','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md','counterexample',"Edge phases n/p: cross-prime defect D_{p,q}(n)=n((q-1)/p-(p-1)/q) mod 1; p=2,q=3,n=1 gives 2/3.",'PROVED PAPER / REFUTED automatic gluing','ORIGINAL_PROVED',True,'(see coverage)','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md',line=11,pr=294,
 rechecked=True,recheck='A6: two routes n->pn->pqn vs n->qn->pqn differ by n((q-1)/p-(p-1)/q) up to sign; (1/1)-(1/3)=2/3 mod 1.',dest='docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md'))
cl.append(C('seinfeld_phase:SPH-08','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md','counterexample',
 "A nonnormal rational counterfeit source (SS-08) admits the same coherent prime-gradient lifts with mixed phase <=1/(16n^2), so every fixed-frequency mixed-phase Cesaro average ->1: potential/flatness does not imply mixing.",
 'PROVED PAPER / REFUTED generic phase-to-mixing implication','REFUTED',True,'(see coverage)','docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md',line=14,pr=294,
 strongest='Hostile control for any Stokes-type potential argument: small mixed differences coexist with nonnormality unless four-pole forcing is used',level='read_statement',
 apps='Necessary control for a Stokes-CUCC potential for M(r,q)',dest='docs/CLAIM_SUPPLEMENT_SEINFELD_PHASE.md'))
cl.append(C('recursive_carrier_triangle:OCT-01','research/2026-10-29/recursive_carrier_triangle/ORDER_CURVATURE_AND_SOURCE_CONTROLS.md','theorem',
 "On a monotone rectangle with positive edge laws, log P(w)/P(v)=sum_{i,j}(1[j<r_v(i)]-1[j<r_w(i)]) kappa(i,j), kappa=log of diamond odds ratio p_L(l,r)p_R(l+1,r)/(p_R(l,r)p_L(l,r+1)).",
 'exact discrete Stokes law (paper proof)','CLASSICAL',True,'(see coverage)','research/2026-10-29/recursive_carrier_triangle/ORDER_CURVATURE_AND_SOURCE_CONTROLS.md',line=50,
 quant='finite rectangles, strictly positive edge laws',proof='Adjacent LR->RL swaps; each changes the ratio by the cell odds.',
 strongest='Path-ratio = sum of cell curvatures over the enclosed area (discrete Stokes)',
 apps='Template: M(r,q) is the cell curvature of U on the (log2 r, q) lattice; sums of M over a region equal boundary (corner) values exactly as in MR-04',dest='docs/principia'))
cl.append(C('principia_curvatura:PC-03','research/2026-12-02/principia_curvatura/THEOREMS.md','theorem',
 "Hodge decomposition A=d0 f+d1* beta+h on a finite cochain complex; max_e|A_e-d0 f(e)|>=|<A,c>|/m for any cycle c of length m (distance to gradients bounded below by cycle period).",
 'PROVED (classical, Jiang-Lim-Yao-Ye 2011)','CLASSICAL',True,'(see coverage)','research/2026-12-02/principia_curvatura/THEOREMS.md',line=24,level='read_statement',
 strongest='Representation-capacity obstruction: nonzero circulation cannot be absorbed by any potential',
 apps='Quantifies when a Stokes-CUCC potential cannot exist: any closed-loop period of the (r,q) work cochain lower-bounds the potential error',dest='docs/principia'))
cl.append(C('observer_relative_return:OR-05','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md','conjecture',
 "Original coupled high-depth maximal-subinterval sup_I A^{-1}|sum_I e(H(Y_n+Z_n))|=o(1/log A).",'UNVERIFIED / OPEN','CONJECTURE',True,'819fe660','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md',line=10,pr=523,dest=FR))
cl.append(C('observer_relative_return:OR-F','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md','refutation',
 "'Zero-return, flat frame transport or smooth-frame cancellation implies original pi normality' is refuted: radial Z stays fixed-h coherent; companion Y*=-Z_{n+l} gives no coupled cancellation; coherent wrong-seed forcing.",
 'REFUTED implication','REFUTED',True,'819fe660','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md',line=11,pr=523,
 strongest='Two-clock frame changes cannot manufacture cancellation',dest=FR))
cl.append(C('observer_relative_return:SJ-04','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md','identity',
 "At H=O(A^2 log A), transported source phase error O_m(log A/A^m) against unit-bounded arbitrary observer factors (exact Ward identity + bounded residual).",
 'Disclosed exact Ward identity + bounded residual','ORIGINAL_PROVED',True,'819fe660','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md',line=22,pr=523,level='read_statement',
 apps='Ward-type exact transport; pays phase transport, not the size of the signed sum',dest=FR))
cl.append(C('observer_relative_return:OR-03c','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md','theorem',
 "At q in (log A/16, log A], the sharp delayed radial response is Theta_l(1/log A), not o(1/log A).",'Disclosed','ORIGINAL_PROVED',True,'819fe660','research/2026-11-04/observer_relative_return/CLAIM_LEDGER.md',line=8,pr=523,level='read_statement',dest=FR))
cl.append(C('pi_pascal_mahler:V2-DELTA','research/2026-10-24/PI_PASCAL_MAHLER_SOURCE.md','theorem',
 "For every k>=1 and t in Z_2: v_2(Delta^k r(t))=v_2(Delta^k F(t))=k-1+v_2(k!)=2k-s_2(k)-1 (r the four-pole forcing, F the zero-initial unwrapped source).",
 'explicit elementary proof','ORIGINAL_PROVED',True,'(see coverage)','research/2026-10-24/PI_PASCAL_MAHLER_SOURCE.md',pr=270,
 rechecked=True,recheck='A6 check_pascal.py: 0 mismatches for k<=13, integer t in [-20,60); TF signature v2(Delta_2^m U_t)=2m-1+v2(m!) 0 mismatches m<=9, t<200-2m.',
 strongest='Exact dyadic Mahler-coefficient valuations of the source (finite-difference rigidity)',
 apps='Finite-difference remainder input named by MR next lamp (TF numerator constraint)',dest='docs/principia/SOURCE_PASSPORT.md'))
cl.append(C('mahler_boundary:MAHLER-MEASURE','research/2026-11-20/mahler_boundary_assimilation/README.md','identity',
 "Source polynomial Q(t)=4-2t^3-t^4-t^5=(1-t)(t^2+2)(t^2+2t+2); log Mahler potential m(rho) has slope (root count) changes 0->1->5 at rho=1, sqrt2.",
 'exact (auxiliary radial observer)','CLASSICAL',True,'(see coverage)','research/2026-11-20/mahler_boundary_assimilation/README.md',pr=681,
 rechecked=True,recheck='A6: polynomial product expanded exactly to 4-2t^3-t^4-t^5 (BBP numerator); roots |t|=1 (one), sqrt2 (four) -> Jensen slopes 0,1,5.',
 limits='Auxiliary radial flow, not BBP time successor; source series is not k-Mahler (Bezivin)',dest='docs/principia'))
cl.append(C('two_carry_r0:TCD','research/2026-11-21/zero_seed_two_carry_r0/README.md','theorem',
 "Digit telescoping d_n=b_n+e_n+delta_n-16 delta_{n-1}; impulse carry e_n has refractory period 2log_16 n+O(1) and shell frequency O(1/log B) for every seed; delta_n (tail cofactor crossing) uncontrolled; zero density of both does not imply R0.",
 'Proved (refractory) / not proved (delta)','ORIGINAL_PROVED',True,'(see coverage)','research/2026-11-21/zero_seed_two_carry_r0/README.md',level='read_statement',
 strongest='Exact carry coboundary (delta is a potential for the digit/raw-digit difference)',apps='Historical carry potential: delta_n acts as a one-step coboundary; candidate boundary term for a Stokes potential',dest=FR))
cl.append(C('frontier_rungs:LMF-03','research/2026-11-12/frontier_rungs/CLAIM_LEDGER.md','theorem',
 "Ladder normality => (CH_k) => (CH) => R1 => R0, each strict; R0 <=> delta_0 not in M(xi) <=> positive lower shell density of binary digit changes; thresholds limsup D(nu_B)<1/4 => R1, <1/60 => (CH).",
 'PROVED LOCAL (some witnesses use IMPORTs)','ORIGINAL_PROVED',True,'(see coverage)','research/2026-11-12/frontier_rungs/CLAIM_LEDGER.md',line=16,level='read_statement',
 strongest='Ladder of rungs below normality for every real number',dest=FR+' sec 9'))
cl.append(C('pi_frontier:R0','docs/PI_NORMALITY_FRONTIER.md','conjecture',"R0: exists eta>0,B0 with Re W_B(1)<=1-eta for all integer B>=B0 (pi).",'OPEN','CONJECTURE',True,'58fc90ef',FR,line=663,dest=FR))
cl.append(C('pi_frontier:CH','docs/PI_NORMALITY_FRONTIER.md','conjecture',"(CH): limsup_B Re W_B(15)<1, i.e. hex digit changes have positive lower shell density (pi).",'OPEN','CONJECTURE',True,'58fc90ef',FR,line=665,
 apps='Minimal missing density input per XB-05 and UK-2/3',dest=FR))
cl.append(C('pi_frontier:LOCALIZED-OBSTRUCTION','docs/PI_NORMALITY_FRONTIER.md','obligation',
 "Authentic prime-complement CUCC diagonal must cancel on the zero-seeded chronology: ||t_{B,q}-u_q||_1->0 for each fixed q on the literal source.",'OPEN (equivalent to selected equidistribution via GA-22)','CONJECTURE',True,'58fc90ef',FR,line=27,
 depends=['gandalf:GA-22'],notes='Repo explicitly: "a restatement, not progress".',dest=FR))
cl.append(C('mahler_radialis_offmain:MR-04','research/2026-12-17/principia_rigiditatis_mahler_radialis/MANUSCRIPT.md','identity',
 "M(r,q)=U(2r,q)-U(r,q)-U(2r,q+1)+U(r,q+1)=(1/(rB^2))Re sum_{a,gamma,beta<2^q}[C_{a,beta}conj C_{a+r,beta+2^q}+C_{a,beta+2^q}conj C_{a+r,beta}]; E_B=sum_q[sum_{j<J}M(r_j,q)+2M(r_J,q)]+O(B^{delta-11/40}+B^{delta-1}).",
 'PROVED LOCAL / DISCLOSED (off-main, PR #973)','ORIGINAL_PROVED',True,'c5085e61','research/2026-12-17/principia_rigiditatis_mahler_radialis/MANUSCRIPT.md',line=244,pr=973,branch='research/principia_rigiditatis_mahler_radialis-2026-12-18',
 rechecked=True,recheck='A6 check1.py: rectangle identity verified exactly on random Gaussian-integer atom arrays (Q=4 binary levels, r in {1,2,3,5}) with sliding windows at every integer a and zero padding. Hypothesis needed: windows indexed by ALL integer starts a (not a tiling), parent bins = union of sibling bins beta, beta+2^q.',
 strongest='Exact signed rectangle identity; telescoped terminal readout',level='read_statement',
 notes='OUT OF MAIN SCOPE: read only to anchor the bridge search. The open arrow (B^{o(1)} per cell) is the target for which historical bridges are catalogued.',dest='(off-main)'))
add(cl,[
 ('selected_current_front:MARTINGALE-ENERGY','branch_excess:HB-05','generalizes','HB-05 is the centered/predecessor refinement of the 16-ary martingale energy identity',True),
 ('dual_volume:TA-2','mahler_radialis_offmain:MR-04','suggests_connection','q-direction innovation identity; MR-04 = radial difference of TA-3-type increments',True),
 ('bifurcationis_bbp:BF-04','mahler_radialis_offmain:MR-04','suggests_connection','same parallelogram/DFT Parseval mechanism as LR overlap identity (r vs 2r)',True),
 ('zero_anchored_lambda_haar:OVERLAP-ID','mahler_radialis_offmain:MR-04','suggests_connection','L1 two-block analogue of U(2r)-U(r) cross term',True),
 ('signed_innov:LC-07','mahler_radialis_offmain:MR-04','suggests_connection','LC-07 F_B is the q-telescoped far-block sum; MR-04 refines it into radial-dyadic cells',False),
 ('single_residue:RIESZ-AMPLIFICATION','mahler_radialis_offmain:MR-04','supplies_bound_for','lower bound side (RP-01 analogue): persistent bias forces polynomial mixed sum',False),
 ('seinfeld_phase:SPH-06','mahler_radialis_offmain:MR-04','suggests_connection','vanishing mixed differences <=> potential (discrete Poincare lemma)',True),
 ('seinfeld_phase:SPH-08','seinfeld_phase:SPH-06','contradicts','flat potentials exist for nonnormal counterfeit: potential alone insufficient',True),
 ('recursive_carrier_triangle:OCT-01','mahler_radialis_offmain:MR-04','suggests_connection','discrete Stokes: area sum of cell curvature = boundary ratio',True),
 ('principia_curvatura:PC-03','mahler_radialis_offmain:MR-04','suggests_connection','cycle-period lower bound on distance to gradients',True),
 ('incrementi:MX-3','mahler_radialis_offmain:MR-04','suggests_connection','explicit cyclic flux F(x,y)=(y-x)^3/(x+y) bounding squared second differences',True),
 ('osp:CONDUCTOR-FLAT','signed_innov:LC-06','suggests_connection','prime-birth/conductor clocks partition',True),
 ('reditus:XB-05','pi_frontier:CH','requires','XB-05(b1): (CH) implies non-collapse',True),
 ('gandalf:GA-22','pi_frontier:LOCALIZED-OBSTRUCTION','equivalent_to','GA-22',False),
 ('unitatis:UK-2','selected_pair:SP3','equivalent_to','same Riemann-sum constant 3-4log2 for locked seed',True),
 ('bifurcationis_bbp:BF-06','bifurcationis_bbp:BF-05','contradicts','no linear version of BF-05',True),
 ('reditus:XB-02','bifurcationis_bbp:BF-05','requires','XB-02(g) imports BF-05',True),
 ('pi_pascal_mahler:V2-DELTA','proof_spine:PS-EQUIV','suggests_connection','TF-01 second authentication uses even-step 2-adic signatures',True),
])
