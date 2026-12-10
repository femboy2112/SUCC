# EX-04–07. Causal path holonomy, precision horizons, and old-charge aperture

Use b=16, R_n=15 U_n with R_0=0 and the literal recurrence R_n=b R_(n-1)+g(n), where

    g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2).

Source, native time ordering, and the selected seed are never changed. The inherited complete binary/odd ladder is HO-05/06. Here fixed odd lattices are explicitly distinct from that changing-precision isometry.

## EX-04. Exact twisted closed-path trace and precision threshold (paper proof)

At any fixed odd modulus D with the source increments represented in Z/D, a finite ordered affine history acts as the permutation T(x)=a x+C with a=b^L mod D, C the actual retarded sum of the represented increments. For a p-primary lattice of depth A, the local representation of a rational g is [p^A g]_(p^A) if p^A g is p-integral, and the same for R. This avoids an invalid reduction of a non-p-integral rational. Let U|x>=|T(x)>, M_h|x>=e(hx/D)|x>, e(t)=exp(2pi i t). Set d=gcd(a-1,D). Then

    Tr U = d if d divides C, else 0;
    Tr(M_h U) = d e(hx0/D) if d divides C and h, else 0,

where x0 is any fixed point when one exists. Proof: the closed path indicator imposes (a-1)x=-C mod D. If solvable, all d solutions form the coset x0+(D/d)Z/D. Sum the character over that coset. This is a genuine exact finite closed causal path sum and character selection rule, not a stochastic path average. Changing the common initial/final frame conjugates the closed propagator (and the insertion must be transported too).

At a fixed local p-adic integral affine map a,C, reduce to p^ell. The existence criterion is

    v_p(C) >= min(v_p(a-1),ell).

If v_p(C)<v_p(a-1), the first precision at which the closed histories disappear is ell=v_p(C)+1. In the solvable case the reference uniform fixed-point ensemble has entropy min(v_p(a-1),ell) log p. A distinct reference reduction from depth A to ell loses (A-ell)log p conditional entropy for a uniform input; a selected deterministic state has no such ensemble entropy. These are well-defined arithmetic resolution thresholds, not causal light cones or physical horizon thermodynamics.

## EX-05. A literal prime-birth holonomy theorem (paper proof)

For primes p congruent to 1 mod 8 with p>60, or 5 mod 8 with p>240, define n0=(p+7)/8 or (p+3)/8 respectively. Work locally at p, depth one. The first address divisible by p occurs at n0. The injection p g(n0) mod p equals 60 or -15, respectively. All earlier g and all subsequent g through n1-1 are p-integral, where n1=(p+1)/2: among p,2p,3p,4p only p and 4p have address residues 1,4,5,6 modulo 8 in either congruence class. No multiple of p^2 occurs in this range.

Put L=ord_p(16). Since p=1 mod 4, 16 is a fourth power and L<=(p-1)/4, so n0+L<n1. The length-L loop starting with the injection step has multiplicative part 1 and translation

    C=b^(L-1) (p g(n0) mod p) !=0 mod p.

It is a single p-cycle. Consequently its spectrum consists of every p-th root of unity once, and its trace and the trace of its powers 1,...,p-1 vanish exactly. A length-L loop starting one step later has no injection, C=0, and is the identity with trace p. This is a source-sensitive contrast at a literal prime threshold. The result is independent of the initial charge, thus cannot resolve the zero seed alone. An open selected history in the birth loop has a unit-modulus endpoint matrix element, despite the exact zero closed trace. This explicitly refutes replacing the selected amplitude by a vanishing trace.

## EX-06. Forward old-charge conditional aperture (paper proof)

This is a separate new bound on the native chronological orbit, not the terminal backward bank HO-09. Use the exact actual 3/5 denominator-depth results TC-01/RV-04 inherited by the parent. In particular for all sufficiently large n, writing A=floor(log_p(8n)), the actual reduced p-depth a_p(n) is A-1 for p=5 and for p=3 when A even or 8n>=2*3^A. In the remaining p=3 case it is A-3 if floor(8n/3^(A-1))=5, and A-2 otherwise. These imply p^a_p(n)=Theta(B) uniformly on B<=n<2B and only O(1) depth changes there (absolute constants for fixed p). Let c_p(n) be the literal unit numerator of the p-primary component [p^a_p(n) R_n]_(p^a_p(n)).

Choose fixed 0<alpha<1/3, and q_p=p^k_p the largest p-power <=B^alpha for p=3,5. Observe

    Y_p(n)=[c_p(n)]_(q_p)/q_p.

These are LOW numerator digits in the actual p-primary charge, hence equivalently high harmonics of its real fractional phase. Not the original fixed harmonic.

Partition [B,2B) into consecutive intervals: cut at a depth change or whenever the increment would enter the retained precision, i.e. v_p(g(n))<k_p-a_p(n) for either port. On a non-cut transition the literal recurrence reduces to

    c_p(n)=b c_p(n-1) mod q_p.

The number S of intervals satisfies S=O(q_3+q_5+1). Indeed any increment with v_p(g)<k-a has v_p(g)<=k-a-1; its at least one lane must have an address divisible by p^(a-k+2), since all four lane coefficients have v_p>=1. The depth lower bound p^a>=cB and each address is affine in n with coefficient 8 invertible mod p^s. Counting its multiples gives O(q_p+1) cut clocks, plus the O(1) depth changes. This proof counts sufficient cuts; no digit-dependent fitting or random source.

Now choose a positive integer label stride J and condition on the deterministic labels Lambda=(interval identity,n mod J) under uniform sampling of the B native clocks. On each cell, the 3/5 pair advances by b^J. For p=3,5, LTE and b-1=15 give the unit orbit modulo q_p a period

    T_p(J)=(q_p/p)/gcd(q_p/p,J),    T=T_3(J)T_5(J).

Indeed <b^J> is exactly the subgroup of units congruent to 1 modulo p^min(k_p,1+v_p(J)). Hence the coordinate orbit is a uniformly spaced coset with T_p points. CRT of the coprime clock periods gives the complete joint cycle as the Cartesian product of the two cosets. Any fixed nonzero harmonic pair (h3,h5) for which T_p does not divide h_p for at least one port has exact zero mean on each full cycle, regardless of the true initial charge or its orientation.

For any cell-constant complex predictor f(Lambda) with |f|<=1,

    |(1/B) sum_n f(Lambda(n)) e(h3 Y_3(n)+h5 Y_5(n))|
       <= (1/B) sum_cells (m_cell mod T) <= min(1,S J T/B).

For the joint M-by-M left-closed bin reading, the mean conditional TV to the uniform product bins is at most

    min(1, (1/B) sum_cells (m_cell mod T) + M/T_3 + M/T_5).

Proof: split each cell into complete cycles and the remaining fewer than T clocks; the full cycles are the uniformly spaced product grid, for which each bin marginal differs from uniform by at most one point divided by the period. TV of the product is bounded by the sum of marginal TVs. No continuous-to-discrete approximation is hidden. For gcd(J,15)=1, J<=B^theta, theta+3alpha<1, fixed harmonic pairs not both zero, this gives O(J B^(3alpha-1)) uniformly in bounded cell predictors. M=o(B^alpha) yields the growing conditional bin aperture. The J=5 finite control demonstrates that retaining a large p-valuation in the label can destroy the aperture; the precise T_p formula, not a uniform-in-J claim, governs it.

For one port the same argument gives S=O(q), T<=q and error O(J q^2/B), allowing alpha<1/2 for bounded J. For any fixed number of primes with verified analogous depth and multiplicative-order laws a similar counting argument is possible; no such depth theorem is assumed here beyond 3 and 5.

## EX-07. Exact retarded source transport of a native old-charge lag (paper proof)

Define z_p(x) in Q/Z as the unique p-primary component of a rational x. On a native clock n with a=a_p(n)>=k_p+1, choose d_p=p^(a-k_p-1), so LTE gives v_p(b^d_p-1)=a-k_p. The actual recurrence unrolled and projected to p yields

    z_p(R_(n+d_p))-z_p(R_n)
       -sum_(j=1)^d_p b^(d_p-j) z_p(g(n+j))
      =(b^d_p-1) z_p(R_n)
      = u_p c_p(n)/q_p mod 1,

where u_p=(b^d_p-1)/p^(a-k_p) is a unit modulo q_p. On each EX-06 interval u_p is constant. Therefore exactly the same character and bin estimates apply to these corrected lag phases (multiplication by a unit permutes each complete spaced coset). The lag is of order B^(1-alpha), hence sublinear, with generally different d_3,d_5. This is a paid source-retarded observable of actual old charges, not one freely rotated terminal register. It is NOT the uncorrected common fixed-h real lag: the retarded source term has not been shown negligible in that observable, and the other places and binary winding are still unbounded.

## Interaction dictionary and precise missing proof

At fixed odd conductor D, CRT factorizes the affine permutation into prime-primary local permutations. With literal selected basis input each factor stays a basis vector. Even the new birth-loop trace is insensitive to initial seed. A genuine arithmetic interaction must enter through the *readout*, or an additional derived source-selected coupling, not by pretending that these local permutations are non-Abelian Yang–Mills dynamics.

HO-08 gives the exact grouped scalar readout Z={P+F} with one binary carry at each digit depth. The carry/winding is a nonproduct observable of local fields. It is a reasonable operational analogue of the user's hidden-sector-to-visible-sector transduction idea. The full ordered path sum including binary precision already exists in HO-05. The new closed trace and native corrected lag are additional controlled insertions, not alternative seed averages.

HO-BIRTHFREE requires extensive conditional information between the actual extracted primary words and complementary winding on a witnessing biased shell even with no recent births. EX-06/07 give an unconditional native forward mixing law for controlled low numerator precision, but do not bound that full joint conditional information: high numerator digits and the zero-seed binary winding remain. In particular a same-forcing shifted seed may share all the source curvature and closed loop spectra. Old-charge low digits affect high harmonics; equidistribution of these cannot silently be upgraded to fixed real harmonics.

Next discriminating probe: on the birth-free clock event, transport the **actual** terminal primary bank to native clock by the exact retarded affine corrections, retain the high numerator quotient and full complementary winding, and measure the selected signed covariance after conditioning only on the paid labels and on a provably low-entropy source transcript. Record absolute signed phase and ablations, compare zero seed and an actual same-envelope lock with the same forcing; do not spend the needed sign by averaging over the distinguished numerator. A successful theorem must bound the remaining conditional signed coupling on all dyadic shells (or show o(L) conditional information at an admissible growing depth as in HO-RATE), not merely establish source-local equidistribution, entropy capacity, or closed trace cancellation. No arithmetic particle or GR-to-QCD identification claimed.
