# PRINCIPIA COMPENSATIONIS VIRTUALIS

## Signed parity-pole transport, compulsory dyadic compensation, and the exact primitive renewal obstruction

2026-12-31 · exact additive child of #1240
(87e2f9d0eafc747409db71b29ec039abe9407c36).
Native inputs: primal J*0 integer ranks, CT's coherent carrier
window permutation and rank Gamma, IT's ternary Borwein
forms, CP primitive pair admittance, and PI-03 pressure.
No prior source record is replaced.

The central result is stronger than a decomposition of
the accelerated valuation drive. The actual microclock
signal is a signed *two-pole* transition, with an exact
nonnegative integer rank at BOTH poles. It can be decoded
losslessly and has a compulsory finite renewal horizon.
Every nonzero rank undergoes exact dyadic compensation
at its next nonneutral event. The real sign, however,
need not be negative; we derive the precise local
mantissa class for actual positive-burst compensation and
the remaining unconditional global obligation.

## CV-01 — The two-bit signal is the native virtual-pole ledger

Use U(y)=y/2 for even y and (3y+1)/2 for odd y on positive
integers. CT constructs its exact microclock parity prefix
from the static dyadic permutation, not an orbit oracle.
Write y_l for the state, b_l=y_l mod2, m_l=Σ_{j<l}b_j,
q_l=2^l/3^m_l, W_l=q_l y_l. The initial positive odd
source x=2z+1 has b_0=1 and z=(x−1)/2.

For the literal microclock rank (at either pole) define

    r_l=floor((y_l−1)/2),
    y_l=2r_l+2−b_l,
    R_l=q_l r_l.

The two integer atoms r=0 are y=1 and y=2: the raw
root cycle. The pole records which of the two encodings
is actual. The raw centered rank (y−1)/2 is half-integral
at even y; removing its half-unit boundary debt is essential.

The ordinary micro activation and discharge are

    g_l=b_l q_l/3,   d_l=(1−b_l)q_l/2.

They obey W_(l+1)−W_l=g_l and
q_(l+1)−q_l=−g_l+2d_l. For a primal odd origin the
raw cumulative G_L=Σg_l, D_L=Σd_l (l<L) satisfy
W_L=x+G_L, q_L=1−G_L+2D_L.
But pairing the odd activation with the NEXT even debit
requires the boundary term

    β_l=(1−b_l)q_l/2,
    shifted D_L=D_L+β_L−β_0.

For arbitrary positive initial y, r_0=floor((y−1)/2)
and β_0 can be nonzero; the corrected formula is
R_L=r_0+G_L−D_L−β_L+β_0.
At an odd primal boundary β_0=β_L=0.

Since q_(l+1)/2=2^l/3^m_(l+1), define

    ω_l=q_(l+1)/2,
    s_l=b_l+b_(l+1)−1 ∈ {−1,0,+1}.

Then exactly

    g_l−d_(l+1)=s_l ω_l,
    R_(l+1)−R_l=s_l ω_l,
    R_L=r_0+Σ_(l<L) s_l ω_l.

This is the missing literal microscopic signed Gamma
convolution. Its sign table is:

| b_l | b_(l+1) | s_l | interpretation |
|---|---|---|---|
| 1 | 1 | +1 | unpaired activation |
| 1 | 0 | 0 | exact adjacent activation/debit cancellation |
| 0 | 1 | 0 | neutral return |
| 0 | 0 | −1 | excess dyadic discharge |

The paired charge is n_l=b_l(1−b_(l+1))ω_l.
With p_l=max(s_l,0)ω_l and c_l=max(−s_l,0)ω_l,
g_l=p_l+n_l and d_(l+1)=c_l+n_l. Thus no neutral
mass is lost by using the reduced signal. The signed
difference is not obtained by discarding raw carry.
For x=5, L=1 gives state 8, β_L=1/3; raw accumulated
discharge is zero but paired discharge is 1/3, and the
weighted integer rank is unchanged. Omitting that
boundary would invent one third of a rank.

## CV-02 — The reduced signal is lossless, with one orientation bit

Given the initial pole b_0, the exact inverse is

    b_(l+1)=1+s_l−b_l.

A string is admissible iff all reconstructed bits are
binary. Therefore a signed prefix of length L and b_0
determines L+1 parity bits, and conversely. The initial
odd pole gives exactly 2^L admissible signed strings:
via CT's dyadic permutation they distinguish all odd
residues modulo 2^(L+1). One extra parity bit is required
for the final paired edge. Appending an extra bit
projects to prefix in both representations, so these
are coherent finite maps, not an information-losing
smoothing. The exact ternary denominators follow from
the bit counts.

With no initial pole, a nonzero sign fixes the two bit
values at that position and propagation backwards fixes
the initial pole. An all-zero signal instead admits both
alternating orientations. This is an authentic boundary
orientation effect: the neutral observation alone does
not distinguish the two poles; no fourth independent
integer coordinate was added. A finite all-zero prefix
also does not certify the terminal root.

## CV-03 — The exact two-pole rank machine and uncompensated bursts

Since R_(l+1)=R_l+s_l q_(l+1)/2, the integer recurrence is

    2r_(l+1)=3^b_l r_l+s_l,
    b_(l+1)=1+s_l−b_l.

The numerator's parity forces
s_l=(2b_l−1)(r_l mod2). Consequently:

| pole | rank parity | next rank | next pole |
|---|---|---|---|
| positive b=1 | odd | (3r+1)/2 | positive |
| positive b=1 | even | 3r/2 | negative |
| negative b=0 | odd | (r−1)/2 | negative |
| negative b=0 | even | r/2 | positive |

This is the same positive-integer dynamics under
the bijection y=2r+2−b, not a new selection of words.
The negative pole literally removes a trailing binary
one; the positive pole injects the factor 3 and the
activation. Neutral even-rank steps switch orientation
without changing the Gamma-weighted rank.

At a nonzero rank r, let k=v_2(r+1), u=(r+1)/2^k.
Exactly k consecutive nonneutral edges of sign 2b−1
occur at the current pole, then a neutral transition.
The rank at the end of the burst is 3^(bk)u−1.
Proof: during each odd-rank edge r'+1=(3^b/2)(r+1);
the first even rank is reached exactly at k.
Empty bursts are legitimate. On the negative pole
a rank 2^k−1 is thus completely discharged to rank 0.
A burst of k positives at initial scale q contributes
q[1−(2/3)^k]; k negatives contributes −q(2^k−1).
Both statements retain all terms, not only the last
signed displacement.

More precisely, start an odd source at positive pole,
write r+1=2^k u with u odd (including k=0). A complete
positive burst, neutral switch, negative burst, neutral
return has negative burst length

    ℓ=v_2(3^(k+1)u−1)−1.

Indeed at negative entrance rank is
3(3^k u−1)/2, whose rank plus one is
(3^(k+1)u−1)/2. For q=1 the positive/negative reduced
masses of this pair are

    G=1−(2/3)^k,
    D=(2/3)^(k+1)(2^ℓ−1).

At arbitrary start scale multiply both by q.
The pair compensates its own activation iff

    2^(k+ℓ+1)+2^k ≥ 3^(k+1).

Define ℓ_*(k) as the least nonnegative integer satisfying
that inequality. Then exact real pair compensation is
equivalent to the single mantissa class

    u ≡ 3^(−k−1) mod 2^(ℓ_*(k)+1).

The proportion among odd residues in that full
modulus is 2^(−ℓ_*). This is a finite residue census,
NOT a law of independence of actual successive
mantissas. For every k≥1 both compensation and failure
are realized by positive integer sources. x=3
compensates (k=1,ℓ=2); x=11 does not (k=1,ℓ=0).
Thus a local orientation return is compulsory; a locally
compensating return is NOT compulsory. This is a
discriminating failure of the naive stronger mechanism.

## CV-04 — Exact compulsory renewal and primitive coercivity

At any positive microstate with r_l>0, put h=v_2(r_l).
Then the NEXT nonneutral edge is exactly l+h.
Proof: the zero-signal recurrence is
r'=(3^b/2)r, b'=1−b; binary depth falls by precisely one
each neutral step, so it reaches odd rank after exactly h.
The sign is (2b_l−1)(−1)^h. If r_l=0, the alternating
root pair persists forever and no later nonzero signal
occurs. There is no assumption of eventual root here.

Equivalently, the reduced dyadic tail identity is

    −R_l = Σ_{j≥l} s_j ω_j in Q_2,

with every nonzero term having valuation j. Because
the first nonzero cannot be cancelled by later higher
valuations, its dyadic valuation is exactly l+h.
At that event e, r_e odd, R_e/ω_e=3^b_e r_e is a
positive odd integer. Adding the signed unit makes
the numerator even:

    R_(e+1)=ω_e(3^b_e r_e+s_e).

Hence v_2(R) increases strictly at every nonneutral
event (or the residual becomes zero), and is constant
through neutral edges. Every nonzero rank is forced
to emit within a finite number of microclocks. This is
compulsory dyadic carry compensation, not monotone real
rank descent. New ternary carry can create additional
dyadic order beyond the original source length.

At an odd start x_i=2t+1, let t=2^h 3^d u,
gcd(u,6)=1, k=floor(h/2), ε=h mod2. In the native
Gamma scale Q_i, the first nonneutral weight is

    ω_e=Q_i (4/3)^k 2^ε/3,
    ω_e/(Q_i t)=1/(3^(k+d+1)u).

This gives the exact compulsory signed compensation
fraction of the primal rank. Native CP's pair maximum
M_i≥(x_i−1)/8=t/4 and Y_i=1/M_i imply

    h ≤ floor(log2(4M_i)),
    ω_e ≥ W_i Y_i/27,
    ω_e/(Q_i t) ≥ Y_i/12.

Here W_i=Q_i x_i and we used x_i≤8M_i+1≤9M_i.
These are real absolute-magnitude coercivities, valid
for either sign. They supply a primitive-admittance
renewal horizon even when the initial rank is not
exhausted. They do NOT supply a negative-sign bias.
The signed emission x=9 occurs positively after
two neutral edges; x=17 negatively after three.
The family x=1+2^(h+1) gives arbitrarily long neutral
prefixes followed by an emission; these are moving
origins, not an example of infinite nonrepeat.

## CV-05 — All-place closure versus automatic dyadic closure

At accelerated boundaries A_n (both endpoints odd),
the raw and shifted debits agree. Pairing microedges
within a valuation block a gives the original drive

    +p_i−p_i(2^(a−1)−1)=p_i(2−2^(a−1)),
    p_i=Q_i/3.

For a=1 the reduced block is a single +; for a=2
two zeros; for a≥3, a leading zero, a−2 negative
symbols, and a trailing zero. The common neutral mass
is p_i exactly when a≥2.
Hence cumulative raw activation G_n and discharge D_n
obey the exact two-lane identities

    G_n=W_n−x,
    2D_n=G_n+Q_n−1,
    R_n=z+G_n−D_n.

For any raw path, q_L and W_L tend to zero in Q_2
since y_L is integral and v_2(q_L)=L. Thus on the
initial odd rail the raw series converge individually
in Q_2 to

    G_∞=−x, D_∞=−(x+1)/2,

and the reduced signed ledger converges to −z. The
real raw series of a root path need not converge:
the repeated root pair carries equal growing activation
and discharge. The reduced series is instead finite
after actual merger.

There is a new exact discriminator at every odd prime.
Each nonzero signed microterm s_l ω_l has

    v_2=l, v_3=−m_(l+1), v_p=0 for p≥5.

If the root pair is never reached, CV-04 supplies
infinitely many nonzero terms; the odd-event count
m_l→∞ (positive integer even states cannot halve
forever). These terms cannot tend to zero at ANY odd
prime. Consequently, convergence of the UNGROUPED
reduced series at any odd prime is equivalent to finite
root merger. Grouped macrocoefficients can have prime
cancellations; this argument specifically requires the
retained microscopic signs and weights. For any
nonterminal microstate there is a finite next-term
witness within the binary-rank horizon to norm ≥1 in
every odd place. This does not prove the eventual
absence of such witnesses.

In the real place the three possibilities of CT/PI-03
persist. Eventual root implies finite reduced support.
On non-root cycle, R_l→+∞. On hypothetical infinite
nonrepeat, W_l→W∞>x, q_l→0 (also between odd
boundaries, where q is bounded by adjacent values),
β_l→0; R_l→W∞/2> x/2. Raw activation and discharge
then converge absolutely in real place with
2D_∞=G_∞−1, so G_∞−D_∞=(G_∞+1)/2>0.
Reduced sums also converge absolutely by domination.
At any odd clock i of a hypothetical nonrepeat, suffix
activation G_(i,∞) and discharge D_(i,∞) satisfy

    G_(i,∞)=Q_i+2D_(i,∞),
    R_∞−R_i=Q_i+D_(i,∞) ≥ Q_i.

This is compulsory *net future activation* on an
escaping path, not future real compensation. The
remaining proof must rule out exactly this mismatch of
places. Finite positive overshoot on a terminating path
does not witness escape.

## CV-06 — Primitive-weighted ledger, with the admittance connection retained

At odd boundaries use E_i=Y_i R_i (one half of the
native CP energy). Let p_i^+,p_i^- denote reduced
positive and negative masses of the block.
The exact transport equation is

    E_(i+1)−E_i =
       Y_i(p_i^+−p_i^-)
       + R_(i+1)(Y_(i+1)−Y_i).

The last term is signed admittance transport. It cannot
be discarded or counted as a fresh activation.
The implementation keeps both weighted lanes,
neutral mass, full connection term, endpoint admittance
and underlying residual. The final endpoint uses an
explicit static one-clock lookahead. For 27 the sum
of transport terms is nonzero even though actual root
is reached, refuting naive weighted telescoping.

In the hypothetical nonrepeat case, PI-03 implies
ΣY_i<∞, bounded R_i and Y_i→0. Consequently E_i→0
and ∑|R_(i+1)(Y_(i+1)−Y_i)| converges. Root also
gives E_i=0. Thus weighted energy closure alone does
not discriminate; multiplication by vanishing admittance
can hide the actual nonzero real residual. This is a
conditional loss-of-observability theorem, not a
constructed escaping Collatz origin.

## CV-07 — Frontier, probes and next lamp

The literal positive/negative ledger yields a finite,
lossless rank-machine factorization and a compulsory
dyadic compensation at each renewal. Local real
compensation is exactly characterized by the mantissa
congruence CV-03. Real terminal compensation remains
the statement D−G=z at one finite odd boundary.
Equivalent missing targets: eventual zero signed support;
convergence of the ungrouped signed ledger in any odd
p-adic place; real/dyadic diagonal closure of the
weighted-by-Gamma but NOT admittance-erased residual.

Rival frames:
A. Neutral pairs erase necessary information; refuted
with the oriented inverse decoder.
B. Every positive/negative burst pair compensates;
refuted by x=11 and the exact residue criterion.
C. Every fixed source forces a finite next nonneutral
emission if nonterminal; proved with primitive bound.
D. Every such emission is negative or eventually pays
off all real rank; first clause refuted by x=9, second
remains open. Density of compensation classes is not a
fixed-origin bias estimate.

The strongest next lamp is native successive mantissa
transport between the exact compensation classes, or a
proof that odd-prime non-Cauchy witnesses cannot persist
indefinitely on one fixed positive J*0 source.
No independence assumption, universal stopping horizon,
Collatz proof, or BBP/physical endpoint is asserted.
