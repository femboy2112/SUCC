# MACHINAE validation and claim ledger

Parent #776 56bd916ebc413a18219ec13f8fa0a537597983e0. #775 73d33fc6791a02431100fbd28e3c38bedbdc6e09 used read-only. Main at recovery a050f794e65363fd52d619068240e853390bd98a. The original four lanes and zero seed are reconstructed in the isolated probes; no digit oracle is used.

Local execution succeeded on final scripts. Reproduce in a scratch directory:
    python -m zipfile -e exact_replay.zip /tmp/succ-machinae-replay
    cd /tmp/succ-machinae-replay
    python probe.py > new_receipt.json
    python stopping_probe.py > new_stopping_receipt.json
    diff receipt.json new_receipt.json
    diff stopping_receipt.json new_stopping_receipt.json

Receipts are exact rational strings except the displayed normal-coordinate z values (float diagnostics). The original larger combined replay reached B=513 but timed out before finishing its expensive large-shell cube tests; streaming execution was unavailable. The final replay separates the aperture through B=2048 from the expensive cube/reconstruction tests through B=256, and both final ordinary commands exited zero. Preserve this scope rather than counting unfinished work.

- 6,138 exact affine parity branch checks and 18,414 mixed cylinder returns, exhaustive binary residues through depth 10.
- 45,251 actual aperture label checks on six shells B=64,127,256,513,1024,2048, including actual low binary residue permutations, output-label equivalences, fixed-depth coarsening and exact conditional Green energy/floor checks. The six shells include ternary depth-loss regimes, odd and non-dyadic holdouts.
- 1,692 exact selected cube identities, 217 exact phase-array boundary reconstructions and 3 wrong-stride controls on B=64,127,256. Banks of size up to 3, orders up to 4, h=1,-2,3, and genuine CRT numerator/denominator reconstruction. Minimal stride checked against explicit modular orders. Full odd and binary lag conductor formulas verified. 48 signed rational box inequality fixtures with heterogeneous shift banks on arbitrary +/-1 data.
- 11,648 actual clock checks on five stopping shells B=127,256,513,1024,2048: exact residue-cell completeness, period and stop-depth ledger, conditional Green energies, and sums of fixed-period upper bounds.
- The finite cube fixtures test the algebra and finite inequality, NOT the asymptotic growing-bank theorem or selected cancellation. The binomial transition and stopping bounds are paper proofs with explicitly inherited DA/TC/CV premises. No new Lean or independent referee/agent execution in this round. Full root suite and provenance replay were not run; do not infer CI success without checking the new head.

Hashes of executed bytes:
| file | Git blob | SHA-256 |
|---|---|---|
| probe.py | 9e0830126a185a1cbcdb6696e99268fabfcccf9e | 0f2e4d41c3bf7b4b5cd8fcb3550aca96b94567faf6924406f73b6b34f5181c37 |
| receipt.json | 79361a59b5f851527021ea43a6cf8831d47af3b5 | 7c60fbddf659c43880dd7aec9ad7c5e8171a02732951643c877627d0c15651a6 |
| stopping_probe.py | e2204f1533dd61ca8af87667c5aea95413cd203d | 185e5329b5fba1652b98ba1d655a8e0d93542781d2a52e97c7e9b77e215b04fe |
| stopping_receipt.json | 8e3d8c4ceafb64223c09132f83812ebb2635003c | 993a5c52e8ec6e13fa2dc900220afa7863723954469435b0eeeb6a8e1de4205f |
| exact_replay.zip | 40c0cb116d4bcabbf0fc3e548942ec95dbf53c75 | e47ab62c2d6a0a42c27e2586c6651819cf82eed9f44631138cc59bc06c0187af |

## Claim ledger

| ID | Status | Precise scope and next falsification |
|---|---|---|
| MC-01 | Paper proof, classical conjugacy plus finite return | Fixed parity branch, not a positive-integer Collatz convergence theorem. Dropping branch record can alias. |
| MC-02/03 | Paper proof under actual TC-01/CV-01/DA-03 | Selected terminal ternary conditional energy, fixed depth m with adaptive ternary weight s. Test depth-loss bands and branch saturation. |
| MC-04/05 | Paper proof under same inputs | Causal stopping labels, C_B log C_B=o(B), their paid selected projection. Full complementary pairing remains open. |
| MP-01/02 | Exact finite proof | Uniform bank-adaptive transport and minimum label-preserving common stride. Wrong stride control detects unpaid prime conductor. |
| MP-03/04 | Paper proof | Heterogeneous finite signed cube and reversible boundary ledger on progression cells. Count coordinates, not bits. Norm or real residual vanishing is not automatic. |
| MP-05 | Conditional sufficient estimate | Actual growing bank excision proved; requires a NEW selected power saving of signed complementary rectangle/cube average. Iterated root cost paid. |
| MP-06 | Selected arithmetic lower bound under PF-05 | Full odd conductor survives all in-shell positive-gap cubes; not a real-phase lower bound. |
| MP-07 | Hostile comparisons | Altered complement/seed can lock despite every paid port. |
| Selected W_B(h), cube residual, short-history balance, purity, Abel, product, TARGET PS, R0/R1, pi normality, Collatz, RH | OPEN | Need a literal-source signed real estimate, retaining actual complementary primary data and winding. |

No numerical evidence has been used as an asymptotic proof. Next verdict-changing probe: source-specific cancellation of MP-03's signed complementary mean using the original lane-derived residues and actual binary winding on the declared history partition.