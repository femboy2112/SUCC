# PRINCIPIA FLUXUS COHAERENTIS
## Exact carry-history entanglement, chronological Gamma intertwining and exterior phase

Additive child of #1202 HORIZONTUM RECONSTRUCTIONIS. We solve the
entire temporal cut spectrum in the phase-free coherent affine
tensor, and all chronological prefix spectra for the declared ESX
exterior phase. We also refactor the native Gamma pad through every
character birth instead of the two-stage section. The raw original
source is not a random ensemble. No physical spacetime or Hawking
law, fixed-source coercivity, or Collatz claim.

### FC-01 — The four carry states are two independent bits

For a scalar odd radix b>=3 and two independent complete digit
registers s,t in [0,b), the incoming carry c=(c1,c2) for
t+s,t+2s lies in S={(0,0),(0,1),(1,1),(1,2)}, initialized at
(0,0). At each digit the physical four ports are

    (s,t,(t+s+c1) mod b,(t+2s+c2) mod b)
    c'=(floor((t+s+c1)/b),floor((t+2s+c2)/b)).

All unwrapped sums and outgoing carries are retained. The set S is
closed: writing c2=c1+e, e in {0,1}, the second quotient differs
from the first by 0 or 1 as 0<=s+e<=b. The first quotient is 0 or 1.
Code (c1,c2) as two bits (c1,c2-c1). Enumerating a complete local
digit pair gives the transition on these two bits

    K_b tensor K_b,
    K_b = 1/(2b) [[b+1,b-1],[b-1,b+1]].

Proof: for incoming 00, count t+2s<b and t+2s>=2b by summing
odd arithmetic progressions; counts ((b+1)/2)^2 and ((b-1)/2)^2.
There are b(b+1)/2 pairs with t+s<b and b(b-1)/2 otherwise,
so the middle counts are each (b²-1)/4. For incoming 01,
the first quotient is unchanged; t+2s+1<b counts
(b²-1)/4; t+2s+1>=2b also counts (b²-1)/4. Subtract
from the first quotient totals, giving row (B,A,D,B) where
A=(b+1)^2/4, B=(b²-1)/4, D=(b-1)^2/4.
Replace (s,t) by (b-1-s,b-1-t) and incoming c by
(1-c1,2-c2) to reverse the output bits; obtains remaining rows.
Divide by b². For b=3 the exact count matrix is

    [4 2 2 1]
    [2 4 1 2] /9
    [2 1 4 2]
    [1 2 2 4].

From the complete uniform coherent digit input, its squared
amplitudes give this Markov law on measured carries; this is not
an assumed measure on observed BBP words. This calculation is
an arithmetic finite state transducer, not a physical stochastic
process. The eigenvalues of K_b are 1,1/b. Therefore at a gap g,
K_b^g has same form with 1/b replaced by b^(-g).
The two binary flip increments are independent across all disjoint
gaps, each with flip probability (1-b^(-g))/2. In stationary
reference, sign correlation across g is b^(-g). From zero start
the sign expectation at a is b^(-a), and covariance across
a,a+g is b^(-g)(1-b^(-2a)). A selected empirical source
need not have either transition law or stationarity.

Even radix is a separate control: direct b=16 counts 72,64,64,56
for incoming 00, not the odd-radix product formula. No transfer
of this Markov law onto the original dyadic/radix-16 BBP digits.
The even cyclic affine perfect code was already refuted in PF-1.

### FC-02 — Every phase-free temporal cut has an exact Schmidt spectrum

For one coordinate with L digits, the phase-free affine tensor is
the uniform coherent sum of all b^(2L) rows obtained from
(s,t,t+s,t+2s) mod b^L. Regroup its four ports into L chronological
digit layers, each containing four local digits. Let R be ANY
subset of layers (not necessarily contiguous) and let j_1<...<j_r
be the internal edges between R and its complement. Define j_0=0,
g_i=j_i-j_(i-1).

For a fixed digit row, the input carry is reconstructed from
the last two outputs minus the known t+s and t+2s modulo b,
since the canonical carry values 0,1,2 are distinct mod b.
The output carry is reconstructed by integer division of the
full sums. Thus both neighboring layers recover the carry on
their common edge. Condition on the entire tuple of crossed
carry states. The allowed support factors into independent sets
of compatible rows on contiguous segments: the recurrence has
no other cross-segment constraint. Terminal overflow is not
fixed, since this tensor uses reduction modulo b^L. Every
consistent cross-edge tuple gives a product of uniform vectors
on the two sides. Different tuples have disjoint support on
EACH side because each crossed edge is locally readable.
Their normalized vectors are mutually orthogonal; grouping
the uniform sum gives exactly the Schmidt decomposition.

The squared Schmidt weights are consequently the joint
carry-state probabilities at the crossed edge indices. FC-01
makes them a product of 2 independent Bernoulli weights per gap,

    p_i=(1+b^(-g_i))/2, 1-p_i=(1-b^(-g_i))/2,

each pair repeated twice. The full spectrum, not just a rank
upper bound, follows. Empty cut has a single unit eigenvalue.
In natural logarithms, with h_alpha the binary Renyi entropy,

    S_alpha(R) = 2 sum_i h_alpha((1-b^(-g_i))/2)
    rank(R) = 4^r,
    purity(R) = product_i [(1+b^(-2g_i))/2]^2.

All Renyi orders including limiting 0,1,infinity are determined.
At most two bits per crossed carry bond, with an exact
gap-dependent correction for every alpha>0. For alpha=0 the
rank bound is saturated. At a scalar prefix cut a, the result
is HR-03 with q=b^a. Adding later digits past the cut does not
change those Schmidt weights. This is a finite temporal area
law for the declared phase-free state, not a gravitational law.

The complete normalized collision charge of these crossed
carry labels on their 4^r-element alphabet is

    C_R = 4^r purity(R) = product_i (1+b^(-2g_i))^2.

It is exactly the RZ-type ordered-pair charge for that
population, including diagonal and both orientations. Its
log is the Renyi-2 deficit from a uniform cut spectrum.
It is NOT the selected BBP RZ charge. If the gaps are large,
the deviation from independent uniform carry bonds is
quantified by this product; no source-independent coercivity
of the original orbit is claimed.

For the actual ramified Smith tower, A_ell has coordinates
of sizes 3^floor(ell/2), 3^ceil(ell/2). Its phase-free affine
tensor is the product of the two scalar affine tensors.
The chronological layers interleave y0,x0,y1,x1,...
For any subset of these times, apply FC-02 separately to the
two coordinate chains, using only crossings within each chain.
Spectra multiply; entropies add. A prefix with both coordinates
represented on both sides has two active bonds, hence at most
FOUR bits, not two. In the large balanced prefix limit the
carry-only entropy tends to four bits. The single-step refinement
of HR-03 has only one active crossing, as required. Also an
alternating partition consisting of all y versus all x has
ZERO carry entropy in this phase-free model, regardless of
the number of apparent chronological crossings. This is a
hostile discriminator for a naive time-line edge count.

### FC-03 — A temporal screening law with exact conditional mutual information

Partition a scalar chronological chain into three nonempty
contiguous intervals A,B,C, the carry cuts at a and a+g.
For the full pure state, quantum I(A:C|B)=S(A)+S(C)-S(B).
FC-02 identifies these entropies with classical carry entropies
H(C_a), H(C_(a+g)), H(C_a,C_(a+g)). Thus

    I(A:C|B)=I(C_a:C_(a+g))
             =2[h((1-b^(-(a+g)))/2) - h((1-b^(-g))/2)].

Here h is binary Shannon entropy. This is nonnegative and
bounded by 2 log(1+b^(-2g)) in nats: each binary marginal entropy
is at most log 2, and KL divergence of the binary innovation
from uniform is bounded by its Renyi-2 deficit log(1+b^(-2g)).
The exact screening scale is thus exponential in the separator
length, while the adjacent carry entropy can saturate two bits.
This identity applies to the stated pure state and contiguous
partition; it does not imply exact quantum Markov recovery for
finite separators or a universal physical no-signaling law.

### FC-04 — Signed exterior phase changes the temporal geometry

Restore the parent phase exp(2*pi*i*c*(t_x s_y-t_y s_x)/Q_x)
on the final deck (Q_x,Q_y), Q_y either Q_x or 3Q_x.
c is a declared signed integer; a raw source residue does not
automatically instantiate a nonzero unit phase. Split at an
arbitrary chronological prefix with low moduli q_x,q_y
and high radices r_x=Q_x/q_x, r_y=Q_y/q_y.
Write s_x=s_x0+q_x u_x, etc.; retain all carries.

The phase decomposes into low-low, high-high and cross terms.
Low-low and high-high are local phase factors for this cut.
The cross terms are

    c[q_y(t_x0 u_y-s_x0 v_y)+q_x(s_y0 v_x-t_y0 u_x)] / Q_x

in turns (u are high secrets, v high pads). Within a coarse row,
the high support is the product affine code shifted by the
carry pair in each active coordinate. Distinct carry residues
give disjoint supports (the first two high ports determine the
high variables). A coordinate with r=1 has no crossing carry.
For same carry sector the high states, with their common
high-high phase, differ by a character. Summing the inner
product over all high variables gives exact character
orthogonality. Low x labels are seen modulo

    a_x=Q_x/gcd(Q_x,c q_y),

and low y labels modulo a_y=Q_x/gcd(Q_x,c q_x).
Indeed a_x|r_y and a_y|r_x, since q_y r_y=Q_y divisible by Q_x
and q_x r_x=Q_x. Sign orientation changes phases, not these moduli.

Therefore the Schmidt weights are EXACTLY the frequencies of
the combined key on all low secret/pad pairs:

    (active carry sectors,
     s_x0 mod a_x,t_x0 mod a_x,s_y0 mod a_y,t_y0 mod a_y).

The low rows are orthogonal and high rows for distinct keys
orthogonal; equal keys give the same high vector up to the
local low phase. This counts a finite spectrum exactly,
including all multiplicities and zero/trivial factors.
For c=0 both character moduli are 1, recovering FC-02.

**Temporal volume-law counterexample.** At balanced ell=4m,
prefix depth=2m, Q_x=Q_y=3^(2m), q_x=q_y=3^m, and 3-unit c,
a_x=a_y=q_x. Every low secret/pad pair is distinguished,
so the prefix spectrum is flat with rank 3^(4m) and
entropy 4m log 3 (all Renyi orders). In contrast phase-free
prefix rank is only 16 and entropy at most four bits.
Both states are perfect four-leg tensors and have identical
computational populations on the original ports. Thus no
scalar arithmetic occupancy or static port min-cut alone
can identify temporal entanglement or even enforce a bounded
temporal area law across arbitrary declared phases. For
ell=4, depth=2, c=1: rank 81, purity 1/81, versus
rank 16 and purity (25/81)^2 phase-free. Opposite phases
have same prefix spectra; signed complementary measurements
remain required. This refutes phase-independent carry-only
entropy, but does not refute the earlier static area law.
No arbitrary non-prefix phase formula asserted.

### FC-05 — Actual Gamma birth chronology intertwines with the carry refinement

The HR pad used two source intervals. Refactor that SAME final
character fiber through all actual first births n_i of 3^i.
At each adjacent birth q->3q, parent k = h*j mod q and

    j = (h^(-1) k mod q)+q*l,  l in {0,1,2}.

The split/join is reversible, and the signed Gamma phase at
this step is c*j/(3q). Successive Fourier injections compose
exactly. Reversing the final character j reconstructs each
intermediate character and digit; summing signed phases gives
the original total phase mod 1. Assign l successively to
y0,x0,y1,x1,...; the resulting complete pad runs exactly
once through A_ell. Reducing the fine pad recovers the
chronological parent pad. Recomputing the final j from the
digits gives the inverse; the original HR two-stage pad is
recovered by the same j. These two sections are different
permutations, not equal nor group isomorphisms.

This is a concrete commuting state-preparation diagram:
coherent adjacent Gamma birth, reversible split into the old
pad and newest trit, known phase inversion, then the HR carry
gate on coarse and newborn tensor inputs. This equals direct
preparation of the refined affine tensor when the newest
logical trit is supplied independently (uniform for Choi
state). Native Gamma supplies the pad fiber; it does not
supply the unknown logical input or physical coherent
operations. For an exterior phase use the explicitly
declared phase gate and keep its signed orientation.
The fine tensor cannot just be the product of independent
time slices because carry is retained.

N rail: disjoint tags (8,ell,depth,sx,sy,tx,ty) for coarse
phase basis metadata, (9,0,ell,j) for actual-source character
birth paths, (10,0,a,b) for actual BBP ordered occurrence
operands as enumerated by RZ, (11,source,clock) for actual
PP pair. Every birth source row and raw force retained, along
with previous/new label, digit, raw phase, both section
coordinates and unwrapped local operands. These are
construction data or observed classical source marks, not
a measured copy of the unknown coherent input. No early
Talisman payment: raw first births and later scaled read
epochs remain distinct as in HR. Earlier paid sister probe
is inherited, not re-executed this round.

### FC-06 — Hostile native source controls and remaining gap

The new reference distribution on carry cuts is exact but is
not the distribution of raw source pairs. On genuine RZ
selected pairs (native m=6,7,9) use both complete raw words,
their chiral lifts I(D,R), signed determinant, original pair
mark and original dyadic cut. At ell=4, D is already divisible
by 9 throughout each window, so the first Smith coordinate of
both raw operands is zero as in PF-3. Its entire carry chain
is zero. Across the two final carry coordinates the empirical
alphabet is at most four of sixteen sectors; C>=4 by
Cauchy-Schwarz. This is a diagnostic on the actual selected
pair population, not the RZ-R charge itself, and is a decisive
counterexample to importing the coherent reference transition
onto raw data. Signed determinant and full winding are retained
even when their local projections vanish.

For actual lag-one PP source pairs use their literal x,y and
X,Y from the raw crossing; project to ternary depth 3, record
the whole edge, signed correction, original clock and full
tape. Take the carry sector of each scalar pair before/after
and use HR-05 complete marked RZ current on this declared
four-state alphabet. This is an exact observed carry-report
current (not the full original RZ atlas or a PP channel acting
on a Gamma quantum state). Finite native controls include
source 1 (no live comparison), 3,27,703,10087. Different
merger/split numbers can have equal net current; keep both.

The Gamma-to-carry preparation intertwiner is now explicit.
The **joint source-native PP/Gamma/RZ dynamical intertwiner**
remains open: the fixed original trajectories are not the
complete uniform character orbit, and a fixed-source recharge
bound cannot follow from this synthetic uniform process.
The actual raw pad obstruction and hostile silent prefix
controls persist. Physical ER=EPR, Hawking, spacetime topology
change, RO-R/RZ-R/OT-08 and Collatz are not established.

Next: PRINCIPIA TRANSPORTATIONIS COHAERENTIS. Seek a lawful
source-sensitive selector transporting the marked physical
source comparison to the complementary birth-digit fiber
without substituting the reference population. Determine
whether complementary phase witnesses can bound repeated
fixed-source carry renewal. Require original source, signed
carry and separately paid aperture, hostile alias families,
and explicit forward/inverse maps before any endpoint claim.
