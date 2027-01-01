# PRINCIPIA FLUXUS TRINITARII
## Fixed-source chronological phase coercivity, shell debt and paid first-passage rigidity

**Research-only.** Direct child of PRINCIPIA CONSERVATIONIS TRINITARIAE
(#1154, c445a2a014304dad90b77685015ee92fa87ae143). Retain DV (#1152),
QC (#1150), KQC (#1147), RC (#1133), and read-only
RENORMALIZATIONIS CAUSALIS (07db29f8cc875265ef8b581fe5d092bda7630866).
[Claims](CLAIMS.md) · [Receipt](receipt.json) · [Validation](VALIDATION.md) ·
[Sources](SOURCE_BLOBS.txt) · [Diagram](flux.svg).
No physical gauge theory, universal Collatz theorem or main merge.

**Steelman.** Sibling triples cancel exactly, but a performed path selects one
vertex. Seek a native coercive current without supposing the selected vertices
are balanced. The answer is an exact raw odd-sector projection, a nonnegative
shell-debt decomposition, a bounded expansion-current budget under a checked
source-relative tilt ceiling, conditional high-altitude tails, and a
first-passage paid decoder. The missing upper bound is on *raw* selected flux.

## FT-01 — Categorical chronological current [PROVED LOCAL]

Fix original positive odd x=x0 and its literal Worldline x_i, a_i=v2(3x_i+1),
2^a_i x_(i+1)=3x_i+1. In the marked path category of AG-1/DV-01, keep
occurrences indexed by the actual source, context, chronological cut and
complete carry. On the finite set of executed arrows use Z[omega]-valued
measures (omega primitive cubic root), as in CT-03 and RN01. Pushforward along
a report sums weights on fibers, so composition and identity are exact by
finite summation; the universal property of the free module on occurrences
gives unique extension from point weights. A new history requires lawful
source/context sewing; neither equal residues nor an algebraic sibling
rotation certifies two occurrences to be the same.

Use CT's co-terminal current J_y(k)=2y omega^x. On actual edge x_i→x_(i+1)
divide by the strictly positive receiver amplitude 2x_(i+1), yielding
departure phase omega^x_i. The arrival phase omega^x_(i+1) is a read of
the actual endpoint, not an additional unperformed edge. At cut N,

    Z_arr - Z_dep = omega^x_N - omega^x_0.

This is an exact boundary coboundary on the same chronology. On completed
edges, x_(i+1)≡2^(-a_i)≡(-1)^a_i mod3, so arrival lies in the two nonzero
phase slots. Define e_i=1 for arrival residue 1 (a_i even), o_i=1-e_i for
arrival residue 2 (a_i odd). With O=sum o_i, E=sum e_i, N=O+E,

    Z_arr=E omega+O omega²=(-O,E-O) in basis (1,omega).

Thus minus the first coefficient is a nonnegative chronological odd-sector
flux O_N, not an average; the second coefficient records E-O. The trace of
every arrival phase is -1, so complete triple neutrality cannot occur on
nonempty actual arrival histories. Root receives residue 1, however, so
trace alone does not distinguish the root. Odd projection does.

**Root equivalence.** For every positive odd source, O_N remains bounded as
N→∞ iff the orbit reaches 1. If it reaches 1, subsequent a=2 and o=0. If O
is bounded, eventually all a even, hence a>=2; while x>1, T(x)<x, so the
positive odd orbit must reach 1. This also applies after stripping the
initial factor of 2 from any positive even source. It does not bound O
for unknown source; a finite prefix without root is unresolved.

## FT-02 — Native reserve and signed phase/seam transport [PROVED LOCAL]

On the actual edge define a0(x_(i+1))=1+e_i and inverse index k_i,
with k_i=3q_i+s_i, q_i>=0, s_i∈{0,1,2}. CT-02's shared trit is the
rank k mod3, recovered from the relative normalized seven chart with
the parent-dependent origin. Do not confuse this slot with raw x mod3.
Then exactly

    a_i=1+e_i+2s_i+6q_i.
    2-a_i=o_i-2s_i-6q_i.
    r_N=2N-V_N=O_N-2K_N=O_N-2Σs_i-6Σq_i,
    K_N=Σk_i, V_N=Σa_i.

The clock debt is nonnegative: O_N>=r_N and all shell windings are
retained. This is the desired chronological correction to a naive
neutral inverse-triple sum. Composition is additive on contiguous
increments with the same marks; the cumulative r still uses same-origin
clock. At each cut retain A_i=3^i, B_i=2^V_i, C_i with
B_i x_i=A_i x+C_i and C_(i+1)=3C_i+B_i.

If all states >=m>=3, RC-01's exact product gives

    2^r_N=(x_N/x) ∏_(i<N) 4/(3+1/x_i)
          >=(x_N/x) (4m/(3m+1))^N.
    2^O_N >= 2^r_N.

Before strict descent below x>=3, O_N>=r_N>N/4, since (6/5)^4>2.
For a nonroot full orbit all states >=3, so raw O_N grows at least
N log2(6/5)-log2(x/3). This is a chronological lower, not upper bound.
Let alpha=log2(4/3), tilt L_N=1+C_N/(3^N x). Then exactly

    O_N-2K_N-alpha N = log2(x_N/x)-log2 L_N.

On a hypothetical injective escape, RC-07 gives bounded L_N and x_N→∞:
O_N-2K_N-alpha N→+∞, hence even before compensating shell debt the odd
sector must sustain at least alpha asymptotic fraction. No iid
valuation law or equal trit occupation assumed. For a nonroot
periodic tail the excess instead has negative linear drift.

**Seven path lift.** Let c7(t) in {0,1,2} be exponent of chi7 of normalized
seven unit, chi7(3)=omega, chi7(2)=omega². Since 3x_i+1=2^a_i x_(i+1),
with both unit normalization and valuation retained,

    c7(3x_i+1)-c7(x_i) ≡ 2a_i+c7(x_(i+1))-c7(x_i) mod3.

Choose the integer lift on the right using the actual rank. Summing gives
2V_N+c7(x_N)-c7(x_0); base-phase transport and wrap not dropped. The
unwrapped lift is a declared gauge choice using the actual word, not
an independent source of rank information. CT's relative sibling cubic
phase remains invariant; this is its chronological change-of-state
seam companion, not a global conservation of the sibling invariant
between different parents.

## FT-03 — Exponential shell coercivity from actual Ward height [PROVED LOCAL]

Use QC/DV h_i=3^i x/2^V_i and ordinary j_i=1/(3h_i).
Expansion frame -1 has J_i^-=(2^a_i-2)j_i>=0.
With e=e_i, s=s_i, q=q_i, the cleared forcing decomposes exactly:

    2^a-2=2(2^e 4^s 64^q-1)
          =P+S+D+M,
    P=2e, S=2(4^s-1), D=2(64^q-1),
    M=2[e(4^s-1)+e(64^q-1)+(4^s-1)(64^q-1)
          +e(4^s-1)(64^q-1)] >=0.

Every term is chronological and paid by the actual expansion charge.
In particular 2^a-2>=2e+6s+126q (Bernoulli for powers 4 and 64).
The shell q costs exponentially, not merely 6 raw binary ticks.
Do not discard M or confuse this weighted charge with reserve debt.

At a nonempty no-descent prefix x_i>=x>=3 and declared strict
L_N<R, exact telescoping of DV gives

    B_N=ΣJ_i^- = L_N-1-1/x+1/h_N
        < (R-1)(1+1/x).

Since h_N=x_N/L_N, 1/h_N<=L_N/x proves the bound. This also holds
on the empty prefix. Whether R is an externally certified uniform
ceiling or verified only on the current prefix is a necessary mark.

For every H>0 and integer Q>=1 the *actual selected* window satisfies

    Σ_(h_i<=H) (2e_i+6s_i+126q_i) <= 3H B_N,
    #{i:h_i<=H, q_i>=Q} <= 3H B_N/[2(64^Q-1)].

Proof: multiply each nonnegative lower forcing by j_i>=1/(3H) and
sum; Q threshold uses D_i>=2(64^Q-1).
Equivalently each shell q>=1 must arrive on an incoming altitude
h_i>=2(64^q-1)/(3 B_N), if B_N>0. Replace B_N with the strict
source cap to obtain a strict lower altitude bound. The count
cap is floored for exact computed B_N. No bound on the total number
of q at unbounded altitude. For free a=1, e=s=q=M=0, J^-=0,
but o=1. Root a=2 has e=1, o=0, and J^->0. These are mandatory
null and opposite controls.

The normalized ternary odd weight at a fixed actual cut is
o_i j_i. If N pre-descent steps meet a bounded maximum altitude H,
Σ o_i j_i>= O_N/(3H)>N/(12H). Since Σ j_i=L_N-1<R-1,
H>N/[12(R-1)]. This is a necessary height price, not a contradiction
to escape; no assumption of all-time bounded altitude.

## FT-04 — Conditional high-altitude flux and renewal tails [PROVED LOCAL]

Use inherited RC-07 origin-refined equal-time-separated occupancy,
#S∩[1,2^j] <=128·2^(39j/40). A genuine injective shortcut orbit
has equal-time separation; its accelerated odd suborbit inherits
it. A finite prefix of distinct states which might later merge is
NOT by itself an equal-time-separated set. The imposed full-orbit
hypothesis is essential.

For dyadic l>=0, band [2^j,2^(j+1)) contains at most
256·2^(39j/40) states. Since (64/63)^40<2, t=63/64>2^(-1/40),
so

    Σ_(x_i>=2^l) 1/x_i <= 16384 t^l = G_l,
    Σ_(x_i>=2^l) b(x_i)/x_i <= G_l(l+64),

where b(t)=v2(t+1)-1>=0 (RC-05); in the band b(x_i)<=j+1,
and Σ_(j>=l)(j+1)t^j=t^l[(l+1)/(1-t)+t/(1-t)^2].
Constants are rational, deliberately loose. No distribution fit.

On an injective orbit, RC-07 bounds L_i by finite R>=1 (choose any
valid ceiling). For cuts h_i>=2^l, x_i>=2^l and 1/h_i<=R/x_i.
Consequently ordinary current and its odd projection have a high
incoming-altitude tail <=R G_l/3. At receiver height h_(i+1),

    J_i^-=(1-2^(1-a_i))/h_(i+1) <=1/h_(i+1).

So high *receiver*-altitude expansion current and its nonnegative
shell-debt portion each have tail <=R G_l. Do not exchange
incoming and receiver cut without accounting for discharges.

The RC-05 renewal injection is rho_i=0 at a=1, else
b(x_(i+1))-(a_i-2). It obeys

    Σ rho_i=r_N+b(x_N)-b(x_0).

The raw sum is not bounded by the charge argument. For a single
common weight w_i=1/max(h_i,h_(i+1)), positive absolute part
is <=b(x_(i+1))/h_(i+1). Negative absolute part <=(a_i-2)_+/h_i
<= (3/2)J_i^- since 2^a-2>=2(a-1). Therefore on the joint
window min(h_i,h_(i+1))>=2^l,

    Σ |w_i rho_i| <= R G_l(l+64+3/2).

This is weighted fixed-source renewal-variation coercivity, with
a decaying high-altitude bound and full signed local injection.
It applies only under the stated injective and uniform tilt
hypotheses. It does not assert positive renewal, independent
occupation or a rate in raw time. Raw cutoff along chronological
time tends to the high-altitude domain if the orbit is injective,
but no quantitative schedule for that convergence has been proved.

**Flux trichotomy** for every full positive odd trajectory
(two axes, not an algorithm from finite data):
- Root tail: raw O and weighted odd Σo_i j_i both finite (o=0 thereafter).
- Nonroot periodic tail: raw O diverges by FT-01; a period contains
  an odd a, else all states would strictly decrease. Over one period
  gain 3^n/2^V<1 since positive carry and equal actual endpoint.
  Thus h decays geometrically and Σo_i j_i diverges.
- Injective orbit: raw O diverges, weighted odd finite by RC-07/FT-04.
A non-injective trajectory is eventually periodic by determinism;
these exhaust possibilities. This is a ternary phase refinement of
RC's reserve trichotomy; it excludes neither survivor.

## FT-05 — Adversarial chronological supply [PROVED LOCAL / REFUTATIONS]

For every N the real source x=2^(N+1)-1 executes N free a=1
steps (full x_i+1=2^(N+1-i)3^i). Then O=N, r=N, B_N=0,
Σo_i j_i=(1-(2/3)^N)/x <1/x. Arbitrarily large raw phase
flux at arbitrarily small weighted flux, even before descent.
Sources vary, so no claim of a fixed diverging trajectory.
It refutes a source-independent raw upper bound from charge alone.

RC-05's inherited free recharge: for k=5 mod6, let
x=4(2^(k+1)-1)/9-1, word (1,2,1^(k-1)). On its a=2 edge,
zero reserve increment but b(receiver)=k-1, renewal k-1.
All states stay >= original source, O=r=k at final cut.
Verified again with exact rows. Thus a local zero reserve
price or fixed cubic phase is not a raw bound on renewal.
The weighted variant FT-04 retains the source height.
Repeated root laps have unbounded ordinary and expansion
charge but zero odd-sector current. A complete alternative
triple is neutral while source 3's selected arrival is omega².
None is evidence of a nonterminating positive nonroot source.

## FT-06 — Paid chronological shell tape with native Gamma/Talisman [PROVED LOCAL]

At each executed edge retain receiver phase (1 or 2), slot s,
unwrapped quotient q and all prefix ticks, original source,
states, carry, reserve/injection, four forcing terms,
relative seven phase. Retain numerator AND denominator of
each exact rational height/current (including renewal weights);
never divide by a modular nonunit. The arithmetic reconstruction
uses integer lanes. Native AO-2 G_z=(I-16 L_-)^(-z), integral z,
acts on every finite chronological lane; G_-z is inverse at
constant modulus. Use actual paired Talisman turns via
paid_read, CRT sew and invert Gamma. Retain full raw and
dressed values and modular readbacks. Slot, reserve, renewal
and forcing residual identities are checked. Nonlinear ratios
and valuation extraction are not claimed to commute with
Gamma. No future-source or BBP-time inference.

**Three-lane independent decoder.** Given original source x,
public N,V and paid residues of just receiver phase, slot s,
and unwrapped quotient q on N actual cuts, reconstruct
a=1+e+2s+6q. For general word, q_i<=floor((V-N)/6)
since all a_i>=1. If M exceeds this bound (and M>=3),
each lane uniquely decodes; verify sum a_i=V, literal replay
from x and receiver phases, regenerate every prefix carry.
No word, state, carry or prefix V lane is an input to this
decoder. These are finite supplied readouts, not a faster
oracle for unobserved Collatz future.

**First-passage advantage.** Public first reserve k>=1
strictly before descent, source x>=3, r_N=k. At each
previous cut r_i<=k-1 by first hit and no skipped levels.
RC-01 yields a_i<=r_i+1<=k (nonempty next safe r>=1).
Therefore q_i<=floor((k-1)/6). Use the minimum of the two
bounds; verify claimed first passage and no descent after
decoding. Complete first-passage horizon is independently
finite by RC-01, not proof of descent. Actual x=10087:
N=57,V=88,k=26, endpoint 51191. Generic bound floor(31/6)=5
would require M>5; first-passage bound floor(25/6)=4
allows native M=5 at its birth. Receipt verifies complete
carry recovery. This is a genuine reduction in aperture
required by the conservative decoder, not a lower bound
on the absolute information-theoretic minimum.

**Hostile finite-bank alias.** At any fixed supported bank M
choose L positive multiple of 6M and component totients.
CT-06 words (1+L,4) and (1,4+L) bind root 1 from distinct
actual positive odd sources with N=2,V=L+5. Receiver phase
pairs (2,1) and slot pairs (0,1) coincide; quotient pairs
(L/6,0) and (0,L/6) are identical mod M. Carries too coincide
mod M. This shows the three ordered lane residues without
source identity or quotient bound are ambiguous even among
true root paths. At M=7, L=42; verify both full sources
and reject the unpaid bound. For known x deterministic
replay would of course reveal its history; no claim of
distinct full histories with the same source.

## FT-07 — Remaining source-native wall [OPEN]

We now have a coercive lower bound on raw chronological odd flux
and a source-relative upper bound on *weighted* expansion/shell
charge under the tilt ceiling; we have decaying weighted tail
bounds on the hypothesized injective survivor. The quotient between
raw and charged odd projection is 3h_i. Without a further bound
on that relative density (which grows on escape) a finite charged
sum does not force a finite raw count. The true source-native
target is a uniform bound O_N<=F(x) before first strict descent
(or on the full trajectory). The pre-descent version would prove
Collatz by RC-03 and strong induction, not derived here.
No amount of finite conductor admission or invertible Gamma
smoothing constitutes such an upper bound.

Next verdict-changing probe: on fixed-source renewal cuts use the
exact shell expenditure/receiver height and actual reset windows,
test whether common-trit restrictions force a positive charge
price per unit of raw odd flux at *unbounded* altitude. A viable
proof must survive FT-05 free recharge, FT-06 aliases, RN's
retrospective counterterms and VP-05 pole traps without pretending
the path chose all alternatives. Nonroot cycles separately need
integer cyclic obstruction. No physical quantum evidence.
