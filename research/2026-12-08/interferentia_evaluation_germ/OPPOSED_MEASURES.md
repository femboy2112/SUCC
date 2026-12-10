# EG-05–07 — The same BBP rational germ, two Green measures and all negative-order locks

Keep the original kernel P(y)=4-2y^3-y^4-y^5, R(y)=P(y)/(16-y^8). Define the real weighted address generating function
    G(y)=sum_(t>=1) b^-t sum_i w_i y^(8t-c_i)
        =y P(y)/(16-y^8).
This holds near y=1 (indeed |y|<16^(1/8)); the rational expression is the source-labelled continuation, not an unrestricted Euler product. The elementary BBP/Oily factorization P=(1-y)(y²+2)(y²+2y+2) yields
    G(1+T)=-T(1+T)/[(1-2T-T²)(1+T²)]
          =-T(1+T)/(1-2T-2T³-T⁴).                    (EG-4)

## EG-05. All negative exponent endpoints are integers

Write G(1+T)=sum_(j>=0) g_j T^j. Its denominator has constant one and integral coefficients; hence g_j in Z, with
    g_j=2g_(j-1)+2g_(j-3)+g_(j-4)-1_(j=1)-1_(j=2),
where negative indices are zero. The first coefficients are 0,-1,-3,-6,-14,-35. The weighted endpoints satisfy
    X(-m)=[(y d/dy)^m G(y)]_(y=1)
         =sum_(j=0)^m g_j j! S(m,j) in Z,             (EG-5)
where S(m,j) are Stirling numbers of the second kind. Proof: termwise differentiation on a neighborhood of 1, then use the falling-factorial expression of a^m. For every m>=1 the value is negative because the smallest address has weight 4 and the other larger addresses have negative weights totaling -4. It is odd because g_0=0,g_1=-1 and j! is even for j>=2. The first values are 0,-1,-7,-55,-595,-8551,-149467. Thus ALL nonpositive integer comparison exponents have exactly integer raw states and integer completed endpoints at all clocks; their phase report is identically zero. This is stronger than the single -1 lock. It does not make exponent 1 normal or nonnormal.

At an arbitrary target clock n>=0 define the weighted real future T_n(z)=sum_(t>=1) b^-t r_z(n+t). Its generating function is y^(8n) G(y). Its Taylor coefficients g_(n,j) at y=1 are integers by multiplying G(1+T) by (1+T)^(8n); g_(n,0)=0,g_(n,1)=-1. Hence T_n(-m) also has integer values, odd for m>=1. For any prime p and k>=1,
    T_n(-(m+phi(p^k))) = T_n(-m) mod p^k     (m>=k).  (EG-6)
Indeed truncate (EG-5) with g_(n,j) at the first j such that p^k|j!, then use j! S(m,j)=sum_(i=0)^j (-1)^(j-i) binom(j,i) i^m. For m>=k nonunits vanish modulo p^k; the other powers are periodic by Euler's theorem. This is an exact modular law for integer moment grades, not a statement that the real BBP orbit itself is periodic or normal.

## EG-06. Forward real and backward binary evaluation of one rational moment functional

Define a finite signed real measure on the positive addresses by
    nu_(infty,n)=sum_(t>=1) b^-t sum_i w_i delta_(8(n+t)-c_i).
It has finite exponential moment in a neighborhood of zero, all polynomial moments, and total mass zero. The resolvent denominator b-y^8 comes from the shift by eight on these addresses. For any polynomial f, the real moment is defined by an absolutely convergent series.

Define a bounded signed Q_2-valued measure on Z_2 by
    nu_(2,n)=-sum_(j>=0) b^j sum_i w_i delta_(8(n-j)-c_i).
The series converges in the uniform norm on linear functionals on continuous Q_2-valued functions, since the coefficient block norms decay as 2^(-4j). More concretely each integral is the displayed convergent nonarchimedean sum. Its support lies in the four residue classes modulo eight of -c_i. Those classes exclude zero and have fixed binary depths 0,2,0,1. They are closed, so reciprocal evaluation is continuous and bounded on their union.

At y=1+T the two moment generating expansions are
    y^(8n) G(y)=sum_(t>=1) b^-t sum_i w_i y^(8(n+t)-c_i)
              =-sum_(j>=0) b^j sum_i w_i y^(8(n-j)-c_i).
The FIRST identity is in the real analytic domain near 1; the SECOND is a Q_2 coefficientwise identity in Z_2[[T]], or convergent for |T|_2<1. Proof: in the real place invert b-y^8 by geometric expansion in y^8/b; in the binary place invert it by -y^-8/(1-b y^-8), and expand negative integral powers of 1+T. Each binomial coefficient is integral, so all coefficient sums converge and formal multiplication verifies the same rational identity. No evaluation of the real number pi as an element of Q_2 is invoked.

Consequently for every k>=0 the two measures' binomial moments int binom(a,k) dnu are the SAME rational integers g_(n,k), evaluated in their respective fields. Equivalently they have identical rational polynomial moment values, including the monomials T_n(-m). This is a concrete common rational functional, not an equality of measures on the same topological space. Their different inverse Green expansions are essential. At reciprocal evaluation,
    int a^-1 dnu_(infty,n) = T_n(1),
    int a^-1 dnu_(2,n) = -sum_(j>=0) b^j r_1(n-j) = -U_n(1). (EG-7)
The last equality uses the authentic binary source anchor from #646 (F(n)=sum_(j>=0)b^j r_1(n-j), F(0)=0, F obeys the original recurrence), already used in #751. The raw negative-time denominators are never zero; their 2-integral grouped forcing follows by the same odd-denominator algebra. This extends the common rational Pascal seam of HG-02 to an explicit pair of opposed address-measure resolvents with all-order integer moments. At n=0 the reciprocal values are pi/16 and 0. It is not contradictory that the functional gives different reciprocal values in different completions: the topology and convergence of the reconstruction of the test a^-1 are part of its definition. No physical field or measure conservation theorem is asserted.

## EG-07. Retaining the moment germ and the continuation debt

The negative moments of X encode the Taylor germ of G(e^t) at t=0 and hence the rational generating function within its analytic domain. For the real signed measure with exponential moment, all ordinary moments determine the law: the exponential moment gives an analytic Laplace transform near zero, identity theorem continues it to the common strip including the imaginary axis, and Fourier uniqueness determines the finite measure. The hypotheses are essential; arbitrary entire functions need not be determined by their values at the nonpositive integers (for example sin(pi z)/(z-1) with the removable value filled in at 1).

The real reciprocal endpoint is int_0^infty G(e^-t) dt by exponential integration at positive addresses and absolute summability of the four lanes; equivalently the original integral. The expansion of G(1+T) has its nearest pole at T=sqrt(2)-1, so this single Taylor series cannot simply be substituted at every point y down to zero. The exact rational germ continuation and domain are part of the source-authenticated observer. This is a concrete instance of why preserving a germ is stronger than recording an evaluated scalar and why a missing continuation path may cause an access gap rather than imply falsehood.

All these identities are exact source-derived but seed-blind at the forcing/moment level; the literal U_0 and the binary anchor are required for EG-7. Changing the spectral exponent is not changing the original recurrence. Recovering the exact exponent-one state does not constrain its distant signed occupation. See EULER_SEAM.md and README for the selected proof debt.

