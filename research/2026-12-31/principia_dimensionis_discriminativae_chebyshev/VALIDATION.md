# Validation and provenance

Direct additive child of DD-01–08, commit
59b9f1f2f36d211bc78f52de5df2a16572bd0a0c (#1222).
Source pins identify seven files at that head and two
reference manuscripts at their exact historical donor heads.
All nine Git blob hashes independently verified on the
retrieved bytes. Donor manuscripts are read as references,
not imported into the new branch. Previous packet's source
pins, receipts, tests and claims are unchanged.

Local sparse mirror reused from round I. Python 3.12.
The earlier full checkout TLS failure remains; no full
repository test suite, provenance archive, formal kernel or
hosted CI claim. Scope is exact rational-turn controls;
continuous proofs in README are mathematical derivations,
not numerical limit samples.

From repo root:

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_chebyshev_discrimination.py'
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_discriminative_dimension.py'
PYTHONPATH=. python research/2026-12-31/principia_dimensionis_discriminativae_chebyshev/probe.py > /tmp/ddc.json
cmp /tmp/ddc.json research/2026-12-31/principia_dimensionis_discriminativae_chebyshev/RECEIPT.json
sha256sum -c research/2026-12-31/principia_dimensionis_discriminativae_chebyshev/SHA256SUMS
```

Seven new and all seven round-I exact tests pass. New controls: exhaustive small rational mirror
turns at b=2,3,16; delayed/circle-coalesced/real-twist/cumulative
cancellation controls; inverse depth k≤3 and both endpoint
sorts; all small rational twist denominators q≤39 with 100
harmonics; independent Laurent seam identity and vanishing
factor control; 64 literal BBP ticks with full four signed
taps, exact Gamma inverse and rank arithmetic; three
rational wrong-seed windows with the same actual forcing.
No floating sine computation is used as a certificate.
The receipt records full raw witnesses for declared sample
cohorts and is replayable byte-identically. All test loops
are reproducible rather than all temporary allocations being
persisted as an occurrence log. Tags 45–47 are packet-local
mark conventions, not globally allocated IDs.
