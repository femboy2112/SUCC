# RO-05–07 — observer-relative escaping rivals and the binary rigidity boundary

This extends #716 PROTECTED_RIVALS PR-01/02: the original fixed protected prime set is replaced by an increasing set and increasing local precision. It is a deliberately enlarged rational source class, NOT two different executions of the same complete four-pole law. This realizes the author's moving counterexample shape and provides a rigorous negative control for a proposed ordinal proof.

## RO-05. A growing protected bank can still leave an exponentially fine escape grid

Use the original complementary P,Q tacks, or any fixed finite genuine chart bank of #712, with common nested odd envelope G_n. The previous exact envelope results give log G_n>=c n for large n with c>0, and G_n divides the odd lcm through 8n (a constant-factor address cutoff is equally sufficient). In particular v_p(G_n) log p=O(log n) uniformly. Define
    S_n={odd primes p<=sqrt(n)},
    L_n=1+floor(log_2 n), k_n=c_2+1+floor(log_2 n)
with any fixed integer c_2>=0. For each clock set the integer protection modulus
    M_n=prod_(p in S_n) p^(v_p(G_n)+L_n),
    s_n=2^k_n M_n/G_n.
The crude estimate #S_n<=sqrt(n), log p<=log n gives log(2^k_n M_n)=O(sqrt(n)(log n)^2)=o(n). Hence s_n<=exp(-c' n) for some c'>0 eventually. More generally the construction works for any growing bank and precision with log(2^k_n M_n)<=log G_n-c' n eventually. This is an explicit budget for how much of the observer's arithmetic precision can be retained. No assertion about a specific observer's unlimited toolkit.

Fix x=pi/16 and a sufficiently late prefix horizon N. For a target x'=x+delta construct common rational perturbations z_n through Newton coefficients beta_j, with z_0=0 and beta_j=0 for j<=N. Suppose all earlier coefficients have denominators dividing G_(n-1). Put
    P_n=sum_(j<n) binom(n,j) beta_j.
Then G_n P_n is an integer by nested divisibility. Choose an integer a_n satisfying simultaneously
    a_n=G_n P_n mod 2^k_n,
    a_n=0 mod M_n.
Since M_n odd, CRT yields one residue class modulo 2^k_n M_n. Choose its representative nearest to G_n b^n delta and set
    z_n=a_n/G_n, beta_n=z_n-P_n.
This gives:
    z_n=sum_(j<=n) binom(n,j) beta_j;
    |z_n-b^n delta|<=s_n/2;
    G_n z_n integral;
    v_2(beta_n)>=k_n;
    v_p(z_n)>=L_n for p in S_n.
All beta denominators divide G_n, so the construction continues. For computable targets the strict relaxed error <s_n is effectively obtained via rational interval approximation. Exact closest rounding of a noncomputably decidable tie is unnecessary. The finite calibration uses an interval around the target difference and checks the entire interval.

Define modified states U'_n=U_n+z_n, Q'_n=Q_n+z_n (and shift each fixed companion/hybrid state similarly), with modified common forcing dr(n)=z_n-b z_(n-1). Their literal zero initial state and prescribed original forcing prefix are retained. Exact pairwise differences, original envelope membership, all canonical tacks and the common quotient structure are unchanged at EVERY clock. The hybrids need not satisfy their original construction formulas in the enlarged class. We preserve positive P,Q time forcing for sufficiently large N and sufficiently small |delta|: after the first transition,
    |dr(n)| <= s_n+b s_(n-1)
is exponentially small, while the original positive forcing decays only polynomially (P order n^-2, Q order n^-1). At n=N+1 choose an open interval of delta around zero such that b^(N+1)|delta|+s_(N+1) is smaller than half both original forcing values. Then both forcings stay positive. The normalized modified endpoint is x+delta by the rounding estimate. This is a mathematical all-clock construction, not an executed infinite sequence.

The 2-adic natural-successor structure survives exactly. By Vandermonde, for n>m>=0,
    v_2(binom(n,j)-binom(m,j))>=v_2(n-m)-floor(log_2 j)
for j>=1, since binom(n-m,i)=(n-m)/i binom(n-m-1,i-1) and i<=j. Multiply by beta_j and sum to obtain
    v_2(z_n-z_m)>=v_2(n-m)+c_2+1.
By inherited #646 BC-4 the genuine original U states have v_2(U_n-U_m)=v_2(n-m), so U' retains this equality, the literal zero seed, and fixed binary congruence v_2(z_n)>=c_2+1. All fixed odd-prime observations have a stronger asymptotic property: for each odd p, eventually p in S_n, and L_n->infinity. Thus
    U'_n-U_n ->0 in Q_p for EVERY fixed odd p.
The entire p-primary fractional part, not merely a finite digit readout, agrees from that point onward. For any fixed finite odd-prime bank and fixed d, all its state and return principal parts eventually agree and any prescribed integral precision is eventually exceeded. There is no uniform all-place estimate; precisely those unprotected primes can carry the real discrepancy.

## RO-06. Opposite truths with a fully escaping real phase

The endpoint aperture in RO-05 is a nonempty open interval about x, and includes a base-b cylinder of arbitrarily large prescribed prefix length after shrinking the aperture. Choose a computable normal target x_N by appending the ordinary base16 concatenation of positive integers (classical Champernowne theorem), and a computable sparse irrational target x_S by appending digit 1 at square positions and zero elsewhere. The latter has zero density of nonzero digits and is not eventually periodic. Use the construction for each target; both match all prescribed original finite clocks, all genuine chart differences, all tacks, the original rational envelope, positive forces, exact binary isometry and eventually every fixed odd-prime integral precision and full principal part.

Let Z_n=z_n^N-z_n^S. On every fixed odd place Z_n->0 locally and its primary fractional part is eventually zero. Its rational real phase, however, is asymptotically Haar in natural chronological samples, including the residue-zero stride-four shells:
    frac Z_n = frac(b^n(x_N-x_S)+o(1)).
The sparse target's real radix phase tends to zero in empirical probability: for a fixed digit window w the fraction of starts encountering any nonzero digit tends to zero (O(w sqrt(B)/B) in a shell for this suffix). The normal target's phase is Haar on every such shell by normality in the radix power. Thus the signed Weyl mean of their difference tends to zero for each fixed h!=0: replacing the sparse phasor by 1 costs o(1), by the density statement and boundedness. The same holds for any fixed nonzero integer multiple of the return difference using the same argument. In particular the discrepancy does not converge to zero in the real circle, despite eventual exact disappearance from EVERY fixed finite bank of odd primary observations. Its primary decomposition is entirely in moving, unprotected odd places (integer parts do not affect the phase).

This is a concrete arithmetic form of escape relative to the retained observer, with one fixed pair of infinite rivals for each chosen finite prefix and fixed binary precision, not a new independent rival at every n. Local convergence in each fixed odd coordinate is not convergence of the full primary sum. It is not an assertion of convergence in the restricted-product adelic topology.

For #723's arbitrary fixed-rank source-address experiment, decompose the altered forcing as the unchanged original terms plus the added dr. The literal original atom summands remain present in that declared decomposition, so the same joint mixing theorem applies to them. For the sparse completed target, its actual modified fixed-lag return phase converges to zero in empirical probability (original tail and exponentially small normalized state correction paid). For any fixed h and bank, the residual phasor satisfies
    e(h Y'_m) = e(h V'_n) prod_i e(-h X_i).
Hence it approaches the shared compensating product in empirical L2, up to the vanishing bin-edge budget when conditionalized on the rank-specific leading-bin labels. The uniform-product law differs by o(1) TV, so the full-order projection norm tends to 1 for h!=0 at every fixed rank. Proof: Jensen for conditional expectation, bounded squared difference and paid TV, and contraction of the full-order orthogonal projection. The product has norm 1 and is exactly full-order for q>|h|. Thus the shared-lock counterexample from LD-06 has a rational source-perturbation realization matching the growing protected odd-place bank. It is not merely an abstract independent-grid counterexample. It does NOT obey the exact original source or original mixed angular/radial law; the forcing addition carries the new endpoint.

## RO-07. The escape cannot include the full binary direction under preserved regularity

Let z_n be any common perturbation satisfying the above uniform binary continuity (or merely v_2(z_n-z_m)>=v_2(n-m)-C for a fixed C). It extends continuously to Z_2 by density and completeness. If z_n->0 in Q_2 as n->infinity, then for every fixed m choose n=m+2^k and let k->infinity. Continuity gives z_n->z_m, so z_m=0. More strongly if z_m!=0 and v_2(z_m)=v, choose a fixed k with k-C>v. Every n congruent to m modulo 2^k has v_2(z_n)=v by ultrametric dominance. The defect is detected at a FIXED finite precision on a POSITIVE-density set of clocks. This rules out even convergence in empirical probability to zero 2-adically on natural shells, under the assumed regularity, unless z is identically zero.

Likewise, if dr(n)=z_n-16 z_(n-1) tends to zero in Q_2, contraction by 16 gives z_n->0 in Q_2. Proof: for any desired precision, eventually the injections are divisible to that precision, and after sufficiently many subsequent steps the earlier initial contribution is too. Under the continuity condition this forces z identically zero. Therefore any nontrivial opposite-truth rival above must retain a recurrent binary difference at some finite precision; its exponentially small real forcing difference and convergence at all odd places do not eliminate this port. Because c_2 can be chosen arbitrarily large at the outset, any given finite binary precision can still be matched by a suitable pair of rivals, but not the entire cofinal binary observer by one nontrivial regular perturbation. A full exact rational local evaluation would of course identify that rational state even at one place.

This is a precise asymmetry between the odd-place escape and the contracting direction of the rotated observer. It is a rigidity theorem for source perturbations under a declared uniform continuity contract, not an upper bound on the selected Weyl coefficient. The original source is already unique when its full forcing and seed are imposed; uniqueness is not statistical mixing. The user’s proposed proof needs a further argument that an actual nonnormality witness would induce an escaping correction constrained by this binary rigidity, not merely any formal difference of model representations. That implication remains OPEN.
