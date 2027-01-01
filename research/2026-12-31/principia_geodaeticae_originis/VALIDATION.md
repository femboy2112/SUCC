# Validation and provenance

Exact additive child of #1228, bac1065874172e1fb56140efdf92edf57d3fb34f.
Parent local mirror taken at pinned exact source blobs. Cross-stack
AC and CA manuscripts used only at declared scope; no silent merge.
SOURCE_BLOBS.txt records commit, Git blob, path; local parent file
hashes independently compared against connector source. All prior
sources and receipts retained unchanged. New address tags 51 and 52
are packet-local length-framed natural encodings (not reserved globally).

Reproduce from repository root with Python 3.12:

    PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'
    PYTHONPATH=. python scripts/observer_foundations_probe.py
    PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
    PYTHONPATH=. python research/2026-12-31/principia_geodaeticae_originis/probe.py > /tmp/go.json
    cmp /tmp/go.json research/2026-12-31/principia_geodaeticae_originis/RECEIPT.json
    PYTHONPATH=. python research/2026-12-31/principia_geodaeticae_originis/probe.py --history-27 > /tmp/go27.json
    cmp /tmp/go27.json research/2026-12-31/principia_geodaeticae_originis/HISTORY_27.json
    sha256sum -c research/2026-12-31/principia_geodaeticae_originis/SHA256SUMS

45 methods passed (8 new, 37 inherited) in the pinned sparse mirror.
Both required observer probes passed. Both exact deterministic JSON
receipts reproduced byte-for-byte. The main receipt includes raw
native tapes, original RZ pressure events, new budget pairs, exact
integral support/phase and hostile controls. HISTORY_27.json retains
the full original 41-arrow native history, primitive edges, occurrence
marks, Gamma carry, digit purchases, terminal lookahead and stopping
budget. All test enumerations are reproducible; not every temporary
object is serialized.

Eight new methods: 65 distinct word apertures (empty and 64 length-3
words) with signed translation and 8 source ranks each; 128 actual
ten-arrow fixed-source trajectories; seven declared stopping/exhaustion
histories through 65 arrows and exact local chord slopes; 28 exact
word selectors with 4 origins per word calibrated against rational
truncated-power CDF; known triangular CDF and nulls; six finite
first-hit series and their source aliases; 14 signed −3 boundary
prefixes, sparse moving-origin language and phase-omission mutation;
four 5-arrow marked RZ cohorts, with root null; 27 three-way split carry/cocycle checks and 108 source/suffix intertwiner probes, including a globally canonical but locally noncanonical source. The direct integer
loop independently checks valuations, chronology and signed source
translation. CDF inclusion-exclusion is independent of the grid
support test (the shared arithmetic input is intentional).
No numerical quadrature or fitted approximation claimed.

Explicit example (x=27): clock 3 has x_i=47, q_i=0,
B_i=736/27, cylinder=atom=1, terminal selector=0. At
clock 41 x_i=1, B_i=0, terminal selector=1. This disproves
equating source realization to immediate stopping, not eventual
Collatz convergence.

Full archive provenance verifier attempted but failed because
provenance/IMPORT_MANIFEST.json is absent in this sparse mirror.
Full repository/hosted CI and formal kernel proof verification
are not certified. Direct Git transport had TLS certificate
verification failure on prior checkout; authorized repository
connector used for publication, never disabling TLS.
No prior archived theorem or receipt modified.
