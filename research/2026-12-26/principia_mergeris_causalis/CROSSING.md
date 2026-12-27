# MC-5. A merger-constrained occupation bound [PROVED CONDITIONAL ON MINIMALITY]

Assume x≥10^6 is the least positive odd seed not reaching 1. Let
y_i=T^i(x) and A_n be the sum of its first n accelerated exponents.
At **any** n≥1 with 2^A_n>3^n and distinct y₁,…,y_(n−1),

* if n−1≤25x then y_n≡1 mod 3, so the last exponent is even,
* if n−1≤x then additionally y_n cannot be 4 mod 9.

In particular these apply at a first coefficient crossing, including
an arbitrarily narrow crossing on a minimal binary representative.
There is no assumption that crossing exists. Distinctness holds up to
a first repeat, including the first cycle traversal when x is periodic.
Repeating a cycle to amplify these inequalities is invalid.

## Proof

Every positive odd state with a path meeting any y_i is at least x
by minimality and determinism. Thus for any noninitial state y:

1. y is a ternary unit. For y≡2 mod 3 the predecessor (2y−1)/3
   forces y≥(3x+1)/2. For y≡4 mod 9 the predecessor along (1,2)
   is (8y−5)/9, forcing y≥(9x+5)/8.
2. If the outgoing valuation is at least a, then 3y+1≥2^a x.
3. Write y+1=2^r c, c odd. If r≥2 and 3^r c≡1 mod 4 then MC-3
   gives the co-terminal source (y−1)/2, forcing y≥2x+1.
   For r=1 the outgoing valuation is at least three under this
   congruence, so again y<2x is impossible. In particular every
   visited y<2x must have complete exit t=1.

These restrictions also apply after total payload exhaustion. They
use an alternate *source* comparison at each state, without lifting
a replacement backward through a prefix already consumed.

Set M=384. For each odd ternary unit j mod M let a=min(7,v₂(3j+1)).
Put s_j equal to the largest of

* 6 and 2^(a+1),
* 9 if j≡2 mod 3,
* 12 if r=v₂(j+1) lies in [2,5] and 3^r (j+1)/2^r≡1 mod 4.

Each test is fixed throughout a class because 128 divides M.
For every such y we have y≥s_j x/6−1/3. Keep a conservative
lower bound on the shifted minimum

    y−M/2 ≥ x d_j / D,      D=6·10^6,       d_j=10^6 s_j−1154.

Sorting the 128 classes by s gives the following multiplicities,
reproducible just by the preceding congruences.

| s | 6 | 8 | 9 | 12 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|----|----|----|----|-----|-----|
| count | 17 | 16 | 33 | 30 | 16 | 8 | 4 | 2 | 2 |

For ρ(y)=1+1/(3y),

    ρ(y)^(3M) ≤ (y+M/2)/(y−M/2).

Indeed with t=1/(3y), expand (1+t)^(3M). The linear coefficient
is 3M and every subsequent coefficient is at most 3M/2 times the
previous one. Sum the majorizing geometric tail since y>M/2.
Within each residue class distinct points have spacing at least M.
Multiply the decreasing bounds on its N_j points from smallest up.
They telescope, so

    [∏_{i=1}^{n−1} ρ(y_i)]^(3M) ≤ ∏_j (1+u_j/d_j),
    u_j=M D N_j / x ≥ 0,     ∑u_j ≤ M D B     when n−1≤Bx.

For completeness let d be sorted and choose k with d_k≤λ≤d_(k+1),
λ=(M D B+∑_{j≤k} d_j)/k, allowing the last right endpoint to be
infinite. The maximizing allocation raises the first k denominators
to λ. To see this, divide any candidate product by that maximal
candidate. Each ratio is (d_j+u_j)/max(d_j,λ). The sum of the
ratios minus 1 per term is ≤0: on j>k use u_j/d_j≤u_j/λ,
and on the other terms use the definition of λ. AM–GM bounds
the ratio product by 1. Thus the following **integer** inequalities
are enough. In both rows the displayed k satisfies the endpoint test.

    (M D B+∑_{j≤k} d_j)^k q^1152 ≤ k^k (∏_{j≤k} d_j) p^1152

| B | k | p | q | sign |
|---|---|---|---|---|
| 25 | 128 | 3 | 2 | < |
| 1 | 112 | 9 | 8 | < |

These comparisons use only the nine multiplicities above. For
B=26, k=128, p/q=3/2 the sign is reversed. See the integer
receipts and the independent count test. The failure there concerns
this bound only.

Finally y_n=(3^n/2^A_n)(x+1/3)∏_{i=1}^{n−1}ρ(y_i). At strict
coefficient crossing, the first factor is below one. For B=25 this
gives y_n<(3x+1)/2. For B=1 it gives y_n<(9x+3)/8. Apply the
first predecessor restrictions to conclude both exclusions.

## Scope and next comparison

The bound sharpens DB-03's sorted-unit relaxation by imposing
merger constraints on the support. It is uniform in x above the
specified threshold. It does not compare the logarithms of 2 and 3
by a Diophantine lower bound. It uses only a given strict integer
coefficient sign and leaves unrestricted late crossings, remaining
ternary residues and never-crossing trajectories open.

A discriminating next comparison is to use a ternary depth ≥6 and
the entire MC-3 savings ratio as an additional floor for each
admissible class, then compare at the *same* spacing and height with
these extra rows removed. The modulus penalty in d_j can erase
a gain. A changed finite crossing constant alone is not universal
termination.
