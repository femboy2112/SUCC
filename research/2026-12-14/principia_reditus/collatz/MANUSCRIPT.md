# Minimal-source winding, pressure self-certification and the alias tail (XC-01 to XC-14)

Track: Collatz, minimal-source winding/pressure, continuing ROTATIONIS RO-19 to RO-24
(`research/2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md` in the integration
worktree, read-only). Date 2026-12-14. Theorem prefix XC-. Universal Collatz stays **OPEN**.

Status labels: PROVED (complete proof below), PROVED-FINITE (exact finite computation),
CONDITIONAL (proved under a named hypothesis), NUMERICAL (floating point, no certified bound),
CONJECTURE, OPEN, REFUTED (counterexample receipt), BOUNDARY (demonstrated limit of a method),
WITHDRAWN (claim retracted after audit; kept visible with the reason).
An equivalence or criterion is labelled as such and is not counted as progress.

Revision after audit (2026-12-14): two independent audits were answered in Section 10. Changes:
XC-12 split (old (B)-(D) became the control facts XC-13; one false universal WITHDRAWN); Dr-necessity
for divergence exclusion relabelled CONJECTURAL; FSM_4 re-cited as the analogue of Tao's Prop. 1.17;
new theorem XC-14 (the Prop. 1.14 analogue is false; nu_infinity singular) and conjecture XC-C2;
XC-11 restated precisely; receipt pin defect fixed. XC-01 to XC-10 unchanged.

Every number quoted below was produced by `run_all.sh` (Section 8) and is stored in
`xc_probe_out.json`, `xc_independent_out.json` and `RECEIPT.json` in this directory.

---

## 0. Setting, notation, sources

* x odd positive; Syracuse map A(y) = (3y+1)/2^{v2(3y+1)}; y_i = A^i(x); gaps a_i = v2(3y_{i-1}+1);
  K_0 = 0, K_j = a_1+...+a_j. The same formula defines the *signed* map on all odd integers and on
  odd 2-adic integers; the q x + 1 analogue uses q in place of 3.
* Gap word w = (a_1,...,a_j), K = K(w), C_w = sum_{i<j} 3^{j-1-i} 2^{K_i}; affine identity
  2^K A^j(x) = 3^j x + C_w on the cylinder of w (RO-19).
* Cylinder fact (classical: Terras 1976, Everett 1977; re-derived in RO-19): the odd 2-adic
  integers with first j gaps w form one residue class mod M_w = 2^{K+1}; its least positive element
  r_w = (2^K - C_w) 3^{-j} mod 2^{K+1} is the *minimal source*; y_w := A^j(r_w).
  A seed x is *minimal at depth j* if x = r_{w_j(x)}; tau(x) = least such j >= 1.
* Original source weights (RO-20): omega(x) = sum_{l>=0} w_{2^l x}, w_n = 8/(pi^2 (2n-1)^2),
  c = 8/(3 pi^2), and c/x^2 <= omega(x) <= (c/x^2)(1 - 1/(2x))^{-2}.
* Alias mass A_j = sum_w sum_{l>=1} omega(r_w + M_w l). Radix-four law pi_j(w) = 3^j 4^{-K}
  (a probability: gaps iid with P(a) = 3*4^{-a}); u_w = r_w / M_w; g(u) = zeta(2,1+u) =
  sum_{n>=1}(n+u)^{-2}; note integral_0^1 g = 1.
* z_w = C_w 2^{-K} mod 3^j; nu_j = law of z_w under pi_j. Equivalently nu_j is the law of
  Z mod 3^j, Z = sum_{i>=1} 3^{i-1} 2^{-(b_1+...+b_i)} in Z_3, b_i iid P(b=a) = 3*4^{-a}
  (reverse the word). nuhat_j(xi) = sum_z nu_j(z) e(xi z/3^j), e(t) = exp(2 pi i t).
  y~(z) = the odd representative of z in (0, 2*3^j); V = y~(z)/(2*3^j); V' = max(V - 2^{-j-1}, 0).
* Gate B_j(M), U_j(M), V_j(M), W_bad as in RO-24 (W_bad = omega-mass of seeds not reaching 1).
* Winding W_j(x) = 3^j/2^{K_j(x)}, Omega_s(x) = sum_{j>=1} W_j(x)^s, H_j(x) = prod_{i<j}(1+1/(3y_i)),
  so W_j = y_j/(x H_j). Pressure P_{j,s}(y) = 3^{sj} sum_{w: z_w = y mod 3^j} 2^{-sK}, F(s) =
  3^{s-1}/(2^s-1), F_q(s) = q^{s-1}/(2^s-1) (RO-21).

Packets read (no edits): ROTATIONIS README/WINDING_PRESSURE/CHEBYSHEV_FM (RO-01..24),
NEGATIVORUM README/PERIODIC_PARTITION (NV-01..10), MODULATIONIS and RADICIS READMEs,
GANDALF README/NEGATIVE_ACTIVATION/TOTAL_CUCC_CENTER (GA-50..61), QUADRATURAE
RADIX_FOUR_KERNEL/LIVE_FRONTIER_INDEX.

---

## 1. Minimal sector and the lamp (task a)

### XC-01 Minimal-sector identity — PROVED

For odd x >= 1 and j >= 1 with w = w_j(x), K = K_j(x), the following are equivalent:
(i) x = r_w; (ii) x < 2^{K+1}; (iii) A^j(x) < 2*3^j. Moreover
(iv) A^j(x) = y_w + 2*3^j (x - r_w)/2^{K+1} and xi_w := C_w/2^K < y_w < 2*3^j;
(v) if A^j(x) < 2*3^j then A^{j+1}(x) <= 3^{j+1} - 1, so minimality is monotone in j;
(vi) tau(x) <= max(1, bitlength(x) - 1);
(vii) A_j = sum over odd x with tau(x) > j of omega(x) = sum over odd x with A^j(x) > 2*3^j of omega(x).

*Proof.* (i)<=>(ii): x = r_w + 2^{K+1} l with l >= 0 and 0 < r_w < 2^{K+1}. (iv): the gap of an odd
2-adic integer depends only on its residues, so every member x' (positive or negative) of the class
has word w under the signed map and 2^K A^j(x') = 3^j x' + C_w; shifting x' by 2^{K+1} m shifts
A^j(x') by 2*3^j m. The signed map sends negative odd integers to negative odd integers
(3y+1 < 0 for y <= -1), so y_w - 2*3^j = A^j(r_w - 2^{K+1}) < 0; and y_w = (3^j r_w + C_w)/2^K > xi_w > 0.
(iii) follows: l = 0 gives A^j(x) = y_w < 2*3^j, l >= 1 gives A^j(x) >= y_w + 2*3^j.
(v): A^j(x) is odd and < 2*3^j, so A^{j+1}(x) <= (3(2*3^j - 1) + 1)/2 = 3^{j+1} - 1.
(vi): K_j >= j, so for j >= b - 1 (b = bitlength) 2^{K_j+1} >= 2^b > x; x = 1 is minimal at j = 1.
(vii): by (i)-(iii) and (v). QED

Receipts: Python stage A, all 1,179,649 pairs (odd x < 2^17, j <= bitlength+2): 0 violations of
(i)-(vi) and of the closed formula for r_w; 27,131 words (j <= 6, K <= j+12) forward-iterated
together with their negative partner r_w - 2^{K+1}: 0 violations. Node seed side (independent
code): 335,544,320 pairs (odd x < 2^24, j <= 40): 0 violations.

### XC-02 Exact alias split of the RO-24 sieve — PROVED

For M in {3, 5, 7} and every j >= 1, every nonminimal seed passes B_j(M); hence
U_j(M) = V_j(M) + A_j **exactly**. For M = 9 the identity fails already at j = 1.

*Proof.* Nonminimal at depth j implies nonminimal at depth 1 (XC-01(v)); at depth 1 the seeds
1, 3, 5 are minimal (K_1 = 2, 1, 4) and 7 is not, so every nonminimal seed is >= 7 >= M.
Gate i (1 <= i <= j) reads M^{i+1} 2^{K_i} <= (3M+1)^i x. Since 2^{K_i} <= 2^{K_j} <= x/2 it suffices
that M^{i+1}/2 <= (3M+1)^i. For M <= 6 this holds for all i >= 1 (i = 1 is M^2 <= 6M+2; larger i
are easier because M < 3M+1). For M = 7 it holds for i >= 2 (343/2 <= 484). For i = 1 a failure
needs 49*2^{a_1} > 22x >= 22*2^{K_j+1}, forcing K_j = a_1, i.e. j = 1, and x = r_(a) + 2^{a+1} l with
l >= 1 and x < (49/22) 2^a, i.e. r_(a) < (5/22) 2^a. But r_(a) = (2^a - 1)/3 for even a (needs
7*2^a < 22, impossible for a >= 2) and r_(a) = (5*2^a - 1)/3 for odd a. Then U_j - V_j is the
omega-mass of the nonminimal seeds in B_j(M), i.e. all of A_j. For M = 9: x = 7 is nonminimal at
j = 1 and fails x >= M; x = 9 (a_1 = 2, 9 >= 8) fails 9^2*2^2 = 324 > 28*9 = 252. QED

Receipts: Python (odd x < 2^17): nonminimal gate failures M=3,5,7: 0; M=9: 8; M=11: 8; first
witnesses (x, j) = (7,1), (9,1), (37,1). Node (x < 2^24): M=3,5,7: 0; M=9: 12; per-seed sums give
U_j(3) - V_j(3) - A_j = O(1e-19) (float rounding) for all j <= 40.

Corollary (from RO-24 and A_j -> 0): lim V_j(M) = lim U_j(M) = W_bad for every admissible M.

### XC-03 The alias-free lamp is the conjecture — PROVED; BOUNDARY

V_j(3) -> 0 <=> W_bad = 0 <=> every positive integer reaches 1. A hypothetical bad seed x of
bitlength b lies in B_j(3) and is minimal for every j >= max(1, b-1), so V_j(3) >= omega(x) > c 4^{-b}
for all such j; conversely a certified V_j(3) <= c 4^{-b} at one such j excludes bad seeds of
bitlength <= b.

*Proof.* omega > 0 on every odd seed, so W_bad = 0 iff there is no bad seed; even seeds halve to odd
ones. A seed with some state < 3 has reached 1, so a bad seed keeps every state >= 3 and passes all
gates; XC-01(vi) gives minimality; XC-02 corollary gives the limit. QED

Boundary content. U_j(3) = V_j(3) + A_j separates RO-24's monotone sieve into the Collatz-relevant
part V_j(3) and an alias floor A_j = Theta(3^{-j}) (XC-05) that carries no information about the
conjecture. V_j(3) is not a weaker or more tractable target: its vanishing is the conjecture, and its
value is a weighted count of gated minimal survivors, i.e. the same information as direct
verification. NUMERICAL illustration (Node, odd x < 2^24, seed tail <= 8.05e-9): V_10(3) = 2.5323e-3,
V_20(3) = 2.0017e-3, V_30(3) = 1.9147e-3, V_40(3) = 1.8427e-3. The lamp is dominated by long good
transients, not by bad seeds: exactly (Python stage D), 27 reaches 1 at odd step 41 but keeps the
gate B_j(3) open until i = 58 (further rows for 31, 41, 47, 703 in the receipt).

---

## 2. Pressure self-certification (task b)

### XC-04 Fixed-source pressure exclusion = exclusion of divergence of that seed — PROVED (criterion, not progress)

Let x be a positive odd integer.
(i) For every s > 0: Omega_s(x) < infinity <=> the orbit of x is eventually periodic.
(ii) For every s > 1: sum_j P_{j,s}(A^j(x)) < infinity <=> the orbit of x is eventually periodic.
(iii) If P_{j,s}(y_j) < (y_j/(x e^{1/3} (2j-1)^{1/6}))^s, then y_0,...,y_{j-1} contain a repetition.
If x is eventually periodic and 1 < s <= 6, this event occurs for infinitely many j.
(iv) Positivity is necessary: the negative cycles of the same map are periodic with Omega_s = infinity.
(v) Cycle-blindness: (i)-(iii) do not distinguish the trivial cycle from a nontrivial positive cycle.

Because a positive integer orbit is eventually periodic iff it is bounded, fixed-source pressure
exclusion (for any s > 1) is *exactly* the exclusion of divergence for that seed. This confirms the
orchestrator's reading, with the sharpening that the predecessor part of the pressure always
converges and only the source's own winding matters.

*Lemma 1 (predecessor form).* For odd y >= 1 the words w with z_w = y mod 3^j correspond bijectively
to the odd x' >= 1 with A^j(x') = y, via x' = (2^K y - C_w)/3^j, and 3^j 2^{-K} = y/(x' H_j(x')). Hence
P_{j,s}(y) = sum_{x': A^j(x') = y} W_j(x')^s; for s = 2, P_{j,2}(y) = 3^j nu_j(y mod 3^j).
*Proof.* Backward steps v -> (2^a v - 1)/3. If an intermediate value has exact denominator 3^k
(k >= 1), every later one has exact denominator 3^{k+1} or more, so the composite
(2^K y - C_w)/3^j is an integer iff every step is, iff z_w = y mod 3^j. Each integral step is positive
(v >= 1), odd (2^a v - 1 odd) and has gap exactly a (3x'+1 = 2^a v, v odd). The height identity
2^K y = 3^j x' H_j(x') gives the weight. QED

*Lemma 2 (RO-21).* If y_0,...,y_{j-1} are distinct positive odd integers then
H_j <= prod_{i<j}(1 + 1/(3(2i+1))) <= exp((1 + (1/2) ln(2j-1))/3) = e^{1/3}(2j-1)^{1/6}.

*Proof of the theorem.* (i, <=) A positive cycle of period p and total gap K_C satisfies
2^{K_C} = 3^p prod(1 + 1/(3y_i)) > 3^p, so after the pre-period W_{m+p} = W_m 3^p/2^{K_C} and W_j <= G
theta^j with theta < 1. (i, =>) If the orbit is not eventually periodic its states are pairwise
distinct, so by Lemma 2 W_j >= y_j/(x e^{1/3}(2j-1)^{1/6}). The weights (2j-1)^{-s/6} decrease and
y_1,...,y_N are N distinct positive odd integers, so by the rearrangement inequality
sum_{j<=N} y_j^s (2j-1)^{-s/6} >= sum_{k<=N} (2k-1)^{5s/6} -> infinity.
(ii, =>) x is one of the predecessors in Lemma 1, so P_{j,s}(y_j) >= W_j(x)^s.
(ii, <=) Let Y be the maximum of the orbit and G_s = max over orbit states z of sum_{m>=0} W_m(z)^s
(finite by (i)). By Tonelli, sum_j P_{j,s}(y_j(x)) = sum_{x'} sum_{j in J(x')} W_j(x')^s where
J(x') = {j: A^j(x') = A^j(x)} is an up-set [t, infinity). For j >= t, W_j(x') = W_t(x') W_{j-t}(y_t(x)) and
W_t(x') = y_t/(x' H_t) <= Y/x'; hence the total is <= G_s Y^s sum_{x' odd} x'^{-s} =
G_s Y^s (1 - 2^{-s}) zeta(s) < infinity for s > 1.
(iii) Without repetition, Lemma 2 makes the own term (one summand of P) at least the threshold. If the
event failed for all large j, then P_{j,s}(y_j) >= (x e^{1/3})^{-s}(2j-1)^{-s/6}, not summable for
s <= 6, contradicting (ii).
(iv) For y < 0 the factors 1 + 1/(3y) are < 1, so a negative cycle has 2^{K_C} < 3^p and W_j grows
geometrically. (v) Only eventual periodicity is used. QED

Receipts (Python stage B; P from exact integer nu with exact deficit, PROVED-FINITE for j <= 13,
float for j = 14, 15): Omega_2(1) = 9/7, Omega_2(3) = 1089/448, Omega_2(7) = 19437849/1835008,
Omega_2(9) = 191455713/29360128, Omega_2(11) = 1701009/458752 (exact), Omega_2(27) = 34075.77,
Omega_2(97) = 2698.36, Omega_2(871) = 13394.94. The certificate (iii) with s = 2 holds for seed 1 at
every j in [3, 15], seed 3 for j >= 9, seed 7 for j >= 12, seed 9 for j >= 13, seed 11 for j >= 14;
for 27, 97, 871 not yet at j <= 15 (they need 41, 43, 65 odd steps to reach 1). Each certificate was
checked to coincide with an actual repetition. Negative controls: theta = 3/2, (9/8)^{1/2} = 1.0607,
(2187/2048)^{1/7} = 1.0094 for -1, -5, -17; partial Omega_2 at j = 60: 2.4e21, 1.6e4, 1.0e3.

One-directionality (preserved counterexample). "P_{j,s}(y) below threshold for every endpoint of the
aperture x <= H" is strictly stronger than "every seed <= H has repeated by depth j": for H = 3,
j = 4, seed 3 has states 3, 5, 1, 1 (repeated), but P_{4,2}(1) >= 0.1441275 (exact nu) — the
predecessor x' = 1 alone contributes (81/256)^2 = 0.1001 — while the threshold for x = 3 is
<= 0.0298215.

---

## 3. The alias tail (task c)

### XC-05 Alias bracket — PROVED

For every j >= 1,
(c/4) E_{pi_j}[g(u_w)] <= 3^j A_j <= (c/4)(E_{pi_j}[g(u_w)] + zeta(2) eps_j),
eps_j = sum_{m>=1} (m+1) 4^{-m} (3/(2^{m+2}-1))^j <= (7/9)(3/7)^j.

*Proof.* sum_{l>=1}(r + Ml)^{-2} = M^{-2} g(r/M) and M_w^{-2} = (1/4) 3^{-j} pi_j(w). The RO-20 bounds
with x >= 2^{K+1} give a factor in [1, (1 - 2^{-K-2})^{-2}]; (1-e)^{-2} - 1 = sum_m (m+1) e^m with
e = 2^{-K-2}, g <= zeta(2), and E_{pi_j}[2^{-mK}] = (3/(2^{m+2}-1))^j <= (3/7)^j; finally
sum_{m>=1}(m+1)4^{-m} = 7/9. QED

### XC-06 No-wrap endpoint identity and enclosure — PROVED

For every word w: y_w = y~(z_w) (the odd representative of z_w in (0, 2*3^j)), and
u_w = (y_w - xi_w)/(2*3^j) with 0 < xi_w <= (3/2)^j - 1. Consequently, with V = y~(z)/(2*3^j),
E_{nu_j}[g(V)] <= E_{pi_j}[g(u_w)] <= E_{nu_j}[g(V')] <= E_{nu_j}[g(V)] + zeta(3) 2^{-j},
and P_{j,2}(y) = 3^j nu_j(y mod 3^j).

*Proof.* y_w is odd, = 3^j r_w 2^{-K} + xi_w = z_w mod 3^j, and lies in (xi_w, 2*3^j) by XC-01(iv); the
odd residue class mod 2*3^j has one element in (0, 2*3^j). Solving 2^K y_w = 3^j r_w + C_w gives the
formula for u_w. xi_w = sum_{i<j} 3^{j-1-i} 2^{K_i-K} <= sum_{m<j} 3^m 2^{-m-1} = (3/2)^j - 1 because
K - K_i >= j - i. g decreases with |g'| <= 2 zeta(3), and xi_w/(2*3^j) < 2^{-j-1}. The last identity is
Lemma 1 with s = 2. QED

### XC-07 Weyl transfer — PROVED (criterion)

E_{nu_j}[e(hV)] = (-1)^h nuhat_j(h 2^{-1} mod 3^j) for every integer h; if 3^e || h,
nuhat_j(h 2^{-1}) = nuhat_{j-e}((h/3^e) 2^{-1} mod 3^{j-e}). Hence u_w is asymptotically equidistributed
under pi_j iff nuhat_n(h 2^{-1} mod 3^n) -> 0 for every fixed h prime to 3.

*Proof.* 1/(2*3^j) = 1/2 + b/3^j with 2b = 1 - 3^j, b = 2^{-1} mod 3^j; y~ is odd and y~ = z mod 3^j.
The projective consistency Z mod 3^{j-e} gives the second identity; Weyl's criterion and XC-06
(the shift u_w - V is < 2^{-j-1}) give the equivalence. QED
Receipt: the identity is reproduced in floating point with error <= 3.6e-16 for j <= 15.

### XC-08 Conditional limit with rate — CONDITIONAL on FSM_4

Hypothesis FSM_4 (OPEN; the name is kept for continuity, but it is a Fourier-decay hypothesis, not
a fine-scale-mixing one): eta_n := max over units xi mod 3^n of |nuhat_n(xi)| -> 0. Equivalently,
since nuhat_n(xi) = nuhat_infinity(xi/3^n) for the law nu_infinity of Z in Z_3, FSM_4 says that
nu_infinity is a Rajchman measure on Z_3 (its Fourier transform tends to 0 along characters of
order -> infinity). **Corrected citation (audit 2, K1):** FSM_4 is the radix-four (gap law
P(a) = 3*4^{-a}) analogue of Tao's **Proposition 1.17** (decay of the characteristic function,
T. Tao, "Almost all orbits of the Collatz map attain almost bounded values", Forum Math. Pi 10 (2022)
e12, doi:10.1017/fmp.2022.8; stated there for Geom(2) gaps, with rate n^{-A} for every A), and
**not** of Proposition 1.14 (fine-scale mixing in the oscillation norm Osc_{m,n}). The earlier text
cited Prop. 1.14; that was wrong. Moreover the radix-four analogue of Prop. 1.14 is **false**
(XC-14 below), so Tao's route 1.17 <=> 1.14 (his Remark 1.18 and Section 6) and his entropy
heuristic (Remark 1.15, which uses entropy log 4 > log 3 of Geom(2)) do not transfer; FSM_4 receives
no heuristic support from Tao's framework and is a Rajchman-type claim about the singular measure
nu_infinity (XC-14(ii)). It is **not** verified here. Tao's argument for 1.17 controls "white" runs
through triangle combinatorics; along a white run the scale changes by 9/2^s per pair of gaps, whose
geometric mean is 9/2^4 < 1 for his gaps (pair sum mean 4) but 9/2^{8/3} = 1.42 > 1 for the radix-four
law (pair sum mean 8/3), so the transfer of his proof is not automatic and was not checked. The
unit-frequency maxima decay slowly (XC-10 and Section 3.1 data, NUMERICAL: for n <= 15 the exact
maximiser is xi = +-2^n or +-2^{n+1}; along xi = 2^k the Monte Carlo maximum sits at k/n = 1.1 to 1.26
and behaves roughly like n^{-1/2}, see XC-C2); any rate derived from XC-08 below through eta_n alone
should be expected to be correspondingly slow.

Statement. Under FSM_4, E_{pi_j}[g(u_w)] -> 1 and 3^j A_j -> 2/(3 pi^2) = 0.0675474557...
Quantitatively, for all j, H >= 1, with eta*(h) = eta_{j - v3(h)} (and 1 if v3(h) >= j):
|E_{pi_j}[g(u_w)] - 1| <= 6/(H+1) + (4/pi) sum_{h<=H} eta*(h)/h + zeta(3) 2^{-j},
|3^j A_j - 2/(3pi^2)| <= (2/(3pi^2)) (|E_{pi_j}[g] - 1| + zeta(2)(7/9)(3/7)^j).

*Proof.* XC-07 bounds |E e(hV)| by eta*(h). The Erdos-Turan inequality (Kuipers-Niederreiter,
Uniform Distribution of Sequences, 1974, Ch. 2; for a probability measure by approximating its
weights by rationals) bounds the discrepancy D of the law of V by 6/(H+1) + (4/pi) sum_h |E e(hV)|/h.
Koksma's inequality with total variation of g equal to g(0) - g(1) = 1 and integral_0^1 g = 1 gives
|E g(V) - 1| <= D; then XC-06 and XC-05. QED

### XC-09 Low-bit invariance; a 2-adic criterion — PROVED (criterion)

Lemma. Fix m >= 0, a >= 1, B >= 0 and let y be uniform on odd residues mod 2^{B+a+1}. Put
t = 3^{-(m+1)}(2^{a-1} - (3y+1)/2) mod 2^a, Y = y + 2*3^m t, y' = (3Y+1)/2^a. Then v2(3Y+1) = a and
(t, y' mod 2^{B+1}) is uniform on [0, 2^a) x {odd residues mod 2^{B+1}}.
This is exactly the append step of minimal sources at depth m: r_{wa} = r_w + 2^{K+1} t,
u_{wa} = (u_w + t)/2^a, y_{wa} = y' with y = y_w.
*Proof.* odd y = 2k+1 -> (3y+1)/2 = 3k+2 is a bijection mod 2^a, so t is uniform; by the choice of t,
(3Y+1)/2 = 2^{a-1} mod 2^a. Given t, y runs uniformly over 2^B lifts, Y over the lifts of one class
mod 2^{a+1}, 3Y+1 over the 2^B residues mod 2^{B+a+1} that are 2^a mod 2^{a+1}, and division by 2^a
maps these bijectively onto the odd residues mod 2^{B+1}. QED (exhaustive check: 180 cases
m <= 4, a <= 6, B <= 6, 0 failures.)

Corollary. If (KEY) holds — for each fixed N the law of y_w mod 2^N under pi_n tends in total
variation to the uniform law on odd residues — then u_w is asymptotically equidistributed under pi_j.
*Proof.* The last L gaps are iid and independent of the prefix w' ~ pi_{j-L}. Applying the lemma L
times, if y_{w'} mod 2^{1+S_L} is uniform (S_L = sum of the last L gaps) then the blocks t_i are
independent and uniform, and u_w = 2^{-S_L} u_{w'} + sum_i t_i 2^{-(a_i+...+a_L)} lies within 2^{-L} of a
variable uniform on the grid 2^{-S_L} Z. Hence the Kolmogorov distance to Lebesgue is at most
2^{1-L} + P(S_L > N_0) + TV_{j-L}(N_0); let j -> infinity, then N_0, L -> infinity. QED
Uniform low bits are invariant; nothing here proves they are attracting. (KEY) at N = 2 is visible in
the data: P(y_w = 3 mod 4) = 0.4748 (j=13, exact), 0.5005 (j=15, float), 0.5027 +- 0.0025 (j=80, MC).

### XC-10 Computations — PROVED-FINITE (j <= 13) / NUMERICAL (beyond)

Rigorous enclosures (exact integer nu_j with gaps <= 30 and exact deficit, interval values of g on a
4096-bin monotone grid, convexity tail bracket; endpoints rounded outward):

| j | E_{pi_j}[zeta(2,1+u_w)] | 3^j A_j |
|---|---|---|
| 1 | [0.83953453003, 1.02528565766] | [0.05670842151, 0.09802499442] |
| 2 | [0.76594313660, 0.83975223365] | [0.05173751012, 0.06783089078] |
| 3 | [0.82950124887, 0.87515740415] | [0.05603069890, 0.06366103764] |
| 4 | [0.80927367949, 0.83048837972] | [0.05466437805, 0.05800554996] |
| 5 | [0.88119471246, 0.89384026635] | [0.05952246084, 0.06118659876] |
| 6 | [0.91912090569, 0.92610977405] | [0.06208427870, 0.06290194239] |
| 7 | [0.95691705452, 0.96075625504] | [0.06463731239, 0.06504444115] |
| 8 | [0.95767529437, 0.95971404248] | [0.06468852957, 0.06488952378] |
| 9 | [0.96450116545, 0.96565050276] | [0.06514959979, 0.06525434325] |
| 10 | [0.96260044598, 0.96328525492] | [0.06502121103, 0.06507908370] |
| 11 | [0.97835612881, 0.97882658301] | [0.06608546732, 0.06612222293] |
| 12 | [0.97301718712, 0.97338385408] | [0.06572483539, 0.06575173600] |
| 13 | [0.98352410979, 0.98384332661] | [0.06643455128, 0.06645702779] |

2/(3 pi^2) in [0.067547455760, 0.067547455763]; RO-20's trivial range for 3^j A_j is
[0.0435637, 0.1111112].

Independent cross-checks (Node, NUMERICAL, all inside the intervals above): word enumeration by the
append recursion gives E_{pi_j}[g] = 0.8865314, 0.7952089, 0.8494303, 0.8186279, 0.8867461,
0.9219281, 0.9583743, 0.9583954, 0.9649076 for j = 1..9 (brackets of width <= 7.4e-6); direct
summation of omega over all odd seeds < 2^24 gives 3^j A_j = 0.0645501, 0.0552028, 0.0580907,
0.0555674, 0.0600353, 0.0623304, 0.0647473, 0.0646986 (j = 1..8, + seed tail <= 3^j * 8.05e-9).

Float nu_j (NUMERICAL; calibrated against the exact nu_j to 5.6e-17): E in [0.98366051, 0.98371974]
(j=13), [0.98512431, 0.98515400] (j=14), [0.99099955, 0.99101455] (j=15).
|nuhat_j(2^{-1})| = 0.0841, 0.0949, 0.1118, 0.0522, 0.0496, 0.0574, 0.0320, 0.0175, 0.0070 (j = 7..15);
max over units |nuhat_j| = 0.4890, 0.4305, 0.3779, 0.3431 (j = 6, 8, 10, 12) and (stage E, float
FFT) 0.3315, 0.3187, 0.3053 (j = 13, 14, 15), attained at xi = +-2^e with e = j for j <= 11 and
e = j + 1 for j = 12..15: the specific Weyl frequencies decay much faster than the worst unit
frequency.
Monte Carlo (NUMERICAL, 40,000 words per depth, seed 20261214): E[g] = 0.96345 +- 0.00136 (j=10),
0.98532 +- 0.00136 (14), 0.99907 +- 0.00138 (20), 1.00123 +- 0.00138 (30), 0.99891 +- 0.00137 (50),
1.00021 +- 0.00138 (80).

### XC-C1 — CONJECTURE (numerically supported)

lim_j 3^j A_j = 2/(3 pi^2), equivalently E_{pi_j}[zeta(2,1+u_w)] -> 1, equivalently (XC-07) the
minimal-source position u_w is asymptotically equidistributed under the radix-four law.
Proved reductions: XC-05, XC-06 (to the 3-adic law nu_j), XC-07 (to Fourier decay at fixed unit
frequencies h 2^{-1}), XC-08 (implied by FSM_4, with rate), XC-09 (implied by low-bit uniformity).
The exact limit is not proved. No alternative limit is suggested by any of the data.

### 3.1 XC-14 The radix-four analogue of Tao's fine-scale mixing is false; nu_infinity is singular — PROVED (route REFUTED)

(Added in response to audit 2, K1, which found the statement and its proof; the proof below is
written out in full and checked against exact data.)

Setting. b_1, b_2, ... iid with P(b = a) = 3*4^{-a} (a >= 1); Z_n := sum_{i<=n} 3^{i-1} 2^{-(b_1+...+b_i)}
mod 3^n, so nu_n is the law of Z_n (Section 0); Z_infinity := the same series in Z_3, with law
nu_infinity, and Z_infinity mod 3^n = Z_n. Tao's oscillation (Forum Math. Pi 10 (2022) e12, eq. (1.24)):
Osc_{m,n}(nu) := sum_{Y mod 3^n} |nu(Y) - 3^{m-n} sum_{Y' = Y mod 3^m} nu(Y')| = ||nu - nu * U_{m,n}||_1,
U_{m,n} uniform on 3^m Z/3^n Z; always 0 <= Osc <= 2. Let H := entropy of b = sum_a P(a)(a log 4 - log 3)
= (4/3) log 4 - log 3 = 0.749780... < log 3 = 1.098612..., and theta* := 1 - H/log 3 = 2 - (8/3) log_3 2
= 0.317520...

Theorem. (i) For every theta < theta*, max over 1 <= m <= theta n of (2 - Osc_{m,n}(nu_n)) -> 0 as
n -> infinity. In particular Osc_{m,n}(nu_n) -> 2 for every fixed m, so the radix-four analogue of
Tao's Prop. 1.14 (Osc_{m,n} <<_A m^{-A} uniformly in n >= m) is false.
(ii) nu_infinity is singular with respect to Haar measure on Z_3.

*Proof.* (i) Write L_n := -log P(b_1,...,b_n) = sum_{i<=n}(b_i log 4 - log 3); E L_n = nH and
Var L_n = n (log 4)^2 Var(b) with Var(b) finite (geometric law). Fix eps > 0 and let T_n be the set of
words (a_1,...,a_n) with P(word) >= e^{-n(H+eps)}. Since the probabilities of the words in T_n sum
to at most 1, |T_n| <= e^{n(H+eps)}; by Chebyshev, P(T_n) >= 1 - (log 4)^2 Var(b)/(n eps^2). Z_n mod 3^n is
a function of (b_1,...,b_n); let S_n be the image of T_n. Then |S_n| <= |T_n| and nu_n(S_n) >= P(T_n).
Put mu := nu_n * U_{m,n}. For every Y, mu(Y) = 3^{m-n} nu_n(Y + 3^m Z/3^n Z) <= 3^{m-n}, so
mu(S_n) <= |S_n| 3^{m-n} <= exp(n(H + eps) - (n - m) log 3). Since ||nu - mu||_1 >= 2(nu(S) - mu(S)) for
every set S,
  Osc_{m,n}(nu_n) >= 2 [1 - (log 4)^2 Var(b)/(n eps^2) - exp(n(H + eps - (1 - theta) log 3))]   (m <= theta n).
For theta < theta*, (1 - theta) log 3 > H; choosing eps = ((1 - theta) log 3 - H)/2 makes the bracket
-> 1 uniformly in m <= theta n, and Osc <= 2. If Tao's bound held with some A and constant C_A, then
for one fixed m with C_A m^{-A} < 1 we would have Osc_{m,n} < 1 for all n >= m, contradicting
Osc_{m,n} -> 2.
(ii) Take theta = 0 above (eps = (log 3 - H)/2): Haar(pi_n^{-1} S_n) = |S_n| 3^{-n} <= e^{-n eps}, summable.
Let E_N := union over n >= N of pi_n^{-1}(S_n) and E := intersection over N of E_N. Then
Haar(E) <= inf_N sum_{n >= N} e^{-n eps} = 0, while nu_infinity(E_N) >= nu_infinity(pi_N^{-1} S_N) =
nu_N(S_N) -> 1 by projective consistency, and E_N decreases, so nu_infinity(E) = 1. QED

What XC-14 does and does not say. It does not refute FSM_4: Tao's Remark 1.18 inequality
|nuhat_n(xi)| <= Osc_{n-1,n}(nu_n) holds for any law and is uninformative when Osc is near 2. It shows
that the route "prove the 1.14-analogue, deduce Fourier decay" is closed for the radix-four law, that
nu_infinity is singular (so FSM_4, equivalently the Rajchman property of nu_infinity, is a statement
about a singular measure, for which Fourier decay is neither automatic nor excluded), and that the
entropy heuristic of Tao's Remark 1.15 points the wrong way here. The mechanism is the same drift
inequality that appears in task (d): the radix-four mean gap 4/3 is below log_2 3 = 1.585, whereas
Tao's Geom(2) mean gap 2 is above it.

Data (exact, PROVED-FINITE: exact integer nu_n, true value within 2 * deficit; reproduced by the Node
prepend-recursion instrument to < 1e-9, and bounded below there by the typical-set quantity
2 max_k (top-k atom mass - k 3^{m-n}) used in the proof):

| n | Osc_{1,n} | Osc_{2,n} | Osc_{3,n} | Osc_{4,n} | Node typical-set lower bound, m = 1 |
|---|---|---|---|---|---|
| 6 | [1.501952166, 1.501952169] | [1.418199840, 1.418199843] | [1.267122346, 1.267122349] | [1.070334137, 1.070334140] | 1.3412 |
| 9 | [1.653534348, 1.653534351] | [1.596073533, 1.596073536] | [1.523545961, 1.523545964] | [1.414809010, 1.414809013] | 1.5616 |
| 12 | [1.754613047, 1.754613050] | [1.701080311, 1.701080314] | [1.662471504, 1.662471507] | [1.599416419, 1.599416422] | 1.6874 |
| 13 | [1.777054050, 1.777054053] | [1.738175019, 1.738175022] | [1.685159860, 1.685159863] | [1.647581636, 1.647581639] | 1.7068 |

Float (NUMERICAL): radix four n = 15: Osc_{1..4,15} = 1.8170, 1.7807, 1.7455, 1.7126, and
H(nu_n)/(n log 3) = 0.574, 0.598, 0.613, 0.625 at n = 6, 9, 12, 15 (below 1, consistent with the
limit H/log 3 = 0.6825). Control with Tao's law Geom(2) (entropy log 4 > log 3): Osc_{1..4,12} =
0.8289, 0.7072, 0.6122, 0.5360 and H(nu_n)/(n log 3) = 0.916 at n = 12.

Unit-frequency maxima (NUMERICAL; the data behind the remark in XC-08). Exact-law FFT: max over
units |nuhat_n| = 0.3315, 0.3187, 0.3053 at n = 13, 14, 15, at xi = +-2^{n+1}. Monte Carlo along
xi = 2^k (40,000 samples, noise scale 0.005, numpy seed 20261214, Horner form of Z):
max_k |nuhat_n(2^k)| = 0.2574 (n = 20, k = 22), 0.2110 (n = 30, k = 35), 0.1534 (n = 50, k = 60),
0.1112 (n = 100, k = 126); sqrt(n) times the maximum is 1.151, 1.156, 1.085, 1.112. This is consistent
with decay like n^{-1/2} along this family (a heuristic, not a theorem: for k a little below
E[b_1+...+b_n] = 4n/3 the terms of 2^k Z with b_1+...+b_i <= k are honest rationals that shrink
backwards by the factor 2^{4/3}/3 < 1 per step, so the phase is governed by the last O(1) terms near
the crossing index, whose position has spread of order sqrt(n)). Recorded as CONJECTURE XC-C2 below.

### XC-C2 — CONJECTURE (NUMERICAL support only)

eta_n = max over units |nuhat_n| tends to 0 no faster than c n^{-1/2} for some c > 0 (so the
radix-four analogue of Tao's Prop. 1.17 cannot hold with rate n^{-A} for A > 1/2). Evidence: the
Monte Carlo maxima along xi = 2^k above; the heuristic in the preceding paragraph. Not proved. If true,
the XC-08 bound, fed only with eta_n of order n^{-1/2}, gives at best |E_{pi_j}[g] - 1| = O(j^{-1/2} log j)
(take H about sqrt(j)); XC-C1 itself may converge faster, since it needs only the frequencies h 2^{-1},
which decay much faster in the data (XC-10). XC-C2 is compatible with FSM_4 (decay to 0).

---

## 4. Coercive-route test and ingredient separation (task d)

### 4.1 The attempted combination and where it breaks

Goal: for a fixed positive source x, derive sum_j W_j(x)^s < infinity (equivalently, by XC-04, that
x does not diverge) from the ingredients. The chain tried:
1. Binary source residue + stabilisation (RO-19, XC-01): for j >= tau(x), x = r_{w_j}, u_{w_j} = x/2^{K_j+1},
   and A^j(x) < 2*3^j.
2. Ternary inverse-pressure kernel (RO-21, XC-06): y_j = z_{w_j} mod 3^j, P_{j,2}(y_j) = 3^j nu_j(y_j).
3. Log FM carrier/winding (RO-13..18): W_j = y_j/(x H_j); divergence forces y_j -> infinity and
   W_j >= y_j/(x e^{1/3}(2j-1)^{1/6}).
4. Original source weights (RO-20): the omega-mass of x's depth-j cylinder is about c 4^{-K_j} =
   c W_j^2 9^{-j}; F(2) = 1 bounds the pi-mass of high-winding words.
5. Negative-anchor valuation consumption (GA, NEGATIVE_ACTIVATION): shadowing k periods of a
   negative integer anchor -h requires x + h >= A^k.
6. Quadratic injection/repayment ledger and positive survivor defect gap (GA-51..53):
   D_{m+1} - D_m = r_m^2[(5/3) b (x_m - 1) - 3(1-b)(x_m - 2)], D_m >= (2/9) x^2 on noncycle prefixes.

Break. No inequality in the chain has its two sides scaling differently along a sustained-pressure
word: steps 2 and the ledger identity in 6 are identities; steps 1, 5 and the defect gap in 6 are
monotone in the running height and are replenished by the very growth they would have to forbid
(after shadowing -1 for k steps the height is multiplied by about (3/2)^k, which buys a longer
budget for the next entry); step 4 is an average over sources and XC-11 shows it cannot see any
family of fewer than (2^s/(2^s-1))^j cylinders. Step 3 restates the target. The candidate closing
estimate would have to be false on at least one control in 4.2, and the controls show which input is
missing.

### 4.2 Ingredient separation table (computed; Python stage D, Node blind searches)

Columns: I1 binary source residue (window realizable by a positive integer), I2 ternary gate
identity and I7 positive source weight of every cylinder hold for **every** row; I5, the quadratic
work identity of the 3x+1 T-map, was verified exactly on every 3x+1 row (-1, -5, -17, 19/5, 27,
1023); none of these four separates anything. I4 negative-shadow consumption, I6 defect gap
D_m >= (2/9)x^2, S sign, Z integrality ((2^K - q^j) | C_w), Dr drift (log q < 2 log 2), St
stabilisation (r_{w_j} eventually constant = x). theta = (q^j/2^K)^{1/j} over one period.

| control | q | what it exhibits | theta | I4 | I6 | S | Z | Dr | St |
|---|---|---|---|---|---|---|---|---|---|
| trivial cycle {1} | 3 | genuine | 0.75 | ok | (cycle) | + | yes | yes | yes |
| {-1} | 3 | sustained pressure, integral, periodic | 1.5 | violated (matches forever) | fails at m = 5 | - | yes | yes | no (r_{w_j} grows) |
| {-5,-7} | 3 | same | 1.0607 | violated | fails at m = 23 | - | yes | yes | no |
| {-17,...,-91} | 3 | same | 1.0094 | violated | fails at m = 125 | - | yes | yes | no |
| 19/5, 31/5, 49/5 (word 113) | 3 | positive periodic, non-integral | 0.9449 | n/a | holds | + | no (5 does not divide 19) | yes | no |
| census of periodic words, j <= 10 | 3 | 1,052,967 positive anchors | < 1 | n/a | j <= 6 sweep (10,815 anchors): fails within one period on 10,609; holds on all 125 non-integral anchors with every state >= 3 (XC-13) | + | only the 10 words (2)^j | yes | only (2)^j |
| 2^k - 1, k = 2..64 | 3 | genuine window of maximal pressure | (3/2) for tau = k-1 steps | tight: x + 1 = 2^k | holds | + | yes | yes | yes |
| 5x+1 cycle {1,3} | 5 | positive integral nontrivial-type cycle | 0.8839 | n/a | n/a | + | yes | **no** | yes |
| 5x+1 cycle {13,33,83} | 5 | same | 0.9921 | n/a | n/a | + | yes | **no** | yes |
| 5x+1 cycle {17,43,27} | 5 | same | 0.9921 | n/a | n/a | + | yes | **no** | yes |
| 5x+1 orbit of 7 | 5 | growth over 20,000 odd steps (6186 bits, no repetition, mean gap 2.0128 < log2 5) — finite evidence only | > 1 empirically | n/a | n/a | + | yes | **no** | unknown |

Census (both instruments agree): 1,058,925 periodic words with j <= 10, K <= ceil(j log2 3)+6;
positive integral anchors: exactly the ten words (2)^j (x = 1); negative integral anchors: exactly
{-1, -5, -7, -17, -25, -37, -41, -55, -61, -91}. Blind cycle searches (Node) over odd seeds in
[-200001, -1] (3x+1) and [1, 20001] (5x+1) found exactly the cycles in the table.
F_q (both roots of F_q = 1): q=3: (1, 2), min 0.9465045768 at 1.438032659; q=5: (0.650918639898, 1),
min 0.977859559; q=7: (0.373501034431, 1), min 0.8889204884; d log F_q/ds at 1 = log q - 2 log 2
= -0.2877, +0.2231, +0.5596.

### XC-11 Aperture vacuity of averaged pressure — PROVED; BOUNDARY (elementary Markov-type remark)

Statement (restated in the precise form requested by both audits). Let s > 1, j >= 1 and N_s(j) :=
(2^s/(2^s-1))^j. Under the uniform 2-adic law, E[W_j^{s-1}] = sum over depth-j words w of
2^{-K(w)} W_w^{s-1} = F(s)^j. For every set S of depth-j words with |S| < N_s(j),
sum_{w in S} 2^{-K(w)} W_w^{s-1} < F(s)^j.
*Proof.* One cylinder contributes 2^{-K} W^{s-1} = W^s 3^{-j} <= (3^{s-1}/2^s)^j = F(s)^j / N_s(j), since
W = 3^j/2^K <= (3/2)^j. QED
Reading. The bound on a single cylinder is attained only by w = 1^j (the only word with K = j), so the
"all cylinders of S have maximal winding" picture is a boundary of the inequality, not a realizable
configuration of the cylinder system (audit 2). What the statement does show is that the value of
the moment alone (and any Markov or Chernoff bound read off from it) is compatible with any set of
fewer than N_s(j) cylinders carrying the per-cylinder maximum; for s = 2, N_2(j) = (4/3)^j is 315 at
j = 20 and 3.1e7 at j = 60; at the RO-21 minimiser s = 1.4382, 9995 and 1.0e12. A fixed source aperture
x <= H occupies at most (H+1)/2 depth-j cylinders, so it is invisible to the moment identity once
(H+1)/2 < N_s(j), i.e. j > log((H+1)/2)/log(2^s/(2^s-1)).

### XC-12 Closedness and aperture equivalence — PROVED; BOUNDARY

(The audited version of XC-12 bundled two theorems with meta-claims; it is split here. The theorem
keeps parts (A) and (E); the former parts (B)-(D) are restated as verified control facts in XC-13,
and the old universal sentence of part (C) is WITHDRAWN, see below.)

(A) Closedness. Let C be a set of infinite gap words that is closed in the product topology
(equivalently, membership is decided window by window) and contains the word of every positive odd
integer. Then C contains every word, in particular 1^infinity (the word of the 2-adic integer -1,
W_j = (3/2)^j) and the words of all negative cycles.
*Proof.* For any G and j, r_{G_j} is a positive odd integer whose word extends G_j, so G_j is a
prefix of a word in C; closedness gives G in C. QED
(E) Aperture equivalence. For fixed H, {G : r_{G_j} <= H for all j} is closed and equals the finite set
of words of odd seeds <= H. *Proof.* r_{G_{j+1}} = r_{G_j} mod 2^{K_j+1} and r_{G_{j+1}} >= r_{G_j}
(the class of G_{j+1} is a subclass of that of G_j), so the sequence is nondecreasing and integer
valued; bounded means eventually constant = x, and then x is in every class, so G is the word of x;
closedness: each condition r_{G_j} <= H depends on a finite window. QED Adding the source height to
closed ingredients therefore turns "no sustained pressure" into "no seed <= H diverges".

### XC-13 Control facts behind the separation — PROVED-FINITE (verified facts); methodological reading BOUNDARY (not a theorem)

Ingredient labels (as in 4.2): I1 window realizable by a positive integer, I2 ternary gate identity,
I4 negative-shadow consumption, I5 quadratic work identity, I6 defect gap D_m >= (2/9)x^2, I7 positive
source weight; S sign, Z integrality ((2^K - q^j) | C_w), Dr drift (log q < 2 log 2), St stabilisation.
These are not formalised as a class of proofs, so nothing below is a theorem about "every estimate";
each item is an exactly verified property of a named control.

(B') Sign. The negative cycles {-1}, {-5,-7}, {-17,...,-91} of the signed 3x+1 map are integral and
periodic with theta = 1.5, 1.0607, 1.0094 > 1 (so Omega_s = infinity); they satisfy I1, I2 (identities
valid for every odd 2-adic source), I5 (verified exactly), I7 and Dr; they violate I4, I6 (first failure
at m = 5, 23, 125) and St.
(C') Integrality. The positive rational anchor 19/5 (word 113; states 19/5, 31/5, 49/5 >= 3) is a
positive periodic source in Z_(2) with theta = 0.9449 < 1 that satisfies I1, I2, I5 and I6 (verified
exactly over 120 T-steps), I7, S and Dr, and fails Z and St. Within the census (j <= 10) the only
positive integral anchor is 1 (the words (2)^j). **Not** every positive rational anchor behaves like
19/5. Exact sweep (stage E of both instruments, Fractions in Python and fixed-denominator BigInt in
Node, counts identical) of all 10,815 positive anchors of periodic words with j <= 6 and
K <= ceil(j log2 3)+6: 6 are integral (the words (2)^j, x = 1); 10,690 have an odd state < 3;
the defect gap D_m >= (2/9)x^2 fails within one period (K T-steps) on 10,609; exactly 125 are
non-integral with all states >= 3, and on all 125 the defect gap holds over one period (examples
19/5, 23/5, 31/5, 29/5). Explicit failures: 5/7 (word 13) has
D_1 = -0.1088 < (2/9)(5/7)^2 = 0.1134; 11/7 (word 31) fails at m = 0; 1/5 (word 3) has a state < 3.
(D') Multiplier. The positive integral 5x+1 cycles {1,3}, {13,33,83}, {17,43,27} satisfy the q = 5
analogues of I1, I2, I7, S, Z and St and fail Dr; they have theta = 0.8839, 0.9921, 0.9921 < 1. The
subcritical interval of F_q (where F_q < 1) is (1, 2) for q = 3, (0.6509, 1) for q = 5 and (0.3735, 1)
for q = 7: it lies to the right of s = 1 iff q < 4.

Methodological reading (BOUNDARY, methodological; not a theorem).
1. Cycle exclusion. A cycle-excluding estimate that uses only properties held by the
   negative cycles is refuted by (B'); one that uses only properties held by 19/5 is refuted by (C')
   as an estimate on Z_(2); one that uses only the q-independent forms of the properties held by the
   5x+1 cycles is refuted by (D'). On periodic words St is equivalent to S and Z together (the 2-adic
   point with word w^infinity is the unique anchor x_w, and r_{w_j} stabilises iff x_w is a positive
   integer), so **no control separates Z from St**: 19/5 fails both (audit 2). "A proof must use St"
   is therefore close to a restatement of "the word is realized by a positive integer".
2. Divergence exclusion (a proof of Omega_s(x) < infinity). The sign controls of (B') do apply
   (Omega_s = infinity there), and (A) applies. The 5x+1 cycles do **not**: they have theta < 1 and
   Omega_s < infinity. That Dr is necessary for divergence exclusion is therefore **CONJECTURAL**,
   conditional on the existence of a divergent 5x+1 orbit (the orbit of 7 is finite evidence only:
   20,000 odd steps without repetition, 6186 bits). The audited text said "must use ... Dr" for
   coercive estimates in general; that overstated the proved content (audit 1, gap 3).
3. Finite windows never suffice (A), and windows of length tau(x) = bitlength(x) - 1 can carry the
   maximal pressure (3/2)^tau with the negative-shadow gate tight (the 2^k - 1 family, x + 1 = 2^k).
4. Adding a height bound reduces the estimate to direct verification of the aperture (E).

WITHDRAWN (old XC-12(C), first sentence): "Positive rational anchors x_w = C_w/(2^K - 3^j) are
positive periodic sources in Z_(2) satisfying I1, I2, I5, I6 (all states >= 3), I7, S and Dr." Reason:
false as a universal (audits 1 and 2): counterexamples 5/7, 11/7, 1/5 and the sweep counts above. The
correct statement is the one about 19/5 in (C').
WITHDRAWN as a theorem (old XC-12(B)-(D) and "Precise obstruction"): the "any estimate drawn only
from them" and "must use" sentences quantify over an unformalised class; they survive only as the
methodological reading above.

---

## 5. Failed mechanisms (preserved)

* F1 (collision/Cauchy-Schwarz decoupling for FSM_4; exploratory instrument
  `explore/check_proof.py`, log `explore_check_proof.log`). Splitting Z = Q + 3^{m-L} U Z_F (reverse
  blocks; identity verified on 2000 random cases) and bounding the last block by the collision norm
  of nu_L gave best bounds 1.0485, 1.0218, 0.9438, 0.9018 at j = 6, 8, 10, 12, worse than the observed
  maxima 0.4890, 0.4305, 0.3779, 0.3431. The collision norm decays like 0.608^L (0.0031 at L = 12)
  and the maximal atom like 0.75^L (0.0338), while the conductor grows like 3^L. Mechanism dead.
* F2 (soft pair-conditioning). Conditioning on pair sums s_k gives uniform conditional choices; the
  last pairs (denominators 3, 9) give a fixed constant < 1, but decay to 0 needs many black pairs at
  a fixed scale, and white runs obey eps_{k+1} = 9 eps_k/2^{s_k}, arbitrarily long when eps_k is tiny.
  Controlling them is the content of Tao's argument; not reproduced. FSM_4 left OPEN.
* F3 (low-bit self-propagation). XC-09 shows invariance of uniform low bits under bit consumption;
  invariance is not attraction, so (KEY) remains a criterion.
* F4 (coercive combination, Section 4.1). Every link is an identity, a height-monotone replenishable
  constraint, or an average; refuted as a route by the controls of XC-13 and the closedness theorem XC-12.
* F5 (instrument). The first float run of nu_j had total mass about 1.0669: periodic-class weights
  were applied also for gaps a > period P = 2*3^j (reproduced by `explore/bug_repro.py`, log
  `explore_bug_repro.log`; the excess is prod_j 1/(1 - 4^{-2*3^j}) - 1). Fixed by a <= min(45, P);
  the float instrument now agrees with the exact integer one to 5.6e-17 at every j <= 13.
* F6 ("the alias-free lamp V_j(3) is a weaker target than Collatz"). False: XC-03.
* F7 ("U_j(M) - V_j(M) = A_j for every threshold"). False for M = 9 (x = 7, x = 9 at j = 1): XC-02.
* F8 (found by audit 2). "FSM_4 is the radix-four analogue of Tao's Prop. 1.14 and inherits its
  entropy heuristic." False: the 1.14-analogue fails (XC-14) because the radix-four gap entropy
  0.7498 is below log 3; the correct analogue is Prop. 1.17. The route "fine-scale mixing => Fourier
  decay" is closed for this law.
* F9 (found by audits 1 and 2). "Every positive rational anchor satisfies I6 with all states >= 3."
  False (XC-13 sweep). Withdrawn.

---

## 6. Status table

| ID | statement (short) | status |
|---|---|---|
| XC-01 | minimal <=> x < 2^{K_j+1} <=> A^j(x) < 2*3^j; monotone; tau <= bitlength - 1 | PROVED |
| XC-02 | U_j(M) = V_j(M) + A_j for M = 3, 5, 7; fails for M = 9 | PROVED |
| XC-03 | V_j(3) -> 0 <=> Collatz; bad seed of bitlength b gives V_j(3) > c 4^{-b} for j >= b-1 | PROVED; BOUNDARY |
| XC-04 | fixed-source pressure summable <=> seed eventually periodic; cycle-blind; fails for negative sources | PROVED (criterion, not progress) |
| XC-05 | (c/4)E[g] <= 3^j A_j <= (c/4)(E[g] + zeta(2)(7/9)(3/7)^j) | PROVED |
| XC-06 | no-wrap identity, enclosure via nu_j, P_{j,2} = 3^j nu_j | PROVED |
| XC-07 | Weyl sums of u = Fourier coefficients of nu at h 2^{-1} | PROVED (criterion) |
| XC-08 | FSM_4 => 3^j A_j -> 2/(3 pi^2), explicit rate | CONDITIONAL |
| XC-09 | uniform low bits invariant; (KEY) => equidistribution | PROVED (criterion) |
| XC-10 | rigorous enclosures j <= 13; float j <= 15; MC j <= 80 | PROVED-FINITE / NUMERICAL |
| XC-11 | any set S of fewer than (2^s/(2^s-1))^j depth-j cylinders has sum_S 2^{-K} W^{s-1} < F(s)^j | PROVED; BOUNDARY (elementary) |
| XC-12 | (A) closed word sets containing all positive-integer words contain all words; (E) height bound => direct verification | PROVED; BOUNDARY |
| XC-12 old (B)-(D), "Precise obstruction" | meta-claims over unformalised ingredient classes | WITHDRAWN as theorem (moved to XC-13) |
| XC-12 old (C) universal | "positive rational anchors satisfy I1, I2, I5, I6 (all states >= 3) ..." | WITHDRAWN (false: 5/7, 11/7, 1/5; 10,609 of 10,815 anchors fail I6 within a period) |
| XC-13 | control facts: negative cycles (sign), 19/5 (integrality/stabilisation), 5x+1 cycles (drift), anchor sweep | PROVED-FINITE; reading BOUNDARY (methodological, not a theorem) |
| XC-13 reading 2 | Dr is necessary for divergence exclusion | CONJECTURAL (needs a divergent 5x+1 orbit) |
| XC-14 | radix-four analogue of Tao Prop. 1.14 false (Osc_{m,n} -> 2 for m <= theta n, theta < 0.3175); nu_infinity singular | PROVED (route REFUTED) |
| XC-C2 | eta_n decays no faster than about n^{-1/2} | CONJECTURE |
| XC-C1 | lim 3^j A_j = 2/(3 pi^2) | CONJECTURE |
| FSM_4 | radix-four unit-frequency Fourier decay (analogue of Tao Prop. 1.17; Rajchman property of nu_infinity) | OPEN |
| Collatz | — | OPEN |

Adversarial countermodels used: negative cycles (-1, -5, -17), positive rational anchors (19/5, the
census, and the failing anchors 5/7, 11/7, 1/5), Tao's Geom(2) law as a control for XC-14, all-odd prefixes 2^k - 1, 5x+1 cycles and the 5x+1 orbit of 7, the M = 9 gate witnesses,
the H = 3, j = 4 aperture counterexample.

## 7. Next falsification opportunities

1. FSM_4 / XC-C2: prove or refute a lower bound |nuhat_n(2^{k_n})| >= c n^{-1/2} along the maximising
   family (local limit theorem for the crossing index); push the exact FFT maxima past n = 15. A
   plateau would refute FSM_4 but not XC-C1, which needs only the frequencies h 2^{-1}.
2. Push the rigorous enclosures past j = 13 (compiled big-integer convolution) and test whether
   3^j A_j stays below 2/(3 pi^2) (for 3 <= j <= 13 every certified interval lies strictly below it;
   the intervals for j = 1, 2 straddle it).
3. Repeat XC-10 for the weights pi_{j,s} = F(s)^{-j} 3^{sj} 2^{-sK} (other radices): does the minimal
   source position equidistribute for every s, or only at the critical s = 2?
4. XC-13: formalise the ingredient class I1-I7 well enough that "an estimate drawn only from them"
   becomes a theorem, or exhibit an ingredient that is sign-sensitive, multiplier-specific and
   non-closed at the level of an individual source without factoring through St.
5. Extend the blind 5x+1 cycle search and the census (j <= 12) as regression controls.
6. XC-14: compute Osc_{m,n} exactly for n >= 14 and test the predicted threshold theta* = 0.3175
   (Osc_{m,n} -> 2 below it); determine what happens for theta* < m/n < 1.

## 8. Reproduction

From this directory (`bash run_all.sh`), which runs, in order and logging exit codes to
`runlog.tsv`:

    timeout 1800 nice -n 10 python xc_probe.py        # exact/interval + float + MC
    timeout 1800 nice -n 10 node xc_independent.mjs                                  # independent second check
    python xc_receipt.py                              # cross-checks, writes RECEIPT.json

and, as preserved exploratory instruments for F1 and F5,

    timeout 900 nice -n 10 python explore/check_proof.py
    timeout 300 nice -n 10 python explore/bug_repro.py

Stage E of `xc_probe.py` and parts (5), (6) of `xc_independent.mjs` were added in the audit response
(XC-13 anchor sweep, XC-14 oscillation, unit-frequency maxima, Monte Carlo along 2^k).
The directory `refute/` holds audit 2's own scripts and outputs (including the downloaded text of
arXiv:1909.03562v5 in `refute/dl/`); they are not run by `run_all.sh` and no number in this
manuscript is taken from them.
`xc_probe.py --fast` and `node xc_independent.mjs --fast` give a smoke test in about 20 s.
`RECEIPT.json` records the exit code and wall time of every stage that ran before it, SHA-256 hashes
of all scripts, outputs, logs and of this manuscript, and the cross-instrument checks. `runlog.tsv` is
deliberately not pinned, because `run_all.sh` appends the receipt's own row after RECEIPT.json is
written (audit 1).
Environment: Python 3 venv with mpmath 1.4.1, numpy 2.5.0, scipy 1.18.0; Node v22.23.1.

## 9. Fellowship

Frodo carries the literal source: the actual seed, its literal gap word, and the fact that it is its
own minimal residue from depth tau(x) on, read as A^j(x) < 2*3^j. Sam keeps the ledgers: exact integer
nu_j with exact deficits, the omega weights, the split U = V + A, the 1,058,925-word census and the
quadratic work identity, all receipted. Smeagol proposes the route: equidistribution of the minimal
source position under the radix-four law through unit-frequency 3-adic Fourier decay (FSM_4), useful
but only CONDITIONAL. Gandalf verifies: certified intervals for j <= 13, and an independent Node instrument
(seed sums, append recursion, backward trees, blind cycle searches, prepend-recursion oscillation,
fixed-denominator anchor sweep) cross-checked in RECEIPT.json; and two independent audits.
Gollum offers the tempting false identifications: replacing the minimal-source position by an
independent uniform variable (A_j ~ (c/4) E[2^{-K}] under independent gaps, which is the conjecture
XC-C1 itself), reading fixed-source pressure exclusion as a pressure theorem rather than as
boundedness of that one seed (XC-04), and treating the positive defect gap or the work ledger as a
coercive Lyapunov function (they fail on negative cycles or hold on fractional anchors, XC-13). After
audit, Gollum's fourth offer is recorded too: reading FSM_4 as the analogue of Tao's fine-scale mixing
Prop. 1.14 and borrowing its entropy heuristic, when for the radix-four law that analogue is false
(XC-14) and only the Fourier-decay analogue of Prop. 1.17 remains open.

## 10. Audit response

Two independent audits were received after the first delivery: audit 1 (proof audit; verdict BLOCK
narrowly on XC-12, APPROVE otherwise) and audit 2 (refutation attempt; core survives, two peripheral
claims KILLED). Each item and its disposition:

| # | source | item | verdict on the item | disposition |
|---|---|---|---|---|
| 1 | audit 1, gap 1; audit 2, K2 | XC-12(C) "positive rational anchors ... satisfy I1, I2, I5, I6 (all states >= 3)" is a false universal | CONFIRMED (reproduced: 5/7 fails the defect gap at m = 1 with D_1 = -0.1088 < 0.1134; 11/7 at m = 0; 1/5 has a state < 3; exact sweep counts in XC-13, computed by both instruments) | sentence WITHDRAWN (kept visible in XC-13); replaced by the statement for 19/5 |
| 2 | audit 1, gap 2; audit 2 section 5 | XC-12(B)-(D) and "Precise obstruction" are meta-claims about unformalised ingredient classes, not theorems | CONFIRMED | XC-12 split: (A), (E) remain PROVED; BOUNDARY; (B)-(D) become XC-13, PROVED-FINITE control facts, with the "must use" reading relabelled BOUNDARY (methodological; not a theorem) |
| 3 | audit 1, gap 3 | Dr-necessity stated for coercive (divergence-excluding) estimates, but the 5x+1 cycles have theta < 1 and Omega_s < infinity | CONFIRMED | Dr-necessity restricted to cycle exclusion; for divergence exclusion labelled CONJECTURAL, conditional on a divergent 5x+1 orbit (XC-13, reading 2) |
| 4 | audit 2, section 5 | on periodic words St <=> S and Z; no control separates Z from St; "must use St" is close to a restatement | CONFIRMED (proof: the 2-adic point with word w^infinity is the unique anchor x_w, and r_{w_j} stabilises iff x_w is a positive integer) | recorded in XC-13, reading 1 |
| 5 | audit 2, K1(a) | FSM_4 mis-cited as analogue of Tao Prop. 1.14; it is the analogue of Prop. 1.17 | CONFIRMED against the text of arXiv:1909.03562v5 (Prop. 1.14 = oscillation bound (1.23)-(1.24); Prop. 1.17 = decay of the characteristic function (1.25)) | citation corrected in XC-08, in RECEIPT.json and in the status table |
| 6 | audit 2, K1(b) | the radix-four analogue of Prop. 1.14 is false (entropy 0.7498 < log 3) | CONFIRMED and upgraded to a theorem with complete proof: XC-14 (Osc_{m,n} -> 2 uniformly for m <= theta n, theta < 0.3175; nu_infinity singular). Exact Osc values reproduced by both instruments | new theorem XC-14; FSM_4 reframed as a Rajchman-type claim; no change to XC-08's logic (it only uses FSM_4 as hypothesis) |
| 7 | audit 2, section 2 | unit maxima decay slowly, maximiser xi = +-2^k, roughly n^{-1/2} | CONFIRMED with the lead's own instruments (stage E: FFT n <= 15; Monte Carlo along 2^k to n = 100) | recorded in XC-08 and Section 3.1 as NUMERICAL; next falsification item added |
| 8 | audit 1, integrity | RECEIPT.json pins sha256 of a 4-line runlog.tsv, but run_all.sh appends the receipt's own row afterwards | CONFIRMED | runlog.tsv removed from the pins; the pre-receipt rows are embedded verbatim with a note (`runs_note`) |
| 9 | audit 1, receipt strength | Node seed-side A_j comparisons for j >= 9 are vacuous (tail bracket wider than the Python interval) | CONFIRMED | RECEIPT.json now flags each row `discriminating` and lists the discriminating depths; the manuscript quotes Node A_j only where discriminating |
| 10 | audit 1, XC-11; audit 2, section 5 | XC-11 informal; extremal picture not realizable by more than one word | CONFIRMED | XC-11 restated in the precise |S|-form; relabelled "elementary Markov-type remark"; realizability caveat added |
| 11 | audit 1, receipt strength | the two instruments are two algorithms by one author, not blind witnesses | ACCEPTED as a limitation | no label depends on the instruments alone; PROVED items stand on their written proofs |
| 12 | audit 2, section 2 | float j = 16 value and Monte Carlo to j = 400 support XC-C1 | NOTED, not incorporated as numbers | these were produced by the auditor's scripts in `refute/`, not rerun by the lead; per the receipt rule they are not quoted. XC-C1 stays CONJECTURE |

Audit claims rejected: none. Audit 1's count "10,690 of the 10,815 positive anchors with j <= 6
have a state below 3" is reproduced exactly by both instruments in the census window
K <= ceil(j log2 3)+6. All proofs approved by both audits (XC-01 to XC-10) are unchanged; XC-C1 stays
CONJECTURE, FSM_4 OPEN, Collatz OPEN.
