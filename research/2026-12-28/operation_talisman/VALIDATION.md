# Validation and delivery scope

Intake SHA: `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
Python 3.12.16, read-only partial mirror of authenticated donor blobs.
No modifications to inherited source or tests. Direct git remote access
failed on certificate validation; no certificate bypass was used. The
GitHub connector provides the pinned contents and research-branch writes.

Actually ran:
- all 9 new `test_talisman_overlap.py` tests;
- all 17 inherited `test_joint_observer_entropy.py` tests
  (26 combined local discovery outcomes, no errors/failures);
- original `research/main_xxvii/selected_pair_probe.py`: all three
  previously published fixtures and engineered controls reproduced;
- fresh exact overlap probes at X=1024 and X=8192, no phase resampling;
- second full probe replay byte-identical to RECEIPT.json;
- SHA256SUMS verification.

Source fixtures: 9 primes and 360 starts at X=1024; 51 primes and 2830
starts at X=8192. Both use M=16 by the prescribed scale, with M=256
off-schedule calibration. The synthetic locked comparison retains all
bank residues but deliberately changes the complementary entry and signed
forcing. It is not a counterfeit of the authentic four-pole source.

The repository-wide mandatory provenance, full unittest discovery, and
observer/ordinal scripts require a full checkout and were **not** certified
in this mirror. No global CI, Lean, asymptotic decay, or normality claim.
The full-checkout validation remains required at integration review.
