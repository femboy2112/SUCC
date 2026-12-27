# Validation

## Exact baseline / source boundary

CA #1123 head d51c8f513f4f6af1f0089200123dc7ab972b5f82 is the immutable base. Reused the byte-verified partial source mirror from the parent conversation. Direct clone previously failed SSL certificate validation; no TLS bypass or alternate unauthorized login. Parent's nine additions were verified against connector readback; all 65 read-only parent blobs match local Git blob hashes. Four read-only GF #1122 sister documents/module blobs checked independently at immutable 60868c626782de89023a93e02cce9f6e084178a8; no sister merge/import, no donor changes.

Final test commands on the verified partial mirror:
- GT test_principia_gaussianae_transportationis.py: 7 unittest methods PASS.
- FR test_principia_renormalizationis_fibonaccianae.py: 7 unittest methods PASS.
- CA test_principia_cordarum_arithmeticarum.py: 8 unittest methods PASS.
- DT test_principia_dimensionis_tertiae_decimae.py: 8 unittest methods PASS.

Method count is not assertion count. Initial ghost test-harness defects (omitted lambda and used vacuum instead of input ket in expected CAR) were corrected and all tests rerun. Operator proof and explicit domain hypotheses in README, rather than inferring identities from the finite tests.

## Deterministic probe

receipt.json regenerated twice, byte-identical. Counts:
- 60 vacuum central-cocycle tests (five pair ranks, twelve mode magnitudes), ghost and matter plus diagonal total.
- 192 fresh finite matter state/mode holdouts and 192 fresh ghost state/mode/weight holdouts, exact rational residual checks. Independent real positive/negative-mode split and direct normal-ordered implementation.
- 17,576 candidate signed periodic words through eight turns (complete at each n **for periodic words** by V<=2n); 31 actual loop words counting repetitions and rooted rotations. Not a global period bound or a discovery of new cycles.
- 256 fresh literal signed seed histories and complete signed payload and intermediate state replay.
- 20 actual word-sector anomaly vacuum-cocycle tests.
- 28 finite oriented coevaluation seam tests, including rank 13, tested boundary not hidden.
- 576 exact cyclotomic product combinations.
- 21 marked signed Gamma/Talisman tests with actual source row, full carry/root defect, signed q, endpoint, phase and debt lanes.

Separate focused tests include CCR/CAR, phase charge, marked event spoof/cross-world rejection, complete signed decks, equal-lift alias controls, rank-changing anomaly obstruction, fold inverse and same-source orientation seam. All arithmetic is exact. Read-only classical sources, domains and physical interpretation are explicitly separated from these finite verification receipts.

## Replay in a complete checkout

From root:
```sh
python -m unittest discover -s tests -p 'test_principia_gaussianae_transportationis.py'
python -m unittest discover -s tests -p 'test_principia_renormalizationis_fibonaccianae.py'
python -m unittest discover -s tests -p 'test_principia_cordarum_arithmeticarum.py'
python -m unittest discover -s tests -p 'test_principia_dimensionis_tertiae_decimae.py'
python research/2026-12-26/principia_dimensionis_tertiae_decimae/probe.py > /tmp/dim13-replay.json
cmp research/2026-12-26/principia_dimensionis_tertiae_decimae/receipt.json /tmp/dim13-replay.json
sha256sum -c research/2026-12-26/principia_dimensionis_tertiae_decimae/SHA256SUMS
```

AGENTS.md full recovery/verification gates (verify_provenance, full unittest discovery, observer_foundations_probe, ordinal_succ_report_probe), full generated catalog/registry and hosted CI are **UNVERIFIED** in this partial mirror. No change to core files, imported proofs, donor sources, canonical ledger, main, tags or releases. No integration-ready or physical-proof claim.
