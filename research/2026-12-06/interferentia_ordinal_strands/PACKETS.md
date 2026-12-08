# OS-09–10 — an actual Oily–Macaroni grade boundary

Read-only historical donor #310 at a8c7c85b7a1900d422090f1757c174e7aac69f44, research/2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md, §§1–3. This is the original two-loop packet grammar, not a replacement generic geometric expansion. The author connects ordinal reports and causal separation to the Oily–Macaroni construction. The new results compute its sharp integrated grade error and its amplification on the actual zero-seeded radix state. They do NOT bound the residual information rate in ORDINAL.md.

## OS-09. Sharp integrated packet tail of the authentic source

On [0,1] put
    R(t)=(4-2t^3-t^4-t^5)/(16-t^8)
        =(1-t)/(4(1-u)(1-v)),
    u=t-t^2/2, v=t^2/2,
    P_j(t)=(1-t)/4 sum_(k=0)^j u^k v^(j-k).
As in #310, P_j>=0 and sum P_j=R; the pointwise relative tail at M is bounded by (M+2)/2^(M+1). Define x=pi/16=int R and x_M=int sum_(j<M) P_j. Every x_M is rational. Let delta_M=x-x_M>0. The known pointwise compiler bound yields delta_M<=(M+2)2^(-M-1)x; the new asymptotic is sharper.

Because u-v=t(1-t), for 0<t<1 exact geometric summation gives
    sum_(j>=M) P_j(t)
       = (1/(4t)) [u^(M+1)/(1-u)-v^(M+1)/(1-v)].
This formula extends continuously at the endpoints; do not separate the apparent 1/t singularity there without a bound.

On t<=1/2 we have u<=3/8 and v<=1/8, so the original nonnegative series bounds its integral there by O((M+1)(3/8)^M), negligible compared with 2^-M M^-1/2. On t>=1/2 put z=1-t, so u=(1-z^2)/2 and v=(1-z)^2/2. Multiplying the u-part by 2^M gives the integral
    (1/4) int_0^(1/2) (1-z^2)^(M+1)/[(1-z)(1+z^2)] dz.
After z=w/sqrt(M), extend the integrand by zero beyond sqrt(M)/2. It is dominated by 2 exp(-w^2), and converges pointwise to exp(-w^2). Dominated convergence yields, after also multiplying by sqrt(M), (1/4) int_0^infty exp(-w^2)dw=sqrt(pi)/8. The scaled v-part is O(1/M), since (1-z)^(2M+2)<=exp(-2(M+1)z) and the other denominators on this interval are bounded away from zero. Thus
    delta_M ~ (sqrt(pi)/8) 2^(-M)/sqrt(M).               (OS-9)
The Gaussian integral is a classical input, not circular reasoning about digit statistics. This asymptotic is derived, not fitted from the finite tests.

For exact finite calibration, take a=ceil(sqrt(2M)). On 0<=z<=1/a, Bernoulli's inequality gives (1-z^2)^M>=1/2. The single term z u^M/4 of P_M yields the elementary lower bound delta_M>=2^-M/(16 a^2). Together with the historical upper bound this encloses all fixed positive M. The packet probe uses the two-loop polynomial recursion for 2^j sum_(k=0)^j u^k v^(j-k) and a separate direct convolution for the early grades, integrating rationally. It uses the exact original BBP partial sums plus certified positive tail to enclose x, no numerical pi as input.

## OS-10. A moving state report crosses the grade threshold

The authentic Green identity is
    U_n=int_0^1 (16^n-t^(8n)) R(t) dt.
For M retained grades define the actual kernel-truncation state
    U_(n,M)=int_0^1 (16^n-t^(8n)) sum_(j<M)P_j(t) dt.
This is a specified approximation, not the literal original four-pole recurrence. From positivity of the packet remainder,
    (16^n-1) delta_M <= U_n-U_(n,M) <=16^n delta_M.     (OS-10)
For a fixed lag d>=1, the return difference D_n-D_(n,M) has bounds (16^d-1)16^n delta_M and [(16^d-1)16^n+1]delta_M, because its positive kernel multiplier is 16^n(16^d-1)+t^(8n)(1-t^(8d)). All signs and tails are paid; no claim that a large unwrapped difference alone means a large circle difference.

For M=M(n)->infinity, (OS-9/10) imply
    U_n-U_(n,M) ~ (sqrt(pi)/8) 2^(4n-M)/sqrt(M).
Thus unwrapped state convergence to zero error is equivalent to
    M+(1/2)log_2 M-4n -> +infinity.
For bounded M the error grows exponentially. In the moving near-critical window M=4n-(1/2)log_2 n+a_n with a_n bounded, the error is
    (sqrt(pi)/16) 2^(-a_n) (1+o(1)).
Integer rounding of M is part of a_n. In particular choosing M=ceil(4n-(1/2)log_2 n) makes the state error lie asymptotically between sqrt(pi)/32 and sqrt(pi)/16, a compact subset of (0,1/2). This gives an actual moving-depth counterexample to uniform real-circle transport: x_M converges to x, M grows without bound, but the circular state displacement remains bounded away from zero. For the fixed-d return choose instead M=ceil(4n+log_2(16^d-1)-(1/2)log_2 n), giving the same bounds on its real-circle displacement. These are exact source-derived critical windows, not proof of a digit distribution defect for the canonical U_n. They show a particular approximation instrument fails at that growing depth.

For fixed n, increasing M gives exact convergence of the finite rational-state approximation; for fixed M, the completed endpoint x_M is rational and the radix orbit eventually periodic, while x_M tends to x as M increases. Neither endpoint convergence nor a formally complete ideal packet family supplies uniform transport at the advancing arithmetic clock. To preserve an unwrapped state to error o(1/Q_n) with a growing real bin denominator Q_n, one needs M+(1/2)log_2 M-4n-log_2 Q_n->+infinity in this truncation method. This is an explicit resolution-dependent ordinal report budget. It is not a universal lower bound on the cost of computing pi; the alternative exact four-pole arithmetic can use a different representation.

Status: OS-09/10 DISCLOSED paper deductions with exact finite rational interval calibration. The integral compiler error and the conditional entropy of the residual are distinct instruments. No equality between packet grade, Shannon information, physical energy or ordinal time is posited. The actual selected residual still has to be bounded.
