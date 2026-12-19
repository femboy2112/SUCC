from base import *
S="collatz-frontier"; A7="scratch c1.py..c8.py (A7), exact Python integers/Fractions"
cp05=C(S,"CP-05","lemma","For 3∤n choose 1≤k≤6 with 2^k n≡1 (mod 9); m=(2^k n−1)/3 is a positive odd multiple of 3 and one odd step plus k halvings reaches n. Hence convergence of all positive multiples of 3 suffices for Collatz.",
 "CLASSICAL","PROVED LOCAL · reduction",CF,19,pr=905,defs=["ord_9(2)=6"],quant="∀ positive n, 3∤n",
 proof="2 generates (Z/9)^*; 2^k n≡1 mod 9 gives m≡0 mod 3, m odd since 2^k n−1 odd.",
 rechecked=True,notes_re="all n<3000 with 3∤n: "+A7,controls=["a unit mod 3 cannot enter a multiple of 3 forward (direction of the path)"],
 dest="docs/COLLATZ_FRONTIER.md (keep); cite Monks sufficiency literature",audit="Standard predecessor-tree sufficiency argument; repo makes no priority claim.")
fo=C(S,"FO-01-04","lemma","With G(x)=4x+1: C(G(x))=C(x) for odd x, v3(G^r(x)−G^s(x))=v3(r−s); a unique 0≤r<9 has G^r(x)≡5 mod 9 and z=(2G^r(x)−1)/3∈L={12j+3} satisfies C^2(z)=C(x). Hence certifying L suffices.",
 "CLASSICAL","PROVED LOCAL (repo cites Monks Thm 1.1 as classical)",CF,21,pr=903,quant="∀ odd positive x",
 proof="3G(x)+1=4(3x+1); LTE on 4^d−1.",rechecked=True,notes_re="odd x<2000, r,s<30: "+A7,dest=CF,
 audit="Repo correctly credits Monks (sufficiency of progressions).")
lane=C(S,"LANE-OBL","obligation","Open lane obligation: ∀j≥0 ∃ gap word (a_1=1, a_i≥1) with 2^{K_m}−B_m=3^{m+1}(4j+1).",
 "CONJECTURE","OPEN",CF,30,quant="universal over j",deps=[fo],
 proof="Composition 2^{K_m}y=3^m x+B_m at y=1, x=12j+3; legality by backward mod-3 divisibility.",
 agrees=True,audit="Equivalent to Collatz on L, hence (by FO) to Collatz itself; a reformulation, not a smaller rung.")
E(lane,fo,"requires",CF+":21-30")
rec=C(S,"MXXIX-RECORDS","theorem","There are infinitely many terminating record members of L (first-hit time exceeding all smaller terminating lane members); a one-step join target C^s(z)=C(n) (DG-101) plus finitely many base cases misses infinitely many terminating lane members.",
 "ORIGINAL_PROVED","PROVED LOCAL · Main XXIX deduction from DE-03 and DG-101",CF,42,commit="6f8f335b",
 proof="Seeds e=3^{K−1}, q=(2^e+1)/3^K, n=2^K q−1 have τ(n)=K (K even ⇒ n∈L); records exist unboundedly; τ(z)=τ(n)+s−r forces s<r, r=1 impossible.",
 rechecked=True,notes_re="τ(n)=K verified K=2,4,6,8; q odd, q≡1 mod 3: "+A7,dest=CF,
 audit="Correct; obstruction to a specific induction scheme, no bearing on truth of Collatz.")
dep=C(S,"MXXIX-JOINDEPTH","theorem","If 3|n odd, h=v3(n), first r≥1 accelerated gaps of n are 1, then any odd 0<z<n with C^s(z)=C^r(n) has s>r+h; sharp: s≥r+h+5, and s≥r+h+6 if h≥3; equality cases (1731,1215) progression, (6219,5823), (75195,62591).",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,56,commit="6f8f335b",
 proof="Affine backward walk with (ρ,d) updates; companion trajectory C(d_i)=d_{i−1}; case analysis on d_h∈{1,3,5,≥7}; (3/2)^4<16/3, (3/2)^5<8.",
 rechecked=True,notes_re="Repo replay reproduced outside repo: 16668 prefixes, 88 boundary hits, three witnesses; DG-101 progression j<20 rechecked. "+A7,
 controls=["C^4(15)=5=C(3) when the all-1 prefix hypothesis is removed"],dest=CF,
 audit="Read proof in full; no gap found. Restricted to the 'all-1 prefix' hypothesis.")
exc=C(S,"MXXIX-EXCESS","theorem","For fixed r, along joins with h→∞ the excess s−r−h →∞ (qualitative, no uniform rate).",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,135,commit="6f8f335b",deps=[dep],
 proof="Bounded excess bounds d_h, recurring D's orbit is eventually periodic, cycle product ∏(1+1/(3x))>1 forces ρ_h→∞.",
 dest=CF,audit="Proof allows hypothetical nontrivial cycles; uses no termination premise. Not numerically checkable.")
bud=C(S,"MXXIX-BUDGET","counterexample","For any R,H≥1 there are terminating n∈L with 3^H|n and word 1^R,(e+1) such that no smaller odd input joins any of the first R outputs within H steps: no uniform pair of budgets (r≤R,s≤H) can certify the lane.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,151,commit="6f8f335b",deps=[dep],
 proof="Solve 2^K(2^e+1)≡3^K mod 3^{K+H} using that 2 generates units mod 3^k.",
 rechecked=True,notes_re="construction verified R,H≤4: "+A7,dest=CF)
dio=C(S,"DI-CLOCK","theorem","At odd modulus M=3^s m (3∤m) every admissible (source,destination) residue pair is joined by a parity word of length 2L+3s with exactly L+s odd steps, L=L(m) uniform, L=O((1+log m)^2); realized by a positive integer ≤M·2^{2L+3s}.",
 "ORIGINAL_PROVED","Local theorem (Main XXIX)",CF,175,commit="6f8f335b",pr=None,
 proof="Two-tick maps z↦(3z+c)/4 growth argument / Fourier cos product bound with ρ=cos(π/7); ternary suffix via 3s finite certificate (short_tail.py) + induction; CRT.",
 rechecked=False,notes_re="short_tail.py in docs/integration/main_xxix/diode.tar.gz not rerun",
 controls=["at M=3 word 100 realized by 13 but 1 has word 101: graph cannot select a word for a given integer"],
 limits="Residue-class reachability only; says nothing about the orbit of a fixed integer.",dest=CF,
 audit="Proof read; finite suffix table not independently rerun. Artificial pair law is a counting device only.")
sel=C(S,"DI-SELECT","counterexample","Class-level reachability does not select the word of a specific integer: 13 →20→10→5 realizes word 100 from class 1 mod 3, while 1 has word 101.",
 "COUNTEREXAMPLE" if False else "ORIGINAL_PROVED","PROVED (control)",CF,218,commit="6f8f335b",rechecked=True,notes_re="hand check",dest=CF)
E(sel,dio,"contradicts","limits inference from DI-CLOCK to individual coverage",True)
dm=C(S,"DM-08","theorem","x_h=2^L h−1 (1≤h≤3^k, L≥k) have T^j(x_h)=3^j 2^{L−j}h−1 to time L; ternary labels mod 3^k all read −1 from tick k to L; retrieval needs exactly ⌈k log2 3⌉ further parity bits.",
 "ORIGINAL_PROVED","(donor DM-08, Main XXIX reading)",CF,222,commit="f7c0118d",
 limits="family moves with L; no delay for a fixed finite input set",dest=CF,level="read_full")
ci=C(S,"CY-CLOCKID","theorem","Integral first-entry roots at depth m are exactly S_{m+1} (first hit of 1 at shortened time m+1); phase transport exp(2πip/(3·2^m))=exp(2πi/(3·2^m))ξ_{m+1}.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,252,commit="6f8f335b",dest=CF)
debt=C(S,"CY-DEBT","theorem","Integral-root counts satisfy I_m−I_{m−1}≤I_{m−2}; #roots of ternary debt d = Σ_t a_t C(m−t,d−1); E[s−d]≤1/2 hence E[d]≥m/2−1/2 for uniform primitive labels.",
 "ORIGINAL_PROVED","(Main XXIX local deduction)",CF,260,commit="6f8f335b",deps=[ci],dest=CF,
 limits="average over primitive labels; no statement about a selected orbit")
port=C(S,"CY-PORTS","theorem","Least-lift port swaps occur exactly at ℓ=m with count 1+Σ_{r≤m−2, r≡m (2)} I_r and at ℓ=m+1 with count I_{m+1}−1.",
 "ORIGINAL_PROVED","(sharpens DG-125)",CF,280,commit="6f8f335b",rechecked=True,
 notes_re="port_counts.py rerun from scratch copy: 147 events → 97 distinct pairs, matches",dest=CF)
dec=C(S,"DG-129","theorem","For odd h, word w of length p with s ones, Δ=2^p−h^s, B=c·w: the integer cokernel of the marked cycle matrix is cyclic of order |Δ| and the obstruction class of w has order q=|Δ|/gcd(Δ,B) (reduced denominator of x0=B/Δ); modular closing at odd L iff gcd(Δ,L)|B.",
 "ORIGINAL_PROVED","PROVED LOCAL (DG-129, Main XXIX reading)",CF,304,commit="774ec9a4",
 proof="cA=(Δ,0,…,0), c_{p−1}=2^{p−1} unit, |det A|=|Δ|.",
 rechecked=True,notes_re="examples: 00010011101 Δ=1805,B=5320, closes mod 95 not 361, seed 56/19; 0000011/0000101 → 160/119, 16/17; DG-130 correction 00011110111 (−136) vs 00001111111 (−32944/139); decoder_controls.py rerun OK",
 controls=["DG-130 correction: earlier period-seven examples both fractional"],dest=CF,
 audit="Reduced denominator of the periodic point = classical cycle equation (Böhm–Sontacchi/Steiner); cokernel packaging is a NEW_COMBINATION.")
rot=C(S,"DG-ROT","theorem","Rotation test: 2^k B(vu)−3^t B(uv)=Δ B(u); gcd(Δ,δ)=g·gcd(q,2^k−3^t) for trimmed signal difference δ; extra factor is 1 when |ks−pt|≤3.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,317,commit="a2ec0dce",rechecked=True,
 notes_re="block identity on 3000 random words p≤14; 00111 k=3 control (B 76→31, Δ=5): "+A7,dest=CF)
rep=C(S,"DG-REP","theorem","Replacing t of r copies of U by V of equal length/weight gives q(VU^{r−t})=(C/g_C)|H|/gcd(H,Z/g_C); if 8(r−1)≥11t then q>1.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,331,commit="a2ec0dce",rechecked=True,
 notes_re="101000/000011, r=2,t=1: δ=73=C, q=55 reproduced",dest=CF)
carry=C(S,"DG-CARRY","theorem","Period-sensitive carry bound q_C R ≥ H(d−1)+2Y and q_C R ≥ 2X+Y for d≥3 under injectivity of signals mod X.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,350,commit="a2ec0dce",controls=["X=2,Y=1,b=(0,1,3): injectivity dropped, q_C=1"],dest=CF,
 limits="applies to marked words with specified block decomposition; no aperiodic escape control")
apt=C(S,"DG-APERTURE","theorem","For a rational cycle with reduced denominator q, window denominators R_i(L)=q/gcd(q,2^L−3^{k_i}); at any nonperiod stride two adjacent windows have lcm(R_i,R_{i+1})=q; aligned clocks have Q_d determined by Q_1.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,375,commit="db75b485",rechecked=True,
 notes_re="00011110: Δ=175,B=520,q=35, L=3 windows give 5 and 7; 010100/001100 signals 14,20 defect 55",dest=CF,
 limits="denominator observer cannot see the q=1 integral case; aperiodic escape untouched")
wf=C(S,"MXXIX-WAVEFRONT","certificate","For n≥4: (1435243/2919041)(133/100)^{n−4} ≤ #S_n ≤ 2811436(267/200)^n, and log2(1.33)≤dim_H K≤log2(1.335) for the reverse binary history space.",
 "EXACT_FINITE_CERTIFICATE","Main XXIX · local theorem with a finite integer certificate",CF,417,commit="6f8f335b",
 proof="Periodic integer weights mod 3^10 verified on all lifts mod 3^11 (supermultiplicative/submultiplicative inequalities); mass distribution principle.",
 rechecked=True,notes_re="docs/integration/main_xxix/clock_weights.py copied to scratch and rerun: slacks 148869 and 67, constants match, 4/3 mutation rejected",
 dest=CF,audit="Certificate is a finite check of a universal inequality via periodicity (sound); dimension argument read, not re-derived in detail.")
part=C(S,"MXXIX-PARTITION","theorem","A schedule with log Q_H(e^{−1/X})=o(log^2 X) needs H ≥ (log X+log log X)/log(267/200)−O(1).",
 "ORIGINAL_PROVED","PROVED LOCAL (necessary resource bound)",CF,440,commit="6f8f335b",deps=[wf],dest=CF)
occ=C(S,"MXXIX-O1COND","theorem","If the O1 occupancy draft and its bridge hypotheses hold, liminf X^{-1}log Q_{H(X)}(e^{-1/X})=0 suffices for lane coverage.",
 "CONDITIONAL","Conditional strengthening",CF,451,commit="6f8f335b",hyp=["O1 occupancy draft (oily_macaroni_collatz/OCCUPANCY.md) + BRIDGE.md"],dest=CF)
om=C(S,"OM-D1-D4","theorem","For fixed x and a>1, the set of limits of pinned Green costs G_a(n) over terminating n converging to x in both 2- and 3-adic senses is exactly the interval [S_a(x),+∞], S_a(x)=Σ_j A_j(x)^a.",
 "UNCHECKED","research draft (DIAGONAL.md D1–D4)","research/2026-12-11/oily_macaroni_collatz/README.md",None,commit="277b6ce3",
 rechecked=True,notes_re="endpoint value S_2(1)=52/7 rechecked by geometric series; proof not read",level="read_statement",
 dest="research/2026-12-11/oily_macaroni_collatz/DIAGONAL.md")
omz=C(S,"OM-Z-T","theorem","Weighted inverse-tree coercivity: positive gap for unpinned weight n^{-b}, 0<b≤5/6 (finite integer certificates to 0.84/0.8875, local analytic argument across (0,1) in #883 Z1–6), zero spectral bottom at b=1.",
 "UNCHECKED","finite certificates + paper proof with named inputs (Tao Prop 1.14)",CF,232,commit="aff8716a",level="read_statement",
 limits="Large certificate vectors must be regenerated for independent verification (repo says so)",dest=CF)
omt7=C(S,"OM-T7","theorem","OM-T7 (labelled conjectural in #884) is given a paper proof in #883 via Tao Prop 1.14 (pullback L1 comparison Z26, pointwise Z25, Z27–30).",
 "CONDITIONAL","paper proof with named inputs",CF,240,commit="aff8716a",hyp=["Tao 2022 Proposition 1.14"],level="read_statement",
 audit="Imported Tao estimate is load-bearing; no formal verification.",dest=CF)
aff=C(S,"GA-38/RO-01","identity","On the parity cylinder of w (length m, s ones): 2^m T^m(x)=3^s x+P_w(3); r_w=−3^{−s}P_w(3) mod 2^m is a bijection words↔residues.",
 "CLASSICAL","PROVED LOCAL (classical conjugacy)",CF,509,commit="fbc98ac9",rechecked=True,
 notes_re="x∈[−500,500), m≤11 and bijection m≤9: "+A7,dest=CF,audit="Bernstein–Lagarias/Terras; credited.")
cheb=C(S,"GA-31-34","identity","F_n=∏_{j<n}T_{2^j}=U_{2^n−1}/2^n with F_n'(1)=(4^n−1)/3; G_n=∏T_{2^j}^{3^{n−1−j}} has degree 3^n−2^n and G_n'(1)=4^n−3^n; jet compiler G_{w,a}'(1)=P_w(a).",
 "NEW_COMBINATION","PROVED LOCAL",CF,517,commit="fbc98ac9",rechecked=True,
 notes_re="integer polynomial arithmetic n≤5 (product identity, degree, derivative): "+A7,
 controls=["GA-34 crucible: derivative gap does not certify capture (alternating words)"],dest=CF,
 audit="∏T_{2^j}=U_{2^n−1}/2^n is classical; Collatz jet packaging new to repo; exact representation, no dynamics content.")
fucc=C(S,"GA-40-42","construction","F_w=E_A^*M_cE_B (SUCC pushforward) and R_w=F_w^* (FUCC predecessor); seed-free bank P_m|x>=|T^m x>, ||P||=√2, P(|3>−|10>)=0; marked lift V_m isometry with J_m^2=−I.",
 "ORIGINAL_PROVED","PROVED LOCAL (representation, not speedup)",CF,526,commit="64ff5953",
 notes_re="||P||=√2 follows from each y having at most two T-preimages",dest=CF,
 audit="Representation of finite chronology; exponential bank; agreed not a speedup.")
boost=C(S,"GA-43-CX","counterexample","Negative rapidity η=s log3−m log2<0 is not integer descent: x=7, word 11101001 (m=8,s=5,c=347) has slope 243/256 but endpoint 8>7.",
 "ORIGINAL_PROVED","PROVED LOCAL; GA-43 boost is auxiliary 1+1 Lorentz-form algebra",CF,534,commit="64ff5953",rechecked=True,notes_re=A7,dest=CF,
 audit="Physics-facing label correctly downgraded: not a Lorentz spacetime.")
proj=C(S,"GA-44","theorem","Collatz ⇔ strong limit L_{≤T}→I−|1><1|; at fixed m admitted density 2^{−m}Σ_{3^s<2^m}C(m,s)→1.",
 "CLASSICAL","PROVED LOCAL equivalences; coverage OPEN",CF,542,commit="fbc98ac9",
 audit="Density part = classical Terras/Everett density-one stopping time; equivalence is a reformulation.",dest=CF)
ro3=C(S,"RO-03-05","theorem","Borel defect trichotomy (polynomial / rational nonpolynomial / natural boundary by Pólya–Carlson) and Collatz ⇔ liminf_{ρ↑1}A_+(ρ)=0 (trigamma-folded Abel observable); RO-04 survivor gap Σd_j ≥ (N−8L−6)/7.",
 "ORIGINAL_PROVED","PROVED LOCAL criteria; decay OPEN",CF,550,commit="33855c44",hyp=["Pólya–Carlson theorem (imported)"],
 level="read_statement",audit="Criteria equivalent to Collatz; finite Abel certificate below 1/14 is a semidecision procedure.",dest=CF)
fm=C(S,"RO-13-21","theorem","FM carrier log2 y_{j+1}−log2 y_j=α−a_j+log2(1+1/(3y_j)); tilted inverse pressure F(s)=3^{s−1}/(2^s−1) with F(1)=F(2)=1, F<1 on (1,2), min at s*=log2(α/(α−1))≈1.438.",
 "ORIGINAL_PROVED","PROVED LOCAL",CF,559,commit="33855c44",rechecked=True,notes_re="F(1)=F(2)=1, s*=1.43803, F(s*)=0.94650 (float, illustrative)",
 limits="reference contraction over the whole conductor, not a source-selected contraction",dest=CF)
ro22=C(S,"RO-22","theorem","Inverse-square reference law has TV distance to ternary Haar →1; per audit the bound is asymptotic only (negative for j≤17 reference, j≤69 conditional source).",
 "ORIGINAL_PROVED","PROVED, asymptotic; numerically unexercised",CF,574,commit="33855c44",level="read_statement",dest=CF)
ro23=C(S,"RO-23-AUDIT","no_go","RO-23 pressure gate is implied by the winding gate and filters nothing; Haar sparsity bound not below 1 until j=292 (H=63), j=455 (H=8191).",
 "ORIGINAL_PROVED","Necessary signature equivalent to the winding ledger (audit-corrected)",CF,579,commit="90b23321",level="read_statement",dest=CF)
ro24=C(S,"RO-24/XC-02","theorem","Monotone winding sieve: U_j(M) decreases to W_bad; XC-02: U_j(M)=V_j(M)+A_j exactly for M∈{3,5,7}, failing at M=9.",
 "ORIGINAL_PROVED","PROVED LOCAL; PROVED",CF,580,commit="a0ad78a7",level="read_statement",dest=CF)
xc03=C(S,"XC-03","theorem","V_j(3)→0 ⇔ W_bad=0 ⇔ every positive odd seed reaches 1; a bad seed of bit length b gives V_j(3)>(8/(3π²))4^{−b} for j≥max(1,b−1).",
 "ORIGINAL_PROVED","PROVED; BOUNDARY (criterion)",CF,581,commit="a0ad78a7",level="read_statement",dest=CF,
 audit="Criterion equivalent to Collatz; correctly labelled as not a reduction.")
cert=C(S,"RO24-UCJ4-CERT","certificate","Q_{8191,128}<0.000024787765 and W_bad<0.000013121757 (RO-20 weights).",
 "EXACT_FINITE_CERTIFICATE","PROVED-FINITE calibration",CF,588,commit="90b23321",level="read_statement",
 audit="Agreed with audit: no content beyond direct verification of odd x<8192.",dest=CF)
xc04=C(S,"XC-04","theorem","For positive odd seed and s>1, summable pressure along the orbit ⇔ orbit eventually periodic.",
 "ORIGINAL_PROVED","PROVED (criterion)",CF,589,commit="a0ad78a7",level="read_statement",dest=CF)
xcc1=C(S,"XC-C1","conjecture","lim_j 3^j A_j = 2/(3π²) ≈ 0.0675474557.",
 "CONJECTURE","CONJECTURE (CONDITIONAL on FSM_4 via XC-08; certified to j≤13)",CF,591,commit="a0ad78a7",level="read_statement",dest=CF)
fsm4=C(S,"FSM_4","conjecture","Unit-frequency Fourier decay of the radix-four law: max_{ξ unit}|ν̂_n(ξ)|→0 (ν_∞ Rajchman).",
 "CONJECTURE","OPEN",CF,592,commit="a0ad78a7",level="read_statement",dest=CF,
 audit="Settling FSM_4 decides XC-C1 only; does not move Collatz (frontier states this).")
E(xcc1,fsm4,"requires","XC-08",False)
xc14=C(S,"XC-14","refutation","Radix-four analogue of Tao Prop 1.14 is false: gap entropy (4/3)log4−log3≈0.7498<log3, so Osc_{m,n}(ν_n)→2 for m≤θn, θ<0.3175, ν_∞ singular.",
 "ORIGINAL_PROVED","PROVED (route REFUTED)",CF,593,commit="a0ad78a7",rechecked=True,notes_re="entropy 0.74978 < 1.09861 recomputed",level="read_statement",dest=CF)
coer=C(S,"XC-COERCIVE","no_go","Attempted coercive estimate fails: each link is an identity, a height-monotone constraint replenished by growth, or a source average.",
 "REFUTED","FAILED",CF,596,commit="a0ad78a7",level="read_statement",dest=CF)
anch=C(S,"NV-01","identity","Nonzero word anchor a=c/(A−B) is integral iff (A−B)|c; negative iff s/m>log2/log3; positive integer cycles need 1/2≤s/L<log2/log3.",
 "CLASSICAL","PROVED LOCAL",CF,600,commit="729f988f",rechecked=True,notes_re="negative cycles −1, −5(−7), −17 (7 odd states) and 5x+1 cycles {1,3},{13,33,83},{17,27,43} replayed",dest=CF)
sgn=C(S,"NV-08-10","theorem","2^L rational periodic points of T^L in Z_(2): N_L^+ + N_L^- = 2^L−1; Z_+Z_- = (1−z)/(1−2z); N_L^-/2^L ≤ (97/100)^L; C_+ ∈[0.14315769675226,0.14315769827449].",
 "ORIGINAL_PROVED","PROVED LOCAL on the rational carrier",CF,604,commit="729f988f",rechecked=True,
 notes_re="97/100 bound exact for L<120; C_+ float sum to L<700 = 0.143157698265 inside enclosure; product identity is immediate from N^++N^-=2^L−1",
 limits="counts rational periodic words, not integer cycles",dest=CF,
 audit="Z_+Z_- identity is trivial given the count; enclosure rechecked only in floating point.")
hur=C(S,"HURWITZ-DET","no_go","'Hurwitz detector' (den D_k = q^2 for fractional anchors) is an exact relabeling of integrality of c/(A−B); adds no discriminating power.",
 "ORIGINAL_PROVED","Exact relabeling of integrality (audit)",CF,603,commit="90b23321",dest=CF)
nvv=C(S,"NV-VERDICT","refutation","NEGATIVORUM 'moonshot SURVIVES' in strong form NOT SUPPORTED: listed items are sign-blind; route reduces to classical cycle equation.",
 "REFUTED","NOT SUPPORTED",CF,611,commit="90b23321",dest=CF)
prod=C(S,"GA-50-55","identity","Rails U_m−V_m=x; cycle quadratic D_m=r_m^2(y−1)(y−2); all-place product formula |D_m|_∞∏_p|D_m|_p=1.",
 "CLASSICAL","PROVED LOCAL",CF,612,commit="fbc98ac9",controls=["shuffled-rail control changes variance 1/4→25/36"],level="read_statement",dest=CF,
 audit="Product formula is classical; cannot close Collatz by itself (repo agrees).")
ucj=C(S,"UC-J1-J3","theorem","Moving-floor survivor mass of order H^{h−2}(1+log H)^{−3/2}, h=H_2(1/log2 3)≈0.950, and conditional pressure growth.",
 "CONDITIONAL","DISCLOSED, conditional input SV-1(4)",CF,627,commit="1a74ecea",hyp=["SV-1 (4) ballot estimate, sketched not replayed"],level="read_statement",dest=CF)
ua=C(S,"UA-05-06","theorem","Every parity quotient strongly connected (3x+1 and 5x+1); a source disconnected from 1 forces dipole cost ≥⌊(2M−1)/a⌋+1 at aperture M=2^m; rational brackets R_{m,K}/(1+η)≤R_m≤R_{m,K}.",
 "ORIGINAL_PROVED","DISCLOSED equivalent obstruction and finite certificate",CF,630,commit="1a74ecea",
 controls=["5x+1 cycle through 13 connected at every quotient; cost bound rejects it for M≥13"],level="read_statement",dest=CF)
cd=C(S,"CD-01-07","refutation","Uniform cross-grade rule density →1 while no bounded grammar closes; step 'density one ⇒ pointwise coverage' refuted.",
 "ORIGINAL_PROVED","PROVED LOCAL (refutes an inference)",CF,634,commit="b8216545",level="read_statement",dest=CF)
# RN
RN="research/2026-12-14/principia_renormalizationis/README.md"; RD="research/2026-12-14/principia_renormalizationis/CHEBYSHEV_SHADOW_DESCENT.md"
rn1=C(S,"RN-01","identity","Y(z)=(1+z)X(z)+1+(z−2)CARRY(z)=z^a U(z) for odd n (digit polynomials of n,3n+1,C(n)); power spectrum alone cannot recover a (n=1,5,21 all give U=1).",
 "ORIGINAL_PROVED","PROVED LOCAL",RN,None,commit="f69a4e3b",pr=930,dest=RN,audit="Elementary carry identity; evaluation at 2 is 3n+1=2^a C(n).")
rn2=C(S,"RN-02","lemma","Peeling R(n)=(n−1)/2 gives the sector map (k odd:(3k+1)/2; k≡0 mod 4: 3k/4; k≡2 mod 4: R(C(k/2))); R_d(T(n))=T(R_d(n)) for d<v2(n+1).",
 "CLASSICAL","PROVED LOCAL (recovery of classical restriction)",RN,None,commit="f69a4e3b",pr=930,
 controls=["n=5,k=2: R(C(5))=0 but T(2)=1","5n+1 breaks root-centered identity"],level="read_statement",dest=RN)
rn3=C(S,"RN-03","theorem","Maximal block: n=2^r q−1, s=v2(3^r q−1), parity word 1^r0^s, B(n)=(3^r q−1)/2^s=C^r(n); legal marked inverse q=(2^s m+1)/3^r iff 3^r|(2^s m+1).",
 "ORIGINAL_PROVED","PROVED LOCAL",RN,None,commit="f69a4e3b",pr=930,rechecked=True,notes_re="B(n)=C^r(n)=T^{r+s}(n) for odd n<20001; 31→121, 63 (r=6,s=3)→91",dest=RN,
 audit="Block decomposition is classical-elementary (runs of ones); 'convolution' language is a representation.")
rn4=C(S,"RN-04","lemma","If 3|q then n'=2^{r+1}(q/3)−1<n has the same block endpoint; a least bad seed has 3∤(n+1), so n≡3 or 7 mod 12.",
 "ORIGINAL_PROVED","PROVED LOCAL",RN,None,commit="f69a4e3b",pr=930,rechecked=True,notes_re="n=11 (r=2,q=3,s=1,m=13) and n'=7 (r=3,q=1,m=13) rechecked",dest=RN,
 audit="Mod-12 restriction for least counterexamples is classical folklore-level.")
rn6=C(S,"RN-06","refutation","Mersenne n=2^r−1 (odd r≥3) has s=1, B(n)=(3^r−1)/2>n and is its own minimal endpoint source F(n)=n: uniform one-block descent REFUTED; q=1 even r gives s=2+v2(r).",
 "ORIGINAL_PROVED","PROVED LOCAL; universal local descent REFUTED",RN,None,commit="f69a4e3b",pr=930,rechecked=True,
 notes_re="s=1 and B(n)>n for odd r<40; s=2+v2(r) for even r<40 (F(n)=n not rechecked)",dest=RN)
rn7=C(S,"RN-07","theorem","Under Haar on odd Z_2 the block pairs (r,s) are iid with P=2^{−r−s}; gain g=3^r/2^{r+s} has E[log2 g]=2log2(3/4)<0, E[g]=1, E[g²]=∞.",
 "CLASSICAL","PROVED LOCAL (reference only)",RN,None,commit="f69a4e3b",pr=930,notes_re="E[g]=Σ(3/4)^r·Σ(1/4)^s=3·(1/3)=1 by hand",
 limits="reference law, not the law along a selected integer",dest=RN)
rn68=C(S,"RN-68-69","theorem","With orientation-selected reference q(u)∈{4,1/3}, r=v2(u−4) or v2(3u−1): 2^{−r}/6≤δ≤(2/3)2^{−r} and (2/3)2^{−r}≤E(u)≤(8π/3)2^{−r}; u·E(u)≥2/9 unless u=4; hence inf_m T^{m−1}(n)|P_m(x_phase(n))| =0 iff n reaches 1, else ≥2/9.",
 "ORIGINAL_PROVED","PROVED LOCAL",RD,None,commit="70f82231",pr=930,
 limits="equivalence (criterion), not a bound making the infimum zero",dest=RD,audit="Read in full; trigonometric bounds not machine-rechecked.")
rn70=C(S,"RN-70","theorem","Exact shadow transport: T^r(u)=t+3^{⌊(r−1)/2⌋}k (u=4+2^r k) or t+3^{⌊r/2⌋}k (u=(1+2^r k)/3); local descent T^r(u)<u for even u with r≥2 and odd u with r=5 or r≥7; r≥6 fails at u=107 (T^6=137).",
 "ORIGINAL_PROVED","PROVED LOCAL",RD,None,commit="70f82231",pr=930,rechecked=True,notes_re="closed form vs direct iteration for all u<200000 (u≠4); descent claims; u=107 control: "+A7,dest=RD)
rn71=C(S,"RN-71","theorem","T^r(u)≤2+3u(√3/2)^r (r≥2), compression exponent γ=1−(log2 3)/2; if u=T^j(n)≠4, r≥2 and (n−2)^2 4^r>9u^2 3^r then T^{j+r}(n)<n.",
 "ORIGINAL_PROVED","PROVED LOCAL",RD,None,commit="70f82231",pr=930,deps=[rn70],rechecked=True,notes_re="gate soundness checked along all orbits of 3≤n<3000",dest=RD)
rn72=C(S,"RN-72","counterexample","Controls: false closure family u=(1+2^r k)/3 with E→0 but no capture; Mersenne 2^k−1 holds depth 2 for j≤k−3; 27 and 31 both hit u=2308 (r=8) → 244 >27,31: local descent ≠ source descent.",
 "ORIGINAL_PROVED","REFUTED (local-only inferences)",RD,None,commit="70f82231",pr=930,rechecked=True,notes_re="T^46(27)=T^43(31)=2308, v2(2304)=8, T^8(2308)=244",dest=RD)
E(rn72,rn71,"contradicts","local descent at 2308 is not source-below (RN-72)",True)
sx1=C(S,"SX-01","theorem","Exact-transport gate SX(n,u): T^r(u)<n (closed form) certifies T^{j+r}(n)<n for r≥1; it contains RN-71 (6) as a proper subset of its firing set (witness n=3,u=8).",
 "ORIGINAL_PROVED","PROVED LOCAL; strictly sharpens RN-71 (6)","research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md",None,commit="af1b2e90",pr=932,deps=[rn70,rn71],
 rechecked=True,notes_re="T^2(8)=2<3 by hand; dominance follows from RN-71 bound",dest="research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md",
 audit="Correct but immediate: the closed form is the exact orbit value, so 'SX fires' means exactly that the orbit at time j+r is below n.")
sx2=C(S,"SX-02","claim" if False else "certificate","Over odd seeds 3..500000: 10,566,359 deep events (r≥2): 89.22% source-below, 2.21% local-only, 8.57% no descent; repo reads the 2.21% as 'the quantitative core of the RN-73 wall'.",
 "COMPUTATIONAL_OBSERVATION","OBSERVED, range-bounded","research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md",None,commit="af1b2e90",pr=932,
 agrees=False,disagree="Interpretation overreaches: exact_gate_probe.py:101-131 walks each orbit to 1 and counts ALL deep events, including those after the orbit has already dropped below n (where source-below firing is automatic). The shares therefore do not measure the first-certificate (A.1) wall; a meaningful statistic is the first deep event before the stopping time.",
 level="read_full",dest="research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md (add caveat)")
a1=C(S,"A7-A1-EQUIV","theorem","Auditor derivation: the Main XXXI primary obligation A.1 ('for every n>2 some actual prefix satisfies exact capture or the source-below gate') is EQUIVALENT to the Collatz conjecture. (⇐) if n>2 reaches 1 its orbit passes 4 (exact capture); also the state 8 precedes 4 and T^2(8)=2<n. (⇒) gate soundness + strong induction (RN-71/SX-01).",
 "ORIGINAL_PROVED","OPEN (primary moonshot), stated as sufficient only","docs/integration/main_xxxi/FRONTIER.md",113,commit=SNAP,deps=[sx1,rn71],
 agrees=False,disagree="Repo lists A.1 as the next obligation and says it 'closes Collatz', but does not record the converse; A.1 as worded is a criterion equivalent to the conjecture, not a smaller rung. A genuine smaller rung must be a quantitative growth/deep-agreement estimate strictly weaker than finite stopping time for all n.",
 rechecked=True,notes_re="T preimages of 4 are {8}, of 2 are {4,1}, of 1 are {2,1/3}: for n≥3, n≠4 the orbit can only reach {1,2} via 8→4",
 dest="docs/COLLATZ_FRONTIER.md Main XXXI section + docs/integration/main_xxxi/FRONTIER.md A.1 (relabel as criterion)")
E(a1,sx1,"requires","FRONTIER.md:113",True); E(a1,S+":COLLATZ","equivalent_to","auditor proof",True)
or1=C(S,"OR-01","theorem","Actual shortcut segment with k odd inputs: x_n/x_0≤2^{2k−n}(5/6)^q; at central depth n=2k only seeds 1,2 fail to descend and x_{2k}≤(5/6)x_0 for x_0>2 (sharp: 6→3→5).",
 "ORIGINAL_PROVED","Disclosed / PROVED LOCAL","research/2026-12-14/principia_orbitarum/THEOREMS.md",28,commit="49251839",pr=929,rechecked=True,
 notes_re="x_{2k}≤(5/6)x_0 at every central time for 3≤x_0<3000 (n<200); 31 control: reaches 1 at n=67,k=39, surplus ≥1, never central",
 controls=["5/7 rational central cycle (1100)","5x+1: 3→8→4","3x+3: 3→6→3","31 never reaches its central line"],
 dest="research/2026-12-14/principia_orbitarum/THEOREMS.md",audit="Elementary (each odd step ratio ≤2 with equality only at 1); valid.")
or4=C(S,"OR-04","theorem","Tr(Π0 E_ℓ)=P_{n,k}/n = number of primitive positive integer cycles at (n,k), Π0 the diagonal projector 1_{D|c(w)}; P<n ⇒ P=0.",
 "NEW_COMBINATION","Disclosed / PROVED LOCAL","research/2026-12-14/principia_orbitarum/THEOREMS.md",203,commit="49251839",pr=929,rechecked=True,
 notes_re="countermodels rechecked: 19/5→31/5→49/5→76/5→38/5 cycle (k=3,n=5); word 110000 gives c=5, D=55, denominator 11",
 controls=["rank-one J/n commutes with rotation","19/5 five-state cycle"],dest="research/2026-12-14/principia_orbitarum/THEOREMS.md",
 audit="Projector packaging of the classical cycle equation D|c(w); no new cycle exclusion by itself.")
or5=C(S,"OR-05","theorem","Positive upper Christoffel (mechanical) words give integral periodic points only in the trivial family (high-cycle exclusion).",
 "REDISCOVERY","Disclosed / CLASSICAL RECOVERY (Knight 2026 credited)","research/2026-12-14/principia_orbitarum/CLAIMS.md",None,commit="49251839",pr=929,level="read_statement",
 dest="research/2026-12-14/principia_orbitarum/THEOREMS.md")
or6=C(S,"OR-06","theorem","Any nontrivial primitive positive cycle has minimum m≡7,11 mod 12, m≥7, L(n,k)=⌈(3^k−2^k)/D⌉≤m≤U(n,k); P^{nt}_{n,k}/n≤A(U)−A(L−1); candidate rows lie within O(log n) of the critical slope.",
 "ORIGINAL_PROVED","Disclosed / PROVED LOCAL; classical product-bound core","research/2026-12-14/principia_orbitarum/THEOREMS.md",313,commit="49251839",pr=929,rechecked=True,
 notes_re="L,U recomputed for (5,3),(8,5),(16,10),(27,17),(46,29),(65,41) exactly matching table; (8,5) candidates 19,23 descend",
 dest="research/2026-12-14/principia_orbitarum/THEOREMS.md",audit="Core inequality is Simons–de Weger style (credited). Selected-node table is not a cycle-search record.")
or7=C(S,"OR-07","obligation","Uniform cycle projector: Tr(Π0^{nt}E_ℓ)<1 for every admissible (n,k), i.e. no nontrivial positive cycle.",
 "CONJECTURE","OPEN","research/2026-12-14/principia_orbitarum/THEOREMS.md",425,commit="49251839",pr=929,deps=[or4,or6],dest=CF,
 audit="Equivalent to the classical no-nontrivial-cycle conjecture.")
d5=C(S,"DRCS-05","lemma","16^k | 3N+1 iff N ends in k hexadecimal digits 5; C^{4k}(N)=3A+1 there.",
 "CLASSICAL","PROVED (elementary)","research/2026-11-20/dual_radix_collatz_seam/CLAIM_LEDGER.md",None,commit="5085b558",level="read_statement",
 notes_re="−1/3=…5555 in Z_2 (hand)",dest="research/2026-11-20/dual_radix_collatz_seam/THEOREMS.md")
d11=C(S,"DRCS-11","no_go","Every continuous additive map Z_2→Z_3 vanishes.",
 "CLASSICAL","PROVED no-go","research/2026-11-20/dual_radix_collatz_seam/CLAIM_LEDGER.md",None,commit="5085b558",level="read_statement",
 dest="research/2026-11-20/dual_radix_collatz_seam/THEOREMS.md",audit="2^k→0 in Z_2 but stays a unit in Z_3.")
dcp=C(S,"DCP-01-03","identity","Bernstein–Lagarias parity conjugacy; 4-step shortcut Collatz on Z_2 conjugate to full 16-shift; mirror transports to Monks–Yazinski autoconjugacy; DCP-08 shortcuts to integer convergence REFUTED.",
 "CLASSICAL","CLASSICAL / DISCLOSED","research/2026-11-20/collatz_parity_dual_category/CLAIM_LEDGER.md",None,commit="9e3437b3",level="read_statement",
 dest="research/2026-11-20/collatz_parity_dual_category/THEOREMS.md")
col=C(S,"COLLATZ","conjecture","Every positive integer reaches 1 under T (no nontrivial positive cycle, no divergent orbit).",
 "CONJECTURE","OPEN",CF,692,commit=SNAP,dest=CF)
for x in [cp05,fo]: E(x,col,"supplies_bound_for","sufficiency reductions",True)
E(lane,col,"equivalent_to","via FO-01-04",True); E(xc03,col,"equivalent_to","XC-03",True); E(proj,col,"equivalent_to","GA-44",True)
E(ro3,col,"equivalent_to","RO-05 criterion",True); E(rn68,col,"equivalent_to","RN-69 inf criterion",True); E(or7,col,"specializes","cycle part",True)
E(rec,lane,"contradicts","one-step DG-101 induction cannot cover the lane",True); E(dep,rec,"generalizes","depth bound for arbitrary smaller z",True)
E(bud,dep,"specializes","budget defeat uses the depth construction",True); E(exc,dep,"requires","",True)
E(sx1,rn71,"generalizes","SX-01 dominance",True); E(rn71,rn70,"requires","",True); E(rn70,rn68,"requires","",True)
E(rn6,rn3,"requires","",True); E(rn4,rn3,"requires","",True)
E(or6,or4,"requires","",True); E(or5,or4,"supplies_bound_for","mechanical family",True)
E(dec,anch,"generalizes","obstruction group refines integrality",True); E(rot,dec,"requires","",True); E(rep,dec,"requires","",True); E(apt,dec,"requires","",True)
E(hur,anch,"equivalent_to","audit: relabeling",True); E(nvv,sgn,"requires","",True); E(cheb,aff,"implements","jet compiler of P_w",True); E(fucc,aff,"implements","",True)
E(boost,fucc,"contradicts","negative rapidity ≠ descent",True); E(xc14,fsm4,"suggests_connection","closes a route to FSM_4 without refuting it",True)
E(part,wf,"requires","",True); E(occ,part,"generalizes","conditional",False); E(ci,debt,"supplies_bound_for","",True); E(port,ci,"requires","",True)
E(sel,dio,"contradicts","selection control",True); E(fm,ro22,"suggests_connection","",True); E(ro24,xc03,"requires","",True); E(cert,ro24,"verifies","finite",True)
E(xc04,col,"specializes","divergence part per seed",True); E(ucj,xc03,"suggests_connection","UC-J4 fixed-floor estimate equivalent to Collatz",True)
E(cd,proj,"contradicts","density one does not give pointwise coverage",True); E(omt7,omz,"supplies_bound_for","",False)
E(rn2,rn4,"suggests_connection","both restrict least counterexample residues",True); E(rn7,rn6,"suggests_connection","reference drift vs pathwise Mersenne growth",True)
E(d5,dcp,"specializes","",True); E(d11,dcp,"suggests_connection","no continuous chart Z2→Z3",True)
E(sx2,a1,"suggests_connection","statistic does not measure A.1",False)
