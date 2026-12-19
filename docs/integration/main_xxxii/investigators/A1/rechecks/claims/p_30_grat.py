SLUG='grammatica944/principia_grammatica'; PACKET='research/2026-12-17/principia_grammatica'
COMMIT='677b123a'; BRANCH='PR#944'; PR=944
PATH=PACKET+'/MANUSCRIPT.md'; DOM='finite grounded decoders, DFT sparsity, Gram spectra, observer elimination'
TESTS=['probe.py --check (not executed by A1)']; RECEIPTS=[PACKET+'/receipt.json']
DEST='docs/CLAIM_SUPPLEMENT_* as SUPPORTING_LEMMA; GRAT prefix free on main (A1 scan); cites main CP-03, UC-01'
RR='/home/claude/scratch/A1/rechecks/grat.py'
C=lambda **k:k
CL=[
C(lid='GRAT-01',kind='theorem',line=27,st='A zero-error decoder exists iff each realized (code,contact) fiber has nonempty common acceptance.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Trivial finite choice; standard zero-error decoding.'),
C(lid='GRAT-02',kind='theorem',line=37,st='Singleton targets: minimal memory alphabet = chromatic number of confusability graph; set-valued targets need hypergraph (pairwise acceptance insufficient).',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Witsenhausen (1976) zero-error side-information / Koerner graph entropy setting; packet itself says Witsenhausen-type specialization.'),
C(lid='GRAT-03',kind='construction',line=44,st='m=u+v mod q is an optimal q-state contact-assisted code for (Z/q)^2 with alternating contacts; q^2 needed without contacts.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Standard network-coding/XOR side-information example.'),
C(lid='GRAT-04',kind='theorem',line=54,st='Bijective recoding preserves label entropy; Fourier transform cannot compress arbitrary sources.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Elementary.'),
C(lid='GRAT-05',kind='theorem',line=58,st='Donoho-Stark sf>=N with subgroup sharpness; prime chirp has full support both sides (|Gauss sum|^2=p).',rs='PROVED LOCAL (classical)',as_='CLASSICAL',agree=True),
C(lid='GRAT-06',kind='construction',line=82,st='x=1+e_0 (N>=3) has s=f=N but is two atoms of the union dictionary; one atom impossible.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Standard union-of-bases sparse-representation example (Donoho-Huo/Elad-Bruckstein).'),
C(lid='GRAT-14',kind='construction',line=92,st='Over F17 with zeta=3 (order 16), family c1+a e_i (3584 members) is dense in both bases (80-bit raw) but has an exact optimal 12-bit code.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RR+': ord_17(3)=16, 3^8=-1, all 3584*16 spectral and chronological coefficients nonzero, ceil(log2 3584)=12.',note='Correct but elementary counting.'),
C(lid='GRAT-10',kind='theorem',line=106,st='Gram kernel G=A*A determines feature vectors up to isometry; Eckart-Young optimal rank-k Frobenius error = spectral tail.',rs='PROVED LOCAL (finite SVD)',as_='CLASSICAL',agree=True),
C(lid='GRAT-07',kind='theorem',line=140,st='Linear scalarization of a finite verified cost family selects only supported Pareto points; (1,5),(4,4),(5,1) has unsupported (4,4).',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Textbook multi-objective optimization.'),
C(lid='GRAT-08',kind='identity',line=144,st='Q(t)=(ab-c^2)/D+D(t-t*)^2, t*=(a-c)/D; interior optimum iff c<min(a,b); ellipse semiaxes from eigenvalues.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Bates-Granger optimal forecast combination / inverse-variance weighting.',rck=True,rn=RR+': identity exact on ~200 random rational (a,b,c,t).'),
C(lid='GRAT-09',kind='theorem',line=170,st='Joint expectation range of two Hermitian qubit reports is the filled ellipse y^T(MM^T)^{-1}y<=1 (rank 2); not an elliptic curve.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Known joint numerical range of two qubit observables.'),
C(lid='GRAT-11',kind='counterexample',line=186,st='Collatz shortcut histories 4->2->1->2 and 5->8->4->2 share endpoint and DFT magnitude/Gram spectrum (parity words 001,100) but differ; ordered parity word + endpoint inverts uniquely.',dom='Collatz shortcut T',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RR+': both trajectories replayed exactly.'),
C(lid='GRAT-12',kind='identity',line=198,st='Exact hidden-sector elimination p_{t+1}=Ap_t+BD^t q_0+sum BD^{t-1-j}Cp_j; reduced deterministic update iff B=0; swap example returns memory.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Mori-Zwanzig / Schur-complement memory kernel in discrete time.',rck=True,rn=RR+': exact on 30 random integer 4x4 U, t<=4.'),
C(lid='GRAT-13',kind='theorem',line=216,st='min_{rank B<=k}||L(A-B)||_F^2=sum_{j>k}sigma_j(LA)^2; raw spectral power can miss demanded feature (diag(10,1), L=(0,1)).',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Reduced-rank regression / generalized low-rank approximation (Friedland-Torokhti).'),
C(lid='GRAT-R1',kind='counterexample',line=255,st='Universal Fourier compression, pairwise-acceptance sufficiency, linear-weight Pareto selection, forced ellipse/elliptic curve: all REFUTED by listed finite countermodels.',rs='REFUTED',as_='REFUTED',agree=True),
C(lid='GRAT-O1',kind='obligation',line=258,st='Source-derived compression optimum/transformation group and intrinsic computation spectrum OPEN; Turing-Shannon mass-shell analogue unproved.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('grammatica944/principia_grammatica:GRAT-11','main:docs/CUCC.md:marked-carrier','requires','marked Collatz carrier docs/CUCC.md (main 58fc90ef)',True),
('grammatica944/principia_grammatica:GRAT-10','frob934/hodge_paritatis:HP-01','suggests_connection','Gram-isometry ambiguity parallels Weil Toeplitz Gram readouts; no proof',False),
('grammatica944/principia_grammatica:GRAT-08','grammatica944/principia_grammatica:GRAT-09','suggests_connection','two different ellipses with distinct hypotheses (variance ledger vs qubit expectation range)',True),
]
