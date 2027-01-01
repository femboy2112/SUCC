# Ascensio V · Reproduction record

[Campaign](../../ascensio/ASCENSIO_V.md) · [Integration steps](README.md) · [Input snapshot](intake.json) · [Probe output](reference.json)

## Run from the repository root

The default checks use Python 3.10+ and the standard library. They do not require an installed project, a network, or a checkout of the draft branches.

~~~sh
python docs/integration/ascensio_v/verify_intake.py
result=$(mktemp)
python docs/integration/ascensio_v/probes.py > "$result"
diff -u docs/integration/ascensio_v/reference.json "$result"
~~~

[verify_intake.py](verify_intake.py) checks the frozen base and head relationships, all incoming PR file lists, unique packet directory coverage, shared paths, leaf chains, counts, a canonical digest and replay source pins. The digest detects accidental drift in the intake. Verify source provenance separately against the actual Git objects. A snapshot passing its internal checks does not show that any branch still points there.

[probes.py](probes.py) uses integers for classification and exponentiates the raw log-occupancy comparisons so they can be checked exactly. The full-bank selectors at the two tested scales use elementary upper and lower log bounds. The script refuses a prime if these bounds cannot decide the threshold. These fixtures do not estimate the asymptotic log-prime-weighted charge. The scan uses a direct local predicate for the necessary regeneration conditions. It checks only the specified finite population, retains chronological occurrence counts and treats right censoring as a failure. It also checks that the guard mutation fails and that identical observable coordinates can conceal opposite signs of the example quadratic form.

## Run in the full source environment

~~~sh
# After fetching the full donor histories
python docs/integration/ascensio_v/verify_intake.py --git
# After joining the relevant native code
python docs/integration/ascensio_v/probes.py --native
~~~

The Git mode compares the **pinned** DAG, ahead/behind counts, PR deltas, 30 copied blobs and the lengths and SHA-256 digests of 363 replay sources. It needs local donor objects, even after PRs have moved. It never fetches refs or changes a branch. Audit the live refs, final tree, current PR states, donor manifests, carried archives and mathematical claims separately.

Native mode requires the integrated #1224, #1244 and #1246 modules and their dependencies in the current checkout. Running it on the planning commit alone will report missing modules. It compares every forward pair class and both raw bin arrays at $X=1024$ with `common_bank_probe`. It compares direct and native event clocks on 3, 27, 195, 871, 1041 and 4017 and checks the return end at each live clock. Expect `native=true` and `native_seeds=6` in this mode. The raw sweep remains independent of these imports.

| Experiment | Finite observation | Mutation or scope |
|---|---|---|
| Joint observer | All three two-coordinate parity marginals agree, the triples are disjoint | Pairwise evidence misses joint incompatibility |
| Four-pole BBP | 3,964 forward pairs, 516 residuals, 66 in the descendant mode-three arc | Independent second scale 1177. Same-force wrong entry $1/3$. A specific missed pair is $(157,285)$. |
| Paid Collatz regeneration | 32,768 origins, 1,195,565 accelerated arrows, 597,887 returns, 3,089 qualifying occurrences, 1,790 scale ties | Dropping the chronological guard gives 341 violations. The same last arrow comes from different return starts. |
| Signed Weil model | Equal reports give values 1 and −1 while the blind axis has zero self-energy | Missing range term defeats a scalar-only Schur test |

## What ran before the planning PR

The intake used files from public repository objects at exact SHAs. An early 45-test check passed. The first expanded sparse run lacked older Ping-Pong and Oily–Macaroni dependencies and packet probes. The missing dependencies were restored, then both runs below used a separate settled tree. No assertion was edited.

The [source map](source_map.json) records relative paths, exact source commits, lengths and SHA-256 hashes for the 363 files in that subset. A PR value of zero denotes the pinned main. To reproduce the subset with full history, materialize each map entry by reading `git cat-file blob <source_commit>:<relative_path>` into a new isolated directory. Verify its length and digest before writing. Use an environment without an installed copy of another SUCC tree. Run the following inside that directory.

~~~sh
python -m unittest discover -s tests -p 'test_*.py' -v
python - <<'PY'
from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path('tests').resolve()))
names = sorted((p.stem for p in Path('tests').glob('test_*.py')), reverse=True)
suite = unittest.defaultTestLoader.loadTestsFromNames(names)
ok = unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
raise SystemExit(0 if ok else 1)
PY
~~~

**Observed on Python 3.12.16.** Normal discovery and reversed test-module order both passed the same 765 distinct test identities. There were 121 incoming test files and 15 additional methods in main’s `test_ascensio_observers.py`. These are order controls, not independent evidence for a conjecture. Both modes of the arithmetic probe reproduced the recorded counts. The [RM-05 replay](../../ascensio/v/WEIL.md) used a separate source-pinned subset with assertions enabled, NumPy 2.3.5 and `OPENBLAS_NUM_THREADS=1`. Use a disposable worktree when running its checker because it writes the adjacent certificate.

**Still required for the integration.** Full-history verification, donor-by-donor receipt checks, whole-repository tests, the CI matrix, named Lean declarations and independent proof review. The subset does not cover those. Review the [landing checklist](README.md) against the final commit.
