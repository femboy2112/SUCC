# Zero Is Not One Thing

*Status: the distinctions on this page are **DEFINITIONS** backed by **CLASSICAL** finite algebra and optimal-recovery theory. The antitone constraint law and the gauge invariance of a centered potential are **CLASSICAL / PROVED**; the hidden-response optimal error is **PROVED-LOCAL**; the oriented-germ chart is a **DEFINITION**. No result here advances π base-16 normality or RH — both remain **OPEN**. The single most important rule of the page is a prohibition: the four zeros below are **not universally identical**, and collapsing them is how false inferences get smuggled in.*

Observational SUCC treats the symbol $`0`$ the way a careful surveyor treats the word "level": it depends entirely on *relative to what*. The theory forbids conflating four genuinely different things that English and ordinary notation all spell "zero." This is not pedantry — several of the corpus's firewalls are exactly the refusal to let one kind of zero license an inference that only another kind would support.

---

## 1. What this is, in plain terms

There are four zeros in Observational SUCC, and they do different jobs:

1. **Arithmetic / algebraic zero** — the additive identity, the zero polynomial $`f=0`$, the literal BBP seed $`U_0=0`$. A value that is genuinely *nothing added*.
2. **Gauge-neutral relative reading** — a quantity measured *from a chosen reference*, like a centered potential $`V(x)-V(x_0)`$, which reads zero at the reference but says nothing absolute.
3. **Measurement kernel / indistinguishability null** — states that are *not* zero but *read* as zero to a given instrument: the kernel $`\ker P`$, $`\ker E`$, the hidden-response map $`K_A`$.
4. **Null information / oriented-zero germ** — a *report that vanished*, conditional on what memory and which source class, where even a zero **value** can carry a nonzero **direction** (a nonzero jet).

A zero in one sense is not automatically a zero in any other. "Zero is a typed relation, not an unbounded permission to infer" (docs/CONTEXTUAL_ZERO_BACKBONE.md:33).

## 2. Why the framework needs it

The theory is about a finite observer building knowledge from readings. Every "this is zero" is really "this reads zero under this interpretation, from this reference, to this instrument, given this memory." If those qualifiers are dropped, the observer starts inferring things it has not earned:

- It would read a *kernel* zero (two states the instrument cannot tell apart) as an *arithmetic* zero (the states are equal) — exactly the hidden-fiber error the theory is built to charge for.
- It would read a *gauge* zero (zero at a chosen reference) as a *physical* zero (an energy-minimizing vacuum) — the overclaim the corpus explicitly blocks.
- It would read a zero **value** as a zero **germ** (no local structure) — missing an orientation that is still recoverable.

Separating the four is what keeps the π-frontier work honest: a vanished partial sum is not a proof of cancellation, and a neutral reference is not a derived source.

## 3. How this differs from the conventional use

Conventional mathematics also distinguishes "$`f=0`$ as a polynomial" from "$`f`$ vanishes at a point," but typically treats the difference as obvious and context carries it. SUCC makes the context a *typed object* and refuses to let it stay implicit. Two sharper departures:

- Even **within** algebraic zero, there are four distinct **authority levels** — a zero can be universal, carrier-true, belief-justified, or merely a candidate (see §4). Ordinary practice rarely tracks *who is entitled to assert* a vanishing identity.
- The **oriented germ** idea — that a zero value can carry a nonzero first-order jet, so $`C_J(0)=I`$ while $`C_J'(0)=2J`$ — is treated as a first-class distinction, not an afterthought about derivatives (docs/principia/SOURCE_PASSPORT.md:35).

## 4. Rigorous definition / declared model

**(i) Arithmetic zero, and its four authority levels.** Fix the coordinate ring $`R=\mathbb{Q}[x_1,\dots,x_d]`$ of a finite declared source, with current belief support $`B \subseteq X`$. Define the vanishing ideal

```math
I(B) = \{\, f \in R : f(s) = 0 \ \text{for every } s \in B \,\}.
```

A vanishing can then be (docs/CONTEXTUAL_ZERO_BACKBONE.md:27-35):

- **universal** — $`f=0`$ in $`R`$ (the zero polynomial);
- **carrier-true** — $`f \in I(X)`$: zero at every state of the declared carrier, without being the zero polynomial;
- **belief-justified** — $`f \in I(B)\setminus I(X)`$: entitled now, only because the belief support has shrunk;
- **candidate** — not yet entailed by $`B`$.

These are **four different authority levels**, and the literal seed $`U_0=0`$ lives at the first.

**(ii) Gauge-neutral relative reading.** For any $`V:X\to\mathbb{Q}`$ and reference port $`x_0`$, the centered potential $`V(x)-V(x_0)`$ is invariant under $`V \mapsto V+c`$ and equals zero at $`x_0`$. This does **not** establish that $`x_0`$ is a physical energy-minimizing vacuum or that other values of $`V`$ vanish (docs/CONTEXTUAL_ZERO_BACKBONE.md:35).

**(iii) Measurement kernel.** A readout that loses distinctions has a nontrivial kernel: nonzero states that produce identical outputs. The hidden-response map $`K_A`$ captures exactly the part of a readout an intervention does **not** descend; the optimal prediction error on a hidden fiber is $`r^\ast\lVert F|_N\rVert`$, not zero (docs/principia_observatoris/02_causality_geometry.md:59-98, :100-158).

**(iv) Null information / oriented germ.** A null report must *state which report vanished, conditional on which retained memory and which source class*. A zero-valued oriented germ can carry a nonzero jet; for $`J^2=-I`$ the Cayley chart gives

```math
C_J(0) = I, \qquad C_J'(0) = 2J.
```

The chart at the neutral point, the singularity of a lane parameter, and an arithmetic zero each have their **own domain** (docs/principia/SOURCE_PASSPORT.md:35; docs/principia/INGREDIENTS.md:10).

## 5. A simple worked example

Compare the real-qubit states $`|0\rangle`$ and $`|1\rangle`$ against a few "zeros" at once (docs/FOUNDATIONS.md:134-144):

- The BBP seed $`U_0=0`$ is an **arithmetic** zero: genuinely the additive identity that starts the recurrence.
- Measure $`|0\rangle`$ and $`|1\rangle`$ in the **X-basis**: the two instruments produce *identical outcome laws*. The difference between the states lies in the instrument's **kernel** — a type-(iii) zero. The states are **not** equal; a Z-basis instrument separates them perfectly. Reading the X-basis null as "the states are equal" is precisely the forbidden collapse of (iii) into (i).
- Center a potential at state $`x_0`$: $`V(x_0)-V(x_0)=0`$ is a type-(ii) zero. It marks a *chosen reference*, not a ground state.
- Finally a Cayley germ with $`C_J(0)=I`$ but $`C_J'(0)=2J\neq 0`$: the **value** is the identity-shift zero while the **first-order jet** is nonzero — a type-(iv) distinction. Reversing the germ's orientation preserves the value and flips the differential.

Four readings print "zero"; four different facts are true.

## 6. Main established results (labeled)

- **Four algebraic authority levels** — **DEFINITION / CLASSICAL finite algebra** (CONTEXTUAL_ZERO_BACKBONE.md:27-35).
- **Antitone constraint law.** If an actualized observation shrinks belief from $`B_n`$ to $`B_{n+1}\subseteq B_n`$, then

```math
I(B_n) \subseteq I(B_{n+1}).
```

**CLASSICAL / PROVED-LOCAL**: learning can only *add* justified present-stage identities (CONTEXTUAL_ZERO_BACKBONE.md:45-51).

- **Gauge invariance of the centered potential** — **CLASSICAL** (CONTEXTUAL_ZERO_BACKBONE.md:35).
- **Optimal hidden-fiber error $`r^\ast\lVert F|_N\rVert`$ (CG-03)** — **PROVED-LOCAL** reproof of classical optimal recovery (02_causality_geometry.md:100-158).
- **Oriented germ $`C_J(0)=I,\ C_J'(0)=2J`$** — **DEFINITION** (SOURCE_PASSPORT.md:35).

## 7. Limitations and counterexamples

- The four zeros are **not universally identical**; the page is a set of prohibitions, not an identity theorem. A non-injective chart ($`x\mapsto x^2`$ collapsing $`+2`$ and $`-2`$) can preserve true identities while destroying source distinctions — a (iii)-vs-(i) hazard made concrete (CONTEXTUAL_ZERO_BACKBONE.md:55).
- A movement can invalidate a **belief-justified** zero without erasing its earlier witnessed truth: "we learned $`x-2=0`$, then moved to position 3" leaves $`x-2=0`$ a valid *past* fact, not a current-stage law (CONTEXTUAL_ZERO_BACKBONE.md:53).
- None of these distinctions proves normality. The tempting uniform-coboundary shortcut — treating a selected signed sum as a clean (i)-type zero — is **blocked by the base-16 map's fixed point** (CONTEXTUAL_ZERO_BACKBONE.md:101). A vanished partial report is not a cancellation theorem; π base-16 normality and RH remain **OPEN**.

## 8. Related concepts and PRINCIPIA chapters

Related concepts: [Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md) · [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) · [Information Conservation](Information-Conservation.md) · [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) · [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

PRINCIPIA chapters: [Bookset Vol I Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) (hidden-response map and indistinguishability null) · [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (null-information and oriented-germ packets).

Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).

## 9. Exact repository references

- docs/CONTEXTUAL_ZERO_BACKBONE.md:27-35 — four algebraic authority levels; centered-potential gauge zero; "zero is a typed relation."
- docs/CONTEXTUAL_ZERO_BACKBONE.md:45-55, :101 — antitone law; non-injective chart; movement vs observation; base-16 fixed-point block.
- docs/principia/SOURCE_PASSPORT.md:35 — null information, oriented zero, $`J*0`$; $`C_J(0)=I`$, $`C_J'(0)=2J`$.
- docs/principia/INGREDIENTS.md:10 — null readout vs oriented germ; value vs differential.
- docs/principia_observatoris/02_causality_geometry.md:59-98, :100-158 — hidden-response map $`K_A`$; CG-03 optimal hidden-fiber error.
- docs/FOUNDATIONS.md:134-144 — the real-qubit X-basis / Z-basis example and the data-processing inequality.
