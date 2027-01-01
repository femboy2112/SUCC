# Seven as a shared causal seam, not a magical prime
## PRINCIPIA QUARTICAE CAUSALIS · complement to KQC-01–04

Leah's provenance: “we have a way to describe collatz with primes <7, and primes >7, and now 7. That feels very SUCCxFUUC~CUCC shaped, with 7 being CUCC”. The strongest faithful scope is a *common history seam* and a native sign law. Neither claims that the published SUCC/FUCC operators equal particular prime blocks, nor that the prime 7 alone contains the joint information. See [manuscript](README.md) and native [AO-1](../../../docs/ascensio/OBSERVERS.md).

## KQC-05 · Marked CRT fiber product (PROVED LOCAL)

Choose finite paid seed precision
$$
L=2^a3^b5^c,\quad S=7^d,\quad H=\prod_{p>7}p^{e_p},
\qquad d\ge1.
$$
Use L and H for disjoint private sectors and S for the shared geometric seam. A left view has coordinates modulo LS and a right view modulo SH, both including S. Without histories there is a canonical ring pullback
$$
\mathbb Z/(LSH)\ \simeq\
\mathbb Z/(LS)\times_{\mathbb Z/S}\mathbb Z/(SH).
$$
The Chinese remainder theorem proves existence and uniqueness of a residue given two agreeing shared residues, also as a unique universal lift of any cone into the two rings. This isn't statistical independence.

For fixed shortcut horizon t≤a, the marked report has source context, the same public parity word w of length t, and state coordinates (x_i) for 0≤i≤t. The private low modulus at i is L/2^i; the shared S and private high H stay fixed. The left may compute the next parity, since 2 divides L/2^i when i<t; the right must be *given* the same public word. At time i, the private transitions are ((1+2b_i)x_i+b_i)/2 with literal integer division in the low sector and unit division in the other two. If representatives differ by L/2^i, applying the same legal branch gives a difference divisible by L/2^{i+1}; all odd-sector maps are well-defined via the modular inverse of 2.

**Theorem (finite marked pullback).** The joint image of all positive integer seeds on this bank is exactly the fiber product of the left and right history images over the common context, full word, and S-tape. To see sufficiency, take any such compatible reports. CRT reconstructs their initial class modulo LSH. Choose its least positive representative. Inductively the low tape enforces the legal parity at every step, so one actual integer witness realizes all required local transitions. The shared and high tapes are determined by the same word. Necessity is direct projection of a single history. Equality of joint reports is equivalent to equality of paid initial congruence classes. The universal comparison is that of AO-1 realized image into the fiber product, here proven onto because the complete source of all positive seeds and the paid divisibility bank supply the missing witness. Fixing a seed, a bounded interval, hidden branch, additional real constraint or paid source history changes the source and can destroy surjectivity.

The finite implementation uses the native CUCC Context and CouplingSheet, and explicitly validates each tape including the parity selector, residue range and transported seam. A reconstructed witness is a possible positive representative, not an attestation that it is the actual seed requested; e.g. x and x+LSH have identical finite readouts. In the full cofinal limit \(\widehat{\mathbb Z}\cong(\prod_{p<7}\mathbb Z_p)\times\mathbb Z_7\times(\prod_{p>7}\mathbb Z_p)\), the same ring pullback statement holds. A compatible virtual point need not be a positive integer (−1 in every coordinate is a simple control). The topology identifies compatible refinements, not the source's global closure.

**Interpretation.** SUCC-like below-seven history / FUCC-like above-seven history / CUCC-like common seven-and-word seam. This is an operational realization of the user's structural analogy, not a claim of equivalence of the existing program's full operators. At a single 7-precision level the seam loses much more than it shares.

## KQC-06 · The actual 5 × 11 → 7 sign law (PROVED LOCAL)

For any marked native affine arrow with signed ranks m,k, let u=3^k/2^m. At p=5,7,11 the slope is a unit, with quadratic character χ_p(u). From the elementary squares in these fields,
$$
\begin{array}{c|cc|c}
p&\chi_p(2)&\chi_p(3)&\chi_p(u)\\\hline
5&-1&-1&(-1)^{k-m}\\
7&+1&-1&(-1)^k\\
11&-1&+1&(-1)^m
\end{array}
$$
Consequently
$$
\boxed{\chi_7(u)=\chi_5(u)\chi_{11}(u).}
$$
This is exactly a native two-bit coupling of the two good-prime sides, with the third report constrained. It is not obtained by fitting a statistical model. All four allowed triples occur, since m,k can independently take their actual parities; even restricting to legal positive shortcut words, m≥k≥0 can realize all parity pairs and every finite binary word has its residue class of positive seeds. Every pairwise sign projection is the full 2×2 product while the triple has four, not eight, outcomes. This is the AO-1 parity countermodel realized by the *actual slope rank* instead of a toy XOR table. No independent choice of three simultaneous signs is licensed. The place 5 lies below 7 but is already a good prime; 11 is the first prime above 7. At any p>3, if χ_p(2)=(-1)^a and χ_p(3)=(-1)^b then χ_p(u)=χ_5(u)^a χ_7(u)^{a+b}; in particular further primes with the same pair of signs as 11 reproduce this seam law.

**Full affine image at 5·7·11.** At 5 choose primitive base 2; at 7 choose 3; at 11 choose 2. The exact slope exponent triple is
$$
(e_5,e_7,e_{11})=(3k-m\bmod4,\ k-2m\bmod6,\ 8k-m\bmod10).
$$
Here 3=2³ mod5, 2=3² mod7, 3=2⁸ mod11. Relation e_7≡e_5+e_11 mod2 is necessary. It is sufficient: solve the mod-4 part by choosing k of prescribed parity e_7 and m=3k−e_5 mod4, which has prescribed parity e_11. Separately solve the mod-3 equation k−2m=e_7 and the mod-5 equation 8k−m=e_11; CRT on m,k combines these. Hence the slope subgroup has 4·6·10/2=120 elements. The two formal branch generators x/2,(3x+1)/2 have compositions whose constant terms differ by −1/4, so their commutator is translation by −1/4 (a unit modulo 385) and gives every translation. Their multipliers generate ⟨2,3⟩. The affine image therefore is the semidirect product of all 385 translations by the 120 common slopes, of order **46,200**, half the independent product 92,400. This is the common-word group, not a claim that all group words are simultaneously legal on a selected source. Exact finite enumeration independently checks this order and the sign relation.

**What seven really detects.** At 7 alone, formal shortcut branches generate AGL₁(F₇), order 42: multipliers generate F₇^×, translations are generated by the commutator. This group fixes projective ∞ and is solvable (translation group C7, abelian quotient C6). Its intersection with PSL₂(F₇) is the order-21 Borel subgroup because the multiplier must be a square. The parity of k gives this determinant square-class test. The Klein quartic's 168-element simple automorphism group is not the native branch group; indeed it does not contain a subgroup of order 42 (index four would force a homomorphism into S4, impossible for simple PSL₂(7)). No homomorphism preserving this affine projective action identifies them. This repairs the proposed realization using modular correspondences instead of surface automorphisms.

**Carry obstruction.** Two words (0,1) and (1,0) share slope and every prime quadratic sign, but have carries 2 and 1 respectively. Also the actual word (1,1,0,0) on source 3 produces 3→5→8→4→2. Its slope is 9/16≡1 mod7, yet translation is 5/16≡6 mod7. Hence the seam sees a nontrivial translation even when the quadratic and multiplicative clocks close. Rank/phase closure is not endpoint closure.

## KQC-07 · Seven-adic resonance and full signed carry (PROVED LOCAL)

3 is a primitive root mod 7 (order 6) and \(v_7(3^6-1)=1\), so by binomial lifting its order modulo 7^d is 6·7^{d−1} for each d≥1. Let u_d be the unique exponent modulo this order with 3^{u_d}≡2 mod7^d. It is 2 at d=1, and lifts uniquely by one base-seven digit: test u_d+j·6·7^{d−1}, j=0,...,6, at depth d+1. The first five exponents are 2,26,194,1076,9308. They form a compatible clock in Z/6 × Z7 (CRT), not a simple equality of ordinary real exponents.

For any m,k≥0, with the zero difference interpreted as infinitely divisible,
$$
7^d\mid(2^m-3^k)\quad\Longleftrightarrow\quad
k-u_d m\equiv0\pmod{6\cdot7^{d-1}}.
$$
An actual cycle satisfies x(2^m−3^k)=C_w. Positive nonzero integer x therefore needs v₇(C_w)≥v₇(2^m−3^k) when the denominator is nonzero. Full signed equation and all other places remain necessary; the slope condition by itself does not imply a cycle or first hit. At m=4,k=2, C_(1100)=5 so despite the slope resonance the carry violates the mod-seven fixed-point equation.

At fixed m and k, the ordered bit positions 0≤j_0<...<j_{k−1}<m yield
$$
3^k-2^k\le C_w\le2^{m-k}(3^k-2^k).
$$
Indeed r≤j_r≤m−k+r, and every term 2^{j_r}3^{k−1−r} is positive; endpoint words attain the extrema. k=0 gives zero. If an odd conductor M exceeds the interval width, one canonical residue determines at most one integer carry in that interval, by signed/Euclidean unwrapping, without assuming the carry is zero. Recover the first position by v₂(C), subtract 2^{j_0}3^{k−1}, and repeat; remaining terms have strictly higher 2-valuation, so each position is unique. Reject nonincreasing/out-of-range positions, missing terms, leftover residual or failure of exact replay. Hence exact rank plus a sufficiently large admitted odd bank reconstructs every bit. This is the shortened parity version of AX1; recovering a word from an algebraic carry still does not authenticate that it occurred at the selected source. The implementation uses full integer arithmetic and rejects insufficient precision instead of choosing a plausible branch. The interval criterion is sufficient, not always sharp for the discrete set of carries.

## KQC-08 · Authentic Gamma/Talisman ports and failure modes (PROVED LOCAL, DECLARED DOMAIN)

**Gamma naturality.** Use the authentic AO-2 chronological Gamma operator
$$
G_s(16,L_-)=\sum_{j=0}^N\binom{s+j-1}{j}16^jL_-^j.
$$
On a supplied integral marked lane of fixed finite length, integer s gives integral coefficients even at negative orders. The zero-padded shift is nilpotent and G_{−s} is its finite inverse, so G_s commutes with every residue reduction and the CRT pullback under constant input precision. This permits independent transport of marked integer carry lanes with exact recombination on the paid bank. It does not infer that the BBP difference force is a Collatz force. A growing nonuniform row-depth schedule must satisfy AO-4's minimum precision test; future q=1/16 cannot be naively reduced at a binary port. Retain cleared denominator plus source, epoch, complete word and direction; unit inversion and integer-lane coefficients are different hypotheses. No Gaussian smoothing assumption or positivity coercivity is introduced.

**Talisman.** AO-3 native scaled conductor D_t is the lcm of denominators of 15r_j under the authentic zero-origin BBP source. AO-5 gives first birth times by prime depth; for 5,7,11, they are respectively 4,2,3. 13 also appears at time 2, so 7 is not uniquely first in native historical admission. At epoch t with odd modulus d|D_t, the paired exact Talisman turns at the authentic offset R_t and R_t+C differ by C/d mod1, since the dyadic compensation for an odd modulus is zero; multiplying by d gives C mod d. This pays the residue read **of a supplied integer payload**, not its construction or selected-source availability. The program uses the original `talisman_history`, `first_birth`, `talisman_turn`, and `gamma`; rejects requests before admission; includes signed payload controls. At t=4, moduli 5,7,11 are all admitted. M=385 exceeds the interval width 133 for m=6,k=3, hence these three native paired turns suffice to recover the entire supplied parity carry and word by KQC-07. M=385 is insufficient for our interval certificate at m=8,k=3 (width 589). No arbitrary Kähler or Laplacian energy is declared an authenticated Talisman observation.

## KQC-09 · Frontier (OPEN / REFUTED in stronger readings)

The number 7 is geometrically distinguished by the (2,3,m) hyperbolic threshold. Its arithmetic common-sign role is an exact native relation on a declared prime bank. It is not uniquely forced by the affine Collatz source or all prime-resolved observations; larger banks need their own joint character and carry constraints. In particular, 5 (below 7) is a good place too and 7's affine quotient is solvable. Geometric, algebraic and topological closures have different types.

A promising attack is to combine this lawful modular correspondence category with a genuinely source-relative Lyapunov/occupation estimate respecting the full real height, signed floor/ceiling compensation, and actual Talisman admission. First test a finite bound on two successive coefficient crossings at a fixed selected source, with the exact KQC-06 translation defect retained. The stronger hypothesis “all virtual compatible paths, negative curvature, or fixed 7 phase imply root contact” is not supported; fixed phase alone explicitly fails on 3→2, and the virtual completion already contains the nonpositive integer −1. No general termination/cycle exclusion, RH, π normality, physical interpretation, or equality of the triangle-group and modular-tower completions is claimed.

**Status:** finite CRT pullback and sign law proved in their finite declared domains; classical background with named inputs; supplied-payload port transport proved on constant-depth integer lanes. The missing discriminating probe is a native coercive estimate on one positive integer through its legal history, not another independent bank or an infinite existence argument.
