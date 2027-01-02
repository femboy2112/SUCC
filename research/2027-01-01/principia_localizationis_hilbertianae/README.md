# PRINCIPIA LOCALIZATIONIS HILBERTIANAE
## Marked operand apertures, quantitative Hilbert-to-residue rank, and the elliptic Tate/Haar seam

2027-01-01. Research-only additive child of PR #1257 at 0a423d0564b5b6649537e63bd17b109df9caeb90 (itself #1256/#1254). Sibling #1255 and intuition-index #1258 are read-only donors; no main or parent merge. The earlier determinant analysis, code and receipt are retained alongside this packet. [SCOREBOARD](SCOREBOARD.md) records the Dec 19 elliptic donor, including the existing Christmas record and cross-index route.

**Objective.** Reconstruct the actual numerical-to-arithmetic rank implication in the scalar gamma/log(2pi) subproblem of Paper XXIX through the original SUCC × FUCC ~ CUCC carrier. The preprint's full claimed theorem and its actual comparison, leading lengths and matching theorem are not verified here. Its source pin and exact labels are in DETERMINANTIUM_REFLEXORUM.md. This is not an attribution of external access or training influence.

### LH-01 — integral operand graph with a preserved terminal rank (PROVED LOCAL)

Let R be any commutative unital ring and c_1,...,c_k in R; keep the actual ordered labels. A marked carrier contains w_0,...,w_k subject to w_(i-1)=c_i w_i. The equation matrix E=[-I on preceding variables, c_i on next] has a unit triangular minor in the first k columns. Thus E:R^(k+1)→R^k is split epic, and ker E≅R with universal terminal coordinate w_k. More explicitly

    w_j=(product_(i=j+1)^k c_i) w_k,

so this parametrization commutes with all ring base changes, without inversion. This is an actual common witness, unlike freely paired observer marginals. The terminal arrow is a universal isomorphism; the initial projection is multiplication by product_i c_i. Over a field the equation rank is k, kernel rank one, and initial projection rank either one or zero according to whether the product is nonzero. The terminal report retains rank one in either case.

For c_i=n repeated k times, the one block gives (n^k,n^(k-1),...,1) times a terminal coordinate. At a good prime the initial-coordinate chart gives all reciprocal powers n^-i; at a bad prime p|n the first k coordinates are zero and the terminal coordinate remains free. This is not an inverse of zero. On m sources n=1,...,m the same integral matrix has equation rank km and kernel dimension m in every characteristic. Visible initial rank loses floor(m/p) directions, not k floor(m/p). The full terminal kernel retains every one of those directions. The inverse source chart fails precisely at the bad place; changing charts does not manufacture new independent source variables. For the reflected determinant operand word (n,2n-1,2n+1), initial-rank loss is at most 3 ceil(m/p) at odd p; all equations and terminal coordinates are kept. Source denominators are coupled through one chronological graph rather than cleared into one enormous scalar denominator.

This is a native finite arithmetic example of source-visible zero with retained terminal information, close to the earlier user intuition about zero signals and virtual spectral poles. It is also the exact analog of the common-kernel/epic-projection requirement in XXIX archimedean:reading. Important difference: its initial projection is **not** epic at bad primes; using the terminal instead would alter the externally marked source. This is the exact remaining local obstruction, not a solved instance of the paper's comparison.

### LH-02 — path interchange, retained terminal and serial masking (PROVED LOCAL)

For adjacent factors a,b in positions j,j+1 (one-based), compare lawful words (...,a,b,...) and (...,b,a,...), with the same terminal coordinate q. Their end and start agree because ab=ba. At the only altered intermediate index j the difference is

    (b-a) (product of factors strictly after j+1) q.

Every other coordinate is identical. Thus there is an exact signed switch with unchanged common endpoints, not a free change to the evaluated scalar source.

Over a residue field, if a=0 and b is a unit, the two readings have the same apparent initial zero but different intermediate carry, as long as the suffix is nonzero. This is the zero-aperture effect. If a later factor is zero, the earlier contrast is masked. Explicit F_5 example: (0,1,0,1), terminal 1, has carry [0,0,0,1,1]. Swap first pair, same carry; swap last pair, [0,0,0,0,1]. Splitting two (0,1) blocks into disjoint terminal rooms gives [0,1,1] vs [0,0,1] in each room, with both initial reports zero. Independent room witnesses then realize the full sign cube. Merely listing disjoint slots in a serial history does not do this; must derive common witness for the room product on an authentic source. This is a concrete native obstruction/requirement for XXIX independent matching positions, and a candidate formulation of the user's 1→2→3 retained-carry ladder.

### LH-03 — the quantitative Hilbert-to-integral rank gate (PROVED LOCAL)

Let M be an integer a×b matrix, H≥max(1,||M||_op), and let L be any real/complex approximant of rank ≤r with ||M-L||_op≤epsilon in (0,1). Set s=rank_Q M. If s>r, the singular values after r are at most epsilon by the minimax formula (restrict to ker L). The product of all s nonzero singular values is at least 1: its square equals the sum of squares of all s×s minors (apply Cauchy–Binet to elementary symmetric polynomials of M* M), at least one of which is a nonzero integer. Hence

    1 ≤ H^r epsilon^(s-r),
    s-r ≤ r log H / log(1/epsilon).

For every residue prime p, rank_Fp M≤s because all larger integral minors vanish. Thus the inequality bounds the residue rank above ordinary rank r even when the real constraint is only approximate. If r=0 then M=0; if epsilon=0 use the finite exact rank lemma. For M over Z[1/d], one can either scale by d (replacing H and epsilon by dH,d epsilon, which may destroy smallness), or derive a shared integral operand graph and use this lemma on the enlarged block. Do not reduce arbitrary complex approximants or actual periods.

For the block Bcal = [[E,0],[A,B]], put K=ker E, J=im B, C=(I-P_J)AP_K. The exact rank formula is rank Bcal=rank E+rank B+rank C. Subtract just C from the lower-left block: the remaining matrix has rank r=rank E+rank B and differs by operator norm ||C||. Therefore for integral Bcal this supplies an explicit conditional residue rank upper bound. With only Hilbert–Schmidt guard energy e=||C||_HS², retain the singular vectors of C above threshold t∈(0,1); at most floor(e/t²) (or a smaller certified count) contribute. This gives rank r'=r+number retained and residual norm≤t, so rank_Fp Bcal≤r'+r' log H/log(1/t). This is a true finite quantitative bridge, not the equality between leading arithmetic and energy length in XXIX.

Suppose a source-derived switching argument gives a residue rank gain g>0 beyond r (after charging E/B losses). A sufficient contradiction is

    log(1/epsilon) > (r/g) log H.

For a family normalized by length Z_m, if r_m=O(Z_m), g_m≥delta Z_m and log H_m/log(1/epsilon_m)→0, the gain is impossible eventually. This statement isolates a **precision-to-height vs rank-volume** condition rather than simply asking for more precision. If auxiliary rank is large relative to gain, pay r/g; cannot cancel all auxiliary volume by assertion.

Hostile control, essentially sharp: integer M_h=[[h,1],[1,0]] has determinant -1, hence rank two over Q and every residue field. L_h=[[h,1],[1,1/h]] has rank one and distance 1/h. H=h+2. The lost singular direction has size comparable to 1/h, not superpolynomial compared with height. No contradiction while log H/log(1/epsilon)≈1. Real-smallness alone is insufficient even for integral matrices with full fixed rank.

### LH-04 — determinant tail refinement and paid operand growth (PROVED LOCAL; ASYMPTOTIC APPLICATION OPEN)

For F(z)=det_2(I+z/N), let L_m(z) be its finite log-product. For K≥2 put

    L_(m,K)(z)=L_m(z)+sum_(j=2)^K (-1)^(j+1) z^j/j [zeta(j)-H_m^(j)].

For real z=±1/2, or the analytic tail log branch for |z|≤1, the residual is the Taylor remainder summed over n>m:

    |log F(z)-L_(m,K)(z)|
     ≤ |z|^(K+1)/(K(K+1)m^K(1-|z|/(m+1))).

Proof: expand each log(1+z/n), bound the remainder by the geometric tail divided by K+1, sum n^(-K-1)≤1/(K m^K). Coefficient corrections lie in the paper's M for fixed rational z. All finite approximants still lie in M. Hence no independence follows from their rapidly improving precision.

The exact inverse-power graph of LH-01 realizes (1/n,...,1/n^K) at good places with integer coefficients at most n, independent of K; operator norm bounded by m+1 for the block-diagonal two-term equations. Compare the direct denominator n^K. The depth cost is nevertheless Km equations; if residue gain is only O(m), applying LH-03 to a rank O(Km) block requires log(1/epsilon)≫K log(m), whereas this tail only gives K log(m)+O(K). Therefore the obvious Taylor iteration with this norm/volume accounting is borderline, not a completed proof. Must do better via disjoint amplification, normalized room length subtraction with proof, or a stronger genuine arithmetic guard. In addition, allowing K→∞ introduces new zeta(j) period coefficients, not one fixed comparison diagram. It is illegal to substitute their numerical values mod p. This is a concrete obstruction and design target, not a universal no-go.

The original finite odd-rail chain gives a lawful relation-to-boundary primitive control: log F_m(+)-log F_m(-)= integral from 1/2 to m+1/2 of dt/t - H_m. The marked consecutive intervals [n-1/2,n+1/2] concatenate; their internal boundary endpoints cancel EXACTLY, yielding log(2m+1)-H_m. At the rational product level numerator/denominator cancellation is exact. Dropping the last edge falsifies the endpoint. This is a control for known transport-lawful relations, not an implication from arbitrary numerical vanishing at the completed endpoint.

### LH-05 — the finite elliptic torsion/Fourier intertwiner (PROVED LOCAL with classical Weil pairing)

The Dec 19 [ELLIPTIC_SOLENOID #976](https://github.com/femboy2112/SUCC/blob/4af2919504c6a619b20de03da0cccfd32991884f/research/2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md) already gives the actual E:y²=x³−x, degree-two cover, and lifted arithmetic Haar/Fourier decomposition. Over C (or an appropriate algebraically closed good-characteristic field), let A be E[ell^s] for odd ell invertible in the field. In a marked torsion basis A≅(Z/ell^s)^2, fix a primitive root identifying the Weil pairing with the alternating determinant b(v,w). For invertible h and d=det(h),

    b(hv,hw)=d b(v,w),
    b(v,h^-1 w)=d^-1 b(hv,w).

For chi_v(w)=exp(2πi b(v,w)/ell^s), and the unitary permutation V_h acting by f(w)→f(h^-1 w), this gives V_h chi_v=chi_(d^-1 hv). Translation T_t f(w)=f(w-t) has conjugate V_h T_t V_h^-1=T_(ht). Thus torsion Fourier duality transports by the actual inverse-transpose composed with the fixed alternating pairing: the determinant twist is forced, not hand-assigned. It is a finite model of the Tate-valued self-dual trace, and tr(h)=det(h)tr(h^-1). On E the classical Weil pairing is Galois equivariant; the actual Galois image is a subgroup, not all the matrices used in numerical controls. Choices of primitive roots are marked, not independently free.

Write J for the action of [i] in a Gaussian-compatible basis where available, A_±=I±J. J²=−I, A_+A_-=2I; on odd torsion 2 is a unit, so both are invertible. An automorphism respecting J commutes with A_±, and one conjugating J to −J exchanges them. In the abstract Gaussian lattice basis J=[[0,-1],[1,0]], checked by multiplication. For the actual elliptic curve over Q, [i] is defined over Q(i); outside that base the conjugation swaps the Gaussian orientations. The kernel K_r=ker[1+i]^r is unchanged under conjugation (1−i differs by a Gaussian unit). Since K_r has 2-power order and odd torsion has coprime order, their intersection is zero and their sum is an internal direct product in E over an algebraic closure. This gives an actual common carrier for two-sheet history characters and odd torsion characters. Translations commute and Haar averaging across one factor preserves the other. It does **not** produce independent actual Galois/comparison transformations on arbitrary separate slots: the Galois action on joint torsion can be correlated and comparisons for arbitrary M coefficients may involve other objects entirely. The arithmetic color source and period lift are still required.

### LH-06 — the precise two scene questions for the author (RESEARCH TARGET)

See FINGER_PAINT.md. We need the original-source common witness that simultaneously permits independently interchanged histories while a fixed comparison and boundary remain unaltered, and the paid scale mechanism that makes the residual vanish faster than the rank/height budget. A third scope check concerns incorporating arbitrary comparison coefficients without changing the selected source.

The first proposed experiment should start on the real odd-integer/determinant source with marked cochains for known telescoping identities, compile relative primitives through the unit-pivot equations, and then replace a single serial word by a lawful common-lift product. Check degree-two mixed Haar contrast with every factorial cell, exact graph equations at both base changes, fixed common source/endpoint and paid terminal fields. Null control: serial counterexample. Negative control: mutate source, coefficient comparison or endpoint while keeping observed marginal values. Positive control: admitted finite product rooms with explicit independent terminal coordinates. A finite success establishes only that marked construction, never actual comparison zero-reflection for arbitrary polynomial coefficients. The decisive universal theorem remains the source-pinned matching and leading-rank bridge.

### Verdict and validation

LH-01/02/03/04 local formulas and LH-05 finite torsion transport proved in stated scope; existing determinant, Haar and elliptic curve identification inherited; no new independence, no full-paper reconstruction. Quantitative criterion checked algebraically; exact finite tests calibrate the mechanisms. Ordinary rank over a fixed integral matrix is not the paper's arithmetic leading length. Source reading from actual numerical zero and residue-color access are unproved. No forced branch mutations. Local standalone probes, not full SUCC or Lean validation.

Run from packet directory: python localization_probe.py > localization_receipt.json; python determinant_probe.py > determinant_receipt.json (latter needs mpmath). Exact local integer/Fraction controls and finite numerical determinant checks in archived receipts. Only additive packet and generated-catalog record on this branch.
