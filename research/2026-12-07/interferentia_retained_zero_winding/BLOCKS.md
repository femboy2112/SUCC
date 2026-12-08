# RZ-06–08 — Cofinal dyadic parameter rigidity, weight cost, and finite-observer aliases

This is the principal new source-specific extension of BP-02. It concerns an enlarged BBP grammar whose block width tends to infinity through powers of two. The selected original source is never changed. Any alternative W below is a model parameter row tested against the declared all-depth constraints, not an alternate execution of the same exact source.

## RZ-06. The dyadic block theorem

Take k=2^s with s>=0, b_k=16^k, m_k=8k. Allow ALL rational coefficient rows of degree <=m_k-2. The zero-seeded block program is
    U^W_0=0, U^W_n=b_k U^W_(n-1)+r_W(n),
    r_W(n)=sum_i w_i/[m_k(n-1)+i+1].
Every active denominator is regular on Z_2 (its constant offset is not zero mod m_k, a power of two), so the backward reference is uniformly continuous. Exactly as BP-01, U^W extends continuously from the natural clock to Z_2 iff its binary anchor F(W) vanishes. The proof uses the identity U_n=F_W(n)-b_k^n F_W(0) and n=2^j returning to zero in the binary topology.

Define the exact blocking polynomial
    S_k(t)=(16^k-t^(8k))/(16-t^8)=sum_(l=0)^(k-1)16^(k-1-l)t^(8l).
Then the entire binary zero-anchor kernel at this larger rank is
    ker F = { S_k(lambda P+mu Z): lambda,mu in Q }.      (RZ-8)
In particular it has dimension exactly two for EVERY finite dyadic k; the rational scalar constraints have rank 8k-3 on the 8k-1 dimensional input space.

Proof of the new necessity: factor
    16^k-t^(8k)=(16-t^8) prod_(j=0)^(s-1) (t^(8*2^j)+16^(2^j)).
Call the new factors H_j. Every H_j is irreducible over Q. Its roots are sqrt(2) zeta_(2^(j+4))^a for odd a modulo M=2^(j+4). In Q(zeta_M), the automorphism with odd index a maps sqrt(2) to (2/a)*sqrt(2). Thus it sends a chosen root sqrt(2) zeta_M to the root indexed by a when (2/a)=1 and by a+M/2 when (2/a)=-1. Because M/2 is a multiple of 8, this is a permutation of odd indices (the character is unchanged by the shift). The orbit has M/2=8*2^j elements, exactly deg H_j. In the full splitting field Q(zeta_(8k)) for s>=1 the same automorphisms extend via odd residue indices. This proves the claimed transitivity without a numerical factorization hypothesis.

For each j choose ANY rational prime p dividing H_j(1)=16^(2^j)+1. This number is odd and >1; it need not be prime, nor do we need a claim about Fermat primes. At any prime ideal above p of the full splitting field, the product of (1-alpha) over roots of H_j has positive valuation, so at least one of those integral roots reduces to 1. The entire polynomial t^(8k)-16^k is separable modulo p: its derivative at 1 is 8k, prime to p. Hence exactly one root of the FULL root bank can reduce to 1 at that ideal (otherwise its split reduction would have a multiple root at 1). At that ideal the corresponding gamma_alpha of RZ-04 has strictly positive valuation and all other gamma_beta have zero valuation, because gamma differs from 1-alpha by torsion. By conjugating this ideal one obtains such an isolated valuation port for every root of H_j.

For any exact multiplicative relation v from RZ-05, applying the valuation at that isolated port forces the single exponent v_alpha=0. Consequently every vector in their algebraic span has zero component at that root. By RZ-6, F(W)=0 implies d_alpha=alpha W(alpha)=0 at EVERY new root. Hence S_k divides W as a rational polynomial. The quotient W_0 has degree <=6. The rational integrand W/(16^k-t^(8k)) and its reciprocal integrand reduce exactly to W_0/(16-t^8) and its reciprocal. Both binary anchor (analytic primitive normalized at u=0) and real endpoint are unchanged. Apply BP-02 to W_0 to conclude W_0=lambda P+mu Z. Conversely every such quotient gives zero by the same exact cancellation. This proves (RZ-8).

Each new block factor has a concrete odd-prime separating PORT for the algebraic multiplicative relation ledger. This is not a statement that a raw finite BBP state modulo that prime directly detects every possible weight perturbation. The first ports can be taken as 17,257,65537,641 for j=0,1,2,3, respectively. The argument works beyond the last finite tested port because every positive integer H_j(1)>1 has a prime factor; irreducibility and the mod-p simplicity proof are uniform in j.

For W=S_k W_0, the actual source timing also agrees, not merely the endpoint:
    r_W(n)=sum_(i=1)^k 16^(k-i) r_(W_0)(k(n-1)+i),
    U^W_n=U^(W_0)_(kn).                               (RZ-9)
This follows by multiplying the two polynomials and matching the finite integrals/denominators. Thus at each dyadic depth the exact continuous zero-seeded histories are only blocked versions of the original pi and null paths. This is an all-finite-rank no-escape result for the SPECIFIED parameter class. The rank grows arbitrarily large, but no new exact parameter direction survives. It does not assert an actual transfinite elapsed computation or all possible non-dyadic BBP grammars.

## RZ-07. Retained-jet normalization at every dyadic rank and a sharp coefficient cost

Define the reciprocal primitive with m_k,b_k as in RZ-04: J'_W(u)=u^(m_k-2) W(1/u)/(b_k u^m_k-1). After the exact anchor, (RZ-8) identifies the whole reciprocal derivative with the base form. The normalized primitive at zero agrees as well, so (RZ-1) holds UNCHANGED. The two exact jets J'(1)=0 and J''(1)=1 now force W=S_k P, for every dyadic k. This is a cofinal consistency theorem about inverse parameter fitting: enlarged normalized scalar tables cannot create new exact degrees of freedom under these source constraints.

There is also a sharp coefficient height cost. Suppose W has integer coefficients and satisfies the exact binary anchor nontrivially. Since the copies of W_0 in S_k W_0 occupy disjoint blocks and the last multiplier is one, W_0 is integer. In its basis lambda,mu are then integers. If mu!=0, the coefficient of t in W_0 is -8mu, so ||W_0||_infinity>=8. If mu=0 and lambda!=0, its height is >=4. Consequently
    ||W||_infinity = 16^(k-1) ||W_0||_infinity
                   >=4*16^(k-1),                     (RZ-10)
with equality exactly for W=+-S_k P. A rational normalization with coefficient height <=H and common denominator D requires D H>=4*16^(k-1) after clearing denominators. This is the exact price of representing a nonzero anchored row in this integer blocked parameter frame. It is NOT a lower bound on general computation or memory: a compressed block description S_k P can encode its large coefficients very cheaply. The actual blocked program attains the bound, so no contradiction follows from the exponential coefficient size. In particular one must not sum this cost across ranks as independent information; all ranks are determined by the same base weights.

## RZ-08. Finite observation can preserve even the jets while failing the exact anchor

The distinction between exact and finite matching is essential to the user's trial-and-error observer. Here is an explicit general hostile control and precision lower bound.

Put m=8k (k dyadic), c=log_2(m)-1. On integer rows, 2^c F(W) belongs to Z_2: every retained backward denominator has binary valuation <=c. Consider the independent integer rows t^j(1-t)^2 for j=0,...,m-6, of which there are m-5. Their linear combinations have degree <=m-4 and vanish with their first t derivative at t=1, hence make BOTH J'(1) and J''(1) zero in the general reciprocal primitive. No nonzero row of degree <=m-4 can lie in the anchor kernel RZ-8: the least nonzero degree in that kernel is m-3 (the blocked P), and a nonzero Z coefficient instead gives degree m-2.

If L<m-5, map every subset sum of these m-5 rows to the single residue 2^c F mod 2^L. There are 2^(m-5) subsets and only 2^L residues. Two distinct subsets collide. Their difference V is a nonzero row of degree <=m-4, with coefficients in [-4,4] (the three-term second difference of coefficients in {-1,0,1}), and
    F(V)!=0, v2(F(V))>=L-c,
    J'_V(1)=J''_V(1)=0.                               (RZ-11)
Thus if K+c<m-5, there are uniformly small perturbations of the actual S_k P which match its anchor to K binary places and preserve its two EXACT derivative reports, but fail its all-depth anchor. No unrestricted statement that those perturbations retain the original four active lanes: these are admissible rivals of the larger parameter grammar, not the selected source. Their real endpoints are not algebraic multiples of pi by RZ-5; no normality classification of them is claimed. The proof supplies an elementary lower bound on the precision needed to eliminate all such bounded perturbations using the two jets plus a scalar anchor residue; it is not a lower bound on more refined algebraic relation/valuation instruments. The separately predeclared finite alias probe constructs actual collisions at k=2,4,8,16 and checks that additional binary precision rejects each.

This is a useful SUCC knowledge-volume distinction. A scalar anchor to finite accuracy and two actual derivatives can fit an incorrect model even as the exact rank of the full binary constraint grows. The full relation-lattice certificate in RZ-05 (or the isolated odd-place ports of the dyadic grammar) supplies a different separating instrument. No finite numerical equality is promoted to exact arithmetic truth.

## Boundary and next target

The exact normalizing constraints plus the two jets select the unique genuine blocked pi program, with no numerical digit distribution input. Every nonzero rational multiple lambda of its endpoint has the same normality verdict as pi; the null parameter mu is invisible to the completed real endpoint. This establishes a strong structural rigidity, not the statistical property. In particular the original selected zero-seeded path is already unique, and the exact cofinal parameter family is not a population of independently mixing tapes.

The old #723 nonnormality witness is a persistent real signed interaction on actual chronological shells. Nothing in these results shows that such a statistic must be realizable by a nonzero parameter correction V in the forbidden complement of RZ-8. If one simply assumes that a competing exactly anchored normalized source has a normal endpoint, that assumption is already equivalent to pi normality on the surviving nonzero rational ray. This is circular. A real normality proof needs a source-sensitive signed bound on the actual winding/weight-reinsertion dynamics, or a noncircular theorem transporting a hypothetical statistical defect into an excluded parameter direction. The new cofinal rigidity offers a precise target and strong hostile controls, not that missing implication.

Claim ledger: RZ-06–08 scoped paper proofs using RZ-04/05, BP-02, elementary cyclotomic Galois theory, local valuations, exact blocking and pigeonhole. No uniform-in-rank algorithmic runtime or full formal proof. Selected Weyl saving, HARMONICA, R0, pi normality and RH remain OPEN.

