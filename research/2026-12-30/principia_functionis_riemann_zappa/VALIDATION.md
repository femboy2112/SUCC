# Validation receipt

**Scope:** pinned partial mirror of #1191, strict TLS verification retained. 43 source/test dependencies fetched as exact Git blobs, with their Git object hashes independently verified before writing the mirror; 51 source/reference pins in SOURCE_BLOBS.txt. No archived source modified. Full root suite, provenance script, observer/ordinal reports, Lean and hosted CI NOT verified in this environment.

## Executed

- Baseline: `python -m unittest discover -s tests -p 'test_talisman*.py' -v` over the three inherited focused files (PE, TO, CS): **21 PASS**.
- New tests: seven test methods with all 16×16 word pairs and explicit PE convolution, 1,024 short exhaustive atlas/lag combinations, 32 hostile/seeded fixtures, independent direct modular equality at every level and lag, independent literal Fraction source and tail at m=6,8,9, TO future-histogram shell agreement, CS finite charging, changed-origin/force/payload and missing-descendant controls, exact epoch evaluation, seam-sensitive negative control and RZ-2b floor. All seven PASS after addition of the floor.
- Combined focused inherited + new tests after final counting-floor addition: **28 PASS**.
- Fresh compact probe at m=7,10,11: all determinant selections and inverse branches paid; TO direct counts and independent CS interval score checked. Compact receipt replay byte-identical. These epochs are exact finite off-asymptotic calibration (not a fitted schedule). The additional floor follows directly from recorded charges and was checked separately against every compact native receipt.
- Small `--full` serialization test at m=5: parsed complete source and pair payload; 65 original-through-descendant clock records, 24 raw and completed pair marks. Full-mode routine retains the entire source, branch, completion and pair arrays on demand; the compact receipt supplies their deterministic digests. Full m=7,10,11 emission also executed and parsed successfully (457,909,326 bytes; 257, 2050, 4098 source records and 336, 5824, 11648 raw pair marks). This large generated file is deliberately not committed; the exact command and compact hashes permit reproducible recovery.

| B | L | M | H | Eligible forward pairs | F_B | W_B |
|---:|---:|---:|---:|---:|---|---|
| 128 | 8 | 16 | 1 | 336 | 21/32 | 673/256 |
| 1024 | 16 | 256 | 2 | 5824 | 5/8 | 23125/4096 |
| 2048 | 16 | 256 | 2 | 11648 | 37/64 | 11375/2048 |

No completion seams in these three fresh source epochs; separately a one-word positive seam changes a selected cut from 1 to 8 while keeping both terminal pairs separated. Distinct-word fixture F_B=0 yet W_B=335/128. Constant lock F_B=182 and W_B=23205/128; low-bit lock F_B=84 with the same variation. These are artificial finite word fixtures, not alternative actual BBP observations. Same-force integral-origin shift aliases all wrapped phases but fails the zero-origin source validator. Parent TO's tagged same-force control is separately inherited and tested; the large native limit is not measured by these controls.

## Reproduction

From the repository root:

```sh
python -m unittest discover -s tests -p 'test_talisman_riemann_zappa.py' -v
PYTHONPATH=. python research/2026-12-30/principia_functionis_riemann_zappa/probe.py > /tmp/rz-replay.json
cmp /tmp/rz-replay.json research/2026-12-30/principia_functionis_riemann_zappa/RECEIPT.json
# Optional, potentially large complete source and pair payload:
PYTHONPATH=. python research/2026-12-30/principia_functionis_riemann_zappa/probe.py --full > /tmp/rz-full.json
```

Finite observations do not certify RZ-R, RO-R, CC-R or OT-08. The proofs in the manuscript establish finite identities, a deterministic variation comparison and series convergence using an explicit growth majorant.
