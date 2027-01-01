# PRINCIPIA INCIDIENTIAE TRANSVERSALIS
## Native projective return decoding, two-stage divisor shear, and angular incidence packing
2027-01-01 · Leah / SUCC · private local research packet · no repository mutation

**Verdict:** a genuine arithmetic and incidence proof step, a quantitative but fine-scale angular packing theorem, and a strong calibrated obstruction to extrapolating it to polynomial-scale RO-R. The two primary stages in CT-04 share a previously unexploited universal slope. One fixed *unimodular* shear separates the prime bank into a before/after denominator partition; its bank-overflow equation is exact and signed. A nonzero angular chord's projective direction decodes both chronological stages and, across a birth, the causal lag modulo the corresponding order. At local RO lags a mixed-stage ray determines one lag and one pair of time panels; its exact displacement recovers both endpoints modulo that order. This gives a native direction-and-radius incidence packing bound and a fine-angle/area separation estimate from the actual local force conductor. However, a whole-epoch two-lane wrong-entry control on the historical conductor grid preserves the literal future forces, signed Gamma, all primary-stage marks, and the new incidence laws while packing the entire angular orbit into one scalar and transverse word. **RO-R and OT-08 remain OPEN.** The actual original-zero entry must enter the missing coarse-scale angular packing argument.

## 0. Read-only provenance and dependency cut

- Local parent [PRINCIPIA COERCIVITATIS TRANSVERSALIS] (CT-01–05): exact signed C/D lane, low-bit transverse Haar pressure, conditional rank-volume, second prime birth, rank budget. The local packet's full claims and receipt are separate from repo integration. Its CT-G remains open.
- [OPERATION TALISMAN](https://github.com/femboy2112/SUCC/blob/26a90e349cb55ce73a2519c506edc743ce0b156f/research/2026-12-28/operation_talisman/MANUSCRIPT.md), OT-01–08: simultaneous bank complement quotient, exact overflow, good primes, first windows and entropy bridge. [Campaign](https://github.com/femboy2112/SUCC/blob/26a90e349cb55ce73a2519c506edc743ce0b156f/docs/ascensio/OPERATION_TALISMAN.md) gives RO/EC/RL states and prior no-go controls. We fetched its manuscript read-only this turn; no new Git checkout, branch mutation, commit or push.
- [ELLIPTICA SPECTRALIS](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md), §8: authentic signed two-atom forcing and analytic boundary constants. [LAG_LADDER](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/research/2026-12-19/principia_elliptica_spectralis/LAG_LADDER.md), LL-02: tail-difference inequalities; finite-history wrong seed barriers.
- [COERCIVITATIS SELECTORIS](https://github.com/femboy2112/SUCC/blob/f1bcf0c01db73cfce814f8a2478cc1d9a63408fd/research/2026-12-30/principia_coercivitatis_selectoris/MANUSCRIPT.md), CS-03/04 rank-volume; [RIEMANN–ZAPPA](https://github.com/femboy2112/SUCC/blob/582d76ded6d237a83932aa93ec66cc32767d8e7a/research/2026-12-30/principia_functionis_riemann_zappa/MANUSCRIPT.md), RZ-03–06 long-pair gate.
- Original-zero proof route: signed atom compiler → native RZ/RO source → CT anisotropic Haar with paid short debt → **selected angular return upper bound (OPEN)** → RO-R → inherited CC/RC/CP → OT-08 and prescribed entropy implication. Not a proof of π normality, RH, Collatz or physical ER=EPR.

We use B for dyadic epoch, J for a complete chronological cell of length L, M=16^h for scalar word aperture, H=O(log B) short-lag mask, K=2^r for transverse refinement; on RO atlas L≈B^(9/20), M≈B^(2/5). A paid pair means a<b in the same J and b−a>H. The *geometric* prefix tag at K used here differs from CT's low-bit transverse tag. This choice is declared and proved compatible with the Haar bound; neither tag is an independent source.

## IT-01 — One universal causal shear for the entire prime bank (proved)

Retain U_n=S_n and A_n=C-lane, C'_n=D-lane; U=A+C'. Original zero, U_n=16U_(n−1)+r(n), A_n=16A_(n−1)+f_C(n). Authentic atoms after multiplication by 16 indexed at denominators 8n−7+m:
```
m      0   1  2   3   4    5    6    7
C      0  -2  0  -1   0  -1/2  0  -1/4
D      4   2  0  -1  -1  -1/2  0   1/4
sum    4   0  0  -2  -1   -1    0    0
```
For every prime p=8u+1≥17 on its first window [u+1,4u], scalar primary birth at u+1 gives ρ_S=4·16^(n-u-1); reflected birth at b_p=2u+1 gives ρ_A=−16^(n-2u-1) thereafter and zero before. As in CT, ρ_Y=[pY]_p means reduction of a p-integral rational. Since 8 divides p−1, the field has a primitive eighth root ζ, and (ζ+ζ^(−1))²=2 because ζ²+ζ^(−2)=0. Thus 2 is a square, and
```
16^u=2^((p−1)/2)=1 mod p.
```
This is the missing relation: the CT post-birth slope is not some general p-dependent coefficient but exactly −1/4 for every prime in the bank. Define the global shear
```
V_n = U_n + 4 A_n,         (U,A) → (V,A),  det=1.
```
The scalar U is recovered as V−4A; this is integer unimodular, not the non-unimodular (U,V) chart. The native scalar RZ conductor remains its own odd conductor; do not interchange it with the common two-lane conductor introduced below.

On the first window:
```
             before b_p             at/after b_p
ρ_U          s_p                    s_p
ρ_A          0                      −s_p/4
ρ_V          s_p                    0
s_p(n)=4·16^(n−u−1) mod p ≠0.                         (IT-1)
```
Before b_p the A-coordinate is p-integral, V has reduced denominator divisible by p; after b_p this reverses. The second birth *removes* p from V's reduced denominator, while its historical conductor persists. These are exact p-primary cancellations, not a statement about real smallness of V, joint equidistribution, or p-rational elliptic torsion. Analytic completed V boundary is π/16−log(2)/2, so its scalar orbit corresponds to π−8 log(2) after aligning the radix shift. This is not asserted normal.

### Bank partition and signed Gamma quotient

Fix a bank P of such primes with first windows containing the clock interval under study; let Q=∏p and let D be a common historical conductor for U and A up through its final clock (lcm of both reduced forcing denominators). Then v_p(D)=1 for bank primes and Q|D. Let P_-(n) be the product of not-yet-reflected-born primes, P_+(n) the born product; P_-P_+=Q. Set Z_Y=D Y for Y=U,A,V, and its exact Euclidean chart
```
Z_Y(n)=Q z*_Y(n)+b_Y(n), 0≤b_Y<Q,
z*_Y=(D/Q)w_Y+c_Y,       0≤c_Y<D/Q.
```
Here w_Y=floor(Y). IT-1 gives P_-|Z_A, P_+|Z_V, and the corresponding divisibilities of b. In particular
```
den(A_n) | D/P_-(n),     den(V_n) | D/P_+(n).          (IT-2)
```
Both denominators together have upper product D²/Q, compared to D² for an unconstrained pair. This is an exact finite arithmetic reduction, still potentially exponential.

At each interior step n−1→n, g_A(n)=−Σ_(p:b_p=n)D/p, g_U=0, g_V=4g_A. All other primary poles absent inside common first window. The vector f_Y(n)=(D times true force − g_Y)/Q is an integer, signed. Thus
```
b_Y(n) = [16 b_Y(n−1)+g_Y(n)]_Q,
κ_Y(n) = floor((16 b_Y(n−1)+g_Y(n))/Q),
z*_Y(n)=16 z*_Y(n−1)+f_Y(n)+κ_Y(n).                   (IT-3)
```
Retain the signed κ, b, z*, windings, common D and force. The κ can be **negative** at a transverse birth: the old scalar 0,...,15 digit bound does not apply to this chart. No bank prime withdrawn twice; the bank low rail belongs to the same history for both coordinates. Equivalently CRT says b_A=λ_n b_U mod Q, with λ_n≡0 before, −1/4 afterwards at each p; b_V=(1+4λ_n)b_U mod Q. The time-dependent projector belongs to the marked chronology, not a prescribed time-invariant observer. IT-3 restores the carry across its jump. Direct signed impulse replay is in the executable receipt.

For direction experiments we use an expanded **read-only arithmetic comparison bank**, all good p≡1 mod8 in [4B+1,8B−7], with ord_p(16)>sqrt(p)/log p. Every first window contains [B,2B). The actual Talisman X=4B bank [4B,5B] is a sub-bank; no replacement of its prescribed entropy gate or claim of extra independent prime budgets. The larger bank exposes more second births in the epoch. Filter for the local direction decoder to active primes with ord_p(16)≥L. For all sufficiently large B good-prime order bound already guarantees this; finite results retain the filter. No claim about the existence of primes in every L-sized short interval.

## IT-02 — Projective return decoder and the mixed angular line law (proved)

Take any two occurrences a<b in a common first window, with angular lifts x_n={U_n}, y_n={A_n}. Let d=(Δx,Δy)=(x_b−x_a,y_b−y_a). In (V,A) coordinates the chord is (Δv,Δy)=(Δx+4Δy,Δy). These are **marked angular lifts**; adding an integer to a single lift may change the real direction, not its primary residue. For return cells the lifts will be the same half-open rectangle convention; across a torus seam any other prescribed integral lifts must be retained separately. Use integer vector w=D d, and write w=g e with sign allowed, e primitive up to a common orientation. Its sheared vector is (e_V,e_A)=(e_U+4e_A,e_A).

For lag ℓ=b−a and a bank p, write s_a=ρ_U(a), s_b=16^ℓ s_a. Primary chord coordinates in the sheared chart are:
```
both before:    (s_b−s_a, 0)
both after:     (0, −(s_b−s_a)/4)
cross birth:    (−s_a, −s_b/4).                        (IT-4)
```
Scale by (D/p) when using integer numerator w mod p. For a cross birth both coordinates are units, regardless of scalar resonance. Its projective ray obeys
```
           4 e_A / e_V = 16^ℓ mod p.                  (IT-5)
```
Here p∤g in the cross case, so primitive reduction is valid. On a same-side stage, if l_p=ord_p(16) divides ℓ, both chord residues vanish, and discarding content g would create a fake primary direction. At local active primes and lags <L≤l_p this never occurs. The direction decoder requires a nonempty active bank; no such claim is made when it is empty. Thus exact *ray direction measured in the angular lift* now decodes the stage of the arithmetic pair at every active p:
```
e_A=0       -> both before
e_V=0       -> both after
neither 0   -> crossing, and recover ℓ from 4 e_A/e_V.
```
Times need not be supplied to decode the signature, only the fixed marked cell, conductor and bank. Over a cell sort birth dates, partition into successive **stage panels** I_0,I_1,... (ignore empty intervals; retain actual clock IDs). The symbol string ordered by birth date is after, then cross, then before. Hence the ray recovers both panel indices i≤j, and for i<j any crossed active p decodes the unique lag 1≤ℓ<L. For p whose birth is outside J the stage is fixed by the cell, not an additional probe. This is **an injective lag decoder on the mixed subset of rays**, not that every lag has only one ray. It applies equally to actual and changed-entry histories provided they have the same primary marks.

Even stronger: if the mixed chord's exact displacement vector w (rather than only e) is known, IT-4 recovers both s_a and s_b modulo a crossed p (divide by D/p), and within J each s_n is distinct because L≤l_p. Hence both chronological endpoints are unique. Distinct mixed chords within J cannot share the exact displacement, even if measured at different scalar bins or transverse classes. The whole vector, not just its norm, is necessary.

For a<b<c in J spanning a birth of an active p, the affine determinant of the three angular points, reduced as the determinant of common-denominator integer residues, is nonzero modulo p. In (V,A) coordinates after removing the invertible scale (D/p)², it equals
```
 (s_b−s_a)(−s_c/4)                  if a,b before and c after,
 s_a(s_c−s_b)/4                    if a before and b,c after.
```
The determinants use columns (b−a,c−a) in (V,A) orientation. Both signs are retained. Both same-stage differences are nonzero because their nonzero lags are <l_p. Thus any exact real affine line through two points in different panels contains **no third event in the cell**. Mixed pairs give pairwise distinct affine lines, though distinct parallel lines are possible.

### Global OT extension, without a false independence assumption

For a global first window, carry the content of w at each bank p (whether p|g at minimum), never use primitive projective reduction at dark primes. If p|g, the pair is same-side and l_p|ℓ; no stage orientation can be recovered from that coordinate alone. At a certified cross prime, IT-5 gives an individual residue class of ℓ mod l_p. Joint congruences are on the same lag; combining them yields at most one class modulo lcm of crossed orders, not their product. Similarly the exact displacement identifies both endpoint times modulo each crossed order. One global lag class can contain O(N/lcm+1) possible lag values, not necessarily one. The local order regime is a rigorous specialization. For a fixed marked ray with a nonempty crossed set let d_o=lcm of those orders, λ the compatible lag residue, and let A_ℓ be the deterministic set of starts in I with endpoint a+ℓ in I, satisfying the recorded before/after/cross labels (and resonant zeros). Its global angular-return multiplicity is bounded by Σ_{1≤ℓ<N, ℓ≡λ mod d_o}|A_ℓ|. For a fixed exact displacement the endpoints additionally occupy two single residue classes mod d_o, giving the simpler cap (1+floor((N−1)/d_o))² before the stage and bin filters. These are finite packing upper bounds on *marked incidence classes*, not a bound on the number of such classes. This constrains incidence without assuming the global OT entropy bound and is not already an upper bound on its scalar returns.

## IT-03 — Real angular rectangle and radial/temporal packing law (proved)

Use angular prefix tags τ_r(n)=floor(K y_n), K=2^r. Unlike the parent CT low-bit tag, this is a real connected angular interval, so equality of s=floor(M x) and τ gives a rectangle of widths 1/M and 1/K in the declared fundamental domain. For each J,s,τ count N; define G_r by full ordered pairs normalized MK/(BL), F_r by paid forward pairs times 2MK/(BL), E_r by exact diagonals and ordered short pairs. These prefix tags refine by children 2τ and 2τ+1. The same CT square identity applies:
```
G_(r+1)−G_r = MK/(BL) Σ (N_0−N_1)^2 ≥0.
G_r=F_r+E_r, 0≤E_r≤MK(2H+1)/L,
F_B ≤ F_r+E_r−E_0.                                   (IT-6)
```
This is a different, declared connected transverse aperture, using the same source. All pairs in one rectangle have |w_U|<D/M, |w_A|<D/K. Only the paid pair mask contributes to F_r; positivity is applied to the full square counts.

For an observed mixed primitive direction e in J, IT-02 decodes panels i<j and lag ℓ. Independently of angular multiplicities, time capacity is
```
T_J(e)=#(I_i ∩ (I_j−ℓ)), if ℓ>H; else 0.
```
Its possible signed integer radial multipliers g satisfy
```
|g| max(M|e_U|,K|e_A|)<D.
R_J(e)=2 floor((D−1)/max(M|e_U|,K|e_A|)).
```
Integers g cannot be reused by distinct mixed chords with direction e, because exact displacement recovers endpoints in the active bank. Thus the number of paid angular returns with this direction is bounded by
```
n_J(e) ≤ min(T_J(e), R_J(e)).                         (IT-7)
```
This bound doesn't require taking F_r as a potential. T_J uses decoded lag and preset birth panels, R_J uses the primitive vector size and fixed conductor. It can be strictly smaller than the crude all-lags capacity or total cell length. In particular T_J≤min(|I_i|,|I_j|), and a line rather than a projective direction has at most one cross-panel pair by IT-02.

Let S_J count same-panel paid rectangular returns; let ℛ_J be the distinct mixed return rays. Then the native pressure satisfies
```
F_B ≤ (2MK/(BL)) Σ_J [S_J+Σ_(e∈ℛ_J) min(T_J(e),R_J(e))]
      + E_r−E_0.                                     (IT-8)
```
This is the directional incidence packing law. It is not a closure: an upper bound on the number/radial density of admitted rays and same-panel returns is still necessary, and ℛ_J is presently measured via actual chords. Treating its measured cardinality as an independent uniform bound would be circular. A possible non-circular lamp is to generate admissible narrow angular directions from the signed chronological quotient without enumerating target collisions, bound their total decoded capacities, then separately bound the same-stage part. The next section quantifies why a plain rational lattice estimate fails.

## IT-04 — Local Gamma area bound, and the actual scale gap (proved)

Besides D fix D_J=lcm of the reduced denominators of both literal forces along the interior of J, the left-endpoint forcing not included. D_J|D. In either of the angular charts (U,A) or (V,A) any integer-translated lifts satisfy
```
y_n = 16^(n−a0) y_a0 + h_n/D_J,  h_n ∈ Z²,
```
where a0 is J's left endpoint and h includes all chronological floor/winding carries. Differences of lifts are therefore integer multiples of one left vector plus lattice increments; det of two chords has no left-vector squared term. Expanding bilinearly shows
```
     D D_J · det(d_1,d_2) ∈ Z.                       (IT-9)
```
The mixed terms have denominator DD_J, the force-only term D_J² divides DD_J, and the pure anchor term vanishes. This improves the generic D² determinant grid using actual local Gamma, even for chords not sharing a start. It holds for the actual original-zero history and also other rational left entries with denominator dividing historical D. Nonparallel chords have |det|≥1/(DD_J).

For returns contained in angular rectangles, scale d by diag(M,K). Then lengths ≤sqrt(2), and if two rays are distinct,
```
 |sin θ| ≥ MK/(2 D D_J)                              (IT-10)
```
for the projective angle θ. Separation is real and exact but its guaranteed size is very small. A circle of projective directions of length π has at most floor(π/arcsin(MK/(2DD_J))) such rays when the threshold is ≤1 (cap at least 1 for degenerate case); if larger than 1 no two distinct directions can exist. This estimate uses only integer area and elementary circle packing.

If a rectangular group contains m≥3 events in multiple active panels, points are distinct and not all collinear by IT-02. Triangulate their convex hull using all points, including any collinear boundary points, by starting with the hull extreme vertices and inserting remaining points (subdivide a containing triangle or edge). This produces ≥m−2 nondegenerate triangles inside the rectangle. Each has area at least 1/(2DD_J), and the rectangle area is 1/(MK). Therefore
```
m ≤ 2+2 D D_J/(MK).                                   (IT-11)
```
For an all-collinear same-panel group IT-11 is not a consequence of that triangulation; the case must be kept. IT-11 is a genuine Archimedean return-packing inequality rather than merely a primary denominator lower bound, but **not at the needed scale**. D is exponentially large (an explicit lower bound below); D_J≤product of the O(L) literal pole factors up to fixed powers of 2, log D_J=O(L log B). Even though this is much smaller than another D, DD_J/(MK) remains astronomically bigger than L on RO atlas. The bound alone cannot establish RO-R. A nonzero mod-p determinant or discrete ray difference does not establish macroscopic angular transversality.

## IT-05 — Matched whole-epoch wrong-entry lock: a decisive obstruction (proved)

This is a deliberately **non-native entry** comparison, not π arithmetic with original zero. The purpose is to falsify the proposed inference from the new rank/area/carry facts to selected coarse return dispersion. It is stronger than a scalar-only lock: the full two-lane geometry, genuine future signed forces, current historical grid, and every marked bank residue survive together.

Write authentic completed lifts as U_n+T_S(n) and A_n+T_A(n) with positive scalar tail T_S, negative reflected tail T_A. They obey exact pure multiplication by 16. The kernels in ES imply
```
1/[4(8n+1)(8n+2)] ≤ T_S(n) ≤ 1/[(8n+1)(8n+2)],
1/[8(8n+2)] ≤ −T_A(n) ≤ 1/[4(8n+2)].
```
Here R_S=(1−x)H with 1/4≤H≤1, and −R_C=x/[4(2−x²)] lies between x/8 and x/4. Thus T_S≈B^−2, −T_A≈B^−1 on the epoch.

Define an explicit old conductor divisor
```
G_old = ∏_(11≤q≤4B−1, q prime) q.
```
For every such q, the historical C force denominator already contains q by time B: the four reflected denominators after reduction of the even multiples are 4n−3,...,4n, with dyadic unit coefficients; at its first q occurrence no other lane in that force can cancel q. For scalar force, if q≡1,5 mod8 the pole q occurs in an odd denominator lane by B; if q≡3,7 mod8 the pole 2q≡6 mod8 occurs in 8n−2 by B. Since q≥11, no other denominator in that same force is divisible by q. Thus q divides both historical conductors at B. Consequently G_old divides their gcd at B, and is coprime to every bank prime p≥4B+1. By the classical PNT (the stronger PNT-AP is already an explicit input in pinned OT-07), log G_old ~4B. In particular G_old/16^B grows exponentially because 4>log16. The finite form below uses only the explicit tested primorial; no prime distribution assumption is needed for the finite counterexamples.

Choose independent signed shifts e_U,e_A on the grid 1/G_old at clock B so that the completed entry in each coordinate is within 1/(2G_old) of an integer (nearest grid shift of its completed phase). For executable construction no π/log oracle is required: compute the tail by a finite rational geometric sum through m=B+ceil(8 log_16 B)+4, with grid 16^m and outward rounding (|force|<1 for n≥B≥64 by the literal poles). The resulting additional entry error is ≤(m+2)/16^m. Evolve the comparison on the whole epoch by the literal forces:
```
U'_n=U_n+16^(n−B)e_U,
A'_n=A_n+16^(n−B)e_A,
C'_comp(n)=U'_n−A'_n.
```
Then one fixed grid entry edit survives *every interior Gamma step*, without resetting any cell or forcing. Since bank primes are coprime to G_old, all ρ_U,ρ_A,ρ_V and therefore full two-stage determinant marks, bank low remainders, signed overflow at the births and projective direction formulas are exactly preserved. The alternative retains its **own** signed winding and seam impulses, not arbitrary copied high carries. Before B it is not asserted to have the original-zero history. Historical divisibility at B, rather than equality of the original left numerator, is all that is retained.

At every n=B,...,2B−1, the completed error in either coordinate is bounded by
```
ε_B=16^(B−1)[1/(2G_old)+(m+2)/16^m]=o(B^−3).
```
So U'_n mod 1 lies at 1−T_S(n)+tiny error, A'_n mod 1 lies at −T_A(n)+tiny error. For all sufficiently large B scalar word M−1 and reflected full M-word 0 occur at every clock, since M≈B^.4 and tails are smaller than 1/M. Every paid pair returns in that same angular rectangle (any K≤M), giving
```
F'_B=M (L−H−1)(L−H)/L² ∼ M,
F'_(r,geo)=K F'_B.                                    (IT-12)
```
Thus any claim that the new prime-stage incidence plus *literal future forcing, historical conductor, and local carries* forces subpower angular pressure is false even on a whole epoch. This is not evidence against π normality: it changes the original anchor. It is a particularly strong discriminator for the remaining selected dependency.

The direction separation is compatible with extreme angular cone concentration too. On this comparison, for a<b in the epoch the scalar chord is T_S(a)−T_S(b)+small error, and the reflected chord is −[−T_A(a)+T_A(b)]+small error. LL-02 and the exact positive integral kernels give
```
T_S(a)−T_S(b) ≥ 4ℓ/(16B+10)^3,
T_S(a)−T_S(b) ≤ 16ℓ/[(8B+1)(8B+2)(8B+3)],
−T_A(a)+T_A(b) ≥ ℓ/(16B+10)^2.
```
For the last inequality, use −R_C≥x/8 and 1−x^8≥8x^7(1−x) and integrate at each adjacent step. The total error is o(B^−3) uniformly, whereas each ℓ≥1. Therefore for sufficiently large B every chord has Δx>0, Δy<0, |Δx/Δy|≤32/B (constant deliberately loose). A single shrinking real cone can contain very many distinct prime-separated exact directions. This quantifies the mismatch: universal modular phase slope, rank, or nonparallelism cannot supply an Archimedean direction-density bound at polynomial width on its own.

## IT-06 — Causal renewal packing: split new return runs from their persistence (proved)

The incidence decoder prices exact angular rays; a separate Gamma estimate constrains *runs* of coarse returns across overlapping time cuts rather than assuming such cuts independent. Write completed scalar/reflected orbits X_n=U_n+T_S(n), Y_n=A_n+T_A(n) with exact X_(n+1)=16X_n, Y_(n+1)=16Y_n. Let
```
w_S = 1/M + 16L/[(8B+1)(8B+2)(8B+3)],
w_A = 1/K + 2L/[(8B+2)(8B+3)].
```
The scalar bound is the parent CS-04 tail drift, and the reflected one follows from −R_C≤x/4, 1−x^8≤8(1−x), integral telescoping. Any raw rectangular return implies both ||X_b−X_a||≤w_S and ||Y_b−Y_a||≤w_A (circle distance). This is one-way: the proximity test may include seam-crossing, unequal bins; no seam dropped and no false same-word equality asserted.

At each fixed lag ℓ>H and fixed cell J, define a hit at integer start a if both completed proximity tests hold; keep endpoints inside J. If max(w_S,w_A)<1/17 then whenever two consecutive hits occur, each centered lift of the two phase differences must multiply by 16 without winding: integer difference between 16 times old and new representatives has absolute value ≤17w<1, so is zero. Thus j+1 consecutive hits force the initial differences into the thinner rectangle (w_S 16^−j,w_A 16^−j). More generally two hits s offsets apart with (16^s+1)max(w_S,w_A)<1 force every intervening hit; same argument with 16^s and monotonic absolute representatives. The maximum such s gives a deterministic minimum separation of distinct runs. Neither assertion excludes isolated returns. It uses the exact completed orbit, while the one-way implication above handles raw carries.

Let R be the total number of maximal consecutive hit runs across all lag lines in the complete disjoint chronological cells, and Q_j the count of eligible starts obeying the two *thin* proximity tests with widths divided by 16^j. If a run has length t, at most min(j,t) starts have fewer than j future hits inside the run, and the remaining (t−j)_+ satisfy the thin tests. Counting each occurrence on each actual lag line once,
```
# paid rectangular raw returns ≤ j R + Q_j,   j≥1.     (IT-13)
```
No overlaps are charged independently: the run partition is exact and finite at each lag, and Q_j may be a superset. This yields a new two-budget *sufficient route*; R can be tested as the innovation count, separately from high-precision persistence.

For M'=16^j M, K'=16^j K, let G'_j be full normalized ordered occupancy-square energy of the completed orbit at that aperture (same chronological cells). On the declared polynomial scales, M w_S<2, K w_A<2 eventually. Thin proximity then places the two completed high-resolution bin labels at cyclic coordinate distances at most 2. Summing over at most 25 neighboring bin shifts, Cauchy gives sum of products of counts for any shift ≤sum squares. The symmetric ordered proximity count includes all paid pairs and possible extra terms, so
```
2 MK Q_j/(BL) ≤ 25 ·16^(−2j) G'_j.
F_B ≤ 2MK j R/(BL) + 25 ·16^(−2j) G'_j + E_r−E_0.    (IT-14)
```
This argument does not assume positivity for a masked lag spectrum. It partitions low-resolution returns by genuine chronology and bounds the surviving term through an independently refinable squared census at higher resolution; the prefactor is explicit. Choose K below the CT aperture edge and j growing sufficiently slowly that MK16^(2j)(2H+1)/L is subpower, if using the high-resolution full score rather than trying to subtract its diagonal. The candidate sufficient requirement is 2MK j R/(BL)=B^o(1) and 16^(−2j)G'_j=B^o(1); neither selected bound is proved here. The deterministic spacing of run starts gives only O(BL/log K) globally, much too many. The same-force dual lock has few runs but enormous persistence, so bounding run count alone fails. The explicit recurrence comparisons and countermodel prevent mistaking the certificate for the missing selected theorem.

## IT-07 — Next load-bearing edge and falsification protocol

The finite pressure lemma IT-8 disaggregates the missing estimate into same-stage returns plus admissible mixed direction capacities. Unlike re-labeling collisions it includes a certified direction-to-time decoder, radial capacity and precise area lower bound. Those constraints are genuine, but do not bound the *number* of rays accessible to one actual original-zero trajectory. The time-panel partition may also have long gaps and cannot be treated as uniformly fine from the PNT alone. No prime product, entropy addition or physical observer analogy closes that gap.

A source-sensitive next attack must include the **actual original-zero complementary high quotient** at the left cut (not merely membership in its admitted grid), carry over many chronological cuts without rechoosing seeds, and produce a polynomial-scale estimate on these ray capacities or the independent CT rank-volume. Need to either rule out angular concentration in allowed directions with the selected source numerator, or bound its exceptional occurrence mass at the prescribed OT scale. As a practical non-circular discriminator, compare selected return-cylinder incidence with the constructed same-force whole-epoch two-coordinate lock that passes all IT-1–5 primary and direction tests. A valid next estimate must explicitly distinguish their anchors or global history; if it does not, IT-12 refutes it.

### Status and replay
`python probe.py` uses only standard-library exact integers and fractions, checked outward rational log bounds for order-filter membership, independent residue formula tests, exact prefix rectangular Haar accounting and explicit signed bank-overflow tape. It also replays the full zero-origin source and alternate-entry source, projective decoder and radial capacity, mixed triangles and area integer divisibility. Independent replay: python validate.py; field multiplicity calibration: python calibrate.py. See VALIDATION.md, CLAIMS.md, HANDOFF.md, HOLE_CONTRACT.md, receipt.json, renewal_receipt.json, calibration_receipt.json, carry_tape.json.gz and SHA256SUMS. No full repo or Lean suite executed. No external publication authorized.

---

# Local validation — completed scope

Completed exact runs at B=128,256,512,1024,2048; B=256 is a fresh epoch not used in parent CT, B=2048 larger incidence holdout. The B=4096 exhaustive attempt was stopped before completion because full two-lane direction enumeration was expensive. No B=4096 result is reported; optional `python probe.py --extended` includes it. All five completed epoch receipts were retained, then independently replayed. No repo suite/Lean compilation.

`python probe.py` (default five epochs; equivalent recorded separate runs) and `python validate.py`: standard library, integer common-conductor state, literal full signed source, exact old-conductor offsets, independent pole-table replay. Good-prime criterion evaluated using 24-term rational outward enclosures of log, no unresolved prime classification. Exact field labels checked at every visited clock for original and matched alternative; no statistical prime independence. Local direction bank filters order≥L; K=4 for the rectangle diagnostic, K=32 for the separate renewal diagnostic. These fixed small tags do not test the asymptotically moving aperture, proven only as a scale inequality in CT/IT. Integer ray normalization, content, signed carry, full pair IDs, and checkpoint windings preserved; receipt vectors reconstructible from exact source and carry tape.

| B | L | M | direction-active primes | original scalar paid pairs | original rectangular pairs | original mixed pairs | locked rectangular pairs | locked mixed pairs | locked mixed triangle checks |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 128 | 8 | 16 | 18 | 21 | 10 | 3 | 336 | 156 | 18 |
| 256 | 8 | 256 | 31 | 2 | 0 | 0 | 480 | 236 | 31 |
| 512 | 16 | 256 | 63 | 4 | 0 | 0 | 2912 | 1929 | 63 |
| 1024 | 16 | 256 | 115 | 20 | 4 | 1 | 5824 | 3363 | 115 |
| 2048 | 16 | 256 | 216 | 37 | 7 | 4 | 11648 | 6528 | 216 |
| Total | | | | 84 | 21 | 8 | 21200 | 12212 | 443 |

Every one of the 21 original rectangular return rays and 21,200 locked rectangular return rays passed independent direction-to-panel/lag decoding. The 8 original mixed directions and 12,212 locked mixed directions were all distinct *within their cells* in this run; multiplicity one is not a universal theorem. 16,181 locked mixed pair-prime projective incidences checked; 443 mixed nonzero triangles verified in locked rectangles, including exact DD_J determinant divisibility. The actual data did not contain any mixed triple in one tested rectangle; therefore no direct original-history mixed triangle check claimed. The lock and field calibration are appropriate positive controls for such triples. There were 603,136 per-clock/per-prime checks of the actual source formula, each additionally compared with its matched lock residue, and 888 negative bank overflow values. 3,963 signed transitions persisted and replayed with original entry and alternative entry, including raw sums, C/D word impulses and seam. No resets between cells within an epoch. The different comparison offset at each epoch is explicit and is not a global single alternative zero-origin sequence.

Actual source witness B=2048: p=8297, birth b_p=2075, clocks a=2073 and b=2076 (lag 3, both paid in the same L=16 cell). Native M=256 scalar word 188 at both ends, K=4 transverse prefix tag 0 at both ends. Primary (U,A) residues are (5056,0) and (64,8281), respectively. The primitive sheared chord coordinates (e_V,e_A) mod p are (3496,3897); 4 e_A/e_V=4096=16³ mod 8297. Thus a real original-source mixed angular return is explicitly lag-decoded by IT-5, not just a synthetic stage witness.

## Hostile and calibration outcomes

All exact old grid primes were admitted in both historical conductors at B. Their products had bit lengths 695, 1412, 2857, 5803, 11627, versus 4B bits required to absorb a full epoch's radix expansion (512, 1024, 2048, 4096, 8192), before polynomial margin. This is not a claim of independently generated bank phases. The alternative uses the same bank low rail and same signed future forcing. Every one of its 21,200 paid pairs lands in joint scalar/reflected lock and passes the explicit real cone bound. Original F_B at these epochs: 21/32, 1/2, 1/4, 5/8, 37/64. Wrong-entry F_B: 21/2, 120, 182, 182, 182, respectively. These large locked charges arise despite exact ray distinction and second-birth rank. True requirement original-zero distinction remains unproved.

`python calibrate.py`: a deliberately field-label-only finite fixture constructs two parallel, unequal mixed chords on distinct lines with one lag. This tests multiplicity >1 so the observed multiplicity-one is not promoted. Erased reflected component and different-lag mutation rejected. The fixture does not claim literal future source force.

## Independent temporal renewal probe

`python validate.py` independently reconstructs the common-grid source from alternate literal coefficient expression, verifies every interior signed low bank overflow and full integer word/seam carry, then tests IT-13/14 at B=256,512 and K=32 with separate high-precision completed tail enclosures, no digit oracle. Each proximity comparison either resolves by exact rational enclosure or fails the script. For high-resolution full square counts, ambiguous bin labels would be conservatively duplicated (upper bounds), not assigned arbitrarily; observed comparisons and bin classifications were resolved. j=1,2,3 thinner-cylinder budgets.

| B | history | raw returns | completed proximity hits | runs | max run | thin counts j=1,2,3 |
|---:|---|---:|---:|---:|---:|---|
| 256 | actual | 0 | 0 | 0 | 0 | 0,0,0 |
| 256 | lock | 480 | 480 | 160 | 5 | 480,480,480 |
| 512 | actual | 0 | 2 | 2 | 1 | 0,0,0 |
| 512 | lock | 2912 | 2912 | 416 | 13 | 2912,2912,2912 |

The two proximity hits at B=512 but zero raw joint returns explicitly demonstrate the one-way seam-safe comparison. The lock maintains all thin hits while the original finite sample does not; that is a finite discriminator, not a proof of an eventual decay rate. The selected innovation and persistence bounds remain OPEN. No claim that the formal finite calculations prove the downstream infinite statement.
