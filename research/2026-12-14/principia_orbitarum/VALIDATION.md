# Validation and provenance receipt

Parent: `6f920cf68306867ca3fdcb9aba0cd554f14c3db6`, draft #929, `femboy2112/SUCC`. Research date: 14 December 2026 (America/New_York). No main merge.

## Reproduction

From this directory, with Python 3 and SymPy 1.14.0 for the third probe:

```sh
python probes/central_descent.py
python probes/minimum_capacity.py
python probes/orbit_probe.py
```

Each command emits JSON. Compare with the respectively named `*_receipt.json`. All three probes were replayed under Python 3.12.16, with SymPy 1.14.0, and their outputs matched the stored receipts byte for byte. Threshold decisions, rational controls, matrix identities and polynomial checks are exact. The displayed decimal sufficient-cone slope in the central receipt is a convenience evaluation, not a decision or an interval certificate.

| Probe | Scope | Counted check invocations |
|---|---|---:|
| central_descent.py | Actual seeds 1–4096, prefix depths through 64; domain/source controls; exact 31 prefix | 884128 |
| minimum_capacity.py | Exact upper/lower bounds and all admissible minimum candidates for seven disclosed nodes; rational pigeonhole control | 165083 |
| orbit_probe.py | All words through 12 for rotation and denominator strata; cycle polynomial/moment/origin checks through 9; independent matrix/SNF equations through 7; mechanical words through length 160; rational Gamma products; commutation countermodel | 71677 |
| Total | These finite scopes only | 1120888 |

Counts are implementation-defined check/update invocations, not independent experiments or distinct theorems. Candidate simulation updates are included in the second count. The proofs in THEOREMS.md establish the infinite statements; finite sweeps are error-detecting controls. Same-model helper derivations were reviewed and reconciled, not counted as independent literature evidence.

The central probe also checks a 200-step finite prefix of 31. The all-time no-central-line statement uses the proved repeating $1\leftrightarrow2$ tail after step 67, not an extrapolation from those 200 observations. The interval table is a selected-node audit, not an exhaustive check of every period at most 485.

## Full repository validation boundary

The available workspace contains the fetched research files, not a complete repository checkout. A direct Git read failed with `SSL certificate problem: self-signed certificate in certificate chain`; TLS verification was not disabled. The following root suite therefore was **not run** in this round:

```sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

Only additive research files and additive supersession notices on the previous research report are proposed. No imported theorem text, frozen provenance file, application code or root test is changed. The full required suite remains an integration prerequisite. Standalone probe success is not a substitute for that gate.

## Source treatment

The actual branch head and AGENTS.md/METHOD.md were read. Knight's primary publisher description/snippets and the Simons–de Weger author PDF were consulted; the report identifies exactly which classical comparison each supplies. No claim of reading Knight's unavailable full text. The central universal proof, quotient functional, packet trace, word-exchange identity and minimum-interval argument are all displayed, so a reader can check them without relying on a helper or on a source label.
