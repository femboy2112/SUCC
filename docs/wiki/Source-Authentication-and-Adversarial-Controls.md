# Source Authentication and Adversarial Controls

> *Status banner.* This page describes a **method**, not a theorem. Its controls can only **refute** shortcuts and **localize** gaps; a passed control is never positive evidence. π base-16 normality and RH remain **OPEN**; "RH PROVED: NO" is stated verbatim in the dossiers this page summarizes.

---

## 1. Plain meaning

A finite observer is easily fooled by a coincidence. A number produced by a look-alike recipe can match the *real* one on every statistic the observer happens to measure, yet carry entirely different arithmetic. **Source authentication** is the discipline of insisting that any result about π or the Riemann zeta function come from the *actual authenticated source* — the specific forcing, seed, primes, Gamma factor and signs that define the object — and not from a surrogate that merely resembles it. **Adversarial controls** are the deliberately-built impostors: objects engineered to share a target's surface features while failing its source contract, run alongside every construction so that a method which cannot tell them apart is caught immediately.

The governing slogan of the whole project applies here most sharply: *a matching numerical invariant, a positive Gram matrix, or a visually attractive analogy is not a theorem.* A claim without a traceable source reference is treated as a liability, not a result.

## 2. Why it is necessary in the framework

Observational SUCC studies how knowledge is constructed from finite causal interactions, so its central risk is exactly the one above: mistaking a *toolkit-relative* coincidence for a *source-derived* fact. The project's research discipline (`AGENTS.md` points 6–7; `docs/METHOD.md`) makes the controls mandatory. For π-normality work it requires the original prime-power / source data, the completed Gamma and pole terms, valid test-function domains, correct half-density, conductor and phase, **fake composite and matched non-Euler controls**, and — critically — *no nontrivial zero positions used as construction inputs*. Without these, a finite calculation can "pass" while describing a different number than the one claimed.

## 3. How it differs from conventional use

In ordinary mathematics one proves a statement and the proof stands on its own. Here, because the objects are built operationally from a declared source, every construction must additionally survive a *battery of negative controls that are arithmetically distinct but observationally close*. Two further departures matter:

- **Equal marginals never certify source identity.** Two states, measures or spectra with identical reduced data can differ in the source that produced them; only a probe that sees the *joint* structure separates them (the operator-state version of this is in [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md)).
- **A finite pass is a bracket, not a certificate.** Finite precision and finite sweeps are evidence only; they become proof solely when backed by independently derived rigorous error bounds or sound interval arithmetic. "A long finite word cannot establish its asymptotic frequencies."

## 4. Rigorous definition / declared model

**The authenticated BBP source (DEFINITION).** The π program rests on one source contract: the four-pole forcing, a *literal* zero seed, and the base-16 clock,

```math
r(n) = \frac{4}{8n-7} - \frac{2}{8n-4} - \frac{1}{8n-3} - \frac{1}{8n-2}, \qquad U_0 = 0, \qquad U_n = 16\,U_{n-1} + r(n),
```

with the classical BBP completion $`U_n + T_n = 16^{n}\,\pi/16`$. The four signed coefficients, the rational clock and the initial condition are **mandatory and not gauge-invariant**: a coherent seed $`s=-\pi/16`$ and a rational shift can reproduce *identical later circle statistics* from a *different* seed, which is information loss, not a failed test. No code output is evidence of normality. (`docs/PI_NORMALITY_FRONTIER.md` S1; `observational_succ/duck_bbp.py`.)

**Genuine-prime authentication (FUCC side).** FUCC prime-dilation labels require *actual primes*: the fake "prime" 6 is rejected at the prime-jet interface. The unit-clock coincidence $`\varphi(p^r)=p^r-p^{r-1}`$ is an equality of integers over different clock domains and does **not** by itself build the zeta Gamma factor. (See [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md).)

**The standard adversarial battery.** For a candidate RH-side construction the controls enumerated in the handoff protocol are: fake composite at $`6`$; a changed prime weight and $`\log`$ phase; a wrong half-density; a wrong Gamma or conductor; a matched Euler/Hecke source; and a genuine **non-Euler Davenport–Heilbronn** source. Each is designed so that a *source-blind* method cannot distinguish it from the authentic object. (`docs/RH_HANDOFF.md` §controls.)

## 5. A simple worked example

The sharpest single control is the **non-Euler Dirichlet multiplier countermodel** (PWS-08, status **PROVED COUNTERMODEL**). One builds a positive Dirichlet multiplier that is uniformly invisible on the half-plane $`\mathrm{Re}\,s\ge 5/4`$ yet has *exact artificial zeros* on the line $`\mathrm{Re}\,s=3/4`$. Because it loses both the Euler product and the functional equation, it is **not** a Riemann counterexample — but any proposed positivity argument that would "prove RH" while being blind to the Euler/functional-equation structure must *also* certify this impostor, and therefore cannot be valid. The control converts a tempting shortcut into an immediate contradiction.

The companion finite control is the **strictly negative fake-six source delta**: the authentic Dirichlet-log prime wavefront, evaluated with exact rational $`\log`$/$`\sqrt{\cdot}`$ error enclosures, produces a strictly negative delta when the composite $`6`$ is inserted as a false prime — a *finite arithmetic source instrument* that detects the forgery, while being explicitly **not** a completed Gamma/pole/Weil kernel and **not** an RH proof. (`docs/RH_HANDOFF.md`; `docs/CLAIM_SUPPLEMENT_PRIME_ACTIVE_WEIL_SPLINES.md` PWS-06/08.)

## 6. Main established results — the positivity firewall

The most important control in the corpus is a firewall with its own negative certificate: **positive covariance is not positive Weil positivity.**

- **The firewall statement.** A positive physical or semantic covariance is *not* a source-derived positive Weil form; a Gibbs covariance is not signed Weil positivity; an ordinary positive Hilbert overlap is not the signed completed Weil distribution. These are stated as standing boundaries, not conjectures. (`docs/CATEGORICAL_OBSERVER_ATLAS.md`; `docs/CLAIM_SUPPLEMENT_UNIT_PRIME_TATE_BRIDGE.md` UPT-06.)
- **The negative certificate (SK2-B, status PROVED no-go).** Writing the squared selected Weyl sum as $`|S_N(h)|^2 = \sum_A |S_A|^2 + \sum_{A\neq B} S_A\,\overline{S_B}`$, refinement only moves mass between the within-cell diagonal and the signed cross term — it is a partition-coarsening invariant. The authentic cross term is **sign-indefinite** across $`h=1,\dots,5`$ (OBSERVED), so it carries no provable negative bias. The corrected positivity statement is therefore: positive within-cell / ANOVA / PSD data *does not determine* $`|S_N(h)|^2`$ and cannot bound it below the sharp trivial value — it yields **no saving**. A genuine saving must come from a *source-derived* within-cell coherent-energy bound, which is not supplied. (`docs/CLAIM_SUPPLEMENT_SIGNED_PUSHFORWARD_OBSTRUCTION.md` SK2-B; `observational_succ/signed_pushforward.py`.)
- **The factorial/Gamma shortcut is REFUTED.** Factorial values plus recurrence plus poles/residues plus radial profile do *not* fix phase (FGF-6, REFUTED overclaim); a positive moment/Hankel Gram is explicitly not the completed signed Weil/Suzuki form, and the dossier header states "RH PROVED: NO." (`docs/CLAIM_SUPPLEMENT_FACTORIAL_GAMMA_FUCC.md`.)

## 7. Independent bearings and shared provenance

A positive verdict requires confirmations that are *genuinely independent*, so a method's design must factor out shared provenance before counting its bearings — two confirmations that share an assumption share its error.

- **Two-instrument cross-check (M9).** Implement the same quantity twice, sharing no code; agreement proves the *implementation*, never the *mathematics*. In practice this has caught real failures (a broken `float`/`mpmath` path was detected only because a second, independent path existed). (`docs/PROOF_MECHANISMS.md` M9.)
- **Exact countermodel (M2).** To refute a universal claim, exhibit a member and prove the failure by exact arithmetic — but membership in the authenticated source is the most-skipped and only interesting step. The cautionary case: $`\alpha=1/3`$ was offered as a countermodel "sharing every structural feature of π"; it does not, because it changes the initial state $`y_0`$ from $`0`$, so it is a *generic* circle-dynamics control, not a member of the authenticated source. (`docs/PROOF_MECHANISMS.md` M2.)
- **Kernel-checked finite kernels (M10).** Moving a finite lemma into a machine-checked kernel shifts trust from prose to the checker — but a finite checked certificate is never an infinite analytic theorem; the discipline is naming exactly which premise remains a paper claim. (`docs/PROOF_MECHANISMS.md` M10.)
- **Zero-independent reproduction.** Any outbound RH handoff must ship zero-independent code and exact or rigorous interval certificates, and must never read nontrivial zero locations during construction. (`docs/RH_HANDOFF.md` points 4, 7.)

## 8. Limitations and counterexamples

The controls are powerful in one direction only.

- **They are never positive.** A countermodel refutes a universal, not a generic; it says nothing about the size of the failure set, and no battery of passed controls proves the target. (`docs/PROOF_MECHANISMS.md` §2, ceiling of M2.)
- **An equivalent reformulation earns no proof credit.** Restating the target as a premise is a *no-credit* flag, though it may still be useful as a representation that exposes a source-specific estimate. (M1 ceiling.)
- **Finite is finite.** Certified finite sweeps (shells, horizons, digit counts) are calibrations only; the required asymptotic cancellation for π is **OPEN**, and the hostile locked seed $`-\pi/16`$ obeys the same forcing while remaining nonnormal — so drift, curvature and known-forcing arguments alone cannot close the gap. See [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

## 9. Related concepts and PRINCIPIA chapters

Related concepts: [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Pi Normality Program](The-Pi-Normality-Program.md) · [The Riemann Connection](The-Riemann-Connection.md) · [Proof Access and Method](Proof-Access-and-Method.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

PRINCIPIA chapters: [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (the authenticated-source contract feeding the proof spine) and [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) (the Weil / Suzuki firewall strand).

Status scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) · notation in [Glossary and Notation](Glossary-and-Notation.md).

## 10. Primary repository references

- `docs/RH_HANDOFF.md` — the handoff protocol; the mandatory control battery (fake composite 6, changed prime weight/log phase, wrong half-density, matched Euler/Hecke, non-Euler Davenport–Heilbronn) and the zero-independence rule.
- `docs/CLAIM_SUPPLEMENT_PRIME_ACTIVE_WEIL_SPLINES.md` — PWS-06 (fake-six rejection) and PWS-08 (non-Euler Dirichlet-multiplier PROVED COUNTERMODEL).
- `docs/CLAIM_SUPPLEMENT_SIGNED_PUSHFORWARD_OBSTRUCTION.md` — SK2-B, the sign-indefinite cross-term no-go; `observational_succ/signed_pushforward.py`.
- `docs/CATEGORICAL_OBSERVER_ATLAS.md` — "positive physical/semantic covariance is not a source-derived positive Weil form."
- `docs/CLAIM_SUPPLEMENT_FACTORIAL_GAMMA_FUCC.md` — FGF-6 REFUTED; "RH PROVED: NO"; moment Grams are not the signed Weil form.
- `docs/PI_NORMALITY_FRONTIER.md` S1, `docs/PI_FRONTIER_CONTRACT.md` — the authenticated source contract, the positive nonnormal counterfeit, and Route F (RH) kept fenced.
- `docs/PROOF_MECHANISMS.md` — M2 (exact countermodel), M9 (two-instrument check), M10 (kernel check) and their ceilings.
- `observational_succ/duck_bbp.py` — the authenticated four-pole forcing.
