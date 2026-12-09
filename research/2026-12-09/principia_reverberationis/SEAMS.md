# RE-03/04. Cross-carrier returns retain ordered path information

Use the literal moment measure nu and M of PLANES.md. Fix B>=2, clock C^B with coordinates i=0,...,B-1, and spectral space H=L2(mu_(B+1)). Define the seam transport
    (L v)(y)=B^-1/2 sum_i v_i y^i.
Cauchy-Schwarz gives ||L||<=1 since y^i<=1. Its adjoint returns the signal to the clock carrier. Choose the hidden propagation to be M^d, d>=0 integer. The resulting amplitude return on the clock is
    K_d=L^* M^d L,
    (K_d)_ij=g(B+1+i+j+d)/(B g(B+1)).
These operators are positive self-adjoint contractions. They are determined by the original four-pole source, NOT arbitrary fits to the echo mean. The identification of the spectral carrier and this coupling is a declared mathematical model, not a spacetime field equation or a derived scattering experiment. A positive contraction is not itself a unitary evolution: it can be implemented as a branch of an isometry/unitary dilation with additional retained complement. The unused output is not destroyed. In particular a contraction or its trace is not automatically a physical energy.

## RE-03. An intermediate seam records the path (paper proof)

One uninterrupted spectral dwell of duration a+b gives K_(a+b). Returning after a, then entering again for b, gives
    K_b K_a=L^* M^b (LL^*) M^a L,
    K_(a+b)-K_b K_a=L^* M^b (I-LL^*) M^a L.
When a=b=d,
    K_(2d)-K_d^2 = (M^d L)^*(I-LL^*) (M^d L)
                 >= (1-Tr K_0) K_(2d) > 0.
Here Tr K_0=(1/B)sum_i g(B+1+2i)/g(B+1)<1 for B>=2 by strict decrease of g. L is injective (nonzero polynomial on full support), and M^d is injective. Thus the lower bound is strictly positive definite. This is a real difference between the two paths using the same source and elapsed hidden dwell, not a difference in supplied source data. For unequal a,b the defect need not be self-adjoint. A sequence of repeated returns inserts LL^* at each intermediate seam; the longer hidden dwell has none. One cannot replace successive excursions by one total elapsed time without a seam-composition theorem.

## RE-04. Exact oriented order signature of the BBP kernel (paper proof)

For integers 0<=a<b and any B>=2,
    [K_a,K_b]_ij > 0 if i<j,
    [K_a,K_b]_ij = 0 if i=j,
    [K_a,K_b]_ij < 0 if i>j.
Proof: write r=b-a>0. The function g(n+r)/g(n) strictly increases with n on positive integers. Cross multiplication is justified since g>0, and
    g(n+r+1)g(n)-g(n+r)g(n+1)
       = (1/2) int int (xy)^(n-1) (x^r-y^r)(x-y) nu(dx)nu(dy)>0.
For i<j, every summand of (K_a K_b-K_b K_a)_ij is positive after factoring g(B+1+i+l+a)g(B+1+j+l+a) and taking the difference of those ratios at j and i. The common denominator is (B g(B+1))^2. Antisymmetry follows by transpose. This is noncommutativity of two specific, source-derived positive transfer operators, not a statistical correlation or assumed quantum nonlocality. Resolving the signed difference requires the declared path order and a coherent readout; expectation in a real vector of a real skew-symmetric matrix is zero, so absolute unphased amplitudes need not discriminate it.

There is also a nonzero limiting oriented kernel after the proper native scaling. Identify clock vectors with piecewise constant functions in L2([0,1]) by |i> -> sqrt(B) 1_[i/B,(i+1)/B); extend operators by zero on the orthogonal complement. The integral kernel of this extension is B times the matrix entry on each cell pair. From the Gamma comparison in MODES.md, uniformly in i,j,
    B (K_0)_ij -> (1+s+t)^-2,
    B [B(K_0-K_1)]_ij -> 2(1+s+t)^-3,
where s,t are the cell coordinates (uniform O(1/B) error, including cell variation). Indeed these entries are the moments of exp(-(i+j)v/B) and B(1-y) against mu_(B+1). Thus the extended operators converge in Hilbert-Schmidt and operator norm to T_0 and T_1 with the displayed kernels. It follows that B[K_0,K_1]=-[K_0,B(K_0-K_1)] converges in Hilbert-Schmidt norm to -[T_0,T_1]. For s<t its limit kernel is
    2(t-s) int_0^1 [(1+s+u)^3 (1+t+u)^3]^-1 du > 0.
Consequently ||[K_0,K_1]||_HS=Theta(B^-1) and also ||[K_0,K_1]||_op=Theta(B^-1). Both lower bounds follow from nonzero limit (e.g. test disjoint intervals 0<=s<=1/4,3/4<=t<=1). This is a genuine scale of the first path-order defect, not an extrapolation of finite numerical results.

If the second hidden dwell is macroscopic d_B=floor(theta B), theta>0 fixed, K_(d_B) converges to T_theta with kernel (1+s+t+theta)^-2, by the same transport (bounded exponent, error O_theta(1/B)). The commutator [T_0,T_theta] again has strictly positive kernel at s<t by the increasing ratio (x/(x+theta))^2, x=1+s+u. Thus [K_0,K_(d_B)] has a nonzero norm limit with no B amplification. The fixed and macroscopic dwell scales are different instruments.

The path-order signature and its continuum limit hold for all same-forcing seeds. They reveal the seam, not the selected phase. Negative controls: for a one-dimensional scalar carrier or a commuting family the order signature vanishes; discarding the intermediate LL^* makes the path defect identically zero. Actual strict rational commutator and LDL tests are in seam_probe.js. Do not promote these geometric results to source-selected cancellation.
