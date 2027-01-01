# Validation — 2026-12-31

Parent SC checksums all pass; eleven parent direct file Git blob hashes
match remote at the pinned parent. Baseline sparse suite 149 passed.
Final sparse suite: 156 tests passed, including seven new tests.
Both observer_foundations_probe.py and ordinal_succ_report_probe.py
exit 0. verify_provenance.py exits 1: the sparse mirror lacks
provenance/IMPORT_MANIFEST.json. Full checkout, repository-wide tests,
Lean and remote CI are not validated in this local run.

Probe: run python research/2026-12-31/principia_identitatis_spectralis/probe.py
--out /tmp/is-replay with PYTHONHASHSEED=11 and 99. Both generated
byte-identical receipt and both compressed carry chunks. Canonical
decoded raw SHA-256 independently checked by base64 decode, gzip and
sha256sum. 770402 raw bytes, 58964 compressed bytes. Read full carry:
    cat research/2026-12-31/principia_identitatis_spectralis/carry.b64.part-* | base64 -d | gzip -dc > /tmp/is-carry.json

Ten native history decodes (including large exact sources), one
deliberate constant-word unresolved control, 36 ordered candidate
word pairs (12 compatible, 24 rejected), two selected translations
per compatible chart, 12 exact non-diagonal pair certificate
recoveries, 60 unresolved finite/silent pair banks, 1728 actual native
RZ shell coefficient comparisons. Additional complete modular carrier
enumeration for M=1..32 in probe and M=1..64 in tests. Tests compare
finite signed interval sums against the closed moment law and
finite native convolution against both symbolic tail boundaries.
The raw controls include equal initial differences but differing
relative Hurwitz potentials. Counts are designed tests, not IID
estimates. The source laws are conditional (not universal fixed-source
bounds). No claim of asymptotic proof or zero total computation.
