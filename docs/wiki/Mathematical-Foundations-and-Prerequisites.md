# Mathematical Foundations and Prerequisites

*Status: π base-16 normality is OPEN and the Riemann Hypothesis is OPEN; nothing on this page or the pages it indexes changes that. This is an orientation and a reading guide to the foundational articles of Observational SUCC — the part of the theory that stands on its own, before any downstream application to prime numbers.*

This is one of the wiki's main landing pages. It collects the articles that build Observational SUCC from the ground up: what a knower is, what a carrier is, how claims earn their status labels, and how the author's physical and semantic intuitions are kept rigorously separate from the mathematics they motivate. If the [Current Research Frontiers](Current-Research-Frontiers.md) entrance is about the open problems the theory reaches toward, this entrance is about the floor those problems stand on.

A single discipline runs through every article below, and it is worth stating once at the top: **a motivating picture may never promise more certainty than its status label allows.** The foundations are mostly classical mathematics, reorganized around a finite observer; where a construction is only a declared model or an unproved proposal, it says so in plain terms.

---

## What you need to bring

These articles are written for a motivated reader who is not a specialist, but they do lean on a small amount of standard mathematics. You will get the most from them if you are comfortable with the following.

- **Basic real analysis.** Sequences and limits, convergence, and the idea that a property can hold "in the limit" without any finite stage exhibiting it. Several of the sharpest distinctions in the theory — between a realized observation and an ideal limit, between a finite check and an asymptotic truth — are exactly this distinction made precise.
- **A little category theory, used as scaffolding.** Objects and morphisms, isomorphism versus equivalence, limits and colimits, and the Yoneda idea that an object is pinned down by the maps into or out of it. Category theory in SUCC is a bookkeeping language for *which* kind of relationship holds between two structures; it is not asked to prove analytic theorems, and the articles are explicit about that boundary.
- **The Weyl equidistribution criterion.** A sequence of points on the circle spreads out evenly if and only if every nonzero pure tone summed over the sequence cancels. Writing $`e(x) := \exp(2\pi i x)`$, equidistribution of $`(x_t)`$ modulo one is equivalent to

```math
\frac{1}{N} \sum_{t \le N} e(h x_t) \longrightarrow 0 \quad \text{for every fixed integer } h \ne 0 .
```

  This single classical equivalence is the hinge between "digits are fair" and "a sum cancels," and it reappears throughout the arithmetic side of the theory.
- **A reading habit, not a prerequisite:** read the status label before the formula. CLASSICAL, PROVED-LOCAL, CONDITIONAL, TESTED, CONJECTURED, REFUTED, and DEFINITION mean different things here, and the whole project is organized so that the label, never the prose, decides what has been established. The [Proof Access and Method](Proof-Access-and-Method.md) article explains the vocabulary in full.

No knowledge of the Riemann Hypothesis, analytic number theory, or quantum mechanics is assumed. Those enter only as downstream test environments, and they have their own entrance.

---

## The foundational articles

The articles are grouped by the question they answer. A reasonable first path is to read **The Finite Observer**, then **Carriers and Lawful Transport**, then **Proof Access and Method**; the remaining articles deepen particular threads and can be read in any order.

### The knower and the act of knowing

- **[The Finite Observer](The-Finite-Observer.md)** — the founding frame. Before it asks anything about primes, SUCC asks what a *knower* is, and answers: a finite, physical, record-keeping observer rather than an unlimited logical oracle. The article develops the five non-identified levels (physical carrier, causal record, semantic representation, mathematical structure, global report), the realized-event successor arrow, the proved data-processing (semantic-loss) inequality, and the honest message that surviving every finite test is not the same as being proved.
- **[The Genesis Intuition](The-Genesis-Intuition.md)** — the author's originating idea that *the meaningful comparison is a second-order, relational one*: not how a single reading changed, but how the relationship between two readings changed. This is the motivation, kept carefully separate from its later realization, that eventually lands on Suzuki's two-time kernel on the [The Riemann Connection](The-Riemann-Connection.md) page.
- **[The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md)** — when is it legitimate to treat two rival explanations as an exclusive either/or? The article (PROVED-LOCAL for its finite set-theoretic core) shows that an exclusive binary owes two separate proofs — that the alternatives are genuinely complementary and that observation can actually tell them apart — and records the open source question that its π application leaves unresolved.

### What a finite observer computes with

- **[Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md)** — the central machinery. A finite observer cannot hold an infinite object, but it can build a lawful *interface* to a larger object out of smaller ones it controls, and keep an exact receipt of what survived the trip. The article develops the carrier roster, the admissible construction moves, the seven distinctions (embedding, quotient, equivalence, isomorphism, and so on) that must never be conflated, and the firewall where lawful transport stops short of Weil positivity.
- **[Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md)** — the layered, non-identified ontology treated as a reality model: physical carrier, causal record, semantic representation, mathematical structure, and global report, with no axiom collapsing them. The article is careful that the author's "vacuum" and "virtual" language is motivating intuition, not adopted SUCC vocabulary; a virtual construction is a compatible-but-not-yet-realized possibility, and the centered-potential zero is explicitly not a physical energy-minimizing vacuum.
- **[Zero Is Not One Thing](Zero-Is-Not-One-Thing.md)** — a critical discipline. The theory forbids conflating four different "zeros": arithmetic or algebraic zero, a gauge-neutral relative reading, a measurement-kernel or indistinguishability null, and the absence of accessible distinctions (an oriented null that can still carry a nonzero jet). Even within algebraic zero there are four distinct authority levels. Getting this taxonomy right is what keeps "that vanishes" from becoming an unearned licence to infer.
- **[SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md)** — the two primitive arithmetic moves. SUCC is the additive successor; FUCC is the multiplicative, genuine-prime dilation $`V_p`$. They are intertwined by the affine braid law

```math
V_p S_d = S_{pd} V_p ,
```

  (PROVED-LOCAL), with the Gamma seed $`G = \mathrm{diag}(n!)`$ and the zero-one carrier defect $`\delta(x) = \tfrac{1}{x} - \log\!\left(1 + \tfrac{1}{x}\right)`$, which accumulates to $`\log x`$ (CLASSICAL). The article records the firewalls: FUCC labels require actual primes, naive unitarity of the pullbacks is REFUTED, and the coincidence of clock periods does not by itself build the zeta Gamma factor.

### How claims earn their status

- **[Proof Access and Method](Proof-Access-and-Method.md)** — the backbone of the whole project. It answers "how do we know what we know?" in two linked parts: a *proof-access* taxonomy that classifies whether an answer is even reachable given the triple (Source, Target, Tools), and the *steelman–crucible–verdict* method that turns an intuition into a claim carrying an honest label. This is also where the positivity firewall and the receipt rule for refutations are stated, and where the exact vocabulary of status labels used across the wiki is defined.

---

## How these foundations connect to the rest

The foundations are freestanding, but they are also load-bearing for everything downstream. The finite-observer frame is why numerical agreement is never promoted to proof; the carrier discipline is why an equivalence of completed objects is never read back as an equivalence of the originals; the zero taxonomy and the SUCC–FUCC duality are the vocabulary the arithmetic program is written in; and the proof-access method is the immune system that keeps the open problems honestly labeled as open.

When you are ready for the downstream applications — the π-normality program, the Riemann connection, and the physics-metaphor layer — continue to the [Current Research Frontiers](Current-Research-Frontiers.md) entrance. For the per-claim scoreboard that every article must agree with, see [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) and the [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md) table. Definitions of every term and symbol used above live in the [Glossary and Notation](Glossary-and-Notation.md).

---

## Where to go next

- [Home](Home.md) — the hub and the starting points.
- [Encyclopedia of Observational SUCC](Encyclopedia-of-Observational-SUCC.md) — the full A–Z and by-domain index of concept articles.
- [Current Research Frontiers](Current-Research-Frontiers.md) — the live, open problems.
- [Glossary and Notation](Glossary-and-Notation.md) — definitions and the symbol table.
