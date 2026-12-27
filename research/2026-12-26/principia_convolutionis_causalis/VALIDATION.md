# Validation

Exact parent of existing research draft #1093 verified, work executed in a connector-backed partial source mirror, not a complete git checkout. Original code/path blobs matched the pinned Git blob IDs; no imported source edits. Additive files plus append-only root claim ledger.

Commands, from repository root:

    python -m unittest discover -s tests -p 'test_principia_*.py'
    python research/2026-12-26/principia_convolutionis_causalis/probe.py > /tmp/convolution-replay.json
    cmp /tmp/convolution-replay.json research/2026-12-26/principia_convolutionis_causalis/receipt.json

31 focused tests passed (8 new, 23 parent). Exact deterministic receipt replay byte-identical. 5,460 exhaustive bounded words, 36,408 split-gluings, 72 common Gamma cut controls, 18,432 authentic-row character cut checks, 576 paired signed reports and 559 signed decodes with sufficient aperture, 50 rational Gamma-tail/runway checks. Independently evaluated literal four BBP lanes against the parent's grouped duck_bbp.forcing at each of 96 rows. Separately extracted the two pure functions coefficients/apply by AST from the exact GC source blob (no dependency substitution) and compared with the new finite Gamma adapter at 192 rational order/direction/parameter combinations; all equal. This last compatibility run is not an independent proof of the binomial identity, and does not certify the rest of the GC module or its archive dependencies.

Held-out first coefficient-crossing scan: 149,999 positive odd seeds 3..299999, max 300 odd edges; all found a crossing and first crossing descended; no universal inference. Longest first crossing 103 odd steps. Hostile probe 165→167 with 2^27>3^17 refutes arbitrary coefficient-only crossing. Endpoint reset, last-letter omission, reordered word, independent Gamma cuts, insufficient signed aperture, arbitrarily long runway, and distinct parameter/domain controls retained.

No full provenance/foundations/ordinal scripts, full suite, Lean verification or hosted CI claim; those need the complete repository. No proof of Collatz termination, pi normality, or a BBP/Collatz selected dynamical conjugacy.
