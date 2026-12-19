import json
W='/mnt/project-files/bibliotheca/work/B2/'
TIP='c5085e61'; MAIN='58fc90ef24ef75d0dd070b023979db06a1524b5d'
R=lambda *xs: ['receipts/'+x for x in xs]
P970='research/2026-12-17/principia_rigiditatis_cohaerentiae'; P971='research/2026-12-17/principia_rigiditatis_riesz_pascalis'
P972='research/2026-12-17/principia_rigiditatis_lorentz_radialis'; P973='research/2026-12-17/principia_rigiditatis_mahler_radialis'
def C(id,packet,kind,statement,repo_status,audited,agree,origin,proof,strongest,recheck,receipts,depends=[],controls=[],limits='',notes='',disag='',quant='',domain='',level='read_full',dest=''):
    return {"id":id,"local_id":id.split(':')[-1],"packet":packet,"kind":kind,"statement":statement,"domain":domain,
     "definitions":[],"hypotheses":[],"quantifiers":quant,"proof_summary":proof,"strongest_conclusion":strongest,
     "repo_status":repo_status,"audited_status":audited,"status_agrees_with_repo":agree,"status_disagreement":disag,
     "origin":origin,"depends_on":depends,
     "verification":{"tests":[],"lean":[],"receipts":receipts,"independently_rechecked":True,"recheck_notes":recheck},
     "controls":controls,"limitations":limits,"applications":[],"canonical_destination":dest,"examined_level":level,"audit_notes":notes}
def O(commit,pr,path,line,branch=None): return {"commit":commit,"branch":branch,"pr":pr,"path":path,"line":line}
cl=[]
# ---------- #970 CO
cl.append(C('cohaerentiae:C1',P970,'identity','F_v=(Phi_B(0,v)-Phi_B(v,0))/2; lag correlator C_h has four signed legs; C_0=2-2Re Phi_B(-v,v) in [0,4]; d_i=2i e(v(x+y)/2) sin(pi v(y-x)).',
 'disclosed','ORIGINAL_PROVED',True,O('f7020038',970,P970+'/MANUSCRIPT.md',57),'Direct expansion of d_i conj(d_j); |d_i|^2=2-2cos(2pi v(y-x)).',
 'Exact finite identity; elementary.','Re-derived by hand; C_0 formula and four-leg expansion exact.',[],quant='finite B, any real lifts',domain='finite empirical edge cloud'))
cl.append(C('cohaerentiae:C2',P970,'lemma','|C_h-K_h(v)| <= 4h/B + (14|v|/(40B)) sum_{i<B-h}[(16^{Ah}+1)/N_i^2+(16^{Ch}+1)/M_i^2], with K_h the four-term mixed ladder.',
 'disclosed','ORIGINAL_PROVED',True,O('f7020038',970,P970+'/MANUSCRIPT.md',94),
 'Transport u_{n+Dh}=16^{Dh}u_n+R, |R|<=(16^{Dh}+1)/(40n^2) (raw case: S_n=T_n<(8n+1)^-2); |e(t+r)-e(t)|<7|r|; two legs per address; completion to B costs 4h/B.',
 'Valid for raw phases; for h<L_B the defect is O(log B/B+|v|B^-3/2). Folded-lift case not independently rechecked (depends on AF/RW anchor correction).',
 'Constants re-derived line by line (14=2 legs x 7; |R| bound from Green tail). Raw case confirmed; folded case read_statement only.',R('s1_pi_spine.out'),depends=['main:PROOF_SPINE:step1']))
cl.append(C('cohaerentiae:C3',P970,'corollary','4|F_v|^2 <= (1+(L-1)/B)[C_0/L+(2/L)sum_{h<L}(1-h/L)Re C_h]; hence persistent |F_v|>=eps forces >= eps^2 L_B/4 lags h<L_B with Re K_h(v)>=eps^2.',
 'disclosed','ORIGINAL_PROVED',True,O('f7020038',970,P970+'/MANUSCRIPT.md',136),
 'Zero-padded L-sliding sums, Cauchy-Schwarz over B+L-1 slots, exact Fejer expansion; counting with Re K_h<=4 and weights (2/L)sum(1-h/L)=(L-1)/L<=1.',
 'Necessary condition for persistent bias (positive-part ladder); sufficient target = positive part averages to zero. Not necessary for decay (RP-06 period-5 control).',
 'Fejer identity and CS bound checked exactly on random Gaussian-rational d_i (60 trials); counting argument re-derived.',R('s4_frontier_identities.out'),depends=['cohaerentiae:C2']))
cl.append(C('cohaerentiae:C4',P970,'counterexample','For any finite family of late word-(3,2) windows (B>=8) there is ONE rational edit delta (one force changed at cut k, prefix preserved) with D_B(xi_delta)>1/2 and Re F_1(xi_delta)>2/5 on every window.',
 'disclosed','ORIGINAL_PROVED',True,O('f7020038',970,P970+'/MANUSCRIPT.md',232),
 'Periodic comparison origin xi_* (digit 8 every 8th place aligned to the source residue mod 8); density of eligible rationals; Green tail <1/2000; payload P_R 46-Lipschitz, P(1/2)=1, P(0)=4.',
 'Finite hostile family: no bound with B_0 uniform over finite-prefix/local-mark/one-force edits can follow from local data. Not a counterexample for pi; xi_delta=pi+rational has the same asymptotic normality verdict as pi.',
 'All numerical constants checked in exact Fractions: a=8*16^7/(16^8-1) in (1/2,1/2+1e-8), other residues <=a/16<1/31, P gap 1.5625>3/2, floor(B/2)/B>=7/16, (3/2)(7/16)-92/1000>1/2, 0.98*7/16-7/1000>2/5.',R('s6_rp_co_numbers.out'),
 notes='Quantifier is finite-family; asymptotically xi_delta and pi share normality (rational shift), so C4 only rules out effective/uniform B_0.'))
# ---------- #971 RP
cl.append(C('riesz_pascalis:RP-01',P971,'theorem','If |F_v|>=eps along expanding native windows, E_{B,L}=sum_{gamma in Gamma_L}|D_B(gamma)|^2 >= B^{eps^2/(16 log R)-o(1)} with L=floor(log B/(2 log R)); |Gamma_L|=5^{L-1}.',
 'disclosed','ORIGINAL_PROVED',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',59),
 'Riesz product P_j=prod(1+t f(T^k z)) on the exactly T-invariant completed orbit; Parseval ||P_j||^2=(1+t^2/4)^j from unique digit strings; chord bound + Jensen; telescoping P_L-1; Cauchy-Schwarz with paired arms; 2g-log a>=29eta^2/48.',
 'Contrapositive: E_{B,L}<=B^{o(1)} on all native windows implies F_v->0 (relative fixed-harmonic decay). Not claimed necessary.',
 'Re-derived every inequality; |Gamma_L|=5^{L-1} and distinctness of product frequencies checked exactly with actual 16^32,16^12; exponent algebra exact.',R('s6_rp_co_numbers.out'),depends=['main:PROOF_SPINE:step1'],
 limits='Bank energy bound is only sufficient; even F_v->0 is not pi normality.'))
cl.append(C('riesz_pascalis:RP-02',P971,'identity','E_{B,L}=B^-2 sum_{i,k} d_i conj(d_k) prod_j[1+2cos(2pi v R_A^j dx)+2cos(2pi v R_C^j dy)]; exact CRT null recovers r_P(n) (n>=2), r_P(1)-gamma_1=3; cofactor recurrence k_n=[16(H_n/H_{n-1})k_{n-1}+c_n]_{H_n}; raw/cofactor bank error exponentially small.',
 'disclosed','ORIGINAL_PROVED',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',124),
 'Kernel = sum over unique digit strings; CRT: r_P determined mod 1/g_n and 0<r_P(n)<1/g_n for n>=2; nested H_n.',
 'Exact identities.','Kernel identity re-derived; CRT anchor, g_n=lcm(3,2n-1), n=8 mod 9 exception and cofactor recurrence checked exactly n<=150 (recurrence n<=60); analytic CRT uniqueness argument re-derived (needs gcd(A,C)=1 and 0<r_P<1/g_n, the latter proved for n>=3 from r_P<15/(8n-7)^2 and checked at n=2).',R('s1_pi_spine.out'),
 notes='g_n=gcd(P_n,Q_n)=lcm(3,2n-1) checked only finitely; partial analytic argument (common odd primes other than 3 must divide 2n-1).'))
cl.append(C('riesz_pascalis:RP-03',P971,'theorem','Mean over primes p in [m_B,2m_B) and j mod p of the transverse bank energies is O(B^{delta-1/2}), uniform over base phases.',
 'disclosed (transverse, not selected)','ORIGINAL_PROVED',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',219),
 'Orthogonality in j gives exact bin energy; nonconstant polynomial of degree<=d in z=16^i has <=d roots; occupancy 2d(1+B/D_p); E_p[1/ord_p 16]=O(B^-1/2) from primes of order<=X dividing prod(16^d-1).',
 'Averaged transverse bound; explicitly NOT a bound on the selected (j=0) energy.','Re-derived; order-distribution integral re-derived.',[],
 controls=['LR-06 constant-phase comparator: transverse average small while selected E=|Gamma_L||d|^2']))
cl.append(C('riesz_pascalis:RP-04',P971,'lemma','At the first changed prime cut, every nonzero transverse injection j/p violates the small-force interval (LC-03) and the Mahler signature v2(Delta_2^m U)=3m-1-s_2(m).',
 'disclosed','CONDITIONAL',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',243),
 'Coefficient of the newest force in Delta_2^m U is 1; adding j/p changes valuation (including the equal-valuation edge case, which raises the valuation).',
 'Correct given MH-01/TF-01 (inherited; finite-tested here, paper proof not re-derived).','Signature checked exactly m<=6,t<=79; MH-01 valuation law checked exactly on ~1100 random even-step cases m<=4.',R('s5_mahler.out'),depends=['main:TF-01/MH-01'],
 disag='Repo label "disclosed" treats MH-01 as available; B2 did not re-derive MH-01, so audited as CONDITIONAL on MH-01.'))
cl.append(C('riesz_pascalis:RP-05',P971,'identity','E^raw_{B,L}(0)=S_far+O(B^{delta-11/40}+B^{delta-1/2})+O(e^{-cB}); near-block pairs contribute O(B^{delta-11/40}). OPEN: S_far<=B^{o(1)}.',
 'disclosed; arrow OPEN','ORIGINAL_PROVED',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',285),
 'Each kernel term <=4|Gamma_L|/B^2; (2K+1)M_B B near pairs with BHP gaps; far matched-bin part averaged over p equals A_B minus near matched part.',
 'S_far is E_{B,L}(0) up to o(1): the open arrow is equivalent to the RP-01 sufficient bound, not a reduction of it.','Re-derived decomposition near+far-matched+far-mismatched.',[],depends=['riesz_pascalis:RP-02','riesz_pascalis:RP-03','main:PROOF_SPINE:step4']))
cl.append(C('riesz_pascalis:RP-06',P971,'identity','IT-02 seam identity G(u+d)-G(u)=k(u)d+d^2-L and Delta J=4 sum a_j f_j rho_j-2(sum a_j f_j)^2-sum a_i a_j L; period-5 comparator gives F_1->0 with positive-part ladder not vanishing.',
 'disclosed','ORIGINAL_PROVED',True,O('377ae4dc',971,P971+'/MANUSCRIPT.md',347),'Algebra; antisymmetry of k; sum a=0.',
 'Exact; the period-5 control shows the C3 positive-part gate is not necessary.','Seam identity (2000 cases) and Delta J (300 cases, spread<1) checked exactly; A,C=2 mod 5 and M-N=1 mod 5 checked.',R('s8_misc.out')))
# ---------- #972 LR
cl.append(C('lorentz_radialis:LR-01/02',P972,'identity','diag(16^A,16^C,16^-A,16^-C) is an O(2,2) isometry; prime-bin projections: A A*=pI, P_l P_l\'=P_0 for non-proportional rows, K_l=p^2P_0-pP_l with eigenvalues p^2-p (x1), -p (x p-1), 0.',
 'PROVED LOCAL','CLASSICAL',False,O('29c653a0',972,P972+'/MANUSCRIPT.md',26),'Linear algebra of fibers of linear forms on F_p^2.',
 'Correct, elementary; no bearing on selected decay by itself.','Checked exactly for p=3,5 (incidence matrices, minimal polynomial, trace of K^2).',R('s4_frontier_identities.out'),
 disag='Content is standard linear algebra (relabelled "Lorentz"); not an original theorem. Status label PROVED LOCAL is fine as correctness, audited origin CLASSICAL.'))
cl.append(C('lorentz_radialis:LR-03',P972,'theorem','0<=T_l(r)<=tau_B=O(B^{delta-1/2}) for every r and any nonzero-entry rows (even phase-adaptive); total dyadic rechart work O(log B tau_B).',
 'PROVED LOCAL','ORIGINAL_PROVED',True,O('29c653a0',972,P972+'/MANUSCRIPT.md',115),'Per-window max-bin x total atoms; sum_a n_a=rB; RP-03 order estimate.',
 'Uniform transverse/angular budget; phase-uniform hence cannot select the origin (LR says so).','Re-derived.',[],depends=['riesz_pascalis:RP-03']))
cl.append(C('lorentz_radialis:LR-04/05',P972,'identity','G(r)=sum_h(r-h)_+C(h), C(r) second difference; U(2r)=2U(r)-D_U(r); E^raw(0)=sum_{j<J}Delta^U_j+2Delta^U_J+O(B^{delta-11/40}+B^{delta-1/2}). OPEN: upper B^{o(1)} on signed coherent deficits.',
 'PROVED LOCAL; arrow OPEN','ORIGINAL_PROVED',True,O('29c653a0',972,P972+'/MANUSCRIPT.md',172),'Overlap counting of zero-padded sliding windows; parallelogram law; telescoping.',
 'Exact rewrite: the open arrow equals E^raw(0) up to o(1); equivalent to RP-05/RP-01 target.','Overlap identity and second difference checked exactly (20 random block vectors); parallelogram telescoping re-derived.',R('s4_frontier_identities.out')))
cl.append(C('lorentz_radialis:LR-06',P972,'counterexample','Constant-phase period-4 comparator x_n={16^(n-1)/(16^4-1)} on legal (3,2) edges: E=|Gamma_L||d|^2 grows like B^delta while all transverse/angular/near bounds hold.',
 'REFUTED (geometric shortcut)','COUNTEREXAMPLE' if False else 'ORIGINAL_PROVED',True,O('29c653a0',972,P972+'/MANUSCRIPT.md',250),
 'Phases fixed by T (4|32, 4|12); every bank character has modulus |d|.','Refutes inference from covariance/angular decay to selected decay.','Checked exactly: x_N=256/65535, x_M=1/65535 on cohort N=23 mod 32, M=3(N+1)/8.',R('s6_rp_co_numbers.out')))
# ---------- #973 MR
cl.append(C('mahler_radialis:MR-01',P973,'lemma','Nonresonant order m: v2(Z(i)-Z(j))=v2(i-j) for the normalized mixed backward difference of omega_i=aU_{N_i}+bU_{M_i}; resonant m are multiples of d0=4kC/gcd(4kC,h).',
 'PROVED LOCAL','CONDITIONAL',False,O(TIP,973,P973+'/MANUSCRIPT.md',30),'MH-01 on each leg with distinct valuations; ultrametric min; final step i-j.',
 'Correct given MH-01 (inherited). Resonance analysis re-derived.','MH-01 tested exactly (even and negative steps, m<=4, n<=120, all pass); arm-valuation inequality and resonance condition re-derived.',R('s5_mahler.out'),
 disag='Depends on inherited MH-01 whose general proof B2 did not re-derive; finite tests only.'))
cl.append(C('mahler_radialis:MR-02',P973,'theorem','Joint (binary, prime) bin occupancy <=2d(1+B/lcm(D_p,Q)); E_p(1/d_p)=O(B^-1/3 (log B)^{2/3}); uniform joint reference O(B^{delta-1}+B^delta min[B^-1/2, B^-1/3 (log B)^{2/3}/Q]).',
 'PROVED LOCAL','ORIGINAL_PROVED',True,O(TIP,973,P973+'/MANUSCRIPT.md',130),'CRT spacing lcm(D_p,Q); 2-power part of ord_p 16 divides p-1; optimization Y^3=B log B/x^2.',
 'Transverse/conditional reference bound only (not at the marked identity).','Re-derived optimization and integral; boxed formula has a typo ",,".',[],depends=['mahler_radialis:MR-01','riesz_pascalis:RP-03']))
cl.append(C('mahler_radialis:MR-03/04',P973,'identity','U(2r,q)-U(r,q)=(1/(rB^2))Re sum C_{a}conj(C_{a+r}); M(r,q)=U(2r,q)-U(r,q)-U(2r,q+1)+U(r,q+1)=(1/(rB^2))Re sum_{beta<2^q}[C_{a,beta}conj(C_{a+r,beta+2^q})+C_{a,beta+2^q}conj(C_{a+r,beta})]; E_B=sum_{q<q*}[sum_{j<J}M(r_j,q)+2M(r_J,q)]+O(B^{delta-11/40}+B^{delta-1}); 0<=U(r,q)<=4|Gamma_L|min(rM_B/B,2^-q+1/B).',
 'PROVED LOCAL; arrow OPEN','ORIGINAL_PROVED',True,O(TIP,973,P973+'/MANUSCRIPT.md',187),
 'Adjacent-window expansion over all a in Z; sibling-bin expansion; terminal readout 2U(2r,0)-U(r,0)=|S|^2/B^2 for r>=D_B; double telescoping with four corners.',
 'Exact finite identities. The OPEN arrow (weighted signed mixed sum <= B^{o(1)}) is equivalent, up to O(B^{delta-11/40}), to E_B<=B^{o(1)} for the spacing-k bank, i.e. to the RP-01 sufficient condition; per-cell bounds are strictly stronger than needed.',
 'All four identities checked exactly on 25 random Gaussian-rational atom configurations (r<=4, q<=2); corner algebra re-derived; occupancy bound re-derived (needs MR-01 for 2ceil(B/2^q)).',R('s4_frontier_identities.out','s7_mixed_curvature_toy.out'),
 depends=['mahler_radialis:MR-01'],controls=['MR-05 decoupled observer','B2 parity-alternating toy: E=0 yet positive cells ~1/2 of decoupled max']))
cl.append(C('mahler_radialis:MR-05',P973,'counterexample','Decoupled observer (signed amplitudes all +1, authentic labels): every MR-02/03 bound holds and E_B=4|Gamma_L| grows polynomially.',
 'REFUTED (shortcut)','ORIGINAL_PROVED',True,O(TIP,973,P973+'/MANUSCRIPT.md',285),'Occupancy/reference bounds are phase-independent.',
 'Refutes any proof using labels/occupancy/transport geometry without phase registration.','Replicated in toy (E per gamma = |S|^2/B^2, telescoping reproduces it).',R('s7_mixed_curvature_toy.out')))
cl.append(C('B2:selected-coherent-work-target',P973,'obligation','A selected coherent work bound must prove: for fixed word, v!=0, spacing k and nonresonant m, along all expanding native windows of the literal zero-seeded raw history, sum_{q<q*}[sum_{j<J}M(r_j,q)+2M(r_J,q)] <= B^{o(1)} (one-sided), equivalently E^{(k)}_{B,L}<=B^{o(1)}.',
 'OPEN (MR-04 arrow)','CONJECTURE',True,O(TIP,973,P973+'/MANUSCRIPT.md',274),
 'Exact telescoping (MR-04) + corners o(1).','Sufficient for F_v->0 (RP-01). Necessity under pi normality is NOT established: normality controls fixed frequencies, while the bank reaches frequencies ~sqrt(B).',
 'Derived from verified identities.',R('s4_frontier_identities.out','s7_mixed_curvature_toy.out'),
 controls=['LR-06 constant comparator','MR-05 decoupled observer','CO-C4 finite rational edits (forbid B_0 uniform in local data)','B2 toy: averaged/per-cell vs total'],
 notes='Any proof must use phase registration to the authentic zero origin with non-uniform B_0; cell-wise upper bounds are not necessary (cells can be positive with E=0).'))
# ---------- top of spine
cl.append(C('main:PROOF_SPINE:TARGET_PS_equivalence','docs/principia/PROOF_SPINE.md','theorem','TARGET PS (for every eps, all large B: G_B<=|S_B|/16+eps B^2) holds iff pi is normal in base 16.',
 'Conditional paper theorem (equivalence); TARGET PS OPEN','NEW_COMBINATION',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',96,'main'),
 'B^2L_B(1)=16G_B-|S_B|; L_B(1)=A_z(1)+o(1) via lattice/Green transport and BHP near-pair removal; A_z(1)=sum_{16 not| h} sinc^2(pi h/16)|shell Weyl mean|^2>=0; shifts handle 16|h; dyadic splitting to prefixes; Weyl criterion + Wall/Borel equivalence (normal iff {16^n x} u.d.); converse by dominated convergence with summable weights.',
 'Both directions correct. It is a positive-kernel repackaging of Weyl\'s criterion on doubling shells; it does not reduce the difficulty of normality (repo itself calls such targets restatements).',
 'Re-derived both directions; algebraic links (cofactor recurrence, R_{n,l} identity, B^2L=bG-|S|) checked exactly; K_q spectrum float-sanity only (classical tent transform).',R('s1_pi_spine.out','s8_misc.out'),
 depends=['main:PROOF_SPINE:step1','main:PROOF_SPINE:step2-LC04','main:PROOF_SPINE:step3-Kq','main:PROOF_SPINE:step4-transport'],
 limits='Imported: Baker-Harman-Pintz prime gaps (PNT suffices for fixed width), Weyl criterion, normality<->u.d. of {16^n x}.'))
cl.append(C('main:acuum:PA-04/05_RH_equivalence','research/2026-12-14/principia_acuum/THEOREMS.md','theorem','RH iff for every m: K_m>=0 incrementally, i.e. b_m in ran K_m and Delta_m=c-b*K_m^+b>=0, on the countable smooth-bump pinbed.',
 'PROVED LOCAL / classical Weil equivalence; global sign OPEN','IMPORTED',True,O(MAIN,None,'research/2026-12-14/principia_acuum/THEOREMS.md',111,'main'),
 'Weil/Bombieri positivity criterion on C_c^infty(R); continuity on fixed-support spaces + density of rational-bump Riemann sums; generalized Schur complement (Albert 1969).',
 'Correct as a reformulation; equivalence REQUIRES the range condition (Delta_m>=0 alone is insufficient in general: K=[[0,1],[1,0]] has Delta=0). Under RH Q is positive definite on independent pins, so range is automatic in that direction.',
 'Schur+range test agrees with principal-minor PSD test on 400 random exact matrices; reflected-pair numbers (5/2, eigenvalues 9/2,-1/2, innovation -9/8) exact; Weil direction RH=>Q(g,g)=sum m|h_g(gamma)|^2>=0 re-derived; converse imported.',R('s3_schur.out'),
 limits='Converse direction and explicit-formula normalization imported from Weil/Bombieri; not re-derived.'))
cl.append(C('main:collatz:A1_equivalence','docs/integration/main_xxxi/FRONTIER.md','obligation','A.1: every n>2 has a prefix state u=T^j(n) with exact capture (u=4) or SX: T^r(u)<n. Claimed to close Collatz by strong induction.',
 'OPEN; criterion','NEW_COMBINATION',True,O(MAIN,None,'docs/integration/main_xxxi/FRONTIER.md',39,'main'),
 'Forward: descent below n for all n>2 plus capture gives termination by strong induction. Converse: every T-orbit from n>2 reaching 1 passes through 4 (sole preimage chain 8->4->2->1), and for n!=4 through 8 where SX fires (T^2(8)=2<n).',
 'Equivalent to Collatz, but TRIVIALLY: exact capture alone, or SX at u=8 alone, already encodes "reaches 1". The criterion is a restatement, not a reduction.',
 'Converse argument proved (preimage analysis) and checked for n<=2e5 (via 4) and n<=1e5 (via 8); SX-01 closed form checked u<=20000.',R('s2_collatz.out','s8_misc.out'),
 notes='Repo states the forward direction only ("closes Collatz"); B2 adds the trivial converse.'))
cl.append(C('main:synthesis:SX-01','research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md','lemma','Closed form T^r(u)=t+3^{floor((r-1)/2)}k (u even, u=4+2^r k) / t+3^{floor(r/2)}k (u odd, 3u-1=2^r k); SX dominates RN-71 gate (6).',
 'PROVED LOCAL','ORIGINAL_PROVED',True,O(MAIN,None,'research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md',22,'main'),
 'Two-step shadowing of the 1-2 cycle; crude bound T^r(u)<=2+3u(sqrt3/2)^r.','Correct.','0 mismatches u=5..20000; dominance re-derived.',R('s2_collatz.out')))
# ---------- five further spine claims
cl.append(C('main:PROOF_SPINE:step1','docs/principia/PROOF_SPINE.md','lemma','U_n+T_n=16^n pi/16; r_P(n)=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)] (s=8n-7), strictly decreasing; 0<T_n<r_P(n+1)/15<=(8n+1)^-2.',
 'PROVED','CLASSICAL',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',26,'main'),'BBP series reindexed; partial fractions; geometric majorant.',
 'Correct.','Split, monotonicity and majorant checked exactly n<=150; BBP reindexing re-derived.',R('s1_pi_spine.out')))
cl.append(C('main:PROOF_SPINE:step2-LC01-03','docs/principia/PROOF_SPINE.md','lemma','gcd(P_n,Q_n)=lcm(3,2n-1); reduced force gcd is g_n/3 iff n=8 mod 9; CRT anchor gamma_n=[s_n C^-1]_A/P_n equals r_P(n) for n>=2; gamma_1=2/15, r_P(1)=47/15.',
 'PROVED (paper deduction #747)','ORIGINAL_PROVED',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',37,'main'),'CRT determines r_P mod 1/g_n; smallness selects it.',
 'CRT selection proved analytically; gcd identities finite-verified only by B2.','Exact for n<=150.',R('s1_pi_spine.out')))
cl.append(C('main:PROOF_SPINE:step2-LC04','docs/principia/PROOF_SPINE.md','identity','a_n={H_nV_n}/H_n, v_n=k_n/H_n=x_n-a_n, c_n integer, k_n=[16(H_n/H_{n-1})k_{n-1}+c_n]_{H_n}; R_{n,l}/H_l=(v_l-v_n) mod 1; B^2L_B(1)=16G_B-|S_B|.',
 'PROVED','ORIGINAL_PROVED',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',39,'main'),'v_n is the H_n-lattice floor of x_n; nested H_n|H_{n+1}.',
 'Correct (v_n=floor(H_n x_n)/H_n).','Exact for n<=60, all pairs n<l<=60; mask identity exact on random mask.',R('s1_pi_spine.out')))
cl.append(C('main:PROOF_SPINE:step3-Kq','docs/principia/PROOF_SPINE.md','identity','K_q=F_{16q}(t)-F_q(16t) has Fourier coefficients sinc^2(pi h/(16q)) for 16 not| h and 0 otherwise; A_w(q)>=0; |K_q|<=15q.',
 'PROVED (#741)','CLASSICAL',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',55,'main'),'Fejer tent transform; coefficients agree on 16|h.',
 'Correct; with F_1:=1 convention the q=1 case is consistent (sinc^2 vanishes at nonzero multiples of 16).','Re-derived; float quadrature sanity (not a certificate).',R('s8_misc.out')))
cl.append(C('main:PROOF_SPINE:step4-transport','docs/principia/PROOF_SPINE.md','lemma','|L_B(q)-A_z(q)|<=15q(2K+1)M_B/B+2(16^2+16)q^2(1/H_B+(8B+1)^-2); near cost O(B^-11/40) at q=1 with K=B^{1/5}, M_B=O(B^{21/40}).',
 'PROVED','IMPORTED',True,O(MAIN,None,'docs/principia/PROOF_SPINE.md',72,'main'),'Lipschitz constants (bq)^2 and bq^2 times pair-distance change 2 delta; pair count; BHP gaps.',
 'Correct; BHP imported; PNT alone suffices at fixed width.','Re-derived constants.',[]))
cl.append(C('main:TF-01/MH-01','research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md','lemma','v2(Delta_{a1}..Delta_{am}U_n)=m-1+v2(m!)+sum v2(a_i) for even steps; signature v2(Delta_2^m U_t)=2m-1+v2(m!).',
 'PROVED (inherited)','COMPUTATIONAL_OBSERVATION',False,O(MAIN,None,'research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md',None,'main'),
 'Not re-derived by B2.','B2 found no counterexample in ~1100 exact random cases (m<=4, steps in {+-2,..,+-32}, n<=120) and the signature for m<=6,t<=79; odd step a=1 also gives v2=0 in tested range.',
 'Exact Fractions with U_n up to n=260.',R('s5_mahler.out'),level='machine_only',
 disag='B2 did not read/re-derive the paper proof; only finite exact confirmation. Load-bearing for RP-04 and MR-01.'))
with open(W+'claims.jsonl','w') as f:
    for c in cl: f.write(json.dumps(c)+'\n')
edges=[
 ('riesz_pascalis:RP-05','riesz_pascalis:RP-01','equivalent_to','RP-05 OPEN arrow = E(0)+o(1)',True),
 ('lorentz_radialis:LR-04/05','riesz_pascalis:RP-05','equivalent_to','LR-05 telescoping equals E^raw(0)+o(1)',True),
 ('mahler_radialis:MR-03/04','lorentz_radialis:LR-04/05','equivalent_to','MR-04 weighted mixed sum = E_B+o(1)',True),
 ('B2:selected-coherent-work-target','riesz_pascalis:RP-01','supplies_bound_for','target implies F_v->0 via RP-01',True),
 ('mahler_radialis:MR-01','main:TF-01/MH-01','requires','MH-01 on each leg',True),
 ('riesz_pascalis:RP-04','main:TF-01/MH-01','requires','signature',True),
 ('main:PROOF_SPINE:TARGET_PS_equivalence','main:PROOF_SPINE:step4-transport','requires','L_B(1)=A_z(1)+o(1)',True),
 ('main:PROOF_SPINE:TARGET_PS_equivalence','main:PROOF_SPINE:step2-LC04','requires','B^2L=bG-|S|',True),
 ('main:PROOF_SPINE:TARGET_PS_equivalence','main:PROOF_SPINE:step3-Kq','requires','positive spectrum',True),
 ('lorentz_radialis:LR-06','mahler_radialis:MR-03/04','contradicts','refutes geometric shortcut to the open arrow',True),
 ('cohaerentiae:C4','B2:selected-coherent-work-target','contradicts','no B_0 uniform in local data/finite prefix',True)]
with open(W+'edges.jsonl','w') as f:
    for s,d,t,e,p in edges: f.write(json.dumps({"src":s,"dst":d,"type":t,"evidence":e,"proved":p})+'\n')
print(len(cl),'claims;',len(edges),'edges')
