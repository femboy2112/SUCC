# Validation — exact finite receipts

Executed locally, Python standard library, exit 0. Command: python probe.py. No floating-point digits, fitted constants, or random seeds. Two JSON arrays are printed.

| B | Bank | Min distinguishing | Returns in middle half / interior returns | Exact fourth-moment numerators (each half) |
|---:|---:|---:|---:|---:|
|32|9|8|15/30|496|
|64|19|17|33/62|2016|
|128|37|34|65/126|8128|
|256|66|63|131/254|32640|
|512|125|122|258/510|130816|

Checks: exact rational extraction at every clock and bank prime; exact terminal-lock bank vanishes; dyadic-lock bank unchanged; rigorous circular distance bound; exact two-step primary transport; modular pair-sum collision enumeration through B=128 (larger B use the proved no-wrap criterion); exact rational Green projection polarization at B=32,64. Fourth-moment numerators for larger B are formula-derived, not separately enumerated.

Independent small-window modular multiset enumeration at B=32:

| k | stride | window | distinct multisets |
|---:|---:|---:|---:|
|1|1|12|12|
|2|1|12|78|
|3|1|12|364|
|4|1|12|1365|
|15|1|12|7726160|
|16|2|6|20349|
|17|2|6|26334|

These test the integer collision mechanism, not the asymptotic PNT or concentration inequality by sampling. All finite assertions passed. The packet is additive; no imported paths changed. The available execution environment did not replay the full repository's four required validation commands or Lean builds; integration must run them before merge. No CI result asserted. The earlier conversational numerical claims should be treated as unverified until this executed receipt; these are the actual reproduced checks.

Proof audit: all new estimates are paper deductions; no proof-assistant certification. The strong same-prime dyadic lock is mandatory in future testing. No independent human referee pass. No claim of mathematical priority.
