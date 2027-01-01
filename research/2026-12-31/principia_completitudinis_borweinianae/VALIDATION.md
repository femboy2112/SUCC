# Validation and provenance

Exact additive child of #1232, f587de299834925a6d0d2376f21a2e44d2abe249.
Read parent Geodaeticae and underlying native Gamma/pressure code;
parent dependencies pinned in SOURCE_BLOBS.txt. Prior archived
sources and receipts retained unchanged. Tags 53/54 are packet-local
natural encodings, not globally reserved. Standalone constructor
does not import the parent modules; their APIs serve verification only.

Reproduce from repository root, Python 3.12:

    PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'
    PYTHONPATH=. python scripts/observer_foundations_probe.py
    PYTHONPATH=. python scripts/ordinal_succ_report_probe.py
    PYTHONPATH=. python research/2026-12-31/principia_completitudinis_borweinianae/probe.py > /tmp/cb.json
    cmp /tmp/cb.json research/2026-12-31/principia_completitudinis_borweinianae/RECEIPT.json
    PYTHONPATH=. python research/2026-12-31/principia_completitudinis_borweinianae/probe.py --27 > /tmp/cb27.json
    cmp /tmp/cb27.json research/2026-12-31/principia_completitudinis_borweinianae/AIRGAP_27.json
    PYTHONPATH=. python research/2026-12-31/principia_completitudinis_borweinianae/probe.py --97 > /tmp/cb97.json
    cmp /tmp/cb97.json research/2026-12-31/principia_completitudinis_borweinianae/AIRGAP_97.json
    PYTHONPATH=. python research/2026-12-31/principia_completitudinis_borweinianae/probe.py --871 > /tmp/cb871.json
    cmp /tmp/cb871.json research/2026-12-31/principia_completitudinis_borweinianae/LOW_871.json
    sha256sum -c research/2026-12-31/principia_completitudinis_borweinianae/SHA256SUMS

52 local test methods passed (7 new, 45 inherited). Both required
observer probes passed. All four exact JSON receipts regenerated
byte-identically. The seven new methods check: 30 complete small
carry spectra with reverse and low-end membership and support
bounds; 50 split convolution cases; finite origin-independent
first-hit catalogue (n≤4, A≤15), disjoint catalog sources and
terminal-padding mutant; all 32 odd origins ≤63 at one common
predeclared cap of 45 clocks and 100000 nodes per candidate;
20 exact Borwein integer-shift deltas and four generated terminal
forms against the parent GO support/phase selectors; stdlib
AST import audit plus temporary-file isolated subprocess; explicit
finite no-hit and resource-cap controls; independently generated
27/31/41/97 reverse vs low-end certificates; 871 reverse cap failure
and low-end success. Native forward comparison and parent primitive
budget/cofactor checks occur only after construction. No actual
stopping time or valuation word is given to the constructor.

The full standalone output under -I -S for origin 27 is AIRGAP_27,
for 97 AIRGAP_97. LOW_871 explicitly labels the low-end carry
decoder (which is algebraically equivalent to forward valuation
selection on true words, not a second independent dynamics).
All local prefix/suffix carry, rank, primitive endpoints, atom
phases and stop budget retained in these full witnesses. Main
RECEIPT includes exact exponents and Gamma plus attempt records
for the entire declared cohort, the independently reconstructed
small catalogue, hard/finite null controls, and post-construction
native comparison bound to the SHA256 of the isolated 27 output.
The complete local forms for every cohort entry can be reconstructed
from its recorded exponents and origin by certificate(); not
every temporary object is serialized.

No fitted parameters, numerical oscillatory quadrature, or
statistical inference used. Finite spectra are independently
enumerated using ordered combinations; the integral's integer
delta is calibrated using the exact rational sum-of-uniforms CDF.
A shared independent arithmetic constraint is not independent
human provenance. The positive findings prove each particular
finite certificate, not the universal catalogue coverage.

Resource and environment boundary: full archive provenance verifier
attempted but missing provenance/IMPORT_MANIFEST.json in the sparse
mirror. Full repository/hosted CI and formal kernel verification
therefore not certified. Direct Git transport previously failed TLS
certificate verification; authorized repository connector used
for publishing, not disabled TLS. The subprocess is logically
isolated from native code and data, not a physically network-disabled
computer. No prior theorem, dataset, or receipt modified.
