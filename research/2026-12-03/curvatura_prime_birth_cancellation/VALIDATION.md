# Actual validation and reproduction

2026-12-03. Local container Python 3.13.5, stdlib. Commands run:
    python probe.py > receipt.json
    python carry_oracle.py > carry_receipt.json
Both completed successfully. git ls-remote failed with Could not resolve host: github.com; connector is used for exact pinned reads and additive writes. No local full checkout, root AGENTS gates, CI, Lean or independent referee asserted.

Local executed Git blob hashes:
- probe.py 08e96f4c2385fc294035493adf71009369972e45
- receipt.json 268a941cc77e2803ae7d1c3890c332f32c6c1e8b
- carry_oracle.py 9780eca4924c5426a2c3476d524e4a2d9e82beaa
- carry_receipt.json d8b1eea12b42f8109be087f7f4bf53b0dbbc9d4f

Executed source terms 32,784 (original four-pole vs combined Fraction formula, divisibility by common odd lcm); 128 direct Fraction modular replay checks; 10 selected-source shell/stride configurations at B=256,1024,4096,8192,16384, p=1,4, d=16,a=0. Common denominator bit length 378217. The optimized sweep uses floor(2^80*V_n) obtained from exact modular recurrence; same-sign flooring errors give pair displacement error <2^-80. Lipschitz constant of signed kernel <=2b^2+2. Therefore each reported normalized gap is outward certified within (2b^2+2)/2^80; block sum divided by N^2 has the same upper error since sum L_j^2<=N^2; subtraction pays both. Nano fields [lower,upper] are integer billionths. The within-block upper and ensemble mean upper are rational certified upper bounds, not actual ensemble experiments at those huge group sizes.

Actual fresh prime arrival checks 440, 366 imbalanced. Four exact rational shadow seeds, with initial floor counts 7,13,26,52 respectively, strict source-only enclosure and explicit denominator height. 328 full-shell prime congruence checks plus eight CRT reconstructions. Synthetic finite 48-member unit family: exact cross expectation zero; independent direct pair expectation matches full ensemble sum; tested conditional drift/variance bounds. Not blind independent authorship. No claim to have sampled large conjugate groups; the analytic contraction proofs replace that enumeration.

All counts have overlapping scopes. The computations falsify naive pointwise/termwise claims, not asymptotic normality. The proofs do not depend on fitted rates. Probe code plus compact raw receipts included; connector read-back hashes to be checked before opening the draft. No earlier theorem, source, protected provenance, runtime, CI or main file altered.
