# PRINCIPIA CAMPI VIRTUALIS

Additive continuation of PC-01–08, draft PR #934.
[Manuscript](MANUSCRIPT.md) · [exact probe](probe.py) ·
[receipt](probe.json) · [validation](VALIDATION.md).

CVF-01–07 (including CVF-05b) recover a normalized virtual Green
fixed point and the marked oriented inverse-derivative ramp,
its exact finite counterpart, two different observer cuts and
orthogonal mixed-radix resolutions. Seam locking is equivalent
to absence of persistent frequency leakage; shifted sources
have explicit positive surplus and an exact finer-grid test.
Finite angular spectral aliases preserve the full Green
stress only if their unresolved zero bucket is kept. These
are conditional/local reconstruction theorems, not a physical
holography theorem, a proof of native physical norm selection,
RH, normality or Collatz.

From repository root:
```sh
python research/2026-12-17/principia_campi_virtualis/probe.py
python -m unittest discover -s tests -p 'test_virtual_field_resolution.py'
```
