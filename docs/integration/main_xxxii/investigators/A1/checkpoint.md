# A1 checkpoint
Workflow: per-packet claim modules in /home/claude/scratch/A1/claims/p_NN_*.py; build with `python3 /home/claude/scratch/A1/mk.py` -> writes claims.jsonl/edges.jsonl. Rechecks in /home/claude/scratch/A1/rechecks/. lib.py = exact inertia/det.
Prefix scans: scratch/A1/main_bare_prefixes.txt, main_research_prefixes.json.
Done packets:
- [x] assimilatio_frobenii (AF, 10 claims, 3 rechecked)
- [x] frobenii_scaling_site (FS, 11 claims)
- [x] observatoris_volumetrici (VO, 11 claims; rechecks/weil.py generic Weil evaluator)
- [x] causalis_variationalis (CV, 7 claims; CV-06 float Galerkin recheck)
- [x] activationis_multiclock (AM, 6 claims; am5.py float Schur recheck)
- [x] renormalisationis_multiclock (RM, 8 claims; rm.py)
- [x] hodge_paritatis (HP, 8 claims)
- [x] pisot_adelici (PA, 7 claims; PA collides with main acuum PA-04 cited by AF/FS on same branch)
- [x] stress_transport (IT, 8 claims; depends on unmerged #933 OB-45/58)
- [x] routing_rigidity (RR, 8 claims; RR-04 measure rigidity notable)
- [x] rigiditatis_adjunctae (AR-01..08, 9 claims; shared #934/#935)
- [x] triadis_adjoint (TF, 8 claims, #934 tail only)
- [x] triadis_adjunctae (TA, 7 claims, #935)
- [x] filorum_causalium (CRST, 9 claims, #934 tail; mostly classical string theory)
- [x] numerorum_causalium (NC, 9 claims, #934 tail)
- [x] periodi_causalis (PC, 9 claims, #934 tail)
- [x] campi_virtualis (CVF, 9 claims, #934 tail)
- [x] automatorum_causalium (HA, 9 claims, #934 tail)
- [x] memoriae_causalis (HM, 9 claims, #934 tail)
- [x] metricae_causalis (CM, 10 claims, #934 tail). #934 DONE (20 packets incl rigiditatis_adjunctae)
- [x] texturae_arithmeticae (TEX, 7 claims, #936)
KEY FINDING (a): stack packets depend on #934-tail by pinned GitHub URLs: campi_gaussiani (#937) -> TF/CRST @3157ae35; quanti_causalis (#942), rigiditatis_reciprocae (#943), tenacitatis (#945) -> PC/CM @40399ba0; tenacitatis -> grammatica @677b123a (#944). These targets are absent from tip973 tree.
- [x] campi_gaussiani (GCF, 7 claims, #937)
- [x] transportus_weil_bbp (WBT, 10 claims, #938)
- [x] fibri_nullius (HNR, 8 claims, #939; shell theorem verified B<=64)
- [x] rigiditatis_transversae (TR, 8 claims, #940)
- [x] actionis_stressus (AS, 9 claims, #941)
- [x] quanti_causalis (AQ, 7 claims, #942; depends on tail PC/CM)
- [x] rigiditatis_reciprocae (RS, 8 claims, #943)
- [x] tenacitatis (TD, 7 claims, #945)
- [x] grammatica (GRAT, 16 claims, #944)
- [x] coverage.json written (36 examined entries, 141 not_examined with reasons)
- [x] report.md written
STATUS: COMPLETE (30 packets, 259 claims, 126 edges, 97 rechecked). Only remaining action: handback.
