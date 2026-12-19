SLUG='stack945/tenacitatis'; PACKET='research/2026-12-17/principia_tenacitatis'
COMMIT='c27505d9'; BRANCH='PR#945 (stack)'; PR=945
PATH=PACKET+'/MANUSCRIPT.md'; DOM='uniform-reference word banks in radix b; native BBP terminal winding word'
TESTS=['probe.py (not executed by A1)']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_*; COLLISION: TD-01..TD-08 (TD-07B/C) already used on main by research/2026-12-12/principia_transductionis_bbp (also BBP domain; main TD-07=source-selection firewall) -- must be renamed before merge'
RR='/home/claude/scratch/A1/rechecks/td.py'
CL=[
dict(lid='TD-01',kind='identity',line=33,st='Uniform-reference ANOVA of (k+1)-word density: f=f0+s+t+i with commuting endpoint averages; M=(H+L)/sqrt2, D=(H-L)/sqrt2 satisfy ||M||^2-||D||^2=2||i||^2.',rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Two-factor ANOVA / Hoeffding decomposition; correct but textbook.'),
dict(lid='TD-02',kind='identity',line=86,st='For cyclic window laws: ||I_k||^2=E_{k+1}-2E_k+E_{k-1}; E_j nonneg, nondecreasing, convex; E_m=mE_1+sum_{k<m}(m-k)||I_k||^2; interval-contrast vector reconstruction; periodic 0..15 word has E_1=0,E_2=15,D=0 (uniform marginals + matched innovations do not imply Haar).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn=RR+': TD-CVX and TD-AMP exact on 40 random cyclic words (b=2,3, k<=4, m<=5); Gollum example E1=0,E2=15,I1=15 confirmed.',note='Essentially the block-entropy-style (Renyi-2 / collision) convexity of stationary measures; close to known results on block collision entropies.'),
dict(lid='TD-03',kind='definition',line=143,st='Declared aperture-history action S_m(w)=sum w_r E_r; exact orthogonal expansion TD-ACTION; with w_r=log b, triangular weights (m-k)(m-k+1)/2 on ||I_k||^2 (TD-TRI).',rs='PROVED LOCAL (calibrated)',as_='ORIGINAL_PROVED',note='Arithmetic of summing TD-AMP; the action itself is a definition, not an identification with CM or AS.'),
dict(lid='TD-04',kind='lemma',line=186,st='Native BBP integer winding word w_B (digits of floor C_N mod 16^B) transports the selected shell Green feature with error eta_B=O(1/B) given AS-08 A_B=O(1/B).',dom='BBP pi',rs='PROVED LOCAL',as_='CONDITIONAL',hyp='AS-08 (A_B=O(B^-1)) and TR-01 as proved in stack packets #940/#941',dep=['stack941/actionis_stressus:AS-08','stack940/rigiditatis_transversae:TR-01','stack940/rigiditatis_transversae:TR-04'],agree=False,dis='Packet says PROVED LOCAL; it is a theorem relative to AS-08/TR-01 which A1 did not independently re-prove in full.'),
dict(lid='TD-05',kind='theorem',line=243,st='TD-GREEN E_k>=2pi^2(sqrt J - sqrt(2 b^-k))_+^2 and TD-COERCE: S_m(w_B)/log b >= (pi^2/k)[m(m+1)-k(k-1)](||barPsi_B(v)||-eta_B-sqrt(2b^-k))_+^2; TARGET TD: pi base-16 normal iff exists m(B)->inf, m(B)<=0.5 log_16 B, S_{m(B)}(w_B)/m(B)^2->0.',
 dom='BBP pi',rs='PROVED LOCAL (conditional instrument) / OPEN upper bound',as_='CONDITIONAL',hyp='TD-04 (hence AS-08, TR-01, TR-04)',rck=True,rn='Algebra checked by hand: Fourier form of B2 gives ||Psi(nu)||^2<=||f-1||^2/(2pi^2); convexity E_r>=rE_k/k; sum_{r=k}^m r=[m(m+1)-k(k-1)]/2.',note='TARGET TD is another equivalent reformulation of base-16 normality (joins TR-04, AS-08, WBT-04, RS-03, IT-06T).',dep=['stack945/tenacitatis:TD-02','stack945/tenacitatis:TD-04']),
dict(lid='TD-06',kind='lemma',line=318,st='TD-CONTACT: hard-cell interaction change bounded by sqrt(2K)[R_{k,eps}+A/(eps^2 B(b-1)^2(2B+1)^2)]; contact-free mismatch bound refuted by terminal-edit control.',rs='PROVED LOCAL / shortcut REFUTED',as_='ORIGINAL_PROVED',dep=['stack941/actionis_stressus:AS-03']),
dict(lid='TD-07',kind='obligation',line=370,st='Independent o(m^2) upper bound on S_m of the actual null-selected endpoint word (or on fixed I_k, E_1) OPEN.',dom='BBP pi normality',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('stack945/tenacitatis:TD-05','stack940/rigiditatis_transversae:TR-04','equivalent_to','TARGET TD equivalent to base-16 normality via TR-04',True),
('stack945/tenacitatis:TD-03','frob934tail/metricae_causalis:CM-01','suggests_connection','CM-shaped exposure instrument; explicitly not identified with CM A=TD; CM pinned at 40399ba0 (side tail, absent from stack)',True),
('stack945/tenacitatis:TD-07','grammatica944/principia_grammatica:GRAT-10','requires','GRAT-10/12 anchored-feature caveat, pinned at 677b123a (unmerged #944)',False),
('stack945/tenacitatis:TD-02','stack943/rigiditatis_reciprocae:RS-03X','suggests_connection','periodic lock control mirrors RS common-mode lock',True),
]
