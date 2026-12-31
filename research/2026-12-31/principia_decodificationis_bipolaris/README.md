# PRINCIPIA DECODIFICATIONIS BIPOLARIS
## A native CUCC decoder and the antisymmetric merger aperture

**Verdict.** The two existing Collatz decoders are complementary projections of
one exact marked incidence relation. They are not literally even/odd maps on
their original, different codomains. Their joint decoder is a pullback of
compatible reports; on the ordered co-terminal double cover, the swap is a
genuine involution, and its symmetric and antisymmetric coordinates are
lossless on the correct parity lattice. The antisymmetric *chronology* can
recover an otherwise concealed common translation; the endpoint or its
telescoped total need not. Exact discrimination, finite modular rank,
fixed-source rebasing and a sharp counterexample to free future precision
follow below. No universal Collatz descent or recharge bound is established.

Sources: ID #1209 (offset rail and word inverse); DO #1208 (independently
rebased Gamma word, history-only bipolar congruence inverse, PP exact signed
edge inverse); DP #1206; HG; native CUCC, J*0 and Gamma. The entire nonconflicting
sister delta is transported byte-for-byte into this draft branch; see
PROVENANCE.md. All original research statuses, receipts and carries retained.

### BD-01 — common marked source, not a product of marginals (Disclosed)

For the accelerated odd map T(x)=(3x+1)/2^v2(3x+1), take x positive odd,
m>=1, and word w=(a_1,...,a_m) of positive valuations. Put
A_i=sum(a_1,...,a_i), K=A_m, A_0=0, C_0=0,
C_{i+1}=3 C_i+2^A_i. Then

    2^A_i x_i = 3^i x + C_i
    C_i = sum_{j=0}^{i-1} 3^(i-1-j) 2^A_j.

ID offset_rail is exactly Gamma(order=1, rate=3) on the impulses 2^A_i,
not an arbitrary statistical model. Its J*0 chronological exponent
convolutions retain prefix atoms and multiplication journals. Conversely
native Gamma(-1,3) recovers the impulses. The positive odd cylinder is

    x = r_w + 2^(K+1) h, h>=0,
    r_w = (2^K-C_m) * inverse(3^m) mod 2^(K+1),
    x_m = y_w + 2*3^m h, y_w=(3^m r_w+C_m)/2^K.

r_w is positive odd. To see that final oddness gives the *actual* word,
split C_m=3^(m-i)C_i+2^A_i C_suffix. For i<m, C_suffix odd, so the final
congruence reduced mod 2^(A_i+1) forces 3^i x+C_i to have exact
valuation A_i; the affine recurrence then supplies every positive odd
intermediate state and every exact letter. Conversely the actual word
implies final oddness. This proves the disjoint union of cylinders for
each fixed m, not a frequency law.

The ID view sends a marked occurrence to (m,K,C mod 2^D). The DO view sends
it to paid state/delta reports (opaque marks, clocks, prime/depth/residue)
and optionally signed lag-one Gamma lanes. For fixed (m,K), finite
compositions are exhaustive. For D>=K-1 the native ID inverse uniquely
recovers any consistent word (trivial classes need no nontrivial aperture).
Below that precision, enumerate *all* matching words. For each, DO
compile_history pulls observations back to congruences on x, intersects
with the word cylinder and retains x=u+L j, j>=0. No new observation,
origin mark decoding or terminal value is used.

The CUCC object is the fibre product of these two maps over the declared
common source/clock: a candidate word/source exists iff both view reports
are emitted by that same candidate. Its projections commute. Any witness
mapping to both views on the same occurrence factors through the joint
relation uniquely by its pair of observations and preserved source mark.
Different occurrences with equal joint transcript remain separate marks;
the joint transcript is not automatically an embedding. Marginal
histograms alone do not define such a relation. The implementation uses
the actual Context, CouplingSheet and exact marked finite design weights
(decoder_sheet); no IID or intrinsic random fixed source assumed.

For adjacent, independently rebased lag-one observations ONLY, DO's
gamma_word decodes a word of length m+1 from the two signed impulse lanes.
A completely silent difference permits all constant words absent anchor.
Intersect against ID's paid left word/clock: if silent, K/m fixes the
constant letter exactly iff integral and consistent. If non-silent, DO
must agree with the ID left word, or reject. joint_clock implements this
handshake; no future source read substitutes for the already paid lanes.
No use of the lag-one inverse on arbitrary unrelated merger pairs.

### BD-02 — native bipolar double cover (Disclosed)

Take ordered words w,z of the same positive length m, allowed unequal
total clocks K_L,K_R. Each endpoint is y_L+S h_L and y_R+S h_R with
S=2*3^m. Co-terminal iff y_L=y_R mod S. If not, empty.
Otherwise set Y=max(y_L,y_R); the entire co-terminal fibre is

    y = Y + S h, h>=0,
    x^L_i = l_i + s_i h,  s_i=3^i 2^(K_L+1-A^L_i),
    x^R_i = r_i + t_i h,  t_i=3^i 2^(K_R+1-A^R_i).

l,r are independently inverse-PP words from Y. The alignment shifts of
individual h_L,h_R are fixed nonnegative integers. This is bijective
(no lower-bound carry lost); every co-terminal actual pair maps to
h=(y-Y)/S. At equal total K, the source strides agree.

Swap the ordered channels. On every clock define

    x_+ = (x^L+x^R)/2,   x_-=(x^L-x^R)/2.
    x^L=x_++x_-,         x^R=x_+-x_-.

Both coordinates are integral on odd pairs; x_+ +/- x_- must be positive
odd. Swap fixes x_+ and negates x_-. Parity, order, and full marked journal
are required; the projections alone are not a legal division by 2 in
Z/2^d. At common K define C_±=(C_L±C_R)/2 (both offsets odd), and

    2^K y_± = 3^m x_± + C_±,      y_-=0 at a true merger,
    3^m x_- + C_-=0.

At unequal K use common scale 2^max(K_L,K_R) on BOTH affine numerator
lanes first; scaled offsets and slopes retained separately (do not pretend
that unequal denominators already form symmetric dynamics). offset_bipolar
inverts genuinely paid half-sum and half-difference via addition and
subtraction without a nonunit modular division. Do not infer half-sums
from just marginal residues at the same precision.

A concrete exact native merger:

    w=(1,3,3), z=(2,4,1), K=7, C_L=31, C_R=85.
    origins (51+256h,49+256h), terminal 11+54h.
    x_+=50+256h, x_-=1, C_+=58, C_-=-27.
    27*x_- + C_-=0 no matter h.

The complete endpoint-antisymmetric coordinate is zero; even the exact
origin difference (2) gives NO information about h. The common translation
is a genuine null direction of the folded endpoint. Merger is not
identity of two paths, and opposite orientation must not be averaged away.

### BD-03 — the antisymmetric merger aperture (Disclosed)

Keep signed chronological differences D_i=x^L_i-x^R_i and signed PP edge
differences q_i=(x^L_i-x^L_{i+1})-(x^R_i-x^R_{i+1}). Then

    D_i=d_i+B_i h,  B_i=3^i[2^(K_L+1-A^L_i)-2^(K_R+1-A^R_i)]
    q_i=d_i-d_(i+1)+(B_i-B_(i+1))h
    D_m=B_m=0.

The signed differential is native paired PP: c=min(a,b), X=x^L_(i+1),
Y=x^R_(i+1), k=(2^b-2^c)Y-(2^a-2^c)X, so
2^c D_(i+1)=3 D_i+k exactly. paired_pp retains both states, letters,
minimum clock, signed input/output and all correction k, not merely
a positive loss or a mean. Separate native lag_one tapes, original
frame marks, full and half-odd affine lanes retained. The actual J*0
current of the marked state lane sum D_i delta_i convolved with
(delta_1-delta_0) has coefficient -D_0 at zero, q_i at i+1 and
zero total charge. Preserve the two-input multiplication journal
including zero atoms. Native Gamma(1,1,future=True) of the q history
gives (D_0,...,D_(m-1)); Gamma(-1,1,future=True) returns q. Thus the
antisymmetric chronology, not an absolute-value heat score, is an
invertible future-cumulative aperture. Separate affine offset Gamma
(1,3) and its inverse operate on the clock carrier; native difference
impulses u_i=P_i-Q_i and half-odd impulses b_i satisfy
u_(i+1)=4u_i-2b_i, P_i=2^A^L_i, Q_i=2^A^R_i.

If a *paid* signed state at i is v mod M, solve

    B_i h = v-d_i mod M.
    g=gcd(B_i,M); consistent iff g divides v-d_i.
    h = (v-d_i)/g * inverse(B_i/g) mod M/g.

The identical argument applies to the signed edge slope B_i-B_(i+1).
If the report is exact, nonzero slope recovers the unique h, provided
integral and nonnegative. If slope=0 it is either a consistency
constraint or contradiction, never a source decoder. All finite
reports, including original DO left/right modular observations, pull back
into h, combine by ordinary noncoprime CRT, and leave a complete fibre
h=r+L j, j>=0, or an explicitly paid exact singleton. No fabricated
anchor. For multiple possible words, form ALL compatible ordered pairs,
reject disjoint terminal classes or contradictory reports, retain every
other fibre; pair identity is never selected from residual coherence.

For a full common-modulus signed history let G=gcd(B_0,...,B_m).
Its aperture rank is R=M/gcd(M,G), with residue h mod R determined
iff consistency. The slopes of edge differences have the same gcd:
each is an integral difference of B_i, and each B_i is a tail sum because
B_m=0. This is an integral unimodular change of basis on the first m
coordinates, so full state/edge reports at the SAME modulus are
equivalent; individually selected reports need not be. On a remaining
joint fibre h=r+Lj, the prospective terminal residue mod N has exactly

    rank = N/gcd(N, S L)

possible values (rank 1 for a paid exact h). One cannot claim information
gain twice for correlated reports. On a declared finite uniform quotient,
the ranks count conditional classes; no law over all positive integers.

**Rigidity.** On a co-terminal pair, B_i=0 for all i iff w=z: equality
of remaining dyadic clocks K_L-A^L_i=K_R-A^R_i for all i forces each
letter equal. Consequently every distinct pair admits a nonzero signed
state slope and nonzero signed edge slope. This is an existence of
an informative *instrument*, not automatic payment. More precisely, the
first true state coincidence is the earliest i with w[i:]=z[i:] (longest
common suffix). Equal states imply identical future letters by determinism;
equal suffix and equal endpoint imply equal current state by inverse PP.
This clock is independent of h. On equal-clock pairs D_0 and D_m have
zero slope; sum all q_i telescopes to D_0 and erases the informative
slopes. Unequal-clock origin contrast can itself be informative.

For the concrete pair, D=(2,40+192h,22+108h,0),
q=(-38-192h,18+84h,22+108h). G=gcd(192,108)=12.
An exact paid internal report D_1 recovers h=(D_1-40)/192.
A 2^8 report on D_1 resolves h mod 4; on D_2 resolves h mod 64.
Both together resolve mod 64, not 256. Mod 3^4 they resolve
h mod 27 and mod 3 respectively; together mod 27. Indeed for nonzero
B_i, with suffix exponents U=K_L-A^L_i, V=K_R-A^R_i,
v2(B_i)=1+min(U,V), v3(B_i)=i+v3(2^abs(U-V)-1).
The last factor is zero valuation for odd gap, and for even gap g is
1+v3(g) (factor 4^(g/2)-1 and inductively expand cubing; factors
coprime to 3 do not change valuation). Both prime apertures reflect
the intrinsic suffix clocks, not fitted weights.

### BD-04 — causal rebasing; precise boundary (Disclosed / Refuted)

Append the same *paid* next valuation a to both co-terminal words.
The new paired chart has a unique h=j+2^a h', 0<=j<2^a, because
the old terminal progression S=2*3^m is odd-unit times 2, and
the endpoint valuation condition 3y+1=2^a mod 2^(a+1) has
one solution h mod 2^a. The new source bases and strides are
exactly the old ones at j and multiplied by 2^a. Pull all old
constraints back by this affine map: 2^a h'=r-j mod L and the
parallel exact constraint if paid. This agrees with directly
recompiling every old report on the longer pair. Raw old constraints
and all newly paid letters are retained. No claim that formerly paid
precision pays indefinitely many new letters.

Counterexample to uniform free future decoding even on a fixed word
pair: for every b>=1 choose h0=-17*inverse(81) mod 2^b, h1=h0+2^b.
Their D_1 values agree mod 2^(b+6) (192=3*64); both have the same
word pair and same origin and endpoint antisymmetric observables.
But 3(11+54h)+1=2(17+81h), and the two quotients by 2^b
differ by odd 81, so their next valuations differ. Every finite b
has a real positive-seed countermodel. More paid independent residue
constraints may shrink the remaining fibre, but a fixed finite
aperture is not an exact origin. By contrast, exact h or a separately
paid singleton interval can make deterministic future transport
exact. Distinguish the fixed exact source from an observer's residual
candidate family. No proof of infinite recharge, uniform cost, or
fixed-source Collatz convergence follows.

### BD-05 — transfer toward the research agenda (Conjectured)

For a fixed-source Ping-Pong/Talisman argument the promising object is
the *divisibility-normalized surviving signed chronology*, not merely
the vanishing antisymmetric endpoint or an unsigned folded recharge.
Search for a native paid certificate on one fixed source that produces
the necessary nonzero slope observations at the needed growing
precision, independently of unobserved source IDs or future letters.
Track both the rank of the joint decoder and the actual cost of current
constraints across causal rebases. A proof would need to bound a
fixed-source supply of otherwise hidden refinements, including
secondary correction and signed null directions; the current result
does not bound that supply.

Nous analogy (not an implementation): an operation learner may see two
report types as one marked relation, and discover a separating signed
history rather than relearn endpoint values. Acquisition requires an
actual lawful instrument and sufficient precision; a null direction
should remain a candidate rather than be hallucinated away.
