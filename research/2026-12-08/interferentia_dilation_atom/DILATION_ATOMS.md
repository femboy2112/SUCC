# DA-01–04 — Missing unit, normalized return defects and genuine Euler factors

Direct child of #753 at d28a00b1a6e4145392daa0303a945c6215d94453. The author asks why the same (1−dilation) forms recur in the two-place BBP corrections and Euler products, and whether analytic-place primality can be made precise by removing finite-prime clock artifacts. Reuse #136 UPS (additive/prime traversals and weighted occupation vector), #172 OM (oriented Mobius counting and Tate local trace), #289 vacuum resolvent, #705 successor resolvent, #713 nine-clock, and #688 genuine chi_4 prime endpoint. These are classical structures and new-to-this-branch connections; no scholarly priority or RH claim.

## DA-01. A boundary is the inverse of accumulation, with its domain paid

For a formal variable A or an operator with appropriate domain,
    (I-A) sum_(j=0)^(N-1) A^j = I-A^N.
If ||A||<1 on a Banach space, the Neumann series converges in operator norm to (I-A)^-1. On a declared eigenvector A v=lambda v this reads (1-lambda)^-1, whenever the inverse is defined; outside the convergent geometric domain the scalar rational continuation is not an ordinary sum.

For integer b=16 and clock shift E, the forward normalized block difference is
    D_s(E)=(E^s-I)/(b^s-1).
It preserves the homogeneous b^n eigenmode and annihilates the constant eigenmode. On the source moment channel u=t^8 in [0,1], the positive remainder contains (1-u^s)/(1-b^-s). This is the same boundary polynomial on two declared dilation eigenvalues, not a literal Euler product over independent primes. On the prime-occupation space of UPS, V_p raises the exponent of genuine prime p. The resolvent (I-p^-z V_p)^-1 enumerates that prime's nonnegative occupancies when Re z>0. The product applied to the unit vector is the unique-factorization expansion, with Hilbert convergence for Re z>1/2 as in UPS; ordinary scalar Euler product for zeta requires Re z>1. The extra uniqueness and convergence hypotheses cannot be inferred merely from a denominator shape. A composite 6 used as another independent generator overcounts 2*3.

One operator-level meaning of the missing unit: the isometry V_p on ell2(N) has projection I−V_p V_p* onto the p-free positive integers. The mutually orthogonal projections V_p^j (I−V_pV_p*) (V_p*)^j, j>=0, sum strongly to I. They divide the entire discrete arithmetic support by its exact p-adic occupancy. All-prime p-free projections commute, and their finite products tend strongly to the projection onto the single basis vector e_1; unique factorization proves this on each basis vector, boundedness extends it. This is a precise universal unit projector on the discrete carrier, not a projector onto the Archimedean completion.

## DA-02. Exact support counts and inverse degree

For q=b^s=2^(4s), q−1 has three typed realizations:
- |F_q^times|=q−1. In Z/qZ the unit count is instead q/2. The two rings must not be conflated.
- For T_b(x)=b x mod1 on the circle, Fix(T_b^s)=ker(T_(b^s−1)) consists of j/(b^s−1), j=0,...,b^s−2. These are precisely the bounded-period aliases of HG-09. Its size is q−1.
- The integer degree of the return-defect map T_b^s−I is q−1; the normalized Haar measure on its finite kernel has weight 1/(q−1) per branch. The original T_b^s has q inverse branches. CP's backward normalization q/(q−1) is the ratio of these degrees, also reciprocal to nonzero residue density in F_q.

The author's support-minus-unit intuition also has the exact q-integer form
    (q^k−1)/(q−1)=1+q+...+q^(k−1)=|P^(k−1)(F_q)|.
All nonzero vectors in F_q^k split into free nonzero scalar orbits of size q−1. This is a count of the stated support modulo its specified equivalence; not a count of all possible computational paths to a given integer. In the circle interpretation the uniform kernel measure has Fourier coefficient 1 if q−1 divides h, 0 otherwise by finite character orthogonality. Hence branch averaging is an exact frequency projection, not evidence that an authentic chronological state is typical among aliases.

For a real line versus a circle one can express the same denominator as a pullback of the delta distribution. For integer q>1 and a compactly supported continuous test f on R,
    int_R f(x) delta((1−q)x) dx = f(0)/(q−1).
For continuous periodic f on T,
    int_T f(x) delta_T((1−q)x) dx
       = (1/(q−1)) sum_(j=0)^(q−2) f(j/(q−1)).
These are the corresponding measure pullbacks, proved by linear substitution and branch decomposition; not ordinary Hilbert-space operator traces. A signed orientation convention replaces the positive Jacobian weight by −1/(q−1). The line has one fixed point of the dilation, the quotient has q−1 fixed points. The signed Lefschetz number on the circle is 1−q (trace on degree-zero homology minus trace on degree-one homology), and each isolated fixed point has index −1. In particular the local scalar factor L_p(−1)=1/(1−p) is the inverse of the Lefschetz number of T_p. This is a literal common algebraic evaluation, not a proof that Tate's entire local integral is the circle map's trace.

## DA-03. The actual clock atoms are cyclotomic, not new primes

Let Phi_d be the d-th cyclotomic polynomial. In the polynomial ring the exact identity is
    D_s(E)=prod_(d|s) Phi_d(E)/Phi_d(b).
On the positive moment channel,
    (1-u^s)/(1-b^-s)=prod_(d|s) Phi_d(u)/Phi_d(b^-1).
The minus signs at d=1 cancel in the ratio. At arbitrary mixed steps s_i the exponent of factor d is exactly the number of steps divisible by d. This identifies the irreducible rational-polynomial components of the normalized source filter. These clock factors evaluated at b need not be prime integers, and their values need not be pairwise coprime. Mobius inversion gives the formal reciprocal product over d|s with powers mu(s/d), evaluated after cancellation; no inverse of an operator on its zero eigenspace is being asserted.

For an odd prime p not dividing b, let o=ord_p(b). Then
    v_p(b^s−1)=0 if o does not divide s;
    v_p(b^s−1)=v_p(b^o−1)+v_p(s/o) otherwise
by the standard LTE identity. When p does not divide d, p|Phi_d(b) iff ord_p(b)=d: X^d−1 is separable modulo p and its cyclotomic roots separate by exact order. At p|d these order labels can overlap. In particular
    Phi_9(16)=16781313=3*19*37*73*109
             =Phi_9(2) Phi_18(2) Phi_36(2)
             =73*57*4033.
The primes 19,37,73,109 all have order 9 for radix 16, with the exceptional 3 not an order-nine prime. The celebrated 37/73 pair belongs to a shared exact clock component but is not its entire prime support. This extends the #713 interpretation with the full normalizer decomposition; it does not assert new arithmetic independence of those primes. The mixed difference denominator cost at each prime is the sum of these valuations over steps.

At a genuine latest-clock P-active prime birth t with p>4t, p in (8(t−1),8t], p=1 mod4, only the newest U_t is nonintegral at p, with valuation −1, by the original lane address. In a causal normalized mixed difference at n=t (A=sum s_i), the newest state has nonzero coefficient 1 before normalization and every other state is p-integral. Thus
    v_p(C)=−1−sum_i v_p(b^s_i−1).
This refines CP-06 even if a normalization factor contains the prime: it increases the denominator depth rather than erasing the port. It is a latest-clock statement; a later partial filter can cancel an older atom. No selected real occupation saving follows from these valuations.

## DA-04. A genuine Euler product of the return-defect clock

For integer b>1 define the Artin–Mazur dynamical zeta (as a formal power series or for |w|<1/b)
    Z_b(w)=exp(sum_(s>=1) #Fix(T_b^s) w^s/s).
Using DA-02 gives the exact rational function
    Z_b(w)=(1-w)/(1-bw).
Counting exact-period points by Mobius inversion gives N_s=sum_(d|s) mu(s/d)(b^d−1), and N_s/s counts actual periodic orbits of least period s. The same function has the Euler-type orbit product prod_s (1-w^s)^(-N_s/s), justified formally by matching log coefficients. This is an orbit product, not the arithmetic prime product.

For b=p prime, write L_p(z)=(1-p^-z)^-1. Then
    Z_p(p^-z)=L_p(z-1)/L_p(z).
This is exactly the one-unit Mellin shift of the local prime factor. Its p-power coefficients are p^k−p^(k−1)=phi(p^k), by expanding the rational function. Unique factorization therefore gives the classical totient Dirichlet series in the genuinely convergent half-plane
    prod_p Z_p(p^-z)=zeta(z−1)/zeta(z)=sum_n phi(n)n^-z, Re z>2.
Here the periodic clock counts are p^k−1 and the series coefficients are p^k−p^(k−1); they are related by the exponential/log generating transform, not the same count at prime powers. This is a precise bridge between the unit-deleted clock, orbit Euler product and actual prime Euler product. It goes beyond a common shape but does not identify BBP time with the arithmetic prime index.

Sources: DLMF https://dlmf.nist.gov/25.2.iv and https://dlmf.nist.gov/27.4 (Euler products and totient series). Classical elementary finite-field, Lefschetz circle and Artin–Mazur definitions are used with explicit direct derivations. No novel global analytic continuation, RH or selected phase estimate is asserted.

