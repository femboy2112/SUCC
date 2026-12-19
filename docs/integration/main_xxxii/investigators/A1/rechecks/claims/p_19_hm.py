SLUG='frob934tail/memoriae_causalis'; PACKET='research/2026-12-17/principia_memoriae_causalis'
COMMIT='236be49f'; BRANCH='PR#934 side tail only, absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='additive oriented histories on nested cyclic comparison banks Z/K_j; Gibbs path ensembles over seam defects'
TESTS=['tests/test_historical_hodge_rigidity.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; HM collides with main bare prefix HM (registered) and is reused by metricae_causalis on this tail'
CL=[
dict(lid='HM-01',kind='theorem',line=39,st='Additive oriented history channel: X_n=J X_{n-1}+c_n, Y_n=X_n/K_n=rho_n J Y_{n-1}+v_n; on the authentic bank the scalar kernel in tau=log L is e^{-t} (K_j/K_n=exp(-(psi(D_n)-psi(D_j)))); native ramp births are orthogonal with total (1-L_n^-2)/12.',rs='PROVED LOCAL / conditional additive history model',as_='ORIGINAL_PROVED',dep=['frob934tail/campi_virtualis:CVF-03','frob934tail/periodi_causalis:PC-05b']),
dict(lid='HM-02',kind='identity',line=103,st='Full output journal is invertible (v_n=Y_n-rho_n J Y_{n-1}); two-time Gram W_ij=K_iK_j sum_{n>=max(i,j)}K_n^-2; raw action weights N-max(i,j)+1; canceling impulses leave only transient stress.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED'),
dict(lid='HM-03',kind='lemma',line=134,st='(4/9)sum||v_j||^2<=H_N<=4 sum||v_j||^2 when ||S_rho||<=1/2; (1/4)sum||c_j||^2<=B_N<=N^2 sum||c_j||^2; constants worst-case sharp.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='Neumann-series constants rederived.'),
dict(lid='HM-04',kind='no_go',line=160,st='Seam defect innovations have ||v_j||^2=d(q-d)/K_j^2, ||c_j||^2=d(q-d); normalized historical action H_N<=1/3 so P(all-lock|endpoint)<=e^{beta/3}/prod q_j: entropy dominance refuted even charging all normalized outputs.',rs='PROVED LOCAL; dominance REFUTED',as_='REFUTED',agree=True,rck=True,rn='ramp-difference variance d(q-d)/q^2 rederived.',dep=['frob934tail/automatorum_causalium:HA-04']),
dict(lid='HM-05',kind='counterexample',line=200,st='Raw-gauge neutral two-step loops at q=2 across an odd birth return source and seam to zero with B=1; infinitely many disjoint pairs give P(all-lock|endpoint)<=(1+e^-beta)^{-r_N}->0.',rs='REFUTED unconditional concentration for raw action at fixed q',as_='REFUTED',agree=True),
dict(lid='HM-06',kind='theorem',line=225,st='Raw historical action bridge: R(q)<=C_a e^{-a(q-1)}, a=beta/4, C_a=2/(1-e^-a); P(all-lock)>=e^{-S}, P(defect in I)<=e^S sum_I R(q_i); summable schedules give a.s. finitely many defects.',rs='PROVED CONDITIONAL',as_='ORIGINAL_PROVED'),
dict(lid='HM-07',kind='theorem',line=268,st='Retrospective native bank K=L_N: q_{N-k}>=2^k gives uniform S<=S_*(a), fixed-prefix locking with probability ->1, bounded expected defect count; binary-birth countermodel P(all-lock)<=1/(1+e^{-2beta}) along late b_N=2 refutes cofinal convergence to 1.',rs='PROVED CONDITIONAL',as_='ORIGINAL_PROVED'),
dict(lid='HM-07b',kind='theorem',line=334,st='Uniform mean stress, exponential tails and bounded history entropy: E B_N<=(2/beta)S_*(beta/8), H(P_beta)<=S_*(beta/4)+2S_*(beta/8); bulk stress E B_{N-r} decays like sum_{k>=r} e^{-(beta/8)(2^k-1)}.',rs='PROVED CONDITIONAL',as_='ORIGINAL_PROVED',note='Model-dependent (raw gauge + charging cumulative readouts).'),
dict(lid='HM-08',kind='obligation',line=380,st='Identify actual phase-resolving precision, lawful marked alternatives, and objective history metric; signed Weil/BBP transfer OPEN.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/memoriae_causalis:HM-04','frob934tail/automatorum_causalium:HA-04','generalizes','entropy obstruction persists under full-history action',True),
('frob934tail/memoriae_causalis:HM-07','frob934tail/automatorum_causalium:HA-05','specializes','native retrospective bank automatically satisfies summability (q_{N-k}>=2^k)',True),
]
