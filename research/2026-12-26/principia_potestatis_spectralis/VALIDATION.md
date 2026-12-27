# Validation receipt 2026-12-26

Exact-blob partial mirror of parent #1101, not a complete checkout or
CI. Direct parent RX source SHA verified using Git blob hash and
connector, and RX packet SHA256SUMS passed. Inherited source manifests
ES/IS/RS/RX/PTX matched 83/9/12/4/1 entries. Parent claim ledger hash
af22ba4614a82c0490e6756088905b060881b644 verified before append.

From repository root:

    python research/2026-12-26/principia_potestatis_spectralis/probe.py
    python -m unittest discover -s tests -p 'test_principia_*spectralis.py'
    python -m unittest discover -s tests -p 'test_principia_gammae_computationalis.py'
    python -m unittest discover -s tests -p 'test_principia_dissipationis_gammae.py'

Baseline RX 12/12. Final PTX 13/13. Final spectral suite 70/70;
inherited computational and dissipation Gamma suites 11/11 and 5/5
on the same partial mirror before final addition of the end-to-end
PTX-only test (86 total unique tests, not counting repeated runs).
The exact receipt reproduced byte-for-byte. Initial probe attempted
building full source_chart at J=10000, which was stopped due to cost;
scalar response depends only on J,t, so the exhaustive two-symbol
oracle used that declared descriptor and actual denominators.
An initial JSON serialization failure on Fraction-valued shell keys
was fixed by retaining integral Walsh labels. Both corrected probe
and final tests passed. No full repository suite, provenance script,
foundations/ordinal probes or CI claimed: the mirror lacks those scripts
and the full source tree.

Probe: all 16 marked points and 256 ordered Boolean overlap cases;
full chronological monoid through n=12 (8190 nonempty words across
lengths, 4096 at n=12); exact inverse replay; actual fixed-clock/rank
terminal alias; scalar 3840 two-block combinations over 5 offsets
including 10000, 3 signed/fractional orders, independent scalar
formula; five fresh larger-width full source raw Gamma holdouts
including boundary order +/-4 and supplied-rank order 13; native
conjugated product and pointwise negative control; explicit mixed-age
coefficient 1/144 with common-age coefficient 0; all 16 four-step
masked ports plus two-block depth six / clock 821; end-to-end
Gamma->Oily->masked Talisman->binary replay, source 197, ending 7,
C=19 and full RX reciprocal anchor retained.
Negative controls: overlap projection, invalid Walsh point, noncommuting
marks, insufficient ternary depth, rankless/fixed-rank alias, no terminal,
zero shape, out-of-subunit unsupported decoding without rank tape,
mutated force, pointwise Gamma, common-age-only grade.
No external independent witness; the ordered parity recurrence and
scalar formula contrast with inherited raw Gamma implementations.
Analytical identities and scope in README.
