# Validation record

Parent SHA 994c93f38714582482b9338c780f06d8dffb51f6, tree
dc49d0c1f9d4cafd1c1a11ed3e5deb380239066f (#1029).
Research branch isolated from main. No changes to imported source.

Commands actually executed in the isolated checkout:

| Check | Result |
|---|---|
| python scripts/verify_provenance.py | PASS before and after; 72 items, 17 byte-identical archives, 55 namespace migrations. |
| python scripts/observer_foundations_probe.py | PASS before and after; does not promote RH or physical conclusions. |
| python scripts/ordinal_succ_report_probe.py | PASS before and after. |
| timeout 150 python -m unittest discover -s tests -p 'test_*.py' | Parent baseline TIMEOUT (exit 124); additive version with initial eight new tests also TIMEOUT (exit 124). No full-suite pass claimed. No failure trace in either captured progress log; tests were still running. Final ten targeted tests run separately after adding mixed-axis and plateau controls. |
| python -m unittest discover -s tests -p 'test_principia_geometriae_ignoti.py' | 7 PASS at final check. |
| python -m unittest discover -s tests -p 'test_principia_cartographiae_adversariae.py' | 10 PASS at final check (includes holdouts beyond receipt ranges). |
| python research/2026-12-24/principia_cartographiae_adversariae/probe.py | Exact JSON receipt generated and replay compared byte-for-byte. |
| git diff --check | PASS. |
| Lean/lake | Not available in environment; no Lean claim. |

Controls: exact geometry N=2..7; all blind words through length 7 at N=2,
independent combinatorial word count at N=2,3; full-scan held-out randomized
legal scrambles up to N=9 including six-colour (not unique-label) signals.
Mixed axis/sign fresh interior words exhaustively 4,16,64,256 for N=3..6,
plus held-out N=7,8,11,16. Forgetting mutation deliberately never reveals.
Different blind words yield equal reports and complete current marked
state. Native reference clock checked via exact combined odd-denominator
series vs literal four-pole recurrence, all offsets in R=3,4,40,48,96
plus disjoint holdouts; stride mutation loses half the labels. Exact
GI rational plateau tests k=1,2,3 through row 512 and k=4 holdout through
1024, including first full-rank times at 4- and 8-bit initial debt.
No finite check certifies the universal or asymptotic claims: the
manuscript supplies proofs relative to declared hypotheses.

No claim of an efficient or physically executed cube solve; full
reconstruction is actually simulated and finite solve follows by
group reachability. No physical EHHS, π normality, RH or Collatz result.
