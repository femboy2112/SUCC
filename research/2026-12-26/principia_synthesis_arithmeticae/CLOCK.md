# SA-9. One word per depth suffices for the deadline decision

The late sister [#1119](https://github.com/femboy2112/SUCC/pull/1119)
proves a complete signed envelope at a *fixed* accelerated inverse
depth n. Its central positive cell can require a higher-cost word.
Here we use SA-7 to solve a different question, including in this cell.

**Theorem.** Let x≥2^70 and y be positive odd integers and N any finite
nonnegative integer. For j=0,...,N let w_j be a legal word ending at y
with least total binary depth, breaking ties by **greatest** affine
carry. Skip empty fibres. The following are equivalent.

1. Some positive odd z<x reaches y in at most N accelerated steps.
2. For some j≤N the inverse of y along w_j is less than x.

This works for any target. For the operation apply it at every actual
cut n with N=n+L. No earlier-payload hypothesis, oracle for reaching 1,
external convergence range or cycle exclusion is used.

**Proof.** The reverse implication is literal replay. If y<x then the
empty path wins. Otherwise, given a witness, take a shortest path from
its source to y. No state repeats. If it visits an input below 2^70,
drop the prefix through the state immediately *before* the last such
input, making that low input the new source u. Otherwise let u be the
original source. In either case u<x, and every input after u is a
distinct odd ternary unit at least 2^70. Keep the remaining j letters
of total binary cost A. By [SA-7](OCCUPATION.md), even allowing u=1,

    ρ = 2^A y / (3^j u) < (4/3)(9/8) = 3/2.

If w_j has the same cost its carry is at least as large and hence its
source is at most u. If its cost a is smaller then its source is

    (2^a y−C_max)/3^j ≤ 2^(A−1)y/3^j < (3/4)u.

Positivity follows by legal inversion. Either case supplies the
desired witness. This proof needs all shorter depths because it
may trim a prefix. It finds some cheaper source, with no guarantee
of the absolute cheapest or of the original arrival depth.

**Corollary for exact depth.** If *every* length-j path into y has
distinct inputs and all its inputs are at least 2^70, the minimum
clock and largest carry do attain the minimum source at that depth.
Apply the argument to the actual minimizing path without trimming.
It suffices that y be nonperiodic with all its ancestors above that
floor. More generally it suffices that y have no period <j and all
ancestors be above the floor. On a least-obstruction component every
ancestor stays above its least seed. In particular, up through a first
repeat along a least candidate the **actual prefix itself** must be the
minimum-clock, maximum-carry word at its terminal. For this last claim
only the actual path needs distinct inputs. A smaller clock on another
path would save a factor of at least 16/9 relative to x by SA-8, even
if the other path repeated. At equal clock an increased carry also
wins. This applies after q=0 just as before it.

**Symbolic elimination.** Fix two distinct words of length j. Suppose
their terminal residues C/2^A modulo 3^j agree. The word with higher
A, or smaller C at equal A, can never be such a least prefix through
first repeat. This eliminates its entire binary cylinder under the
stated floor and distinctness conditions. The remaining candidates
must pass the single word test at *every* depth of every cut as well
as the comparison 8P<9H. Prefix optimality alone does not suffice.
The protected words in SA-5 pass the entire bounded test up to their
chosen deadlines. Letting N grow without bound remains a separate task.

**Construction.** For j≥1 a terminal multiple of three has no positive
inverse. Otherwise reverse with exponent 1 or 2 according to parity
modulo three. If the resulting predecessor must be a unit and is not,
increase the exponent by two. This changes the predecessor by 2^a y
which is 1 mod 3. Thus a feasible word has cost ≤4j−2, as in #1119
MC-03. In the [optimizer](clock.py) memoize the remaining target
residue modulo 3^j, remaining length and budget. Increase the total
budget from j until success, at worst 4j−2. Try every admissible
last exponent up to this budget leaving at least one per earlier turn.
The residue determines the previous residue modulo 3^(j−1). A cheaper
earlier prefix always wins for this fixed last exponent. At equal
cost the carry update C←3C+2^A is increasing. Induction proves the
winner, including the bound used for each remaining subproblem.
Each winner is replayed on the actual target. There may still be
exponentially many intermediate states. One candidate per depth
is an output bound, not a polynomial running-time assertion.

**Hostile check.** At y=1,j=22 the optimizer returns cost 43, source
251. The all-2 word has cost 44 and source 1. This refutes a universal
fixed-depth version and illustrates the repeated-input exception.
The deadline includes depth zero. The [receipt](clock.json) also
compares 320 lifted high-source tests against II's all-word search.
