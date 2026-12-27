# IG-09 .. IG-11 — analytic continuations, boundary singularities, exact logarithmic seam

## IG-09. Analytic orbit trichotomy for normalized real carry
For a genuine positive odd integer seed define real generating functions X(t)=sum X_n t^n and Q(t)=sum Q_n t^n, retaining every coefficient. As formal series and inside common discs of convergence,
(1-3t/4)X(t)=x0+(t/4)Q(t). Q(t)=G_x(t/4).

There are exactly three mutually exclusive forward cases: hits1, eventual nontrivial cycle, or no repeated integer (hence x_n→infty; finite bounded sets contain only finitely many integer states). The orbit may have a finite preperiod. The analytic radius of X is respectively:
- hits1: radius 1, eventually positive constant, rational simple pole at t=1;
- eventual nontrivial period of length m, total valuation A: X_(n+m)=2^(A-2m)X_n after preperiod, rational radius 2^(2-A/m). Multiplying the exact ratios (3+1/x_j)/4 through a cycle gives q^m<2^(A-2m)<=(4/5)^m, so radius in [5/4,4/3). Positivity excludes cancellation at positive radius.
- infinite nonperiodic: x0 q^n<=X_n<=C q^n n^(1/9) by IG-04, so radius exactly 4/3 and boundary series diverges at positive t=4/3 (terms do not tend to zero).

Conditional meromorphy obstruction for nonperiodic case: put H(s)=X(s/q), 0<s<1. Since M_n=X_n/q^n increases and is bounded by C(1+n)^(1/9),
x0/(1-s)<=H(s)<=C'(1-s)^(-10/9) (Jensen for geometric probability (1-s)s^n, mean 1+n=1/(1-s)). Any meromorphic continuation through s=1 can therefore have only simple pole. Abel mean (1-s)H(s)→lim M_n, possibly +infty, by monotonicity and finite-prefix mass tending to zero. Product form and the bounded log discrepancy in IG-04 imply M_infty finite iff sum 1/x_j finite. If divergent reciprocal occupation occurs, no meromorphic continuation through 4/3 exists. For summable occupation, simple-pole asymptotics alone do NOT prove meromorphic continuation. No hypothetical orbit type is claimed to exist.

## IG-10. Binary and weighted history rationality
For an infinite word, Ψ_w(z)=sum z^A_j has coefficients 0 or 1 and radius exactly 1 (infinitely many 1s). The classical Pólya–Carlson theorem implies rational or the entire unit circle a natural boundary. Citation: F. Carlson (1921), translated original theorem p.14 of https://people.math.ethz.ch/~airibar/Polya_Carlson.pdf . Rational binary series has eventually periodic bits: coefficients obey a linear recurrence of fixed order after finite prefix, and binary coefficient windows form finitely many deterministic states. Converse geometric periodic tail. Periodic bits with infinitely many 1s iff eventually periodic gaps a. On the integer diagonal, periodic gaps imply repeated integer state by uniqueness of the infinite 2-adic code. Thus extension of Ψ_x across any unit-circle point iff eventual integer periodicity (possibly nontrivial cycle). Any hypothetical nonperiodic integer trajectory has a natural boundary. This is a classical theorem applied to this precise coding, not proof that Ψ_x extends.

Weighted G_w(t)=sum P_j t^j (formal always, real analytic near 0 only if finite growth rate) rational iff eventually periodic gaps. Proof if rational, coefficients eventually obey P_(n+d)=sum c_i P_(n+i) for fixed complex c_i; monotonicity gives P_(n+d)/P_(n+d-1)<=sum |c_i|, bounding all future gaps. Divide by P_(n+d-1); next ratio is deterministic function of previous d-1 ratios in a finite alphabet. Eventually periodic. Converse if tail word period length m and total valuation A, P_(n+m)=2^A P_n, geometric series. Then denominator 1-2^A t^m nonzero at 1/3; rational evaluation via exact Q2 identity gives G_x(1/3)=-3x. If the defining real series converges at t=1/3, its sum is positive, so its value cannot be -3x for positive x. Distinguish genuine rational continuation from naive equality of sums in different completions. X rational iff Q rational iff weighted G rational; all equivalent to eventual periodicity on integer diagonal.

## IG-11. Ensemble Laplace equation and logarithmic singularity
For the stationary S of IG-07 put L(t)=E exp(-t S), holomorphic on Re t>0 (dominated derivatives on compact sub-half-planes). Independence gives the exact recursion
$$
 L(t)=\sum_{a\ge1}2^{-a}e^{-t/2^a}L(3t/2^a),\qquad
 2L(2t)-L(t)=e^{-t}L(3t).
$$
The second identity splits off a=1 and shifts the remaining index. E S=infty gives (1-L(t))/t→infty as t↓0; cannot extend holomorphically through zero. Sharper theorem, elementary proof below:
$$
1-L(t)\sim\frac{t\log(1/t)}{\log(27/16)}\quad(t\downarrow0).
$$

Proof (real t>0 only for this asymptotic). Write d=log3-(4/3)log2>0. Size-bias the branch law by M, giving probabilities nu(a)=3/4^a with E_nu log M=d (E_nu a=4/3). Let F(y)=e^y(1-L(e^-y)) and J(y)=E[(1-exp(-e^-y M/3)) L(e^-y M)]/e^-y. Then
F(y)=E_nu F(y-log M)+J(y), J≥0, J(y)→1/3 by dominated convergence (bounded by E M/3).
First F(y)=O(1+y^+): for 0<t<=1, S=(1/3)sum W_j and 1-exp(-tS)<=sum min(tW_j/3,1). Sum first N=ceil((1-p)log(1/t)/(-log rho_p)) terms using E W_j=1; tail bounded by (t/3)^p rho_p^(N+1)/(1-rho_p)=O(t). For y<0 F≤e^y.

Let Y_i=log M_i under nu, S_n'=sum Y_i; stop τ at first S_n'>=y-L0, for y>L0. For 0<theta<1, E_nu exp(-theta Y_i)=rho_(1-theta)<1. P(τ>n)<=exp(theta(y-L0))rho_(1-theta)^n, so Eτ finite. Y_i≤c=log(3/2), so y-L0<=S_τ'<=y-L0+c; Wald identity follows by summing E Y_i 1_{τ>=i}, absolute convergence from E|Y_i| Eτ finite. Thus d Eτ between those bounds.
Iterate F recurrence to τ∧n using independence. The unstopped residual E[F(y-S_n')1_{τ>n}]→0 by F(u)<=C exp(theta u) for u>=L0 and the tilted moment bound. Stopped term F(y-S_τ') bounded on [L0-c,L0]; the J-sum converges by monotone convergence. For any epsilon>0 choose L0 so |J(u)-1/3|<=epsilon for all u>=L0. Then
(1/3-epsilon)Eτ <= F(y) <= O_L0(1)+(1/3+epsilon)Eτ.
Divide by y→infty, then epsilon→0, obtaining F(y)/y→1/(3d)=1/log(27/16). QED. The elementary argument establishes this Laplace asymptotic, not a complex sector asymptotic or a pointwise 1/u tail equivalent. No use of an integer selected orbit distribution. 
