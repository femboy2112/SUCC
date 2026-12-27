# PRINCIPIA COUPLATIONIS CYCLOTOMICAE (PCC)

**Research-only; exact regeneration and seam rigidity, not Collatz termination.**
Direct parent PCP #1107. This packet separates cyclotomic phase, integer
rank debt, native carry, and supplemental support in an improperly sewn
history. A counterexample to a projection is not a counterexample to Collatz.

## 1. Two ramified clocks in one coefficient ring

Let z = exp(2πi/12), i=z³, ω=z⁴, α=1+i, β=1−ω.
Work in the exact ring Z[z]/(z⁴−z²+1). Then

    2 = −i α²,  3 = −ω² β²,
    3 α² = 2 z⁵ β²,  3/2 = z⁵(β/α)².

The shifted minimal polynomials of α and β are X²−2X+2 and X²−3X+3,
Eisenstein at their respective primes. Their quadratic norms are 2 and 3;
their degree-four norms in Q(z) are 4 and 9. Thus both clocks have a
ramified quadratic presentation, but not a field isomorphism between
Q₂ and Q₃, and not an identification of their residue characteristics.
The common ring retains unit phases exactly; they cannot be dropped
when transporting a signed mark.

For any chronological mark (A,K,C) from PCP,

    2^A y = 3^K x + C
    (−i)^A α^(2A) y = (−ω²)^K β^(2K) x + C.

The lift is faithful to the original integer identity, not a new
restriction on x. For consecutive marks (A,K,C),(a,k,c), the inherited
product is (A+a,K+k,3^k C+2^A c). It is unchanged in the ring.
The integer rank debt D=5K−3A is additive through this product, not
the complex argument of the cyclotomic transport.

## 2. Native regeneration and two-place cancellation

Use the shortened Collatz map T(x)=(3x+1)/2 for odd x, x/2 otherwise.
For positive odd x write x+1=2^a 3^b u, gcd(u,6)=1; a≥1.
The first a iterates satisfy T^j(x)+1=3^j(x+1)/2^j (0≤j≤a).
For j<a these are odd states; at j=a the state Y=3^(a+b)u−1 is even.
Set e=v₂(Y)≥1, y=Y/2^e, y+1=2^a' 3^b' u'. Thus the exact return is

    3^(a+b) u + (2^e−1) = 2^(e+a') 3^b' u'.

The PCP word is 1^a 0^e and mark is (a+e,a,3^a−2^a).
The affine constant follows by summing the a odd-step contributions;
the even steps contribute no new C. The return is a maximal odd run
followed by a maximal even run, not a fixed word or independent sample.

Put v=a+b, h=v₃(2^e−1). For odd e, 2^e−1≡1 mod 3 and h=0.
For even e=2r, binomial expansion of 4^r=(1+3)^r yields
h=1+v₃(r)=1+v₃(e): cubing a unit congruent to 1 mod 3 increases the
valuation of its difference from 1 by precisely one, and powers prime
to 3 preserve it. Therefore

    b' = min(v,h)                         if v≠h,
    b' = h + χ, χ=v₃(u+(2^e−1)/3^h)      if v=h.

Proof: factor out the smaller power of 3; for unequal valuations the
remaining sum is a unit. At equality both summands are units and the
whole signed/unsigned cancellation must remain. Example x=141 has
(a,b,u)=(1,0,71), e=2, h=1, χ=2, (a',b',u')=(1,3,1).

A stronger hostile family: for arbitrary positive a' and b'≥2, set

    u=2^(a'+2)3^(b'−1)−1, x=2u−1.

Then u is a unit at 2 and 3, a=1,b=0, Y=3u−1,
Y≡4 mod 8 so e=2; and y+1=2^a'3^b'. Thus χ=b'−1 and
(a',b',u')=(a',b',1) can regenerate arbitrary binary and ternary ranks
from fixed upstream (a,b,e)=(1,0,2), by changing the complementary
integer u. There is no finite uniform next-rank bound depending only
on these upstream exponents. This is not a divergent orbit family.

## 3. Rank-debt renewal and exact obstruction

Define local debt d=2a−3e and regeneration credit g=2a'−3e.
If consecutive integer returns genuinely join, their incoming a is the
previous a'. For m returns the exact telescoping identity is

    D_m = Σ d_j = 2(a_0−a_m)+Σ g_j.

For merely projected records with independently chosen next states,
put η_j=a_(j+1)−a'_j. Then

    D_m = 2(a_0−a_m)+Σ g_j+2Σ η_j.

This follows by adding and subtracting 2a'_j in each d_j. It derives
the correction, rather than assuming independent rank renewal.

**Positive credit cycle on the (b,u) quotient, even outside 1..10.**

    11 → 17 → 26 → 13 : (1,1) to (0,7), a=2,e=1,a'=1,g=−1
    55 → 83 →125 →188 →94 →47 : (0,7) to (1,1), a=3,e=2,a'=4,g=+2

The first core edge ends at 13; the second starts at 55. The second
ends at 47 rather than 11. Their quotient closes with credit +1.
No function H(b,u), of any sign, can satisfy g≤H(before)−H(after)
for every actual above-core return: summing those two inequalities
would give 1≤0. Another cycle 7→13 and 27→31 has +6, but contains
a source inside the finite core. The first obstruction avoids that flaw.

On a finite directed weighted graph, a real potential H with
g≤H(source)−H(target) exists iff no positive directed cycle exists.
Necessity is summation; sufficiency follows from H(v) equal to the
maximum weight of all paths starting at v, including empty. Remove
nonpositive cycles without reducing weight, leaving a simple path.
The maximum therefore exists and is nonnegative. On an infinite graph
absence of positive cycles is insufficient (e.g. a one-way infinite
chain with all weights +1 and H≥0). A fixed finite CRT observer of
T itself also fails: for any e≥1,h≥0, choose x=2^(e+4)3^h−1.
Both x and T(x) agree mod 2^e3^h, lie outside the finite core,
and an odd step adds debt 2. This is a positive self-loop in that
observation quotient, not an integer orbit loop.

## 4. Contradictory carry is a signed current, not a slogan

For every local legal mark M_j=(A_j,k_j,C_j) with supplied source x_j,
let y_j be its exact target. Prescribe x_(j+1) independently and define
the seam δ_j=x_(j+1)−y_j. Use cumulative marks (N_j,K_j,B_j) from PCP
up to but not including block j, starting at zero. Keep

    2^N_j x_j = 3^K_j x_0 + B_j + J_j,
    J_0=0,
    J_(j+1)=3^k_j J_j + 2^N_(j+1) δ_j.

Proof: multiply the local mark by 2^N_j, substitute the previous
prefix equation, and replace y_j by x_(j+1)−δ_j. Thus the added
source is a transported signed integer current. In normalized form

    L_j=J_j/3^K_j,
    L_(j+1)−L_j = 2^N_(j+1) δ_j / 3^K_(j+1).

All J_j vanish iff all seams vanish (recursive subtraction).
A final zero is not enough. There is no lost high quotient: every
injection's contribution at every prefix, its signed value, rank
seam, exact source/terminal, local and cumulative mark, and replay path
are retained. For the above-core projected cycle take supplied
sources [11,55], terminal prescription 11. The seam currents are
δ=(42,−36), J=(336,−144), with final signed terms (9072,−9216).
The original projected phantom is rejected by exact chronological
sewing, even though the core observer accepts it.

A deliberate endpoint-cancellation control: sources [1,9], terminal
1, each legal local word 10. δ=(8,−6), J=(32,0). Final carry is
perfect but intermediate carry contradicts history. Conversely, a
faithful 55→47→121 return pair has J=(0,0) although its first credit
is positive. This countercontrol rules out equating actual regeneration
with a splice error.

## 5. Gamma and Talisman: faithful native comparator transport

Let q be a nonzero rational discount, z_j=q^j L_j, f_0=0 and

    f_(j+1)= q^(j+1) 2^N_(j+1) δ_j / 3^K_(j+1).
    z_(j+1)=q z_j+f_(j+1), z_0=0.

Then z=G₁ f for the native chronological convolution
G_s=(1−qS)^(-s) on the finite nilpotent causal shift S. It follows
by the binomial convolution (or formal multiplication) that
G_s z=G_(s+1) f; inversion uses G_(-s−1). This is the exact current
history, not a resemblance between two unrelated kernels.

Use the actual inherited denominator chart d_(j,a)=8(J+j)+a,
a=(1,4,5,6). Encode z_j in the first **raw** lane and zero the others.
Apply RX.order_raised, which independently checks raw Gamma against
the denominator-corrected Walsh mixer. The visible force v_j is
(A_j−A_(j+1))/15 for normalized aggregate A_j. Given the carried
origin A_0, recover A recursively and multiply by d_(j,1) to recover
the single known raw lane G_(s+1) f. Invert Gamma and rescale to get
every δ_j, with all native Walsh, mixing, boundary, leakage, force
and reciprocal anchor records. This is a declared one-lane
comparator; arbitrary four-lane histories are not reconstructed
from the scalar force. A separate four-lane comparator transports
(L_j,g_j,d_j,η_j) and uses the full invertible native raw Gamma tape.
These are exact test encodings on native source denominators, not
an assertion that unmodified BBP emits the seam current.

Define squared injection energy E=Σ f_j² and squared prefix energy
E_hist=Σ z_j² on a finite window. Since q≠0, E=0 iff E_hist=0 iff
all seams vanish. No identification with physical energy, nor
assertion that a genuine divergent orbit has positive E. Signed
currents can cancel, whereas this diagnostic sum of squares cannot.

For prefix j let R_j=Σ |3^(K_j−K_(i+1)) 2^N_(i+1) δ_i|.
Then |J_j|≤R_j (triangle inequality). Retain separately the signed
terms. At any binary aperture e≤N_j, obtain the integer discrepancy
mod 2^e from the cumulative mark and supplied endpoints. Choose
minimal ternary depth d with 2^e 3^d>2R_j. CRT gives a unique
integer in [−R_j,R_j], because two such would differ by a nonzero
multiple of the modulus exceeding their distance. In the executable
the ternary residue is the actual RX same-source masked Talisman
comparison of supplied J_j; CT's signed Euclidean journal retains
each term and high quotient, and the same-source masked term
residues sum to J_j mod 3^d. No oracle to the missing value is claimed:
the aperture, interval bound, and masks are carried inputs. Repeat at
each prefix: endpoint cancellation must not erase the earlier tape.

## 6. Conditional regeneration rigidity; the missing theorem

If a nonnegative potential H on the **complete authentic history**
satisfies g_j≤H_j−H_(j+1) for every return surviving outside the finite
core, then Σ g_j≤H_0, so D_m≤2a_0+H_0.

Here is the exact global consequence, with no probability assumption.
On each shortened odd step (T(x)+1)/(x+1)=3/2. For even x≥11 it is
(x+2)/(2(x+1))≤13/24. The exact factorizations of the fifth powers are

    (3/2)^5  = (507/512)(36/13)^2,
    (13/24)^5 = (507/512)(36/13)^(-3).

Therefore along a prefix of N steps all of whose input states are
≥11,

    ((x_N+1)/(x_0+1))^5 ≤ (507/512)^N (36/13)^(5K−3N).

For an infinite orbit avoiding the finite core, there are infinitely
many odd-run returns: each positive odd run and even run is finite;
an initially even x reaches an odd x after finitely many divisions.
The bounded return debt would force x_N+1→0 at the returns, impossible
for positive integers. Every x in 1..10 reaches 1 by direct iteration
(the largest excursion need not stay in the core). Thus the potential,
or merely a uniform upper bound on cumulative credit along each
authentic surviving orbit, suffices for Collatz.

It is a **real missing inequality**, not a consequence of current
rigidity. Conversely, assuming Collatz termination, define a
retrospective H for each odd x as the maximum of zero and all finite
prefix sums of regeneration credit until first reaching 1 (H(1)=0;
the 1→1 return has g=−1). Then H(x)≥g(x)+H(y). This construction
uses the unknown terminating future and cannot serve as an independent
proof. The honest next task is a constructive finite-information
history potential or a quantitative sublinear/linear-ratio upper
estimate strong enough to dominate 507/512, with all true carry.

User hypothesis: a counterexample requires independent support from
the virtual field, manifest as contradictory carry relative to global
history. **Disclosed** for inconsistent quotient splices, **not
established** for authentic counterexamples. Any authentic trajectory,
including a hypothetical divergent one, has δ=J=0. To exclude it,
prove a separate coercive bound on actual regeneration with this
constraint enforced, not an equivalence between divergence and a
nonzero seam current. Neither cyclotomic embedding, Gamma
invertibility, nor a masked residue comparison alone supplies that
bound. Baker/Mahler/Weyl are not superseded. All conclusions are scoped
to these exact identities, explicit obstructions and conditional
descent; no normality, termination, or new Diophantine bound claimed.
