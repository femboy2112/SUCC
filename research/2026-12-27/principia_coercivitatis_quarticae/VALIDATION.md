# Validation · December 27, 2026

Parent: remote 757457110f1c16fc24a16e255fead2949ce7b6e4 (draft #1147), tree 51852b88f8fcbb05f60b7a57daa3ebce1caaab35. Main ancestor 52ae61d28721afcf42dc6316aaab008d1ef2da91. New additive research only.

From repository root:

    python -m unittest discover -s tests -p 'test_principia_coercivitatis_quarticae.py'
    python -m unittest discover -s tests -p 'test_principia_quarticae_causalis.py'
    python research/2026-12-27/principia_coercivitatis_quarticae/probe.py
    python research/2026-12-27/principia_coercivitatis_quarticae/probe.py --full
    sha256sum -c research/2026-12-27/principia_coercivitatis_quarticae/SHA256SUMS
    python scripts/verify_provenance.py
    python scripts/observer_foundations_probe.py
    python scripts/ordinal_succ_report_probe.py
    python -m unittest discover -s tests -p 'test_*.py'

| Check | Result |
|---|---|
| Follow-up focused tests | PASS 7 tests: literal lift and budget, actual carry recovery, exact paid Talisman and Gamma, rank gates, inverse vs forward support, repeat debt and all-cut progression. |
| Parent focused tests | PASS 11 tests. |
| Short receipt regeneration | PASS, byte-identical. |
| Full pair table | PASS: 362404 ordered cases computed with repository pair_table(); exact counts agree with earlier separate pilot. The pilot and production share inverse logic, and the small complete forward enumeration is the independent comparator. |
| Required provenance | PASS, exit 0. |
| Required observer foundations | PASS, exit 0. |
| Required ordinal SUCC report | PASS, exit 0. |
| Whole repository discovery | INCOMPLETE: 180 s timeout exit 124, progress dots but no completed verdict. CI not claimed green. |

The first test of repeat debt with source 3 and word (1) exposed the missing terminal odd-bit cost. The correct exact formula uses v2(E)−1, not v2(E). The final focused tests include direct literal maximal repetition checks for a bank of seeds and words. Root exact fixed point remains a separate case.

Large source examples evaluate only exact birth formulas, not millions or larger numbers of BBP epochs. Actual Talisman replay in tests uses admitted small epochs, signed lanes, and a deeper modest bank. Pair receipt records finite necessary exclusions, not witnesses of an exceptional orbit. All geometry and occupation results use the hypotheses in the proofs, not fitted measurements. The previous draft remains unmerged. No source-global mathematical proof, CI success, or priority claim implied.
