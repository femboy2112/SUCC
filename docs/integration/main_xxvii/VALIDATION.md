# Main XXVII validation protocol

The integration PR and its separate evidence commit identify the tested candidate commit and tree, each command's exit status, runtime versions, outputs and any outstanding gates. This page is the protocol. A passing probe authenticates the stated finite fixture. The selected signed far-pair bound and base-16 normality of π require an all-shell proof.

## Research fixtures

From a clean, full-history checkout, set `PYTHONPATH` to the repository root and use the declared `.[test]` versions. Use a fresh external output directory for each invocation. The [replay runner](../../../scripts/main_xxvii_probe_replay.py) lists each of the following 34 scripts paired with its expected receipt.

| PR | Dossier | Replayed scope | Entry points |
| --- | --- | --- | ---: |
| 749 | [PS](../../../research/2026-12-07/principia_talisman_sweep/) | Circular range sweep, brute force, origin events and independent ordered-pair Fraction sums | 2 |
| 748 | [TF](../../../research/2026-12-07/interferentia_talisman/) | Fresh signatures, integer decoder and observer controls | 3 |
| 747 | [LC](../../../research/2026-12-07/principia_talisman_conductor/) | Local and shell cofactors, chronological history and independent three-loss check | 4 |
| 746 | [TA](../../../research/2026-12-07/principia_talisman/) | Source, model, signed innovation and sign probes | 4 |
| 745 | [NIBBLE](../../../research/2026-12-07/bbp_observer_talisman/) | Conditional nibble, observer withdrawal and compass fixtures | 3 |
| 744 | [MH](../../../research/2026-12-07/interferentia_mixed_history/) | Compact lag, conductor, mixed history, tail and analytic rival | 5 |
| 743 | [HB](../../../research/2026-12-07/interferentia_horizon/) | Original-source branch excess and observer check | 2 |
| 741 | [primitive windows](../../../research/2026-12-07/persistent_mode_boundaries/) | Collision, primitive energy and single-residue endpoint controls | 3 |
| 737 | [causal GO](../../../research/2026-12-07/interferentia_global_observer_pr737/) | Fraction replay, entropy, adaptive, frame and refined probes | 5 |
| 738 | [resonance GO](../../../research/2026-12-07/interferentia_global_observer_pr738/) | Separate Fraction replay, observer and source programs | 3 |

The runner authenticates the executable and expected Git blobs, compares exact JSON numbers, keys and ordered arrays or text, and retains raw output. Decimal parsing preserves the precision actually recorded in decimal displays. Independent implementations can share mathematical inputs. The two GO directories resolve colliding source filenames by PR. Root test discovery alone does not execute these standalone programs.

## Exact-candidate commands

From the repository root, with `OUT` an absolute directory outside the checkout and `BRIDGE` a compatible build of `formal/mathlib_bridge` at its committed package pins, run the following commands. The XXV runner authenticates each dependency revision and tracked state before its ZSC Lean checks.

```sh
export PYTHONPATH="$PWD" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python scripts/build_math_memory.py --check
python scripts/verify_math_memory_graph.py
python docs/integration/main_xxvii/check_census.py --deep
python scripts/main_xxvii_source_index.py --audit-candidate
python docs/principia/registry.py --check
python docs/integration/main_xxvii/moving_center_probe.py
python research/main_xxvii/selected_pair_probe.py
python scripts/academic_main_vii_gate.py
python scripts/academic_main_viii_gate.py
python scripts/verify_duck_pi_dependencies.py
python scripts/main_vii_hostile_replay.py --target-repo . --require-fixed
python scripts/main_xxiv_research_gate.py --out "$OUT/xxiv"
python scripts/main_xxv_research_gate.py --out "$OUT/xxv" --lean-dependency-project "$BRIDGE"
python scripts/main_xxvi_research_gate.py --out "$OUT/xxvi"
python scripts/main_xxvii_probe_replay.py --out "$OUT/xxvii" --jobs 2
python scripts/verify_endpoint_shell_certificate.py research/2026-11-16/defect_window_tomography/ENDPOINT_SHELL_CERTIFICATES.json --output "$OUT/endpoint.json"
cmp "$OUT/endpoint.json" research/2026-11-16/defect_window_tomography/ENDPOINT_SHELL_REPLAY.json
```

Replay the XXVII census, source-variant index, Principia registry, both new arithmetic programs and local links in the newly authored navigation. These checks establish ancestry, path mapping, dependency resolution and stated finite arithmetic. Their output travels with the candidate evidence.

## Prior attestations and Lean

Historical manifests bind a particular source release. Replay each original on its historical integration and use the new source index to check later artifacts at the current candidate. The XXVI manifest binds the *complete* change set beginning at XXV, so additional XXVII paths would correctly fail an attempted identification with XXVI.

```sh
python scripts/main_xxiv_manifest.py --check docs/SUCC_MAIN_XXIV_INTEGRATION_MANIFEST_2026-11-11.json --integration 071ce1e0ee6ab8f8c07113e901131aa646d6b95d
python scripts/main_xxv_manifest.py --check docs/SUCC_MAIN_XXV_INTEGRATION_MANIFEST_2026-11-12.json --integration db9fb4b84672050efa79b13377f1e73364598a14
python scripts/main_xxvi_manifest.py --check docs/SUCC_MAIN_XXVI_INTEGRATION_MANIFEST_2026-11-16.json --integration 81be6b897ae980b801a3b9de9e22ef81e8360bfb
```

Root Lean is pinned to 4.14.0. Use the [ancestral](../../../scripts/check_principia_lean.py) and [Observatoris](../../../scripts/check_observatoris_lean.py) kernel verifiers, with their type and negative controls. The prior integration also rechecked the [future-safe module](../../../formal/FutureSafeForgetting.lean), [Tenacious observer bridge](../../../research/2026-11-14/tenacious_d/lean/replay.py) and [Wilson sign certificate](../../../research/2026-11-13/yang_mills_succ/coupled_wilson/FORMAL_REPLAY.md). The Wilson certificate has its own 4.32.0 pin. Compile the seven recovered standalone cores under [historical/tree/research/2026-11-02](historical/tree/research/2026-11-02/) with warnings as errors at 4.14.0. The superseded SWM topological draft remains historical and its own dependencies and authority remain those of its donor.

## Hosted and promotion evidence

Run the repository workflows on the frozen PR head. Record every published check, its run ID, workflow event, head and conclusion, and authenticate the tested synthetic merge tree against the candidate tree. A local Python run is separate from the hosted matrix of 3.10 and 3.13. Record any skips, failures, unavailable gates or changed main/donor heads. Final receipts belong on a separate evidence ref or the PR, preserving the tested source identity. Verify the merged main tree and donor coverage again after any permitted promotion.
