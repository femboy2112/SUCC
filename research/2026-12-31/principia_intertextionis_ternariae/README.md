# PRINCIPIA INTERTEXTIONIS TERNARIAE

## Constructive ternary Borwein forms and the two-place Gamma carry intertwiner

2026-12-31 · exact additive child of #1236
(54289b559ad756175ef29a984abbe7fcb75b71eb).
Use the primal J*0 positive odd rail, Gamma, the three-place
origin geodesic, CB terminal coefficient and ET inverse spectrum.
No forward orbit in construction. Native checks only after choice.
This is a finite constructive certificate system, not a proof of Collatz.

### IT-01 — Every source has a finite ternary Borwein form

Write the odd J*0 atom x=2z+1, z≥0; even sources have a finite
initial dyadic normalization. Let z have little-endian trits a_i,
and write ζ(z)=Σ a_i/3^(i+1) (trailing zero trits harmless).
At depth d, let ρ=z mod 3^d, ℓ=ζ(ρ), λ=3^(-d).
For a probe w≥0 let η=ζ(w), ε=3^(-max(d,tritdepth(w))).
The paid grid includes both endpoints. Define positive widths

    ω_i = ε(3^(-i)−3^(-i-1)), 0≤i<d,
    ω_d = ε3^(-d).

Their total width is ε, including the last residual width.
With S(t)=sin(πt)/(πt), S(0)=1, define the phaseful selector

    B_h = h ∫_R exp(2πit[η+ε/2−ℓ−h/2])
                  S(ht) Π_{i=0}^d S(ω_i t) dt.

By Fourier inversion this is the mass of the convolution of
uniform densities of widths ω_i supported on [η,η+ε], inside
[ℓ,ℓ+h]. It is absolutely integrable (at least two sinc factors);
boundary points have zero mass. For h=λ or ε, grid alignment
means the support is entirely inside or entirely outside.
Consequently

    B_λ = 1[w ≡ ρ mod 3^d],
    B_ε = 1[w = ρ].

At full depth of z (depth zero allowed for z=0) the latter
is the atom selector of z itself. The integer is encoded by
phase and nested scale, not by the scalar integral value 1.
For z=13 (x=27) the trits are 111, ℓ=13/27,
ε=λ=1/27 and ω=(2/81,2/243,2/729,1/729).
Probe z+27=40 passes the depth-3 cylinder but fails the atom.
These are genuine finite, exact forms from digit information;
no orbit-dependent widths. They do not by themselves encode
a terminal word. Centering away the phase destroys discrimination.

### IT-02 — The Gamma geodesic transports source dyadic and endpoint ternary apertures

For a positive word a_0,...,a_(i-1), put P_i=2^(Σa),
H_i=3^i, C_0=0, C_(i+1)=3C_i+P_i. Then
P_i y_i=H_i x+C_i. The exact odd source cylinder representative
r_i=(P_i−C_i)H_i^(-1) mod 2P_i has 1≤r_i<2P_i;
s_i=(H_i r_i+C_i)/P_i has 1≤s_i<2H_i.
On an admissible cylinder x=r_i+2P_i q_i,
y_i=s_i+2H_i q_i. Thus for z=(x−1)/2,
t=(y_i−1)/2, ρ_i=(r_i−1)/2, σ_i=(s_i−1)/2,

    z = ρ_i + P_i q_i,      t = σ_i + H_i q_i.

The same quotient q_i couples the dyadic source box to the
ternary endpoint box of depth i. IT-01 evaluated at target rank
t gives cylinder 1 and atom 1 iff q_i=0. This recovers
Geodaeticae's distinction between source information exhaustion
and actual terminal exhaustion: root still requires σ_i=0.
Native Q_i=P_i/H_i and B_i=Q_i(y_i−1) satisfy
B_i=(x−r_i)+Q_i(s_i−1). The exact purchase in row i
is 2P_i(q_i mod 2^a_i); its signed budget increment is
Q_i(4−2^a_i)/3, not merely the purchase.
These are different carries. All source and endpoint marks,
q_i, prefix Gamma, suffix Gamma, both budget terms, signed
rail weights, chirality and primitive admittance are retained.

For a selected terminal word, reconstruct y_i=(P_tail−C_tail)/H_tail
from the suffix, using C_total=H_tail C_i+P_i C_tail.
The suffix has q_tail=0, s_tail=1 and r_tail=y_i since
0<y_i<2P_tail. No forward iteration is needed to reconstruct it.
CB proves positivity, integrality, and exact odd valuations;
a nonempty word with last valuation ≥4 is first-hit.
An arbitrary finite source code need not give any such word.

### IT-03 — The terminal constraint is a finite ternary carry lattice

Given only x and a proposed bidegree (n,A), let
P=2^A, H=3^n, Q=⌊P/H⌋, R=P mod H, K=Q−x.
Here Q is the integer quotient, not the geodesic ratio Q_i above.
The target terminal coefficient C=P−Hx=HK+R.
Take d_j the n little-endian trits of R, including zeros.
The internal CB exponent schedule e_0=0<...<e_(n−1)<A−3
is reversed as u_j=e_(n−1−j). Define

    k_0=0,
    k_j+2^u_j=d_j+3k_(j+1),  k_(j+1)≥0,
    k_n=K,
    A−4≥u_0>...>u_(n−1)=0.

Necessity: standard exact radix carry of the CB coefficient
C=Σ_{j=0}^{n−1} 3^j 2^u_j, with no omitted high carry.
Sufficiency: multiply each equality by 3^j and telescope,
getting C=R+HK; the order and ceiling convert it to the
parent first-hit word. Its last letter is A−u_0≥4 and
automatically even (reduce terminal identity modulo 3).
For a valid coefficient, modulo 3 divisibility at each stage
and nonnegative input ensure nonnegative carry; the largest
possible k is bounded by 2^(A−5), inducting on
k'≤(k+2^(A−4))/3. The empty word is handled at x=1 only.

Each local phase is the integer residual
m=k+2^u−d−3k'. Use the exact Borwein triangle kernel

    Δ(m)=∫_R S(t)^2 exp(2πimt) dt = max(1−|m|,0).

For integer m it equals δ_(m,0). Thus a finite sum over
ordered exponents and bounded carries with fixed endpoints
of the product of these local kernels gives the exact
0/1 terminal coefficient (CB uniqueness); each allowed chain
is a finite nested product of phaseful local tests. The source
selector from IT-01 can multiply this coefficient without
altering its value on x. This couples the digit construction
and the kernel lattice, not just two independent encodings.
The residual at row j is

    C_j=3^(n−j)K+⌊R/3^j⌋−k_j;
    C_(j+1)=(C_j−2^u_j)/3.

Thus the pure carry lattice is precisely conjugate to CB
reverse peeling, with its ternary digit residual made explicit.
No independent theorem of global coverage follows.

Example x=7, A=11,n=5: Q=8,R=104,K=1 and
C=347. Full carry table:

| j | d_j | u_j | k_j | k_(j+1) |
|---|---|---|---|---|
| 0 | 2 | 7 | 0 | 42 |
| 1 | 1 | 4 | 42 | 19 |
| 2 | 2 | 2 | 19 | 7 |
| 3 | 0 | 1 | 7 | 3 |
| 4 | 1 | 0 | 3 | 1 |

The high carry K=1 must not be dropped. All five local
phases vanish and the resulting word is (1,1,2,3,4).

### IT-04 — Construct ternary blocks before the dyadic join

Powers of 2 enumerate every unit modulo 3^m:
ord_(3^m)(2)=2·3^(m−1). Indeed 2²=1+3 and cubing
1+3^m c with c a unit preserves c mod3 at the next place.
The order triples on each lift. Given a residue unit, start
at parity modulo 3 and choose the unique lift
a+t·2·3^(m−1), t=0,1,2 at each next trit.
No discrete-log oracle is necessary.

For two rows starting at j, select second exponent v.
The first u must satisfy

    2^u ≡ d_j+3d_(j+1)−k_j−3·2^v (mod 9).

A ternary nonunit is impossible; a unit specifies a unique
class of u modulo 6. Enumerating only that class subject to
u>v, remaining exponent space and coefficient bounds,
then calculating both carries exactly, gives all and only
the two-row extensions. The last unpaired row is checked
at u=0. The source-only CB band for A is retained intact:
P≥3^n x+3^n−2^n; P≤3^n U_n(x), with
U_n=(x+1/3)Π(1+1/(3h)) for the n−1 lowest allowable distinct
interior odd heights h≥5, 3∤h, h≠x. The band assumes
first-hit distinctness, not a forward stopping hint.

### IT-05 — Universal dyadic window permutation

This is the stronger constructive join. For any L≥1 define
a map from **all** subsets S={e_0<...<e_(r−1)}⊆[0,L) to
residues modulo 2^L,

    h_L(S)=Σ_i 3^(−i) 2^e_i mod 2^L.

This is a bijection. Compare distinct subsets at the first
differing exponent d. Their smaller exponents and weights
agree; the coefficient of 2^d on one side is odd and absent
on the other. Higher terms vanish modulo 2^(d+1).
The two values differ modulo 2^L. Both spaces have 2^L
elements, so the map is onto as well. Empty mask and even
residues are part of the theorem. No source or horizon
enters the table.

For a static residual coefficient C' with m terms and
exponents in [0,b), normalize

    r = C'3^(−(m−1)) mod 2^L.

The universal inverse table h_L^(-1)(r) uniquely identifies
the exponent subset below L (including an empty window).
Subtract the exact weighted contribution
V=Σ_{i=0}^{s−1}3^(m−1−i)2^e_i, then pass to
(C'−V)/2^L, m−s, b−L with an accumulated offset L.
Use L'=min(L,b) at the boundary. No signed or high carry
is discarded. If a count or positivity bound fails, or
the final residual is not zero, membership fails; otherwise
the entire schedule is reconstructed. Proof by induction
using the unique residue table; no approximation.
For Gamma require the lowest exponent zero.

Join any nonempty ternary prefix of high exponents from
IT-04 to this window mechanism on its remaining static C_j.
The high/low supports are separated by the exact exponent
ceiling. A joined result satisfies all local trit constraints
and the exact final carry; full rows are then regenerated
and checked. Successful joins retain each table residue,
window subset, removed coefficient and outgoing residual.
This is a source-independent precomputed carrier operation,
not a forward Collatz query. It is algebraically related
to CB's low coefficient decoder (which recovers valuation
information); the bulk permutation is a distinct finite
organization, **not** independent dynamical evidence.
Pure ternary mode remains available for a stronger
methodological contrast. The native stopping task is not
made independent by changing the representation.

### IT-06 — What was constructed and what remains

The standalone stdlib program accepts only positive odd x
and predetermined finite resource rules. It imports no SUCC
module, no orbit data; the isolated subprocess copies only
that file to a fresh directory and runs Python -I -S.
The chain and suffix states are outputs, never inputs.
Exact receipts demonstrate all 32 odd x≤63 and the
additional x=97 and x=871 under fixed finite bounds.
The latter is a particularly useful boundary probe: unlike
the prior pure reverse unresolved run, the two-place
join constructs its (65,113) coefficient. See RECEIPT.json
for per-candidate caps and total nodes, and AIRGAP files for
every local carry, exact phase and all reconstructed forms.
The pure and coupled variants use the same 5000 node cap per
candidate and the same static A band; pure may exhaust this
cap while the join succeeds. Node counts are algorithm-specific,
not complexity or wall-clock speed claims.

Any fixed (n,A) is decidable by the finite lattice or exact
window membership. NO_HIT_BY_CAP means a complete finite
search found none; UNRESOLVED means a node limit prevented
that inference. The missing theorem is

    ∀ odd x≥1, ∃ finite n,A and an admissible chain with k_n=K.

Finite trit length establishes the domain of source atoms,
not the lifespan of their causal words. A universal finite
lifting schedule, rank-decreasing carry merger or valid
source-computable complete horizon would discharge the
remaining obligation; a finite truncated search cannot.
The ET terminal complement is still the precise defect
rail. The new table offers a constructive local coupling
with no terminal oracle, but not a universal closure bound.
