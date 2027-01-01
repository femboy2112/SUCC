# Validation receipt

## Scope and actual execution

Strict TLS git access failed certificate verification; no bypass. Two separately fetched, byte-verified source dependency mirrors at #1192 (41 code/test blobs) and #1196 (68 code blobs), plus the original ledger blob, under the GitHub connector. No full root checkout, repository-wide provenance script, observer/ordinal probes, Lean or hosted CI certified. See SOURCE_BLOBS.txt, PROVENANCE.md. The draft PR changes only additive research/code/tests and an append-only ledger entry.

- Baseline RZ: **7 test methods passed**, including full original-zero native source, determinant, history branch, seam and mutation controls.
- Pontium: **8 new test methods passed**. Combined targeted suite **15 PASS**.
- N rail: 1,024 pairing/unpairing cases; 201 signed integers; length-framed zero and nonzero tuples; 486 neutral pair cases and authentic natural origin/clock code checks.
- Exhaustive finite reference: all 256 length-four words mod 4, all 4 cut exclusions, direct ordered equality/purity comparison, exact row-normalized squared tensor amplitudes and path products, marked partition reconstruction and rank bounds. Independent direct sums and native RZ atlas checks rather than fitting a population law. All full weighted Haar identities checked.
- 32 seeded held-out 48-mark atlases with independently chosen H, 64 fixed-source odd-integer tape controls; raw/completed native atlas at m=6,7,8 in tests, and m=7,9,10 in compact replay. These are finite chosen windows, not claims about asymptotics or normality.
- Spectral alias: length-eight counterexample has same signed and positive lag polynomials for all H=0,…,7. Terminal purity 22/64 for both; minimum bond dimensions 4 and 3. Missing, duplicate and non-equivalent cut tape rejected.
- Coherence: positive Bell, dephased, sign-flipped and imaginary relative phase controls. The imaginary-phase Bell shares both computational populations and equal Fourier probability with dephased; pair quadratures and negative partial transpose block discriminate them. Direct independent Hadamard contraction for real controls. No physical state preparation or general density-matrix PSD oracle claimed.
- Collatz: compare a standalone literal recurrence (both PP C and B lanes, rebased right frames, signed Gamma impulses, rank profiles and stopped merge convention) with the authenticated RHB/RH sister source on **69 seeds, 3,315 compared actual edges**. All raw frame fields and four signed Gamma arrays agree; 5 complete inverse-cone silent family controls at R=2,3,4,5,8 have sole arrival. The R=4,5,8 controls give identical paid 4-bit/4-trit aperture reports at native Talisman epoch 61, including clipped shells, despite different true recharge. Mutated carry and underpaid odd epoch rejected.
- CRT unique lift: 201 integer cases with adequate bound; underpayment and inconsistent height rejected. A true merger and a finite censored pair must not be identified.
- Compact receipts byte-identical on repeat; full-mode m=5 parsed and digest-verified: 65 complete source rows, both raw and completed graph mark/cut payloads, all 37 bipolar tapes plus 5 hostile silent tapes, total 3,360,061 bytes. Full payload intentionally not committed; deterministic replay and hashes preserve access. The entropy calculations are rational; logarithms are mathematical readouts, not floating-point proof inputs.

| native B | L | M | H | F_B raw | W_B raw |
|---:|---:|---:|---:|---:|---:|
| 128 | 8 | 16 | 1 | 21/32 | 673/256 |
| 512 | 16 | 256 | 2 | 1/4 | 10309/2048 |
| 1024 | 16 | 256 | 2 | 5/8 | 23125/4096 |

Raw and certified completed spectra agree on these finite windows; no assertion of general agreement. The receipts preserve separate chart populations, all excluded boundary debts, RZ charges, shell imbalances, rank histograms, and digests of complete marked source. The exact affine source does not become a random ensemble.

## Reproducibility

From the proposed branch root:

~~~sh
python -m unittest discover -s tests -p 'test_talisman_riemann_zappa.py' -v
python -m unittest discover -s tests -p 'test_talisman_entanglement.py' -v
P=research/2026-12-30/principia_pontium_entanglementi
PYTHONPATH=. python "$P/probe.py" > /tmp/pontium.json
cmp /tmp/pontium.json "$P/RECEIPT.json"
# Full payload, including exact BBP rows, signed Collatz carry and N rail marks:
PYTHONPATH=. python "$P/probe.py" --epochs 5 --full > /tmp/pontium-full.json
# Separate checkout/mirror pinned to #1196; script verifies each source blob.
PYTHONPATH=. python "$P/sister_probe.py" /path/to/pinned-sister > /tmp/sister.json
cmp /tmp/sister.json "$P/SISTER_RECEIPT.json"
sha256sum -c "$P/SHA256SUMS"
~~~

The inherited full-suite gates in AGENTS.md should be executed in a genuine full checkout. No universal arithmetic, physical, or model-learning endpoint promoted. New assertions and proofs are scoped to finite prepared states, exact paid arithmetic comparisons, and conditional spectral implications.
