from base import *
S="ehhs-frontier"; dom="fixed-background QFT / classical GR models declared in the packets"
we=C(S,"WE-VACUITY","lemma","W_E=Σ_{n∈E}w_n (E = positive seeds with nonrepeating accelerated history, w_n>0) satisfies W_E>0 iff some positive Collatz orbit diverges; under Collatz W_E=0 and every nonzero PD/PV/RP/NS-04/05/UR-08/16/FW-07/QI-02/06 physical conclusion conditional on W_E f(c)>0 is vacuous.",
 "ORIGINAL_PROVED","Operative reading (Main XXX claim audit)",EF,None,commit="8fd12c39",domain="Collatz / weighted source mass",
 proof="Nonrepeating integer sequence is unbounded; all weights positive.",dest=EF,
 audit="Correct. Note: nontrivial cycles do not contribute to W_E (they repeat), so even a cycle counterexample leaves these conclusions vacuous; only a divergent orbit activates them.")
noi=C(S,"NO-PHYS-INSTR","no_go","RP-07's 'bounded variance would force W_E=0' is an equivalent conditional reformulation, not an independent physical test of Collatz.",
 "ORIGINAL_PROVED","audit reading",EF,None,commit="8fd12c39",domain=dom,dest=EF)
E(noi,we,"requires","",True)
pd=C(S,"PD-01-04","theorem","Reduced Einstein–scalar–Maxwell double-null system with constraint transport (PD-01); cofinal C^1 metric limit and weak null stress (PD-03); strict focusing and local trapped spheres under positive loading, no global event horizon (PD-04).",
 "CONDITIONAL","PROVED LOCAL / conditional on PH data and positive loading",EF,None,commit="16d9e0b8",pr=925,domain=dom,
 hyp=["PH-02/07/08","small α","W_E f(c)>0 for nonzero dust"],level="read_statement",dest=EF,
 audit="PD-04 is the generic Raychaudhuri focusing fact (audit agrees); content conditional on W_E>0.")
div=C(S,"PD06-PV03","theorem","Moving-band shot-noise divergence (PD-06) and fixed-local-probe UV divergence (PV-03).",
 "CONDITIONAL","PROVED LOCAL conditional on positive loading",EF,None,commit="16d9e0b8",pr=925,domain=dom,hyp=["W_E f(c)>0"],
 level="read_statement",dest=EF,audit="Headings 'actual'/'authentic' do not apply; vacuous under Collatz.")
E(div,we,"requires","",True); E(pd,we,"requires","PD-03/04 nonzero only if W_E>0",True)
xp13=C(S,"XP-01-03","theorem","Massive radial field on the native exterior: strictly increasing potential, unique recessive solution, |R|=1 (massive or below threshold), R(0)=−1, τ(0^+)=2s_*, threshold reciprocity.",
 "CLASSICAL","PROVED","research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md",None,commit="a0ad78a7",domain=dom,level="read_statement",dest=EF,
 audit="Standard 1D scattering theory facts applied to the declared potential.")
xpc1=C(S,"XP-C1/NS-03","theorem","Wigner delay δ'(k)=2log(2k/B)+o(1) (=τ=2log(2ω/λ)+o(1)).",
 "UNCHECKED","CONJECTURE in REDITUS; proved (disclosed) in UNITATIS NS-03",EF,None,commit="f464c01b",domain=dom,level="read_statement",dest=EF,
 audit="Dual labelling preserved by repo; one same-model audit only. A7 did not read NS-03's turning-region argument.")
xp7=C(S,"XP-07/12/14","theorem","All-pass return leaves every second-order statistic of the returned noise invariant; lossy two-port at T_H contracts excess by |H|^2 and exports it to the bath, per-frequency same-channel SNR non-increasing; total-record SNR all-pass invariant.",
 "CLASSICAL","PROVED (elementary, standard)","research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md",None,commit="a0ad78a7",domain="stationary Gaussian LTI signal theory",level="read_statement",dest=EF)
fly=C(S,"FLYWHEEL-VERDICT","refutation","Flywheel hypothesis H_F (scoped to one free KG species, HHI KMS reference, LTI passive couplings, covariance level): ledger retention PROVED; noise cancellation and same-channel SNR gain REFUTED; single-observable variance reduction only at a node at stated cost; delay/dispersion survive.",
 "REFUTED","split verdict (REFUTED within scope for cancellation/SNR)",EF,None,commit="8fd12c39",domain=dom,deps=[xp7],dest=EF,
 audit="Receipts are XP-10/12/13/14 (elementary LTI facts); scope restrictions (lossy/nonstationary/nonlinear/multi-species routes) correctly left open.")
E(fly,xp7,"requires","",True)
xp11=C(S,"XP-11a","identity","For a Gaussian field with flat spectrum on |ω|∈[a,b], S_{φ²}(0)=2(b−a)/π>0 for every a: quadratic stress noise has a DC component regardless of field frequency.",
 "CLASSICAL","PROVED / PROVED-FINITE",EF,None,commit="a0ad78a7",domain="Gaussian stationary processes",level="read_statement",dest=EF,
 notes_re="Isserlis/Wick; normalization-dependent constant not rechecked")
fw6=C(S,"FW-06","theorem","Product law: under the two-window measure limits, sup_x|y[μ_i](x)−Y_P(x)Y_D(x−L_i)|→0 (radius fractions multiply); control: one shell mass m gives 1−m, two shells m/2 at W,cW give 1−m+(m²/4)(1−1/c).",
 "CONDITIONAL","DISCLOSED under the two-window limit","research/2026-12-14/principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md",194,commit="52103efb",domain="prescribed characteristic replay",
 hyp=["NS-05 measure limits","load m≤m0<1/3"],rechecked=True,notes_re="shell control rederived from y=Σ(−1)^n∫∏K(s_j−s_{j−1})dμ, K(d)=(1−e^{−d})_+: only ordered pair term survives",
 dest=EF,audit="Control correctly shows linear delayed ledger cannot fix nonlinear area.")
fw7=C(S,"FW-07","theorem","Past-normalized marginal sphere with prompt load p>0 reaches zero radius by V_2(1+1/p) before the delayed half arrives.",
 "CONDITIONAL","conditional; cofinal version needs W_E>0",EF,None,commit="52103efb",domain=dom,hyp=["W_E>0 (cofinal)","V1,V2 non-atoms of the prompt measure (unstated in donor)"],level="read_statement",dest=EF)
E(fw7,we,"requires","",True)
ur=C(S,"UR-13-17","theorem","Two-window response: sup_t||Y_i(t)−Y_P(t)−Y_D(t−2log N_i)||_E→0 (half-then-full charge at a fixed sphere).",
 "CONDITIONAL","first-variation statement, nontrivial only if W_E f(c)>0",EF,None,commit="f464c01b",domain=dom,hyp=["linearization","W_E f(c)>0"],level="read_statement",dest=EF,
 limits="no nonlinear remainder control over Killing time ~2 log N_i")
E(ur,we,"requires","",True)
ul5=C(S,"UL-05","theorem","Cut relative entropy / first-order area accounting extended to all angular modes.",
 "CONDITIONAL","UL-05 has a gap: RP-02 transfer per ℓ asserted not written",EF,None,commit="f464c01b",domain=dom,hyp=["RP-02 transfer for each ℓ"],level="read_statement",dest=EF)
re=C(S,"RE-01-04","construction","Reconstruction of a one-quantum-per-wing code from paired κ²-rescaled curvature (stress) covariances.",
 "PHYSICAL_INTERPRETATION","Matter-mode state tomography, NOT ER=EPR",EF,None,commit="39c1bfdc",domain=dom,level="read_statement",dest=EF,
 audit="Mathematical content = linear-response tomography of matter modes; any ER=EPR reading is interpretation only.")
ph9=C(S,"PH-09","construction","Coherent displacements of fixed-background HHI state plus separate classical Einstein initial-constraint response.",
 "PHYSICAL_INTERPRETATION","fixed-background QFT model, not a semiclassical solution",EF,None,commit="b8216545",domain=dom,level="read_statement",dest=EF)
non=C(S,"NON-CLAIMS","no_go","No self-consistent semiclassical solution, gravitational mass calibration, physical ER=EPR, traversability, quantum gravity, global event horizon, GSL for arbitrary cuts, or arithmetic result is claimed by PH/EP/RP/PC/HM/BR/PD/PV/NS/UR/FW/UL/UT/QI/RE/XP.",
 "PHYSICAL_INTERPRETATION","Non-claims (§8)",EF,None,commit="8fd12c39",domain=dom,dest=EF,audit="Agreed; theorem/interpretation separation is explicit and correct.")
trans=C(S,"GEO-TRANSPORT","theorem","With D=HW−WK−iħẆ and ε=ħ^{-1}∫||D||dt: ||U(T)W(0)−W(T)V(T)||≤ε; D=0 iff support condition (I−P)D=0 and internal condition K=W^*HW−iħW^*Ẇ.",
 "CLASSICAL","PROVED LOCAL",GF,None,commit="6f8f335b",domain="finite-dimensional time-dependent unitary dynamics",
 proof="iħ d(U^*WV)/dt=−U^*DV (Duhamel).",dest=GF,audit="Standard adiabatic/intertwining estimate; controls (rotating column) correct.")
reach=C(S,"GEO-CLOCKREACH","theorem","Clock reach: √s(V(T))≤ε+√(M_B(L,r)/B+Λ_T²/r²); if L→∞, s→1, ε→0 then liminf log(1+Λ_T)/L ≥ log b (cost in clock ticks).",
 "ORIGINAL_PROVED","PROVED LOCAL conditional on the declared clock",GF,None,commit="6f8f335b",domain="finite clock registers / Hall matching",deps=[trans],
 notes_re="repo's 3348-comparison numpy control not rerun (numpy unavailable)",dest=GF,
 audit="Proof read (Hall deficiency + commutator bound); combines CT-01–04 with transport estimate. No physical speed follows (repo agrees).")
esu=C(S,"CT-07-ESU","construction","Sphere-valued field Φ=Y⊗q(t) (Y unit S^3 embedding, q realified Schrödinger orbit) on −dt²+a²dΩ_3²: ρ=F(ω²+3/a²)/2, p=F(ω²−1/a²)/2; Einstein with Λ gives a^{-2}=κFω²/(2−κF), Λ=κFω² (0<κF<2); stress independent of the encoded unitary V, so static stress cannot select the clock (locked tape has same metric).",
 "CLASSICAL","constructive solution (Main XXIX)",GF,None,commit="6f8f335b",domain="classical GR, Einstein static universe with σ-model matter",
 rechecked=True,notes_re="A7 rederived wave-map equation, T_tt, T_ij and both Einstein components by hand: a^{-2}(2−κF)=κFω², Λ=κFω² confirmed",
 dest=GF,audit="Einstein-static-universe-type solution (classical family); the novelty is only the clock-encoding counterexample to 'selection from static stress'.")
green=C(S,"GEO-GREEN","identity","J(μ)=Σ_{k≠0}|μ̂(k)|²/(2π²k²)=∬B_2({x−y})dμdμ, B_2(t)=t²−t+1/6; point value 1/6=−2ζ(−1).",
 "CLASSICAL","(reconciliation)",GF,None,commit="6f8f335b",domain="probability measures on R/Z",dest=GF)
sc3=C(S,"SC-03","theorem","For unitary U=[[A,B],[C,D]] with finite hidden dim r and K_j=BD^jC: Σ_jK_j^*K_j=C^*C=I−A^*A, Σ_j(j+1)||K_j||²_HS=d=dim span D^j ran C, tail ≤ d/(N+1).",
 "ORIGINAL_PROVED","(SEMICONDUCTORUM SC-03, Main XXIX reading)",GF,None,commit="f25c5c5d",domain="finite-dimensional unitary dilations",
 rechecked=True,notes_re="floating sanity check on random unitaries (v,r)=(1,3),(2,3),(1,4): sum rule and moment ≈ d (truncated at 400 terms)",
 controls=["infinite bilateral shift: entry without return","two-dim rotation weights ε²(1−ε)^j"],dest=GF,
 audit="Proof read (Wold-type splitting, telescoping); classical ingredients, the moment identity is a neat original packaging.")
zsig=C(S,"SC-04-07","identity","Z_σ(z)=Σ_{h≠0}|σ̂(h)|²z/(z²+2π²h²); at δ_0−Haar it equals coth(z/√2)/√2−1/z with small-z slope 1/6 and z→∞ limit 1/√2 (vs 0 at finite cutoff): order of limits matters.",
 "CLASSICAL","(Main XXIX reading)",GF,None,commit="f25c5c5d",domain="circle rotor",rechecked=True,notes_re="rederived from Σ1/(h²+c²)=πcoth(πc)/c",dest=GF)
bor=C(S,"BORWEIN-CTRL","counterexample","Uniform half-width 2 and sum of two independent half-width-1 uniforms share support radius 2 but P(|X|≤1) is 1/2 vs 3/4: a support threshold does not retain the convolution law.",
 "CLASSICAL","control",GF,None,commit="6f8f335b",domain="probability",rechecked=True,notes_re="hand",dest=GF)
gl=C(S,"GL1-4/O459-O471","theorem","Galilean free particle covariant; Galilean same-form 1+1 wave operator fails (f=(t−x)² gives 2v(v−2), =−42/25 at v=3/5); Lorentz boosts (u=1/3 ⇒ v=3/5, γ=5/4) commute with the wave operator and transport transverse Maxwell solutions; two null rays + calibrated clock reconstruct normalized 1+1 Minkowski geometry; cone alone leaves scale free.",
 "CLASSICAL","CLASSICAL / PROVED LOCAL (O459–O471)","research/2026-10-12/HISTORICAL_GALILEO_LORENTZ_SUCC_TRANSITION.md",57,commit="f44bb04b",domain="1+1 special relativity",
 rechecked=True,notes_re="−42/25 witness and boost parameters rechecked by hand (□=∂_t²−∂_x² convention)",
 controls=["O463/O676 null rays alone do not fix scale (conformal family)","O469 metric does not settle ether ontology"],level="read_statement",
 dest="docs/CLAIM_LEDGER.md O459–O471 (keep)",audit="Textbook special relativity; repo labels CLASSICAL correctly.")
cv=C(S,"CV1-2/O397-398","theorem","Proper orthochronous rational 2+1 Lorentz maps preserve intervals and future-causal arrows; two Lorentz slices at one anchor disagree only on events spacelike to it.",
 "CLASSICAL","CLASSICAL / PROVED LOCAL / EXACT","research/2026-10-12/COVARIANT_PERCEPTUAL_MOMENTUM_AND_CAUSAL_DESCENT.md",None,commit="82f518cd",domain="special relativity",level="read_statement",dest="docs/CLAIM_LEDGER.md")
cv9=C(S,"CV9/O408","conjecture","Local high-E observer perceptual momentum literally follows Lorentz transformations as an empirical law of cognition.",
 "PHYSICAL_INTERPRETATION","UNVERIFIED","research/2026-10-12/COVARIANT_PERCEPTUAL_MOMENTUM_AND_CAUSAL_DESCENT.md",None,commit="82f518cd",domain="cognitive interpretation",level="read_statement",
 dest="docs/CLAIM_LEDGER.md",audit="Interpretive; AGENTS.md rule 3 forbids claims about human brains; repo keeps it UNVERIFIED.")
ga43=C(S,"GA-43/GA-07","construction","Rapidity boost (q,p)↦(e^η q,e^{−η}p) on an auxiliary dual pair; GA-07 'general relativistic carrier' relabelled flat Lorentz-form congruence carrier on Herm(n), no curvature.",
 "PHYSICAL_INTERPRETATION","PROVED LOCAL algebra; physics label corrected by audit",CF,534,commit="64ff5953",domain="auxiliary 1+1 algebra",dest=CF,
 audit="Mathematics: elementary hyperbolic rotation. Any spacetime reading is interpretation.")
pbr=C(S,"PBR-01-03","theorem","Arithmetic Gibbs/TFD on ℓ²(N) normalizable iff β>1; prime mirror residual² (Z_N−Z_{⌊N/p⌋})/Z_N →0 non-monotonically (p=2,β=2: 1/5 then 13/49); entanglement entropy A_info(β)=log ζ(β)−βζ'(β)/ζ(β).",
 "CLASSICAL","CLASSICAL / PAPER PROVED / PROVED LOCAL","docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md",15,commit="73ecf864",pr=233,domain="ℓ²(N), Dirichlet weights",
 rechecked=True,notes_re="1/5 and 13/49 by exact fractions; Gibbs entropy formula derived by hand",level="read_statement",dest="docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md",
 audit="Bost–Connes-type classical material; 'ER=EPR' is name only — no gravitational duality claimed (repo agrees).")
px=C(S,"PX-09-10","no_go","No perturbative pinch of the whole PONTIS neck while a regular expansion holds (PX-09); causal solenoid is topological, not Riemannian (PX-10); identifiability obstruction: a density alone cannot fix a directed bridge.",
 "UNCHECKED","PROVED LOCAL (Main XXXI)","research/2026-12-14/principia_pontis_ex_cucc/THEOREMS.md",None,commit="03eab821",pr=929,domain=dom,level="read_statement",dest=EF)
po=C(S,"PO-05-06","construction","Finite Heisenberg/Weyl commutator gives oriented central U(1) Wilson phases; radix dilation D_b covariance; charge-changing vertices are 'weak-interaction-shaped'.",
 "PHYSICAL_INTERPRETATION","typed gauge/transition constructions","research/2026-12-09/principia_potestatis/THEOREMS.md",77,commit=SNAP,domain="finite Weyl algebras mod M",level="read_statement",
 dest="research/2026-12-09/principia_potestatis/THEOREMS.md",audit="Repo explicitly denies weak isospin, SU(2), parity violation; finite algebra is classical (Weyl–Heisenberg).")
E(gl,cv,"generalizes","1+1 → 2+1 frame maps",True); E(cv9,cv,"suggests_connection","interpretive overlay",False)
E(esu,reach,"suggests_connection","same CT clock family",True); E(re,non,"specializes","",True); E(ph9,non,"specializes","",True)
E(ga43,"collatz-frontier:GA-43-CX","suggests_connection","boost algebra on Collatz slope",True); E(xpc1,ur,"supplies_bound_for","UR-06 dwell constant inherits NS-03",False)
E(fw6,ur,"suggests_connection","shared NS-05 measure limits",False); E(pbr,px,"suggests_connection","arithmetic TFD reused in PONTIS EX CUCC",True)
E(we,"collatz-frontier:COLLATZ","equivalent_to","W_E>0 iff divergent orbit (part of ¬Collatz)",True)
