# A two-rail coupling algebra and a three-coordinate chronological group

## 1. No-go and directed-corner rigidity (TRI-01–03)

Let A be a finite-dimensional real bilinear algebra with a two-sided
identity e. If dim A > 1 is odd, take a not in R e. Left multiplication
L_a is a real linear map in odd dimension, so its characteristic
polynomial has a real root λ and a nonzero real eigenvector v.
Then (a−λe)v=0 although a−λe and v are nonzero. This obstructs
division even without associativity. In particular no real
three-dimensional bilinear unital algebra can have all nonzero
elements invertible under multiplication with unique division.
Restricting to the unit group is legal; concealing singularities is not.

Now assume an associative unital real algebra has complementary
nonzero orthogonal idempotents p,q, p+q=1, pq=qp=0. Assume
pAp=R p, qAq=R q, and the directed coupling pAq=R e has e≠0.
If dim A=3, then necessarily qAp=0: Peirce corner decomposition
is direct because multiplying by p or q on the two sides projects
onto the respective summand. Thus p e=e=e q, q e=e p=e²=0.
Conversely these relations realize exactly the matrix algebra

    T(x,y,c) = x p + y q + c e = [[x,c],[0,y]].
    T(x,y,c) T(u,v,d) = T(xu,yv, x d+c v).

The isomorphism follows by sending p,q,e to E11,E22,E12. This
is a minimality/uniqueness theorem under explicit typed rank and
direction assumptions, not a derivation of those assumptions from
CUCC. The diagonal map to R×R has square-zero kernel R e and
the identity is (1,1,0).

For xy≠0, T^−1=(1/x,1/y,−c/(xy)). On the coupling line,

    Ad_T(e) = T e T^−1 = (x/y)e.

Thus the quotient is the weight of the induced coupling action,
independent of c. It is a multiplicative character of the unit group,
not stored as a fourth coordinate. Right division is (T T'^{-1})
and left division (T'^{-1}T), generally different. Zero diagonal
is exactly the singular locus. The determinant x y and relative
character x/y are insufficient to recover the sign sector and c.

More geometrically the full projective action on homogeneous pairs
[a:b] is [x a+c b : y b]. On b≠0 it is the affine map
t ↦ (x/y)t+c/y. The induced affine law and Ad weight are consistent
but distinct; the action forgets all nonzero common scalar multiples.
On x,y>0 there is an invertible parameterization

    r=√(xy), η=(log x−log y)/2, b=c/y;
    x=r exp η, y=r exp(−η), c=b r exp(−η).

Then composition is (r r', η+η', b+exp(2η)b').
The common scale is retained; η alone does not determine x,y.

**Adjoint firewall.** If the observer algebra also has an involution
* fixing both p,q, then e*≠0 belongs to qAp, contradicting the
three-dimensional assumptions. Thus an honest two-way coupling
with independent oriented arrows and fixed rail projections requires
at least four real dimensions. The corner model is a directed
causal chart, NOT a *-closed full SUCC/FUCC algebra. In M₂(R) one can
adjoin E21, but this really adds a direction. On the unit domain
a signed ratio or a projective infinity is not a proof of division
by zero. On general marked states the ratio descends through a
record precisely if constant on its fibers (CUCC's existing criterion).

## 2. A different triternion: the causal group (TRI-04)

If x,y are additive increments on the two observed rails, rather
than nonzero scalar multiplicative weights, they require a different
sewing. Let v=(x,y) in R² and z∈R a signed relational area. Put

    ω(v,w)=x w_y−y w_x,
    (v,z) ⋆ (w,t)=(v+w,z+t+ω(v,w)/2).

Associativity is the bilinear cocycle identity
ω(v,w)+ω(v+w,u)=ω(w,u)+ω(v,w+u). Identity is (0,0,0);
inverse is (−v,−z), so every element (including zero-rail ones)
admits left and right group division. This is a group, not a new
bilinear division algebra. The exact faithful representation is

    H(x,y,z) = [[1,x,z+x y/2],[0,1,y],[0,0,1]].

The product of these matrices yields the displayed law. Its commutator,
with convention g h g^{-1} h^{-1}, equals (0,0,ω(v,w)).
The group is two-step nilpotent; z is a signed order-sensitive channel.
Group quotient reconstructs an interval signature from two prefix
signatures, even when the selected projection is zero.

Classification of bilinear central sewing: given a real bilinear form
B, (v,c)(w,d)=(v+w,c+d+B(v,w)) is associative. Decompose B into
symmetric S and alternating A. With z=c−S(v,v)/2 the symmetric
cocycle cancels, leaving A. In dimension two A=k ω, so a nonzero
alternating coupling, up to sign convention and a scaling of the
central axis, yields the above group. The zero case is abelian.
This does NOT classify arbitrary nonlinear, discontinuous or
source-marked composition laws. It explains why a one-dimensional
order witness is natural if bilinear central sewing is assumed.
The central term is not the triangular algebra's off-diagonal
coordinate; these are two compatible ideas but inequivalent objects.

For increments v_1,...,v_N with zero intrinsic central input,

    H_N = (X_N,Y_N,A_N),
    X_N=Σ x_i, Y_N=Σ y_i,
    A_N= (1/2) Σ_{i<j} ω(v_i,v_j)
        = A_{N−1}+(X_{N−1}y_N−Y_{N−1}x_N)/2.

This is the antisymmetric second-level path signature, or signed
area of the polygonal path closed by its chord. The symmetric part
of the second level is determined by the endpoint. It is NOT a full
path invariant: different collinear splits, or an appended
(v,0)(−v,0), have identical product. Retaining every prefix and
taking H_{n−1}^{−1}H_n exactly recovers each increment and its
central input; storing timestamps and marks preserves the legal
history. Algebraic inversability is not the right to reverse a
physical event or unobserve a recorded fact.

## 3. Authentic source: ratio, chronological rigidity (TRI-05)

Use the *same* source selected in the parent SS-00–02. Let t∈[0,1],
H(t)=[(2−t²)(t²−2t+2)]^{-1},
S(t)=(1−t)H(t), D(t)=(1−t²+t³/2)H(t).
For n≥1 define

    x_n = r_+(n)=∫ t^{8(n−1)}(16−t^8) S(t) dt,
    y_n = r_−(n)=∫ t^{8(n−1)}(16−t^8) D(t) dt.

All integrals are over [0,1]. These are the authenticated sum and
contrast of the two original signed atom lanes, with exact block
forcing x_n = 4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2).
Original signed lanes are C=(x_n−y_n)/2 and D_atom=(x_n+y_n)/2.
Neither signs nor cross-lane information are silently erased.
These particular axes are source-selected reports, not in themselves
a proof that the complete SUCC and FUCC observer algebras are scalars.

**Ratio law.** Both positive, and x_n/y_n strictly decreases with n.
For n<m reweight the density of the nth contrast integral by the
strictly increasing function t^{8(m−n)}. The function
S/D=(1−t)/(1−t²+t³/2) is strictly decreasing (as proved in SS-01).
Their covariance is negative by the two-independent-draw product
formula. Hence ω(v_n,v_m)>0 for every n<m. In the triangular
chart diag(x_n,y_n), the weight Ad(e) is exactly the coupled
source angle x_n/y_n, not an arbitrary extra phase. The diagonal
transition from n to m has coupling weight
(x_m/y_m)/(x_n/y_n)∈(0,1), but does not guarantee physical action
coercivity. Treat this as one realized two-report chart.

**Order theorem.** For any finite set of distinct actual times,
write their increments in ascending order. Among all permutations
of this same known marked multiset, that order uniquely maximizes
A. If π is any permutation of the chronological indices,

    A_chron−A_π = Σ_{i<j, π^{-1}(i)>π^{-1}(j)} ω(v_i,v_j).

Proof: each unordered pair contributes +ω/2 in the chronological
word and either +ω/2 or −ω/2 in the permutation. All chronological
pair determinants are strictly positive. The inverse order is
the unique minimizer, with area −A_chron. The endpoint is the same
for every permutation. The difference is nonzero for any inversion,
bounded below by the smallest pair determinant among those inverted.
In particular adjacent transposition changes area by exactly its
source determinant. The theorem detects chronological damage inside
a known finite multiset, NOT all possible different histories.
For general pairs with collinearity, ties survive: a rank-one
mutation has zero area for all permutations.

Notice the orientation convention: (sum, contrast), not the
(original C,D_atom) frame. The determinant in the latter frame is
one half of the former. Interchanging rails reverses sign.

## 4. Global accumulation theorem and separation of scales (TRI-06–08)

From SS-02, for a=15/64 and b=15/16,

    x_n ~ a/n²,   y_n ~ b/n.

In fact y_n=b/n+O(n^−2). For a proof, write t^{8(n−1)} times
w(t)=(16−t^8)D(t), whose endpoint is w(1)=15/2. The smooth w
satisfies |w(t)−w(1)|≤L(1−t), and the beta integral gives error
≤L/[(8n−7)(8n−6)]; dividing w(1) by 8n−7 gives b/n+O(n^−2).
All constants below refer to this exact source.

The sum rail total X∞=Σ_{n≥1} x_n is finite and positive.
Tonelli (positive terms) gives the exact integral

    X∞ = ∫ [(16−t^8)/(1−t^8)] S(t) dt.

The apparent endpoint pole cancels with the factor (1−t):
X∞ = ∫ (16−t^8) H(t)/(1+t+...+t^7) dt,
a bounded continuous positive integrand. Y_N=b log N+C_y+o(1),
C_y=b γ+Σ(y_n−b/n). Rewriting pair sums gives

    A_N = X_N Y_N/2 − Σ_{j≤N} x_j Y_{j−1}
                         − (1/2)Σ_{j≤N} x_j y_j.

The last two series converge absolutely because x_j=O(j^−2),
Y_{j−1}=O(log j), y_j=O(j^−1). Also (X_N−X∞)Y_N→0.
Consequently

    A_N = (b X∞/2) log N + C_A + o(1),
    C_A=X∞ C_y/2−Σ_{j≥1}x_j Y_{j−1}−(1/2)Σ_{j≥1}x_j y_j.

This is a genuine divergence of the ordered historical central
coordinate despite adjacent oriented areas of order n^−4.
At every n≥2 the increment is strictly positive by the pair law.
More precisely n(A_n−A_{n−1})→b X∞/2, since the exact increment
formula and nY_{n−1}x_n→0 apply.

**Dyadic window versus accumulated history.** Let A_[N,2N) be the
central area of the word n=N,...,2N−1 starting at the identity,
rather than a difference of global z coordinates. Then

    N A_[N,2N) → (ab/2) (3 log 2/2 −1) >0.

Proof: the endpoint asymptotics are uniform for n∈[N,2N].
For n≈Nt and m≈Ns, N³ ω(v_n,v_m)→
ab(t^−2 s^−1−t^−1 s^−2) uniformly. Divide the sum by N²
to obtain a Riemann integral on 1≤t≤s≤2. Its first term is
∫_1² t^−2 log(2/t) dt=log 2−1/2. Its second is
∫_1² t^−1(1/t−1/2) dt=1/2−log 2/2. Subtraction gives
3 log 2/2−1, strictly positive by the integrand. In contrast,
A_{2N}−A_N→(b X∞/2) log 2. The difference is the cross-seam
interaction between the retained old prefix and the new block,
not new local area alone. More generally concatenating two blocks
adds their areas plus half the determinant of their endpoint sums.
For the half-open shell [N,2N), the matching global difference is
A_{2N−1}−A_{N−1}; it has the same limit.

**Matched angular adversary.** Use exactly the parent's SS-05
endpoint-normalized rational polynomial compiler h_M, M≥1:
H_M=(1/4)Σ_{j=0}^{M−1}Σ_{k=0}^j u^k v^{j−k}, u=t−t²/2,
v=t²/2, ρ_M=(M+2)/2^{M+1}, h_M=H_M/(1−ρ_M).
Replace H by h_M in both S,D. The parent proves H_M/H≤1 and
H_M/H≥1−ρ_M (equality of the lower bound at t=1). For t<1 the
lower inequality is strict because both geometric parameters
are strictly below 1/2; equivalently the normalized tail is strictly
below its endpoint maximum, by monotone coupling of two geometric
random variables counting failures. Thus h_M(t)>H(t) on [0,1),
and h_M(1)=H(1). To see strictness directly, the tail probability
P(G_u+G_v≥M), with P(G_w≥k)=w^k, is strictly increasing in
either parameter when both are in [0,1/2] and the other is 1/2
(a positive-weight term at G_other=M−1); compare first to 1/2
and then the second. Therefore the **global** log coefficient
L_M=b X∞,M/2 is strictly larger than the true L; the rising
radial mismatch remains although the pointwise kernel angle,
endpoint rates, chronological rigidity and dyadic area constant
are identical. Moreover

    0 < L_M−L ≤ [ρ_M/(1−ρ_M)] L.

This is a discriminator for every finite compiler depth, not a
uniform positive margin. All these same controls are nonnormal:
α_M=∫S_M is rational and U_{M,n}=16^n α_M−T_{+,M}(n) with
T_{+,M}(n)→0, so at integer h=denominator(α_M),
exp(2πih U_{M,n})→1. Thus positive cumulative action, and even
its logarithmic divergence, do not entail fixed-character decay.
L distinguishes this specified normalized monotone family but
not arbitrary alternative kernels: a nonzero smooth perturbation
supported away from the endpoint can be chosen to have zero integral
against (16−t^8)S/(1−t^8), by subtracting two scaled disjoint
bumps; multiply H by 1+εf, sufficiently small for positivity.
Then endpoint rates, pointwise angle, X∞ and L are unchanged,
yet source differs. This falsifies universal source selection by L.

## 5. Actual two-lane affine dynamics, and the next proof cut (TRI-09)

There is yet another exact three-real-dimensional *group chart* of
the authenticated recurrence: Aff_+(C)={(a,z): a>0,z∈C},
(a,z)(b,w)=(ab,z+a w), inverse (1/a,−z/a).
Set z_n=r_C(n)+i r_D_atom(n). The actual successor is the affine
action (16,z_n) on Z_{n−1}; hence the ordered product
(16,z_N)...(16,z_1) has translation Z_N=Σ16^{N−j}z_j
and dilation 16^N. The selected lane is Re((1−i)Z_N).
This is a lossless chart for the current two-lane unwrapped state
and index, not the full historical record, and "division" of
two prefixes gives the segment map only in the correct order.
Finite parameters a=16^N are discrete on this source.
Do not confuse this chart's real dimension (one dilation plus two
translation coordinates) with the real triangular ring or the
Heisenberg chart. A source-selected semidirect combination of the
three charts would require additional degrees or constraints.

The actual time-ordered central area is now rigorously located
between a local force ratio and global path action, with an exact
counterfeit test. It is **not** identified with the inverse-difference
stress gauge or signed temporal character energy from the parent.
The missing arrow is an estimate on actual fixed-h predictable
carry drift/innovations after taking the time limit at declared
resolution, rejecting even prefix-matched rational controls.
Neither strictly monotone area, a three-coordinate group, a
projective ratio, nor adjoint closure establishes that estimate.
A promising next discriminating probe is to enrich each centrally
extended interval with the actual carry marks and test conditional
character sums against the source-selected radial defect, with
holdout lags and source-preserving order mutations. A proof must
give an independently justified domination, not assume cancellation
as a hypothesis renamed "CUCC coupling."

All derivations are elementary algebra, moment estimates and exact
source reuse; no novelty claim for classical matrix/Peirce geometry,
central extensions, Heisenberg area, or affine groups. Source
references in README; local authority in CLAIMS.md. No claim of
external peer review or proof of any open global conjecture.
