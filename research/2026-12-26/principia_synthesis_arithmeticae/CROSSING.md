# SA-6. Forward and inverse support at a common cut

Adopt the hypotheses of [MC-5](../principia_mergeris_causalis/CROSSING.md).
Let x≥10^6 be a least positive odd nonterminator. Assume y_1,...,y_(n−1)
are distinct, y_i=T^i(x) accelerated. At a strict coefficient crossing
P=2^A>H=3^n the following are necessary.

| Bound on n−1 | Conclusion |
|---|---|
| 123x | y_n is 1 mod 3 and its incoming valuation is even |
| 36x | the outgoing valuation is 1 |
| 3x | y_n is not 4 mod 9 |

At the middle bound the next cut cannot stay crossed. Its terminal
is 2 mod 3, and n≤123x. To apply the bound to that cut one needs
distinctness including y_n. Alternatively ρ_(n+1)=ρ_n(1+1/(3y_n))
is still below 3/2 using the middle product bound, so the same
ancestor contradiction applies even if y_n is a repeat.

## Proof

Let m=2^d 3^g. Split the noninitial odd states into unit classes j
modulo m. The first d shortened parity decisions are fixed on a class.
At shortened date i write z=(hy+c)/p with p=2^i, h=3^k and k the odd
weight already spent. All z≥x, including even intermediates by halving.
For i<d and z odd the residue of z is fixed modulo 3^(g+k) since
changing y by m changes z by hm/p. This is a gain of k trits.

For such a z, every legal inverse word of length l≤s=min(g+k,9)
and cost b forces z≥(3^l/2^b)x by minimality of x and positivity of
the carry. Legality is decided by its ternary congruence at this depth.
Starting from the residue, undo the last letter v by (2^v z−1)/3,
choosing v odd at 2 mod 3 or positive even at 1 mod 3. At a multiple
of three no further reversal exists. Actual odd targets give positive
odd predecessors on the whole congruence class. In the residue
calculation the representative itself can be even. The accumulated
multiplier is maximized including the empty word. If
2^(b+v+s−l−1)≥3^s, even filling the remaining s−l−1 slots with
ones cannot beat one. Thus pruning here loses no larger value.

Write R for that greatest multiplier at an odd cut, one elsewhere.
With S=2^16·10^6, the bound z≥Rx gives

    S(y−m/2)/x ≥ floor((p S R − 2^16 c)/h) − 2^15 m.

Take the maximum over the cuts, including the trivial R=1 floor at
the final date, to obtain D_j>0. As in MC-5 the decreasing geometric
majorant of (1+1/(3y))^(3m) is (y+m/2)/(y−m/2). With spacing m
the majorants telescope separately in each class. For n−1≤Bx the
product over i=1,...,n−1 raised to 3m is therefore bounded by

    ∏_j (1+u_j/D_j),     u_j=m S N_j/x,     Σ u_j ≤ m S B.

Sort D. Set U=m S B+Σ_{j≤k}D_j with D_k≤U/k≤D_(k+1), using infinity
at the end. The product is at most (U/k)^k / ∏_{j≤k}D_j by the
AM–GM argument in MC-5. For target a/b check the integer comparison

    U^k b^(3m) < k^k (∏_{j≤k}D_j) a^(3m).

With d=14,g=1 the new rows (B,a/b,k) are (123,3/2,16106),
(36,1333/1000,15277), (3,9/8,10723). Each next B fails this
sufficient comparison. At equal depth using only g trits on each
odd date gives B=114 for the first target. At d=10,g=2 with the
same spacing across variants, binary-only, original-state ternary,
and all odd dates using g trits give 54,57,65. These are bounds on
the relaxation, with no evidence of sharp actual orbit thresholds.

Finally y_n < (x+1/3) a/b. The first and third rows contradict the
predecessor floors (3x+1)/2 and (9x+5)/8 respectively at the forbidden
residues. The middle row gives y_n<(4x−1)/3, forcing valuation one
since the next state is at least x. This proves the table.
[Exact calculation](crossing.py) · [receipt](crossings.json).
