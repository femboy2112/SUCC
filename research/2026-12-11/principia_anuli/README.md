# PRINCIPIA ANULI — the Ring: Sméagol/Gollum duality of the third observer, the coherence spectrum of the Collatz journal, and the synchronization horizon

Research date 2026-12-11. Additive draft on Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2, branch `research/principia-anuli-2026-12-11`. Read-only inputs: [CONIUNCTIONIS #887](https://github.com/femboy2112/SUCC/pull/887) (CUCC as realized common report, CNJ-01–04), [SOCIETATIS #888](https://github.com/femboy2112/SUCC/pull/888) (fellowship guard, two-bank repair, Ring alias, false friend), [DIFFUSIONIS #885](https://github.com/femboy2112/SUCC/pull/885), [#883](https://github.com/femboy2112/SUCC/pull/883), [#884](https://github.com/femboy2112/SUCC/pull/884), CONVOLUTIONIS #879.

**Author cue (2026-12-11).** SUCC × FUCC ∼ CUCC as Frodo, Samwise and Sméagol/Gollum: Frodo leads with Sam carrying sustenance and arithmetic baggage; when Frodo is lost Sméagol leads in a basis that respects the path; sometimes Sméagol finds its ring and goes Gollum (SUCC and FUCC decohere, CUCC reads garbage or approaches no information) and Sam, Frodo or both must intervene.

**Steelman.** SOCIETATIS already turned the fellowship into guard projectors, repair and aliases. What it leaves open is the third observer itself: *what* is Sméagol as a mathematical object, *why* can the same object read garbage, *what* is a Ring, and how long can it hold. This packet answers those four questions with theorems, and attaches each to Collatz and to π. No proof of Collatz or of π normality; both remain OPEN.

## Results

| ID | Statement | Status |
|---|---|---|
| AN-01 | Ledger: Frodo's + Sam's local information + Sméagol's correlation information = total. "Garbage" (max entropy, zero mutual information) and "the Ring" (zero entropy) are opposite failures: normality needs the first at every fixed depth, Collatz ends in the second | CLASSICAL identity; distinction PROVED LOCAL |
| AN-02 (i–ii) | Two Weyl observers contain a canonical **classical** observer 𝒞 = alg(Z⊗Z⁻¹, X⊗X) ≅ functions on ℤ_d² (relative clock, total shift); its path-adapted conjugate 𝒞_α; any syndrome is correctable by Frodo alone or Sam alone, dephasing by neither | CLASSICAL (EPR/Bell, transpose lemma) in the SUCC chart |
| AN-02 (iii) | Sméagol (matched) and Gollum (mirror) are two classical observers of one pair: mutually unbiased iff d is odd; at every binary aperture exactly **two bits survive the mirror**; at ternary apertures none | PROVED LOCAL |
| AN-02 (iv) | The Ring of an observer is the kernel of its linear form; SO-05's alias lattice (2A,2B)ℤ is the kernel of the slope-3^m/2^K observer | PROVED LOCAL (elementary) |
| AN-03 | For any binary-tree automorphism pair (x, α(x)) — in particular integer and Collatz journal — bit cross-covariance is diagonal and V_± = Σ_j 4^j(1 ± ε_j)/2: each level's quantum of CN-02's budget splits by the portrait bias ε_j; x ≡ Q(x) mod 4 | PROVED LOCAL |
| AN-04 | Exact Collatz spectrum A_j = 2^jε_j, j ≤ 23; Corr(N_S,N_F) = 6.42·10⁻⁴ at n = 24; ternary recursion A_{j+1}(c;3^i) = A_j(c/2;3^i) + Σ_t(−1)^t A_j((3c+1)/2 − 2^j t; 3^(i+1)); A_{j+1} = 2(A_j − A_j(e_j;3)) | PROVED LOCAL (exact) |
| AN-C1 | ε_j → 0 and the Walsh spectrum of the portrait flattens | CONJECTURED (observed at the 2^(-j/2) noise floor) |
| AN-05 | Handoff: for j < length(x) each journal bit spends one seed digit (Frodo leads); afterwards the journal is the portrait on the zero ray (Sméagol leads); negative integers read the one ray, complemented | PROVED LOCAL (reformulation) |
| AN-06 | Synchronization horizon LCE(i,j) ≤ ρ·j: ρ ≤ 0.585 for 3x+1 (inherited), ρ ≤ μ(α) − 1 for digit tapes (π: 6.1033), ρ = ∞ for Liouville; non-trivial complexity consequence iff ρ < 1 — true for Collatz, false for π even conjecturally | PROVED LOCAL from imported μ(π) |
| AN-07 | Normality ⇔ fair digit + vanishing past/future dependence at every dyadic depth | PROVED LOCAL (equivalent in substance to SO-07/DFU-01) |
| — | Collatz; π normality; a bound on ε_j; native calibration of any of this | OPEN |

## Insights (not theorems; each points at one)

1. **The third observer is not a third thing.** It is the largest classical observer hiding inside two non-classical ones (AN-02 i). "Emerges in a basis that respects the path" = conjugation by the path map; for Collatz that map is a tree automorphism (AN-03).
2. **Gollum is a basis, not a loss.** The Collatz pair carries n bits of mutual information at every aperture, yet the linear relative clock sees correlation 6·10⁻⁴ at 24 bits (AN-04). Nothing decohered; the observer used the wrong slope.
3. **A Ring is a kernel.** Every linear third observer has one; anchors at other primes are observers with other kernels (AN-02 iv, SO-05). The fellowship is safe when the kernels meet only at the source.
4. **Binary and ternary apertures behave differently under the mirror.** Two bits always survive at d = 2ⁿ, none at d = 3^k (AN-02 iii). Separately, the Collatz pair locks its two lowest bits (AN-03). These are two different "two bits"; no relation between them is claimed.
5. **The coherence of the binary pair is computed on the ternary side** (AN-04 recursion): the observer pays one ternary digit of resolution per binary level, the mirror image of the forward 2→3 trade.
6. **Sign is a boundary ray** (AN-05): positive integers read the path's portrait along zero rays, negative integers along one rays. This names the positive/negative asymmetry that #884 OM-B2 found missing from every instrument; it does not yet exploit it.
7. **Ring episodes are rationed by an inequality between two places of the same number** (AN-06): height against 2-adic agreement for Collatz, Diophantine quality against digit agreement for π. Collatz's ration is strictly better than π's.
8. **Normality wants Gollum.** At fixed depth the record must tell the third observer nothing (AN-07); the enemy of normality is the Ring, the enemy of a Collatz *proof* is a second Ring or a journey with none.

## Next verdict-changing step

Prove decay of the coherence spectrum (AN-C1) from the ternary recursion: the i = 0 corollary reduces ε_{j+1}/ε_j → 2/3 to equidistribution of the signed class sums A_j(·; 3), and the full recursion is a transfer operator on ℤ₃-residues whose contraction on mean-zero data would be a **binary-place mixing theorem for the Collatz conjugacy** — the counterpart at the prime 2 of the 3-adic mixing used by Tao. The precise form of the conjecture is boundedness of A_j(·;3^i) at the scale 2^(j/2); OBSERVED for j ≤ 21 at i ≤ 1 (A_j/2^(j/2) ∈ [0.44, 2.13], centered class sums below 0.65). Cheapest next step: a chunked direct enumeration to j ≈ 30 (about j·2^j operations; the recursion does not shorten it) recording the class-resolved sums at resolutions 3, 9, 27 — growth of the normalized sums refutes the conjecture, persistence of the positive mean of A_j/2^(j/2) would be a second-order structure worth a proof.

## Files

[CORE.md](CORE.md) (AN-01–02) · [COLLATZ.md](COLLATZ.md) (AN-03–05) · [HORIZON.md](HORIZON.md) (AN-06–07) · [VALIDATION.md](VALIDATION.md) · `anuli_core.py`, `probe.py`, `receipt.json` · `tests/test_principia_anuli.py`.

    python research/2026-12-11/principia_anuli/probe.py
    python -m unittest tests.test_principia_anuli

No physical calibration, gravity, ER=EPR or literary claim; the Tolkien names are the author's labels for three mathematical roles.
