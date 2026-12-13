# Current Research Frontiers

## Which test could change the result?

- [CUCC and the fellowship](Bookset-Vol-IV-CUCC-and-the-Fellowship.md) · Find an independently calibrated probe that splits a coherent wrong-source alias before the repair deadline.
- [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md) · Test the same source in two frames. Compare raw and transported readings, retain the boundary defect, and derive the stress law before inferring physical curvature.
- [Collatz and coverage](Bookset-Vol-VI-Collatz-and-Coverage.md) · Bound the ordinary size of terminating representatives that match the requested multiples of three. Test the construction on different integers with identical low digits.
- [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md) · Control the selected prime phase within actual complement bins. An inverse phase should defeat any test based only on separate histograms.
- [Riemann hypothesis](The-Riemann-Connection.md) · Derive completed signed Weil positivity on the admissible domain, retaining prime powers, Gamma and pole terms. Run matched non-Euler controls.

## The authoritative status table

See [the full status guide](Theorem-Status-and-Open-Problems.md) for hypotheses and qualifications.

| Item | Status | One-line | Key ref |
|---|---|---|---|
| Collatz convergence | OPEN | Positive multiples of three suffice. Universal certificate coverage remains open. | CP-05, FO-01, AF-02 |
| base-16 π normality | OPEN | not proved in any form | PI_FRONTIER_CONTRACT, CLAIM_LEDGER |
| Weyl gate $`\sum e(hx_t)=o(N)`$ | CLASSICAL equivalence | states what must be proved | PI_FRONTIER_CONTRACT 20–28 |
| TARGET PS | OPEN | nec.+suff. inequality (equivalence proved, inequality open) | PROOF_SPINE Step 6 |
| SP3 deficit ≥12−16log2 | PROVED-LOCAL | sharp but INSUFFICIENT (order B⁻² saving) | SELECTED_PAIR_ESTIMATE §3 |
| R0 / R1 | OPEN | weakest rungs; R1⇒R0 | PROOF_SPINE line 114 |
| log moat (coeff 1/14) | PROVED-LOCAL | normalizes to 1 NOT 0 — not o(N) | Pi-Normality |
| RH | OPEN | separate program; "PROVED: NO"; needs source-derived Weil form | RH_HANDOFF |
| Gamma mirror identity | PROVED-LOCAL | exact on declared state/operator domain only | DM-05/AC-01 |
| entanglement-derived geometry | PROVED-LOCAL | exact in specified families; NOT universal Einstein | AC-04/05, EX-09 |
| native coupled matter | PROVED-LOCAL (classical) | inverse-designed, not derived from BBP source | DM-06/07 |
| raw gravitational contrast | UNRESOLVED | ~1e-13 under stencil floor ~2e-6 | IC-07 |
| factorial unfolding | PROVED-LOCAL | resources via paid entanglement; full-fan REFUTED | EX-01/03/04 |
| Demonis focusing (DM-08) | CONDITIONAL | H1–H4: cofinal calibration + complete continuation | principia_demonis |
| selected sublinear entropy transport | OPEN | — | DM-02 |
| source-selected winding | PROVED-LOCAL | cannot be replaced by reference/CRT ensemble | Luminis L2 |
| general physical ER=EPR | OPEN | model-level only; multipartite pairwise REFUTED | PO-09 |
| quantum gravity / backreaction | OPEN | every "quantum" piece on fixed classical background | — |

---

## The arithmetic frontier: is π normal?

The largest single front is the base-16 normality of π: does every finite block of hexadecimal digits appear with its fair asymptotic frequency? By the classical Weyl criterion this is equivalent to the cancellation of a signed exponential sum, and the whole arithmetic program is organized around that one gate.

- **[The Pi Normality Program](The-Pi-Normality-Program.md)** — the centerpiece. *base-16 π normality: **OPEN** — not proved in any form.* The article develops the authenticated four-pole BBP source with its literal zero seed, the reduction of normality to the selected Weyl gate

```math
\sum_{n \le N} e(h U_n) = o(N) \quad \text{for every fixed integer } h \ne 0 ,
```

  (a *CLASSICAL equivalence* that states what must be proved, not a cancellation result), and the best proven moat. That moat is a logarithmic modulus bound with current coefficient $`1/14`$; it is *PROVED-LOCAL*, but once normalized it tends to $`1`$, **not** to $`0`$, so it is emphatically not an $`o(N)`$ result. Six adversarial limitations are preserved in the article so no near-miss is mistaken for a result.

- **[The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md)** — the sharpened obligations below normality. **TARGET PS** is a single signed pair-count at the fixed width $`1/16`$. Proof Spine Step 6 proves it *necessary and sufficient* for base-16 normality — but that *equivalence is the theorem; the inequality itself is **OPEN***. Below it sits a strict ladder of weaker open rungs, $`R_0 \Leftarrow R_1 \Leftarrow (\mathrm{CH}) \Leftarrow \text{normality}`$, all **OPEN** for π ($`R_0`$ the weakest). The strongest proven partial is the SP3 deficit $`\liminf_B(15|S_B| - B^2 L_B(1)) \ge 12 - 16\log 2 \approx 0.909`$, which is *PROVED-LOCAL and sharp but INSUFFICIENT* — only an order $`B^{-2}`$ saving, with the hostile locked seed $`-\pi/16`$ attaining equality.

- **[Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md)** — the source itself and what can be read off it. The four-pole, zero-seeded recurrence $`U_0 = 0`$, $`U_n = 16 U_{n-1} + r(n)`$ is a *DEFINITION* (an established source contract, not gauge-invariant). The selected-winding entropy identities built on it are *PROVED-LOCAL*; crucially, *source-selected winding cannot be replaced by a reference or CRT ensemble*, and maximal winding entropy is compatible with a fully locked non-normal output, so the normality consequence stays **OPEN**.

- **[The Brick Graph](The-Brick-Graph.md)** — the structural catalogue the program navigates by. It organizes the proved reductions, bounds, equivalences, and closed-off shortcuts as a graph whose edges are labeled with their exact status. It is a research instrument and a map of the frontier, not itself progress on the gate; every node inherits the status of the result it records, and the terminal obligation is still the **OPEN** selected Weyl $`o(N)`$.

---

## The Riemann frontier: a separate, fenced-off program

- **[The Riemann Connection](The-Riemann-Connection.md)** — *RH: **OPEN**; a separate program; "RH PROVED: NO"; it needs a source-derived completed Weil form.* The article shows the genuine bridge — the author's relational-second-derivative intuition lands, through Suzuki's even screw kernel, on an object whose global positive-definiteness is *equivalent* to RH — and then the firewall. Positive curvature is not positive correlation; cheap positivity (which fake arithmetic sources reproduce) is not the completed Weil form; and the identification of any positive covariance with that form is an independent missing theorem. No arrow in the π program has RH as a hypothesis or a conclusion, and no nontrivial zero of $`\zeta`$ is ever used as a construction input.

---

## The physics-metaphor frontiers: models, honestly fenced

The theory also carries a layer of physically-motivated constructions. These are developed with the same discipline, and the same firewalls, as the arithmetic: each is a declared MODEL or a PROVED-LOCAL result on a *declared domain*, never a physics result about the world.

- **[Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md)** — quantum structure read relative to a finite observer and its declared instruments. The individual algebraic identities (such as the Gamma mirror identity) are *PROVED-LOCAL, exact only on their declared state and operator domain*. A *general physical ER=EPR identification is **OPEN*** and model-level only, with the multipartite pairwise version REFUTED; every "quantum" piece sits on a fixed classical background, so *quantum gravity / backreaction is **OPEN*** as well. ER=EPR-shaped constructions here are arithmetic or information-geometry analogies, not spacetime dynamics.

- **[Observational General Relativity](Observational-General-Relativity.md)** — geometry and gravitation read through the same observer lens. *Entanglement-derived geometry is PROVED-LOCAL — exact in specified finite families, and explicitly information geometry, NOT a universal Einstein/spacetime identification.* The native coupled-matter model is *PROVED-LOCAL classical field theory, inverse-designed rather than derived from the BBP source*. The *raw gravitational contrast is UNRESOLVED* numerically — a selected-versus-dark metric difference around $`10^{-13}`$ sits under a stencil floor around $`2 \times 10^{-6}`$ — so it must not be reported as a measured effect; and the Demonis focusing criterion is *CONDITIONAL* on its stated hypotheses.

---

## How to read a frontier article

Each article follows the project's picture → realization → theorem → open-obligation shape: the motivating analogy first, then the rigorous realization, then the labeled theorem, then the precise open statement that remains. Read the status label before the formula, treat every "equivalence" as a reduction rather than a resolution, and treat every finite table as calibration rather than certificate. The frontiers are genuinely active, and they are genuinely open; that combination is the point.

For the per-claim scoreboard these articles must agree with, see [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) and the [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) table. For the foundations the frontiers stand on, see the [Mathematical Foundations and Prerequisites](Mathematical-Foundations-and-Prerequisites.md) entrance.

---

## Where to go next

- [Home](Home.md) — the hub and the starting points.
- [Mathematical Foundations and Prerequisites](Mathematical-Foundations-and-Prerequisites.md) — the foundations these frontiers stand on.
- [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) — the full per-claim status table.
- [Glossary and Notation](Glossary-and-Notation.md) — definitions, the symbol table, and the canonical gate statement.
