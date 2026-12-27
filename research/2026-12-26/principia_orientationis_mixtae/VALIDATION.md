# Reproducibility and scope
- Parent RT #1128 at 9379c0683f50ddc54f5e7363f2545269dae5dad8; local equivalent c15bdab77a245b69227586cf3e7b3e68a9a409c0. 29 controlling source blobs matched exact remote parent by git hash-object. As in RT, connector used for publication (prior direct Git TLS certificate failure; no bypass).
- OM 8 unittest methods PASS; RT 9 parent methods PASS (17 total focused methods). Exact integer group-ring reduction at each of 143 residues for each orbit, exact primitive sums for prime powers, retained phase and carry aliases, 64 dyadic kick checks, source aperture and mark mutation tests, independent actual PP cylinder counts and positive/negative descent controls.
- `probe.py` executed twice, byte-identical canonical receipt SHA256 28efd1f12cf2c64a5751b8f9debe7ea964a1668ce52ee53a8ec8220c2334aae2. 54 prime-power exact checks, 286 mixed energy checks, 384 positive odd seed holdouts, 5,058 literal turns, 263 first-descent gate certificates, **0 core-entry certificates on those short random prefixes**; dedicated positive control 13->5->1->1 certifies core entry. 64 Gamma/Talisman histories, 48 oscillator checks, 20,992 total independent odd-seed enumerations in the three finite windows; 5 exact clipped-class distributions. No extrapolation from the observed certificate count.
- All-ones above-core controls with n=3,8,16,32 retain E=21n and fail the certificate. Primitive aggregated sign aliases K=2,-60 tested across 16 prime-power depth pairs and derived for ALL depths. The same marked false-positive check must be made with raw carry and aperture, not solely the phase.
- `python scripts/verify_provenance.py` PASS (72 source items).
- `python scripts/observer_foundations_probe.py` PASS (exit 0; original open statuses unchanged).
- `python scripts/ordinal_succ_report_probe.py` PASS (exit 0; original open statuses unchanged).
- `python -m unittest discover -s tests -p 'test_*.py'` inherited repository-wide run timed out at 90 seconds (exit 124); **UNVERIFIED**, no claim of CI or full-suite success. The final OM and parent RT tests ran separately and passed.

Replay from repository root:
```sh
python -m unittest discover -s tests -p test_principia_orientationis_mixtae.py
python -m unittest discover -s tests -p test_principia_reciprocitatis_talismanis.py
python research/2026-12-26/principia_orientationis_mixtae/probe.py
sha256sum -c research/2026-12-26/principia_orientationis_mixtae/SHA256SUMS
```
Mathematical claims in README are proved for their declared scopes or explicitly conditional; numerical or finite computations are receipts, not universal proofs.
