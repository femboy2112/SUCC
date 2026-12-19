PACKET='principia_rigiditatis_originis'; PR=969
DEST='docs/CLAIM_SUPPLEMENT_PI_* (origin passport; metric exclusion)'
CLAIMS=[
dict(local_id='O1',kind='identity',line=47,statement='V*Pi_co V=P, <Vpsi|Pi_co|Vpsi>=|F_v|^2; W_B/(wB)=2<omega|A|omega>; bare port ||V*Pi_b V||=O((log B)^{-1/2}) so ||P-V*Pi_bV||>=1-o(1); |F_v|^2=L^{-2}sum_q c_q^2+L^{-2}sum_{q!=r}c_qc_r e(v(q-r)) (diagonal = AF bright port, off-diagonal = missing coherence).',
 repo_status='disclosed',audited='ORIGINAL_PROVED',notes='Unitary covariance is trivial; the decomposition correctly isolates the off-diagonal coherence as the missing term.',deps=['principia_rigiditatis_antifocalis:AF-4','principia_rigiditatis_antifocalis:A2']),
dict(local_id='O2',kind='lemma',line=137,statement='16^{1-j}U_j<=pi<=16^{1-j}(U_j+r_{j+1}/15); width<=16^{1-j}/(64j^2); exact finite radix-16 digit decoder of pi from the literal chronology (terminates since pi irrational).',
 repo_status='disclosed',audited='CLASSICAL',agrees=False,disagree='This is the standard BBP partial-sum enclosure of pi with positive decreasing terms; correct, classical.',deps=['principia_rigiditatis_operis_relativi:R1']),
dict(local_id='O3',kind='theorem',line=170,statement='|D_B-D_{B,m}|<=E_{B,m}=(46/B)sum|c_n|(16^{-m}+1/(40n^2)); |D_B|<=(27/7)TV(mu_M^m,mu_N^m)+E_{B,m}; Fourier analog error 7|v|(16^{-m}+1/(40 min n^2)).',
 quantifiers='pointwise for every driver xi',repo_status='disclosed',audited='ORIGINAL_PROVED',rechecked=True,recheck='by hand: centering at 29/14, half-range 27/14, sum c_n f = mean_M f - mean_N f gives (27/7)TV.',
 notes='Reduces literal selected work to signed radix-16 block-frequency discrepancy of pi along two decimated progressions — i.e., a normality-type statement for pi.',deps=['principia_rigiditatis_operis_relativi:R1','principia_rigiditatis_acquisitionis:AR-05']),
dict(local_id='O4',kind='theorem',line=202,statement='If E_{B,m}<=eps/2, drivers with |D_B|>=eps are covered by <=2*16^{J-p}exp(-eps^2B/(256m)) extension cylinders of any prefix of length p (4 for |F_v|).',
 quantifiers='Lebesgue measure on drivers (counterfactual passports)',repo_status='disclosed',audited='CLASSICAL',agrees=False,
 disagree='Hoeffding/sub-Gaussian concentration for independent uniform digit blocks (with m-coloring + Holder); correct (constants rechecked) but a standard metric large-deviation bound; says nothing about pi.',rechecked=True,recheck='by hand: cosh(4t)<=e^{8t^2}; Holder; optimal t=eta/(32m) gives exp(-eta^2B/(64m)), eta=eps/2.',deps=['principia_rigiditatis_originis:O3']),
dict(local_id='O5',kind='corollary',line=246,statement='Along window schedules with J<=C_h B and summable exp(-delta B), limsup exceptional set has Hausdorff dimension <=max(0,1-eps^2/(256 m C_h log16)).',
 hypotheses=['specified window schedule'],repo_status='disclosed, conditional on schedule',audited='CLASSICAL',agrees=False,disagree='Standard Borel-Cantelli/Hausdorff covering argument (Besicovitch-Eggleston type); correct, metric only.',deps=['principia_rigiditatis_originis:O4']),
dict(local_id='OR-CONJ',kind='conjecture',line=280,statement='The unique O2 passport (pi) escapes the O4 exceptional cylinders for every eps>0 and sufficiently large genuine windows.',repo_status='Open / conjectured',audited='CONJECTURE',
 notes='Equivalent in difficulty to a (restricted, two-progression, signed) block-normality statement for pi in base 16; implied by base-16 normality of pi (via R5/O3), plausibly strictly weaker.',deps=['principia_rigiditatis_originis:O4','principia_rigiditatis_antifocalis:AF-6']),
]
