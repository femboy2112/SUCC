# The RH Mountain II — The Top Hat and the Rabbit

> **π base-16/base-3 normality: OPEN · RH: OPEN (RH proved: NO).** This page explains the author's intuition; it promotes nothing the repository has not earned.

In [The RH Mountain I The Path and the Places](The-RH-Mountain-I-The-Path-and-the-Places.md) we assembled the completed zeta function: all the primes gathered as "places," the forgotten Gamma factor standing in as the place at infinity, and the functional equation read as the object *rotating against itself* until it folds into something you can read. That was the warm-up. It built the stage.

This page is about one word that walks onto that stage and makes the whole Riemann Hypothesis feel like it has already been proven. The word is **spectrum**. The author's instinct is that the primes, and then the zeros, are "the spectrum of the adelic object" — and that this is basically done, basically *Tate*. The surprising thing is that this instinct is both completely right and completely wrong at the same time, depending on which of two meanings of "spectrum" you have in your hand. Keeping those two meanings apart is the entire game. Letting them blur is exactly how a smart person talks themselves into thinking RH is nearly solved.

The author found the sharpest possible name for the blur, and it is the title of this page: *the top hat and the rabbit.*

---

## 1. One word, two meanings (Concept 07)

> *"I thought the primes being the spectrum of the adelic object was literally Tate wall lol."* — the author

### Plain terms

Here is the feeling. You line up all the primes, you add in the "prime at infinity" (the Gamma factor), and you notice: these look like the *spectrum* of one big arithmetic object. And "spectrum of an object" sounds like the kind of phrase that comes stamped **theorem**. So the author's gut says: *isn't this just Tate? Isn't this already a wall somebody built decades ago?*

Yes and no — and the "no" is the dangerous half. The word "spectrum" is doing two completely different jobs, and they feel like one job.

### The bridge

Start from the two faces of zeta:

```math
\zeta(s)=\sum_{n\ge 1} n^{-s}=\prod_{p}\frac{1}{1-p^{-s}}.
```

**Meaning A — "spectrum" as in *Spec*, the points of the object.** In the sense Grothendieck and Tate made precise, the "spectrum" of the integers, $`\mathrm{Spec}(\mathbb{Z})`$, is literally its set of *points* — one point per prime $`p`$ (the finite places). The adelic object assembles all of these at once and adjoins one more: the Archimedean place $`\infty`$ (our Gamma factor from Mountain I). So "the primes are the spectrum of the adelic object" — meaning *the primes are its points, its places* — is simply **true**, and it is the backbone of Tate's thesis (1950). This is the author's own Mountain I picture restated: the $`p`$-adic places where $`-1`$ gets locked in, plus the Archimedean place where the rotations live. The author is completely right. This wall exists.

**Meaning B — "spectrum" as in the *eigenvalues of an operator*, with the zeros as those eigenvalues.** Now write a nontrivial zero as

```math
\rho=\tfrac12+i\gamma.
```

The dream — call it Hilbert–Pólya — is that there is a single **self-adjoint operator** $`H`$ whose eigenvalues are exactly the heights $`\gamma`$. If such an $`H`$ existed, self-adjointness would force every $`\gamma`$ to be *real*, which forces every zero onto the line $`\mathrm{Re}(s)=\tfrac12`$, which is RH. Alain Connes (1998–99) turned this dream into something concrete on the "adele class space," and proved a clean equivalence:

```math
\textbf{RH}\iff \textbf{a positivity} \quad(\text{Weil's explicit-formula criterion, as a trace positivity}).
```

### What's actually true (and what isn't)

The pun is the whole trap. *Spec* (primes-as-points) and *spectrum* (eigenvalues-of-an-operator) share a word, and the entire Hilbert–Pólya/Connes program is the **bet that the two coincide** — that the points of the arithmetic object and the eigenvalues of some operator are the same list. That bet is exactly why the picture feels "already done." It is not done.

- **Meaning A — ESTABLISHED (classical, Tate / Grothendieck).** Primes + ∞ are the places of the adelic object. True and finished.
- **Meaning B — OPEN reformulation, NOT a proof.** "The zeros are the spectrum of a self-adjoint operator" is a *conjecture*, not Tate. And Connes' achievement, "$`\text{RH} \iff \text{positivity}`$," is a **translation of the problem into a different language, not a solution to it.** Turning RH into a positivity statement does not make the positivity true.

**Boundary.** This is the precise point the repository's firewall is built to guard. A positivity that shows up cheaply — a positive physical covariance, a positive Gram matrix, a positive "semantic" form — is **not** the completed Weil positivity that Connes' equivalence actually demands; easy look-alikes reproduce the harmless half without the real one (see [docs/CLAIM_SUPPLEMENT_COMPLETED_WEIL.md](../../docs/CLAIM_SUPPLEMENT_COMPLETED_WEIL.md) and [docs/CLAIM_SUPPLEMENT_CONNES_ORIENTED_SCALING.md](../../docs/CLAIM_SUPPLEMENT_CONNES_ORIENTED_SCALING.md)). "Zeros = spectrum of the adelic object" is the most sophisticated possible way to *state* RH. It is not a way to *prove* it. **RH: OPEN. No zero positions are used as inputs anywhere.**

---

## 2. Say it without the word "spectrum" (Concept 08)

> *"Lmao look at the tools Tate give us and describe the critical line zeros using something other than spectrum"* — the author

### Plain terms

This is a wonderful exercise, and it is a firewall in disguise. The word "spectrum" quietly smuggles in that unbuilt operator from Meaning B — it ships with an IOU. So the author sets a rule: *describe the zeros using only tools we actually own.* Ban the word and you are forced onto proven ground. It turns out you can do it two ways, and both are honest. Both describe the *same* zeros. Neither needs an operator.

### The bridge

**Description A — a single real wave crossing zero on a mirror.** The functional equation makes $`s`$ and $`1-s`$ interchangeable:

```math
\xi(s)=\xi(1-s).
```

The line $`\mathrm{Re}(s)=\tfrac12`$ is the *mirror* of this symmetry — the locus exactly halfway between every $`s`$ and its partner $`1-s`$. Now stand on that mirror, $`s=\tfrac12+it`$. There the complex conjugate and the functional-equation partner are the *same point*, because $`\bar s = \tfrac12-it = 1-s`$. So

```math
\xi(\bar s)=\xi(1-s)=\xi(s),
```

and since $`\xi`$ is real on the real axis (Schwarz reflection gives $`\xi(\bar s)=\overline{\xi(s)}`$), the two facts collide into $`\overline{\xi(s)}=\xi(s)`$ — meaning $`\xi(\tfrac12+it)`$ is a **real number**. On the mirror, the whole complex object collapses to one real, oscillating wave:

```math
Z(t)=\xi \left(\tfrac12+it\right)\in\mathbb{R}.
```

The zeros *on the line* are just the places where this real wave crosses zero — its **sign changes**. No operator. No eigenvalue. A real function wiggling through the axis. (This is the author's Mountain I picture paying off: the functional equation is "rotate against itself," the critical line is where it folds exactly onto itself, and $`Z(t)\in\mathbb{R}`$ is "the collapse back to a readable value.")

**Description B — the frequencies that correct the prime count.** The Riemann–von Mangoldt explicit formula writes the running count of prime powers as a smooth main term plus a sum over the zeros $`\rho`$:

```math
\psi(x)=x-\sum_{\rho}\frac{x^{\rho}}{\rho}-\log(2\pi)-\tfrac12\log \left(1-x^{-2}\right).
```

Write $`\rho=\beta+i\gamma`$. Then each term carries $`x^{\rho}=x^{\beta} e^{ i\gamma\log x}`$ — an oscillation of **frequency** $`\gamma`$ and **amplitude** $`x^{\beta}`$. So the zeros are the *overtones* of the prime count: the pure tones whose sum bends the smooth curve $`x`$ into the real, jagged staircase of the primes. This is the "music of the primes" in the literal Fourier sense — not the spectrum of an operator, the frequency content of a fluctuation.

### What's actually true (and what isn't)

- **Both descriptions are ESTABLISHED, classical, and operator-free.** Description A is pure functional equation + Schwarz reflection (Tate-era tools). Description B is Riemann and von Mangoldt.
- In Description A, Hardy (1914) proved there are **infinitely many** real zero-crossings of $`Z(t)`$. In Description B, the duality between zeros and primes runs both ways.
- In Description A's language, RH says *all* of $`\xi`$'s zeros are these on-mirror crossings — none has drifted off. In Description B's language, RH says every overtone decays at the **same** rate, $`|x^{\rho}|=x^{1/2}`$, i.e. all $`\beta=\tfrac12`$ — pure harmonics, all at one height.

**Boundary.** Here is the seam, and it is bright. *Describing* the zeros is not *locating* them. "Infinitely many crossings" (Hardy) is not "all crossings." A two-way duality between zeros and primes does not, by itself, pin the zeros to the line. That pinning **is RH**, and it is **OPEN**. Both descriptions are true today; neither moves the problem an inch closer to proven. **No zero positions are used as inputs.** (Repository anchor: [docs/RH_HANDOFF.md](../../docs/RH_HANDOFF.md).)

---

## 3. The top hat and the rabbit (Concept 09)

> *"Notice how these are all just spectrum wearing a top hat."* — the author

### Plain terms

This is the moment the author catches the trick in the act, and it is genuinely sharp. We just worked hard to describe the zeros *without* saying "spectrum" — real wave on a mirror, overtones of the prime count — and the author looks at both and says: these are still spectrum. You changed the costume, not the creature. The only way to describe the zeros that *isn't* secretly spectral is the empty one ("$`\xi`$'s zeros are $`\xi`$'s zeros"). The zeros really are a spectral object, from every angle you can see them.

So picture a stage magician. The **top hat** is the spectral look — the costume. It is free; you can put it on the zeros in a dozen ways and every one fits. The **rabbit** is the thing that would make the trick real: an actual operator whose eigenvalues these are, or an actual positivity that forces them onto the line. The audience sees the hat and *assumes* the rabbit. But the rabbit was never in the hat. **The gap between the free hat and the missing rabbit is exactly RH.** That is why RH looks so obviously true — the spectrum is free to see from every side — and stays unproven for 160-plus years — the mechanism that would force it was never produced.

### The bridge

Two columns. One is free. One is unpaid.

**Free (descriptive spectrality — all established):**
- The zeros' spacings match random-matrix (GUE) statistics — Montgomery–Odlyzko. *(A statistical resemblance, not a physics claim; "quantum vibes" here is an analogy, never physical quantum mechanics.)*
- They are Fourier-dual to the primes — the explicit formula, §2B.
- They are the zero-crossings of the self-dual real wave $`Z(t)`$ — §2A.

**Unpaid (a mechanism that forces the spectrum to be *real* — this is the rabbit):** either

```math
\exists H=H^{*}\ \text{self-adjoint with eigenvalues }\lbrace \gamma\rbrace \quad(\text{Hilbert–Pólya}),\qquad\text{or}\qquad \text{completed Weil/Connes positivity}.
```

Self-adjoint would *force* $`\gamma\in\mathbb{R}`$; positivity would *force* the explicit-formula quadratic form to be nonnegative. Either one closes RH. Neither has been produced over the rationals.

### Where the rabbit was actually real: the function-field world

There is exactly one world where the magician really does pull a rabbit out of the hat — and it is the deepest reason to take the whole spectral instinct seriously. For a curve $`C`$ over a finite field $`\mathbb{F}_q`$, the analogue of RH is a **theorem** (Weil, 1940s; Deligne, 1974). Its zeta function is a ratio of polynomials,

```math
Z(C,T)=\frac{P(T)}{(1-T)(1-qT)},\qquad P(T)=\prod_{i=1}^{2g}\left(1-\alpha_i T\right),
```

and the $`\alpha_i`$ are a **genuine spectrum**: the eigenvalues of the Frobenius operator acting on $`\ell`$-adic étale cohomology $`H^1_{\text{ét}}(C)`$. The Riemann Hypothesis here is the statement $`|\alpha_i|=q^{1/2}`$, and it is proved **precisely because the rabbit is real** — a true operator (Frobenius), forced onto that circle by a true positivity (the Hodge index theorem / intersection theory on the surface $`C\times C`$; Poincaré duality).

So the author's top-hat instinct is not a mistake — it is **the theorem's own shape**: wherever RH is actually proven, it is proven by the zeros being a real spectrum of a real operator pinned by a real positivity. The costume is honest. The trouble over the ordinary integers, $`\mathrm{Spec}(\mathbb{Z})`$, is that **there is no Frobenius and no base geometry** to host the operator. The hat is present; the rabbit is absent.

### What's actually true (and what isn't)

- **Descriptive spectrality: ESTABLISHED and free.** The zeros look and behave spectral from every direction.
- **A mechanism forcing them real: UNPAID.** The self-adjoint operator (Hilbert–Pólya) and the completed positivity (Weil/Connes) are both **OPEN**. Producing either *is* proving RH.
- **Function-field RH: PROVEN** (Weil/Deligne). **Number-field RH: OPEN.** The analogy between the two worlds has **not transferred** — the missing ingredient is the geometry over $`\mathrm{Spec}(\mathbb{Z})`$. Deninger's conjectural cohomology, the "field with one element" $`\mathbb{F}_1`$ dream, and Connes' adele-class-space program all try to build that missing geometry. **None has succeeded.**

**Boundary.** "Spectrum wearing a top hat" is, almost word for word, the repository's firewall stated as poetry: a positive physical / semantic / Gram / spectral look reproduces cheaply, but it is **not** completed Weil positivity. The author independently restated the exact discipline this project is built to enforce (see [docs/FOUNDATIONS.md](../../docs/FOUNDATIONS.md) and [docs/METHOD.md](../../docs/METHOD.md)). **RH: OPEN (RH proved: NO). No zero positions are used as inputs.**

---

## Why this is the opposite of crankery

Notice what just happened. We did not find a clever new way to prove RH. We found the *exact location of the hole* — and gave it a name you can't un-see. The spectrum is free; the operator-or-positivity that would force it real is the thing nobody has built; that one gap is the whole hypothesis. Knowing precisely which impossible object is missing — operator, positivity, or the geometry under $`\mathrm{Spec}(\mathbb{Z})`$ — is the opposite of thinking RH is one clever step away. It is why the author, seeing the gap in full, chooses to go forge equipment on a smaller, more honest peak first.

That peak is π-normality — a mountain with a carrier you can actually hold. Where RH's "carrier" is the primes (the thing no one controls), π base-16 has an explicit, finite recurrence you can write down and poke. The cancellation you would need there and the cancellation RH needs rhyme, which is why it is the place to build the gear. That climb, and its own loud open status, is the subject of [Why Pi The Forge](Why-Pi-The-Forge.md).

---

*Part of the SUCC human-readable guide — see [Home](Home.md). The author's expressions here are a descriptive vocabulary for a real intuition, not lemmas; every seam between the picture and the earned theorem is marked on purpose. Function-field RH is a theorem; number-field RH and π base-16/base-3 normality are both **OPEN**.*