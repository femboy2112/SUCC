# TALISMANIS validation

Parent #779 at 243b3cd0d3962b53e5e7805d19117f5b3be9d610; #778 read-only donor. No frozen file, main or canonical status changes. The standard-library probe and its exact executed receipt are bundled in exact_replay.zip.

Reproduce in a scratch directory:
    python -m zipfile -e exact_replay.zip /tmp/succ-talismanis-replay
    cd /tmp/succ-talismanis-replay
    python probe.py > replay.json
    diff receipt.json replay.json

Final local run exited zero. The initial smaller probe also passed; added weighted Green and current checks and reran. The original zero-seeded rational recurrence and CRT word are computed from the source formula; no digit oracle. Checks:
- 654 exact prime-power progression autocorrelations, 40 zero-mean and 16 constant-port controls; varied nontrivial strides and exact cyclotomic coefficient reduction.
- 4,032 actual mixed reciprocity, 4,032 binary-label, 64,416 lag/stride conductor identities (911 finite constant-lag incidences retained) on B=64,127,256,513,1024,2048, h=1,3,5,9 and J=1,3,5,15.
- 6 exact weighted mixed Green inequalities, with positive drive derived only from the actual low binary label; exact group mass upper bounds for full subgroup lock controls.
- 18,711 exact checkpoint coverage checks.
- Six local complex response profiles and 24 complex current diagnostics. These are FLOATING diagnostics (including rounded displayed Green energies), not interval-certified upper bounds. The local asymptotic exponent is a paper proof, not a fit to this finite data.

| File | Git blob | SHA-256 |
|---|---|---|
| probe.py | 4fcf6bbaacc69178353734937ef731081796a39d | 2287e085411dbb76aa647acd1ff5cb0bb18f876998df27316894ff300eee8738 |
| receipt.json | a77c29f2467e71019d0c81384497c0283651be8b | cc9b7172742bfa55c463f638489b8228e08798598062458e6ed39b39e278a8f5 |
| exact_replay.zip | 282d54dd132f4b34051f6d038604e2ab3e5e5b12 | b9dac1934097c5049b884c9306043d12a9ab3edc1ff7c90bbf73934d32e241ef |

No full repository checkout, root suite, provenance replay, new Lean verification or independently dispatched referee/agents. No new CI success claimed until observed. The finite checks verify identities and controls, not selected asymptotics. Main and frozen source unmodified. Selected susceptibility/current and all normality gates remain OPEN.
