# PRINCIPIA SYNTHESIS ARITHMETICAE

**Operation Macaroni Press IV · research draft · Collatz remains open**

For a hypothesized least nonterminating odd x, a cheaper source meeting
any later state is decisive. Two results here put limits on opposite
sides of this test.

* [SA-3–5 · late cuts](LATE_CUTS.md). A finite inverse problem at
  the formal point −1 exactly classifies bounded-lag competition on
  tall prefixes under explicit hypotheses. It produces the family
  2^r−1, r=95 mod 128, with a smaller co-terminal source. Conversely
  **any prescribed finite valuation word** can occur after complete
  payload exhaustion, with no direct descent or lag-L witness anywhere
  up to its end. The starts vary.
* [SA-7–8 · selected occupancy](OCCUPATION.md). For a distinct segment
  of odd ternary units above 2^70 the reciprocal sum is below 7/20.
  Thus every prefix of a least obstruction at that height through its
  first repeat has **8·2^A < 9·3^K**. This has no time cutoff. It
  identifies a necessary price for any genuine paying reserve.
* [SA-9 · minimum clocks](CLOCK.md). At a threshold x≥2^70 the
  complete decision for smaller positive sources by a deadline needs
  one winning word per depth, even after quotient exhaustion. The
  single-depth version without further assumptions fails.
* [SA-6 · crossing support](CROSSING.md). At the lower floor 10^6,
  combining ancestor and forward restrictions extends MC-5's 25x to
  123x. The guard remains conditional on minimality and distinctness.

## SA-1. What survives a change of chart [proved on finite histories]

The [ledger](press.py) takes a nonempty list of independently supplied
positive odd return sources and an optional last target. Use the maps of
[I](../principia_coercivitatis_regenerativae/README.md),
[II](../principia_mergeris_causalis/README.md) and
[III](../principia_polorum_regenerativorum/README.md) without changing
their clocks. Shortened 1^a 0^e means accelerated 1^(a−1),(e+1).
Each mark (A,K,C) acts by (3^K x+C)/2^A. Concatenation multiplies
the diagonals and replaces C by 3^K_right C_left + 2^A_left C_right.
This is the ordered Pascal cut. Commuting two marks can change C.
The stored PCC tape retains the full regeneration tie, the two
complementary units, local rank gaps and every signed transported term.

At a supplied seam δ_j = next supplied input minus actual local output,
substitution yields J_(j+1) = 3^a J_j + 2^A_(j+1) δ_j. Thus all
prefixes have J=0 iff all seams match. With 1,9, terminal 1 the
noninitial currents are 32,0. No aggregate merger, margin or budget is
certified across the first false seam even if the current later vanishes.
The local observations and the supplied comparator tapes remain visible.
The joined trace 83,47,121,91,103,175,445 ending at 167 has score 28
and zero current throughout. A genuine divergent path would have that
same zero-current property.

At every accelerated step the odd index m=(x−1)/2 has the two
expressions m=Pq+U at the source and m_end=Hq+W at the target.
For the next letter v write q=2^v q'+k and W+Hk=2^v s+d. Then

    P'=2^v P,  H'=3H,  U'=U+Pk,  W'=3s + 2·[v odd].

Indeed 6d+4 equals 2^v times 5 or 1 according to parity of v.
This follows by reducing the new odd output modulo three and using
0≤d<2^v. Each local high quotient, low term and phase is stored.
At a clean return cut the full mark is recomputed on the joined labels,
so a locally refreshed quotient is never substituted for the original.
The cumulative contraction margin is (P−H)x−C=P(x−y). For P>H descent
is equivalent to q≥max(0,floor((W−U)/(P−H))+1). The signed contrast
is (x−y)/(x+y) as in #1115. The test 165→167 in 17 letters has
P>H and still fails at this cut. It already descended earlier.
The bipolar coordinate P(y−1)/4^K can decrease with y increasing.
Optional lag L invokes the complete II bank. An absent search is tagged
by lag=None. The unbounded problem is not inferred from a finite miss.

For ζ=exp(πi/6), i=ζ³, ω=ζ⁴, (1+i)²=2i and (1−ω)²=−3ω.
Therefore 3/2 = ζ^5 ((1−ω)/(1+i))². The unit ratio
(−ω²)^K/(−i)^A has unwrapped exponent 2K+3A, with residue and
winding retained. This agrees with the squared cross phase of #1118.
The ternary log-four chart of #1111 has a **different** wrap.
Its aperture in the local ledger is two trits. Its anchor at output
1 is 21. The formal image of −1 used in SA-3 is a third object.
The III toll on e uses min(a+b,b') and keeps e divided by the toll.
Neither a squared phase nor a finite digit records the high quotient.

For each signed prefix sum use the native odd masked turns at
3^depth and 5, with a checked source conductor. The binary residues
are computed from the supplied terms. Select a power of two making the
product of moduli exceed twice the sum of absolute terms. Successive
CRT reconstruction is then unique on that signed interval. The control
±45 aliases at 9 and 5 and separates with the complement. The full
ternary journal and all individual binary quotients are carried too.

The chronological lanes are (w,r,0,0) after an initial zero row, where
w=5g−a and r=w−H_local(x)+H_local(y) uses I's recurring-edge reserve.
These are explicitly supplied observables on the inherited receiver
chart. The mixed tape uses shape 1/2 and discount 1/3. The nilpotent
chronological shift gives inverse shape −1/2 on each finite tape by
the binomial product identity. We check lane inversion against the
separate coefficient implementation, retain the reciprocal anchor and
keep the actual J*0 emission journal with its own resolvent identity.
No equality between emission amplitudes and the supplied integer
observable is asserted. The cut-by-cut Gamma current is separate.
The SUCC forward word and FUCC inverse meet on the same legal
incidence support. None of these transforms generates an extra sample.
Verification recomputes the full record from its supplied inputs.
It checks consistency and cannot authenticate the origin of an input.

## SA-2. Terminating refinement on a finite bank [proved]

For any finite bank of true return edges keep t=(x+1)/2^a exactly.
Start with no bits of a. At every stage use vertices (t,a AND mask).
The Bellman value after i rounds is the largest score along a walk
of length ≤i from each vertex, including the zero-length walk.
This follows by induction with simultaneous updates. A fixed point
is a nonnegative potential paying every edge. Strict improvement at
round |V| yields a walk of |V| edges whose first repeated vertex
bounds a positive subwalk. Deleting any nonpositive closed subwalk
would contradict the strict improvement over shorter walks.

Sew that specific witness, including the last seam. A faithful witness
is reported as a real positive cycle. Otherwise some adjacent endpoint
ranks differ since t agrees. Add the least differing bit across these
failed seams. This single previously absent bit separates at least one
false transition, the least possible positive number of binary tests
for this witness. There is no claim of globally minimal partitions.
After at most bit_length(max endpoint rank) splits all observed
vertices are exact. Thus the finite algorithm terminates with either
a paying potential on this bank or an authentic positive cycle.
For example the bank of odd starts 33 through 599 requires mask 3
in the recorded run. A larger bank can require fresh bits or a larger
initial payment. The fixed-window shadows in I and III obstruct the
passage to a uniform bound.

## Remaining obligations

For a positive ordinary source the PP address U must stabilize, while
the terminal extension W continues. The exact surviving language is
II's stabilized positive addresses avoiding 1 and smaller ancestors at
all cuts and all finite lags. The #1117 same-(K,A) maximum-carry test
is a subset of the lag-zero bank. The SA-4 witness changes binary cost
and keeps K fixed. SA-5 survivors automatically survive the same-clock
test through the stated cut. Reference-measure thinning, even exponential,
leaves individual positive addresses unresolved.

* **Escape.** Under the high floor, H/P must tend to infinity. Attack
  the strictly weaker target of a finite seed-dependent cap on H/P at
  cofinally many complete returns. Equivalently bound the critical
  excess 5D−K−γK above there. Use I's signed resets with the terminal
  reserve retained, or exhibit one cheaper co-terminal source.
* **Cycles.** A primitive lap requires 1<P/H<9/8 and an actual legal
  word with P−H dividing C. Rotate to the smallest source and retain
  the III exceptional exits. Enlarging its fixed divisibility family
  does not exclude unrestricted lap lengths.
* **Discriminator.** For a surviving prefix compute the largest prefix
  P/H, the latest three distinct-pole residuals L_i of I, and the least
  lag meeting a cheaper source (record finite misses as lower bounds).
  Group by consumed initial bit length and by actual remaining
  quotient. Compare adjacent prefixes *of one seed* after each switch.
  Reject any proposed recharge bound already violated by the protected
  (1,2)^m lifts or by expanding switches with small first L. The next
  positive result needed is a uniform payment per chain of switches,
  including H≤P templates with positive relaxed price. Summing a
  lower bound on unused quotients as if they were spent is invalid.

**Classical scope.** The integer guard SA-8 does not require a lower
bound on |A log 2−K log 3| when the contraction exceeds its correction.
III supplies one-sided rational separation for specified finite period
ranges. Neither replaces a Baker-type estimate at unbounded exponents.
Finite parity and inverse counts use no Weyl cancellation for a chosen
path. The signed pole criterion uses no distribution assumption on
fractional parts of powers of 3/2. There is no conclusion about a
general Mahler problem. The unbounded selected transfer is still open.

See [validation and pins](VALIDATION.md). No universal proof or
literature priority claim.
