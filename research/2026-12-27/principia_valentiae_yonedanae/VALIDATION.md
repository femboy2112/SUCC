# Reproduction and scope

Base: consolidated SUCC main 52ae61d28721afcf42dc6316aaab008d1ef2da91.
Research branch only; no main merge or release. The full Git clone failed
TLS certificate verification in this executor; certificate checks were not
disabled. Instead fetched a minimal native dependency tree from that exact
commit via GitHub connector and matched every file's Git blob hash.
SOURCE_BLOBS.txt records what was actually replayed. The scratch mirror is
not a full worktree or history; no repository-wide test result is implied.

Executed in Python 3.12 from mirror root:
- packet probe: PASS (receipt.json, deterministic exact integers/Fractions);
- unittest discovery: 27 tests PASS (26 existing marked affine/Ascensio
  observer tests + 1 new packet wrapper); full repository suite not available;
- scripts/observer_foundations_probe.py: exit 0;
- scripts/ordinal_succ_report_probe.py: exit 0;
- scripts/verify_provenance.py: BLOCKED (partial mirror lacks historical
  IMPORT_MANIFEST.json and archived artifacts); full CI requested on PR.

The direct literal step oracle does not call the affine compiler.
Literal orbit enumeration and finite geometric-tail enclosure test different
implementations than the phase formulas and survival table recurrence.
The geometric-tail enclosure uses independent literal inverse lifts and
known omitted mass. These are not independent human/model auditors.
The data in receipt.json comes from the executed probe, not fitted claims.
The 500-contact partial weight is a lower sum, not a complete support audit.

The old Collatz sources in SISTER.md were read from GitHub main, pinned by
blob and used only for research alignment, not replayed or relied on for
the proofs. No old repository was modified. The earlier approximate r=5
growth example is corrected to 1.2409131648374934e72.

No canonical mathematical promotion. Full repository test/provenance sweep
remains necessary before merge.
