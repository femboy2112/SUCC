# Validation

The GitHub connector established main at 52ae61d28721afcf42dc6316aaab008d1ef2da91, branch policies and exact source paths. Local clone discovery found old worktrees; they were not touched. Direct HTTPS git ls-remote failed certificate verification; no TLS bypass. This is an additive connector-backed packet, not a full local checkout.

Executed in the packet:
```sh
python probe.py > RECEIPT.json
python probe.py > /tmp/csu-replay.json
cmp RECEIPT.json /tmp/csu-replay.json
sha256sum -c SHA256SUMS
```

Seven exact unittest groups PASS; deterministic receipt reproduced byte-for-byte. The literal divide-out oracle is compared with the valuation step; rational arithmetic checks the native reduced row separately from the partial fraction sum. Fixed 200-bit heldout seed generation uses seed 7711. Checks include 1,000 row equalities, 2,048 chart seed grid and 512 200-bit holdouts, 4,096 carry triangles, 510 complete signed words through 8 blocks with 1,530 concrete replays, 2,046 periodic charge words, all 60 CRT units, 16,384 modular seeds, 4,000 whole-row prime-port checks (two primes each), and 64 arbitrary-window root-shadow lengths. Controls: wrong row/shift, invalid chart/domain, 11 rail exit, finite endpoint alias, actual unmerged root shadow.

These are exact finite tests, not independent witnesses to a universal proof. Root AGENTS required validation, Lean, full Git ancestry/provenance verification and hosted CI have NOT run on this connector-backed packet. Adoption/merge requires the full checkout and those gates. No main change is requested.
