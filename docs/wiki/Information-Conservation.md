# Information Conservation

*Status: the conservation statement on this page is an **AUTHORIAL AXIOM / MODEL** — a proposed principle for closed carriers, **not** a proved theorem. Its factorization contract and entropy bookkeeping are **CLASSICAL** information theory. The strong universal reading — that *every* omitted distinction must later spoil *the same* observer's prediction — is **REFUTED** by an explicit counterexample, and the corpse is kept. Nothing here closes π base-16 normality or RH; both remain **OPEN**.*

Information Conservation is the author's proposal that, in a closed realization of a declared source, nothing distinguishable is ever truly destroyed — it may only become *inaccessible to a particular observer*. The page's whole discipline is the gap between **inaccessible** and **nonexistent**: a distinction an observer has stopped tracking is not thereby gone from the world.

---

## 1. What this is, in plain terms

Write down a source — a set of admissible histories — and a *target* you care about, say $`A`$. Run the source through its full physical or mathematical update $`C`$, the complete record of everything that happened. The axiom says: **every distinction the source could make survives somewhere in that full record.** An observer reading only part of the record may lose the distinction, but the record did not.

That single sentence splits into two very different claims that English runs together:

- *Inaccessible* — this observer, with these instruments, can no longer tell two histories apart.
- *Nonexistent* — the difference between the two histories is gone from the full record.

Information Conservation asserts the first does **not** imply the second. An observer stopping distinguishing is a fact about the observer, not about reality.

## 2. Why the framework needs it

Observational SUCC is built on finite observers who forget, compress, and move. Without a conservation principle, "I can no longer recover this" would silently become "this never mattered," and the theory would lose its grip on the difference between a genuine loss and a merely local blind spot. The axiom gives that difference a *contract*: to claim a distinction is conserved in an existing carrier, you must point to **where in the actual state it is encoded** (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:5). A mathematical history can always keep a copy of its input; a physical one must show its work.

This is also what makes the π-frontier reasoning careful rather than magical. A digit that "disappears" from a running sum might be conserved in a history register and recoverable later by a different comparison — or it might be genuinely gone to every future probe. The axiom forces that question to be asked, with a named port and rival likelihoods, instead of assumed.

## 3. How this differs from the conventional use

Physics has conservation laws for globally invariant quantities (energy, charge). Information Conservation here is **deliberately not** such a global invariant. The entropy accounting "refers to a target and an observer, with no need for a global entropy to remain constant under every change of coordinates, precision or prior" (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:13). It is *target-and-observer-relative*.

It also differs from the loose slogan "information is never lost." The slogan's strongest form — that every omission must eventually show up as a prediction error for the same observer — is **false** in this framework, and the corpus keeps the refutation on display rather than quietly dropping it (see §7).

## 4. Rigorous definition / declared model

**The axiom (MODEL).** Specify the admissible histories $`X`$, the target $`A:X\to S`$, the full update $`C`$, and the part $`O`$ of the report an observer can read. *Conservation of $`A`$* means $`A`$ **factors through** $`C`$: there is a decoder $`g`$ with

```math
g\bigl(C(x)\bigr) = A(x) \quad \text{for every admissible } x.
```

Conservation of **all** source distinctions requires $`C`$ to be **injective** on that source (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:5). In a stochastic realization one must include the joint record or noise coordinates actually retained, and state whether recovery is certain or almost sure.

**The disclosure identity (CLASSICAL).** For a finite target with present information $`F`$ and a future observation $`V`$ available under a declared policy, in bits,

```math
H(A \mid F) = I(A ; V \mid F) + H(A \mid F, V).
```

The left side is the observer's unresolved uncertainty; the first term is what the new report discloses; the last is what remains unresolved at that horizon. If the future reads $`A`$ exactly, the full original uncertainty is paid back (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:9-13; Cover & Thomas, ch. 2).

**Full disclosure characterization (CLASSICAL).** For finite $`A`$, full eventual statistical disclosure on the complete future trace is equivalent to posterior point masses almost surely — equivalently, to mutually singular conditional future-trace laws for distinct positive-probability marks. With a deterministic finite set of candidate histories this is just: the future observation separates every pair with different target values. This is Principia's fiber theorem on a new measurement map (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:17).

## 5. A simple worked example

**The reversible counterexample that charges the premise.** Store a single fair bit, then repeatedly read an *unrelated* register. Every future prediction from that port can be **perfect**, forever, while the stored bit stays unknown forever (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:19).

Read against the contract: the bit is **conserved** — it sits intact in the history register, so $`A`$ factors through the full update $`C`$. But it is **inaccessible** to the register-reading observer, and — crucially — its omission *never* spoils that observer's predictions. This is exactly the separation the axiom is for: conserved, inaccessible, and harmless to the current forecast, all at once.

The same pattern appears natively on the BBP radix map: an omitted initial digit can survive exactly in the history register while every future *real phase* agrees. A later comparison of two decimal residues recovers it, whereas any fixed dyadic resolution eventually loses it (docs/AXIOM_OF_INFORMATION_CONSERVATION.md:19).

## 6. Main established results (labeled)

- **Information Conservation axiom** — **AUTHORIAL AXIOM / MODEL** (AXIOM_OF_INFORMATION_CONSERVATION.md:3). Proposed, not proved.
- **Factorization contract and entropy identity** — **CLASSICAL** mathematical statements (AXIOM_OF_INFORMATION_CONSERVATION.md:5-13).
- **Full-disclosure = point-mass posteriors / mutually singular laws** — **CLASSICAL / PROVED-LOCAL** (fiber theorem; :17).
- **Ordinal observer theorem.** For a nested family of records the incremental expected predictive gains are the decrease in conditional entropy of the fixed target; only countably many positive successor gains are possible, and at a limit of uncountable cofinality a finite posterior has already stabilized earlier — **PROVED-LOCAL / CLASSICAL** (AXIOM_OF_INFORMATION_CONSERVATION.md:21-25).
- **Paired normal streams.** Sparse BBP row edits give two individually hex-normal streams whose synchronous sum recovers the original phase; in every stationary prefix limit their shared information rate is exactly *four bits minus the entropy rate of the original phase*. This supplies a **specific channel and unit** for a possible persistent defect in π — but its size on the genuine source is **OPEN** (AXIOM_OF_INFORMATION_CONSERVATION.md:31).

## 7. Limitations and counterexamples

- **Do not read this as a global law.** The universal rule that *every* omission must later spoil *the same* observer's prediction is **REFUTED** by the persistent-hidden-register counterexample of §5 (AXIOM_OF_INFORMATION_CONSERVATION.md:27). Conservation of *all* distinctions holds only when $`C`$ is injective.
- The accounting is **target-and-observer-relative**, not a coordinate-free invariant (AXIOM_OF_INFORMATION_CONSERVATION.md:13).
- Three *different* observable claims must be kept apart: two histories yielding different future outcomes under an intervention; a hidden mark giving a forecasting advantage; and a model's forecast being miscalibrated. Each has its own test; a source mismatch, an unexpected outcome, and a high posterior ambiguity are not the same experiment (AXIOM_OF_INFORMATION_CONSERVATION.md:15).
- The winding stream of the authentic Oily–Macaroni packet is hex-normal **precisely when π is hex-normal** — which chains this page to an **OPEN** problem, not a resolved one (AXIOM_OF_INFORMATION_CONSERVATION.md:25). No result here bears on RH.

## 8. Related concepts and PRINCIPIA chapters

Related concepts: [Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md) · [Zero Is Not One Thing](Zero-Is-Not-One-Thing.md) · [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md) · [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) · [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

PRINCIPIA chapters: [Bookset Vol I Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) (the fiber theorem and knowledge-by-nonempty-fibers) · [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (ordinal-disclosure and paired-stream packets).

Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

## 9. Exact repository references

- docs/AXIOM_OF_INFORMATION_CONSERVATION.md:3-5 — the authorial axiom and the mathematical factorization contract ($`A`$ factors through $`C`$; injectivity for all distinctions).
- docs/AXIOM_OF_INFORMATION_CONSERVATION.md:9-15 — the disclosure identity $`H(A\mid F)=I(A;V\mid F)+H(A\mid F,V)`$ and the three distinct observable claims.
- docs/AXIOM_OF_INFORMATION_CONSERVATION.md:17 — full-disclosure characterization / fiber theorem.
- docs/AXIOM_OF_INFORMATION_CONSERVATION.md:19, :27 — reversible hidden-register counterexample; REFUTATION of the universal rule.
- docs/AXIOM_OF_INFORMATION_CONSERVATION.md:21-25, :31 — ordinal observer theorem; winding-stream normality tie to π; paired-stream entropy identity.
- docs/ARCHITECTURE.md:118 — globally-absent vs inaccessible-but-global vs never-scheduled probes.
