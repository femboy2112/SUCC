# Catalog warning review

**OBSERVED** on `fc31c7d45528cc08d9d284be1dc9cad430e38d64`.
The complete warning arrays, claim rows and supplement descriptors were
equal on that checkout and both parents' lines of development at
`241b037fadb281c9c4f15d72e14f624cbec2b93b` and
`e83deba4744e6529796320031608fc4a5a6a6746`. All three use namespace
registry blob `396bd511d3042d5dacd6181a613b15b9857e4c88`.
These comparisons share the original catalog and source files.

## Why a current catalog reports 187 warnings

| Warnings | Cause | Donor check |
|---:|---|---|
| 44 | Supplement file has no namespace registration. Of these, 13 contribute raw catalog rows, 24 more have lines beginning with a pipe and seven have none. | [Active boundary](../CLAIM_SUPPLEMENT_ACTIVE_BOUNDARY_BARRIERS.md) uses prose. [All rank](../CLAIM_SUPPLEMENT_ALL_RANK_ADELIC.md?plain=1#L7) includes the title in the first cell. |
| 134 | A catalog row has no exact namespace. All 134 belong to the 13 files already counted above. None of these rows has multiple matching registrations. | [Carry and Pólya](../CLAIM_SUPPLEMENT_CARRY_POLYA_RESOLVENT.md?plain=1#L3) explicitly marks CPS references as research-local. The table starts at CPS-01 on line 14 and leaves CPS-12 open. |
| 9 | Registered namespace count exceeds the number of parsed rows. | The table below checks the actual first cells in each affected supplement. |

Summing file and row warnings as if they were distinct missing theorems
double-counts the same sources. A passing catalog freshness check verifies
regeneration, while these warnings describe unresolved attribution or
retrieval coverage. No donor or namespace assignment changes here.

## Where the 92-row count difference comes from

| Supplement | Declared | Parsed | Unindexed first cells |
|---|---:|---:|---|
| [Arithmetic resonance](../CLAIM_SUPPLEMENT_ARITHMETIC_RESONANCE.md?plain=1#L10) | 28 | 6 | 21 multi-part prefixes such as AR-PW-01 and the long suffix AR-CAPSULE |
| [Black Sun](../CLAIM_SUPPLEMENT_BLACK_SUN.md?plain=1#L14) | 32 | 16 | 13 multi-part prefixes and BS-A5a, BS-A5b, BS-A-trap. ALEX-CORR on line 76 has a different prefix. |
| [Classical Haar clock](../CLAIM_SUPPLEMENT_CLASSICAL_HAAR_CLOCK.md?plain=1#L7) | 8 | 0 | CH1 through CH8 |
| [Classical unit origin](../CLAIM_SUPPLEMENT_CLASSICAL_UNIT_ORIGIN.md?plain=1#L7) | 8 | 0 | CU1 through CU8 |
| [Miniature carrier](../CLAIM_SUPPLEMENT_MINIATURE_CARRIER.md?plain=1#L7) | 10 | 0 | MC01 through MC10, with MC10 before MC09 |
| [No Ghost](../CLAIM_SUPPLEMENT_NO_GHOST.md?plain=1#L29) | 19 | 18 | NG-PRIORITY exceeds the six-character fallback limit |
| [Prime clock projection](../CLAIM_SUPPLEMENT_PRIME_CLOCK_PROJECTION.md?plain=1#L7) | 10 | 0 | Ten titled cells with colons, including PSC-02b |
| [Prime completion](../CLAIM_SUPPLEMENT_PRIME_COMPLETION_OBSTRUCTIONS.md?plain=1#L7) | 7 | 0 | PC1 through PC7 |
| [Suzuki Markov gluing](../CLAIM_SUPPLEMENT_SUZUKI_MARKOV_GLUING.md?plain=1#L9) | 10 | 0 | CG1 through CG10 |

Across those nine files the audit finds 43 labels without a hyphen, 34
nested prefixes, ten colon titles, three labels containing lowercase and
two long suffixes. A cell with several features is counted once, in the
order tested by [the classifier](../../scripts/audit_catalog_warnings.py).
These 92 cells exactly account for the **count** gaps. Matching a count
does not authorize a namespace or establish independent mathematical claims.

## Reproduction and review boundary

```sh
python scripts/build_math_memory.py --check
python scripts/audit_catalog_warnings.py
python -m unittest discover -s tests -p 'test_catalog_warning_audit.py'
```

The middle command prints a JSON inventory with all affected files,
line numbers, candidate cells and pattern counts. It checks supplement
hashes, raw row locators and namespace membership, then reconciles the
entire warning multiset. New or suppressed warning types require review.
The first command independently checks catalog freshness against the
worktree. Both use the same registry.

**Next falsifier.** Try a bounded parser for registered unhyphenated
numeric labels on only the five affected files. Require an explicit
per-file review, compare every row to its donor bytes and retain the
original bare spellings. Reject a prefix collision with an unrelated
packet and a claim outside the declared range. Treat the 44 file
registrations separately. No global fallback widening is justified by
these counts.
