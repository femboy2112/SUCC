# Validation and provenance scope

Continuation of #1138 at a180432fc47ae9717bb13a14548ac7999f5316d4; the
native base is 52ae61d28721afcf42dc6316aaab008d1ef2da91. Repository AGENTS,
METHOD, Ascensio rooting and prior VY research recovered via connector.
The direct Git clone failed TLS certificate chain verification; no bypass
attempted. The working mirror was fetched from the exact parent and every
blob verified; SOURCE_BLOBS.txt identifies all inputs. It is not a complete
worktree/history. No archival files or native code were modified.

Reproduce from repository root:
python research/2026-12-27/principia_rigiditatis_spectralis/probe.py
python -m unittest discover -s tests -p 'test_*.py'

Baseline recovered native and VY tests: 27 PASS; full recovered test set
with the new spectral wrapper: 28 PASS.
New packet probe: PASS; see exact receipt.json, including 167 tested moduli,
15,922 residue vertices, 54,490 actual edge witnesses above index floor 200,
85 valuation words, 20 four-edge coefficient probes, 20 finite-field polynomial windows, and five integral
joint jet lattices with index one. Literal repeated division and independent
reachability propagation check native witnesses. Fast monomial reduction
is checked against repeated multiplication by z. Integral index uses
unimodular Euclidean operations, not floating determinants.

Hostile controls: removing hub connectors leaves 16/19 reachable;
coarse alias rejects native lifted sewing; block two-component model
retains full cyclic windows; insufficient native admission and unwrapped
target collisions reject. These are explicit discriminating tests, not a
claim of independent mathematical audit. The general proofs in README.md
are separate from finite examples.

Both original foundation probes exited 0 on the source-verified mirror.
Full repository suite not available. The archive provenance script starts
but is blocked because the mirror does not include IMPORT_MANIFEST.json
and its archive corpus. Request full CI/sweep before merge.
No claim of universal Collatz termination or novelty/priority.
