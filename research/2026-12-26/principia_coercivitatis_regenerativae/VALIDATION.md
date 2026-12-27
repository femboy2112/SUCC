# Evidence and provenance

2026-12-26 Eastern. User's Operation Macaroni Press supplied the relaxed
score, carry requirement and virtual support hypothesis. Direct parent
#1110 at 17e3127b66417c38235a58d7a53795f82e195307, tree
fa34172e2d8d675e1672a09983f5a432ca54c9da. The head/base table in
sources.json and git object list in source-blobs.txt cover all 19
consulted drafts. Separate stacks are read-only. Only the PCC chain
on #1110 is imported here. OM-S5 and #1104 CR-05 already give fixed
word shadows, #1107 PCP-01 gives the chronological product, #1110
PCC-2..6 supply the tie, projection, and seam baselines. Claims are
relative to these sources, with no literature priority claim.

From repository root (Python 3.12.16, no optimization):

    d=research/2026-12-26/principia_coercivitatis_regenerativae
    python "$d/probe.py" | cmp - "$d/receipt.json"
    python -m unittest discover -s tests -p test_principia_coercivitatis_regenerativae.py
    python -m unittest discover -s tests -p test_principia_couplationis_cyclotomicae.py

12 packet and 15 parent tests passed. Baseline provenance, ordinal and
foundations scripts exited zero. Full discovery was launched during
development and is reported separately in the synthesis. No CI claim.
Initial tests mistakenly treated an even halving input as requiring the
odd cutoff and counted the first odd state twice for even seeds. Both
were corrected before validation.

The receipt includes 4,096 consecutive odd seeds and 256 new 173-bit
holdouts, 477 ties and 1,696 matched edges. The triple bank has 450
positive lifts including seeded mixed-template holdouts. No zero
determinants observed. The zero branch is proved by algebra, not
discarded by sampling. Ordered path hashes summarize regenerated
banks. Full core paths, splice tapes and selected raw witnesses are
retained. Replay uses literal shortened steps versus valuation and
affine formulas. Shared inputs and parent library are dependencies.
No test here witnesses universal descent or unlimited recharge.
