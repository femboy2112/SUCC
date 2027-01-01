# Ascensio V separate Lean builds

Scratch checkout `6efb7b1690ba54a009ca952862331ea1b1125f32`. The six Lake projects, their manifests and corresponding workflow files are identical to the Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`. Lean 4.14.0 is compiler revision `410fab728470`. Its official archive SHA-256 `320f18e7d58271d95fced740522b5a5ed41b85b2af5bf0e8ab9a8dbc380e450a` equals the workflow pin.

All six Lake manifests resolve exactly the same nine repositories. Mathlib's tag `v4.14.0` resolves to `4bbdccd9c5f862bf90ff12f0a9e2c8be032b9a84` and agrees with the projects that directly name that commit. The eight transitive commits coincide. A single dependency tree was shared across six scratch project directories.

| Project | Pin in Lake config | Hosted command after cache setup |
|---|---|---|
| `mathlib_bridge` | tag `v4.14.0` | `formal/kernel_audit/generate.py` and admission check |
| `cloud_schur` | commit `4bbdccd9` | Consolidated in `formal/kernel_audit/generate.py` |
| `slope_rigidity` | commit `4bbdccd9` | Consolidated appraisal and dedicated `formal/slope_rigidity/check.py` |
| `exterior_rigidity` | commit `4bbdccd9` | `formal/exterior_rigidity/check.py` |
| `duck_pi` | tag `v4.14.0` | `formal/duck_pi/check.py`, `scripts/check_pi_source_genesis_lean.py`, `scripts/check_cyclotomic_selected_lean.py` |
| `swarm_topology` | commit `4bbdccd9` | `lake build SwarmTopology SwarmPolicyCompactness SwarmX01CompletionTransport` |

The seventh toolchain file is Lean 4.19.0 for `obstruction_synthesis`. It has no Lake package or Mathlib requirement. At compiler revision `6caaee842e94`, both `RepairKernel.lean` and `DiscoveredInstance.lean` pass with warnings as errors, their enabled axiom scans pass, and the deliberately false theorem is rejected. The official archive downloaded from the workflow URL has observed SHA-256 `6fe3ce97a58f44e2b3567d455b994eacec5bfe9ae7774f2a573444480ba813fe`.

All seven formal record parser tests passed. The Swarm lexical audit and its mutation controls passed, and Lean 4.14.0 compiled all four standalone `formal/Swarm_*.lean` files.

Compiler and kernel logs are under `/workspace/scratch/ascensio-v-lean-logs`.

## Dependency cache

All nine source revisions were checked out and independently matched to the manifest with tracked worktrees clean. The `mathlib_bridge` cache executable compiled on Lean 4.14.0. Its configured Azure artifact cache returned HTTP 403 on the proxy connection and delivered zero of 2,005 requested objects. The FRO cache hostname present in that pinned Mathlib source was reachable, with HTTP 404 on the exact requested 4.14.0 object for `Mathlib/Data/Nat/GCD/Basic.lean`. This establishes cache unavailability in this run. The local source-build check uses the recorded commits directly.

## Successful source build

On the exact shared pins, `lake --no-cache build SwarmTopology SwarmPolicyCompactness SwarmX01CompletionTransport` completed successfully. A bounded first invocation compiled 664 of 730 jobs, and a resumed invocation reused those compiled artifacts and finished the build. All three target `.olean` files are present. The log includes upstream and project linter warnings. The checkout and all nine dependency tracked files remained clean. See `swarm-topology-source.log` and `swarm-topology-source-resume.log`. This independently verifies the topology kernel targets while retaining the committed manifest in place of re-resolving dependencies.

## Successful slope kernel audit

The dedicated `formal/slope_rigidity/check.py` completed at the pinned Lean 4.14.0 revision. It reused the source-built dependencies, produced all nine exported propositions and rejected both source mutants `missing_reducedness` and `oversized_gap`. The observation reports `KERNEL_CHECKED_NOT_AUTHORITY_ADMITTED` and has SHA-256 `b6cd508bf90c1a06c01cd95134ecf2f335c3a048da80e2ec202571d558641e93`. Logs and record are under `slope-rigidity/` in the audit log directory.

The standalone Duck/pi prerequisites `FutureSafeForgetting.lean`, `DuckPrinciple.lean`, and `DuckObserver.lean` also compiled using the exact Lean 4.14.0 compiler and scratch `LEAN_PATH`. Only pre-existing unused-variable warnings appeared in `DuckObserver.lean`. See `duck-standalone/`. These are preliminary modules of the Duck/pi workflow, which also has a separate Mathlib-backed audit.

## Successful Mason–Stothers bridge stage

The consolidated audit built `MasonStothersBridge` from the same pinned source tree, and its export parser accepted all five bridge propositions and their axiom inventories. A separate workflow-equivalent invocation of `lake env lean controls/WrongSource.lean` rejected the module with the expected `type mismatch` at line 44. See `consolidated/mathlib_bridge-{build,exports}.log` and `mason-wrong-source.log`. This verifies the bridge stage independently of whether the full three-project admission command completes.

The consolidated command then reached its 780-second bound during the CloudSchur source dependency build and exited 124. That run emitted no full three-project attestation, and the admission command consequently did not run. The successful Mason logs and the separate slope record remain available. CloudSchur itself has no recorded Lean source failure from that bounded run.

## Successful exterior kernel audit

The dedicated `formal/exterior_rigidity/check.py` built against the same clean pinned dependency tree and exported all 11 propositions. All three mutation controls were rejected: `shared_prime_overclaim`, `nonstrict_determinant_bound`, and `false_nonsingleton_arithmetic`. The observation reports `KERNEL_CHECKED_NOT_AUTHORITY_ADMITTED` and has SHA-256 `ad66bd43f03a2d3255122a982ea5fc6f3f8e147efe454c43305deecf946ab4d6`.
