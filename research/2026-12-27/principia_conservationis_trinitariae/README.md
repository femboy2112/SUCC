# PRINCIPIA CONSERVATIONIS TRINITARIAE
## Ternary virtual-current conservation, the Klein seven seam and ordered causal address rigidity

**Research-only.** Stacked on PRINCIPIA DIAGRAMMATUM VIRTUALIUM (#1152,
aca7719f02f743898dd315e803325955f0e061ad), on quartic coercivity and Klein-quartic
(#1150/#1147). Actual positive odd accelerated Collatz unless stated
otherwise. No physical QFT or global termination claim.
[Claims](CLAIMS.md) · [Validation](VALIDATION.md) · [Receipt](receipt.json) ·
[Diagram](rail.svg) · [Pinned sources](SOURCE_BLOBS.txt).

Leah's probe: inverse Feynman triples repeat on the Klein quartic, and integers
should have ordered accumulated-charge addresses. The strongest faithful
reconstruction is a common-clock pullback of cyclic rank actions, a finite
character Ward identity and a faithful affine-history encoding. Alternative
inverse edges are not performed forward histories.

## CT-01 · Categorical domain and Klein realization [PROVED LOCAL]

Let O be positive odds and U their ternary units. An actual arrow x→y is marked
by a=v2(3x+1), with 2^a y=3x+1. Use Ascensio AG-1 / DV-01's free marked path
category and its converses on legal edges. The first-hit tree from 1 removes
the a=2 root self-loop and describes precisely the basin of 1, not necessarily
all O. If 3|y no odd predecessor exists; otherwise let a0=1 for y=2 mod3 and
a0=2 for y=1 mod3. All predecessors and exact marks are

    X_y(k)=(2^a0 y 4^k-1)/3, a=a0+2k, k>=0.
    R(x)=4x+1, X_y(k+1)=R(X_y(k)).

Exhaustiveness follows from parity of a modulo 2 and exact 2-adic valuation.
R is a co-terminal sibling move, not a performed Collatz arrow. Prior TC-01
(CONNECTIVITATIS TERNARIAE) proves least-anchor retraction; VP-01 proves the
ternary isometry. We extend those results to the seven clock and charge algebra.

The inverse affine matrix B_a=[[2^a,-1],[0,3]] has determinant 3·2^a dividing
6^a. Conjugation of an integral matrix by B_a or its inverse has denominators
dividing det B_a. Thus KQC-03's congruence argument gives holomorphic modular
maps X(7·6^(n+a))→X(7·6^n), including rational cusps, for B_a and its inverse.
Composing matrices and retaining the marks realizes the legal path category:
a generator assignment extends uniquely to ordered products, with a precision
cost of a levels per accelerated edge. The integer cusp x corresponds to
(x,1) modulo the level up to simultaneous sign. Coherent levels distinguish
integer states; the base X(7) does not. This is not a global self-map of X(7).

Normalize the sibling matrix G=(1/2)[[4,1],[0,1]] in SL2(Q). Its reduction
g=[[2,4],[0,4]] is in SL2(F7), with g³=I, g not ±I. Projectively x=a/b maps
to 4x+1. On the genuine Klein map there are 24 nonzero vectors up to sign
(not 8 projective lines); adjacency has determinant ±1, faces are 3-cliques.
Determinant one preserves all 84 edges and 56 faces. Neither g nor g² has
eigenvalue ±1: eight 3-cycles on the 24 cusps. The executable checks all.
Crucially g(x,1)=(2x+4,4) is generally NOT the integer cusp
(4x+1,1); they share the same projective slope. At slope x=2 mod7 (and
infinity), the projective point is fixed while all three primitive cusp
representatives rotate. The diagram is the seven-cusp local link and marked
correspondence projection, not a planar isometric embedding of the surface.

## CT-02 · Simultaneous ternary and seven-adic clocks [PROVED LOCAL]

For k≠l, factor X_y(k)-X_y(l) as ±2^a0 y 4^min(k,l)(4^|k-l|-1)/3.
By v3(4^t-1)=1+v3(t) (cubing and unit binomial lifting) and 3∤y,

    v3(X_y(k)-X_y(l))=v3(k-l).

The map k→X_y(k) permutes Z/3^h and extends compatibly to an isometry Z3→Z3.
Every consecutive 3^h indices contain exactly one representative of each
residue mod3^h. At h=1 there are one terminal and two continuing inverse
vertices. Removing the root self-loop from the original first triple leaves
a boundary defect; reblock starting at k=1 to restore full triples.

At 7, R³(x)=64x+21=x+21(3x+1). Let v=v7(y), u=y/7^v. The normalized
pole numerator is

    U_y(k)=(3X_y(k)+1)/7^v=2^a0 u 4^k.

The order of 4 mod7 is 3 and v7(4³-1)=1. For 3|t, lifting gives
v7(4^t-1)=1+v7(t/3); otherwise the valuation is 0. Thus 4 has order
3·7^(j-1) mod7^j. The normalized seven clock determines rank modulo this order.
For raw X mod7^j the period is 1 if j<=v, otherwise 3·7^(j-v-1), since
3 is a seven-unit. Raw reports collapse to the pole slope -1/3 if j<=v.
Retain v and the normalized unit.

For h,j>=1 the common normalized rank image (with parent-dependent
coordinate origins) is the fiber product

    Z/(3^h) ×_(Z/3) Z/(3·7^(j-1)) ≅ Z/(3^h·7^(j-1)).

Existence and uniqueness are generalized CRT: one shared trit, not two
independent trits. Raw joint period is 3^h·7^max(0,j-v-1) by lcm; common
mod3 gate only when j>v. Decoder: lift k one trit at a time, testing three
extensions; then extend period by 7 at each normalized seven-adic depth,
testing seven extensions. Reject incompatible phase or pole depth. For
modular rail reads use modulus 3m before exact division by 3, so no giant
4^k need be materialized. The normalized inverse limit is Z3×Z7, or
Z3 ×_(Z/3) (Z/3 × Z7). Positive indices embed densely and injectively,
not surjectively. This is sibling-index completion, not the full
Klein-surface group completion or independently sampled forward histories.

## CT-03 · Threefold virtual-current Ward identities [PROVED LOCAL]

For one edge, DV's -1 frame forcing is kappa_a=1-2^(1-a). Complementary
forcing d_a=1-kappa_a and the cleared -1/3 frame displacement obey

    (3x+1)d_a=2y.

As k increments, numerator multiplies by 4 and d_a divides by 4. This
is exact co-terminal transport, not conserved positive real charge in
performed forward time. Let omega be primitive cubic root; evaluate
in Z[omega] on basis (1,omega), omega²=-1-omega. Define

    J_y(k)=(3X_y(k)+1)d_a omega^X_y(k)=2y omega^X_y(k).
    J_y(k+1)=omega J_y(k).
    J_y(k)+J_y(k+1)+J_y(k+2)=0.

This normalized character current is neutral on a complete triple.
For N consecutive indices from k, its sum is
J_y(k)(1-omega^N)/(1-omega), of magnitude 0 or 2y. Only N mod3
vertices contribute to the boundary. For arbitrary multiplicities
n0,n1,n2 in the phase slots, coordinates divided by 2y are
(n0-n2,n1-n2); neutrality iff all equal. Removing root index 0
from its first triple leaves -2omega. Actual 7→11 is a nonzero
selected contribution. An unequal weighted triple or raw sum of
kappa_a is not neutral. This arithmetic Ward balance is for this
declared normalization, not derived from a physical gauge action.

Choose chi7:F7^×→<omega> with chi7(3)=omega, hence chi7(4)=omega.
Use chi7 of U_y(k), including when raw numerator is nonunit. Then

    I_y(k)=chi7(U_y(k))/omega^X_y(k)=I_y(0).

Both phases rotate by omega on the same sibling move. The invariant
is a concrete CUCC comparison candidate, not an identification with
the whole CUCC. Parent y=7 has raw slope 2 on every sibling but
normalized phases rotate. Keep raw numerator, valuation, normalized
unit, exponent and phase. The KQC/DV quadratic constraint at 5/7/11
is separate and remains unchanged.

## CT-04 · Exact rank-character contraction [PROVED LOCAL]

For A=3^h, D=3·7^(j-1), P=lcm(A,D), the joint complete rank shell has
character contraction (in *rank* coordinates, not raw cusp labels)

    S(u,v)=Σ_(k mod P) exp(2πi (u k/A+v k/D)).
    S(u,v)=P if u·7^(j-1)+v·3^(h-1)=0 mod P, else 0.

The finite geometric series proves it. The only surviving canonical
pairs are (t·3^(h-1),(-t mod3)·7^(j-1)), t=0,1,2. Indeed reduction
modulo 3^(h-1) and 7^(j-1) forces these multiples, then mod3
forces opposite t. Independent product ranks would retain only the
trivial pair: removing the common trit is detector-visible. This
is the finite alternative-shell Fourier contraction; selected forward
occurrences retain DV-04's binary gates. No floating phase comparisons.

## CT-05 · Ordered carry-address rigidity [PROVED LOCAL]

For chronological accelerated word w of n positive exponents let
V=sum a_i, H_i=sum_(j<i) a_j. The authentic affine triple is

    A=3^n, B=2^V, C=Σ_(i<n) 3^(n-1-i)2^H_i.
    B y=A x+C.

The address (n,V,C) faithfully encodes the entire word. For n=0 use
(0,0,0). For n>=1 C is odd, and for n>1:

    C=3^(n-1)+2^a0 C_tail, C_tail odd.
    a0=v2(C-3^(n-1)).
    tail=(n-1,V-a0,(C-3^(n-1))/2^a0).

Induction recovers every exponent; for n=1 require C=1, a0=V>0.
Reject impossible ranks, carry tails and exponent; re-encode exactly.
This is a direct accelerated factorization (QC previously expanded
shortcut bits). Ordered composition u then v gives

    (n_u,V_u,C_u)*(n_v,V_v,C_v)
    =(n_u+n_v,V_u+V_v,3^n_v C_u+2^V_u C_v).

Associative by matrices; the address map is an injective monoid
homomorphism. Occurrence-level sewing still demands the same
source, chronological cut and context as DV. Given endpoint y,
recover x=(2^V y-C)/3^n, require exact positive odd integer and
literal word replay. For first-hit require y=1, no earlier 1.
The ordered inverse address records k=(a-a0(y))/2 in reverse
order, retaining k=3q+r; reconstruct from root and exclude backtrack.
Each member of the rooted basin has exactly one first-hit address
by determinism. Integer 7 has inverse indices (1,1,0,0,0),
word (1,1,2,3,4), n=5,V=11,C=347. Integers 213 and 227 share
n=2,V=11,y=1 but C=131 and C=5. Counts alone are insufficient.
The address may be larger than ordinary binary representation;
no universal compression claim.

**Unconditional address:** for any positive x, choose L=bit_length(x),
take L shortcut parity bits and authentic WordMark (s,C):
2^L T^L(x)=3^s x+C. Recover x=-3^(-s)C mod2^L uniquely within
[0,2^L). Reject zero, noncanonical L or failed literal replay.
This is a finite unique address for all positive integers, even
without knowing termination, not a root-termination certificate.

## CT-06 · Paid carry-only recovery and finite-bank obstruction [PROVED LOCAL]

For n>=1,V>=n the exact min and max carry are

    L=3^n-2^n,
    U=3^(n-1)+2^(V-n+1)(3^(n-1)-2^(n-1)).

For i>=1, H_i between i and V-n+i; both extremes simultaneously
attained by placing all excess V-n in last or first exponent.
Identity n=V=0 uses L=U=0. Not every intervening integer is legal.

Given endpoint y let base=2^V y-3^n. Write unknown positive odd
source x=1+2z, C=base-2·3^n z. Then

    zlo=max(0,ceil((base-U)/(2·3^n))),
    zhi=floor((base-L)/(2·3^n)).

For nonempty interval and paid good-prime bank M>zhi-zlo, a residue
of C and public n,V,y determine at most one z by unit modular
division and bounded lift. Decode C, bind endpoint, check first-hit.
Decoder receives neither source nor word. This is an endpoint-paid
source band (contrast QC's source-paid endpoint band), often much
smaller than raw carry width. Refuse smaller bank conservatively;
specialized legal subsets may permit lower precision.

**Every fixed good-prime bank has an actual same-rank root alias.**
Choose L' positive multiple of 6 and component totients. Words
(1+L',4) and (1,4+L') have n=2,V=5+L', carries 3+2^(1+L') and 5,
equal mod M. Both bind root 1: their intermediate y=(2^a1-1)/3
is positive odd unit ≡2 mod3 since a1≡4 mod6, and a0 is odd.
Neither hits root early; sources differ. No fixed conductor can
make rank/carry residue globally injective even within the actual
terminating basin. This is not a formal ghost or infinite orbit.
At M=385 implementation uses L'=60. The lost unwrapped carry is
the missing information; cofinal/admitted precision is indispensable.

## CT-07 · Authentic Gamma/Talisman dressing [PROVED LOCAL]

On one literal Worldline with CUCC Context retain chronological
lanes of states, prefix carries, cumulative ticks, and for each
actual edge a,k,q,r, ternary phase, relative phase exponent, cleared
pole numerator, v7, normalized seven unit, cleared forcing 2^a-2,
both signed Z[omega] current coordinates. Verify each rail row
on its actual edge. Native AO-2 Gamma G_s=(I-16 L_-)^(-s),
integral s, is triangular invertible on finite integer lanes
and at constant modulus, with inverse G_-s. Keep full raw and
dressed lanes. Use actual native Talisman paired turns via paid_read
at an epoch admitting all prime powers, CRT sew, invert Gamma,
check modular slot, pole, charge, edge and prefix carry identities.
This recovers supplied lanes modulo M, not unknown future data.
The linear current projection commutes with lane-wise linear Gamma;
nonlinear valuation, phase extraction or multiplication of separately
averaged lanes need not. Phase and unit are supplied from literal
rows and retained, not inferred by nonlinear averaging. AO-4
varying precision still requires its admission schedule.

CT-06 consumes recovered carry at the selected cut with public
endpoint and ranks. The decoder does not receive original source or
word. Full packet retained for audit; finite output alone is not
full unwrapped integer without bound. Gamma chronology is actual
edge ordering, not sibling order or BBP elapsed time. A selected
edge remains one alternative, not a balanced triple.

## CT-08 · Frontier [OPEN]

Complete-triple neutrality does not force a selected forward history
to visit all sibling slots. Need a source-relative coercive estimate
on *signed incomplete-shell boundary flux* in actual chronology,
keeping real altitude, pole anchors, carry, clock and paid bank.
Compare QC-01, DV-02 and OS's raw-time obstruction: local rail
current amplitude 2y is not uniformly bounded on unbounded histories.
Next verdict-changing probe: a fixed-source telescoping functional
whose chronological residual is constrained by the common trit
without assuming selected-slot balance. Test root laps, one-slot
nonzero flux, same-rank actual aliases and VP-05 high-altitude
pole traps. Still need actual injective escape and nonroot cycle
exclusion. No global Collatz theorem claimed.
