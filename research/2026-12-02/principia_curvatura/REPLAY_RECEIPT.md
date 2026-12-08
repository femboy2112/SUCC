# Exact committed-source replay receipt

Initial commit 66aca151addce96168f892999f99d18979472c3f. Exact-base comparison showed 7 added files, 0 modified/deleted, one commit ahead of #695. Main remained 81be6b897ae980b801a3b9de9e22ef81e8360bfb.

1. Python oracle: initial local blob 831b7229f185c28e4a6dcb02904e6a07b974cd0c differed from committed blob 918563955ac3464dc494d356aeceb28223a15659. Fetched exact base64 remote content, decoded in container, verified git hash-object = 918563955ac3464dc494d356aeceb28223a15659. Diff was one blank line before n=3. Re-executed the exact remote bytes with Python 3.13.5: PASS, 5,832 models, 52,488 ordered pairs, 1,024 F2 linear models, 1,375 signed square loops.
2. Node: reconstructed committed probe.js bytes from read-back, verified git hash-object = 7a07199960cd180978595e7c75d0e1062d5567ab (matches GitHub), ran Node v22.16.0. All output exactly matched VALIDATION.md, including 256 Hankel models, 625 square Hodge cases and 4,096 binary port/target cases. Node CLI is now actually tested on exact committed bytes.
3. New distributed_closure.py locally executed, Python 3.13.5, local git blob 06771c11900eb2de1ac5f14df6166a87cdb7b7e5. Output:

```
exhaustive three-state models=5832, joint-closure checks=46656
fixed-seed larger models=4096, one-shot local closure gaps=1047
commuting control: one-shot classes=4, joint classes=5, rounds=2
```

All probes mathematical; sampled model gap counts are descriptive of that fixed pseudorandom fixture only. No independence claim across overlapping test sets. The larger fixtures were not blind preregistered. Full repository checkout remains unavailable due DNS. No full AGENTS/CI/Lean verification, physical sensor authentication or arithmetic advance claimed. The prior validation file remains a truthful chronological receipt of initial execution, superseded only for exact-blob replay status.
