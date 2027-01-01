# Validation and reproducibility

## Executed on sparse parent mirror

- Inherited local suite: 93 tests passed, before edits.
- New focused suite: 11 tests passed (exact rational).
- Complete locally present unittest suite: 104 tests passed.
- Both scripts observer_foundations_probe.py and ordinal_succ_report_probe.py
  exited 0.
- Parent RD packet SHA256SUMS checked from repository root.
- Repository-wide verify_provenance.py blocked: local sparse mirror
  lacks provenance/IMPORT_MANIFEST.json. No repository-wide provenance,
  full CI, Lean or full-checkout test claim. No imported path modified.
- Two exact probe replays with PYTHONHASHSEED=19 and 97 matched canonical
  raw bytes and compressed receipt. Independently restoring raw
  archive validated raw and gzip hashes and all counts. Parent
  carry archive remains in preserved ancestry, not replaced.
- The independent numerator-polynomial construction checks underdetermined
  linear solves; full-rank examples recover the withheld coefficients.
  The same exact input data source is shared; not an independent
  physical observation.

## Replay at repository root

    python -m unittest discover -s tests -p test_virtual_termini.py -v
    python -m unittest discover -s tests -p 'test_*.py'
    PYTHONHASHSEED=97 python research/2026-12-31/principia_terminorum_virtualium/probe.py
    python research/2026-12-31/principia_terminorum_virtualium/restore_carry.py /tmp/tv-carry.json
    sha256sum -c research/2026-12-31/principia_terminorum_virtualium/SHA256SUMS

The default probe is read-only, reconstructs the payload and verifies
the preserved archive; only --write regenerates the archive. Fraction
values serialize as [numerator,denominator] lists in declared fields.
Each checksum applies to the exact stored bytes, not the pretty
printed summaries. Receipt schema is source-specific.

The complete 1,143,943 canonical raw bytes include the native
origin tower and per-lane prefixes, rank equations and RREFs,
all 56 explicit ambiguous countermodels with fresh holds, the 47
unique completions, weighted frame differences, lossy loop controls,
24 full rail journals, 64 clock rows and their raw word lifts,
156 selected-by-declared-atlas pair marks with 4 stages, all 3
stage equality currents at every low-bit level, signed shell deltas,
absolute variation and native CUCC sheet, 80 exact critical residual
echoes, five mutation rejections. Six atlases form three same-source
pairs of distinct frames. They are not the full Talisman prime-bank
population; no statistical independence or asymptotic inference.

Of 64 rows, 42 have nonzero seam (7 have two-unit seam); omitting
the seam changes the final native word at all 42. Of 156 pairs,
89 have strictly more stagewise variation than net variation on
at least one shell. These are exact observed checks, not inferred
rates. The finite rank and echo hierarchy universal claims are
separately justified by the algebra in README.
