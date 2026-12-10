# Validation and receipt

The parent probe is imported from the adjacent principia_virtualis dossier. Run from a checkout:
    python research/2026-12-08/principia_virtualis_ii/probe.py
    python research/2026-12-08/principia_virtualis_ii/probe.py --holdout

Both commands ran to exit 0 locally with the executed parent probe from #765. Local Git blob hash of this exact probe.py: 74dc103ff122cacbae3f23a05df1b31f594f66de. Full output files were saved locally (Git blob hashes receipt.json 84d1b4b9e73292e45cc8ba67f730e8aa6e2adedd and holdout_receipt.json 6431ce0714b4fa394ca986a263ffd9e7985e3a1f). The reproducible summary below records the run; not a claim the raw JSON files are committed.

- 860 exact quartic kernel identities, 40 uniform grid mean checks and 58 signed rational cloud comparisons.
- 3,276 exact chirp autocorrelation histogram checks, using cube-root triple cancellation without floating trigonometry.
- Eight actual terminal depth/unit checks and independent modular residue reconstructions; 5,598 exact primary reciprocity identities over B=32,64,127,256,511,1024,1536,2048. Direct Fraction recurrence, local primary inversion and actual carry word agree. The ramp no-floor transfer is checked with exact rational bound on all eight.
- 27 modular divisibility witnesses for the complete-cycle progression t=2+j*124740 with s_max=0. The proof covers any fixed finite bank, not just these finite witnesses.
- New exact moment-tape holdout on B=192,256,384,512; total 1,344 delayed comparisons, 48-bit downward quantization and the inherited explicit error 16/2^48. Every lower/upper threshold count agreed.

| B | E(word), rounded | Ramp J(word), rounded | h=1 depth | c mod3 | h=1 paired amplitude (FLOAT) | h=1 projection bound (FLOAT) |
|---:|---:|---:|---:|---:|---:|---:|
|32|0.0048632089|0.0120282219|4|2|0.1521801|0.5356208|
|64|0.0012944567|0.0041389351|5|2|0.0659668|0.6178879|
|127|0.0005189325|0.0016271244|5|2|0.0542469|0.4634658|
|256|0.0004133502|0.0013794525|4|1|0.0277372|0.1478272|
|511|0.0002058842|0.0006201983|7|2|0.0283938|0.6831351|
|1024|0.0000676176|0.0001590088|7|2|0.0136201|0.4899316|
|1536|0.0001161969|0.0002503163|7|2|0.0219454|0.4133852|
|2048|0.0001652760|0.0001783256|7|1|0.0362376|0.3479850|

The E/J entries are rounded views of exact rationals. The clock contrast values are floating diagnostics; they check the algebra and the size of the projection bound, not an asymptotic statement. The changed-complement lock has h=1 paired amplitude >0.999 on all eight shells. The test also exercises h=3,9 where reduced ternary depth is sufficient.

| B | M_B(0.01) | M_B(0.005) | M_B(0.002) | M_B(0.001) | J_B(0), rounded |
|---:|---:|---:|---:|---:|---:|
|192|192|192|164|98|0.0006168609|
|256|256|256|214|104|0.0008832877|
|384|384|384|380|328|0.0008143092|
|512|512|512|509|447|0.0006179305|

All counts use the entire L=B bank, certified against the rounding error. They are finite observations, not evidence sufficient to certify the required omega(B^(1/4)) limit.

Scope: no full checkout, root/provenance/Lean campaign, independent referee or CI claim. One initial container invocation failed because streaming exec was unavailable, before a test ran; the subsequent nonstreaming subprocess runs returned exit 0. The full parent and donor asymptotics are inherited, not independently reproved by these finite probes. No changes to the original source or main. No selected count bound or normality proof. The exact source-target debt and TC-04 complete-versus-incomplete obstruction are retained.
