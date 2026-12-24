# Validation receipt

Base main at 58fc90ef24ef75d0dd070b023979db06a1524b5d, clean shallow local checkout, non-main research branch. No modified imported artifacts. Python 3.12.16, standard library only for packet code. Exact arithmetic; no zeta zero coordinates, no floating-point certificates.

Run:

```sh
python research/2026-12-16/principia_assimilatio_frobenii/probe.py > /tmp/frobenii.json
diff -u research/2026-12-16/principia_assimilatio_frobenii/probe.json /tmp/frobenii.json
python -m unittest discover -s tests -p 'test_assimilatio_frobenii.py'
```

Observed: probe exit 0; four packet regression tests passed. Exact field enumerations over three smooth curves:
- q=5, g=1, N_1..4 = 8,32,104,640, reconstructed from N_1 then three holdout predictions, Gram inertia (2,0,0).
- q=5, g=2, N_1..4 = 5,25,110,705, reconstructed from first two then two holdouts, Gram inertia (4,0,0).
- q=7, g=2, N_1..4 = 11,61,344,2425, same protocol, Gram inertia (4,0,0).
- Each graph shift reconstructed from raw Gram contacts satisfies A^T B A=q B exactly. Repeated pure polynomial: inertia (2,0,2) and rank-two shift.
- 625 reciprocal polynomial stress cases, each matched exact inertia formula; additional complex off-circle quartet and repeated quartet check (2,2,0) and (2,2,4).
- Fake q=16 actual periodic source: first 20 counts/Möbius primitive counts preserved in JSON (all-size theorem in AF-04). Native inertia (1,1,0), overdamped artificial size-20 inertia (20,0,0).
- Independent direct double-loop prime-field counts at q=3,5,7,11; a singular q=7 input is rejected; exact rational congruence zero/indefinite/rank-deficient controls.

The first singular candidate over F_7 was rejected by the squarefree check; an alternative smooth model used for calibration. The code's initial gcd normalization of derivative coefficients was corrected (reduce mod p before selecting leading term). No failed preliminary result is reused as evidence.

Baseline commands on base checkout (before extending core):
- `python scripts/verify_provenance.py`: exit 0.
- `python scripts/observer_foundations_probe.py`: exit 0.
- `python scripts/ordinal_succ_report_probe.py`: exit 0.
- Full base-discovery unit suite launched (15,162 test IDs identified; subprocess output interleaves progress). At the time of this draft a pre-existing-suite error marker was observed and cumulative outcome was not yet available. No full-suite pass or specific error diagnosis is claimed. The four new packet tests and the post-change provenance check passed independently.

No external RH proof replay, no characteristic-zero Gamma integration executed, and no matched non-Euler experimental transport because the proposed transport does not exist here. The source formula and mutant contact are analytical, not numerical claims. The draft PR is for review, not a merge or release.
