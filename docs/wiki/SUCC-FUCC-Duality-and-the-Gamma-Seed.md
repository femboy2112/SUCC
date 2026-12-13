# SUCC–FUCC Duality and the Gamma Seed

*Continue into Main XXIX · [CUCC and the fellowship](Bookset-Vol-IV-CUCC-and-the-Fellowship.md)*

*Encyclopedia of Observational SUCC — Arithmetic. This article explains the two primitive arithmetic moves of the theory (additive succession and multiplicative prime dilation), the exact algebraic law that binds them, and the finite "Gamma seed" correction that mediates between additive and logarithmic succession. For the downstream use of these objects in the π program see [The Pi Normality Program](The-Pi-Normality-Program.md) and [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md).*

## 1. Plain-language meaning

Observational SUCC models how a finite observer builds arithmetic out of causal interactions, and it does so from two primitive moves rather than one. The first move is **succession**: the observer takes a known state and advances it by one declared unit. The second move is **prime dilation**: the observer rescales a state by a genuine prime, turning the additive clock into a multiplicative one. We call the additive side SUCC and the multiplicative side FUCC, and the central structural fact — the **SUCC–FUCC duality** — is that these two moves do not act independently; they satisfy an exact commutation (braid) law.

The **Gamma seed** is a separate, smaller object. When an observer compares the additive increment of a positive real ($x\mapsto x+1$) with the increment it induces on the logarithmic scale ($\log x\mapsto\log(x+1)$), the two do not agree. Their mismatch is a small positive quantity $\delta(x)$ whose accumulation over successive integers reproduces the Euler–Mascheroni constant and the digamma function. It is the finite, source-typed residue left over when additive succession is read on a logarithmic carrier.

## 2. Why it is necessary in the framework

A theory of embodied, finite observers cannot help itself to "the integers" and "the primes" as a single pre-given structure. It must say *which move* an observer performs and *on which carrier*. SUCC is the move an observer can always perform — step forward by a unit — and it is deliberately the weakest possible: on its own it carries no holonomy and no number-theoretic content (see §6, classical/pure-gauge status). FUCC is the move that introduces genuine multiplicative structure, and it is where primes enter the theory as the only admissible dilation labels.

The duality law matters because the whole arithmetic program depends on being able to pass between the additive view (where the BBP recurrence lives, see [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md)) and the multiplicative view (where Euler products and the Gamma factor would live, if they could be built). The Gamma seed is necessary because the gap between an additive and a logarithmic carrier is exactly the kind of finite correction an observer actually measures, and it provides a genuine same-carrier bridge to the Basel value $\zeta(2)$. Whether any of this reaches the completed Weil form of the Riemann program is a separate and open question (see §7 and [The Riemann Connection](The-Riemann-Connection.md)).

## 3. How it differs from the conventional use

In conventional mathematics the successor and multiplication-by-$p$ are just two operations on $\mathbb{Z}$, and one rarely writes down their commutation law explicitly. In Observational SUCC the law is load-bearing and is stated as an operator identity, with a careful distinction between an *integer address discrepancy* and a *scalar operator commutator* — they are not the same object (see §6).

Two further departures are essential and are both guard-rails rather than decorations:

- **FUCC labels must be genuine primes.** A "fake prime" such as $6$ is rejected at the prime-jet interface; the dilation algebra continues formally to composite integers but that continuation is explicitly *not* prime-source authentication.
- **The dilation operators are not unitary.** Naive unitarity of the SUCC/FUCC pullbacks is refuted on the natural weighted space (see §6), so one may not quietly treat FUCC as a unitary representation en route to a zeta-zero spectral observer.

Conventionally one also writes $\log(x+1)-\log x\approx 1/x$ and moves on. The theory keeps the *exact* correction $\delta(x)=1/x-\log(1+1/x)$ as a first-class, positive, source-typed object, because its accumulation is where $\gamma$, the digamma function, and $\zeta(2)$ appear on one carrier.

## 4. Rigorous definitions (declared model)

**Unit successor (proto-SUCC).** For a declared direction/unit symbol $D$, the primitive move is

```math
S_D(x)=x+D,
```

acting on the $\mathbb{Z}$-module of coefficients in $1$ and $D$, with no assumption that $D$ is invertible. Iterated from $0$ it gives universal position $nD$; taking $D=1$ recovers the ordinary integer successor $S\,|n\rangle=|n+1\rangle$. For a $p$-local unit $d$, multiplication $C_d(x)=d\cdot x$ conjugates ordinary SUCC to $S_d$ on the whole modular clock, so a change of unit is a genuine reference-frame change.

**FUCC prime dilation.** For a genuine prime $p$ the dilation is $V_p\,|n\rangle=|pn\rangle$, and the SUCC and FUCC moves satisfy the **affine duality law**

```math
V_p\,S_d = S_{pd}\,V_p .
```

Equivalently, on the integer address level, $V_pS_d$ and $S_dV_p$ differ by the discrepancy $d(1-p)$, which normalizes to $1-p$ only when $d$ is locally invertible. The contravariant integer pullbacks obey $T_S T_p = T_p T_S^{\,p}$ together with multiplier commutation.

**Gamma seed defect.** On the positive reals the additive and logarithmic increments disagree: $(x+1)-x=1$ while $\log(x+1)-\log x=\log(1+\tfrac1x)$. The source-typed correction is

```math
\delta(x)=\frac1x-\log\!\left(1+\frac1x\right)\ \gt\ 0 .
```

Accumulating $\delta$ over lawful integer successors yields the translated Euler field $E_1(x)=\log x-\psi(x)$ (with $\psi$ the digamma function), which satisfies

```math
E_1(x)-E_1(x+1)=\delta(x),\qquad E_1(x)\to 0\ \ (x\to\infty),\qquad E_1(1)=\gamma .
```

The normalizing condition $E_1(x)\to0$ removes the otherwise arbitrary $1$-periodic gauge. The derivative tower obeys $E_r'=-r\,E_{r+1}$, and at $x=1$ gives $-E_1'(1)=\zeta(2)-1$, a same-carrier bridge to the Basel value.

**Factorial / Gamma FUCC reconstruction.** The theory also carries a $\mathrm{NatPoint}\to\mathrm{RPoint}\to\Gamma\to\mathrm{RPoint}\to\mathrm{NatPoint}$ round-trip and a FUCC$\times$SUCC factorial lift, in which the prime dilation acts by the exact integer carry formula $V_pS=S^{p}V_p$ and a positive source with all factorial moments is uniquely $\mathrm{Exp}(1)$.

## 5. A simple worked example

Take the prime $p=2$ and the unit $d=1$, and apply the duality law to the state $|n\rangle$:

```math
V_2\,S_1\,|n\rangle = V_2\,|n+1\rangle = |2n+2\rangle,
\qquad
S_{2}\,V_2\,|n\rangle = S_{2}\,|2n\rangle = |2n+2\rangle .
```

Both routes land on $|2n+2\rangle$, confirming $V_2S_1=S_2V_2$: dilating after one additive step equals taking two additive steps after dilating. The integer address discrepancy here is $d(1-p)=1\cdot(1-2)=-1$ when one instead compares $V_2S_1$ with $S_1V_2$.

For the Gamma seed, evaluate the defect at $x=1$:

```math
\delta(1)=1-\log 2\approx 0.3069 ,
```

and summing the defects from $1$ upward recovers $E_1(1)=\gamma\approx0.5772$, the Euler–Mascheroni constant, read off the same carrier that produced the additive succession.

## 6. Main established results (with status labels)

- **Proto-SUCC is classical and pure-gauge.** $S_D(x)=x+D$ and its linear jets evolve by the integer Pascal shift $x_n=x_0+nd_0+\binom{n}{2}a$; all such finite source-connected maps are flat. **CLASSICAL.** This does *not* establish prime zeta measures, Gamma completion, holonomy, or completed Weil positivity. (`docs/ARCHITECTURE.md`, "Proto-SUCC one level higher", L186–196.)
- **SUCC/FUCC pullbacks obey the affine and braid laws.** $V_pS_d=S_{pd}V_p$ and $T_ST_p=T_pT_S^{\,p}$ with multiplier commutation (ZCR-F01). **PROVED-LOCAL.**
- **Prime jets require genuine primes.** $T_p r_{p^a}=r_{p^{a-1}}$ for genuine prime $p$; the fake "prime" $6$ is rejected at the prime-jet interface (ZCR-F02). **PROVED-LOCAL.**
- **Unitarity is refuted.** On $\ell^2(\mathbb{N},1/[k(k+1)])$ the pullbacks have $\lVert T_q\rVert=q$ and $\lVert T_S\rVert=\sqrt3$, so naive unitarity fails (ZCR-F03). **REFUTED.**
- **The Gamma defect bridges to Basel.** $E_1(1)=\gamma$ and $-E_1'(1)=\zeta(2)-1$ on one carrier. **CLASSICAL.** (`docs/FOUNDATIONS.md` §0b, L54–58.)
- **Shared positive moment carrier.** The Euler defects and the BBP forcing share a positive moment carrier with $4\,H_\Gamma\le H_{\mathrm{BBP}}\le 30\,H_\Gamma$ for all finite moment Gram dimensions. **PROVED-LOCAL**, but this is a *compatibility geometry*, not a unique arithmetic source selection (GZB-01–13).
- **Factorial / Gamma reconstruction.** The $\Gamma$ successor conjugacy, the unique $\mathrm{Exp}(1)$ moment source, and the integer carry formula $V_pS=S^{p}V_p$ hold (FGF-1–5, FGF-7–10). **PROVED-LOCAL / CLASSICAL.**

## 7. Limitations and counterexamples

- **An integer address discrepancy is not a scalar commutator.** The duality law's discrepancy $d(1-p)$ must not be read as an operator commutator; conflating them overstates the structure (`docs/ARCHITECTURE.md` L190).
- **The unit-clock coincidence does not build the Gamma factor.** For odd $p$ the unit-clock period $\varphi(p^r)=(p-1)p^{r-1}$ equals the SUCC/FUCC prime-jet gap $p^r-p^{r-1}$, but this is an equality of integers over *different* clock domains and does not by itself establish the zeta Gamma factor (`docs/ARCHITECTURE.md` L200).
- **Phase is not determined by moments.** A complex function can agree with all factorial values, the full radial spiral, poles, residues and recurrence while carrying a different phase (FGF-6, **REFUTED** overclaim); the periodic mutant violates log-convexity and positive Mellin uniqueness.
- **A positive moment/Hankel Gram is not the Weil form.** The factorial-Gamma supplement states plainly **"RH PROVED: NO"**; a positive moment or Hankel Gram is explicitly *not* the completed signed Weil/Suzuki form, and $\mathrm{source}\to\mathrm{signed\text{-}Weil\ positivity}$ is **UNVERIFIED** (FGF header, adversarial barriers).
- **No established spectral bridge to zeta zeros.** An analytically source-faithful intertwiner from the residue pullbacks to a zeta-zero spectral observer is **UNVERIFIED** (ZCR-F04); unitarity is refuted (above), so no such bridge may be assumed.
- **The base square is flat.** The SUCC/FUCC affine square carries no holonomy certificate; carry data are arithmetic transfer corrections, not curvature.

## 8. Related concepts and PRINCIPIA chapters

Related concepts: [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Pi Normality Program](The-Pi-Normality-Program.md) · [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [The Riemann Connection](The-Riemann-Connection.md) · [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) · [Glossary and Notation](Glossary-and-Notation.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

PRINCIPIA chapters: [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) (the Operatoris and factorial/Gamma lineage) and [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (the carrier foundations feeding the π spine).

## 9. Primary repository references

- `docs/ARCHITECTURE.md`, "Proto-SUCC one level higher: a path of one variable D-unit" (L186–196) and "SUCC finite differences as the classical Mahler coordinate system" (L198–206) — proto-SUCC, the affine law, the integer-discrepancy caution, the $\varphi(p^r)$ coincidence.
- `docs/CLAIM_SUPPLEMENT_ZERO_CENTERED_FUCC.md` — ZCR-F01–F04 (pullback laws, genuine-prime requirement, refuted unitarity, unverified intertwiner); controls in `tests/test_zero_centered_fucc.py`.
- `docs/FOUNDATIONS.md` §0b, "Zero/one carrier geometry and the finite Gamma defect" (L54–58) — $\delta(x)$, $E_1(x)=\log x-\psi(x)$, the $\zeta(2)$ bridge, the shared moment carrier (GZB-01–13, `CLAIM_SUPPLEMENT_GAMMA_ZERO_ONE_BRIDGE.md`).
- `docs/CLAIM_SUPPLEMENT_FACTORIAL_GAMMA_FUCC.md` — FGF-1–10 (reconstruction, carry formula, the refuted FGF-6, the "RH PROVED: NO" boundary); derivations in `research/2026-10-16/FACTORIAL_GAMMA_FUCC_SUCC.md`.
