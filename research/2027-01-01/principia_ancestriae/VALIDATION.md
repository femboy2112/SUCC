# ANCESTRIAE — verification and scope
2027-01-01. Parent 17cba9c35a76fcf325f1dc72a94f135b86b2f4d1; new sources are additive, historical files unmodified. The repository-shaped scratch checkout is partial. No global admission.

## Archive receipts

34 source records across Collatz, SmartAlgebra, FuckingRH and SUCC were retrieved at their exact listed commits or PR heads. In particular: original Collatz July source and its predecessor import have identical Git blob; the two SmartAlgebra heads have commit times 2026-09-16T09:57:42Z and 09:59:46Z; ten legacy/imported historical sources were fetched at FuckingRH #1 head and their blobs compared with #7; all five frozen Oct 10 predecessor sources were verified against the source import manifest; ten Oct 11–13 SUCC dossier blobs were fetched at their respective PR heads. The 42 prompt indices are from the existing Oct 7 reconstructed register; no fresh claim of 42 original conversation messages being independently recovered. Archive scope and missing first J*0 literal/raw export are in README and SOURCE_PINS.json.

## Executed math and provenance tests

Command: `python verify_ancestriae.py`, in this directory. Exact Fraction arithmetic for rational tests, mpmath 1.3.0 at 55 digits for numerical checks; numerical convergence checks are not interval certificates. The finite local tests use a polynomial denominator multiplication and formal log derivative via reciprocal series independently of the proposed harmonic coefficient formulas. No fitted nontrivial zero data or external gamma-independence input.

```
source-map schema: 34 pins / 4 repos, 42 original-register entries, repeated July blob PASS
  This checks structural integrity only; remote source verification was a separate read.
finite poles and independent exact reciprocal/log: 720 jet coefficients PASS
negative-offset deletion changes every retained jet exactly PASS
reflected rows: 864 exact pairs/degrees incl shared-gauge mutation PASS
independent Gamma Taylor / finite tail bound: 84 numerical comparisons PASS
5 groups PASS; analytic proof and source-field relation claims remain paper-level.
```

## Recovered exact-head CI status and correction

Prior LIMITIS commit 17cba9c35a76fcf325f1dc72a94f135b86b2f4d1:
- [Comparationis run 53213972474](https://github.com/femboy2112/SUCC/actions/runs/53213972474) failed in `Verify exact formal kernel and axiom inventories`; log job 164789037873 explicitly says `LimitisArithmetici.lean:3:0: error: invalid 'import' command, it must be used in the beginning of the file`. The previous Comparationis theorem step output precedes this error. Corrected by moving the import first and adding two scalar reflection identities; this new module must be rechecked at the new head. No analytic Gamma result is in Lean.
- [Observational SUCC run 53213972452](https://github.com/femboy2112/SUCC/actions/runs/53213972452) failed at `python scripts/build_math_memory.py --check`; source provenance step succeeded. The generator traverses research, handoffs, formal in that order, using Python Path component order. Reconstruct the exact delta against the pinned base catalog with this comparator, check its base ordering, and calculate exact source bytes/hashes and first headings from the branch's changed files. This is a catalog repair, not a proof admission.
- [Pinned formal kernel run 53213972447](https://github.com/femboy2112/SUCC/actions/runs/53213972447) failed the separate admission environment_sha256 comparison after rebuild/export; no changes to unrelated formal admission or admitted source hashes.
- Fidelitatis, Germinis, One Object II, Institute, Collective observer workflows succeeded at the prior head. Those statuses are scoped to their actual checks; neither the external proof nor AN-02/03 has been Lean-verified.

This packet repairs the first two observed failures without modifying frozen historical sources or weakening CI. Exact-head CI will establish whether those repairs suffice. No public outreach/merge, and no assertion about training provenance.
