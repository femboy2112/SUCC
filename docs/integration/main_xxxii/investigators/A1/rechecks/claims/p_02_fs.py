SLUG='frob934/frobenii_scaling_site'; PACKET='research/2026-12-16/principia_frobenii_scaling_site'
COMMIT='996b30ff'; BRANCH='PR#934 (shared with #935 stack)'; PR=934
PATH=PACKET+'/MANUSCRIPT.md'; DOM='conductor-one completed Guinand-Weil quadratic form Q on C_c^inf(R); finite cyclic prime-clock compilers'
TESTS=['tests/test_frobenii_scaling_site.py']; RECEIPTS=[PACKET+'/probe.json']
DEST='docs/CLAIM_SUPPLEMENT_* (FS is unregistered on main; no main collision found)'
R='/home/claude/scratch/A1/rechecks/fs.py'
A='main:research/2026-12-14/principia_acuum:'; CH='main:research/2026-12-14/principia_chebyshevi:'
CL=[
dict(lid='FS-01',kind='identity',line=11,st='Omega_{p,L}=h_p sum_r e^{-|r|h_p/2} Tr(S_L^r) delta_{r h_p} = log p sum_k p^{-|k|/2} delta_{k log p} exactly, independent of L; sum_p(Omega_p - log p delta_0) is exactly the two-sided von Mangoldt half-density source; each Omega_p is positive type (Poisson multiplier).',
 q='all primes p, all L>=1',pf='Tr S_L^r = L 1_{L|r}; substitute r=kL; geometric series gives Poisson kernel.',rs='PROVED LOCAL',as_='ORIGINAL_PROVED',rck=True,rn='identity checked by hand (r=kL substitution); trivial',note='Model of Connes-Consani scaling-site periodic orbits (imported antecedent).'),
dict(lid='FS-02',kind='theorem',line=38,st='Common-mesh rounding L_p=round(log p/h) with preserved marks gives P_{h,B}->P vaguely with |(P_{h,B}-P)(F)|<= h||F\'||_inf sum_{p^k<=e^{2R}} k log p p^{-k/2} for supp F in [-R,R], B>=e^{2R}; h<1/((M+1)K) prevents collisions among n<=M.',
 hyp=['h<log 2'],q='all h->0, B->inf; per fixed C^1 compactly supported test',rs='PROVED LOCAL source transport',as_='ORIGINAL_PROVED',dep=['frob934/frobenii_scaling_site:FS-01']),
dict(lid='FS-03',kind='lemma',line=58,st='Re psi(1/4+it/2)-log pi = c0 + sum_n 2t^2/(a_n(a_n^2+t^2)), a_n=2n+1/2, c0=psi(1/4)-log pi<0; Gamma form = c0<f,g> + sum (2/a_n)<f,L(L+a_n^2)^{-1}g> with each rung PSD and tail 0<=R_K(f,f)<=(2/a_K^3+1/(2a_K^2))||f\'||^2.',
 q='all f in H^1 compact support; all K>=1',pf='digamma partial fractions; L(L+a^2)^-1<=L/a^2; integral comparison.',rs='PROVED LOCAL, quantitative extension of CH-03',as_='ORIGINAL_PROVED',rck=True,rn='series identity rederived by hand from psi(z)=-gamma+sum(1/(n+1)-1/(n+z)); tail integral checked.',note='Identity CLASSICAL; tail bound elementary new.',dep=[CH+'CH-03']),
dict(lid='FS-04',kind='theorem',line=87,st='Finite compiler Q_{h,B,K} (rounded marked shifts, discrete pole charges, exact infinite-line Green ladder R_{a,h}(k)=h^2 rho^|k|/sqrt(b^2-4)) satisfies Q_{h,B,K}(f_h,g_h)->Q(f,g) for every fixed f,g in C_c^inf as h->0,B,K->inf; if Q_{h,B,K}>=-eps_h I on cofinal grids with eps_h->0 then Weil positivity hence RH.',
 hyp=['for RH clause: uniform lower bound Q_h>=-eps_h I (OPEN)'],q='convergence: per fixed test; sign: open',rs='PROVED LOCAL convergence; sign OPEN',as_='ORIGINAL_PROVED',
 note='Convergence part proved; the RH implication is CONDITIONAL on an unproved uniform finite sign. Also includes EXACT_FINITE_CERTIFICATE: Gershgorin-positive 4x4 discrete forms at h=1/128 (not rechecked by A1).',dep=['frob934/frobenii_scaling_site:FS-02','frob934/frobenii_scaling_site:FS-03',A+'PA-03',A+'PA-04']),
dict(lid='FS-04C',kind='obligation',line=109,st='Sufficient finite-sign contract: uniform cofinal lower bound Q_{h,B,K}>=-eps_h I with eps_h->0 on expanding grids implies RH.',q='universal over cofinal grids (unproved)',rs='sufficient contract, not asserted',as_='CONDITIONAL',dep=['frob934/frobenii_scaling_site:FS-04']),
dict(lid='FS-05',kind='identity',line=113,st='Formal hyperbolic fiber extension: with D(f)=Gamma(f)-A_-(f)A-A_+(f)B_fib, -<D(f),D(g)>=Q(f,g); enlarged raw Gram is congruent to H (+) (-Q), so it has exactly one positive axis iff Q PSD (algebraic shape of Hodge index; does not prove it).',
 q='any finite test basis',rs='PROVED LOCAL, Hodge sign OPEN',as_='ORIGINAL_PROVED',rck=True,rn='expanded <D(f),D(g)> by hand: = B - A+(f)A-(g) - A-(f)A+(g); sign matches.',dep=['frob934/frobenii_scaling_site:FS-03']),
dict(lid='FS-06',kind='no_go',line=134,st='Making one prime-circle signed winding contact positive by a diagonal c_p||f||^2 requires exactly c_p>=sup_t M_p(t)=2 log p/(sqrt p-1); costs add over any finite bank (common zero-frequency maximum) and the total over all primes diverges: no finite per-place positive scalar budget.',
 q='all primes; all finite banks',rs='PROVED LOCAL, REFUTED finite independently positive scalar budget',as_='ORIGINAL_PROVED',rck=True,rn=R+': sup formula numerically matched at p=7; algebra (1+r)/(1-r)-1=2/(sqrt p -1).'),
dict(lid='FS-07',kind='no_go',line=149,st='Exact single-scalar pole balancing w_r=cosh(ar)/cosh(br) on rescaled pure curve banks: w is PD with uniform Fourier floor, |w_r|<=2e^{-b0|r|/2}, and any distributional limit of nonnegative mixtures with h->0 is c*delta_0; cannot reach W.',
 hyp=['h<=log2/2, q>=2'],q='all pure curve sequences, any genus/q',pf='harmonic extension on cylinder + maximum principle; tightness argument.',rs='PROVED LOCAL, REFUTED scalar exact pole-balancing transport',as_='ORIGINAL_PROVED',dep=['frob934/assimilatio_frobenii:AF-06A']),
dict(lid='FS-08',kind='no_go',line=167,st='For any fixed finite prime-power bank T with full Gamma and pole functionals, pole-free dilated tests f_L=(d^2-1/4)g_L give lim Q_T(f_L,f_L)/||f_L||^2 = c0 - 2 sum_{n in T} Lambda(n)/sqrt n < 0: fixed truncations are never globally positive.',
 q='all finite T',rs='PROVED LOCAL, REFUTED fixed-truncation global sign',as_='ORIGINAL_PROVED',note='Not a Weil witness for zeta (supports grow).',dep=['frob934/frobenii_scaling_site:FS-03']),
dict(lid='FS-09',kind='identity',line=178,st='Matched conductor-25 pair E=L(s,chi)L(s,chibar) (Euler) vs M=F^2 (Davenport-Heilbronn F, chi mod 5, chi(2)=i): same Gamma^2, conductor, normalized first coefficient, self-reciprocal completion; log-coefficient at 6 differs: completed contact difference -2(1+kappa^2) log6/sqrt6 in (-1.58102812,-1.58102811), kappa^2=(1-Re eps)/(1+Re eps).',
 q='single exact contact',rs='CLASSICAL FE / PROVED LOCAL contact',as_='ORIGINAL_PROVED',rck=True,rn=R+': Gauss-sum root number eps recomputed; c2=kappa, c3=-kappa, c6=1, log-coeff c6-c2c3 by hand; value -1.58102812 (float).',note='Classical Davenport-Heilbronn input.'),
dict(lid='FS-10',kind='certificate',line=198,st='For f=(1-x^2)^3 on [-1,1]: continuum Q(f,f) in [2.350999e-6, 2.450644e-6] > 0, while genuine-source nearest-rounded discrete compilers are negative at h=1/32,1/64 and two-neighbor interpolated ones negative at h=1/16..1/128: finite-mesh sign is not inherited; interpolation gives O(h^2) contact error.',
 q='one fixed test; four meshes',rs='PROVED LOCAL exact sign mismatch; REFUTED finite sign inheritance',as_='EXACT_FINITE_CERTIFICATE',rck=True,
 rn=R+': C(t) autocorrelation polynomial and ||f\'||^2=1024/385 checked exactly; independent 50-digit Decimal computation (Machin pi, hardcoded Euler gamma, 6000 exact ladder rungs + asymptotic tail) gives Q(f,f)=2.4472e-6, prime part 0.3149469442919729 (matches packet). Float recheck, not interval; discrete negative values not rechecked.',
 note='Very small positive margin; continuum positivity of one test is a COMPUTATIONAL fact (RH-consistent), not evidence of global sign.',dep=['frob934/frobenii_scaling_site:FS-04']),
]
for c in CL: c['as']=c.pop('as_')
EDGES=[
('frob934/frobenii_scaling_site:FS-02','frob934/assimilatio_frobenii:AF-06A','suggests_connection','FS-02 evades AF-06A by many marked circles on a common mesh (MANUSCRIPT.md:52)',True),
('frob934/frobenii_scaling_site:FS-05','frob934/assimilatio_frobenii:AF-02','generalizes','formal fiber-plane analogue of graph-divisor projection (MANUSCRIPT.md:132)',True),
('frob934/frobenii_scaling_site:FS-07','frob934/assimilatio_frobenii:AF-06A','generalizes','MANUSCRIPT.md:165 extends AF-06',True),
('frob934/frobenii_scaling_site:FS-03','main:research/2026-12-14/principia_chebyshevi:CH-03','generalizes','quantitative ladder tail (MANUSCRIPT.md:58)',True),
('frob934/frobenii_scaling_site:FS-04','main:research/2026-12-14/principia_acuum:PA-03','requires','completed form & cutoff matching',True),
('frob934/frobenii_scaling_site:FS-09','main:UZ-2/NM-07','supersedes','genuine non-Euler contact control beyond synthetic UZ-2/NM-07 (MANUSCRIPT.md:180)',True),
('frob934/frobenii_scaling_site:FS-10','frob934/frobenii_scaling_site:FS-04C','contradicts','finite-mesh negative values refute unconditional fixed-mesh PSD, not the eps_h contract',True),
]
