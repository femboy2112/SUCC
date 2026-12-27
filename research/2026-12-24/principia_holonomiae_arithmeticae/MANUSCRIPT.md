# PRINCIPIA HOLONOMIAE ARITHMETICAE
## Cyclotomic impulse rigidity, coupled prime-power solenoids and sparse conditional Fourier frames

Research-only child of [RADICUM PERTURBATARUM #1047](https://github.com/femboy2112/SUCC/pull/1047),
exact parent d7baa592b6966e5e7798fcfb468d1681fd777482,
tree adecfdc862445a808ffd3c9e4ccc0c72c5313124.
Authentic AP #1034, CV #1038, DLG #1041 and RTP #1047 retained.
No source, historical default, registry or CI modification.

## 0. Object and provenance

The user proposes generalized Möbius-type strips for every
integer, with primitive twists associated to cyclotomic
prime powers, and prime-power solenoids coupled through
the actual Gamma history. A physical strip with three
half-twists is topologically still a Möbius strip; the
mathematical generalization is a cyclic phase holonomy,
not a newly classified real line bundle. We formalize the
coherent inverse-limit cover, distinguish deck and
root-denominator primaries, derive an exact conditional
Fourier frame from common native odd-prime packets, and
prove quantitative signed angular-sector transport uniformly
in the observation modulus.

Ancestry: [TURRIS RADICALIS](../../2026-12-21/principia_turris_radicalis/TURRIS.md)
uses the natural radix solenoid and a deck-action lifting
obstruction, [PB primitive-shell work](../../2026-12-20/principia_coercivitatis_invariantis_prime_binary/INVARIANT_COERCIVITY.md)
concerns temporal inverse-root shells, and [PF-09](../../2026-11-06/prime_frobenius_spectral/GALOIS_SELECTOR_THEOREM.md)
distinguishes selected real phases from Galois averages.
Prior [BBP endpoint seams](../../2026-10-25/BBP_TWISTED_BOUNDARY.md)
show origin-selection is essential. CV-06 gives old prime
packets; DLG-05/06 adds fresh births, conditional asymptotic
conductor bounds, and order-jet cancellation, not selected
chronological cancellation. RTP-13/17 gives the four
dyadic angular impulse channels and primitive energy renewal.
Classical inverse limits, CRT, cyclotomic polynomials,
Ramanujan sums and Fourier orthogonality are credited,
not claimed novel. New consequences are typed all-prime
cover gluing, sparse actual common-cover conditional
orthogonality, and uniform modulus-sector energy transport
and sieve criteria. See [frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md)
and [audit](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md):
selected π normality OPEN.

## HA-01 — Actual phase holonomy and coupled inverse-limit cover

Use b=16, m=b^K-1 (fixed K≥1), AP/CV's rational native
raw state Ω_j=W_j+γ_j with W=floor Ω, γ∈[0,1).
The actual signed recurrence is

    Ω_(j+1)=bΩ_j-f_j,
    W_(j+1)=bW_j+w_j,
    γ_(j+1)=bγ_j-f_j-w_j,

with all four signed literal poles, native nonnegative f,
strict-cut/plateau word, signed integer w, and actual
zero origin retained. Write e(x)=exp(2πix).
For q∈N_{>0} define V_(q,j)=e(Ω_j/q), and its chosen
fractional chart v_(q,j)=e(γ_j/q). The entire deck factor
is e(W_j/q). Hence

    V_(q,j+1)=e(-f_j/q)V_(q,j)^b,
    v_(q,j+1)=e(-(f_j+w_j)/q)v_(q,j)^b.             (HA-1)

For q|r, V_r^(r/q)=V_q. These are actual rational
root-of-unity marks; all lifts must have the same γ,
not independently chosen roots. Multiplying V_q by a
q-th root is a deck translation, not a permissible
change of the meaning of the source.

Define the complete solenoid

    S = lim_(q by divisibility) R/qZ,

with reduction maps. It is the fibre product over
R/Z of S_p=lim_a R/p^a Z for every prime p. Proof:
choose common γ∈[0,1). Each p-system has deck residues
z_(p,a) with x_(p,a)=γ+z_(p,a) mod p^a; compatibility
is exactly a p-adic integer z_p∈Z_p. For each finite q,
CRT glues z_p mod p^a to a unique z_q mod q, giving
x_q=γ+z_q. Reductions commute and inverse follows
from restriction to prime powers. Equivalently
S≅(R×hat Z)/{(n,-n):n∈Z}, with coordinate x_q=t+z_q.
In the fractional chart group addition includes carry:
(γ,z)+(δ,u)=({γ+δ},z+u+floor(γ+δ)).
No independent real circles per prime. A common base
and the integer deck glue the fibres. The usual
Möbius orientation is q=2; q>2 is a declared complex
unitary rotation (or real two-vector holonomy),
not an ordinary real line orientation.

For coprime q,r and integers a,c with ar+cq=1,
V_(qr)=V_q^a V_r^c, exactly. Negative powers allowed,
and changing Bezout coefficients does not change value
because V_q^q=V_r^r is the same base root. For noncoprime
q,r, compatibility on gcd is required; the joined
cover is lcm, not an arbitrary independent product.
Exact probe checks CRT and Bezout routes on actual signed
native states, including plateau holdouts.

## HA-02 — Invertible complete fold, finite fibre and unknown deck debt

Multiplication by b on S is an automorphism: define
its inverse coordinate x_q to be y_(bq)/b mod q. This
is well-defined (changing lift by bq changes quotient
by q); compatibility and both inverse equalities follow
from reduction. Likewise for any positive integer b.
For the authenticated forced update,

    V_(q,j)=e(f_j/(bq)) V_(bq,j+1),
    V_(q,j)=e(A_(j,t)/(b^t q)) V_(b^t q,j+t),
    A_(j,t)=P_(j,t)(1).                             (HA-2)

The second identity uses exactly the DLG weighted
force sum and the higher cover's *actual* value,
not root choosing from V_q alone. Thus no new
knowledge granted without the higher deck mark.
The abstract completion contains many coherent but
non-real points. E.g. z_2=0 in Z_2, z_3=1 in Z_3,
z_p=0 otherwise is a compatible deck; it cannot be
a single integer (divisible by every 2^a implies zero,
which contradicts 3-adic one). Every finite CRT
projection admits integer lifts. Hence finite or
even completed consistency alone does not authenticate
a diagonal physical history. The source's actual raw
integer W and seed stay separately retained.

On the fixed common fractional base fibre, the deck
map is z mod q -> b z+w_j mod q. Its kernel size is
gcd(b,q), and any realized output has that many
preimages. At q=p^a, the lost fibre is
p^min(a,v_p(b)); all odd deck fibres have an invertible
multiplication, the dyadic loses up to four bits.
Lifting to q b (or higher according to HA-2) pays the
lost branch. Do NOT identify finite deck multiplication
with multiplication on the full circle R/qZ, which
always has degree b.

On S_p, multiplication by p is invertible by shifting
one level. For b=p^v c, gcd(p,c)=1, multiplication
by c on S_p has kernel c and is surjective: on base
circle pick any of the c fractional preimages, then
the fibre Z_p deck equation has unique solution because
c is a unit. Thus b has c preimages; for b=16 the
2-solenoid is itself invertible, while on odd p solenoids
the full map still has 16 branches. The coupled system
uses the actual 2-deck to resolve this common base
branch. This corrects a possible overinterpretation
of odd-prime *deck* invertibility. Exact higher-cover
transport and compatible chart equations preserve origin,
not by themselves selected distribution.

## HA-03 — Primitive order and prime denominator lift

The abstract cyclic holonomy generator is e(a/q).
Its exact order is q/gcd(a,q). For each divisor d|q,
the d-order part is represented by residues a=(q/d)c
with gcd(c,d)=1. Therefore Σ_(d|q) φ(d)=q and

    z^q-1 = Π_(d|q) Φ_d(z).

At q prime all nonidentity twists are primitive; at
prime power p^a the exact conductor layers are
p^0,p^1,...,p^a. The primitive character counts
factor for coprime moduli. This is classical
cyclotomic arithmetic, a phase-bundle architecture,
not a proof that every q supplies independent
information.

Distinguish a deck modulus q from a source denominator
D. For raw rational lag Δ=Ω_k-Ω_j≠0, the actual lift
root V_(q,k)/V_(q,j) has reduced order

    den(Δ/q),   v_p(den(Δ/q))=max(0,v_p(q)-v_p(Δ)).
                                                        (HA-3)

If a genuine fresh or surviving old prime p has
v_p(Δ)=-v<0, a p^a cover increases its primary order
from p^v to p^(v+a). This is an actual carry-sensitive
lift, not arbitrary Galois phase change. For Δ=A/D
in lowest terms, p^v||D, the p-primary numerator
of Δ/p^a is A(D/p^v)^(-1) modulo p^(v+a), reducing
to the original numerator mod p^v; CRT gives exact
embedding. When Δ is p-integral the lifted primary
may or may not appear, depending on the true numerator
and deck, not just the fractional phase. Zero lag
has trivial order. Probe checks fresh prime birth
lag amplification at p,p² covers and retains all
actual raw rational marks. This uses DLG-05/06,
not a new prime-distribution claim. Denominators
still do not bound real angular spacing.

## HA-04 — Cyclotomic impulse projectors on actual chronological population

For a declared cover q with angular period q and
holonomy a mod q, the impulse comb
Σ_(n∈Z) e(an/q)δ(x-n) obeys g(x+1)=e(a/q)g(x).
Its Fourier coefficients on the q-fold cover are
1 for k≡a mod q, otherwise 0 (if using Fourier
series coefficient of a comb per q interval, divide
by q before summing the q impulses). For real signals
pair conjugate a and -a, except self-conjugate
0 or q/2. The q=2 odd comb of RTP is recovered.
A finite physical resonator is not identified with
this abstract signed field.

For actual window I=[N,2N), length N, define
S_N(h)=N^(-1)Σ_(j∈I)e(hγ_j). On the circle of
length q set the complex signed measure

    I_(q,a,N) = (1/(qN)) Σ_(j∈I) Σ_(l=0)^(q-1)
                       e(al/q) δ_(qγ_j+l mod q).

Fourier moment at k, relative to e(-kx/q), equals
S_N(-k) if k≡a mod q and zero otherwise.
This is a phase-addressed observation of the same
population, not the raw lift V_q of HA-01. The
finite measure normalization is explicit; no new
arithmetic phases are inserted into the source.

For 0<r<1 define

    E_(q,a)(r)=Σ_(h≡a mod q) r^|h| |S_N(h)|².

Poisson smoothing multiplier r^(|k|/2) on normalized
Haar dx/q gives precisely ||smoothed I_(q,a,N)||²
=E_(q,a)(r). The complex twists become orthogonal
angular selectors. For q|r' (r' here an integer cover,
not Poisson radius) each sector is the orthogonal sum
of all residue refinements modulo r'. CRT for coprime
q1,q2 makes the projection the product of the two
compatible residue projections, with shared phase
and orientation retained. Equivalent periodic-space
projector on Fourier h:

    Π_(q,a)=q^(-1) Σ_(l mod q) e(-al/q) T_(l/q),

where T_x acts as F(t+x), and has symbol e(hx).
Π_(qr,a)=Π_(q,a mod q) Π_(r,a mod r) for coprime
q,r. For each divisor d|q, the sum over exact
character order d has kernel coefficients c_d(l)/q
with c_d(l)=Σ_(gcd(a,d)=1) e(al/d) (real), from
the character sum. In particular primitive indicator

    1_(gcd(h,q)=1)=Σ_(d|q,d|h) μ(d)

follows by inclusion-exclusion, making the exact
signed Möbius projection Σ_(d|q) μ(d) Π_(d,0).
At p^v the conductor p^a layer (1≤a≤v) is
Π_(p^(v-a),0)-Π_(p^(v-a+1),0); conductor 1 is
Π_(p^v,0). Sum of all layers is identity. These
signed differences are projectors, not guarantees
of small fluctuations. No duplicate counting
or summing independently chosen prime observations.

Let K_r be RTP's Poisson kernel. Then, exactly,

    E_(q,a)(r)=1/q Σ_(l mod q) cos(2πal/q)
       [N^(-2) Σ_(j,k∈I) K_r(γ_j-γ_k+l/q)].       (HA-4)

The terms with l and q-l are conjugate under real
paired kernel; sine cancels. The actual chronological
phase differences are retained. All sector energies
nonnegative, sum to E(r), and refinements conserve
energy. The probe computes the signed kernel with
outward rational interval arithmetic and verifies
refinement, CRT controls and closed uniform-root
sector values. It does not assume independent
source CRT phases.

## HA-05 — Uniform signed transport of sector energies (all q)

We strengthen RTP-11 (total relative energy transport)
to transport a complete vector of angular sectors with
a uniform error independent of q, even q growing with
N. Let r=e^(-1/R), R≥1, define E_N(R) as in RTP,
and vector E_(q,N)(R) with components HA-04.
Define folded vector H_(q,N)(R) analogously on
S_N(bh). The actual shifted phases are γ_(j+1).
Their difference from folded phases bγ_j modulo1
is the real correction f_j. Let A=max f-min f
≤1024b/N from native CV-01. Subtract the common
min f from the folded phase; this changes each Fourier
amplitude by a common unit factor, not any sector
energy. Keep that common rotation in the tagged
history. Compare shifted population x_j=γ_(j+1)
to x_j(λ)=x_j+λ δ_j with δ_j=f_j-min f∈[0,A].
At λ=1 we get the rotated folded population.

In the weighted Hilbert space of Fourier amplitudes
U_λ(h)=N^(-1)Σ e(h x_j(λ)), norm²=Σ r^|h||U|²,
all differentiation termwise justified by exponential
summability. With P=K_r, the derivative energy is

    ||U'_λ||² = -N^(-2) Σ_(j,k) δ_j δ_k
                    P''(x_j(λ)-x_k(λ)).

This can be signed pairwise. For
D=1-2r cos(2πx)+r², P=(1-r²)/D,
|D'/D|≤2π sqrt(r)/(1-r) follows by
D=(1-r)²+4r sin²(πx) and 2uv≤u²+v².
|D''/D|≤8π²/(1-r)².
Hence |P''|≤16π² P/(1-r)². Positivity gives

    ||U'_λ|| ≤ (4π A/(1-r)) ||U_λ||.

By RTP-09's pair triangle bound
||U_λ||≤(1+8rA/(1-r))||U_0||. Integrate from
0 to1. The actual shifted vs unshifted window
endpoint norm difference is ≤2 sqrt((1+r)/(1-r))/N
≤J=4/[N(1-r)], and each population norm≥1.
Consequently, for X rotated folded, Y native original,

    ||X-Y|| ≤ κ ||Y||,
    κ = [16 A/(1-r)] [1+8rA/(1-r)](1+J)+J.         (HA-5)

Use 4π<16. This is explicit finite, no assumed cancellation.
For orthogonal residue projections P_a, their squared
norm changes satisfy

    Σ_a | ||P_aX||²-||P_aY||² |
      ≤ Σ_a ||P_a(X-Y)|| (||P_aX||+||P_aY||)
      ≤ ||X-Y|| (||X||+||Y||)
      ≤ κ(2+κ) ||Y||².

Thus for each q, including q growing with N,

    ||H_(q,N)(R)-E_(q,N)(R)||_1
        ≤ κ(2+κ) E_N(R)
        ≤ C (R/N) E_N(R),  1≤R≤N.                    (HA-6)

Second inequality uses A≤constant/N, (1-r)^(-1)≤1+R,
and R/N≤1, absorbing fixed constants. This is
signed selected energy transport not merely a
compared histogram or complete cyclotomic average.
It does not bound original E_N(R). Exact finite
sector intervals compare left upper to first
proved bound lower (non-vacuous direction of
interval inclusion). Actual f oscillation, both
endpoints and common rotation retained.

## HA-06 — Arithmetic sector renewal and selected sieve

For every q, let T_(b,q) be the nonnegative
pushforward of a residue vector along a->ba mod q:
(Tv)_c=Σ_(ba=c mod q)v_a. It preserves total mass
and has l1 operator norm ≤1 even for signed vectors.
It is a permutation for odd q and merges fibres for
even q, with exact loss on fixed deck label
gcd(b,q). The labels are angular harmonic residues,
not literal source deck values. CRT decomposes T;
odd orbits have period dividing ord_q(b), dyadic
labels acquire four factors of 2 per fold until zero.

Define vector B_(q,N)(Q) by angular primitive
harmonics b∤h, weighted e^(-|h|/Q), and h mod q.
Split the nondivisible and divisible-by-b sectors:

    E_(q,N)(Q)=B_(q,N)(Q)+T_(b,q) H_(q,N)(Q/b).

This is exact for ALL q, even when T not injective.
No inverse at a nonunit residue. At Q=b^L≤N, apply
HA-6 and iterate, using monotonic total energy
and contraction of T:

    E_(q,N)(Q) =
       Σ_(t=0)^(L-1) T^t B_(q,N)(Q/b^t)
       + T^L E_(q,N)(1) + R_(q,N),
    ||R_(q,N)||_1 ≤ C Q/[(b-1)N] E_N(Q).          (HA-7)

This is a coupled signed sector renewal uniform
over every q, including arbitrary growth. For odd q
it is an explicit weighted sweep along multiplicative
cycles; for even q the correct direction is merging
and signed unresolved carry, not pretending a
permutation. Refines RTP-13's total estimate by
transporting all observable angular distinctions, with
sublinear relative defect at mesoscopic Q=o(N).
Finite tests use independent joint lcm residue sectors
for B, fold at r^b, and refine the full E vector
at 2q. No artificial wrap or source perturbation.

A useful selected prime-bank criterion follows via
arithmetic counting, with no Galois average. For
distinct odd primes p in a finite bank P, let

    B_p(Q)=Σ_(b∤h, p∤h) e^(-|h|/Q)|S_N(h)|²,

an actual positive sum of joint angular sectors.
For 1≤|h|≤H, at most log H/log p_min members of
P divide h. With u=|P| and η=log H/(u log p_min)<1,

    (1-η) B_N(Q)
      ≤ u^(-1) Σ_(p∈P) B_p(Q)
         +(1-η) 2(1+Q)e^(-H/Q).                   (HA-8)

Indeed each retained h has ≥(1-η) fraction of
primitive prime selectors, and |S_N(h)|≤1 bounds
the geometric tail. At H=ceil(3Q log(2Q)),
u log p_min≥2 log H, the tail is O(Q^-2) and
η≤1/2. Thus average SELECTED B_p=Q^o(1) forces
1+B_N=Q^o(1), and conversely follows from it.
Together with RTP-14/08 (at cofinal Q=b^L=o(N)),
this is another equivalent selected classification.
It is not derived by complete unit or lift-fibre
averaging. If all p>H each prime sees essentially
the whole target, so a large fresh prime does not
give a shortcut. A fixed finite odd projection can
miss all Fourier harmonics divisible by its modulus:
uniform 15th roots invariant under b=16, all primitive
15-sectors zero, S(15)=1. Analogous product grids
defeat any fixed finite bank. The bank must actually
cover the selected growing harmonic aperture.

## HA-07 — Native sparse common-cover conditional Fourier frame

This theorem concerns a common cover of a whole
chronological population, not separate pair-dependent
prime packets. Take a genuine late relative half-shell
I=[N,N+T), T=floor(N/2), or any finite chosen window
where the common packet below certifies enough order.
Write J0=D_N, J1=D_(N+T-1). CV-06 protects odd primes
p>5, p=1 mod4, 2(J1+1)<p≤8J0, (also its P3 class).
Require p∤(b-1)m. Every such p has exactly one
literal earlier pole of valuation one, and the whole
window preserves the primary

    [p Ω_j]_p=(b-1)m b^j ρ_p, nonzero.

No new p-denominator term occurs during the window;
co-transported f aggregate p-integral. For lag t
the primary difference loses p iff p|(b^t-1).
This is inherited literal CV/DG data.
On the macroscopic half-shell, J0=N-O(log N),
J1≤(3/2)N+O(log N); classical fixed-modulus
PNT-AP as in CV gives log product of P1 =
(5/2-o(1))N. The lost-prime product for every
nonzero t<T is ≤b^t-1, log ≤(log b)N/2.
Therefore the full common packet has multiplicative
order of b at least T (all lag differences have some
surviving protected p). Conditional only on the
inherited cut bound and classical PNT-AP; the
finite statement needs neither prime asymptotics
nor approximate source values.

**Sparse bank lemma.** From any finite packet whose
combined multiplicative order ≥T≥2, select primes
greedily whose orders increase the accumulated lcm
until d≥T. Each strict divisibility increase is
at least a factor two, so at most ceil(log2 T)
distinct primes suffice. Let q be their product,
d=ord_q(b). Then q≤(8J0)^ceil(log2 T) for the
packet range, hence log q=O(log² N) on relative
shells. This is an upper bound only, often one or
two genuine primes suffice. If the single primes
all have periods<T but their lcm≥T, each separately
aliases the window; the joint bank is injective.
The exact finite probe deliberately chooses such
a genuinely coupled two-prime control.

Let D=lcm_(j∈I) den(Ω_j); all DΩ_j integers.
For p|q the exact exponent in D is 1, since the
unique pole gives nonzero residue in every row.
Define a_j=DΩ_j mod q. Their p-primary addresses
a_j mod p=(D/p)[p Ω_j]_p, so a_(N+r)=a_N b^r
mod q, with a_N a unit. Since d≥T, the T addresses
are distinct. The common lifted phase θ_j=Ω_j/q
has denominator dividing M=Dq; actually lcm
of its row denominators =Dq (all q primes gained
one power; others unchanged). No changes to source.

**Conditional complete fibre frame theorem.** For ANY
integer h0, arbitrary complex weights c_j on the
actual tagged rows, define

    L_(h0)(s)=Σ_(j∈I) c_j e((h0+D s)θ_j),
                      s mod q.

Then

    (1/q) Σ_(s mod q) |L_(h0)(s)|²
        = Σ_(j∈I) |c_j|².                          (HA-9)

Proof: e(D s θ_j)=e(s a_j/q). Orthogonality of
characters of Z/q, with distinct a_j, kills every
offdiagonal. All h0 and weights retained exactly;
equivalently the conditional character Gram is
the identity. For c=1/T this is exact energy 1/T,
uniform in h0, not just small average over an
unconditioned ensemble. This is **complete
conditional lift-fibre cancellation** of the native
roots. It neither changes actual observed time
nor presumes iid primitive phases. At finite q the
proof uses exact residue injection, not a numerical
sum of huge roots. It gives an authenticated sparse
cover realizing simultaneous pair discrimination.

**Primitive unit-frame theorem.** Also

    (1/φ(M)) Σ_(h mod M, gcd(h,M)=1)
            |Σ_(j∈I)c_j e(h θ_j)|²
        = Σ_(j∈I)|c_j|².                           (HA-10)

For j≠k some p|q has differing a_j mod p. The
actual lag Ω_j-Ω_k has valuation -1 at p, so the
lift θ_j-θ_k has valuation -2. Since p²||M,
the numerator M(θ_j-θ_k) is a unit there.
CRT factorizes the complete primitive unit
character sum into prime-power Ramanujan factors
with invertible multipliers. The p² factor
vanishes: the sum over all residues and the sum over
multiples of p are each zero for a unit numerator.
Thus no offdiagonal remains. For all other powers
their factors, signs and residues are still retained;
no independence hypothesis beyond complete finite
character product. This strengthens the distinction
between selected vs full Galois statistics (PF-09):
by one actual prime-power cover increment one can
get exact zero instead of asymptotic small trace.
The theorem is on a shared bank and a common M,
not unrelated pair-dependent averages.

**Selected boundary:** at native h, choose h0=q h,
s=0 in HA-9. Then e(qh θ_j)=e(h Ω_j)=e(hγ_j).
This is a single specified fibre element. HA-9
does not bound its value beyond trivial norm
(its square can be q times the mean, and q≥T).
In HA-10 the same h=q h lies outside unit sector
when q>1; no licensed substitution. A coherent
weighted vector c_j=e(-h0 θ_j)/T has L_(h0)(0)=1
despite exact HA-9 mean 1/T; this is a comparison
of allowed weights, not a modification of the source.
This quantifies the missing *coherent selected*
projection, not a failure of the Fourier frame.

## HA-08 — Origin falsifier, future carry and next bound

Apply DLG-08's same exact forcing wrong rational
seed on a finite late window. It preserves every
genuine primary at observed primes (q bank outside
extra complement), exact Gamma word and all Mellin
coefficients, but sets W'=0 and w'=0 in the window.
The new common denominator D' may differ; the
protected p exponents remain one; because differences
have the same old p primary, the lifted addresses
D' Ω'_j mod q stay distinct. Therefore HA-9 and
HA-10 still hold exactly for this wrong-seed bank.
The probe recomputes actual D', residues, and
combined cover modulus. It does not claim changing
literal root phases is permissible; it proves
these frame identities alone are insufficient to
select the true zero-origin real orbit. DLG/CV
show a fixed rational anchor preserves asymptotic
normality, whereas this comparison can vary the
anchor by window. Coherent completion and finite
deck inversion also do not authenticate an arbitrary
profinite seed. All source/seed/extra support and
missing data explicitly typed.

The next selected theorem can now be phrased without
ever collapsing a local solenoid or discarding debt:

    1+B_N(Q) = Q^o(1),   Q=16^L=o(N), L→∞,

or HA-8's bank-average selected primitive criterion.
RTP-14 and CV-03 then prove base-16 normality of π.
HA-7 transports the entire angular sector vector
with relative error O(Q/N); HA-9 supplies exact
orthogonal conditional fibre lifting and actual
sparse common-bank discrimination. The missing
step is a selected projection estimate, e.g. a
bound on the actual fibre values h0=qh,s=0
at the required harmonics using Gamma, zero
origin and all marked residues. The wrong-seed
frame shows no proof can discard that boundary.
Selected primitive bound remains OPEN. No RH or
physical solenoid claim.

Carry ledger: full raw Ω, W, γ, signed w and f
including literal four-pole and plateau histories;
future affine tail bound; seed and zero-origin
authentication, cover compatibility and exact branch
choice, shared real base and profinite decks, every
primary numerator/order and lifted p-exponent,
sparse bank and unselected complement, common D
and M, order and address collision ledger,
all conditional fibre and primitive unit ensembles
explicitly distinguished from selected s=0,
all angular residue sectors and refinements with
signed kernel/interval errors, actual endpoint shift
and common force rotation paid, modulo-b merges
and cofinal aperture budget. No missing coordinate
silently set to zero. No changes to authentic CRT.
