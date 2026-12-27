# Scope, validation and replay
- Remote base: DT #1125 at da746b9c2a939ef2bd4dffe6544a28d5d74014bc. Local verified synthetic mirror: fc85594f. SSL certificate validation prevented direct git access; no verification bypass. 19 additive CA/DT files fetched from the exact parent, byte-matched by Git blob hash. 38 controlling source blobs checked against the exact remote parent, see SOURCE_BLOBS.txt.
- `python -m unittest discover -s tests -p test_principia_reciprocitatis_talismanis.py`: **PASS 9 methods**; exact finite field identities, 340 word phase checks, independent 128-word affine replay, 16-block holonomy, source aperture controls, mixed frequency orbits, covariant Gamma specialization, real/polar oscillator charge action and two adversarial aliases.
- Parent regression methods: CA 8, DT 8, FR 7 — PASS (23); 32 focused methods including RT.
- `python research/2026-12-26/principia_reciprocitatis_talismanis/probe.py`: PASS. Two runs with byte-identical receipt sha256 db411d6bcc5802cd1c1654c12c3d69d6e62ac5c68241b51e6c9442074b142870; exact exhaustive nonzero field multiplication permutation checks, 48 signed Gamma + same-source port cases, 384 fresh signed seed holdouts (1,152 modular endpoint replays), 128 oscillator covariance checks, 1,152 cyclotomic multiplication checks, 16 commutators through block 17, group sizes 110/156/8580, and mixed Fourier orbits 1/10/12/60/60. The seed tape digest and root/full-lift aliases are recorded in receipt.json.
- `python scripts/verify_provenance.py`: PASS (72 source items, 55 mechanical namespace migrations).
- `python scripts/observer_foundations_probe.py`: PASS (script exit 0; its own open statuses retained).
- `python scripts/ordinal_succ_report_probe.py`: PASS (script exit 0; no new positive definiteness claim).
- `python -m unittest discover -s tests -p 'test_*.py'`: **UNVERIFIED** — timeout exit 124 at 100 seconds on local mirror. Partial progress with no failures emitted before cap is not full success. No CI claim.

Controls: unwrapped signed payloads and carries preserved, false rational fixed point alias at 5/7 vs 1, same full lift/phase/rank/finite affine projection with differing carries, missing/insufficient aperture and undefined local coefficient reductions, alternating rather than scalar carry, phase Frobenius with incorrect fixed gauge, same-source mutation rejected. The finite checks are not independent proofs of global asymptotic behavior; the general statements have elementary derivations in README, with inherited FR/CA/DT premises explicitly named. No physical or universal conjecture is promoted.

Replay in repository root:
```sh
python -m unittest discover -s tests -p test_principia_reciprocitatis_talismanis.py
python research/2026-12-26/principia_reciprocitatis_talismanis/probe.py
sha256sum -c research/2026-12-26/principia_reciprocitatis_talismanis/SHA256SUMS
```
