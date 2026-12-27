# PRINCIPIA DISSIPATIONIS COLLISIONUM — overlapping return cribs and conditional collision dissipation

2026-12-25; additive on TRANSGRESSIONIS, exact parent
`1cd8797b8d43ac5079c4c843723855f06321565f`, draft PR #1061.
**Base-16 normality of π remains OPEN.** No canonical claim promotion.

## 0. Scope and steelman

Use the literal zero-origin BBP recurrence, no perturbed source:

    α=π/16, U_0=0, U_{n+1}=16 U_n+r(n+1),
    r(j)=4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2),
    T_n=16^n α-U_n, 0<T_n≤(8n+1)^(-2).

PP-01, TA-01, TA-05B and TG-01/03 supply the signed history,
exact critical-depth floor computation and return congruence.
Write F_n=floor(U_n), A_n=floor(16^nα), x_n={16^nα},
ε_n=A_n-F_n in {0,1}; ε_0=0. Define raw and completed digits

    q_n=F_{n+1}-16 F_n,  a_n=A_{n+1}-16 A_n.

A return word of d digits has conductor M_d=16^d-1.
The maintainer's Enigma-shaped proposal is treated as a finite
constraint/crib idea: overlap the rotor reports, reject incompatible
histories, retain every survivor and measure conditional pair survival.
We make no historical cryptanalytic or physical identification.
The question is whether overlap converts static return information
into a native chronological discriminator, and whether the resulting
pair-collision law controls normality. Decoding/rival elimination
and actual asymptotic collision dissipation are distinct.

## DC-01. Exact 17-primary rotor and bounded raw alphabet [PROVED LOCAL]

For n≥1, 0<r(n+1)<1 (PP-01, r(j)≤15/(8j-7)^2 for
j≥2). Therefore q_n=floor(16{U_n}+r(n+1))∈{0,...,16}.
At n=0 direct r(1)=47/15 gives q_0=3. (Indeed the four
fractions are 4-1/2-1/5-1/6=47/15.)
Since

    q_n=a_n+16ε_n-ε_{n+1},                            (DC-1)

and ε_n=1 implies x_n<T_n≤(8n+1)^(-2), for n≥1 we have
16x_n<1 and a_n=0 whenever ε_n=1. It follows that q_n=16
if and only if ε_n=1, ε_{n+1}=0. The excess symbol is
exactly the falling edge of the native floor correction,
not an independent digit. It has O(N/log(2+N)) prevalence
by TA-05B. The active bit itself is not assumed sparse.

In the two-digit return geometry, 255=3·5·17 and
16≡-1 mod17, 16≡1 mod15. TG-01 computes f_n(p)=F_n mod p
without materializing A_n. It follows unconditionally that

    q_n=[f_{n+1}(17)+f_n(17)]_17,
    V_{n,2}(17)=[F_{n+2}-F_n]_17=[q_{n+1}-q_n]_17.  (DC-2)

The first equality gives the actual raw symbol, not just a
residue, because its alphabet is exactly contained in [0,16].
The mod15 report is [q_{n+1}+q_n]_15, and CRT combines the
two reports into the full 255 rotor. One primary clock over
time can therefore encode the raw walk even though one
static primary observation cannot decode an arbitrary long
word (TG-06). No violation of the critical-depth requirement:
computing f_n(17) requires the whole TG-01 quotient state,
including complementary CRT carry.

For any T≥2, a transcript of T-1 mod17 differences is the
quotient of the raw length-T word over Z/17 by global additive
translation. Given q_0 in Z/17, integrate the differences;
all 17 lifts are distinct in the unrestricted raw alphabet.
For two starts the transcripts agree iff their raw words
differ by one constant modulo17. The gauge is an observation
fiber, not an authorized mutation of the authentic source.
For empirical collision probabilities C, this gives

    C(raw T-word)≤C(17 transcript)≤17 C(raw T-word).

The filtration may be realized as an exact rotor: the framed
state (-1)^n f_n(17) increments by (-1)^{n+1} q_n modulo17.
This is a finite encoding theorem, not uniform rotation.

## DC-02. Overlap crib decoder: the screenshot is a finite state machine [PROVED LOCAL]

Let d≥2, M≥17 a divisor of M_d=16^d-1. On a raw length-T
word (T≥d), define its overlap transcript

    V_j=[Σ_{i=0}^{d-1}16^(d-1-i) q_{n+j+i}]_M,
                j=0,...,T-d.

This is exactly TG's oriented rational-floor word residue.
The sliding identity is

    V_{j+1}-16 V_j ≡ q_{n+j+d}-q_{n+j} (mod M).       (DC-3)

One can also recover the next symbol directly from the
current report and d-1 preceding symbols by subtracting
their weighted sum modulo M; reject the candidate if the
canonical residue is outside [0,16]. Thus the full inverse
transcript set has at most 17^(d-1) possible raw histories.
This is a deterministic list bound, valid also for a single
large return prime p≥17; no probabilistic draws are used.

**The two-digit full return M=255.** For the first report
enumerate pairs (u,v) in [0,16]^2 with 16u+v≡V_0 mod255.
The integer sum lies in [0,272]. Each exact sum has at most
two representations; two occur only at positive multiples
of 16 from 16 through 256. A residue has at most two sum
lifts, and they differ by 255, so cannot both be double.
There are therefore at most THREE initial pairs. Each
propagates uniquely by DC-3: M>32, so [−16,16] has an
injective residue map, and the next q is fixed. Reject if
the projected difference or next q is illegal. Conversely
every surviving candidate produces every original report,
by induction from DC-3. The procedure is linear in transcript
length after the at-most-three seeds (or equivalently first
subtract the current weighted digit). This is the exact
finite crib solver; no search over 16^T words.

For true digits [0,15], the first report is unique unless
it is zero (00/FF); every nonzero overlapping report fixes
its pair, allowing propagation in both directions. All-zero
reports allow exactly the two constant extreme words. Thus
the full two-digit transcript of actual T words has exactly
one merged pair (for T≥2), all others are distinct. For
uniform T words its collision probability is
(16^T+2)/16^(2T). Invalid cribs are common: the space of
arbitrary 255-valued transcripts is vastly larger than the
admissible paths (at most 17^T raw paths). Admissibility
alone does not determine the measure on those paths.

**Two coprime large-primary cribs.** Take d,e≥2 coprime,
T≥d+e-1, M dividing K_d=(16^d-1)/15 and M' dividing K_e,
with both M,M'>32. These may be the entire large-prime
banks or individual primes of order d,e respectively.
If two raw histories have both transcripts equal, their
integer symbol differences c_j∈[-16,16] satisfy c_{j+d}=c_j
and c_{j+e}=c_j by DC-3 (differences are in [-32,32]).
Connect indices by edges of lengths d and e. Each index
connects via d steps to its representative 0,...,d-1.
The e edges from representatives 0,...,d-2 connect these
classes by addition of e mod d. The cyclic permutation
generated by e is one cycle; omitting at most the edge
from d-1 leaves a connected undirected graph. Hence c_j=c
throughout. Conversely an integer global shift of the
symbols preserves both observations whenever the shifted
symbols are legal: each sum changes by c K_d or c K_e.
Thus both transcripts jointly have at most 17 raw lifts,
parametrized by their first symbol, regardless of d,e,T.
The constant shift is exactly the residual observable
gauge. Noncoprime lags can leave independent residue-chain
shifts; tests retain such a hostile case.

This is cross-primary *deterministic rivalry elimination*.
It does not claim that the surviving actual histories are
sampled uniformly.

## DC-03. Authentic collision localization and finite dissipation [PROVED LOCAL]

Use a single return transcript of length T-d+1 with
M|M_d and M>32, at two actual starts n,m. Equality of
the reports forces c_{j+d}=c_j for c_j=q_{n+j}-q_{m+j}
by DC-3. Let

    A=Σ_{i=0}^{d-1}16^(d-1-i)c_i ∈ M Z,
    Q=M_d/M.

Extend the difference word periodically. The infinite
radix-weighted signed sum of that extension is A/M_d=k/Q.
The discrepancy between the sum truncated at T and this
periodic value is at most (16/15)16^(-T), since |c_i|≤16.
Using DC-1, exact completed phase expansion gives

    x_n-x_m =
       Σ_{j<T}16^(-j-1)c_j
       -(ε_n-ε_m)
       +16^(-T)[x_{n+T}-x_{m+T}+ε_{n+T}-ε_{m+T}].

The boundary term has absolute value at most 2·16^(-T).
The leading correction is integer and disappears only
after passing to the circle. With ||·|| distance to Z,

    equal transcripts ⇒ ||Q(x_n-x_m)|| < 4Q·16^(-T). (DC-4)

All floor bits retained; no assumption of small prevalence,
no assumption of an authentic complete lap. For the full
255 rotor Q=1; for the entire prime-lag large bank K_d,
Q=15; for a single retained prime divisor Q can be much
larger and the bound must retain that factor. Two coprime
large-primary cribs of DC-02 force a constant c instead
of period d, giving the same localization with Q=15 even
for individual retained primes.

For any finite set I of N distinct actual starts, the
exact collision measure of the transcript satisfies

    C_I(T)≤(1/N²)#{n,m∈I: ||Q(x_n-x_m)||≤4Q·16^(-T)}. (DC-5)

The collision classes refine with T at fixed d,M,I.
For n≠m, Q(16^n-16^m)α is irrational by the classical
irrationality of π, so the minimum pair separation

    Δ_I(Q)=min_{n≠m∈I} ||Q(x_n-x_m)||

is positive (for N≥2). Whenever 4Q16^(-T)<Δ_I(Q),
all transcript collisions between distinct starts are
eliminated, and C_I(T)=1/N, exactly. This is genuine finite
dissipation on the authentic source, not a synthetic
random walk. The positive minimum has a finite certificate:
use TG-01 exact rational remainder and positive BBP tail
brackets, sort disjoint rational intervals for Qx_n mod1,
take the minimum positive gap including wraparound, and
round DOWN to a dyadic lower witness. Refining bounds
terminates for any fixed I by irrationality. Receipt
implements this with no external digits and checks the
predicted terminal collision count independently.

**Limit-order obstruction:** this is T→∞ at fixed N.
It cannot imply a normality estimate with N→∞ at fixed
T or give a collision entropy rate when T grows with N,
since the diagonal 1/N then dominates. A radix expansion
with 1 only at factorial positions and zeros elsewhere is
irrational (nonperiodic, unbounded gaps and infinitely
many ones), hence it also separates every finite collection
of phases by the same argument for completed return words,
but fixed words are overwhelmingly zero. It is a hostile
irrational completed path, not the authentic BBP forcing.
Finite injectivity is neither normality nor randomness.

## DC-04. Uniform late-window carry-list bound [PROVED LOCAL]

This extends TA-05B from one returning word to an entire
overlap transcript, without assuming independent carry bits.

For every start n≥B≥1 use L_B=floor(log_16((8B+1)^2)).
The proof of TA-05B shows successive activations (0→1)
among ticks ≥B are separated by at least L_B+1. In an
interval of T transitions there are at most
1+floor(T/(L_B+1)) activations; deactivations alternate
and exceed activations by at most one. Thus the complete
bit path (ε_n,...,ε_{n+T}) belongs to a finite list of size
at most

    J=min(T, 2 floor(T/(L_B+1))+3),
    A_{B,T}=2 Σ_{j=0}^J binom(T,j).                   (DC-6)

This is a uniform per-window bound, not an average or a
density assertion. When B,T→∞, J/T→0 and

    log A_{B,T}=o(T).

Indeed for J≤T/2 the sum is ≤(T+1)exp(T h_2(J/T));
h_2 is the binary entropy in nats. This follows from the
binomial theorem bound on each binomial coefficient
(or the Bernoulli distribution mass). This estimate can
hold for T much larger than log B; it does not require
the chance of any correction transition to tend to zero.
No claim about the active ε prevalence.

On a finite sample of T-word starts n≥B, denote actual
digit word W, raw word q, and a return transcript R with
maximum raw fiber size S (DC-02: S=3 at d=2,M=255;
DC-01: S=17 at modulus17; coprime prime cribs S=17).
Given W and a bit path, DC-1 determines q and R.
Given R and a bit path, there are at most S possibilities
for W. For any supported coupling whose number of
possible Y given X is ≤a and number of possible X
given Y is ≤b, C(Y)≤b C(X) and C(X)≤a C(Y):
apply Cauchy-Schwarz to the corresponding joint cells.
Consequently here

    C(W)≤A_{B,T} C(R),
    C(R)≤S A_{B,T} C(W).                             (DC-7)

Also |H(W)-H(R)|≤log A_{B,T}+log S by conditional
entropy. This is an unconditional subexponential ambiguity
budget for long transcripts as B,T grow, provided log S=o(T).
For an individual large bank of length d, S≤17^(d-1)
so d=o(T) suffices; the paired prime cribs need no such
ratio when both fit in T. Unlike single-word TG-04, the
overlap transcript may cost multiple bit changes, and
DC-6 pays for their exact possible locations.

## DC-05. Temporal collision dissipation on a fixed prime [PROVED LOCAL / EQUIVALENT GATE]

Compute the 16-symbol clipped raw word Z via z_n=q_n mod16.
By DC-1,

    z_n=[a_n-ε_{n+1}]_16.

The modulo17 symbol q=16 is not unrecorded; TG-01/DC-01
recovers q exactly, and it is the falling edge of the bit
path. Therefore DC-6 also gives

    A_{B,T}^(-1) C(W)≤C(Z)≤A_{B,T} C(W).

This supplies a fixed-alphabet conditional collision budget
without treating the raw 17th symbol as an ordinary
hexadecimal digit. Let I_B=[B,2B), integer B≥1, and count
T-word starts on I_B with replacement. For j=0,...,T let
C_j be the collision probability of the first j clipped
digits, so C_0=1. With parent prefix counts n_r and
child counts n_{r,b} for b=0,...,15, the exact identity is

    16 C_{j+1}-C_j=(16/B²)Σ_{r,b}(n_{r,b}-n_r/16)²≥0,
    log(16^T C_T)=Σ_{j<T} log(16 C_{j+1}/C_j).       (DC-8)

This is TG-12 along time, not across primes on a single
word. Both condition on the same *pair* previously
surviving. The 17-primary quotient computes the symbols
through DC-2 and the critical numerator recurrence; it
does not independently sample them. The conditional
survival excess is nonnegative and vanishes exactly for
balanced next-symbol branching within each live parent
cell. It is not guaranteed to vanish or be small.

A route to normality: for T=T(B)→∞, T=o(B), bound

    E_{B,T}=log(16^T C_T)=o(T)                        (DC-9)

on ALL sufficiently large B. Equivalently one may bound
log(16^T C(R))=o(T) with the full two-digit or mod17
overlap transcript (DC-7, log A=o(T)). This is equivalent
to normality in the sense that normality admits some
sufficiently slow such growing schedule. Necessity for
an arbitrary prescribed fast T is not asserted.

Proof of sufficiency: DC-7 gives
H(W)≥-log C(W)≥-log C(R)-log A; the corresponding bound
with Z follows above. Hence T log16-H(W)=o(T). Partition
the T word into s=floor(T/ℓ) nonoverlapping ℓ words plus
a remainder, for each fixed ℓ. By entropy subadditivity
and the starting-window shift bound of TG-10 (TV≤T/B),
the ℓ-word entropy deficit on I_B is at most
(T log16-H(W))/s+Eℓ(T/B), with Eℓ(δ)=h_2(δ)+δ log(16^ℓ).
It tends to zero. Strict concavity on the finite alphabet
gives convergence to uniform. To pass to all initial
prefixes, recursively split [0,N) at floor(N/2);
the last piece differs from [floor(N/2),2floor(N/2)) by
at most one point. The uniform limits on ALL late
intervals imply the premise on each sufficiently large
piece; the total weight of the finitely small pieces
tends to zero. This gives normality, not merely along
dyadic endpoints.

For necessity at fixed T, normality gives uniform actual
word laws on I_B by subtracting prefix counts. A word
transcript differs from the true return transcript only
if ε changes in its T-step window (TA-05B gives o(B)
exceptions at fixed T). Thus full 255 transcript collision
tends to (16^T+2)/16^(2T); mod17 transcript collision is
at most 17 times 16^(-T), by the analogous digit fiber.
Even for Z, a persistent active correction could change
a word; under normality its prevalence tends to zero:
for any fixed k, eventually ε_n=1 implies next k digits
zero by T_n→0; their frequency tends to 16^(-k), take
k→∞. Thus Z has the same limiting uniform T-word law.
The fixed-T limits and slowly increasing T(B) diagonal
prove necessity. Alternatively the two-limit condition
lim_{T→∞} limsup_{B→∞} log(16^T C(R))/T=0 suffices by
the same entropy argument (for each fixed T and large B,
A≤2Σ_{j≤3}binom(T,j) and then log A/T→0). Under
normality this condition holds. The lower diagonal
C≥1/B forbids DC-9 at T far beyond log_16 B, regardless
of decoding. It does NOT constrain feasible information
rates in the ordered two-limit statement.

This is a **temporal conditional dissipation target on a
fixed prime**, not a claim that fixed primary coordinates
can encode a full word at one instant. Each new rotor step
is a different chronological observation. It supplies an
alternative to the large-primary joint excess of TG-13.

## DC-06. Spectral upper bound and remaining arithmetic lamp [PROVED LOCAL / OPEN GATE]

Connect the authentic overlap collision law to the earlier
absolute-phase Weyl target without substituting an
independent conductor. As in DC-03, put δ=4Q16^(-T),
H=floor(1/(2δ))≥1, and
μ_I(hQ)=N^(-1)Σ_{n∈I} e(hQx_n), e(t)=exp(2πit).
The Fejér kernel

    K_H(t)=H^(-1)|Σ_{j=0}^{H-1} e(jt)|²

is nonnegative and ≥4H/π² if ||t||≤1/(2H) (sine quotient
and elementary sine bounds, continuous at t=0).
Since δ≤1/(2H), DC-5 and finite expansion give

    C_I(T)≤π²/(4H) Σ_{|h|<H}(1-|h|/H)|μ_I(hQ)|².      (DC-10)

For fixed Q (full ring Q=1 or large prime bank Q=15)
and T large, H≈16^T/(8Q). Hence subexponential growth
in T of this weighted harmonic energy, in the ordered
limits or a feasible all-B diagonal, would establish
DC-9 via DC-7. Conversely normality gives zero limiting
nonzero fixed harmonics, so in the ordered limits the
energy tends to 1 for each fixed T. No assertion of a
uniform-in-h bound was made. This is an upper bound;
finite small-ball separation is not such an average
spectral estimate.

**Verdict.** We have exact rotor crib decoding, a
conditional pair-refinement bound, finite authenticated
dissipation down to the diagonal, and subexponential
floor-carry ambiguity, including the critical-depth
transducer. The true asymptotic estimate DC-9 (or TG-11)
remains OPEN, exactly as the full prime return-word
collision target does. Next discriminator: bound
conditioned pair survival of authentic clipped-digit
prefixes or the growing return-crib phase-closeness
population, in the correct order of limits. Reject
any claimed asymptotic mechanism that also certifies
the sparse irrational control or infers digit entropy
from mere admissible path cardinality. No physical
QCD, cryptographic security, or computational-complexity
claim. All computations below are exact finite receipts.
