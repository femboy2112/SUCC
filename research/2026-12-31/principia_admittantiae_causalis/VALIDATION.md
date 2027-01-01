# Validation
Parent #1221 source-matched dependency mirror: all 152 carried
Git blobs matched authenticated inherited pins. Parent SHA256
manifest passed before edit. Baseline Talisman suite 87 tests
PASS (19.988 s). Five new test methods PASS (0.934 s before the
additional target-window certificate; final suite includes that
certificate). Final 92 targeted tests PASS (20.966 s).

Reproduction from repository checkout with pinned ancestry:

~~~sh
python -m unittest discover -s tests -p 'test_talisman*.py'
PYTHONPATH=. python research/2026-12-31/principia_admittantiae_causalis/probe.py > /tmp/ac-replay.json
cmp research/2026-12-31/principia_admittantiae_causalis/RECEIPT.json /tmp/ac-replay.json
PYTHONPATH=. python research/2026-12-31/principia_admittantiae_causalis/probe.py --full > /tmp/ac-full.json
sha256sum -c research/2026-12-31/principia_admittantiae_causalis/SHA256SUMS
~~~

Compact receipt 208,597 bytes repeated byte-for-byte; full
carry-preserving replay 227,500,080 bytes produced. All compact
summaries and exact digests match full replay. Full replay is
reconstructible from checked-in inputs/source, not committed
as duplicate enormous history.

Coverage:
- 11 complete dyadic odd apertures (shell j=0,4,5,6,9,10,11,
  12,13,14,15), direct integer stepping, low-count exact and
  independently checked possible high-output count. Mixed-source
  collision 3→5 and 13→5 retained as negative control.
- 161 exact shell bounds, 9 exact tail caps; independent finite
  sum-of-compositions low-mass checks; rational geometric cap and
  beta^8/alpha^8 mutation checks.
- 4,096 odd starting sources through 8,191, up to 24 clocks:
  distinct-prefix native-window certificates, actual held-out
  longer windows and tail windows in tests. Repetition, non-native
  adjacency and empty-input negative controls.
- 9 moving-origin zero-digit neutral families r=1..9, independently
  iterated. At r=9, first 512 A clocks exhaust origin, followed
  by five a=2 clocks with total normalized mass ~6.69e-90.
- 16 native raw histories (including four longer holdouts), exact
  normalized rails, primitive pair admittance and fixed-origin mass;
  terminal/steady raw vs active-stop controls.
- 5 true finite-report aliases: exact Gamma and Q mass same,
  normalized gain and primitive admittance differ.
- Independent marked RZ pair census at s=0 for actual before/after/
  frozen products, dual moduli; explicit last lookahead and original
  block lag/transport debt. Exact sums at s=0,1,2.

All finite probes check stated identities and hostile controls;
universal window bounds have separate derivations. No full repository
checkout/test suite, provenance script, observer/ordinal probes,
Lean or GitHub CI validation run. No physical experiment.
