# PT-01–07 — The fellowship as a programmable gate array: what completeness transfers, what it cannot, and where the proof of normality has to live

Notation. S is the unilateral shift on ℓ²(ℕ₀) (SUCC), S* its adjoint (FUCC), P₀ = [S*, S] = |0⟩⟨0| (SPECULI SP-01). U_b f(x) = f(bx) on L²(𝕋), e_h(x) = e^(2πihx). A tape is a sequence u over {0,…,b−1}; 1_w(n) = 1 if u[n, n+|w|) = w. Status labels: CLASSICAL = a named theorem of the literature, imported and used as stated; PROVED LOCAL = proved here.

## PT-01 — Completeness of the gate library: Coburn and Wold

**(a) CLASSICAL (Coburn 1967).** C*(S) is the Toeplitz algebra and it is universal for a proper isometry: if V is any isometry on any Hilbert space with VV* ≠ I, there is a unique *-isomorphism C*(S) → C*(V) with S ↦ V. Hence for every non-commutative *-polynomial p: p(S,S*) = 0 ⇔ p(V,V*) = 0, ‖p(S,S*)‖ = ‖p(V,V*)‖, and the spectra agree.

This is the theorem behind SPECULI's acceptance law 𝒟∘ℰ = ℰ̂∘𝒟. The analytic mirror (multiplication by z on H², SP-02), every radix rail, the whole Koopman operator U_b on mean-zero functions (SP-05), and the Collatz even-branch isometry e_x ↦ e_{2x} on ℓ²(ℕ) are all proper isometries, so *every* identity, norm and spectrum built from SUCC and FUCC is the same in all of them. The mirror is not a choice of representation; for the gate library it is forced. That is a precise sense in which the object is formally complete: its equational and spectral theory is representation-independent.

**(b) CLASSICAL (Wold–von Neumann).** On L²(𝕋), U_b is an isometry whose unitary part is the constants; on mean-zero functions it is a pure shift of infinite multiplicity with wandering subspace W_b = span{e_h : b ∤ h}, L²₀ = ⊕_{k≥0} U_b^k W_b, and [U_b*, U_b] is the projection onto W_b. The rails of SP-05 are the cyclic subspaces of the vectors e_r, b ∤ r.

**(c) PROVED LOCAL (primitive-rail Weyl criterion).** x is normal in base b ⇔ N⁻¹ Σ_{n<N} e_h(bⁿx) → 0 for every *primitive* h (b ∤ h).
*Proof.* Weyl's criterion asks this for all h ≠ 0. For h = b^k r with b ∤ r, Σ_{n<N} e_h(bⁿx) = Σ_{n=k}^{N+k−1} e_r(bⁿx), which differs from the r-sum by at most 2k terms. ∎
So normality is decided on the wandering subspace: the boundary projector [U_b*, U_b] selects a sufficient set of tests. The place where SUCC and FUCC fail to be inverse is exactly the place where normality is tested.

## PT-02 — What transfers and what does not (PROVED LOCAL; elementary and decisive)

The orbit functionals ω_{x,N}(f) = N⁻¹ Σ_{n<N} f(bⁿx) are states on C(𝕋); x is normal iff ω_{x,N} → Lebesgue. The algebra C*(U_b) does not depend on x. Therefore no operator identity, norm or spectrum of the gate library distinguishes a normal x from a non-normal one: x = 1/7, a Liouville number and Champernowne's number are three *states* on one and the same algebra.

**Transfer principle.** Truths about the gate library (operators) transfer between all representations and all places for free (PT-01a). Truths about a configuration (a vector, a state, one orbit) transfer under no general principle. Normality of π is of the second kind. The author's hypothesis — "an analytic truth that holds at specific places generally may hold here specifically because of load-bearing rails" — is therefore a statement about how a specific *state* is assembled from states on rails where the truth is known. PT-06 makes that literal.

## PT-03 — Universality gives no normality; Gandalf is not a normality oracle

**H0 (the unrestricted FPGA hypothesis): REFUTED, with receipt.** "Formal completeness of the fellowship (universal instruction set, isometric SUCC with reciprocal FUCC, conserved norm) forces normal output." Receipt: `RING` (one instruction) and `TRIANGLE` (seven instructions) in `portarum_core.py` are lawful programs on SP-01's instruction set; the first emits 000…, the second emits 1 followed by k zeros for k = 1, 2, 3, … (aperiodic, density of ones → 0). Both run on the same isometries. By Minsky's theorem (CLASSICAL, as imported in SP-01) the same machine also emits every computable tape: every rational, every computable Liouville number, and Champernowne's normal number (CLASSICAL 1933).

**CLASSICAL (Rice 1953).** "The emitted tape is normal" is a non-trivial property of the function computed, hence undecidable from the program. (The set of normal numbers is Π⁰₃-complete: Ki–Linton 1994.) No computable Gandalf reads normality off a bitstream.

**Productive residue.** Conservation and completeness are properties of the gate library. They make the device universal, and for that very reason they cannot select the normal configurations. A proof for π must use the arithmetic of the particular bitstream. This does not weaken the FPGA picture; it says which part of it carries the theorem.

## PT-04 — Normality is the blindness of every finite aperture (PROVED LOCAL)

**Theorem.** For a tape u the following are equivalent.
(i) u is normal.
(ii) For every L ≥ 0 and every predictor g : {0,…,b−1}^L → {0,…,b−1}, lim sup_N N⁻¹ #{n < N : u_{n+L} = g(u[n, n+L))} ≤ 1/b.
(iii) The same with limit equal to 1/b.

*Proof.* (i)⇒(iii): the success frequency is Σ_v freq_N(v·g(v)) → b^L·b^(-(L+1)). (ii)⇒(i): induction on L that L-blocks are asymptotically uniform. L = 0: constant predictors give lim sup freq(j) ≤ 1/b for each of the b digits, whose frequencies sum to 1. Step: if some (L+1)-block frequency does not tend to b^(-(L+1)), pass to a subsequence along which all (L+1)-block frequencies converge to a law p with p(v·j₀) > b^(-(L+1)) for some v, j₀ (possible since the L-marginal is uniform by induction). The predictor g(v′) = argmax_j p(v′·j) then succeeds with limiting frequency Σ_{v′} max_j p(v′·j) > Σ_{v′} p(v′)/b = 1/b, contradicting (ii). ∎

**Corollary (the universality gap).** If π is normal then every finite-aperture truncation of the fellowship predicts its digits at exactly chance, while the full two-register machine predicts every digit. **Normality of π is the statement that the unbounded registers are indispensable at every finite aperture** — SP-01's remark "the finite-dimensional version alone is not universal", turned into the content of the conjecture. Finite-state strengthening (CLASSICAL): Agafonov 1968, Schnorr–Stimm 1972 — normal ⇔ no finite automaton wins.
Receipts: de Bruijn cycles of order n are exactly blind at every aperture L < n and perfectly predictable at aperture n; SOCIETATIS SO-08's false friend is beaten at aperture 2 (success 17/27 for b = 3).

## PT-05 — The Ring is a ring of poles; both conjectures are a residue at q = 1

Let D_u(q) = Σ u_n qⁿ and I_w(q) = Σ 1_w(n) qⁿ (the time-generating functions of SP-02 for the output port).

**(a) CLASSICAL (Pólya–Carlson 1921; Szegő 1922).** D_u is a rational function iff u is eventually periodic, and then its poles are roots of unity; otherwise the circle |q| = 1 is a natural boundary. So a Ring (ANULI N2) is literally a finite ring of poles on the unit circle, and the mirror of the digits of any irrational number cannot be continued across any arc: everything is in the boundary behaviour.

**(b) PROVED LOCAL (Abel form; Hardy–Littlewood Tauberian theorem imported).** u is normal ⇔ lim_{q↑1} (1−q) I_w(q) = b^(-|w|) for every word w. (Cesàro ⇒ Abel is elementary; Abel ⇒ Cesàro for bounded non-negative coefficients is Hardy–Littlewood.)
Compare SP-04: Collatz ⇔ lim_{q↑1} (1−q)⟨x|(I − qQ̂)⁻¹𝟙⟩ = 0 for every x > 1. **Both conjectures assert that a source-local residue of the same mirror at q = 1 takes its vacuum value** — one killed function and the value 0 for Collatz; all word indicators and the values b^(-|w|) for π.

**(c) PROVED LOCAL (flatness on the whole Ring).** If u is normal then for every word w and every real θ, N⁻¹ Σ_{n<N} (1_w(n) − b^(-|w|)) e^(inθ) → 0; equivalently the radial Abel residue of I_w(q) − b^(-|w|)/(1−q) vanishes at every point of |q| = 1.
*Proof.* f(n) = 1_w(n) − b^(-|w|) has correlations γ_k = lim N⁻¹Σ f(n+k)f(n), which exist by normality and vanish for |k| ≥ |w| (two disjoint |w|-blocks are asymptotically independent and uniform). Van der Corput's inequality gives lim sup |N⁻¹ Σ f(n)e^(inθ)|² ≤ H⁻¹ Σ_{|k|<H} |γ_k| ≤ (2|w| − 1)/H for every H. ∎
So passing the test at q = 1 for all words forces the absence of pole-like growth everywhere on the circle (Wall's theorem on arithmetic progressions, in mirror form). Receipt: exact vanishing of the lag-k correlations on a de Bruijn cycle.

## PT-06 — The bitstream of π: closed rails, their coupling, and the case that is a theorem

**(a) CLASSICAL (Bailey–Borwein–Plouffe 1997), replayed exactly.** With t_k = 4/(8k+1) − 2/(8k+4) − 1/(8k+5) − 1/(8k+6) = (120k² + 151k + 47)/(512k⁴ + 1024k³ + 712k² + 194k + 15), π = Σ_k 16^(-k) t_k and

    {16ⁿπ} = { Σ_j c_j [ Σ_{k≤n} (16^(n−k) mod (8k+j))/(8k+j) + Σ_{k>n} 16^(n−k)/(8k+j) ] }.

Each head term lives on a **closed rail**: multiplication by 16 on ℤ/q, q the odd part of the conductor, is a permutation, its Koopman operator is unitary, and its boundary projector is zero (compare FIDELITATIS FD-08's reversible odd-conductor grid). In ANULI's vocabulary every finite rail *is* a Ring. The orbit of π is a superposition of infinitely many Rings of growing conductor plus a contracting tail; equivalently x_n = {16x_{n−1} + t_n} (the zero-seeded recurrence).

**(b) PROVED LOCAL (decoupling criterion).** Let q₁,…,q_r be coprime to b with o_i = ord_{q_i}(b). The joint orbit n ↦ (bⁿ mod q_i)_i has period lcm(o_i) and is uniformly distributed on a cyclic subgroup of ∏⟨b⟩_i of index ∏o_i / lcm(o_i). The rails are jointly uniform (decoupled) iff the orders are pairwise coprime.
*Proof.* bⁿ mod q_i depends on n mod o_i bijectively onto ⟨b⟩_i; n ↦ (n mod o_i)_i has image the cyclic group generated by (1,…,1), of order lcm(o_i), which is everything iff the o_i are pairwise coprime (CRT). ∎

**(c) OBSERVED (exact integers).** For the BBP rails with k ≤ 40 (122 odd conductors): 4896 of 7381 pairs have coprime orders, yet log₂ ∏o_i = 440.7 against log₂ lcm(o_i) = 84.8. Pairwise the rails are mostly decoupled; jointly they are confined to a 2^(-356) fraction of the product. This is SO-08's lesson (pairwise independence is not joint independence) appearing in π's own gate array.

**(d) PROVED for each K (exact rational computation): the superposed rails wash out fast.** Let y_n^(K) = {Σ_{k=1}^{K} Σ_j c_j (16^(n−k) mod (8k+j))/(8k+j)}, the head sum on the first K clock ticks only. It is periodic in n with period P_K = lcm of the orders. Its exact star discrepancy from Lebesgue over one period is

| K | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| P_K | 3 | 30 | 210 | 630 | 6930 | 90090 | 90090 | 90090 |
| D*_K | 0.867 | 0.0874 | 0.0500 | 0.0316 | 0.00351 | 0.00163 | 0.00157 | 0.00138 |

(exact fractions for K ≤ 4 in the receipt). For K ≥ 5, D*_K < P_K^(-1/2): the finite gate array, run once around its joint Ring, is closer to uniform than P_K independent uniform samples would typically be. This is a theorem about a *periodic* object and proves nothing about π — the true orbit uses each rail configuration once, with conductors growing along the clock — but it is the first exact, source-specific measurement of the author's mechanism: the rails of π do carry the load, at every finite K tested.

**(e) CLASSICAL (Stoneham 1973; Bailey–Crandall 2002): the case where the mechanism is a theorem.** For the single tower of conductors 3^m in base 2, 2 is a primitive root, each closed rail is perfectly equidistributed (two orbit points in every interval of length 3^(-(m−1)); exact check m ≤ 7), the rails are nested, and α_{2,3} = Σ_m 3^(-m) 2^(-3^m) is provably normal in base 2. Here a truth that holds exactly at the finite places is transferred to the real place because one coherent tower carries the orbit. For π the conductors 8k+j do not form a tower.

**(f) CONJECTURED (Bailey–Crandall 2001, Hypothesis A, imported): the precise form of the author's hypothesis.** For x_n = {b x_{n−1} + r_n} with r_n a rational function of n tending to 0, the orbit either has finitely many limit points or is equidistributed. Under A, π is normal in base 16. OPEN. PT-06(d) is finite evidence of the right kind; PT-03 shows the statement must use the arithmetic of r_n.

## PT-07 — The other slots (no claims)

- **Collatz.** SP-04's transfer formula (𝓛_C F)(w²) = F₊(w) + wF₋(w³) and Abel identity are CORROBORATED by an independent exact replay (probe F). The even-branch isometry is a proper isometry, so PT-01(a) applies; by PT-02 the conjecture is again a statement about states (one x at a time), which is why #883/#884 found gaps and residues that do not decide individual orbits.
- **RH (CLASSICAL pointer only; nothing proved or used).** Nyman 1950, Beurling 1955, Báez-Duarte 2003: RH ⇔ the indicator of (0,1) lies in the closed span of the dilates x ↦ {1/(nx)}, n ≥ 1, in L²(0,∞). This is a cyclicity statement for a multiplicative semigroup of (scaled) isometries — the same operator species as the rails here (Beurling's invariant-subspace theory of the shift). It is the known formulation of RH that lives inside this object. The repository's RH discipline (AGENTS §7) is untouched: no source data, no zeros, no claim.
- **ER=EPR.** The only rigorous contact remains ANULI AN-02 (a classical observer inside two Weyl observers). Nothing in this packet supports a physical identification.
