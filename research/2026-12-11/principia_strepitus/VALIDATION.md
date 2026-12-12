# Reproduction and proof boundary

Branch **research/causal-noise-bbp-strepitus** starts at Main XXVIII, commit **129234acb83f00ba3f25647b67b89bcedcc143a2**. All added files are under this dated research directory. Historical imports, root code, workflows, prior packets and the canonical ledger are unchanged. Validation used Python 3.12.16 and Node 24.24.0. No laboratory measurements, hardware build, proof-assistant verification of the new arguments or external peer review took place. Generated receipts check finite identities and implementations. They do not prove the limit statements.

## Local replay

Run these commands from the directory containing this note. Assertions must be enabled. The runner uses fresh Python processes with interpreter environment overrides disabled.

~~~sh
python replay.py
sha256sum --quiet -c SHA256SUMS
~~~

The first command reruns eleven deterministic probes without network access or sibling Git objects. For a checkout containing the exact objects below, their merge bases, and Node, the extended command is

~~~sh
python replay.py --siblings
~~~

[The recorded extended run](validation/replay.txt) reproduced all 14 JSON receipts byte for byte. The last three runners execute pinned revision programs from temporary directories. Their own comparisons have the scoped exclusions below. Shared author, code or source ancestry preclude treating runs as independent mathematical witnesses.

| Probe | Test and interpretation |
|---|---|
| [Gaussian](gaussian.json) | Integrate the half-line through radius 27 using 3,072 Taylor terms with directed integer rounding at 760 bits. Bound the remainder by the next integrated absolute term and the tail by $2^{-27^2}/54$. Squaring yields a rigorous independent enclosure. Both it and 155 rational BBP terms certify the same 160 hex places of $\pi/16$. The reported decimal integers delimit the two enclosures after scaling by $16^{166}$ and rounding out. Four deterministic seed controls test the pathwise code. |
| [Fold](fold.json) and [triad](triad.json) | Rational pairs, inverse bounds, sign and scale mutations, all 4,096 atoms of a small finite output experiment, 96 carry settings, Machin interval cuts and the diagonal bias. The signed statistic can be negative at finite size. |
| [Boundary](boundary.json) | Three finite windows. The two variance ranges use directed rounding including the zero-prefix allowance. The gap bound in billionths retains only tested directed pairs and uses $1-\cos(2\pi t)\ge8\|t\|_{\mathbb T}^2$. The rank test checks 960 records. |
| [Resonance](resonance.json) | Each CRT row records depth, multiplier, circuit, extended flag, primes, row count and edge checks. Polynomial rows record depth, circuit, floor of phase times $16^5$, floor of variance times $10^6$ and the hash of integer numerator coefficients. Full rational probability polynomials omit the zero cylinder as in ST15b. |
| [Aperture](aperture.json) and [diagonal](diagonal.json) | Exact Fourier packet controls on circles and finite-word support counts. The common-mode momentum fails to detect 640 nonzero relative contrasts. Check 2,016 seam cases in the digit transfer and 149 deliberately adapted offsets. |
| [Vacuum](vacuum.json), [lamina](lamina.json), [pin](pin.json), [overlap](sibling/overlap.json) | See the finite sections of the associated [array](VACUUM.md), [common tape](LAMINA.md), [selected clocks](PIN.md) and [Abel](FRONTIER.md) proofs. The arctangent enclosures share arithmetic methods across several tests. The direct Gaussian integration above is a separate series. |

## Concurrent revision checks

- [#887–892](sibling/receipt.json) records exact head hashes, merge bases, module suites and isolated replay counts. #892 shares #888, and #888 includes #887. For #889 and #891 the equality checks remove interpreter and timing fields. See the [runner](sibling/sources.py) for the exact file selection.
- [#893–895](sibling/latest.json) replays #893 at f6cc4a2e, #894 at 30737706 and #895 at dd562623. The first and third match their reported probe output. The #894 vacuum tests match after elapsed-time normalization and its independent report matches bytewise. #894 includes #888. #895 includes #893. The entire #894 suite of other research programs is outside this focused replay.
- [VG-09 and #896](sibling/oscillator.json) separately checks the new #894 concurrent script at 33a2c9f9, then runs #896 at 2c7f8354. The latter executes five tests and its original 572 assertions, including 40 floating diagnostics. The comparison excludes the floating section. Those diagnostics confer no proof status.

## Root validation

The [single-process standard discovery run](validation/discovery.txt) returned zero after 1,205.932 seconds with 15,092 discovered tests, 15,090 passing and two skips. The initial baseline and the later discovery run use the same unchanged root code and tests. The three required scripts returned zero. [Provenance](validation/verify_provenance.txt) covers 72 items, including 17 byte-identical research archives. [Observer](validation/observer_foundations_probe.txt) and [ordinal](validation/ordinal_succ_report_probe.txt) retain their original scope and caveats.

~~~sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
~~~

A separate module-sharded replay is preserved in [0](validation/0.txt), [1](validation/1.txt), [2](validation/2.txt), [3](validation/3.txt), [4](validation/4.txt), [5](validation/5.txt) with [exit indices](validation/status). The six disjoint selections cover 15,092 cases. Two existing Lean receipts in shard 2 skip because pinned Lean 4.14.0 is unavailable. The temporary missing-catalog line is the intentional stale-detection case in the root test_math_memory module. An initial attempt to retrieve the runner from a missing remote tracking name yielded an empty file. It was discarded before counting any tests. The retained [runner](replay_repository.py) came from the prior Collatz work at 1f6c9f32. The selected test counts and ordered test identifier hashes are in the logs. From the repository root use

~~~sh
export PYTHONPATH="$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for i in 0 1 2 3 4 5
do
    python research/2026-12-11/principia_strepitus/replay_repository.py "$i" 6 || exit 1
done
~~~

The six shards were run concurrently. Raw timings and temporary paths vary. Hosted Actions status is separate from these local receipts. No manual workflow dispatch or merge was performed.
