# Exact validation and limitations

Executed on Python 3.12.16, on a partial verified source mirror of
the exact #1086 head 8160be0829ba214040c338416913b964a118. The direct
HTTPS git read failed certificate verification; we did not disable
TLS or assume a full clone. Instead 83 source/test/receipt Git blobs
were retrieved through the authorized GitHub connector and individually
hashed against the exact pinned repository blob IDs (SOURCE_BLOBS.txt).
The root AGENTS, CUCC, method, frontier and claim audit were read at
the exact parent. Documentary historical pins recorded in PROVENANCE.md.

## Actually executed

- Parent CYCLOTOMIAE GEMINAE baseline: 14/14 focused tests PASS.
  Full committed parent 320-clock compact receipt reproduced **byte
  identically**. This was reproduced before new publication.
- Inherited GAMMAE COMPUTATIONALIS 11/11, HOROLOGIORUM GEMINORUM 11/11,
  CONNEXIONIS OBSERVATORUM 11/11, CYCLOTOMIAE GEMINAE 14/14 (rerun):
  **47 distinct inherited focused tests PASS.** The first Gamma
  run reported a missing inherited receipt file in the partial mirror;
  fetched and verified the exact source receipt and reran successfully.
  No test was removed or skipped.
- New `test_principia_emissionis_spectralis.py`: **15/15 PASS** in the last
  run. Exact rational Gaussian elimination, finite convolution, local
  marked complex structure, CRT, authentic HG/CG replay, carried alias,
  changed-origin, and scalar zero-period controls.
- New compact receipt `probe.py` replayed twice, byte-identical. A separate
  `--full` run generated the complete 2,314,995-byte JSON carrier; independently
  recomputed all seven canonical payload SHA-256 hashes and compared
  the remaining scalar receipt to the committed compact JSON.
- Static recovery from seven exact chronological coefficients, five
  fresh held-out coefficients in the reconstruction, 24 further Duck
  source coefficients in the probe; rational and moment reconstruction
  agree on 4 native lanes. A mutated held-out coefficient and a mutated
  moment are rejected. Matured prefix recovery at N=1,2,3,5 recovers
  44 atoms across the four prefix apertures.
- Compact receipt: 96 actual Duck clocks, 384 aged lane records, 192
  genuine HG/CG P/Q marked ports, 41 inherited births, 66 parent Gamma
  rows, 48 first/double commutator paired tests, 16 ordered convolution
  marks. Retained payload includes source rows, null, vertices, actual
  Talisman normalized-disk/golden coordinate marks, raw 5/11 carries,
  complement and winding, cyclotomic tags and parent age records.
- Source-specific exact certificates: nonzero first jet -30i, second
  derivative 356, third 5580i, self-product second derivative -1800,
  Green pairing 199/32. Distinct source computations share provenance;
  they are not independent physical observations.

## Reproduce

From the repository root:

```sh
python -m unittest discover -s tests -p 'test_principia_emissionis_spectralis.py' -v
python research/2026-12-26/principia_emissionis_spectralis/probe.py > /tmp/es-receipt.json
cmp /tmp/es-receipt.json research/2026-12-26/principia_emissionis_spectralis/receipt.json
python research/2026-12-26/principia_emissionis_spectralis/probe.py --full > /tmp/es-full.json
python -m unittest discover -s tests -p 'test_principia_gammae_computationalis.py'
python -m unittest discover -s tests -p 'test_principia_horologiorum_geminorum.py'
python -m unittest discover -s tests -p 'test_principia_connexionis_observatorum.py'
python -m unittest discover -s tests -p 'test_principia_cyclotomiae_geminae.py'
sha256sum -c research/2026-12-26/principia_emissionis_spectralis/SHA256SUMS
```

## Boundary

No full-repository unittest discovery, root provenance verifier,
observer-foundations or ordinal-report root gates, Lean compilation,
independent external referee or hosted CI claim: the entire tree was
not available locally. The branch is research-only, so these gates
remain outstanding before consideration for integration. The new
local algebra is derived in README and its carry controls are exact,
not inferred from finite tests. No selected/asymptotic π or Collatz
theorem, objective observer completion, or physical conclusion is
established. Same-force changed-seed and degenerate clock ports are
explicit negative controls.
