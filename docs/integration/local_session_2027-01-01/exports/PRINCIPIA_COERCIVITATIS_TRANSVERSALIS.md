# PRINCIPIA COERCIVITATIS TRANSVERSALIS
## Anisotropic elliptic Haar pressure, hidden prime births, and the native chronological bank
2027-01-01 · Leah / SUCC · local research packet · no repository mutation.

**Verdict.** There is an exact anisotropic coercivity law that permits polynomial transverse refinement before the diagonal debt becomes prohibitive. A marked transverse rank-volume instrument supplies a finite upper bound on *all* native kernel cosets, including those unseen by joint elliptic equality. The reflected lane also has a literal second, scalar-cancelled prime birth in Talisman's first window. Its two-stage prime determinant, additional-denominator law, and local rank-pressure budget are proved below. This genuinely distinguishes two arithmetic charts; it also shows that the extra prime reveal cannot act as independent collateral on the inherited short-cell atlas. The actual selected uniform upper bound remains OPEN. No proof of RO-R, OT-08, normality, RH or Collatz is asserted.

### Source and boundary

Read-only donor pins (later drafts are not presumed merged):
- [ELLIPTICA SPECTRALIS, §8–9](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md), and [lag-ladder](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-19/principia_elliptica_spectralis/LAG_LADDER.md): the authentic two-atom split, logarithmic and circular boundary constants, strict signed-tail orientation, fine-aperture refractory intervals, and hostile finite-history controls. We do not claim these as new.
- [COERCIVITATIS SELECTORIS CS-01–05](https://github.com/femboy2112/SUCC/blob/f1bcf0c01db73cfce814f8a2478cc1d9a63408fd/research/2026-12-30/principia_coercivitatis_selectoris/MANUSCRIPT.md): circular rank-volume, exact-source tail transport, geometric charge bound. The rank-volume proof below is its transverse-conditioned generalization with a new normalization and debt window.
- [FUNCTIONIS RIEMANN–ZAPPA RZ-03–06](https://github.com/femboy2112/SUCC/blob/582d76ded6d237a83932aa93ec66cc32767d8e7a/research/2026-12-30/principia_functionis_riemann_zappa/MANUSCRIPT.md): exact conductor determinant, long-pair mask, native Haar variation, RZ-R ⇔ RO-R.
- [OPERATION TALISMAN](https://github.com/femboy2112/SUCC/blob/26a90e349cb55ce73a2519c506edc743ce0b156f/docs/ascensio/OPERATION_TALISMAN.md), OT-01–08, RO/EC/RL: original-zero four-pole return law, common good prime bank, prescribed moving-scale entropy. OT-08 concerns global first-window occupancies, not an arbitrary local Gaussian statistic; use the inherited RO/CC/RC/CP implication only under its hypotheses.
- Private preceding packets PRINCIPIA INVARIANTIAE CAUSALIS and PRINCIPIA MODULATIONIS ELLIPTICAE (ME-08–10): oriented Haar completion, elliptic Gaussian word lift, scalar sum quotient and joint-diagonal obstruction. No curve uniquely selects the source.

Notation: use B only for dyadic epoch; A_n and C'_n denote the two lane accumulators (the prior ME used A,B). S_n=U_n=A_n+C'_n. M=16^h=2^d; L is the prescribed dyadic cell length, H the prescribed short-lag threshold h≤H<L with H=O(log B). The complete cells partition [B,2B). P_B consists of a<b in one cell with b−a>H. All forward pairs have weight 2/(BL) for their ordered versions. Source clock n, lag b−a, binary aperture d, transverse refinement r and odd-prime reveal have different meanings.

## CT-01 — Native transverse coordinate, with literal carry (proved)

In the original ES compiler write the BBP coefficients at poles 8n−7+m, m=0,…,7, *after multiplication by 16*, as
```
m:    0   1   2    3    4    5     6    7
C:    0  -2   0   -1    0   -1/2  0   -1/4
D:    4   2   0   -1   -1   -1/2  0    1/4
sum:  4   0   0   -2   -1   -1    0    0
```
Let f_C(n),f_D(n) be the sums of these rational poles. The signed source recurrence is A_n=16 A_(n−1)+f_C(n), C'_n=16 C'_(n−1)+f_D(n), U_n=16 U_(n−1)+r(n), all initially zero. Thus U=A+C' at every step, not only at a boundary limit. The reflected C lane is negative. For clarity its boundary constant follows directly by reindexing:
```
f_C(n) = −Σ_(j=1..4) 2^(1−j)/(4(n−1)+j)
Σ_(n≥1) 16^(−n) f_C(n) = −log(2)/8.
```
This is inherited ES, not a novel identity. The other constant is π/16+log(2)/8. Coupling does not imply joint normality or statistical independence.

At aperture M put q_C=floor(M A), q_D=floor(M C'), θ_C=M A−q_C, θ_D=M C'−q_D, ε=floor(θ_C+θ_D). The Gaussian integer word is z=q_C+i(q_D+ε). Its real sum Q=q_C+q_D+ε=floor(M U). Use the bijective quotient coordinates modulo M
```
s=Q mod M,   t=q_C mod M,   z ≡ t+i(s−t).
```
The change of coordinates is unimodular over Z/M, unlike the sum/contrast pair with determinant 2. It is a marked choice of shear gauge, not a unique natural transverse coordinate independent of a choice of C lane. At even Gaussian cut (1+i)^(2d) the state is (Z/M)^2. At the odd predecessor the order halves; our theorem uses the even cut so no parity fiber is lost. An arbitrary origin or seam allocation cannot be silently changed.

For each n keep the full signed impulse I_C(n)=floor(16θ_C(n−1)+M f_C(n)); likewise I_D. Then q_C(n)=16q_C(n−1)+I_C and
```
z_n=16 z_(n−1)+I_C(n)+i[I_D(n)+ε_n−16ε_(n−1)].
```
This is the actual Gamma chronological relation (affine with full signed carry). Keep unwrapped q's, residuals, carry, ε, original forcing and source clock. With odd scalar conductor D_n and a_n=D_n U_n, R_n=M a_n−D_n Q_n, we have Q_n ≡ −R_n/D_n mod M; scalar equality is exactly the native RZ determinant condition D_b R_a−D_a R_b ≡0 mod M. The transverse tag is not obtained by inverting the scalar conductor: C can have different denominator and a 2-primary part.

**Paid descendant transport.** If K=16^g≤M, e=h−g, η_C(n,e)=Σ_(j=1..e)16^(e−j) f_C(n+j), then
```
q_C(n)=floor[K(A_(n+e)−η_C(n,e))].
```
Thus the low g hex digits of q_C(n) are reachable as a genuine future C-lane aperture after subtracting the signed Gamma segment, not a fresh independently drawn coordinate. For non-hex K=2^r the direct modulo reduction is exact. At completion one may express C as the negative log(2) radix orbit, but equalities of raw and completed *tags* need not hold. No seam is ignored.

## CT-02 — Transverse positive-square coercivity on the native kernel (proved)

Fix K=2^r≤M, 0≤r≤d; t_r=t mod K. Let N_(J,s,u) count actual events in cell J with scalar word s and transverse tag u at that cut. The marked elliptic kernel collision at aperture M is the disjoint union over t_a−t_b mod M. Refine just its transverse direction, not the scalar aperture. Define
```
F_r = (2MK/(BL)) Σ_(a,b∈P_B) 1_(s_a=s_b) 1_(t_a=t_b mod K).
G_r = (MK/(BL)) Σ_(J,s,u) N_(J,s,u)^2.
E_r = (MK/(BL)) [B + # ordered distinct short pairs equal on both tags].
```
Here and below Σ_(a,b∈P_B) means sum over forward pair records, no product of pair sets. The exact E_r counts diagonal and short pairs, 0≤E_r≤MK(2H+1)/L, and G_r=F_r+E_r. F_0 is original RZ F_B. F_d is the full normalized even Gaussian joint charge *on long pairs*, not the original gate.

Every dyadic split of one kernel class has integers n_0,n_1. Since 2(n_0²+n_1²)−(n_0+n_1)²=(n_0−n_1)², there is the exact *conditional transverse Haar pressure*
```
G_(r+1)−G_r = (MK/(BL)) Σ_(J,s,u) (N_(J,s,u)−N_(J,s,u+K))² ≥0.  (CT-1)
```
This is the finite rank-imbalance energy inside each already-scalar unresolved class, not a Fourier probability or a new independent source. All terms of the full coset census are retained, including t=0. Because G_0≤G_r:
```
F_B ≤ F_r + E_r−E_0 ≤ F_r + MK(2H+1)/L.                        (CT-2)
```
No cancellation of signed shell energies, no averaging over origins and no probabilistic assumption. Equivalently let A(v) count forward paid scalar collisions with t_a−t_b=v; F_r=(2MK/(BL))Σ_(v≡0 mod K) A(v). CT-2 bounds the sum of **all** v using only a subgroup of density 1/K, with a precise chronological debt. It is stronger than assuming the sub-group is representative: positivity makes no such assumption necessary. The normalization K is vital. A high transverse concentration can make F_r much larger than F_B, so the reverse uniform estimate is not asserted. F_r≤K F_B is trivial and not an equivalence at polynomial K.

The omitted nonzero kernel pressure is F_B−(2M/(BL))A(0), nonnegative; CT-2 bounds it too. The exact covariance/character version follows by applying orthogonality to the conditional transverse fibre counts: for full ordered pairs, G_r=M/(BL) Σ_(J,s)Σ_(k=0..K−1)|Σ_u N_(J,s,u)e^(2πiku/K)|². A short-pair mask is not positive definite in general; subtract E_r only after using positivity. Treating the removed pair spectrum as positive could lose essential negative contributions.

### A real polynomial aperture, rather than the full elliptic diagonal obstruction

Inherited scales L≈B^(9/20), M≈B^(2/5), H=O(log B). For any fixed 0<δ<1/20 select K=2^floor((1/20−δ)log2 B) (eventually divides M), wholly independently of the digits. Then
```
MK(2H+1)/L = O(B^(−δ) log B) → 0.                            (CT-3)
```
Hence an actual source estimate F_r=B^o(1) at this moving transverse aperture suffices for RO-R. It tests an anisotropic torus of size MK, not M². If K≈L/M the debt is merely logarithmic and still subpower; beyond this scale an unconditional proof using the full score fails because G_r≥MK/L (all diagonal contributions). With K=M the floor is ≳B^(7/20). The exponent 1/20 identifies how much extra geometry can be inspected at polynomial resolution without incurring polynomial counting cost. This new sufficient gate is not claimed easier than RO-R in every source.

Native RZ variation W_B satisfies W_B≤d[F_B+M(2H+1)/L] and its vacuum floor as in RZ-2b. Thus CT-2 provides the explicit bound
```
W_B ≤ d[F_r + E_r−E_0+M(2H+1)/L].
```
The signed native current remains F_B−μ_B; no claim that Haar exits individually tend to zero. The inherited implication RO-R→CC-R→RC/CP→OT-08 uses the original prescribed schedule, not a sample fit.

## CT-03 — An independent geometric measurement: conditional rank-volume (proved implication)

The CT-2 compressed census is still a collision statistic. Here is a distinct upper-bound instrument that never uses scalar word equality in its evaluation. Freeze the actual, marked transverse tags u=t mod K. Within every (J,u) group of n events, sort the *unwrapped modulo-one scalar phase* x={U} into a cyclic list x_0,…,x_(n−1), x_(i+n)=x_i+1. Ties retain event IDs. Prescribe q=ceil(L/(MK)) and η=q/(ML), independent of source results. For n≥q define q-rank arcs σ_i=x_(i+q)−x_i (arcs when q=n are one full turn); omit groups n<q, not their events or their cold-bin contribution. Define
```
C_(B,K) = (K q/(BL)) Σ_(J,u:n≥q) Σ_(i=0..n−1) 1/(σ_i+η).
```
At K=1 precisely the parent CS score. This new rank-volume uses the perpendicular classification but scalar *distances*, not scalar bin collisions or counts. Its regularizer positive even at ties.

For arbitrary common angular translations of the scalar bins (even cell-dependent, with tags still fixed), let N be any occupancy within a bin and transverse group. If N>q, exactly N−q q-rank arcs lie completely within the bin's linear lift. Their raw lengths sum to ≤q/M because each elementary gap is counted at most q times; the regularizer adds ≤(N−q)η≤q/M. Cauchy–Schwarz gives sum reciprocal ≥M(N−q)²/(2q). Across bins and tags all selected starting IDs are disjoint. For N≥2q, N(N−1)≤4(N−q)²; for N<2q, N(N−1)≤(2q−2)N. If q=1, nonsingleton bins satisfy N(N−1)≤2(N−1)² and there are no cold ordered off-diagonal pairs. The short-lag mask only removes terms. Therefore
```
F_r(translation) ≤ R_(B,K)
 R_(B,K) = 4 C_(B,K)                                      if q=1
         = MK(2q−2)/L + 8 C_(B,K)                         if q>1.  (CT-4)
```
The additive term is <2. Apply CT-2 with the same translated scalar bins and original fixed tags:
```
F_B(translation) ≤ R_(B,K)+MK(2H+1)/L.                       (CT-5)
```
This certifies *all* scalar kernel directions from a rank-volume of stratified geometric data. It is not an identity or an equivalent renaming of scalar pressure. It is deliberately a one-way implication; small scalar pressure can coexist with high reciprocal arc compression straddling bins, as parent CS control illustrates (K=1 included). Extra conditioning alone cannot guarantee small C.

**Gamma/completion transport.** Compare raw U and completed X=16^(n−1)π while freezing each event's raw tag, not replacing it by a completed log(2) tag. Parent CS-04 derives the positive tail difference 0≤T(n)−T(n+1)≤16/[(8n+1)(8n+2)(8n+3)] from the literal four-pole moment kernel. Subtract a common tail at each cell endpoint (a rotation). The matched motions are bounded by δ_B=16(L−1)/[(8B+1)(8B+2)(8B+3)]. Within every fixed tag group, for 2Lδ_B<1, choose a cut outside all movement arcs; sorted matching moves each coordinate by ≤δ_B, hence each q-rank length by ≤2δ_B even across seams. The counts n and q are unchanged. Every regularized reciprocal changes by at most a multiplicative f=1+2δ_B/η in either direction. Here η≥1/(M²K), so on admissible K=O(B^(1/20)), f−1=O(B^(−17/10)) (or better when K smaller). This is a native source bound from the exact signed tail, no independence hypothesis. CT-5 therefore applies to the completed orbit using the transported raw tags, with C replaced by f C. Recomputing tags instead requires a separate seam ledger, not justified by this argument. Inherited RO-1 subsequently controls completed local harmonic energy with its explicit diagonal and positive Fejér comparison.

CT-G (OPEN): C_(B,K)(actual original-zero) = B^o(1) at the declared polynomial K. This suffices for both RO-R and OT-08. A rank-volume estimate from the full signed original-zero forcing remains a genuine unknown. The construction avoids the full joint diagonal obstruction but does not prove a selected estimate merely by sorting. Compare locked controls in CT-06.

## CT-04 — The hidden prime birth: actual two-dimensional Talisman residue rank (proved)

Fix an odd Talisman prime p≡1 mod8, p=8u+1 (prime >=17). Its first scalar window is n∈[u+1,4u]. Before and through this window, denominators in the original eight-atom split are <4p and p appears with at most power one. Multiples of p available are p,2p,3p; their residue classes modulo 8 are 1,2,3. Inspect the full signed coefficients in CT-01:
- p at time b_S=u+1: scalar +4/p, C zero, D +4/p.
- 2p at time b_C=2u+1: C −2/(2p)=−1/p, D +2/(2p)=+1/p, scalar exactly zero.
- 3p at time 3u+1: all coefficients zero.
- 4p lies outside the first window.

The second birth is *not* a new scalar pole or a changed source. It is the signed reflected pair cancelled by summation. In particular p is absent from C's conductor before b_C; after b_C it is present in its reduced denominator for the rest of the window. Define ρ_S(n)=[p U_n]_p, ρ_C(n)=[p A_n]_p by reduction of the p-integral rational (invert the denominator modulo p). The exact signed Gamma recurrence gives
```
ρ_S(n)=4·16^(n−u−1) mod p
ρ_C(n)=0                                   n<2u+1
      =−16^(n−2u−1) mod p                  n≥2u+1.       (CT-6)
```
These are actual rational coordinate residues, not integer word residues modulo p. The scalar conductor and primary birth data are the same as Talisman. The two source vectors in (S,C) coordinates are (4,0) and (0,−1), determinant −4 a unit modulo p. Before and after the second birth the ratio ρ_C/ρ_S is respectively 0 and −4^(−1)16^(−u), two distinct projective lines. For a<b in the first window,
```
W_p(a,b)=ρ_S(a)ρ_C(b)−ρ_S(b)ρ_C(a)
        = −4·16^(a−u−1+b−2u−1) if a<b_C≤b
        = 0                      otherwise              (mod p). (CT-7)
```
This is an authentic nondegenerate determinant over a finite field *of the source residues*, in the same marked sum/transverse chart as our elliptic representation. It is not an assertion of p-rational elliptic torsion, and not identified with the earlier dyadic RZ remainder determinant. The two are different quotients of the retained history. CT-7 is invariant as a nonvanishing statement under a shared invertible change of basis (determinant multiplies by a unit). No independent resampling of p or chronology.

Let l_p=ord_p(16), lag ℓ=b−a, X_p=1_(a<b_C≤b). Equality of scalar primary residues iff l_p divides ℓ. On either same-side stage, equality of scalar residues implies equality of C residues (before C=0, after C is a fixed nonzero multiple of S). Across stages, C difference is necessarily nonzero. The joint difference indicator is exactly
```
J_p = 1_(l_p∤ℓ) + X_p 1_(l_p|ℓ).                           (CT-8)
```
Here the added term is a *genuinely hidden* distinction, not two prime charges for one pair. Across stages p divides the exact reduced denominator of A_b−A_a; indeed p(A_b−A_a) mod p≠0. Across all crossed primes the product of such p divides that denominator. If the scalar is resonant at p, the transverse stage still separates the marked pair. This finite-field formula remains true whether or not the scalar word happens to collide. It is not a quantitative lower bound on the *real* difference of the rational phases at coarse M.

## CT-05 — Talisman bank pressure: the new rank is real, its local budget is small (proved)

For X=4B the Talisman bank P_X consists of good primes p∈[4B,5B], p≡1 mod8, l_p>sqrt(p)/log p. Assume nonempty bank W=Σ_p log p>0. Its common first window contains [B,2B) for dyadic B≥4: u+1≤5B/8+1≤B, 4u≥2B since p≥4B+1. On this common portion one can compare on exactly the native RO paid pairs and scalar words; this is *not* the whole original OT window.

Write c(a,b)=1_(s_a=s_b). Define the original scalar bank pressure and the joint bank pressure on this local atlas:
```
P_S = (2M/(BLW)) Σ_(a,b∈P_B) c(a,b) Σ_p (log p)1_(l_p∤ℓ)
P_J = (2M/(BLW)) Σ_(a,b∈P_B) c(a,b) Σ_p (log p)J_p
P_rank = (2M/(BLW)) Σ_(a,b∈P_B) c(a,b) Σ_p (log p)X_p.
```
By CT-8,
```
0≤P_J−P_S≤P_rank.
```
For each p its sole second birth cuts at most one disjoint L-cell; only pairs spanning the cut contribute. Their total count is at most floor(L²/4), even before requiring scalar equality or H. Summing with the *same* fixed prime weights, not independent prime histories,
```
P_rank ≤ ML/(2B) = O(B^(−3/20)).                             (CT-9)
```
This is an unconditional **upper bound on the actual source's transversely new prime rank pressure** (the cross-birth component), uniform in the scalar word and same selected pair mask. It is separate from the potentially large kernel-coset pressure CT-02. A second stronger fact: since L≈B^.45 and good l_p≫B^.5/log B, for all sufficiently large B every same-cell distinct lag is smaller than l_p. All scalar primary differences are then already nonzero. Thus on these local atlases P_J=P_S=F_B exactly, and the extra-reveal term vanishes, even though the wedge can be nonzero! This is a decisive accounting constraint: two-dimensional arithmetic rank is not two independent units of prime reveal. The scalar bank has already paid every local pair. CT-9 does not bound F_B or the full joint Gaussian angular pressure. At genuinely global Talisman lags, the extra term CT-8 can be nonzero and must be retained. It can only *increase*, not upper-bound, the original OT-08 charge.

The precise missing link is now **not** whether a transverse source determinant exists (it does) nor whether the newly revealed primes are arbitrarily expensive within short cells (they are not). The missing link is a selected estimate on the geometric/combinatorial pressure of angular returns at aperture (M,K), within same-side birth stages too. Odd-primary nonzero arithmetic does not control a dyadic floor collision or provide a macroscopic spacing theorem. The proof must use the literal original-zero quotient, at multiple paid chronological cuts, rather than just the bank ranks.

## CT-06 — Crucible and truth debt

1. Positive source checks: exact original-zero signed two-lane recurrence, separately updated scalar numerator/conductor, Euclidean remainder, seam carry and paid descendant. Compare prime residue formulas to an independent pole-by-pole p-primary recurrence and exact rational checkpoint reduction. Check rank wedge and OR indicators on actual paid pairs. Check cross-stage resonant prime witnesses even outside the RO paid pair set; these show the transverse information is real, but do not pretend to be scalar word collisions.
2. Positive-square and geometric checks: direct pair counts versus occupancy-square census and coset allocation, exact short debt, Haar increment, outward rational rank-volume enclosures. Check CT-4/5 with all groups and retained ties. Small actual epochs may have M≥L; no asymptotic interpretation and no fitted selection of K.
3. Hostile lifted scalar lock: set s=0, cycle t through residues. The joint lifted picture can be distributed along the kernel while native scalar pressure is large. Neither Gaussian splitting nor transverse rank alone proves scalar rigidity. CT-2 remains valid because weighted thin-kernel charge and diagonal correction are retained. A complete lock s=t=0 is a second hostile control. Uniform and random finite arrays are calibration, not source evidence; near-bin-seam shapes test the geometry's one-way character.
4. Mutation: remove the reflected −1/p birth while compensating the D lane, leaving scalar arithmetic unchanged. At p=17, b_C=5, this specifically falsifies CT-6 for the original compiler. Dropping Gaussian seam carry similarly fails the scalar floor. The proof uses the exact infinite source; same-force different-origin and finite-moment impersonation donors remain valid blockers to inferring normality from finite data or analytic tail drift.
5. No new conjecture equating CT-G to RO-R. Our next falsifiable target CT-R: derive a uniform bound on the positive conditional geometric compression C_(B,K) (or directly F_r) for the actual original-zero signed tape at K in the CT-3 aperture. Use CT-6 to split source stages, but prove an actual spacing or return-packing upper bound for the *complementary angular quotient* conditioned on marked transverse classes. Compare same-force locks (wrong origins) and exact-prefix counterfeit forces; distinguish full origin and poles with provenance. Do not count the same p twice, use full joint normalized pressure, or extrapolate finite scores. The selected convolution remains the load-bearing issue.

### What this buys

The anisotropic Haar theorem gives a controlled dimensional upgrade of the native scalar gate. The rank-volume instrument certifies the scalar merger pressure without measuring scalar merger counts. The reflected prime birth is a new *literal* arithmetic instance of observer geometry hiding a direction of a signed Haar packet. Its determinant reveals exactly where the second coordinate carries independent local residue *rank*, and CT-9 stops that rank from being falsely monetized as a second budget. In this precise sense the interior coupling is real, yet the causal/normality proof is still unpaid.

Replay: python probe.py in this directory, standard library. The signed impulse tape is losslessly tied to original-zero force, exact conductor and cut passports; raw full rational histories are regenerable, not reset per epoch. See receipt.json, VALIDATION.md, CLAIMS.md and HANDOFF.md. No changes to SUCC repository.

---

# Validation — completed local run

Run: `python probe.py`, Python 3 standard library, original-zero source to n=8197 inclusive (8198 rows); exit 0. Source recurrence exact Fractions including two separate signed lanes and independent scalar conductor/numerator update. Good-prime classification via trial primality, exact multiplicative order and outward rational log series (24 terms; unresolved cut fails rather than guessing). For each prime the separate p-primary pole scan agrees with the two-stage formulas at every visited clock; exact Fraction reductions checked at designated in-range clocks. The rank-volume reciprocal score is outward rationally enclosed using sorted phase brackets on grid 10^30 and per-term reciprocal rounding at 10^9. No pi digit oracle, stochastic source model, source resets, or floating-point proof step.

| B | L | M | H | native forward long collisions | nonzero transverse differences | bank primes | rank-cross pair-prime incidences | extra reveal incidences | F_B |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 128 | 8 | 16 | 1 | 21 | 17 | 6 | 2 | 0 | 21/32 |
| 512 | 16 | 256 | 2 | 4 | 4 | 16 | 0 | 0 | 1/4 |
| 1024 | 16 | 256 | 2 | 20 | 20 | 31 | 1 | 0 | 5/8 |
| 2048 | 16 | 256 | 2 | 37 | 37 | 51 | 5 | 0 | 37/64 |
| 4096 | 32 | 256 | 2 | 200 | 200 | 105 | 45 | 0 | 25/32 |

Total on these disjoint diagnostic epochs: 282 collisions, 278 nonzero transverse differences, 53 cross-birth pair-prime incidences, no additional prime reveal on the selected local pairs. The 209 bank memberships are not claims of independent observations. All binary transverse cuts 1,2,…,M tested; 15,497 paid hex-descendant checks; 7,808 stored signed transitions. Most of the finite tested scales have M>L, so the asymptotic polynomial-aperture window has **not** been numerically validated at large B; CT-3 is a proven scale inequality. These numbers establish neither normality nor a bound uniform in B.

Explicit primary-stage witness from B=128's bank: p=521, order 65, (a,b)=(66,131) in the first window starting at 66; second birth at 131. (ρ_S(a),ρ_S(b))=(4,4) while (ρ_C(a),ρ_C(b))=(0,520). W_p=517 mod 521. This is a rational primary-stage witness with lag 65, not asserted to be a same-word paid local pair. On the B=4096 holdout alone, every one of the 200 selected scalar-equivalent pairs differs in the full transverse word; precisely 45 pair-prime cross-birth rank incidences but zero new reveal charge.

Hostile controls (M=16, L=64, H=2, four cells):
- balanced scalar fixture: F_0=3/4; terminal long joint charge=0; all 384 paid scalar collisions hidden in nonzero transverse cosets.
- scalar locked / transverse cycling: F_0=1891/128, 7180 of 7564 scalar pairs in nonzero transverse differences; full joint long charge 12 while full joint floor and exact debts remain. A geometrical splitting alone is no scalar dispersion.
- fully locked diagonal: F_0=1891/128; terminal F_d=1891/8; pressure concentrated in zero coset.
- seeded random array, seam-straddling control, p=17 reflected birth mutation, omitted seam mutation: all specified assertions passed. These are calibrations, not mathematical source witnesses.

Independent persisted replay: `python validate.py`, exit 0; 7808 transitions in five epochs, exact signed impulse-to-cut reconstruction, Euclidean floor/remainders, coset-pressure identities, stored Haar increments and bank bounds. It does not independently reproduce the full source computation or mathematically prove the asymptotic bound. The full source is reconstructible from literal pole table + original zero + signed tape and cut passports, so the compact tape does not need to duplicate every huge rational numerator. Receipt retains exact endpoint passports, per-level charge/debt and score enclosures, all nonzero coset allocations, prime bank, and rank/extra-reveal counts. No full Git checkout or suite/Lean validation; no push.

The manuscript proves the deterministic rank-volume completion multiplier; its finite numerical transport was not separately tested in this round. Prior CS-04 supplies the native tail inequality. No implication of the finite experiments toward a universal selected claim is accepted.
