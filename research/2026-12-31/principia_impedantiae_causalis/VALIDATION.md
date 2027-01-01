# Validation

Parent #1219 exact dependency mirror: 142 carried files independently
Git-blob hashed and checked against inherited authenticated pins.
Parent compact SHA256 manifest passed before editing.
Baseline 81 Talisman tests PASS (19.896 seconds).
Final six new test methods PASS (0.750 seconds).
Final complete targeted Talisman suite 87 tests PASS (20.350 seconds).

From a checkout containing pinned ancestry:

~~~sh
python -m unittest discover -s tests -p 'test_talisman*.py'
PYTHONPATH=. python research/2026-12-31/principia_impedantiae_causalis/probe.py > /tmp/ic-replay.json
cmp research/2026-12-31/principia_impedantiae_causalis/RECEIPT.json /tmp/ic-replay.json
PYTHONPATH=. python research/2026-12-31/principia_impedantiae_causalis/probe.py --full > /tmp/ic-full.json
sha256sum -c research/2026-12-31/principia_impedantiae_causalis/SHA256SUMS
~~~

Compact receipt (369,708 bytes) independently repeated byte-for-byte.
Full carry-preserving replay (138,163,238 bytes) generated successfully;
all compact summaries/digests agree with the full replay. Full replay
is reproducible from committed code/seeds rather than committing a
duplicate of all inherited path/pair records.

Coverage:
- 4,096 odd origins through 8,191, 16-step independent direct word
  and canonical source-digit exhaustion checks.
- 1,364 arbitrary valuation words over 1..4 lengths 1..5; exact
  source cylinders at two representatives.
- Four lengths 8,32,64,128 of aperiodic bounded-alphabet adaptive
  incompatible source towers and all-ones controls; all-twos steady
  control in tests. No finite test alone proves infinite completion.
- 50 rank-window controls (contiguous and widely spaced odd states);
  47 nonempty two-rail/singleton rank controls in tests (4x4x3 minus
  one empty case = 47; see exact loop). Separate invalid repeated/
  terminal and interior multiple-of-three mutation controls.
- 16 native exact histories incl four longer holdouts, three Gamma
  pressure thresholds each when nonempty distinct live prefix.
  Native 27 exhausts source quotient on raw clock 3, yet its
  subsequent 21 clocks in the 24-step receipt include several
  distinct letters; 837799 exhausts at clock 16 yet continues.
- Five actual finite-report aliases at independent moduli. Same
  Gamma and parent reports, different impedance and square response.
- Independent exact pair summation for native weighted RZ old/new,
  frozen current, multiple moduli; original lag exclusions and
  block-roof reconstruction. Code also asserts full transport identity.

Bounded inputs and deterministic replay are checks of derivations;
the rank and source completion theorems have separate exact proofs.
No complete repository checkout, full test suite, provenance script,
observer/ordinal probes, Lean or GitHub CI run or certified here.
No claim of blind independent reasoner or physical experiment.
