# Validation

Partial connector-backed worktree: exact parent source blob 34cb7b64f6975e05586ec220a4655961a8e7b636. No imported paths edited; ledger append only. Python standard library.

Commands from repository root:

    python -m unittest discover -s tests -p 'test_principia_solenoidis_adelici.py'
    PYTHONPATH=. python research/2026-12-26/principia_solenoidis_adelici/probe.py > /tmp/solenoid-replay.json
    cmp /tmp/solenoid-replay.json research/2026-12-26/principia_solenoidis_adelici/receipt.json

15 focused tests pass: brute birth scans, source equality, historical conductor, top-digit formula, independent sheet table, signed lifted CRT and fractional characters, norm clocks, mixed joining control, paired Collatz words, exact runways, birth charts, finite 27/31 trajectories and general signed swaps. Exact receipt includes 512 source rows, 457 first powers, 113725 large-prime residue checks (175 genuine cancellations), 33190 top-power and mutated first-lane checks (2298 deeper powers), plus second packet's 1000 pair examples, 400 long finite runway cases (5535 macros), 3282 adjacent swaps and exhaustive two-step +4 check for odd seeds below 50000. Logs are ordinary floating diagnostic values only; proofs are in README.

Required full-repository commands (provenance, full unittest discovery, observer foundations, ordinal probe) cannot be run in this partial mirror; not certified. No Lean kernel check or hosted CI assertion. Scope of claims and hostile controls in CLAIMS.md. Full selected angular/Gamma estimates, π normality and Collatz convergence remain OPEN.
