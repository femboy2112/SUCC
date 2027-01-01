# Ascensio V · Archive acceptance record

The frozen [intake](intake.json) and the [live cut](LIVE_INTAKE.json) address different dates. The live record preserves both comparison bases and observed branch bases. It records the Git parents independently of citation edges. All 119 earlier heads are reachable. Twelve independent donor tips cover 109 incoming comparisons and 283 distinct commits. The five exceptions are the same [parked commits](../../PARKED_WORK_NOTE_2026-12-18.md) already excluded at the earlier landing.

## Source preservation

Run the reconciler against the last donor join recorded in [PROGRESS.md](PROGRESS.md). At that commit the 1,303 non-shared comparison paths retain their exact modes and object IDs. The five other paths are the four reconciled ledgers or navigation documents and the root README. The root README preserves the campaign route and adds Talisman to the existing π navigation. The donor ledgers are additive. Each conflicted shared insertion was carried with its heading and surrounding text. The three transported ledger sections from #1204, #1206 and #1208 appear once. Their 60-line splice in #1211 and both histories remain in the Git objects. Checks for unique incoming text and earlier ledger text use the original comparisons.

The repeated donor names refer to separate source contexts. #1211 copied 30 byte-identical paths outside the shared ledger. The receipt verifies those blobs at their pinned commits. It does not infer ancestry from the copy. The [source registry](../../principia/SOURCES.tsv) records all comparison origins, including both sets of recipients, and the intake retains the unique packet paths.

Twenty donor whitespace diagnostics are visible in the full archival diff against the plan commit. The imported objects keep those bytes. The reconciled documents and new files pass their diff checks. Later test-harness adaptations retain the original pinned versions and only scope imports during replay.

## Recheck the inputs

~~~sh
python docs/integration/ascensio_v/verify_intake.py --git
python docs/integration/ascensio_v/reconcile.py --archive <last-donor-join>
python docs/integration/ascensio_v/verify_receipts.py
python docs/integration/ascensio_v/probes.py --native
~~~

The archive verifier ran on the original Git trees. It verified 1,064 checksum entries across 100 pinned occurrences of 97 distinct manifests, 93 parts in 11 groups and 60,845,412 decoded canonical bytes. Packed hashes were compared with the original declarations where available. In #1207, #1209 and #1211 the source pins declare per-part hashes without a separate aggregate compressed hash. The aggregate hashes in the receipt are measurements.

The native comparison and standalone replay agree on the tested arithmetic. The native run adds the four-pole comparison and six clock controls without a theorem status change. The #1246 conductance and #1244 mantissa primary receipts reproduced byte for byte. The nine detailed mantissa receipts and the #1224 residual and #1211 transplanted decoder payloads reproduced from the exact pinned tree in disposable output. These replays cover the listed sources. [Nine additional exact receipt comparisons](DONOR_REPLAYS.md) cover all four integration waves and record the gzip-header runtime difference for #1230.

## Import-order control

Full discovery exposed cached modules named `bipolar`, `rigidity` and `exhaustion` from older packets. Under full discovery, #1138 and its downstream test wrappers now scope the donor-module aliases and restore the incoming module objects and search path when the wrapper exits. The 19 adapted wrappers retain their original assertions. Donor research blobs are identical to their originals. The isolated incoming and historical-control subset passed 851 tests in both module orders. Clean full discovery is a separate check on the landing candidate.

The repaired archive rehearsal used source assembly commit `0e67da90fed1b1ade2fbc53123140f379027f041` and working tree `902ce724eaba4e29fe499eff2798c1393de11fc4`, including the regenerated registry and 19 scoped wrapper changes. From editable installs, the full command `python -m unittest discover -s tests -p 'test_*.py' -v` passed 18,309 tests on Python 3.10.22 and 3.13.5, with two skips on each. The other 54 runnable validation workflow commands also passed on each version. The rehearsal tree differs from the final integration commit, whose own CI is the landing gate.
