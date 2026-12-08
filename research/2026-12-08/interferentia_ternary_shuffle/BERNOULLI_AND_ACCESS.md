# TS-04–05 — The 2/3 quadratic grade and chronological access

## TS-04. Genuine normalization and signed energy

At t>0 the convergent Abel-weighted sum sum_(n>=1) n exp(-nt)=exp(-t)/(1-exp(-t))² has expansion t^-2−1/12+O(t²). The ordinary partial sum N(N+1)/2 diverges; the negative zeta value is the regularized finite part, not its ordinary limit. By #757's exact negative-value recovery, zeta(-1)=−1/12; the classical zeta reflection gives zeta(2)=−2pi² zeta(-1)=pi²/6. See https://dlmf.nist.gov/25.4 and https://dlmf.nist.gov/25.6. No independent global continuation is claimed.

The von Staudt–Clausen theorem (https://encyclopediaofmath.org/wiki/Von_Staudt-Clausen_theorem) gives den B_(2m)=prod_(p−1|2m) p. Exactly 2 and 3 occur at grade 2; B_2=1−1/2−1/3=1/6. Equivalently zeta(2)=pi² |6|_2 |6|_3. The factors are rational normalization costs, not an identification of real pi with a p-adic number or a claim that all other Euler factors are absent.

The periodic polynomial b(x)=B_2({x}) has nonnegative Fourier coefficients 1/(2pi²h²) for h≠0, zero constant. Evaluating at zero gives the Basel identity. #758 BERNOULLI_GAPS already proves its exact actual selected pair energy and rank variance criterion. Explicitly for every integer m>=2,
    sum_(a=0)^(m-1) b(x+a/m)=b(mx)/m,
    m²[b(x)-(b(x+1/m)+b(x-1/m))/2]
      = m(1-m||x||)_+−1.
The first identity follows by summing Fourier characters, retaining frequencies divisible by m, or directly summing the quadratic. The second follows from the piecewise quadratic formula and the seam. Thus the same quadratic normalization from zeta(-1) underlies the signed PS tent and its binary/ternary refinements at m=2,3,6,16. This is an exact connection to selected arithmetic but not the required upper bound on its energy. The Bernoulli kernel proof and its m=16 comparison are credited to #758, not counted as an independent discovery.

## TS-05. The actual earliest transverse obstruction depends on the observer's access schedule

For the exact common rational cylinder field of #757 RG-06, D(y)=(2−y²)(y²−2y+2), and M_L(y)=sum_(a mod L) mu_(L,n)(a)y^a,
    D(y) M_L(y)=y^(8n+1)(1−y) in Q[y]/(y^L−1).
The finite rational masses are all p-integral iff gcd(D mod p,y^L−1)=1 in F_p[y]. Sufficiency is integral inversion of a matrix invertible mod p. For necessity, suppose a shared root alpha in the algebraic closure of F_p and that all masses are p-integral. Reducing and evaluating gives 0=alpha^(8n+1)(1−alpha), impossible: alpha≠0 and D(1)=1 gives alpha≠1. Thus a genuine accessible transverse pole appears exactly when a root order divides the chosen modulus. At p=2 the polynomial reduces to a unit in every cyclic algebra. At odd p all four roots are nonzero in the algebraic closure, so the first obstructed L in the natural list L=1,2,... is the minimum multiplicative order of those roots.

For example the parity cylinder (L=2) already has masses +1/5 on odd and −1/5 on even addresses. Its 5-adic norm is already 5. At L=10 the next 5-adic refinement raises the norm, not the first obstruction. The exact first moduli in the small probe are p=3:4; 5:2; 7:3; 11:20; 13:3; 17:16. For p=19 the probe only tests L<=32 and makes no assertion of the first modulus beyond that. The first obstructed p-chart is not the same thing as a chronological observer's first *available* joint observation. If it acquires all moduli through the lcm filtration L_N=lcm(1,...,N) and only evaluates at primes p<=N, the earliest failure is at N equal to the minimum over root orders d of max(p, max_(q^a||d) q^a). In this stated policy the p=5 obstruction is available at N=5, having already acquired parity and the earlier primes. Other observation policies have other access schedules. No premise that a finite place must be learned before another without declaring the policy.

This distinguishes a coherent selection of observable directions from a change in intrinsic carrier data. Neither a transverse failure nor an unrestricted assertion of sufficient degrees of freedom entails a particular normality verdict. TS-01/02 use a named, testable action on the actual #758 joint law instead.

