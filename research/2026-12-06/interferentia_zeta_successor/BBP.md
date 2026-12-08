# ZS-03/04 — Authentic four-pole zeta family and a noncommuting zero limit

Status: paper deductions for the unweighted source forcing, not for the selected digit law. Parent #704 HA-06 and #703 AC-06. The canonical recurrence is unchanged. The spectral family is a declared comparison instrument; only s=1 is the original forcing. No claims about actual RH zero locations.

## ZS-03. Exact special values and canceled poles

Let w=(4,-2,-1,-1), d=(1,4,5,6), a_i=d_i/8. For n>=1 define

    r_s(n)=sum_i w_i (8(n-1)+d_i)^(-s),
    R_N(s)=sum_(n=1)^N r_s(n).

All powers use the real logarithm of the positive base. At s=1, r_1(n) is exactly the original four-pole BBP r(n). On Re s>1 define the infinite sum; because sum w=0, the leading n^(-s) terms cancel and the grouped series actually converges absolutely and locally uniformly on Re s>0. By a first-order Taylor bound in a_i for n>=2, each grouped summand is O_K(n^(-Re s-1)) on compact subsets. The function extends to the entire plane as

    R(s)=8^(-s) sum_i w_i zeta(s,a_i).

The residue at the only possible pole s=1 vanishes. This is the unweighted forcing sum, NOT the exponentially weighted endpoint x=pi/16. The true recurrence keeps U_0=0 and r_1, not a changed spectral exponent.

The offset moments are

    sum w_i=0, sum w_i d_i=-15, sum w_i d_i^2=-89.

Classical Hurwitz evaluations (DLMF https://dlmf.nist.gov/25.11.E13 and https://dlmf.nist.gov/25.11.E14) give

    R(0)= -sum_i w_i a_i = 15/8,
    R(-1)= -4 sum_i w_i B_2(a_i)
          = -(sum_i w_i d_i^2-8 sum_i w_i d_i)/16
          = -31/16.

Here B_2(x)=x^2-x+1/6. At s=1, R(1) is exactly the inherited HA-06 constant C. On the other hand r_0(n)=0 for EVERY n and r_(-1)(n)=-15 for every n. In particular R_N(0)=0 and R_N(-1)=-15N, whereas their continued counterparts have the indicated finite values. This is nonuniformity at the summation boundary, not a contradiction or a license to assign a finite sum by analytic continuation indiscriminately.

An independent elementary signed heat-kernel representation for Re s>0 is

    R(s) = 1/Gamma(s) integral_0^infty t^(s-1) K(t) dt,
    K(t) = [4 e^(-t)-2 e^(-4t)-e^(-5t)-e^(-6t)]/(1-e^(-8t)).

Prove first on Re s>1 by absolute termwise integration; the grouped expression and K(t)=O(1) at zero extend to Re s>0 by analyticity. The offset moments give

    K(t)=15/8+(31/16)t-(41/16)t^2+O(t^3).

The first two coefficients independently recover R(0) and R(-1) via subtracting the Taylor terms on (0,1) and multiplying by 1/Gamma(s): its simple zero at 0 has leading coefficient +1, and at -1 has leading coefficient -1. This explicitly ties the regularized values to signed carrier geometry. The identity is independent of homogeneous seed; the actual forcing contract is preserved.

## ZS-04. Exact logarithmic boundary scaling (DISCLOSED paper)

For all N>=2 and real 0<=s<=1,

    |R_N(s)-(15/8)(1-N^(-s))| <= 20 s.                (ZS-4)

Proof: for k=n-1>=1 expand (k+a)^(-s) to first order in a. The constant term cancels and the signed first-order coefficient is -s sum w_i a_i=(15/8)s. The absolute Taylor remainder is at most (s(s+1)/2) k^(-s-2) sum |w_i|a_i^2 <= (97/64)s k^(-s-2). Summing over k>=1 costs at most (97/32)s since sum k^(-2)<=2. The first n=1 term has absolute value <=s(2 log4+log5+log6)<8s, since its signed weights sum to zero and |d^(-s)-1|<=s log d. The factor 8^(-s)<=1. Compare the decreasing sum sum_(k=1)^(N-1) k^(-1-s) with the integral from 1 to N: the difference lies in [0,1], and the integral times s equals 1-N^(-s) (also at s=0 by continuity). Finally replacing 8^(-s) by 1 on the integral term costs <=(15/8)s log8. These explicit errors sum to less than 20s.

For each fixed u>=0, take s=u/log N. For all sufficiently large N this belongs to [0,1]; hence

    lim_(N->infty) R_N(u/log N) = (15/8)(1-e^(-u)).

Convergence is uniform on bounded real u intervals with error <=20 u/log N. In particular lim_(s downarrow 0) lim_(N->infty) R_N(s)=15/8 whereas lim_(N->infty) lim_(s downarrow 0) R_N(s)=0. This is a calibrated example of a global null-limit residual and its logarithmic transition, on the original four signed denominators. The inequality is exact; finite floating diagnostics in receipt.json are illustrative only.

No claim that this residual encodes digit normality. A changed homogeneous seed preserves every r_s(n), R_N(s), R(s), and K(t), including the entire analytic family and the scaling law. The non-authentic cancel seed s_seed=-pi/16 gives a locked completed orbit, so a proof applying only this source-level cancellation cannot select the normality of the literal zero-seeded orbit. Use separate notation for spectral s and homogeneous seed. The next task is a lawful source-sensitive connection between this family and the chronological carry-profile transform in RESOLVENT.md. No such identity or bound is presently established.
