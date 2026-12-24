# Validation and publication boundary

Parent #979: ea72fd6ba23bbce7b9d6f8e04430f377230a0b5b, tree
088b9b8369c17165abc0b3b368d66e179853372f. Parent #979 draft, #975 Claude
consolidation bd8057da3893a0463e8fba99db27d59565ef2a0d, #976
4af2919504c6a619b20de03da0cccfd32991884f, and main
58fc90ef24ef75d0dd070b023979db06a1524b5d observed unchanged before publication.
Separate branch/draft PR authorized by maintainer. No merge, tag, release,
historical change, canonical status promotion, or changes to earlier paths.

## Scope

Reused the pinned, hash-checked reconstructed subset from the preceding session
(see parent validation). Git clone had failed on TLS in that session, so it is
NOT a full checkout. The subset includes the prior donor packet, prior 242 tests,
the literal BBP source and imported artifacts. This work adds only the new
packet and one test file. Full repository test suite and hosted CI not claimed.
The publication commit uses the exact remote parent tree, not the reconstructed
subset as its base.

## Executed commands

From reconstructed root:

- python scripts/verify_provenance.py — rc 0, 72 manifest artifacts,
  55 mechanical namespace migrations and 17 byte-identical archives.
- python scripts/observer_foundations_probe.py — rc 0.
- python scripts/ordinal_succ_report_probe.py — rc 0.
- python -m unittest discover -s tests -p test_principia_categoriae_originis.py
  — 8 tests, OK (0.103s).
- python -m unittest discover -s tests -p 'test_*.py'
  — **250 tests, OK (136.959s)** on the reconstructed subset.
- PYTHONPATH=. python research/2026-12-21/principia_categoriae_originis/probe.py
  — rc 0; exact byte comparison with RECEIPT.json rc 0.

## Controls and discrimination

The whole affine cylinder m=16q+3 is checked on formal coefficients,
with holdout q=7, 17, 379, 12345, 2^64+1 and very large integer inputs
used in different tests. The word compiler is checked against the independent
closed polynomial expansion through length eight. Illegal parity, nonconstant
parity charts, nonpositive sources, no-meeting paths, noninteger and empty
equalizers, and noninjective or wrongly labeled statistical correspondences
are rejected. The m=2 singleton and all-length obstruction have analytic
proofs; the 80-step check is only a regression guard. The auxiliary
0,-1 parity obstruction is proven in OC-06, with finite R=1..19 checks.

The discovery instrument authenticates residue charts by exact coefficient
equality, with 1776 of 8192 residue classes covered through s=13 by its
specific same-slope fixed-word search. This is not an all-source proof or an
estimate of eventual integer convergence. The zero-forcing gauge control keeps
all multipliers and zero seed; the independent four-pole formula agrees with
the pinned natural machine at 40 steps and the unchanged readout distinguishes
all 40 from the zero-forcing mutant. Additional tests use 73 steps.

A cyclic hexadecimal order-two de Bruijn stream has 256 distinct words and
a 256/256 valid time matching (finite positive control). Constant and periodic
streams of length 256 have 2 and 30 nonzero cyclic count defects, respectively,
with zero complete-cycle matches (negative controls). This matcher is only a
converse witness; selecting matches by their known labels is not a source-native
proof of normality. No pi empirical digit distribution is claimed.

## Boundaries

Proofs are AI-assisted, not independently peer reviewed; no priority claim.
Universal successor descent and native time transport remain OPEN. Local
formal-group claims depend on the pinned parent lemma; no new independent
verification of every elliptic theorem is claimed. The receipt checks exact
integer algebra and logical failure controls, not the global conjectures.
