SLUG='principia_rigoris_obscuri'; PACKET='research/2026-12-17/principia_rigoris_obscuri'
M=PACKET+'/MANUSCRIPT.md'
BASE={'commit':'d5a482ec8b93cf94f0d2e9355a0da7776f29a079','pr':952,'branch':'PR #952 head d5a482ec8b','path':M,
 'tests':[PACKET+'/test_rigoris_obscuri.py (not rerun)'],'rcpt':[PACKET+'/receipt.json']}
DOM='Literal positive four-pole force r(n); AR label space; Fejer/geometric character envelopes at fine aperture K~B^2 log^2 B'
DEST='docs/principia: DO-01 as a lemma on the BBP force (Laplace/Mellin form); DO-02..04 as corollaries of the HI contact count; DO-06 physics-analogy appendix'
CLAIMS=[
dict(lid='DO-01',kind='identity',line=23,st='DO-LAP: r(n)=(1/8)sum_i w_i(1/a-1/(a+d_i))=int_0^inf e^{-ns}A(s)ds, a=n-7/8, (d,w)=(3/8,2),(1/2,1),(5/8,1), A(s)=(1/8)e^{7s/8}sum w_i(1-e^{-d_i s})>0; normalized density is a mixture of two-exponential convolutions, L^1-close (O(1/n)) to Gamma(2,1) after rescaling; DO-MELLIN M_n(omega)=Gamma(2+i omega) x (convex phase average), |M_n|<=|Gamma(2+i omega)|, |Gamma(2+i omega)|^2=(1+omega^2)pi omega/sinh(pi omega); r(n)=kappa/n^2+O(n^-3), kappa=15/64.',
 q='every integer n>=1 (Mellin bound n>=2)',pf='Partial fractions; Laplace transform; Mellin of exponential differences; Gamma reflection.',sc='Exact Laplace/Mellin (Gamma) representation of the BBP force',
 rs='PROVED',as_='ORIGINAL_PROVED',rech=True,rn='A2: rational identity r(n)=(1/8)sum w_i(1/a-1/(a+d_i)) exact for n<60; A\'(0)=15/64 exact; Gamma modulus formula classical.',note='Elementary analysis; the "Gamma redshift" naming is interpretive. Novel only as applied to this force.'),
dict(lid='DO-01P',kind='construction',line=109,st='Logarithmic force lapse tau_n=-log r(n)=2log n-log kappa+O(1/n) read as "source redshift"; DO-06 comparison with Hawking 1975 Gamma factor.',q='n/a',rs='defined (not a spacetime clock) / analogy',as_='PHYSICAL_INTERPRETATION',agree=True,note='Packet explicitly disclaims identification with Hawking spectrum; keep as interpretation.'),
dict(lid='DO-02',kind='identity',line=120,st='A_{16K}(theta)=A_16(theta)A_K(16theta); DO-WARD: D_{16K}(theta)=(1-Phi_16)L(theta)+Phi_16 D_K(theta\')+Phi_16(1-Phi_K(theta\'))[L(theta)-L(theta\')]+Phi_16 L(theta)[Phi_K(theta\')-Phi_K(16theta)]; DO-RELEASE telescoping S_l=Phi_{16^l}(theta); DO-STITCH |P_L-Phi_{16^L}(theta_*)|<=CL/B^2.',
 q='all phases; stitch on shells',pf='Digit grouping of geometric sum; add-and-subtract; Lipschitz telescoping.',sc='Radix recursion of Fejer-filtered stress with explicit seam and rephasing terms',
 rs='PROVED',as_='ORIGINAL_PROVED',rech=True,rn='A2: DO-WARD verified as an algebraic identity (1000 random inputs, float); A_{16K} factorization by hand.',note='DO-WARD is a tautological add-and-subtract identity; its content is the bookkeeping names (record/transport/seam/rephasing).'),
dict(lid='DO-03',kind='theorem',line=200,st='DO-SCREEN: any instrument with |G(x)|<=min(1,C1/(K^2||x||^2)) satisfies B^-2 sum max_{q<=Q}|G(q theta)|=O(1/log B+min(1,(B^2/K)^{2/3})) uniformly in labels; hence the rephasing defect B^-2 sum|E_K|=O(1/log B) on the literal source; DO-STABLE: fine unfiltered dark actions differ from the full signed action by O(1/log B) uniformly in pair-dependent apertures K>=K0.',
 q='all shells, all labels, pair-dependent q,K',pf='HI-04 contact count applied to q theta.',sc='Selected decay of transport defect and aperture rigidity of dark stress',
 rs='PROVED selected',as_='ORIGINAL_PROVED',rech=True,rn='Logic traced; it is HI-04 with ||q theta||=q dist(theta,(1/q)Z).',dep=['principia_interferentiae_holographicae:HI-04'],note='DO-STABLE is the useful content: the unfiltered target is insensitive to cutoff choice.'),
dict(lid='DO-04',kind='theorem',line=277,st='DO-DARK: for the geometric two-exponential charge packet G_{N,K} (envelope DO-ENV with C1=1) and any dark aperture J, integer h, 1<=q<=Q, sum w_nm|D_J(theta)G_{N,K}(q theta)|=O(1/log B) on the literal marks and uniformly on AR labels.',
 q='all shells, all declared readouts',pf='|D_J|<=1/4 and DO-SCREEN.',sc='Absolute bound on a Fejer/geometric-filtered quantity',
 rs='PROVED selected in declared readout',as_='ORIGINAL_PROVED',agree=True,rech=True,rn='Envelope sqrt(e)/(4K||x||) per geometric factor checked by hand.',note='Terminology inflation: the "Gamma-resolved dark-current cancellation" uses only |D_J|<=1/4 and the envelope of the readout; no property of the dark stress is used. It is a narrow-contact estimate, not a cancellation.'),
dict(lid='DO-05',kind='no_go',line=363,st='AR-06 shadows satisfy all DO-03/DO-04 bounds with unchanged post-B force shape, yet have macroscopic unfiltered dark action; hence warp + resolved dark decay cannot exclude unfiltered bias.',q='B-dependent labels',pf='AR-06 + uniformity of DO-03/04 in y.',sc='Obstruction',rs='PROVED obstruction',as_='ORIGINAL_PROVED',rech=True,rn='Logic checked.',dep=['principia_rank_adelici:AR-06']),
dict(lid='DO-OPEN',kind='conjecture',line=390,st='Source-sensitive bound on the unfiltered dark action (or full active differential) using the zero-seeded integer endpoint word of AS-08, distinguishing AR-06 and TR-06.',q='late shells',rs='OPEN',as_='CONJECTURE',agree=True,dep=['principia_actionis_stressus:AS-08','principia_interferentiae_holographicae:HI-07']),
]
EDGES=[
('principia_rigoris_obscuri:DO-03','principia_interferentiae_holographicae:HI-04','generalizes','MANUSCRIPT.md:206-232 (contact count proof to any envelope instrument and q)',True),
('principia_rigoris_obscuri:DO-04','principia_rigoris_obscuri:DO-03','specializes','DO-DARK is DO-SCREEN applied to G_{N,K}',True),
('principia_rigoris_obscuri:DO-04','principia_rigoris_obscuri:DO-01','requires','packet weights from DO-LAP',True),
('principia_rigoris_obscuri:DO-05','principia_rank_adelici:AR-06','requires','MANUSCRIPT.md:365-371',True),
('principia_rigoris_obscuri:DO-OPEN','principia_interferentiae_holographicae:HI-07','equivalent_to','same unfiltered dark target (DO-STABLE makes the cutoff irrelevant)',True),
('principia_rigoris_obscuri:DO-01','principia_pascalis_long_range:PL-05','supplies_bound_for','kappa=15/64 asymptotic r(u)=kappa/u^2+O(u^-3) used by PL-05/HI-04',True),
]
