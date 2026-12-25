# Validation record

Parent remote SHA 3252e40ffef8a65005be750c39c7420b06180f5f,
tree e910fa85f3257f891485c0449ef6d96096165adb (#1031).
Fetched exact parent and verified local-parent tree identity.
Read-only sources VS #1028 (8916c5144af764b545a80af71546ced086bc4a7d)
and IU #1030 (667bf4e9e0a641dfc585228dbd0c830daed3d0ea).
No imported code, formal archives or main modifications.

| Command / check | Actual outcome |
|---|---|
| python scripts/verify_provenance.py | PASS before and after; source provenance unchanged. |
| python scripts/observer_foundations_probe.py | PASS before and after. |
| python scripts/ordinal_succ_report_probe.py | PASS before and after. |
| timeout 150 python -m unittest discover -s tests -p 'test_*.py' | Parent baseline TIMEOUT exit 124; additive full run also TIMEOUT exit 124. Captured progress dots, no failure trace before cutoff. No full-suite pass claimed. The final aggregate-history control and receipt marks were separately rerun after the full run began. |
| python -m unittest discover -s tests -p 'test_principia_aperturae_causalis.py' | 12 PASS (final). |
| python -m unittest discover -s tests -p 'test_principia_cartographiae_adversariae.py' | 10 PASS. |
| python -m unittest discover -s tests -p 'test_principia_geometriae_ignoti.py' | 7 PASS. |
| python research/2026-12-24/principia_aperturae_causalis/probe.py | Exact raw JSON regenerated and compared byte-for-byte. |
| git diff --check | PASS. |
| Lean/lake | Not available; no formal-kernel claim. |

Separate encoder and decoder functions. Literal pole fractions
cross-checked against duck_bbp.forcing at t=1..256. Source-cut,
Gamma lanes and exact CRT arithmetic kept; actual selected finite
rational replay independent of decoder's input path. Exact
fixture odd anchor waits 12, 17, 21 outer ticks for k=1,2,3.
One-time anchor acquisition at j=19,26,32 respectively, with
801 subsequent selected pair-phase comparisons in the raw receipt,
plus disjoint k=4 holdout. Entire pair bank (including shallow pairs)
checked after bootstrap. The test-only early-column error bound
uses exact Bernoulli arithmetic. Grid partition and seam rank checked
exhaustively through h=3, directed missing-force and missing-deck
controls, raw-deck gauge alias, aggregate-history counterexample
(3,15) vs (4,-1), and random exact seam holdouts. Plateau j=34
with a four-digit tail delay pays the last missing horizontal digit.

Raw receipts include signed Gamma edge lanes, integer w, selected
raw p and omega, original integer deck and both CRT carries,
branch and wrap, exact odd and acquired binary residues, one-time
anchor word and unselected raw winding quotient, and source
completion interval. No phase randomness, numerical π input,
unknown phase assumed zero, or selected asymptotic inference.

Finite runs test the implementation and adversarial examples;
universal statements follow from the explicit algebra and interval
proofs under stated marked-interface assumptions.
