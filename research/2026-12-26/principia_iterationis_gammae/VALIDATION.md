# Exact replay and limitations (2026-12-26)

Reproduced original 40 targeted tests on exact parent partial mirror, then added 7 targeted regression tests (47 passed). The workspace is a partial source mirror, not a Git checkout of the full repository; required scripts/verify_provenance.py, scripts/observer_foundations_probe.py, scripts/ordinal_succ_report_probe.py unavailable here (explicit missing-file errors). Repository-wide full suite and hosted CI not claimed. The exact source hashes were verified against GitHub parent. No source outside this research directory and additive tests/ledger modified.

From repository root:
```sh
D=research/2026-12-26/principia_iterationis_gammae
python "$D/circulation_probe.py" --out /tmp/ig_circulation > /tmp/ig_circulation.txt
python "$D/circulation_gamma_probe.py" >> /tmp/ig_circulation.txt
diff /tmp/ig_circulation.txt "$D/circulation_receipt.txt"
diff /tmp/ig_circulation/roundtrip_receipt.json "$D/circulation_summary.json"
diff /tmp/ig_circulation/roundtrip_27.json "$D/circulation_27.json"
python "$D/conjugation_probe.py" | diff - "$D/conjugation_receipt.txt"
python "$D/feedback_probe.py" | diff - "$D/feedback_receipt.txt"
python "$D/sheet_probe.py" | diff - "$D/sheet_receipt.json"
python -m unittest discover -s tests -p 'test_principia*.py'
```

Exact receipt scope:
- Circulation: 13 exploratory plus 100 contiguous holdout odd seeds; 563 + 2116 step marks, full and capped ternary transport exactly agree with independently computed direct trajectories. In exploratory: 319 unit exchanges, 244 complete exit segments, 29 equal-depth cases and one extra ternary carry; 477 bank-removal ambiguity guards, 563 wrong-letter rejections, 2304 fractional Gamma rational-entry checks. All 2046 nonempty two-letter words through length10 checked for positive E iff at least one a=1. Canonical 27 archive includes interval, raw/active marks and signed integer carry each step; --out additionally generates larger raw archives on demand, not committed. Paired phase reports computed using the actual source row plus known x; no independent hidden-state sensor.
- Conjugation: 5461 finite valuation words (including empty, alphabet 1..4, depth<=6), 1027 96-bit parity/inverse/shift cases, 3081 two-evaluation recursion tests, 40 finite operator identities.
- Feedback: 2112 single-step Gamma comparisons, 113 trajectories / 2679 steps, half-order selectors and causal inverse exact; homogeneous rather than reference next-state feedback. Includes a up to 128.
- Sheet: 153336 distinct positive prefix steps, 119477 sufficient ninth-power certificate hits with no false positive, 8256 strictly ascending negative-control steps, 5461 exact rational complex patch words, 256 illegal branch mutations, 1474 complete cylinder counts, 55 polynomial values and 11 monic eigenpolynomials, and shells with 64+1024+16384+65536=83008 odd integers (exact certified-word frequencies, tight finite upper bounds). Broader Chernoff-bound constants may exceed one for these small m; exact finite negative-binomial bounds are nonvacuous. Infinite proofs in the manuscripts do not rely on finite numerical scans.
- Proof triangulation: three independent bounded read-only tasks separately obtained distinct-prefix dissipation and conditional generating radii, complex sheet/coding classification, Haar affine transfer and tilted stopping proof. Same-source arithmetic tests are correlated. All final theorems rechecked for domain and quantifier; no claim of independence of same-model reasoners.
- Regression: 47 targeted tests passed. Replays for four previous receipt files byte-identical; JSON circulation records generated deterministically from the matching parent sources. Claims do not depend on a numerical estimate of Laplace asymptotic or a plot. Infinite proof boundary explicitly in FRONTIER.
