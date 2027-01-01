# PRINCIPIA QUARTICAE CAUSALIS
## Exact Klein-quartic realization of the marked Collatz fractal; Borwein–Galois triple closure

**Research-only.** Base: main `52ae61d28721afcf42dc6316aaab008d1ef2da91`. No priority claim, no global termination proof. Leah's December 27 sequence: hyper-causal growth; “borweined” quintic obstruction; geometric/algebraic/topological closure; Klein quartic as Collatz carrier; then primes below seven / seven / above seven as SUCC × FUCC ~ CUCC. Read [claim ledger](CLAIMS.md), [seven seam](PRIME_SEAM.md), [exact finite receipt](receipt.json), [validation](VALIDATION.md), [generated map](klein_collatz.svg). Source paths and blobs are pinned in SOURCE_BLOBS.txt. The finite program lives in [klein_collatz.py](../../../observational_succ/klein_collatz.py) with [focused tests](../../../tests/test_principia_quarticae_causalis.py).

**Orientation.** Begin with the category of lawful recorded integer arrows, not with a picture. The geometric realization is a functor on a marked path category; it is not an isomorphism from the integer graph to a surface, nor a proposal to erase the integer domain. The two- and three-adic clocks carried by denominators, and the good-prime affine actions, are inherited from Ascensio AX1–AX2 and AO-1–5. The original BBP/Gamma and Talisman timelines are not actual Collatz time.

## KQC-01 · Borwein–triangle geometry and the quintic (PROVED LOCAL / CLASSICAL inputs)

Write the oriented triangle group
$$
D_m=\langle a,b\mid a^2=b^3=(ab)^m=1\rangle,\qquad m\ge2.
$$
The orbifold Euler characteristic is \(\kappa_m=1/2+1/3+1/m-1=1/m-1/6\). For positive, zero and negative \(\kappa_m\) the standard action has spherical, Euclidean and hyperbolic geometry respectively; the group is finite only in the spherical case, with order \(2/\kappa_m\). This is a group-order/angle-defect statement, not a claim that a compact hyperbolic surface is noncompact.

| m | D_m | geometric sign | algebraic fact |
|---|---|---|---|
| 2 | S3 | positive | solvable |
| 3 | A4 | positive | solvable |
| 4 | S4 | positive | solvable |
| 5 | A5 | positive | perfect |
| 6 | Euclidean (2,3,6) | zero | translation lattice Z² with cyclic order-six quotient; solvable |
| 7 | Hurwitz (2,3,7) | negative | infinite and perfect |

In the abelianization a,b generate C2 × C3 ≅ C6 and a+b is its generator. The relation m(a+b)=0 yields C_gcd(6,m). In particular m=5,7 are perfect. The generic polynomial of degree five has group S5, whose derived subgroup A5 is perfect; the generic radical obstruction is separate from the geometry of D_m and says nothing by itself about cardinality of a root set. At degree six the generic polynomial still has nonsolvable S6, even though D_6 is solvable. Do not identify the two parameter families.

**Literal Borwein integral.** For sinc(t)=sin(t)/t with its continuous value at zero, define
$$
B_m=\frac1\pi\int_{\mathbb R}\operatorname{sinc}(t)\operatorname{sinc}(t/2)
\operatorname{sinc}(t/3)\operatorname{sinc}(t/m)\,dt.
$$
A centered uniform on [-a,a] has characteristic function sinc(at); Fourier inversion or averaging a first uniform variable gives B_m=P(|U_2+U_3+U_m|≤1), with independent U_j uniform on [-1/j,1/j]. This is an auxiliary integration model, not an independence assertion about Collatz. If the support half-width is ≤1, B_m=1. Otherwise let δ=κ_m>0. The overshoot at the upper endpoint is the simplex of three nonnegative deviations from the maxima with sum <δ; δ is smaller than all three full box widths 1,2/3,2/m. Its volume is δ³/6. Divide by the box volume 4/(3m) and double for the other tail. Hence exactly
$$
1-B_m=\frac m4(\kappa_m)_+^3
=\frac{2m}{|D_m|^3}\quad(2\le m\le5).
$$
The first equality also holds for m≥6 with value zero; the second is only a finite-group formula. Deficits at 2,3,4,5 are 1/54,1/288,1/1728,1/21600. The positive part loses the sign below zero; B_6=B_7 is a hostile control. The integral was chosen because the angle apertures share the same sum, not discovered as an invariant of an arbitrary group.

Further nonabelian harmonic control: for a finite group H, let μ be the law of the commutator of two independent uniform elements. Frobenius/Schur orthogonality gives the matrix Fourier coefficient μ̂(π)=I/d_π². Therefore μ^{*j}(e)=|H|^{-1}∑_π d_π^{2-2j}. The long-time law is uniform on H' because its support generates H' and contains e. At A5 its dimensions are 1,3,3,4,5, giving
$$
\mu^{*j}(e)=\frac{1+2\cdot3^{2-2j}+4^{2-2j}+5^{2-2j}}{60}.
$$
This is a separate group convolution analogue of the Borwein plateau. At the stable derived subgroup of a solvable group the return is 1; at A5 its long-time limit is 1/60. No uniform-lane probabilistic model is substituted for the actual selected integer.

## KQC-02 · Topological closure and hyper-causal growth (PROVED LOCAL / CLASSICAL inputs)

For a countable nested finite quotient system with surjective restrictions, a compatible family determines a point of the inverse limit. If regular fibers branch nontrivially at infinitely many stages, there are continuum many points (choose two lifts at a cofinal branching subsequence; upper bound by the product of finite sets). Each finite address still carries finite information. For a finitely generated infinite residually finite group the profinite completion is infinite, metrizable and compact, hence has cardinality continuum. The canonical group-to-completion map is faithful, dense and not onto. No physical infinity or elapsed infinite computation is inferred.

Concrete abelian control: \(\Sigma_6=\varprojlim(\mathbb T\xleftarrow{6}\mathbb T\leftarrow\cdots)\). The kernel of projection to the initial circle is \(\varprojlim\mu_{6^n}\cong\mathbb Z_2\times\mathbb Z_3\). Its dual is \(\mathbb Z[1/6]\). Thus the proposed hyper-causal criterion does not require nonsolvability. With the fixed real-flow Hamiltonian convention H(q)=2π²q², level n restricts to frequencies k/6^n, and directly from ζ(2) the nonzero inverse trace is 6^{2n}/6. It grows by 36 each level. There is no finite limiting inverse trace in this normalization. Renormalizing each level changes the fixed generator.

Separate nonabelian control: W_1=A5, W_{n+1}=A5^{5^n} ⋊ W_n with W_n acting on leaves of the rooted five-ary tree by permutations. A group extension with perfect kernel and perfect quotient is perfect (abelianization kills both), so every W_n is perfect and |W_n|=60^{(5^n−1)/4}. The inverse limit has continuum cardinality, with information increment 5^n log₂60. This is model growth, not a Collatz-derived branching law.

### Klein surface group completion

Use the classical Hurwitz quotient D_7 → PSL₂(F_7), index 168, torsion-free kernel K. For explicit generators modulo 7 take a=[[0,-1],[1,0]], b=[[0,-1],[1,1]], so a²=b³=-I in SL₂ and ab is projectively upper unipotent of order seven. The elementary upper and lower unipotents generate SL₂(F_7). Exact torsion orders 2,3,7 imply torsion-free kernel by the standard triangle-group torsion theorem. Euler characteristic 168(-1/42)=-4=2−2g gives g=3; K is the compact Klein quartic surface group. K_ab ≅ Z⁶. Orientable surface groups are residually finite p-groups for every prime (Baumslag + residual-p freeness).

For p=2,3 take K_{p,j} as the intersection of kernels of all homomorphisms to p-groups of size ≤p^j (a finite set up to homomorphism because K is finitely generated). This characteristic subgroup has finite p-power index and the descending intersection is trivial. Set N_j=K_{2,j}∩K_{3,j}. Both subgroups are normal in D_7. Coprime indices imply K_{2,j}K_{3,j}=K: the index of the product divides both indices. Hence K/N_j ≅ (K/K_{2,j})×(K/K_{3,j}). Passing to the surjective inverse system gives
$$
1\to\widehat K^{(2)}\times\widehat K^{(3)}
\to\mathfrak H_{2,3}\to\mathrm{PSL}_2(\mathbb F_7)\to1.
$$
Here \(\mathfrak H_{2,3}=\varprojlim D_7/N_j\) is faithful on D_7 and has continuum cardinality. No splitting asserted. All ambient finite quotients in this tower are perfect, and the **closed** commutator subgroup of the completion is the whole group (dense image of perfect D_7). The topological abelianizations of the kernel factors are Z₂⁶ and Z₃⁶. This completion preserves individual group elements but not every finite quotient topology. In particular do not replace it by the two-place abelian shadow or assert its group law is obtained by an independent random choice of clock.

**Critical source distinction.** The compact K here is not the punctured modular surface group \(\bar\Gamma(7)\) inside PSL₂(Z). The latter is free of rank \(2g+24-1=29\), since X(7) has 24 cusps. PSL₂(Z)=C2*C3 is the (2,3,∞) modular group. Passing to D_7 imposes (ab)^7=1, which kills the peripheral loops above the cusps; K is the quotient of the punctured group by their normal closure. The modular level tower below is branched over cusps, not the unramified surface-group 2/3 completion. Equating those two topologies would lose the peripheral history.

## KQC-03 · Exact modular-curve tower (PROVED LOCAL, using classical modular geometry)

Let \(M_n=7\cdot6^n\), \(X_n=X(M_n)=\overline{\Gamma(M_n)}\backslash\mathbb H^*\), with the bar denoting the projective image. Classical X(7) is the Klein quartic \(x^3y+y^3z+z^3x=0\). Each integer x denotes its rational cusp primitive vector (x,1). At level M, integer cusps coincide iff x≡y mod M: translation by M realizes sufficiency; an element of Γ(M) sends primitive first columns to equal columns modulo M, up to a common sign. The sign is ruled out by the common second coordinate 1 for M>2. Thus C_M = Z/M is the entire specified integer-cusp sector, not the full set of cusps.

At M=7 there are (7²−1)/2=24 vertices, primitive pairs mod 7 up to ±, not all nonzero scalar multiples. Farey adjacency is determinant ±1 mod 7. The regular map has 84 edges, 56 triangular faces, valence seven. At infinity (1,0), its neighboring integer cusps (r,1) form the cycle r→r+1 mod 7. Our exact program enumerates this graph and its 56 cliques; the illustration is combinatorial, not an isometric embedding of the surface. At general M, the integer-cusp link at infinity has M cyclically ordered labels (cusp width M), and its M integer labels project by reduction; the level ratio 6 is exact.

Let A_b=[[1+2b,b],[0,2]] for b=0,1. The marked shortcut branch sends x to A_b·x=(1+2b)x/2+b/2 where b=x mod2. A_b and its inverse lie in GL₂⁺(Q). For any integral B, both 6 A_b B A_b^{-1} and 6 A_b^{-1} B A_b are integral since det A_b divides 6. For γ=I+6M B, conjugation lies in Γ(M), with determinant 1. Hence the two maps
$$
f_{b,n}:X(6M_n)\to X(M_n),\quad [z]\mapsto[A_b z]
$$
are well-defined holomorphic modular maps (including rational cusps; local q-parameters extend at the punctures). They commute with forgetting levels because the same rational matrix acts. The inverse matrix gives the same construction; composition is the forgetful map two steps down. Thus each A_b acts as a homeomorphism on the full compact inverse limit \(\mathfrak X=\varprojlim X_n\) by index shift. This is a geometric correspondence at the original finite level, not a global self-automorphism of X(7).

The legal parity selector acts only on the closed integer-cusp sector \(\mathfrak C=\varprojlim C_{M_n}\cong\mathbb F_7\times\mathbb Z_2\times\mathbb Z_3\). The first nontrivial binary level determines parity continuously. A marked correct branch carries this sector to itself: if x≡y mod 6M then x,y have the same parity and their next values agree mod M. Hence for compatible residues \(r_n\), T̃(r)_n = f_{r_1\bmod2,n}(r_{n+1}). This map is continuous. The diagonal map \(\iota:\mathbb N_{>0}\to\mathfrak C\) is injective (unbounded M_n), and the square T̃∘ι=ι∘T holds at every coordinate. Inverses of individual branches do not automatically preserve the integer sector: odd inverse requires y≡2 mod3 and positivity. At the virtual level the 3-adic gate is meaningful but positivity is not an available coordinate. The marked path functor preserves lengths, domains and endpoint labels under this construction. It is faithful on the deterministic integer graph including length when history marks are retained, not on unmarked geometric endpoints alone (the root cycle is a control).

This proof extends from the chosen 6 tower to any divisibility tower M|M' with 6M|M' (or the weaker branch-specific matrix denominator condition), and to the full cofinal sequence 7·6^n·n!, whose integer sector is \(\widehat{\mathbb Z}\). The 6 tower does not, on its own, contain growing 5 or >7 precision.

## KQC-04 · Exact carry / first-hit fractal (PROVED LOCAL)

For chronological word ε=(b_0,...,b_{m−1}), k=∑b_i, multiply matrices in time order (last on the left):
$$
A_{b_{m-1}}\cdots A_{b_0}=
\begin{pmatrix}3^k&C_\epsilon\\0&2^m\end{pmatrix},\quad
C_\epsilon=\sum_{j:b_j=1}2^j3^{\sum_{i>j}b_i}.
$$
This is authentic BLACK SUN C1 and Oily-Macaroni parity polynomial P_w(3). It yields the exact identity 2^mT^m(x)=3^k x+C_ε for a realizing seed, and a formal affine equation for all rational x if no legality is asserted. For cuts the carry is 3^{k_v}C_w+2^{m_w}C_v; both terms survive. Accelerated gaps a correspond to one 1 followed by a−1 zeros, valid on odd source states with the exact valuation. The h-step accelerated calendar may consume a variable number of shortcut levels; a spectral time variable cannot erase those costs.

The inverse tree from 1 is defined by children 2y and (2y−1)/3 when the latter is positive odd integral. Trim edges back to already visited nodes, including the 1↔2 cycle. Since forward T is deterministic, every remaining node has its unique first-hit rank; conversely each positive source reaching 1 first at depth d appears in that layer by induction. This is the exact terminating basin, not proof it is all positive integers. Every edge embeds via KQC-03. The geometric limit of the tree can contain noninteger histories. Do not identify its closure with the actual basin or assume its density at all moduli.

Hostile control: 1 and 8 coincide at the base integer cusp modulo 7 but T(1)=2, T(8)=4. Thus no fixed base-cusp map realizes unmarked Collatz. Both global branch correspondences and the extra precision are load-bearing. The original 391,902 finite congruence checks and 155 exact first-hit edges have now been repeated by the exact program; the focused test additionally compares all positive x≤2^14 against forward first-hit scanning through 14 ticks. These are deterministic checks, not universal coverage.

## Next targets

The [prime seam](PRIME_SEAM.md) gives the exact three-sector marked pullback, a much stronger common-word parity constraint at 5/7/11, seven-power rank lifting, conductor-paid bounded carry recovery, and Gamma naturality. The next verdict-changing probe is a source-native signed functional on the lawful path category that is strictly decreasing (or has a well-founded paid crossing rule) on all positive nonroot sources. A positive graph energy, geometric negative curvature, perfect group or profinite cardinality alone does not imply that property. Fix one selected positive integer, retain real height and floor/ceiling defects, and compare the purported coercivity against legal arbitrarily long finite runways and sticky modulo-seven translations. This is an OPEN research path, not a proof of Collatz, π normality, RH or physical realization.

## Classical references and dependency boundary

- Uniformization text, chapter V, [Klein quartic, X(7) and the polyhedral tessellation](https://www-fourier.univ-grenoble-alpes.fr/~py/Documents/Book-uniformization/Uniformization-2016.pdf), pp. 116, 128–129. See also I. Ivrissimtzis, D. Singerman, J. Strudwick, *From Farey fractions to the Klein quartic and beyond*, Ars Math. Contemp. 20 (2021), 37–50, [DOI](https://doi.org/10.26493/1855-3974.2046.cb6), §7.
- [Classical triangle-group classification, oriented presentation and area formula](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/seade.pdf), II.2; [LMFDB genus-three PSL(2,7) family](https://www.lmfdb.org/HigherGenus/C/Aut/3.168-42.0.2-3-7).
- [ETH modular forms notes, §3.1 congruence commensurability and double cosets](https://metaphor.ethz.ch/x/2022/fs/401-4118-22L/notes/modular%20forms_1-19.pdf); this packet proves the specialized fixed denominator bound directly.
- [Orientable surface groups residually finite p-groups, Theorem 3.2](https://arxiv.org/pdf/2110.01068), citing Baumslag and residual freeness; [Selberg–Malcev and profinite completion](https://archive.mpim-bonn.mpg.de/id/eprint/2460/1/preprint_2016_39.pdf).
- D. Borwein, J. M. Borwein, A. Straub, [A Sinc that Sank](https://arminstraub.com/downloads/pub/sinc-sank.pdf); [Fourier support derivation of ordinary Borwein integrals](https://dec41.user.srcf.net/exp/borwein/index.html). Our triangle aperture is a specialized calculation.
- E. Kowalski, [Representation theory, Frobenius commutator formula Prop. 4.4.3](https://ncatlab.org/nlab/files/KowalskiReptheory2013.pdf); [Etingof et al., character table of A5](https://www-math.mit.edu/~etingof/reprbook.pdf). For Kummer/radicals, [solvability by radicals notes](https://pillowmath.github.io/Math%20210B/Lec25.pdf).

Native genealogy: [Ascensio orientation](../../../docs/ascensio/README.md), [AX1–2](../../../docs/ascensio/AFFINE.md), [AO1–5](../../../docs/ascensio/OBSERVERS.md), [COLLATZ_FRONTIER](../../../docs/COLLATZ_FRONTIER.md), [Black Sun](../../../observational_succ/black_sun_collatz.py), [Oily-Macaroni P_word](../../2026-12-11/oily_macaroni_collatz_moonshot/om_core.py). These sources supply marks and existing exact arithmetic; the modular geometry is a proposed new realization, not a prior source theorem silently upgraded.
