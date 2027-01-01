# Validation protocol

Connector-backed additive work on the pinned CSU parent. The previous turn's direct git HTTPS certificate failure excluded a fresh authenticated full checkout; no bypass attempted. The exact parent packet local copy was compared to the Git blob ids and source checksum manifest. Parent standalone suite: 7 groups PASS, receipt byte-identical.

Run the new standalone probe within a full checkout at this packet's directory:

```sh
python probe.py > /tmp/mcf.json
cmp RECEIPT.json /tmp/mcf.json
sha256sum -c SHA256SUMS
```

Local connector-backed run used `python matrix_packet/probe.py --parent packet/probe.py`. The first run caught an incorrect **expected test** character: 7 is a nonresidue modulo 11. Corrected expectation (0,-1) at source; then all tests passed. No production equality or theorem was weakened. Further ports/switch and gauge checks added and rerun. The probe compares chart coordinates to the exact parent module, literal step oracle to maximal-run closed form, frame maps to actual integer endpoints, group Walsh transform to signed componentwise transfer, and endpoint gauge conjugacy. Fixed RNG 771122 generated 384 256-bit holdouts. Counts in RECEIPT.json: 8191 nonroot grid rails, 340 short words/1020 literal tape replays, 1500 tower checks, 1023 frame grid sources, 4095 pole seeds/16380 pairs of source/target charts, 511 transfer histories, and 64 arbitrary-window root-shadow lengths. Sector census is observed, not a distribution or theorem. Exact arithmetic: Fraction and integer only.

Full root AGENTS gates, full Git ancestry verification, Lean and hosted CI not run on this partial packet. No merge/release. The finite tests are exact checks, not universal proofs or independent human reviews.

Final settled replay: five new test groups PASS, exit 0; receipt byte-identical to the prior run, all seven packet file checksums verified. Parent comparison enabled. The chart pair census counts the four combinations exactly; history count is seed count, not a claim about distinct orbits.
