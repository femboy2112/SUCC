PACKET='principia_rigiditatis_mangoldtianae'; PR=966
DEST='docs/CLAIM_SUPPLEMENT_PI_* (Galois-projected work); Pascal identity cite as classical'
R='/home/claude/scratch/A3/chk966.py'
CLAIMS=[
dict(local_id='MANG-1',kind='identity',line=13,statement='L_n=lcm(1..n)=n*lcm_j C(n-1,j); H_N=lcm(3,odd(L_{2N-1})); log(H_N/H_{N-1})=Lambda(2N-1) for N>=3; raw conductor K_N=odd(L_{8N-3}) contains denominators of U_N; L_n>=2^{n-1}.',
 repo_status='disclosed',audited='CLASSICAL',agrees=False,disagree='lcm(1..n)=n*lcm of binomials of row n-1 is classical (Kummer; OEIS A003418/A059794 cited by the repo itself; Farhi 2009). Mangoldt log-derivative of lcm is classical (Chebyshev psi).',
 rechecked=True,recheck=R+': identity for n<200.',notes='Section is labeled "Pascal conductor"; no local ID in manuscript — local_id MANG-1 assigned by auditor.'),
dict(local_id='MANG-2',kind='theorem',line=68,statement='Carry recursion c_N={16(H_N/H_{N-1})c_{N-1}+H_N r_N}; envelope 0<=a_N<1/H_N<=(2N-1)2^{-(2N-2)}; analytic comparison phase hat z_N has d(hat z_N,x_N)<1/(16H_{N+1}).',
 repo_status='disclosed',audited='ORIGINAL_PROVED',notes='Uses future BBP tail (not observer-accessible); actual z_N error remains O(N^-2) (repo says so). local_id assigned by auditor.',deps=['principia_rigiditatis_mangoldtianae:MANG-1','principia_rigiditatis_operis_relativi:R1']),
dict(local_id='MANG-3',kind='theorem',line=116,statement='Principal subgroup average T_E over a=1+3t mod 3^E: T_E e^{2pi i v U_N}=1_{3^{d_N-1}|v} e^{2pi i vU_N}; relative version with D_NM=v3(den(U_M-U_N)).',
 repo_status='disclosed',audited='ORIGINAL_PROVED',notes='Character orthogonality on a cyclic group; elementary. local_id assigned by auditor.',deps=['principia_rigiditatis_acquisitionis:AR-01']),
dict(local_id='M0',kind='corollary',line=175,statement='If h_N>=6 then d_{C(N)}<d_N; hence on deep native cohorts with fixed h0>=6 the common-group trace of the relative phasor vanishes once d_N>1+v3(v).',
 repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': d_{C(N)}<d_N on all 26 N<821 with h>=6.',deps=['principia_rigiditatis_mangoldtianae:MANG-3','principia_rigiditatis_acquisitionis:AR-01']),
dict(local_id='MANG-4',kind='identity',line=192,statement='T_E P(U)=1+sum_{j in D}(1/2-2d_T(m_j j U,0))/m_j^2, q=3^{max(0,d-1)}, m_j=q/gcd(q,j).',
 repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': closed form equals direct average of P(U+t/q) for N<60 exactly.',deps=['principia_rigiditatis_mangoldtianae:MANG-3','principia_rigiditatis_operis_relativi:R4']),
dict(local_id='M1',kind='theorem',line=211,statement='|T_E P(U_N)-1|<=(1/2)sum m_j^{-2}<=11/3^{2(d_N-1)}<=891/N^2 for every positive N.',
 repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck=R+': holds for all N<821, max N^2|T_EP-1|=365.',deps=['principia_rigiditatis_mangoldtianae:MANG-4']),
dict(local_id='M2',kind='theorem',line=250,statement='|T_E W_raw|<=891 w sum_i(N_i^{-2}+M_i^{-2}); fixed-word cohort total traced work O_word(1/L); variable list <=3564*4^{ell-1}sum(2/(k m)+1/(l m)), <=16038*4^{ell-1} injective.',
 repo_status='disclosed',audited='ORIGINAL_PROVED',notes='Cancellation of the GALOIS-AVERAGED (traced) work only — not literal selected work; repo explicit.',deps=['principia_rigiditatis_mangoldtianae:M1','principia_rigiditatis_operis_relativi:R2']),
dict(local_id='MANG-6',kind='no_go',line=288,statement='Relative angle obeys driven expanding system delta_{j+1}=B delta_j+(B-A)theta_j; f(1)=T_E f+(I-T_E)f(1): residual at identity is the missing arrow; controls U=1/3^d (traced P->1, selected P->4) refute inference from conductor selection alone.',
 repo_status='Refuted (inference rules); Dark',audited='ORIGINAL_PROVED',deps=['principia_rigiditatis_mangoldtianae:M2']),
dict(local_id='MANG-CONJ',kind='conjecture',line=367,statement='(I-T_E)f(1)=o(B) for native cohorts (control of identity-evaluation residual).',repo_status='Dark/conjectured',audited='CONJECTURE',deps=['principia_rigiditatis_mangoldtianae:MANG-6']),
]
