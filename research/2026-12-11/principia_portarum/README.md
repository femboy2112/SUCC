# PRINCIPIA PORTARUM — the fellowship as a programmable gate array: Coburn completeness, the limits of universality, and normality as the blindness of every finite aperture

Research date 2026-12-11. Additive draft on Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2, branch `research/principia-portarum-2026-12-11`. Read-only inputs: [SPECULI in #888](https://github.com/femboy2112/SUCC/pull/888) @ 03794e20 (SP-01–06: universal instruction set, analytic mirror, Collatz resolvent, radix rails, tangent coordinate), [FIDELITATIS #890](https://github.com/femboy2112/SUCC/pull/890), [ANULI #889](https://github.com/femboy2112/SUCC/pull/889), [#883](https://github.com/femboy2112/SUCC/pull/883), [#884](https://github.com/femboy2112/SUCC/pull/884).

**Author cue (2026-12-11).** "What if the π normality proof is literally using this formally complete construction as a sort of FPGA? If arithmetic energy and causality are conserved, and we have linked arithmetic, analytic forms and computations, then as long as we find the correct causal rails to activate the right fellowship reasoning, an analytic truth that only holds for specific places generally may hold here specifically because of this path of load-bearing causal rails."

## Steelman → crucible → verdict

**Steelman.** The fellowship of SPECULI is a universal device: a *gate library* (SUCC = S, FUCC = S*, boundary detector [S*,S], control) and a *bitstream* (the program). π is one bitstream — the BBP recurrence. The hypothesis: completeness and conservation of the library, plus the right rails, let a truth known at finite places (exact equidistribution on each cyclic rail) be carried to the real place for this particular bitstream.

**Crucible.** (1) What exactly is complete? PT-01: the gate library, by Coburn's theorem — all operator identities, norms and spectra are the same in every representation. (2) Does that reach normality? PT-02/PT-03: no. Normality is a property of a state, not of the library; the same universal machine emits the constant tape, an aperiodic non-normal tape (two explicit programs) and Champernowne's number, and by Rice's theorem no computable observer can read normality off a program. The unrestricted hypothesis H0 is REFUTED with a receipt. (3) What survives? PT-04–PT-06.

**Verdict: PRODUCTIVE FAILURE of the unrestricted form, SURVIVAL of the sharpened form.** Completeness and conservation are exactly what make the device universal, and for that reason they cannot single out the normal configurations. But the sharpened hypothesis — normality of π is carried by the specific rails of the BBP bitstream — is the Bailey–Crandall Hypothesis A (open), is a theorem in the single-tower case (Stoneham; Bailey–Crandall), and is supported here by an exact finite computation on π's own rails (PT-06d). Neither π normality nor Collatz is proved.

## Results

| ID | Statement | Status |
|---|---|---|
| PT-01 | The gate library is formally complete: Coburn's theorem makes the mirror law 𝒟ℰ = ℰ̂𝒟 forced for every operation built from SUCC and FUCC; Wold decomposition = the rails; normality is decided on primitive frequencies only (the range of the boundary projector) | CLASSICAL + PROVED LOCAL (c) |
| PT-02 | Transfer principle: operator truths transfer between all places for free; state truths (one orbit) do not; normality is of the second kind | PROVED LOCAL |
| PT-03 | H0 "completeness + conservation ⇒ normal output" | REFUTED (two explicit programs); normality undecidable from the bitstream (Rice, CLASSICAL) |
| PT-04 | u normal ⇔ every predictor with a finite window succeeds at most at chance. Normality of π = indispensability of the unbounded registers at every finite aperture | PROVED LOCAL |
| PT-05 | A Ring is a finite ring of poles of the output generating function on \|q\| = 1; irrational ⇒ natural boundary (CLASSICAL); normality ⇔ residue at q = 1 equals b^(-\|w\|) for all words; normal ⇒ no pole-like growth anywhere on the circle. Collatz and normality are the same type of statement: a source-local residue of the mirror at q = 1 | CLASSICAL + PROVED LOCAL (b, c) |
| PT-06 a–c | BBP as a superposition of closed rails (each a Ring); rails decouple iff their orders are pairwise coprime; π's rails are pairwise mostly decoupled and jointly strongly coupled | CLASSICAL replay + PROVED LOCAL + OBSERVED |
| PT-06 d | Exact star discrepancy of the first K superposed BBP rails over their joint period: 0.0874, 0.0500, 0.0316, 0.00351, 0.00163, 0.00157, 0.00138 for K = 2,…,8; below P^(-1/2) from K = 5 | PROVED for each K ≤ 8 (exact rational computation) |
| PT-06 e–f | Single-tower case is a theorem (Stoneham; Bailey–Crandall); the general case is Hypothesis A | CLASSICAL / CONJECTURED (imported) |
| PT-07 | Collatz slot: SP-04 replay CORROBORATED. RH slot: Nyman–Beurling–Báez-Duarte is the known cyclicity formulation inside this object (pointer only). ER=EPR: no mathematical content beyond ANULI AN-02 | CORROBORATED / CLASSICAL pointer / no claim |

## Insights

1. **Gate library versus bitstream.** "Formally complete" is a true theorem about the library (Coburn) and a false one about outputs (Rice). Every future fellowship result should say which side it is on.
2. **Conservation is why the device is universal, and why it is neutral.** S*S = I (and unitarity on closed rails) is place-independent; it cannot prefer π to 22/7.
3. **Normality is the statement that the whole machine is needed.** No finite window, hence no finite-dimensional truncation of the fellowship, predicts a normal tape above chance (PT-04), while the unbounded machine predicts π exactly. The FPGA is not a metaphor for the proof; its *irreducibility to any finite sub-array* is the theorem to be proved.
4. **The Ring has a location.** It is a pole on the circle |q| = 1 of the mirror (PT-05). Irrationality removes all poles (natural boundary); normality fixes the radial growth at every point of the circle.
5. **π is made of Rings.** Each BBP rail is a closed, exactly solvable cyclic orbit. Pairwise they are mostly independent, jointly they are entangled through shared order factors (PT-06 b–c) — and nevertheless their superposition is already within 1.4·10⁻³ of uniform after eight clock ticks (PT-06 d).
6. **Where the "truth at specific places" lives.** Exact equidistribution holds on every closed rail (a finite place). The transfer to the real place is a theorem when the rails form one tower, a conjecture (Hypothesis A) when they do not. That is the precise shape of the frontier.
7. **Collatz, π and RH occupy three slots of one object:** a killed resolvent residue (SP-04), a family of residues on primitive rails (PT-01c, PT-05b), and a cyclicity problem for dilation isometries (Nyman–Beurling). The object unifies the *type* of the three statements; by PT-02 it does not transfer truth between them.

## Next verdict-changing step

Turn PT-06(d) from a table into a theorem with a rate: bound the star discrepancy D*_K of the K-rail superposition by the Erdős–Turán inequality, using PT-06(b) to evaluate the exponential sums exactly on the cyclic joint orbit. Each Fourier coefficient is a product-like sum over a cyclic group of order lcm(o_i); the obstruction is precisely the shared order factors measured in PT-06(c). A bound D*_K → 0 for the periodic K-rail system, uniform in the starting clock, is the finite-array half of Hypothesis A for π; the remaining half is the diagonal passage K = n (each configuration used once), where PT-04 says exactly what must be shown: no finite window gains an edge. Cheapest next step: compute, for K ≤ 12, the largest normalized Fourier coefficient max_{0<|h|≤H} |P_K⁻¹ Σ_n e(h y_n^(K))| in exact cyclotomic or high-precision interval arithmetic and compare it with the index ∏o_i / lcm(o_i).

## Files

[THEOREMS.md](THEOREMS.md) · [VALIDATION.md](VALIDATION.md) · `portarum_core.py`, `probe.py`, `receipt.json` · `tests/test_principia_portarum.py`.

    python research/2026-12-11/principia_portarum/probe.py
    python -m unittest tests.test_principia_portarum

No claim of π normality, Collatz, RH or any physical identification. "FPGA" names a mathematical division of labour (universal operator library, specific program); no hardware is implied.
