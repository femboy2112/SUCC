# DS-06/07 — finite boundary reconstruction from signed echo planes

Use #801 RE-07's notation: fixed integer k>=1, a=k+2, s_i=i/B, x_i=s_i/(1+s_i) in [0,1/2), arbitrary complex amplitudes |z_i|<=1, actual specialization z_i=e(hR_(B+1+i)), W=B^-1 sum_i z_i. Define signed plane coefficients
    c_l = B^-1 sum_i z_i (1+s_i)^(-a) (s_i/(1+s_i))^l
        = B^-1 sum_i z_i (1-x_i)^a x_i^l.
N_l=(l+a-1)!/l!, b_l=binom(l+a-1,a-1)=N_l/(a-1)!. The previous RE-MODES is the explicit Gamma transport
    |E_(B,k) - sum_(l>=0) N_l |c_l|^2| <= C_k/B,
with E the original source-derived return, C_k=(1+k/2)(k+2)!+2(k+1)!.
All signs and the chronological weights are retained. This is a new reconstruction use of the same classical Laguerre basis, not a new source kernel.

## DS-06. Exact boundary decoder and improved quantitative Weyl bound (proved paper)

The negative-binomial generating function sum b_l x^l=(1-x)^(-a) proves the absolutely convergent identity
    W = sum_(l>=0) b_l c_l.                                     (DS-DECODE)
For integer r>=1 define the explicit rational tail
    tau_(a,r)=2^(-(a+r-1)) sum_(j=0)^(a-1) binom(a+r-1,j).
At each x in [0,1/2], the residual 1-(1-x)^a sum_(l<r)b_l x^l is the probability that at least r failures occur before the a-th success in independent Bernoulli trials of failure probability x. Equivalently among the first a+r-1 trials there are at most a-1 successes. This is a classical binomial identity; monotonicity follows by coupling trials with uniform thresholds. Its maximum on that interval is the displayed rational tau, and the finite grid can use the smaller endpoint x=(B-1)/(2B-1). These Bernoulli trials are only a numerical proof of the polynomial identity, not a probabilistic model of pi. Multiplying by z_i and summing gives the sharp uniform tail bound from the declared interval:
    |W - sum_(l<r) b_l c_l| <= tau_(a,r).                        (DS-TAIL)
The actual finite grid has the sharper mean of its node remainders; equality there is attained at constant unit phases.

By Cauchy-Schwarz and the hockey-stick binomial identity,
    D_(a,r)=sum_(l<r)b_l^2/N_l = binom(r+a-1,a)/(a-1)!,
    |W| <= sqrt(D_(a,r)) sqrt(E_(B,k)+C_k/B) + tau_(a,r).        (DS-WEYL)
For X=E_(B,k)+C_k/B in (0,1/2), choose r=ceil(log_2(1/X)) (at least one). Since D=O_a(r^a) and tau=O_a(r^(a-1)2^-r),
    |W| <<_k sqrt(X) [1+log(1/X)]^((k+2)/2).
For other X use the trivial unit bound. This improves the exponent of RE-ENERGY's pointwise eta^(k+4) lower bound in the vanishing-energy regime (with the explicit additive Gamma transport cost). The number of signed planes needed for a target tolerance is logarithmic in its inverse up to polynomial factors, uniformly in B. This is not the cost of preparing/measuring each plane. A phase-blind measurement of |c_l| alone cannot use signed DS-DECODE, though DS-WEYL uses only their energy; report provenance and common phase convention matter.

For noisy signed reports hat c_l with errors <=epsilon_l, a valid disk for W has center sum_(l<r)b_l hat c_l and radius tau+sum_(l<r)b_l epsilon_l. Weighted l2 error can instead be multiplied by sqrt(D). The intersection of all previously certified disks yields a nested safe enclosure, provided the source passport and tolerances are fixed; a later disk alone need not be nested.

For a component C of the phase graph (GRAPH.md), use c_(C,l)=B^-1 sum_(i in C) z_i(1-x_i)^a x_i^l in one common local gauge. The same proof bounds its local sum a_C with disk radius
    delta_C=p_C tau_(a,r)+sum_(l<r)b_l epsilon_(C,l).
Thus let l_C=max(0,|sum b_l hat c_(C,l)|-delta_C), u_C=min(p_C,|sum b_l hat c_(C,l)|+delta_C). If feasible, this encloses the local radius. The global phase-only target has certified enclosure
    max(0,max_C(l_C - sum_(D!=C)u_D)) <= |W| <= min(1,sum_C u_C).
Exact local radii recover DS-POLYGON. With only noisy reports the interval is safe but need not be sharp because their feasible errors can be correlated. This combines within-plane reconstruction with across-plane gluing; it can certify small return without requiring a connected graph if every feasible local contribution is sufficiently small. For exact qubit reference access use the appropriate different instrument of DS-04 instead.

## DS-07. Finite echo bank cannot certify every exact target (proved paper)

For 1<=r<B, the first r exact signed coefficients do not determine W uniformly on the broader bounded-amplitude polydisk |z_i|<=1. Choose any r+1 distinct x_i and put q_i=1/prod_(j!=i)(x_i-x_j) on those nodes. By polynomial interpolation sum q_i x_i^l=0 for l<r (compare leading coefficients in Lagrange interpolation). Set z_i=q_i/(1-x_i)^a on these nodes and zero elsewhere, then multiply by a positive scalar to enforce |z_i|<=1. The first r c_l are exactly zero. But sum q_i (1-x_i)^(-a) is the r-th divided difference of a smooth real function with strictly positive r-th derivative, hence positive (the mean-value theorem for divided differences follows by repeated Rolle applied to its degree-r interpolant). Thus W!=0, unlike the zero vector. This is an explicit nonidentifiability witness for finite exact observations in the bounded-amplitude class, despite the exponentially small universal tail as r grows. It is NOT a pair of arbitrary authentic unit-phase BBP histories or an assertion of opposite normality. If all B coefficients are available they determine the full vector by Vandermonde invertibility as in RE-07, but this inversion may be ill-conditioned. The target decoder needs much less than recovering all amplitudes to a fixed tolerance.

This is the precise distinction between exact linear independence, operational precision and target sufficiency. A finite echo rank/innovation alone is not the truth verdict. The strong tail bound depends on the authenticated domain x_i<=1/2, amplitude norm and common phase transport; enlarge them and rederive the error.
