# Why 37 and 73 appear together

At the $q=9$ level, the new angular factor is 37 and the new real factor is 73. A third integer, 109, belongs to the opposite angular sign. These form an arithmetic progression. The progression persists at every ternary level. The decimal digit reversal and the identity $73=2\cdot37-1$ each have a sharper and different scope.

## The three factors at every level

**Theorem B1 (paper proof).** Let $e\ge1$, $q=3^e$, $r=q/3$, $X=2^r$, $B=2^{(r+1)/2}$ and $\eta=(-1)^{e-1}$. Thus $B^2=2X$. Set

$$
 M=X^2+X+1,\qquad A_-=M-B(X+1),\qquad A_+=M+B(X+1).
$$

The real numerator at depth $q$ in [R1](../interferentia_reciprocal_descent/RANK.md) is $2^q-1$. Removing the real numerator at $r$ leaves $M$. Its selected angular denominator at depth $r$ is $D_r=X+1-\eta B$. The actual new angular block, including all prime powers, is

$$
 \frac{D_{3r}}{D_r}=M+\eta B(X+1).
$$

For the denominator with opposite sign at both levels the quotient is $M-\eta B(X+1)$. To prove both equalities multiply out, using $B^2=2X$:

$$
 (X+1-\eta B)\big(M+\eta B(X+1)\big)=X^3+1+\eta XB.
$$

The right side is the angular denominator at $3r$ because the selected sign changes and $2^{(3r+1)/2}=XB$. Multiplying the two fresh angular blocks gives

$$
 A_-A_+=M^2-2X(X+1)^2=X^4-X^2+1=\Phi_{12}(X).
$$

This refines the adjoining identity $(X+1-B)(X+1+B)=X^2+1$: dividing the same identity at $3r$ by the one at $r$ gives the complete new angular pair. The positive integers $A_-,M,A_+$ are pairwise coprime. Indeed all three are odd and are 1 modulo $X+1$, and their positive pairwise differences are $B(X+1)$ or $2B(X+1)$. Since $B$ is a power of two, no prime can occur in two of the three. At $r=1$ one minor block is 1. At $r\ge3$ both angular blocks exceed 1 since $B<X$ and $M=X(X+1)+1$.

Every prime dividing $M$ gives multiplicative order $q$ for 2. Here $M$ divides $2^{3r}-1$ and $\gcd(M,2^r-1)=1$, because any common prime divides 3 and $2^r-1\equiv1\pmod3$. Every prime dividing $A_-$ or $A_+$ gives order $4q$. To see this set $Y=4^r$. The new angular product is $Y^2-Y+1$, which is coprime to $Y+1$ since their gcd divides 3 and $Y\equiv1\pmod3$. Such a prime divides $2^{2q}+1$, so its order has the form $4\cdot3^j$ with $j\le e$. For $j<e$ it would divide $2^{2r}+1=Y+1$, a contradiction. These product and order statements prove why an earlier prime such as 13 stays in the cumulative denominator while a distinct prime appears in the new block.

| $q$ | $A_-$ | $M$ | $A_+$ | Selected angular block |
|---:|---:|---:|---:|---:|
| 3 | 1 | 7 | 13 | 13 |
| 9 | 37 | 73 | 109 | 37 |
| 27 | 246241 | 262657 | 279073 | 279073 |
| 81 | 18012199620427777 | 18014398643699713 | 18016597666971649 | 18012199620427777 |

At 9, $2^9-1=7\cdot73$ and $D_9=481=13\cdot37$. Both whole blocks are prime there. At 81, the whole real block is $2593\cdot71119\cdot97685839$, and the selected angular block is $3618757\cdot4977454861$.

## Which reversal survives

**Theorem B2 (paper proof).** The equation $M=2A_- -1$ holds precisely for $X=8$. Indeed it reduces to $X(X+1)=2B(X+1)$, so $X=2B$. Squaring and using $B^2=2X$ gives $X=8$. The ternary clock then has $q=9$. The consequent relation between 37 and 73 as *integers* is valid in every radix.

The whole $M$ and the whole selected angular block have reversed decimal digit strings at $q=9$ only. For $r\equiv1\pmod8$ the last digits of $X,B$ are 2 and 2, and $\eta=+1$. Thus $M$ ends in 7 and the selected block ends in 3. For $r\equiv3\pmod8$, these data are $(8,4,-1)$, giving last digits 3 and 7. Powers of three comprise just these two residue classes modulo 8. A reversal would therefore require equal digit length and leading digits 3 and 7. The larger number would exceed $7/4$ times the smaller. But for $r\ge9$ the relative deviation of either angular block from $M$ satisfies

$$
 \frac{B(X+1)}M < \frac{B}{X}=\sqrt{2/X}\le1/16.
$$

The ratio of larger to smaller is then at most $16/15$. The two smaller depths occur explicitly in the table. This proves uniqueness for **entire fresh blocks**. A factor of a composite block can have quite different first and last digits. No exclusion of reversed pairs of individual prime factors at arbitrarily high depth follows.

**Proposition B3 (paper proof).** In canonical integer-base notation with no leading zero, the digit strings of the two integers 37 and 73 reverse each other precisely in base 10. Digit reversal preserves digit sum, hence the numbers agree modulo $b-1$ in any possible radix $b\ge2$. Thus $b-1$ divides 36. The complete candidate radices are $2,3,4,5,7,10,13,19,37$. To display the low-radix cases explicitly:

| Base | 37 written in that base | 73 written in that base |
|---:|---:|---:|
| 2 | 100101 | 1001001 |
| 3 | 1101 | 2201 |
| 4 | 211 | 1021 |
| 5 | 122 | 243 |
| 6 | 101 | 201 |
| 7 | 52 | 133 |
| 8 | 45 | 111 |

For bases 13, 19, and 37 the pairs of most-significant-first digit tuples are respectively $(2,11),(5,8)$, then $(1,18),(3,16)$, then $(1,0),(1,36)$. Base 10 works directly. This argument covers all digit widths, including bases above 73 and representations with different lengths. The three-factor progression comes from the integer polynomial identities in B1, so it survives every radix change.

The [companion probe](blocks_probe.py) checks the factor, gcd, selected-sign, order and numeral claims against direct integer expressions. The finite checks are regression evidence for the proofs above.
