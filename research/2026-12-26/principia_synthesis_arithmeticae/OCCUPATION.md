# SA-7. A selected reciprocal bound with no time cutoff

**Theorem (integer certificate plus an infinite tail).** Let a contiguous
segment of an accelerated positive orbit consist of distinct odd ternary
units y, each at least X = 2^70. In any order imposed by that orbit,

    Σ 1/y < 7/20,       ∏ (1+1/(3y)) < 9/8.

The second conclusion still holds with one extra initial input ≥ X,
even a multiple of three. A single primitive lap qualifies when its
minimum clears X. Arbitrarily many laps do not qualify. Every finite
prefix of an escaping orbit above the floor qualifies after removing
the initial input. The bounds are uniform with strict slack, so pass
to the infinite sum and product.

## Derivation

Expand from the first through the last listed odd value using the
shortened map S, taking (3y+1)/2 on an odd input and y/2 otherwise.
These shortened states are distinct. Equal even states would lead by
the same number of halvings to equal listed odd states. Each state is
at least X since the next odd state is at least X.

Write N(U) for the number of listed odd states strictly below U. If
N(2^i) ≤ L_i for i≤a, the number of *all* shortened states below 2^a
is ≤ B_a = Σ_{i=0}^a L_i. Group by the exact number of halvings to
the next odd state. For each such number the assignment to that next
odd state is injective. This is the reason to retain an even-state
allowance when reusing the earlier estimates.

**Binary positions.** A parity word of length p in shortened time
determines one input residue modulo 2^p. Inductively the two lifts at
the next depth have images differing by a power of three,
so exactly one lift has either desired parity. In an interval of length 2^p there is at most one input per
word. This asserts no probabilistic law on the visited states.

Use d=71,...,450, p=d−3 and w=5,6,7,8. To bound N(w·2^p) allow
p final shortened positions for which the shift may be unavailable.
For the rest shift by precisely p positions. The images are distinct.
Index the slots [(q−1)2^p,q·2^p) by q=1,...,w. A prefix of length j
and weight k (number of odd inputs) has homogeneous part 3^k y/2^j.
The nonnegative additive part is at most (3/2)^k−1. This follows by
induction since even steps halve and odd steps send t to (3t+1)/2.
Thus a possible input in slot q must satisfy

    q·2^p > X,    (q·2^(p−j)+1) 3^k > X    for 1≤j≤p,
    S^p(y) < q·3^k + (3/2)^k                    at j=p.

The first parity is odd and its j=1 barrier is automatic. Count such
prefixes for each q by starting with coefficient one at weight one.
Append a bit by Pascal addition, then zero every weight violating the
new barrier. This is the function profile in [occupation.py](occupation.py).

**Divide at an earlier height.** Choose a single cutoff a in 0,...,d−1.
At most B_a images can lie below 2^a. For the rest keep only words
whose last upper bound has integer part ≥ 2^a. Equality is retained
conservatively. The first a for which the word disappears is the bit
length of q·3^k+floor((3/2)^k). Bucket by that length, clipping at d.

For a *fixed word* the slots surviving these necessary inequalities
form a suffix of 1,...,w. The actual visits may be any subset. The
possible initial integers in consecutive slots differ by 2^p, a unit
modulo three. In a suffix of length l at most l−floor(l/3) can be
ternary units. This capacity equals the number of slots counted from
the top after omitting every third slot. Accordingly sum the high
histograms for q=w,w−1,w−3,w−4,... . This counts an upper bound,
without assuming which slot a real path omits. Applying this shortcut
to a non-monotone list of actual visits would be invalid.

Minimize the sum of low capacity and high count over a and include
the option of counting all surviving words with no low part. Add p.
This bounds N(w·2^p). Set L_d equal to the w=8 bound, starting with
L_i=0 through i=70. The recursion uses only smaller heights.

**Layer sum.** Integrate N(u)/u² from X to infinity. Each odd input
contributes exactly its reciprocal. On [(w−1)2^p,w·2^p] replace N
by the upper endpoint bound. The multiplying weight is exactly
1/(2^p w(w−1)). There are 1,520 finite rows. This covers u through
2^450, including the portions contributed there by small states.

**Tail.** For d=5h+i, h≥90, i=1,...,5, use the whole interval below
2^d and shift 5h shortened positions. For k≥3h the number of inputs
is at most 2^i times the number of corresponding parity words. Weight
them by (3/2)^k and sum over all words. Dividing by 2^d gives the cap

    ((5/4)^5 / (3/2)^3)^h = (3125/3456)^h.

For k<3h the distinct images are below (2^i+1)·27^h. Also allow 5h
unshiftable starts. The integral on [2^(d−1),2^d] is at most the
bound on N(2^d) divided by 2^d. Summing first in i gives at most

    Σ_{h≥90} [5(3125/3456)^h + 6(27/32)^h + 5h/32^h].

The program uses the exact geometric series and its derivative. See
[occupation.json](occupation.json) for the two rational sums and their
sum < 346046/10^6 < 7/20. With t=(7/20+2^−70)/3, expanding the finite
product gives coefficients majorized by t^j/j! (expand the j-th power
of the sum). Thus it is at most 1+t/(1−t/2) < 9/8. The main program
also checks the sharper bound (1−t'/32)^−32 using the actual rational
sum in t'. Its binomial coefficients dominate the same series.

[Independent calculation](independent.py) multiplies packed polynomials
by 1+z at z=2^456, clears inadmissible low coefficients, and accumulates
sparse endpoint events. No coefficient can carry into the next since
there are fewer than 2^450 words. It reproduces the ordered row digest
and rational finite sum, then bounds the tail with the unsimplified
five coefficients. These are two implementations of the same proof.

## SA-8. Consequences for the least counterexample and rank debt

Suppose x≥X is the least positive odd nonterminator, y_i=T^i(x) for
accelerated T. All states are ≥x. At any n≥1 with distinct input
states y_0,...,y_(n−1), put P=2^A, H=3^n. Then

    1 ≤ y_n/x = (H/P) ρ_n,     ρ_n < 9/8,
    8P < 9H,    A ≤ floor((n+2) log₂3) − 3.

In particular an integer comparison 8P≥9H anywhere up to and including
the first repeat excludes minimality. At every strict crossing P>H,

    x ≤ y_n < 9x/8,   y_n ≡ 1 or 7 mod 9,   y_n ≡ 3 mod 4.

Indeed y_n is a unit. For y_n≡2 mod 3 the legal ancestor (2y_n−1)/3
is smaller than x. For y_n≡4 mod 9 the ancestor (8y_n−5)/9 along
(1,2) is smaller. If the next valuation is ≥2 the next state is
smaller. Thus the incoming valuation is even and the outgoing one
equals one. The test extends to every inverse word with homogeneous
ratio H'/P'≥9/8 at this terminal, since its positive inverse source
would be smaller than x. At most one crossing occurs in every five
successive cuts before repetition. Two separated by j would require
8/9 < 2^a/3^j < 9/8 for an integer a. For j=1,2,3,4 no power of
two lies in the open interval (8·3^j/9,9·3^j/8). The endpoint j=2
matters. None of this forces a crossing.

There is also a **causal potential with the opposite sign**. Let
γ=24−15 log₂3>0. On joined maximal returns ending at such cuts define

    Q_j = 15 log₂(x_j/x) + 10 a_j + 15 log₂((9/8)/ρ_{K_j}).

Here K_j is elapsed odd time and ρ is accumulated from the true inputs.
Q is nonnegative, computed from past data alone. Direct substitution
in the debt identity gives, exactly,

    5g_j−a_j = γ a_j + Q_(j+1)−Q_j.

Any proposed paying reserve must therefore pay at least γ per odd date
after adding Q to that reserve. This is a necessary price. It has the
wrong sign to supply the reserve. In particular before repetition

    5D−K > γK − 15 log₂(9/8).

For an escape, distinctness and positivity imply y_n→∞, so H/P→∞
and 5D−K−γK→∞. Consequently **a cofinal bounded upper excess over
the exact critical line** already suffices to rule out escape. In
integer form this asks only for H≤B(x)P along infinitely many cuts,
with B independent of the cut. It leaves cycles. A primitive cycle at
this height has 1<P/H<9/8 on one lap and requires a separate obstruction.
Iterating its lap in the occupancy estimate would be an error.

## Attribution and scope

The counting question has substantial prior art. Garcia and Tal,
[A note on the generalized 3n+1 problem](https://doi.org/10.4064/aa-90-3-245-250)
(1999), study sparse unbounded orbits. The summability implication
and discrepancy observation appear explicitly in [this MathOverflow
discussion](https://mathoverflow.net/questions/513539). Nikzad, Frinkle
and Bagherzadeh, [Hexagon 2611.00033v1](https://hexagonmath.org/2611.00033v1)
(2026), report a uniform reciprocal bound 1 and product 4/3 for
nonrepeating paths above 1. Their statement has a much lower floor.
This packet derives its own high-floor constants by recursively
bounding shifted occupancy, with no prior orbit census as a premise.
No priority claim. [Barina (2025)](https://doi.org/10.1007/s11227-025-07337-0)
reports verification below 2^71. Accepting that external computation
puts every hypothetical nonterminator above the floor. It was not
rerun here and is unnecessary for the stated conditional theorem.
