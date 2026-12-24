SLUG='frob934tail/triadis_adjoint'; PACKET='research/2026-12-17/principia_triadis_adjoint'
COMMIT='320a0b24'; BRANCH='PR#934 side tail only (320a0b24..40399ba0), absent from #935-#973'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='completed amplitude M(z)=xi(1/2+z)/xi(1/2) as matrix coefficient on L^2(Phi dx); integer combs and theta reciprocity'
TESTS=['tests/test_three_frame_adjoint_rigidity.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; TF collides with main interferentia_talisman TF-* (and main bare prefix TF registered); title PRINCIPIA TRIADIS ADIUNCTAE duplicates #935 triadis_adjunctae title'
CL=[
dict(lid='TF-01',kind='theorem',line=19,st='On H=L^2(Phi dx/xi(1/2)), M(z)=<Omega|e^{zX}|Omega>; involutions R,C,J=RC satisfy RA_zR=A_-z, CA_zC=A_z*, JA_zJ=(A_z*)^-1; fixed locus of J is Re z=0 where A_z is unitary; |M(it)|<1 for t!=0.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',note='Elementary consequences of the classical positive kernel (AR-05).',dep=['frob934/rigiditatis_adjunctae:AR-05']),
dict(lid='TF-02',kind='theorem',line=66,st='Gram lens: for the four exponential states, PSD Gram is equivalent to |M(s+it)+1|<=M(s)+M(it) and |M(s+it)-1|<=M(s)-M(it) (strict for st!=0); hence an off-axis zero requires |xi(1/2+it)|<xi(1/2+s)-xi(1/2); <v_z|v_Jz>=1/M(s); even positive carrier delta_-1+(5/2)delta_0+delta_1 (zero at log2+i pi) obeys all constraints, so frame Gram positivity does not force RH.',
 rs='PROVED LOCAL; "Gram positivity => RH" REFUTED',as_='ORIGINAL_PROVED',rck=True,rn='parity block reduction of the 4x4 Gram and cosh(log2+i pi)=-5/4 checked by hand.',note='Necessary condition (3) is valid but weak (no quantitative zero-free region beyond a trivial neighborhood).'),
dict(lid='TF-02X',kind='counterexample',line=142,st='Positive even smooth kernel (Gaussian-smoothed delta_-1+(5/2)delta_0+delta_1) with off-axis zero at log2+i pi satisfies all three-frame/unitary constraints.',rs='REFUTED (frame positivity => RH)',as_='REFUTED',rck=True,rn='2cosh(z)+5/2=0 at z=log2+i pi.'),
dict(lid='TF-03',kind='theorem',line=155,st='For even polynomially bounded integer comb mu_a (a_0=1): theta_a(u)=u^{-1/2}theta_a(1/u) for all u>0 iff a_n=1 for all n; conditional converse: a Dirichlet series with zeta-type completion, poles 0,1 residues -+1, functional equation and vertical decay has a_n=1.',
 hyp=['integer support','evenness','polynomial growth','exact reciprocity'],rs='PROVED LOCAL (restricted classical converse-type)',as_='REDISCOVERY',agree=True,note='Second clause is essentially Hamburger\'s theorem (1921); first clause follows from Hermite density + periodicity of Fourier transform of an integer comb. Packet disclaims general priority but does not name Hamburger.'),
dict(lid='TF-04',kind='lemma',line=212,st='Modular closure defect E_a(u)=2 sum delta_n K_u(n) with K_u(n)>0 for 0<u<1; one-sided defect at n gives E_a(n^-2)>=delta_n e^{-pi}; detects fake 6-loop, deletion of 5, and 1-5^-s-7^-s non-Euler denominator (delta_35=1).',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='log-ratio 2 pi n^2 sinh v - v/2 >0 and e^{pi(n^4-1)}>=2n checked by hand.'),
dict(lid='TF-05',kind='identity',line=257,st='Closed observer balance: p\'=<psi,P\'psi>+i<psi,[P,X]psi>, q=1-p; second-order leakage q(t)=t^2||Q(X-K)psi_0||^2 for co-moving projections; A*A+L*L=I; 1-|M(it)|^2=||Q e^{itX}Omega||^2; two-channel discrete wavefront conserves norm while compressed recursion leaks.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Standard projection/unitary calculus (Naimark-type contraction identity); no new mathematics.'),
dict(lid='TF-06',kind='theorem',line=363,st='Integer-labelled lift sum_n L^2(Phi_n dx) with largest-prime-factor projections P_N: int Phi_n e^{|x|/2}=4A e^{-A} (A=pi n^2) and |M(z)-M_N(z)|<=4pi(N+1)^2 e^{-pi(N+1)^2}/[xi(1/2)(1-4e^{-pi(2N+3)})] uniformly on |Re z|<=1/2.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='integral (9) rederived by substitution y=A e^{2|x|} and antiderivative -4y^{3/2}e^{-y}.',note='Absolute tail; does not control zeros (packet says so).'),
dict(lid='TF-07',kind='obligation',line=438,st='Transport AR-03 prime-delay autocorrelation through TF-06 channel lift keeping cross terms and Gamma/pole boundary; cofinal Weil sign OPEN.',rs='UNVERIFIED/OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934tail/triadis_adjoint:TF-01','frob934/rigiditatis_adjunctae:AR-05','requires','AR-05 positive theta kernel',True),
('frob934tail/triadis_adjoint:TF-04','frob934/rigiditatis_adjunctae:AR-04','generalizes','global theta-closure detection of AR-04 local fake loops',True),
('frob934tail/triadis_adjoint:TF-02X','frob934/rigiditatis_adjunctae:AR-05','equivalent_to','same counterfeit family as AR-05 hostile control (delta_-a+c delta_0+delta_a)',True),
]
