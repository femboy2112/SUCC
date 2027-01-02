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

### First hosted Tensoris replay

Exact head 723b2d90ece4dfed95dcee1e86c9ce3315fe88fb, run 53231166315, job 164844347864, compiled Comparationis and corrected Limitis; all twelve Tensoris theorem terms elaborated and printed inventories with only standard axioms (propext/Classical.choice/Quot.sound or no axioms). Strict run failed only at unused [DecidableEq m] in tensor_transport. Removed that unused instance without weakening strict lint. Added pair_rank/block_rank to attempt direct finite dimension proof using actual projections and the quotient by range d. This extension requires fresh hosted verification; do not count the first failed run as a clean certificate. Test steps were skipped at that head; local exact receipt remains valid.

Exact head 8632a45fbf9f9e64570120dd7631a815287ebdfa, run 53231588419/job 164845703709: all twelve original Tensoris proofs again have clean inventories and no linter error; the added pair_rank/block_rank proof elaboration reached rank-nullity after constructing both ranges and injectivity, but Lean reported stuck finite-dimensional metavariables at the two calls. Supplied explicit field, domain and expected rank-nullity types in the next revision. Do not treat the failed run's automatically inserted error placeholders as valid proofs.

Exact head 309b0b733f7692629f3a8f8c7f14b47d4ba51adf, run 53231874865/job 164846611340: strict initial twelve proofs still clean. Additional nested rank-nullity calls exhausted default typeclass/whnf heartbeats while inferring the third nested kernel. Replaced unnecessary second rank-nullity calculation with the direct linear equivalence onto the range furnished by injectivity, and bounded the elaboration-only heartbeat budget for the finite rank section. No linter or axiom relaxation. Fresh exact-head check required.

Exact head 66f6cdbfd8d76051fe84ae4ea8d15cde096b0c84, run 53232190682/job 164847614860: pair_rank now elaborates with only standard axioms; strict lint rejected unnecessarily assumed finite-dimensional codomain instances W,Z. block_rank reached its final natural-number arithmetic but omega treated the let-bound q and its definition as distinct atoms. Removed the unnecessary codomain assumptions, and changed the goal explicitly to the identical let-bound quotient before omega. Twelve initial theorems still clean. No relaxed lint or added proof axioms.
