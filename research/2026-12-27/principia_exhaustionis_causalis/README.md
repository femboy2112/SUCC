# PRINCIPIA EXHAUSTIONIS CAUSALIS
## Source-relative extraction budgets, encoded rail forms and quantized exhaustion

Parent PRINCIPIA INTEGRALIS CAUSALIS (IC), draft #1138,
`7295a2ce4f963eca988fdd009f7581e6e9a023a8`.
Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
Additive research. No claim of universal Collatz termination.

## Author provenance and interpretation

Leah's direction (2026-12-27, explicit clarification for provenance):
"collatz over integers is a red hearing, yes its acting on integers,
**but actual arithmetic dynamic coupling is using the integers actual
encoding as information, not its place value necessarily".
She proposes replacing cumulative external wrapping by extracting a
hidden causal budget from the ball, with reserve correlated to
computational distance from relevant forms.

Steelman: the integer is a faithful carrier of arithmetic addresses,
valuation patterns and affine computational history, not merely a
measurement of scalar size. This motivates an encoding-first quotient
and structure-relative distance, not a claim that numeral syntax or
an arbitrary change of radix changes Collatz. Positivity, integrality
and real bounds still matter. The physical clown-ball metaphor is not
an established nonrenewable physical resource. We prove a structural
distance comparison, exact target-relative block costs, finite
quantized extraction decisions, and countercontrols to free readout.
The missing fixed-source budget is kept open rather than defined by
the desired termination conclusion.

## EC-01. Exact resource ledger and rail equivalence

Let x_i=2k_i+1 be the actual positive odd accelerated path,
a_i=v2(3x_(i−1)+1), P_n=2^V_n,H_n=3^n, with the full
SA/IC carry P_n x_n=H_n x_0+C_n. Retain the centered signed lanes
B_n=(H_n+C_n−P_n)/2, D_n=(P_n+C_n−H_n)/2 and the marked word.
Then

    log_2 x_n = log_2 x_0 + n log_2 3
               + Σ_(i<n) log_2(1+1/(3x_i)) − V_n.

This telescopes exactly; in implementation the multiplicative
identity Π_(i<n)(3x_i+1)/x_i=P_n x_n/x_0 is rational, with
no numerical rounding. Binary withdrawals V_n are not purely
nonrenewable because homogeneous and carry credits enter.
A finite sum of soft costs from IC-04 does not bound the number
of events without a uniform positive lower bound (Zeno loophole).

Define the rail R(x)=4x+1 on positive odd x. The equations

    3 R^j(x)+1=4^j(3x+1),
    T(R^j(x))=T(x),   a(R^j(x))=a(x)+2j

show that scalar magnitude can vary without changing the entire
future after the first step. Conversely, if T(x)=T(y)=z then
3x+1=2^a z, 3y+1=2^b z. Since z is a ternary unit, a,b have
the same parity (reduce modulo 3), so the larger source is
R^j of the smaller, j=|a−b|/2. Every rail has a unique least
positive odd representative obtained by removing R inverses
while x≡5 mod 8 (not all x≡1 mod 4; x=9 is a control).
The quotient by equal immediate future is exactly the set of
positive odd ternary units via T. For such z the least preimage
uses a=1 for z≡2 mod 3, a=2 for z≡1 mod 3. This is the
coequalizing fibre quotient: every function constant on these
rails factors uniquely through T onto its image. This is not
the quotient by all chronological connected components.

For any n≥1, these co-terminal lifted states have the same
x_n and n, and their full tapes differ in the first gap:
S_n(R^j x)=1+4^j(S_n(x)−1), where the finite tape retains the
terminal bit (IC-01). Their exact phase turns satisfy
Phi_n(R^j x)=Phi_n(x)^(4^j), because
Phi_n(x)=exp(2πi P_n k_n/H_n). The 3-primary order is unchanged
by multiplication by 4^j. Thus the whole phase-order sequence
is constant on a rail, not simply correlated with magnitudes.
At x>1 the first ground-hit time is constant too, if finite;
the root and its own outward rail differ by one step of first
hit, but still have identically zero phase depths.

A native structural measure can be unchanged while numerical
size increases without bound. This supports the author's
encoding-first interpretation. It does not allow deletion of
the original P,C, clock or source label. The turn itself is
twisted, not invariant; retain the 4^j action.

## EC-02. Quantized extraction and an exact source frontier

Define the exact ternary phase depth, including the root, by

    d_i = log_3 q_i = max(0,i−v3(k_i)) when k_i>0,
    d_i=0 when k_i=0,
    q_i=H_i/gcd(H_i,B_i).

The uncut orbit remains at 1 after contact. Set
h_i=max_(0≤j≤i)d_j, h_0=0, and
u_i=h_i−h_(i−1) for i≥1. These are nonnegative integers.
Every new attained level is a unit token (a jump of more than
one creates that many tokens). Native Gamma with order 1 and
rho=1 yields h_i as the prefix sum of u_i; applying order −1
recovers the increments. The fractional order rational
roundtrip also preserves the input lane, independently of the
original affine lanes, which are kept and tested.

For every nonroot i, IC-03 gives

    3^d_i > 2^i/(k_0+1).

Hence for a fixed source and level h≥1, the finite horizon

    N(x,h)=ceil(log_2((k_0+1)3^h))

suffices to decide whether level h is ever extracted prior to
root contact. Stop when h_i≥h or when x_i=1. If neither
occurred earlier, a nonroot state at i=N necessarily has
d_i≥h (indeed strictly above h if equality in the real bound).
If the root was reached first, no later new extraction occurs.
Thus the decision is finite without assuming Collatz. The
actual word at first extraction may overshoot h; we measure
the exact attained d_i, not a forced first equality.

Define the hidden reserve R(x)=sup_i h_i in extended
nonnegative integers. If an independently justified finite
bound B(x)≥R(x) exists, then the trajectory must root by

    ceil(log_2((k_0+1)3^B(x))).

The bound also applies B=0 (root x=1 trivial). This is a
conditional exhaustion theorem. R(x) itself is a legitimate
extended observable but using its finiteness as an assumption
is equivalent to the desired theorem, not a construction.
Extraction tokens are associated with sequential level
witnesses, not asserted physical energy quanta.

Define M_phase(h)=min{x≥3 odd: R(x)≥h}, h≥1.
The minimum exists: x=2^(h+1)−1 makes an all-one prefix of
length h with k_h=3^h−1 a ternary unit and d_h=h.
Moreover, M_phase(h)≤2^(h+1)−1, and M_phase is nondecreasing
because its witness sets are nested. Scan positive odd seeds
through the explicit upper bound; decide each with N(x,h).
That computes the exact minimum by a finite procedure (may
be exponentially expensive). It is a different frontier
from RC-03's pre-first-descent signed rank reserve.

    Collatz iff M_phase(h)→∞ iff R(x)<∞ for every fixed x.

If all root, a finite source window has finitely many bounded
reserves; nested sets eventually avoid any such window.
Conversely a nonroot source has arbitrarily large h_i, so
bounds all M_phase(h) from above. If the nondecreasing
integer M_phase remains bounded it is eventually constant,
and that actual constant source is a nonroot witness. This
argument needs no exchange of moving-source and fixed-source
limits. Finite scans cannot prove divergence.

Connection to RC-01: if before first descent a source has
signed rank reserve r_i=2i−V_i≥b, then i≥b because each
a≥1. At a fixed source, for b≥N(x,h) the phase level h has
therefore been attained by that time (or earlier). The
reverse implication need not hold: a long rooted trajectory
can keep extracting phase after its first descent. No
identification of the two budgets or new claim about RC
minimum-source asymptotics is made.

## EC-03. Reserve is within a logarithmic gap of terminal rail distance

Let the terminal rail be
`A={ (4^(d+1)−1)/3 : d≥1 }`,
the positive nonroot immediate predecessors of 1.
For x>1 which roots after tau steps, its directed computational
distance L to A is tau−1: entering A means the very next step
roots, and a first-hit path has no earlier A contact. If x never
roots, this distance is infinity. Set L(1)=0 by convention.

For a rooted nonroot path, its last valuation is
a_tau=2(d+1), d≥1, and k_(tau−1)=2(4^d−1)/3.
The elementary identity

    v3(4^d−1)=1+v3(d)

follows by binomial expansion for 3∤d and induction under
cubing (a unit ≡1 mod 3 gains exactly one valuation when
cubed and subtracted from 1). Consequently,
v3(k_(tau−1))=v3(d). Since d_i≤i and d_i=0 after ground,

    max(0,L−v3(d)) ≤ R(x) ≤ L.

We also have V_tau≤2tau+ell, ell=floor(log_2 x), by IC-02.
The preceding tau−1 letters each cost ≥1; so
2(d+1)=a_tau≤tau+1+ell, i.e. 2d≤L+ell.
It follows that

    0 ≤ L−R(x) ≤ floor(log_3 d)
               ≤ floor(log_3((L+ell)/2)).

This is an exact logarithmic comparison, not statistical
correlation. The terminal exponent's ternary divisibility
accounts for the possible gap. An infinite directed distance
implies an infinite reserve by EC-02. This identifies the
phase-order reserve up to a logarithmic correction with
distance to the relevant terminal rail, but deriving a finite
bound on that distance is still the global problem.

The rooted examples 27,97,251,871,6171 have L=40,42,21,64,95
respectively and R=L in these tests. They are finite controls,
not a claim of equality for all paths. The implementation
tests the stronger v3(d) inequality, not only the loose log
bound. A nonzero gap occurs at x=113 → 85 → 1: L=1 but R=0,
since the terminal predecessor has centered address 42 with v3=1.
Thus even zero peak depth does not mean a nonroot seed is already
at the ground state.

## EC-04. Encoding-first macroblock discharges and exact target cost

Start at x=2^(r+1)b−1 with r=v2((x+1)/2)≥0 and b positive
odd. The initial all-one run has exactly length r:
in the complementary centered lane k+1 is multiplied by
3/2 whenever a=1. It ends at 2·3^r b−1; the next letter
has a=e+1, where

    e=v2(3^(r+1)b−1)≥1,
    y=(3^(r+1)b−1)/2^e.

Thus the block 1^r(e+1) is a growth excursion followed by
its first discharge. It retains the *same* b and consumes
binary rank r+e+1, with carry given by the actual word.
The output y is a positive odd ternary unit. Equivalently

    2^e y + 1 = 3^(r+1)b,
    x+1=(2/3)^(r+1)(2^e y+1).

This is a precise cost from a source's encoding to a chosen
target form, not mere Euclidean distance.

Fix r and a positive odd ternary-unit target y. Then

    2^e y ≡ −1 mod 3^(r+1),  e≥1.

The order of 2 modulo 3^(r+1) is exactly 2·3^r: for even
exponents e=2u, v3(2^e−1)=v3(4^u−1)=1+v3(u),
and odd exponents cannot equal 1 modulo 3. Therefore 2
generates all 2·3^r units. There is a unique residue class
of e mod 2·3^r, and its least positive representative E_r(y)
can be extracted digit by digit. Start at the unique
binary parity mod 2 solving the condition mod 3. At each
new ternary digit choose exactly one of e+j·2·3^t,
j=0,1,2, because the order triples at each refinement.
If the representative is zero, choose the full positive period.

All source preimages for this particular macroblock distance
r and target y are exactly

    e=E_r(y)+2·3^r t,      t≥0,
    x=2^(r+1)(2^e y+1)/3^(r+1)−1.

Indeed b is a positive odd integer by congruence, so the
prescribed all-one run has exactly length r; the discharge
is exact because y is odd. This parameterizes the actual
source deck without dropping any signs or carry. For fixed
r,y the least source is t=0; for a prescribed finite set of
ternary-unit target forms minimize these explicit values.
No distribution assumption on the discrete-log residues.

**Direct ground discharge.** With y=1, the unique residue
is e≡3^r modulo 2·3^r (the half-period equals −1, the
unique unit of order two in this odd prime-power ring).
Equivalently e odd and 3^r divides e, as follows also
from v3(2^e+1)=1+v3(e) for odd e. Thus the least source
whose exact all-one run of r≥1 steps is followed by a
single discharge to 1 is

    x_min(r)=2^(r+1)(2^(3^r)+1)/3^(r+1)−1.

This yields 3,151,26512143,... for r=1,2,3 and gives the
necessary cost log_2(x+1)≥3^r−(r+1)log_2(3/2).
For r=0 the formula gives x=1, a legal root loop, not a
positive nonroot first hit (least nonroot is 5).

This double-exponential source shape is a genuine finite
withdrawal constraint for a specified local discharge
mechanism. It is **not** a bound on total all-one runs
before eventual root, nor a claim all trajectories discharge
in one block. The exact block starting x=7 has r=2,e=1,y=13:
it increased the source after its purported discharge.
For repeated blocks the next input b and r change. A global
budget must pay successive actual source changes instead
of treating each local estimate as a bound on the original
seed. All previous RC and mixed-orientation liabilities remain.

## EC-05. Local address aliasing defeats finite digit proximity

Let x be any rooted positive odd source with a supplied
root word w. Fix any binary precision L_bits≥0 and any
desired run h≥1. Pad w by legal root-loop letters 2 until
its total V+1≥L_bits. Write its ranks P,H and original
k=(x−1)/2. By SA-02's lawful parallel deck, the lifted
source X=2(k+Pq)+1 goes along exactly the padded word to
endpoint 1+2Hq for every q≥0.

Pick the unique residue q≡(2^h−1)H^(−1) mod 2^(h+1)
with q in [0,2^(h+1)−1]. It is positive odd and
v2(Hq+1)=h. The lifted endpoint therefore has h successive
growth letters, and the centered address after that run
is 3^h b−1, a ternary unit. If the padded root word
length is n, the lifted path has d_(n+h)=n+h. It cannot
have hit 1 earlier, since it ends nonroot. Also

    X≡x mod 2^L_bits,     R(X)≥n+h.

Thus arbitrarily large withdrawal reserve occurs arbitrarily
close in **any fixed finite binary address neighborhood of
any known rooted source**, with explicit lawful lifts.
This does not create a nonroot infinite positive integer;
the source varies as h or the precision increases.
No continuous locally bounded real-valued reserve upper bound
on the whole positive integer domain in the 2-adic topology
can satisfy the required property. If the proposed reserve is
finite at the root and locally bounded there, refuted.
Encoding-first means the full authenticated encoding, not a
fixed number of low bits or an arbitrary loss of place value.

## EC-06. Native Talisman threshold witness vs conductor cost

For a threshold 1≤h≤n and actual prefix length n,

    d_n≥h iff k_n not divisible by 3^(n−h+1)
           iff B_n not divisible by 3^(n−h+1).

The first equivalence follows from d's exact definition
(including root); the second follows from B_n=P_n k_n−H_n k_0,
with P_n a 3-unit and n−h+1≤n. At n<h, d_n≥h is impossible.
A native admitted Talisman bank at m=n−h+1 reads the zero/nonzero
turn for integer operand B_n. In particular h=n requires
only the first ternary digit of B_n, NOT a 3^n bank.
IC-07's full phase read is more informative; here only the
threshold is tested. Retain full B_n, the original word,
the declared bank and its actual epoch. Gamma still integrates
the separately derived u_i lane.

Hostile control: the all-one run of length h from
2^(h+1)−1 has d_h=h and is detectable with the same finite
first-digit Talisman epoch for arbitrarily large h. This
refutes the inference that observing a large phase order
must itself consume proportionally many newly paid Talisman
digits. The source changes with h; no fixed-source
exhaustion argument follows. The missing resource is in
GENESIS of these encodings, not merely the cost of reading
a particular aggregate witness.

## Verdict and next probe

The author-proposed structure-relative reserve is now exactly
rail-invariant and quantitatively tracks computational distance
to the terminal rail. Local target decks have explicit
discharge costs (particularly the exponential exponent
required for a direct ground discharge after a long growth
run). The phase frontier has a finite complete compiler.
Nevertheless the hidden nonrenewable original-source reserve
has not been bounded: neither local contacts, mere source
height, finite-digit proximity, nor Talisman read cost can
be promoted to a universal proof.

Try to compose the target-relative block costs with the
AUTHENTIC fixed-source ancestry and RC's no-descent intervals,
charging the creation of new block encodings without reusing
a previously paid source degree of freedom. Any successful
finite bound B(x) on the extraction ledger must be obtained
without already using the first-hit time or finiteness of R.
An alternative verdict-changing proof is M_phase(h)→∞.
Neither follows from the finite minima through level 64.
No claim of novelty against the complete literature or
physical entropy conservation.
