# Validation and scope

Pinned source main: 58fc90ef24ef75d0dd070b023979db06a1524b5d. This additive packet changes no baseline source, core tests, frozen archives, canonical registry or headline claim. It is intended for a draft PR, not an automatic mainline promotion. Registry/integration navigation should be handled at the next owner-approved integration.

Local execution, 17 December 2026:

- `python3 -I -B probe.py --write` and independent byte-replay `python3 -I -B probe.py --check` passed.
- `sha256sum -c SHA256SUMS` passed. The receipt enumerates exact signed Fourier vectors, acceptance-fiber and coloring checks, arithmetic inverse replay, finite-field serializations, covariance and moment comparisons. See receipt.json for precise numbers and controls; these are finite corroboration, not proof beyond the manuscript hypotheses.
- Root scripts `verify_provenance.py`, `observer_foundations_probe.py`, `ordinal_succ_report_probe.py` each exited 0 on the clean pinned baseline and the additive worktree; provenance reported SOURCE_PROVENANCE_VERIFIED.
- Vendored SMPTeX source guard from the companion TLICA checkout, `python TLICA/scripts/math_guard.py SUCC/research/2026-12-17/principia_grammatica --strict-portable` from the shared parent directory, reported zero findings on the packet before this validation note. Source validity is not rendered GitHub inspection; rendered status UNVERIFIED.
- Root unittest discovery was launched at the pinned shallow checkout. At packet preparation its final verdict had not been established; no full suite success is claimed. Any subsequent outcome is to be attached to the draft PR with its scope and failures. The packet has no new root runtime imports.
- Companion TLICA research note: local `make validate` passed before and after note/link addition; no changes to frozen foundations.

All proofs are AI-assisted self-contained derivations; exact finite probes are separate executable checks but not independent human or third-party review. No new grand mathematical conjecture, physical mechanism, runtime performance claim or empirical cognitive claim is certified by this validation.
