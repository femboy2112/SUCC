# Validation receipt

Pinned parent: 269a0f8aeb59538df96cd18372093324357be8d2 (#1188).
The GitHub connector supplied a 61-file partial mirror; every recovered
blob was checked against its Git SHA-1. Git clone transport was unavailable
(SSL error). The local package initializer imports unrelated absent modules,
so focused execution used an in-memory namespace shim, not a source change.
No full-repo test, provenance guard, observer/ordinal probe, or external Lean
replay is represented as run.

- Inherited focused suite: 181 tests passed, 35.064 s.
- Inherited plus RL suite: 189 tests passed, 34.468 s.
- Final RL regression after hardening the ramified-prime rejection (also
  reject k=14 at p=7): 8 tests passed, 0.310 s. Unramified receipt
  inputs are unaffected by that guard.
- Two separate complete probe executions produced byte-identical
  RECEIPT.json. Exact native tower of 32779 states verified; all native
  quotients marched with unwrapped carry and periodically independently
  checked by divmod. Completed words certified by the outward tail
  enclosure. No floating-point word decisions.
- Native B=512,2048 baseline controls, B=16384 fresh atlas. Same-force
  wrong-entry lock tested at the first two epochs, not the fresh epoch.
- Flat zero-origin charge-source mutation at B=512; 844 nonzero impulses,
  preserved original 159-digit prefix, one paid seam. This small-scale
  mutation tests plumbing, NOT asymptotic uniform moments.
- 1024 exact denominator-coefficient checks; four weighted-lane probe
  comparisons (45 combinations in unit tests), local Kummer order and
  higher residue checks. Toy full-period d=4 and d=8 moment enumerations;
  d=24,32,48 rank certificates only, not full-period enumeration.
- Cold threshold c=2 and relative bias threshold delta=1/2 were fixed
  for the probes. Neither is fitted to assert RL-R.

| Epoch B | L | M | Native raw long charge | Native full charge | Wrong-entry raw long |
|---:|---:|---:|---:|---:|---:|
|512|16|256|1/4|131/8|182|
|2048|16|256|37/64|1071/64|182|
|16384|64|256|1917/2048|10243/2048|not run|

Exact charge-budget arrays, carry and pair digests, source digest,
seams, countermodel and rank controls are in RECEIPT.json. The full
charge includes diagonal and short lags; it need not be near one at
these scales. The displayed long charge is a finite observation, not
uniform asymptotic evidence or a claimed proof of RO-R.

## Replay

In a complete checkout at this PR head, from repo root:
```sh
python -m unittest discover -s tests -p 'test_talisman*.py'
PYTHONPATH=. python research/2026-12-30/principia_reciprocitatis_langlandsianae/probe.py > /tmp/rl-replay.json
cmp research/2026-12-30/principia_reciprocitatis_langlandsianae/RECEIPT.json /tmp/rl-replay.json
sha256sum -c research/2026-12-30/principia_reciprocitatis_langlandsianae/SHA256SUMS
```
The probe's `--full` emits all serialized native and mutated tower
states, unwrapped carry tuples, conditional code nodes/levels and pair
records to stdout; summary goes to stderr. This may be large.
To reproduce the focused partial-mirror run, execute the same unittest
discovery after installing a module with name observational_succ and
__path__ equal to the absolute local observational_succ directory into
sys.modules. No missing dependency is simulated in the mathematical
modules or tests. Complete-repo validation remains outstanding.

All observed results are TESTED MODEL; RL-01–05 mathematical statements
stand or fall by their derivations, not the tests. RL-R, RO-R, CC-R and
OT-08 remain OPEN.
