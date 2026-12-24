import json
S="58fc90ef"
fe=[("docs/COLLATZ_FRONTIER.md","read_full"),("docs/EHHS_PONTIS_FRONTIER.md","read_full"),("docs/GEOMETRY_FRONTIER.md","read_full"),
("docs/integration/main_xxxi/FRONTIER.md","read_statement"),("research/2026-12-14/principia_renormalizationis/README.md","read_full"),
("research/2026-12-14/principia_renormalizationis/CHEBYSHEV_SHADOW_DESCENT.md","read_full"),("research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md","read_full"),
("research/2026-12-14/principia_synthesis_xxxi/exact_gate_probe.py","read_full"),("research/2026-12-14/principia_orbitarum/THEOREMS.md","read_full"),
("research/2026-12-14/principia_orbitarum/CLAIMS.md","read_full"),("research/2026-12-11/oily_macaroni_collatz/README.md","read_statement"),
("research/2026-11-20/dual_radix_collatz_seam/CLAIM_LEDGER.md","read_statement"),("research/2026-11-20/collatz_parity_dual_category/CLAIM_LEDGER.md","read_statement"),
("research/2026-12-14/principia_unitatis_cucc/GRAVITATIONAL_FLYWHEEL.md","read_statement"),("research/2026-10-12/HISTORICAL_GALILEO_LORENTZ_SUCC_TRANSITION.md","read_statement"),
("docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md","read_statement"),("docs/CLAIM_LEDGER.md","read_statement"),("research/2026-12-09/principia_potestatis/THEOREMS.md","read_statement"),
("docs/integration/main_xxix/clock_weights.py","machine_only"),("docs/integration/main_xxix/port_counts.py","machine_only"),("docs/integration/main_xxix/decoder_controls.py","machine_only"),
("AGENTS.md","read_full"),("docs/METHOD.md","read_full")]
files=[{"path":p,"commit":S,"level":l} for p,l in fe]
side=[("35a7ce61","observational_succ/abc_decomposition.py"),("35a7ce61","research/2026-10-20/ABC_CORRELATION_FRONTIER.md"),("35a7ce61","tests/test_abc_decomposition.py"),
("cae35ef9","observational_succ/operator_space_dict.py"),("cae35ef9","research/2026-10-20/OPERATOR_SPACE_RECONCILIATION.md"),("cae35ef9","tests/test_operator_space_dict.py"),
("4862a913","observational_succ/goldbach_circle.py"),("4862a913","research/2026-10-20/GOLDBACH_MAJOR_ARCS.md"),("4862a913","tests/test_goldbach_circle.py"),
("c8fc7ad9",".github/workflows/mathlib_bridge.yml"),("c8fc7ad9","formal/mathlib_bridge/axiom_audit.json"),("c8fc7ad9","formal/mathlib_bridge/controls/WrongSource.lean"),("c8fc7ad9","research/2026-10-20/MATHLIB_BRIDGE_CI.md"),
("343f95e5","research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md"),("fa498a61","research/2026-10-13/F48/F48_VALIDATION_MATRIX.md"),("fa498a61","research/2026-10-13/SWARM_ATLAS/registry.json"),
("fa498a61","research/2026-10-13/SWARM_ATLAS/receipts/eighth_child_checkpoint_push.json"),("fa498a61","research/2026-10-13/SWARM_ATLAS/receipts/eighth_child_ci_cancel.json"),("fa498a61","research/2026-10-13/SWARM_ATLAS/receipts/final_cheap_required_validation.json"),
("1e58c623","scripts/bbp_minimal_path_probe.py"),("1e58c623",".github/workflows/bbp-minimal-path.yml"),("1d5df450","scripts/mobius_matrix_probe.py"),("6283ff68","docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md")]
lv={"research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.md":"read_statement","docs/FRAMEWORK_CONSOLIDATION_MANIFEST.md":"read_statement"}
for c,p in side: files.append({"path":p,"commit":c,"level":lv.get(p,"read_full" if not p.endswith('.json') else "read_statement")})
files.append({"path":"research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.json","commit":"343f95e5","level":"machine_only"})
ne=[
("research/2026-12-11/oily_macaroni_collatz/*.md (35 files, ~5500 lines) except README","only README + frontier summaries read; D1–4, Z/OM, SC, U4, F1–F3, SV-1 proofs not audited"),
("research/2026-12-11/oily_macaroni_collatz_moonshot/*","only via frontier reconciliation; large certificate vectors not regenerated"),
("research/2026-12-12/principia_diagonalis/*, principia_foliorum, principia_completionis, principia_diodorum, principia_daemonis, principia_activationis_foliorum, principia_lexicographiae, principia_debiti","donor manuscripts read only through COLLATZ_FRONTIER's reconciled proofs"),
("research/2026-12-13/principia_gandalf/*, principia_negativorum/*, principia_rotationis_collatz/*, principia_modulationis/*","statement level via frontier; GA-31/32 identities machine-rechecked only"),
("research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md and pontis/MANUSCRIPT.md","statement level via frontier tables; XC/XP proofs not read"),
("research/2026-12-14/principia_renormalizationis RN-09..67 (RECIPROCAL_CLOCKS, PHASE_TRANSITION, TERNARY_ROOTS, BLOCK_ROOT_COMPILER, SIGNED_PHASE_COUPLING, GAMMA_SEAM_ACTION, VIRTUAL_ACTIVATION_FIELD, ADELIC_BOUNDARY, CYCLOTOMIC_BOUNDARY_RESOLUTION, CHEBYSHEV_BOUNDARY_CAPTURE)","not read (README summaries only); time budget"),
("research/2026-12-14/principia_unitatis_cucc/* (NS, UR, FW except FW-06/07 excerpts, UL, UT, QI, RE, COLLATZ, OBJECTIVE_ALGEBRA)","statement level via EHHS frontier; proofs not audited"),
("research/2026-12-12/principia_quadraturae/* (PH, EP, RP, PC, HM, BR, CD, R4)","statement level via EHHS/Collatz frontiers"),
("research/2026-12-13/principia_pontis_dynamica/*","statement level via EHHS frontier"),
("research/2026-12-14/principia_pontis_ex_cucc/THEOREMS.md (PX/IF/VA)","Main XXXI summary only"),
("research/2026-12-09/* (~65 principia packets incl. holographiae, relativitatis, causalis, noetheriana, pontis, coniunctionis, intertextus)","physics-facing donor packets not individually read; only those routed through GEOMETRY_FRONTIER/EHHS frontier are represented"),
("research/2026-12-11/principia_* geometry donors (connectivitatis, coniunctionis, caloris, curvaturae, incertitudinis, angustiae, etc.)","read only through GEOMETRY_FRONTIER §§1–5 table"),
("research/2026-10-12/COVARIANT_PERCEPTUAL_MOMENTUM_AND_CAUSAL_DESCENT.md, research/2026-10-11/TWIN_OBSERVER_FIELD_INVARIANCE.md, research/2026-10-19/*ACQUISITION*","ledger rows only (O397–O409); bodies not read"),
("information-acquisition / observer work (docs/OBSERVER_PROOF_ACCESS.md, CARRY_SAFE_OBSERVER_DOSSIER.md, CLAIM_SUPPLEMENT_*OBSERVER*, research/*observer*)","not examined; outside time budget — recommend separate pass"),
("gauge-matter / particle / arithmetic chemistry models","only POTESTATIS PO-05/06 and PHYSICS_DICTIONARY grep hits; no dedicated 'arithmetic chemistry' packet found by grep beyond research/2026-10-13/EMPIRICAL_CARRIER_RECONSTRUCTION.md (not read)"),
("docs/integration/main_xxx/CLAIM_AUDIT.md","used only as cited by the frontiers"),
("research/2026-10-20/ACADEMIC_VII_ABC_REVIEW.md, ACADEMIC_VII_OPERATOR_AUDIT.md","main-side superseding audits referenced in banners; not read (outside A7 scope)"),
("research/2026-10-13/SWARM_ATLAS/comparisons/FULL_RECONCILIATION.json and _probe.py","not executed/inspected line by line")]
cov={"files_examined":files,"not_examined":[{"path":p,"reason":r} for p,r in ne],
"notes":"A7 (scope A: Collatz + EHHS/physics-facing at main 58fc90ef; scope B: listed side commits). Load-bearing identities rechecked with exact Python in /home/claude/scratch/A7 (c1–c9, run/). numpy unavailable: GEOMETRY_FRONTIER numpy control and SC-03 only float-sanity-checked in pure Python. No repo or worktree writes."}
json.dump(cov,open('/mnt/project-files/bibliotheca/work/A7/coverage.json','w'),indent=1,ensure_ascii=False)
print(len(files),len(ne))
