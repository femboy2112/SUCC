# Validation — PRINCIPIA INTERPOLATIONIS

2026-12-17; exact parent TD #945
`c27505d92a6fa10c3d7763188f39f1bc4d4f813a`.
Research staging only; not a complete git worktree.

Exact commands (root-relative equivalents of staging commands):
- `python research/2026-12-17/principia_interpolationis/probe.py | cmp - research/2026-12-17/principia_interpolationis/probe.json`
  matched byte-for-byte after adding independent marked-rank checks.
- `python -m unittest discover -s tests -p test_principia_interpolationis.py`: 6 passed.
- TD focused suite: 6 passed.
- RS focused suite: 7 passed.
- AS focused suite: 9 passed.

Total 28 focused tests passed. All three upstream local test
and probe/certificate files were additionally fetched from
the exact parent and verified byte-for-byte equal. The
root provenance and full repository suite were not run
(no full checkout available), and no CI result is claimed.

Exact finite probes:
- 2,346 cloud/radix banks, including ties, singleton, nonuniform
  masses and seam atoms. Direct rational Bernoulli pair energy,
  gap integral, vertex-potential work, independent marked
  inverse-chart currents, reflected primitive kernel and
  fixed tent identity and bounds all checked.
- Literal zero-seed cofactor through clock 512; six shell
  starts 8,16,32,64,128,256. Exact chronological forcing,
  finite primitive decomposition and cyclic winding verified
  at each shell; for B≤32 also direct pair Green and
  amplitude-level sewing comparison with radicals eliminated.
- Six binary and one radix-16 hostile dense symmetric cycles.
  Exact radix/phase-reflection invariance, distinct rotation
  atoms, coverage and mesh bounds. The general b,k limit
  and uniqueness are paper proofs, not finite extrapolation.
- Uniform grids M=1..19 and independent weighted/seam controls.

All arithmetic in probes is integer/Fraction. PPM fields are
floor(10^6 times quantity), not precision certificates; table
floors need not add exactly. Selected shells are finite and
need not be monotone. Neither these data nor the symmetry
counterexample decide π normality.

SHA-256:
- probe.py: 2f7f522beca7beae9e9b8e656efc0ca43ecd3e19d69fc39c63d78ad0b68bb487
- probe.json: 0b67589aad0c70c76c07c707ce791a734e68eab3ec36e6345ee0f6165e8b61e9
- test_principia_interpolationis.py: 5b5e2689ca30436b04645d53a6ebc11ca458f724bb70a8ca160f6676fabec8fa

Acceptance: IP-GAP, IP-CHART, IP-CURRENT, IP-STABLE and
IP-TENT proved with explicit domain; selected β upper bound
and original headline gates open. No selected normality claim.
