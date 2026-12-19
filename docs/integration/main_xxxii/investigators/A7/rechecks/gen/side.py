from base import *
S="side-branches"
s1=C(S,"ABC-DEC-01@35a7ce61","identity","ris(n) decomposes exactly over prime-power exponent layers; side commit calls this the eps0=0 specialisation of BBLT Lemma 2.2.",
 "CLASSICAL","(side) PROVED; main: ordinary truncation, NOT BBLT Lemma 2.2","observational_succ/abc_decomposition.py",8,commit="35a7ce61",branch="(unreachable side commit)",domain="positive integers",
 agrees=False,disagree="Side text misattributes an elementary factorization to BBLT Lemma 2.2; main (a104ae90→950e2aaf) corrects and renames to truncate_exponent_layers with deprecated alias; n=256,d=4 gives tail 256 > n^{1/d}.",
 rechecked=True,notes_re="side file byte-identical to a104ae90 integration copy; diff vs main reviewed",dest="main version (supersede side)",level="read_full")
s2=C(S,"ABC-DEC-03@35a7ce61","no_go","Side: passing t=1/2 in the ris-moment S_t requires Fourier/geometry-of-numbers machinery (BBLT Prop 3.1/4.1); diagonal Cauchy–Schwarz stops at t<1/2.",
 "REFUTED","(side) machinery boundary; main: class-wide barrier REFUTED by CLOUD-ABC-01/05 (0≤t<2/3)","observational_succ/abc_decomposition.py",50,commit="35a7ce61",branch="(unreachable side commit)",domain="abc moment S_t(X)",
 agrees=True,disagree="",rechecked=False,notes_re="receipt is main's CLOUD-ABC-01/05 paper proof (research/2026-10-20/ACADEMIC_VII_ABC_REVIEW.md), not re-verified by A7",
 dest="supersede by main",level="read_full",audit="Method-limited statement (diagonal t<1/2) survives; class-wide necessity is the refuted part.")
s3=C(S,"OPS-R3@cae35ef9","counterexample","M=[[2,0,1],[0,1,0],[1,0,1/10]] has positive absolute surrogate but witness v=(1,0,−10) gives vᵀMv=−8 (M not PSD): K-relative gap misread as absolute flips the Schur sign.",
 "ORIGINAL_PROVED","(side=integrated 5e02e555) PROVED LOCAL; main adds correction banner: fixed-interval no-gap inference refuted by Γ0≥3I","research/2026-10-20/OPERATOR_SPACE_RECONCILIATION.md",None,commit="cae35ef9",branch="(unreachable side commit)",domain="finite symmetric matrices",
 rechecked=True,notes_re="vᵀMv=2−20+10=−8; note the Schur complement of the leading 2×2 block is 1/10−1/2=−2/5, so the commit message's 'true Schur [−8]' labels the quadratic-form value",dest="main version",
 audit="Side files byte-identical to 5e02e555; main adds status banner only.")
s4=C(S,"GC-03@4862a913","identity","For even N and P≥ largest prime factor of N: ∏_{p≤P}S_p(N)=2T(P)∏_{p|N,p odd}(p−1)/(p−2), T(P)=∏_{2<p≤P}(1−1/(p−1)²); tail ≤1/(P−2).",
 "CLASSICAL","CLASSICAL; PROVED LOCAL (exact)","observational_succ/goldbach_circle.py",None,commit="4862a913",branch="(unreachable side commit)",domain="Hardy–Littlewood singular series",
 agrees=True,rechecked=True,notes_re="local factor identity (1−1/(p−1)²)(p−1)/(p−2)=p/(p−1) by hand. Side code bug: at P=2 it raises to 3, silently multiplying by 3/4; side docstring says 2C2 recovered only in a limit, main corrects: exactly when N is a power of 2",
 dest="main version (supersede)",level="read_full")
s5=C(S,"MSB@c8fc7ad9","certificate","Mason–Stothers mathlib bridge CI pin: four theorems unchanged; #print axioms = [propext, Classical.choice, Quot.sound]; WrongSource control.",
 "UNCHECKED","(side) receipt; main has rewritten workflow (60 lines) and corrected WrongSource comment","formal/mathlib_bridge/controls/WrongSource.lean",13,commit="c8fc7ad9",branch="(unreachable side commit)",domain="Lean 4.14 / mathlib",
 agrees=True,notes_re="Lean not run by A7. Side comment arithmetic wrong ('0+2=2 ≤ deg rad = 1' for A=X,B=1,C=X+1); main has '1+2=3 ≤ deg rad = 2' (rad(X(X+1)) has degree 2)",
 dest="main version",level="read_full")
s6=C(S,"KAN-TAG@343f95e5","theorem","For finite P and finite J, forgetting provenance tags U: FinSet/P→FinSet satisfies U(colim F)≅colim(UF) and U Lan_K F≅Lan_K(UF); for nonempty connected J the canonical map χ: U(lim F)→lim(UF) is bijective; disconnected two-tag counterexample (tagged product empty, untagged has one pair); empty diagram: χ=P→1, iso iff |P|=1.",
 "CLASSICAL","CLASSICAL / PROVED LOCAL comparison derivation, awaiting principal acceptance","research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md",None,commit="343f95e5",branch="origin/research/swm-parallel-audit-2026-10-13",domain="finite slice categories",
 rechecked=True,notes_re="counterexample and empty case checked by hand; connected-limit clause = Mathlib Over.createsLimitsOfShapeForgetOfIsConnected (cited)",
 dest="research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md (restore; main README.md:23 already links it)",level="read_full",
 audit="ABSENT from main although research/2026-10-13/SWARM_ATLAS/README.md:23 links to it (dangling link).")
s7=C(S,"E40-DELAY@343f95e5","identity","T=diag(1,2), b=(1,1), C=(α,1−α): G_1(s)=sG_0(s)−1, regular zero of G_0 at s=1+α where G_1=−1 (no common delayed blackout).",
 "CLASSICAL","PROVED LOCAL transfer identity","research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md",None,commit="343f95e5",branch="origin/research/swm-parallel-audit-2026-10-13",domain="finite LTI transfer functions",
 rechecked=True,notes_re="exact fractions α∈{1/2,1/3,2/7}",dest="restore with FULL_RECONCILIATION.md",level="read_full")
s8=C(S,"E38-COMPOSE@343f95e5","counterexample","All-one amplitude tape and its n=6 sign mutant have identical squared-amplitude covariances but b(6)=a(6)−a(2)a(3) is 0 vs −2: no universal covariance-only reconstruction of the completed form.",
 "ORIGINAL_PROVED","scoped consequence of PR49 E38.1","research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md",None,commit="343f95e5",branch="origin/research/swm-parallel-audit-2026-10-13",domain="formal Dirichlet tapes",
 rechecked=True,notes_re="hand",dest="restore with FULL_RECONCILIATION.md",level="read_full")
s9=C(S,"PARK@fa498a61","construction","Parked WIP: registry owner/timestamp-note fields, F48 matrix footer 'pending'→'accepted', three operational receipts (push, CI cancel, cheap validation).",
 "UNCHECKED","parked, not merged","research/2026-10-13/F48/F48_VALIDATION_MATRIX.md",None,commit="fa498a61",branch="(parked)",domain="metadata",
 level="read_full",dest="archive (optionally apply the one-line footer fix, which FULL_RECONCILIATION notes as a metadata mismatch)",audit="No mathematical content; registry 'owner' adds local filesystem paths.")
s10=C(S,"BBP-PROBE@1e58c623","construction","scripts/bbp_minimal_path_probe.py and .github/workflows/bbp-minimal-path.yml (births/Galois family, #261).",
 "UNCHECKED","collision-resolved at 9d0b2d02","scripts/bbp_minimal_path_probe.py",None,commit="1e58c623",domain="BBP probe code",
 rechecked=True,notes_re="survives as scripts/bbp_minimal_path_births_probe.py (only import path changed, 2 diff lines) and .github/workflows/bbp-minimal-path-births.yml (path renames)",
 dest="no action (supersede by renamed survivors)",level="read_full")
s11=C(S,"MOBIUS-PROBE@1d5df450","construction","scripts/mobius_matrix_probe.py (#299 signed empirical-contrast engine probe).",
 "UNCHECKED","collision-resolved at 7bf1ccb8 (relocated)","scripts/mobius_matrix_probe.py",None,commit="1d5df450",domain="probe code",
 rechecked=True,notes_re="survives as scripts/mobius_signed_contrasts_probe.py (6 diff lines, module rename); engine byte-identical as observational_succ/mobius_signed_contrasts.py",
 dest="no action",level="read_full")
s12=C(S,"CONSOLIDATION@6283ff68","construction","Framework consolidation manifest: tiering of 646 observational_succ modules (CORE≈8, PRIMITIVE≈15, RESEARCH≈640), duplication clusters, consolidation path; certifies no mathematics. Records that duck_bbp single-fraction forcing (120n²−89n+16)/((2n−1)(4n−1)(8n−7)(8n−3)) equals the four-pole r(n).",
 "UNCHECKED","code-structure audit; dropped from main by 5fd31c07","docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md",None,commit="6283ff68",branch="origin/research/ravel-consolidation-manifest-2026-10-28",domain="code structure",
 rechecked=True,notes_re="single-fraction identity verified for n<200 with Fractions",dest="archive (or transcribe to docs/archive with provenance if a refactor is planned; counts are stale)",level="read_full")
E(s6,s7,"suggests_connection","same reconciliation document",True); E(s3,s2,"suggests_connection","both pf3 lanes",False)
