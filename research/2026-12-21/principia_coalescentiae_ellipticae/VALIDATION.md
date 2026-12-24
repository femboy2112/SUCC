# Exact validation on the pinned parent and additive packet

Parent commit: 02483afecd05226a0f98a581b34824718a6135b5 (tree b890c3245f59dffb249ac9cd8f02a2102caf2af3). Main XXXI observed at 58fc90ef24ef75d0dd070b023979db06a1524b5d; #975 separately observed at bd8057da3893a0463e8fba99db27d59565ef2a0d. No publication beyond the authorized separate branch and draft PR.

Direct Git clone had failed in the continuing workspace (TLS certificate chain); reconstructed a checked subset through the GitHub connector at the pinned commit, not an exact full local checkout. All 72 import-manifest artifacts were blob-hash verified, as were fetched parent instruments and directly used BBP sources. Initial subset discovery ran 240 tests with two fixture errors (missing parent receipts/probes); fetched their exact pinned dependencies, then both parent elliptic tests passed. No software corrections to inherited files. The final reconstructed-subset discovery ran **242 tests in 88.854s, OK** including the two new replay tests; this is not the full 15k+ exact-head suite or hosted CI.

Commands run from reconstructed root, with existing test extras (SymPy 1.14.0):

- python scripts/verify_provenance.py — before and after rc 0, 72 verified imports, 55 mechanical migrations and 17 unchanged archives.
- python scripts/observer_foundations_probe.py --output ... — before and after rc 0, outputs byte-identical.
- python scripts/ordinal_succ_report_probe.py --output ... — before and after rc 0, outputs byte-identical.
- PYTHONPATH=. python research/2026-12-14/principia_renormalizationis/cheb_shadow_descent_probe.py — rc 0; 29,999 rational phase brackets/weighted gaps; 89,989 literal comparisons; original controls reproduced, including 27/31 local-only.
- PYTHONPATH=. python -m unittest discover -s tests -p 'test_principia_elliptica_spectralis.py' — 2 passed after fetching exact missing fixtures.
- PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py' — final reconstructed subset, 242 tests OK. This includes both new exact byte-replay tests for RECEIPT.json and STALL_RECEIPT.json. Full repository-wide discovery outside the reconstructed subset was not run and no full-suite or hosted-CI result is claimed.

Main finite receipt:
- 56 generic rational-function jet-pair checks and six independently decoded residues; all leading signs as well as orders.
- 11 exact Gamma/Jacobi/trace and ideal-quotient orientation comparisons modulo p^2.
- 2,046 distinct word signatures through length 10, 258 one-bit mutations (residue-equivalent jets rather than giant materialized series).
- 9,999 literal RN-oriented shadows, 19,990 shared ticks, 5,000 odd-reference rows; 12,201 signed mismatch tick checks.
- 18 arbitrarily precise joint false closure controls at increasing finite conductor sizes.
- 128 genuine BBP source steps and 384 matched-shift conductor checks, three source formulations.
- 150 higher-jet seam reset checks; native 27/31 source-below witnesses, plus held-out finite scan of roots 1005..11997 step 6, cap 96 source ticks/24 rail ticks: 110,203 actual ticks, 22,880 rail-window comparisons, 2,061 same-prefix gates where SX was silent. This counts gate encounters, not distinct sources; no coverage claim.

Separate stall receipt: 4,999 initial residue-2 points, cap 40 return blocks, 79,509 stall blocks, 73,571 two-tick loops of which 35,598 all-even. Conservative count-only budget 0 strict-capture witnesses; refined budget retaining the all-even category 51. These are finite receipts, not evidence that selected upper stall rent has been proved.

Proofs are AI-assisted, not independently peer-reviewed. No external proof or theorem priority claimed. See local claims ledger. Public publication authorized explicitly; no merge, tag, release, Wiki changes or canonical status promotion.
