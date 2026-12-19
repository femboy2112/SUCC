# A7 · EHHS and physics-facing frontier (main 58fc90ef)

Sources:
- `docs/EHHS_PONTIS_FRONTIER.md` and `docs/GEOMETRY_FRONTIER.md`, read in full.
- Excerpts of UNITATIS FW-06 and FW-07.
- The Galileo–Lorentz ledger (O459–O471) and the covariant ledger (O397–O409).
- The PBR ER=EPR supplement and POTESTATIS PO.
- Donor proofs (PH/EP/RP/PC/HM/BR, PD/PV, NS/UR/FW/UL/UT/QI/RE, XP, PX) were read at statement level only.

Claim IDs are `ehhs-frontier:*`.

## 1. The math/physics separation (AGENTS rule 3)

The repo's separation is sound. Each item below is filed by what it actually is.

- **Mathematical theorems (PROVED / CLASSICAL):**
  - XP-01–03 scattering facts (|R| = 1, R(0) = −1);
  - XP-07/12/14 all-pass and lossy two-port statistics, which are standard LTI facts;
  - the GEOMETRY §2 transport estimate (Duhamel) and the clock-reach bound;
  - the SC-03 hidden-sector sum rules;
  - SC-04–07 impedance and the order-of-limits identity;
  - the circular Green energy;
  - the CT-07 Einstein-static-universe sigma-model solution;
  - the Galileo/Lorentz 1+1 results;
  - PBR arithmetic TFD (β > 1, Gibbs entropy log ζ − βζ′/ζ).
- **Conditional constructions:**
  - PD-01–04 (on PH data and on positive loading);
  - FW-06 (on the NS-05 two-window limits);
  - FW-07 (on W_E > 0, plus the unstated non-atom hypothesis);
  - UR-13–17 (first variation only);
  - UL-05 (gap: the per-ℓ RP-02 transfer is not written);
  - XP-07(iv) and XP-09(ii)/(iii).
- **Physical interpretation only:**
  - RE-01–04 "ER=EPR", which is matter-mode tomography;
  - PH-09, which is fixed-background QFT plus a classical constraint, not a semiclassical solution;
  - the GA-43/GA-07 "Lorentz/GR carrier", which is auxiliary hyperbolic algebra;
  - PO "weak-interaction-shaped" vertices, which are finite Weyl algebra;
  - CV9/O408 "perceptual momentum follows Lorentz", which is UNVERIFIED and, under AGENTS rule 3, must remain uncredited as a cognition claim.

## 2. Strongest load-bearing statements and A7 rechecks

| Claim | A7 recheck |
|---|---|
| **W_E vacuity** | Exact. W_E > 0 iff some positive orbit diverges. A7 adds a refinement: nontrivial *cycles* do not contribute to W_E, so even a cycle counterexample would leave every PD/PV/RP/NS-04/05/UR-08/16/FW-07/QI-02/06 physical conclusion vacuous. Only a divergent orbit activates them. |
| **FW-06 shell control** | 1 − m versus 1 − m + (m²/4)(1 − 1/c), rederived from the series y = Σ(−1)^n ∫∏K. Only the ordered cross term survives, which confirms that the linear delayed ledger cannot fix nonlinear area. |
| **CT-07 ESU solution** | Rederived by hand: a^{−2} = κFω²/(2−κF) and Λ = κFω². The stress is independent of the encoded clock V, so static stress cannot select the clock. The solution is a classical Einstein-static-universe family. Only the clock-selection counterexample is new. |
| **SC-04–07** | coth(z/√2)/√2 − 1/z, with slope 1/6 and limit 1/√2, rederived. |
| **SC-03** | Float sanity check on random unitaries: the sum rule holds and the moment is approximately d. |
| **Borwein control** | 1/2 versus 3/4. |
| **Galileo** | −42/25 at v = 3/5, and the u = 1/3 boost (γ = 5/4). |
| **PBR-03** | Residual² 1/5 → 13/49, exact. |

## 3. Refuted routes, with receipts

| Refuted route | Receipt |
|---|---|
| Noise cancellation and same-channel SNR gain by a lossless or lossy return | XP-10/12/13/14 (within the declared scope) |
| Delay equals reduction | XP-07, XP-12 |
| An all-pass return drops out of every observable | XP-13 |
| Selection of the clock from static stress | CT-07 locked tape |
| Normalization debt or entanglement entropy alone fixes energy or curvature; negative charge implies negative null stress; a trace-distance witness builds a wormhole | BR-10 |
| Compact covariance plus whitening implies bounded stress fluctuations | RP-09, PC-08 |
| Null rays alone fix the scale | O463, O676 |
| A Galilean failure implies a unique ontology | O467 |
| Density alone fixes a directed bridge | PX identifiability obstruction |

## 4. Open obligations, smallest first

1. UL-05: write the per-ℓ RP-02 transfer (limit point, Jost independence, Stone kernel). This is the cheapest gap.
2. An independent proof of XP-C1, or a second audit of NS-03 through the turning region.
3. FW-07: state the non-atom hypothesis explicitly.
4. The second variation with the mass shift absorbed. Generator identification over 2 log N. A nonlinear remainder bound over Killing time of order 2 log N_i.
5. The PV-04 retarded coupled response, absolute renormalized HHI stress, and the cut-algebra modular flow.
6. The W_E witness. This is a divergent Collatz orbit, and the frontier labels it correctly as not a physics task.

No result in scope establishes:
- a self-consistent semiclassical solution;
- a mass calibration;
- physical ER=EPR;
- traversability;
- quantum gravity;
- a global event horizon.

The repo's non-claims list (§8) is accurate.

## 5. Not covered

Information-acquisition and observer packets, the gauge-matter and arithmetic-chemistry packets, and the roughly 65 Dec-09 principia physics donors were **not** audited individually. See `coverage.json`. They need a separate pass.
