# Validation record

**OBSERVED in this checkout.** Linux, Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0, Node v24.24.0. This packet changes no core code, current tests, imported data, workflow or dependency manifest. The proof files are research manuscripts. No Lean proof or independent peer review is claimed.

## Focused replay

With the dependencies above, run from this directory without Python optimization.

~~~sh
sha256sum -c SHA256SUMS
python replay.py
~~~

[replay.py](replay.py) reruns all eleven programs and compares their complete standard outputs with the adjacent JSON files. [All eleven matched byte for byte](validation/focused.txt). A byte mismatch is an investigation trigger. Some floating diagnostics can vary by platform.

| Program | Finite scope or discriminator | Output |
|---|---|---|
| [parallax.py](parallax.py) | 91,388 steps, 45,914 covers, sign and slope mutations, mergers and signed controls | [JSON](parallax.json) |
| [quant.py](quant.py) | 2,464 nonmerged rows and 1,536 exclusions, ordered profiles, synthetic determinant and failure controls | [JSON](quant.json) |
| [cycles.py](cycles.py) | 3,223,687 checks including rational necklaces through length 14 and 12 longer holdouts | [JSON](cycles.json) |
| [survivors.py](survivors.py) | 1,187,995 checks of words, cylinders, collisions, boxes and large lifts | [JSON](survivors.json) |
| [green.py](green.py) | Path, rational matrix, exterior leakage, disconnected mutation and crossing-cell calculations | [JSON](green.json) |
| [inverse.py](inverse.py) | All 118,098 unit lifts. The minimum certified integer ratio is $1908612040946713/1897155873000000>1.001$. I2 specifies the construction, integer bounds and verification | [JSON](inverse.json) |
| [action.py](action.py) | 13,625 exact assertions and two numerical diagnostics, including control orientation and work | [JSON](action.json) |
| [diagonal.py](diagonal.py) | 567 literal lifts, nine exact symbolic addresses with rational error budgets, loop, ray and inverse tests | [JSON](diagonal.json) |
| [floor.py](floor.py) | 228,097 literal products and pullbacks, dyadic counts, rise holdouts and a repeat falsifier | [JSON](floor.json) |
| [exit.py](exit.py) | Every record through 1,024, four delays, 4,096 diagonal estimates, selected independent backward and forward calculations, cycle and escape mutations | [JSON](exit.json) |
| [fibres.py](fibres.py) | 12,953 marked inputs, 403 finite weighted comparisons and larger exponent holdouts | [JSON](fibres.json) |

The programs intentionally exercise different calculations of the same identities. Some share mathematical derivations. Five parallel research passes used the same model family and therefore cannot serve as blind independent referees. The finite integer witness in I2 is part of a proof because the lift argument exhausts a stated finite quotient. Sampling long paths is not such a certificate.

## Replaying the sibling manuscripts

From the [pinned sources](PROVENANCE.md), run the listed programs inside each sibling packet. For example, in a clone with the PR refs accessible, from the repository root use

~~~sh
packet=research/2026-12-11/principia_reciproca_collatz
sha=9944b5bb396dfef93661979e68b57800a9ef9b15
git fetch origin refs/pull/880/head
tmpdir=$(mktemp -d)
git archive "$sha" "$packet" | tar -x -C "$tmpdir"
(cd "$tmpdir/$packet" && node probe.js && python independent_probe.py)
~~~

Use the pinned SHA even if the live PR head has advanced. The [comparison](validation/comparison.json) records both raw file hashes and **every** unequal parsed JSON field in pinned-then-replayed order. Whitespace differences alone can change the byte hashes.

| PR and fresh stdout | Observed result |
|---|---|
| [877](validation/principia_vinculorum.json) | 465,404 assertions, parsed JSON identical |
| [878](validation/principia_parallaxeos.json) | 72,729 assertions, 16 floating fields differ by at most $1.12\cdot10^{-16}$ |
| [879](validation/principia_convolutionis.json) | 93,618 assertions, parsed JSON identical |
| [880](validation/principia_reciproca_collatz.json) | 51,412 exact and 972 numerical checks, four Fourier error fields differ by less than $1.16\cdot10^{-31}$. [Python rational and symbolic output](validation/rcx_py.txt) |
| [881](validation/principia_superstitum.json) | 4,578 assertions. Stored receipt adds the base SHA. [Python verify_pressure.py output](validation/st_py.txt) uses fractions through depth 128 |

## Repository validation

The first pass used the four commands in [AGENTS.md](../../../AGENTS.md). The [provenance verifier](validation/verify_provenance.txt) passed on 72 items including 17 byte-identical archives. [Observer foundations](validation/observer_foundations_probe.txt) and [ordinal SUCC](validation/ordinal_succ_report_probe.txt) exited successfully.

The first [unsharded discovery](validation/suite.txt) ran 15,092 tests with one error and two skips. A subprocess in the pre-existing meta-choice test could not import the local package. The [direct reproduction](validation/meta_err.txt) and [corrected subprocess](validation/meta_corrected.json) isolate the missing search path. With the repository root on the Python path the [entire affected module](validation/meta_retest.txt) passed 11 tests. No source patch or test exclusion was used.

The corrected broad rerun used [repository_replay.py](repository_replay.py) on the unchanged core during this campaign. It repeats full discovery and assigns sorted module names round-robin to eight processes, retaining the original order within each. All eight reported 15,092 discovered and together selected 15,092. **15,090 passed, two skipped, zero errors or failures.** The R26 and R27 Lean receipts in shard 2 require Lean 4.14.0, unavailable in this environment. The logs preserve test ID digests, warnings, skips and durations. Absolute machine and temporary paths in the test logs are replaced by placeholders.

[0](validation/shard0.txt) · [1](validation/shard1.txt) · [2](validation/shard2.txt) · [3](validation/shard3.txt) · [4](validation/shard4.txt) · [5](validation/shard5.txt) · [6](validation/shard6.txt) · [7](validation/shard7.txt)

Reproduce from the SUCC root with the repository test dependencies installed. The single-process route is

~~~sh
export PYTHONPATH="$PWD"
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
~~~

For the corrected split route replace discovery with the following Bash block.

~~~sh
export PYTHONPATH="$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
dir=research/2026-12-11/oily_macaroni_collatz
pids=()
for i in {0..7}
do
    python "$dir/repository_replay.py" "$i" 8 >"/tmp/succ-shard-$i.txt" 2>&1 &
    pids+=("$!")
done
failed=0
for pid in "${pids[@]}"
do
    wait "$pid" || failed=1
done
test "$failed" = 0
~~~

The final focused replay includes the first-exit construction and the subsequent fibre comparison with #882. Broad discovery does not discover these standalone programs. Intermediate research commits skipped the long workflow. The review commit and one mathematical follow-up after #882 leave normal GitHub triggers in place. These receipts concern local execution only.

## Second investigation · local execution

The [new ledger](ROUND2.md) identifies the inputs used by each proof. The six concurrent research passes share a model family. Distinct scripts and algebraic checks triangulate the claims but do not supply a blind referee.

* [20 complete stdout matches](validation/round2/focused.txt) from the current replay driver. The eleven-program report above belongs to the first investigation. New programs are records, rotations, windows, horizon, flux, bridge, shell, gains and coupling. Rerun with the same command. [bridge](bridge.json) includes a full joint input scan and mutations. [gains](gains.json) includes both kinds of collisions. [shell](shell.json) and [coupling](coupling.json) use rational or integer arithmetic.
* [Z6](FLUX.md) has a separate optional C++17/OpenMP replay. Its integer pass checks 387,420,489 lifts. Two reconstructions in the producing pass and a fresh compilation in the integrating pass matched [the same output](flux_level18.json) byte for byte. [SHA-256](validation/round2/level18.txt). These are runs of one implementation. The analytic argument does not rely on the generated integers.
* [Source verification](validation/round2/verify_provenance.txt), [observer foundations](validation/round2/observer_foundations_probe.txt), [ordinal report](validation/round2/ordinal_succ_report_probe.txt) and the full repository discovery split by module as above, changing the range to 0 through 5 and the divisor to 6. [Process statuses](validation/round2/status) and [six logs](validation/round2). All 15,092 selected, 15,090 passed, two [skips](validation/round2/shard2.txt) for missing pinned Lean 4.14.0. This was the second investigation's baseline on the prior packet. No core, discovery tests or dependencies changed in this round. The added standalone tests run separately. No clean unsharded rerun or hosted workflow success is inferred.
* For each of the [four pinned siblings](PROVENANCE.md), tests ran on extracted copies, with the previous packet and working branch left intact. The sibling receipt filenames below refer to this investigation's outputs. For #884, discovery with pattern test_oily*.py passed [16 tests](validation/round2/884-tests.txt). Its [probe](validation/round2/884-probe.txt) ran 343,055 assertions. [Full JSON](validation/round2/884.json) matches the sibling data except Python version and two timing fields. The sibling level-16 search was not rerun. For #885, Node [probe output](validation/round2/885.json) matches the stored JSON. For #886 the Python [probe](validation/round2/886.json) matches the parsed receipt, and [symbolic output](validation/round2/886-symbolic.txt) matches bytewise. For #887 isolated discovery of test_cucc.py passed [six groups](validation/round2/887-test.txt). None of this merges or signs off the sibling drafts.

### #884 terminal-phase correction

**Observed and refuted in this finite scope.** The latest [probe](https://github.com/femboy2112/SUCC/blob/b3add1d30103c73060dfe8865cddcfbf691d14cc/research/2026-12-11/oily_macaroni_collatz_moonshot/tightness_probe.py) reproduced its [output](validation/round2/884-tight.txt). The path helper excludes the first pin, which is 2 on every tested path. The continuation therefore starts with parity 0 and then 1. The probe appends 1 and then 0. Reproduction alone missed this.

In [bridge.py](bridge.py) the separate implementation scanned all odd starts from 3 below $2^{20}$ for first descent time at least 100. It computed the number of distinct windows two ways, by the corrected parity continuation and by counting distinct labels modulo $2^n$. Those methods agree on all 229 paths. The old padding changes 136 of those counts. At 10087 the length-10 count changes from 136 to 139. The minimum window-count to low-label-count ratio changes from $37/14$ to $183/70$, the median stays $176/35$. [Both versions and witnesses](bridge.json) are retained. This leaves the qualitative warning about richness intact. The sibling was not edited.

### Failed probe assumption retained

An initial assertion expected equal-length collisions in the five small AG enumeration cells. None occurred. Distinct lengths did collide. A search using positive forward prefixes then supplied the 33-odd witness at gain 157 in AG4. The final probe verifies both actual paths from scratch, including their strict inequalities, and reports the five original maxima without assuming they exceed one. No claim about a smallest collision is made.
