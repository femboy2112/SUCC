# TENSORIS ARITHMETICI — initial validation

Parent 1ee9f94c4044c84e4d32db603e665539a0f5d6c5. Partial connector-backed scratch only, no local Lean binary. Source reads at exact native head pins as in README; Paper XXIX retrieved from main with verified blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f, localization:rooms/blocks lines 45000–45250 and matching lines 71329–71815. Read sister #1255 NP and #1259 LH files directly at exact heads.

Executed `python research/2027-01-01/principia_tensoris_arithmetici/verify_tensoris.py` with stdlib exact Fraction and modular arithmetic, deterministic seed 20270101:

```
block rank vs independent kernel/annihilator: 2100 exact fields; 1116 good-prime certificates PASS
reversible operand/boundary shear, exact full payload: 1080 field cases PASS
metric-transport covariance and uncontracted exterior minors: 100 frames, 300 exterior identities PASS
same-kernel guard and missing-color mutation PASS
rank-loss, varying bad primes, isotropic Gram, metric deletion, trace deletion and char-2 controls PASS
5 exact groups PASS; no arithmetic localization, period or transcendence theorem assumed.
```

Prior head CI: Observational SUCC validation 53215802607 succeeded (catalogue repair validated), Fidelitatis and Germinis succeeded. Comparationis 53215802459 failed strict Lean lint at LimitisArithmetici.lean line 25 (unnecessary sequencing combinator); corrected in this packet without disabling warningAsError. Independent Pinned formal kernel/proposition exports 53215802448 failed; not touched. New TensorisArithmetici.lean is added to existing pinned Lean workflow and axiom inventory check; current status awaits hosted execution, no local kernel claim. Tests are local finite controls, not independent validation of Paper XXIX. No merge or external communication.
