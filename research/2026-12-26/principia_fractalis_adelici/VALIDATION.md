# Validation and reproducibility

Connector-backed additive partial mirror at exact #1093 parent c7137336d14a8ef9a7771c200b96dd7299d59a6a. Pinned code blobs match Git hash-object. No imported source edits. Commands from repository root:

    python -m unittest discover -s tests -p 'test_principia_*.py'
    python research/2026-12-26/principia_fractalis_adelici/probe.py > /tmp/fractal-replay.json
    cmp /tmp/fractal-replay.json research/2026-12-26/principia_fractalis_adelici/receipt.json
    python research/2026-12-26/principia_fractalis_adelici/render.py

38 targeted tests passed (7 new, 31 parent); deterministic exact receipt reproduced byte-for-byte. 21,844 vacuum word checks; 36,408 marked renormalized split equations and 36,408 prefix/suffix congruence checks; 5,460 rational periodic words independently stepped using actual rational v2; 16,380 complete finite source→local reports→target→inverse CRT/interval folds using varying precisions and three source translates; 17,472 display points, depths3/5/7. All 149,999 odd seeds 3..299999 met the sufficient vacuum-floor criterion by 120 odd steps within a 400-edge cap (not a theorem about other seeds). Reproduces previous unpublished chat probes. Authentic Talisman admission at source rows4,6,8,10 for chosen finite windows and actual seeds7,15,27,31; previous row insufficient in every case.

Hostile controls: mutate binary source terminal-parity bit, ternary destination residue, odd blind register, insufficient real width or conductor, noninteger rational periodic cycle, all-one future compatible only with binary -1. An initial draft probe mistakenly supplied word (1,1,1,1) for seed15; exact source-cylinder guard rejected rather than silently folding; corrected to the actual witnessed (1,1,1,5) and retained the malformed fixture as an explicit negative test. Successful full receipt replay after correction. Source/carry probes use exact Fraction and integer arithmetic. Renderer matplotlib 3.10.8, visually inspected PNG; exact chart coordinates generated first, floats only for display. PNG is finite illustration, not proof.

Full repository provenance/foundations/ordinal scripts, full discovery and Lean/hosted CI are not certified in partial mirror. Claims only as stated. No merging/release.

FA-05/06 follow-up: 40 targeted tests passed (2 additional). Run cycle_aperture.py and compare cycle_receipt.json; exact replay byte-identical. 18 constructive cofinal examples (depths1/2 at all nine primes5..31), three exact minimal-length witnesses and native paired port checks including the canceled raw factor23. Bounded depth-4 alphabet scans through lengths7/9 give 847/8453 all-above-vacuum noninteger word representatives respectively. Original six bank leaves 618/4306 of these unresolved; adding23 leaves219/3754; adding29 leaves219/3745; adding31 leaves219/3745. These are bounded word counts, not general coverage claims. All proof scopes remain as CYCLE_APERTURE.md.
