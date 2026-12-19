SLUG='frob934/rigiditatis_adjunctae'; PACKET='research/2026-12-17/principia_rigiditatis_adjunctae'
COMMIT='3e93efce'; BRANCH='PR#934 and PR#935 stack (identical file; fork point of #934 side tail)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='single-prime scattering loops B_p(w)=(w-r_p)/(1-r_p w); completed zeta / Guinand-Weil form'
TESTS=['tests/test_native_adjoint_rigidity.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* ; AR prefix collides with main (ravel-prime-ladder, arctan_reciprocity, principia_interferentiae AR-*) AND is reused on this branch by triadis_adjoint (AR-09..) and on #935 by triadis_adjunctae/texturae/transportus -> FQ tag mandatory'
CL=[
dict(lid='AR-01',kind='theorem',line=21,st='Prime loop colligation [[-r,t],[t,r]] with delay w_p=p^{-z} gives B_p(w)=(w-r_p)/(1-r_p w): lossless iff Re s=1/2, contractive for Re s>1/2, expansive for Re s<1/2; B_p(1/conj w)=1/conj B_p(w); the unique nonconstant degree-<=1 lossless transfer with pole 1/r and H(1)=1 is B_r; de-wound S_p=zeta_p(s)/zeta_p(1-s); Cayley (1+B)/(1-B)=(1-r)/(1+r) coth(a z/2).',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Single-pole Blaschke/Schur colligation and its uniqueness are classical (packet itself says "classical scalar Blaschke/Schur realization"); label PROVED LOCAL overstates originality, content correct.',rck=True,rn='Cayley identity and modulus identity (1) rederived by hand.'),
dict(lid='AR-02',kind='identity',line=133,st='-d/dt arg B_p(e^{-ita}) = a_p(1-r_p^2)/|1-r_p e^{-ita}|^2 = a_p[1+2 sum r_p^k cos(k a_p t)] (Poisson/Chebyshev resolvent); one-prime kernel K_p bounds (1-r)/(1+r)<=K_p<=(1+r)/(1-r); de-wound sum over a finite bank pairs to the von Mangoldt distribution.',
 rs='PROVED LOCAL',as_='CLASSICAL',agree=False,dis='Poisson kernel / log-derivative of Euler factor; classical identity.',note='Same object as FS-01 Omega_p Poisson multiplier.'),
dict(lid='AR-03',kind='theorem',line=196,st='The compressed signed contact Delta_n(L)=-c P_I(U_a+U_-a)P_I (a=log n, c=log p/sqrt n) has norm 2c cos(pi/(m+1)), m=ceil(L/a), and is indefinite for L>a.',
 q='all real L,a>0',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='chain-length argument checked; m=2 gives c.',note='Same chain argument as CV-05 and AM-01 (path-graph spectra).'),
dict(lid='AR-04',kind='lemma',line=240,st='Primitive loop multiplicities are recovered triangularly from lag weights sqrt(n)c_n=sum_{q^k=n} m_q log q; matched non-Euler control D_N=1-ax-by (p=5,q=7) vs D_E=(1-ax)(1-by): same pure-power coefficients and unitary reciprocal scattering but extra log35/sqrt35 source at xy.',
 rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='xy coefficient of -log(1-ax-by) = ab checked by hand.'),
dict(lid='AR-05',kind='identity',line=264,st='Theta/Mellin completion Z(s)=1/(s(s-1))+int q(x)e^{zx}dx; xi(s)=int Phi(x)e^{zx}dx with Phi(x)=sum(4y_n^2-6y_n)e^{x/2-y_n}>0, y_n=pi n^2 e^{2x}; xi(1/2+it)/xi(1/2)=<Omega|e^{itX}|Omega> on L^2(Phi dx); positive even kernels with off-axis zeros exist (delta_-a+c delta_0+delta_a).',
 rs='CLASSICAL / PROVED LOCAL derivation',as_='CLASSICAL',note='Riemann/Polya positive-kernel representation of xi; packet labels it classical. Matrix element is not a spectral determinant (correctly stated).'),
dict(lid='AR-06',kind='identity',line=370,st='Standard Guinand-Weil explicit formula (9) for real even f in C_c^inf; prime part of the completed autocorrelation form equals sum <g,Delta_n g>.',rs='CLASSICAL formula, local rederivation',as_='CLASSICAL'),
dict(lid='AR-06F',kind='theorem',line=414,st='For g supported on an interval of length L<=1/200: completed W(g)>=(2/5)||g||^2 (A(t)>1 for |t|>=48 via 32 digamma terms >7; A(0)>-6; pole <=2L e^{L/2}).',
 rs='PROVED LOCAL',as_='REDISCOVERY',agree=True,rck=True,rn='32-term rational sum at y=24 = 7.1795>7 exact; final constant 0.455>=0.4 recomputed.',note='Coarse prime-free small-support positivity (classical, Yoshida/Connes-Consani); strictly weaker than CV-05/CV-06/AM-05/RM-05 already on this branch (R=1/400 vs 0.695) -- packet does not cross-reference those stronger results.'),
dict(lid='AR-07',kind='no_go',line=450,st='Undewound infinite loop products collapse to 0 in Re s>1/2; the prime lag measure is not tempered (sum Lambda(n)/n diverges); the completed ratio xi(s)/xi(1-s)=1 and zeta(s)/zeta(1-s)=gamma(1-s)/gamma(s) forget the zero divisor (multiplying by E(s-1/2), E(z)=z^2-1/16, preserves ratio): unitary ratios cannot locate zeros.',
 rs='PROVED LOCAL; inference from unitary ratio to zero-line rigidity REFUTED',as_='ORIGINAL_PROVED',note='Elementary.'),
dict(lid='AR-08',kind='obligation',line=505,st='Global completed positivity / self-adjoint spectral identification OPEN.',rs='OPEN',as_='PROPOSED_ROUTE'),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/rigiditatis_adjunctae:AR-02','frob934/frobenii_scaling_site:FS-01','equivalent_to','same Poisson multiplier log p P_r(log p t) per prime',True),
('frob934/rigiditatis_adjunctae:AR-03','frob934/causalis_variationalis:CV-05','equivalent_to','same chain/path-graph norm argument cos(pi/(n+1))',True),
('frob934/rigiditatis_adjunctae:AR-06F','frob934/causalis_variationalis:CV-05','specializes','weaker small-support bound (L=1/200) than CV-05 (L=1/7); duplicate under different name',True),
('frob934/rigiditatis_adjunctae:AR-04','frob934/frobenii_scaling_site:FS-09','suggests_connection','local non-Euler control vs genuine Davenport-Heilbronn completion',True),
('frob934/rigiditatis_adjunctae:AR-01','main:research/2026-12-14/principia_unitatis_cucc:UZ-1','requires','donor',False),
]
