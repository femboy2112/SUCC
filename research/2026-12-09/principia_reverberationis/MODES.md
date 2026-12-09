# RE-07/08. A finite bank of higher-order echo modes and the selected signed current

## RE-07. Uniform Gamma transport and exponential truncation (paper proof)

Use B>=2, mu=mu_(B+1)=y^B nu/g(B+1) and v=-B log y (v>=0), x=B(1-y)=B(1-exp(-v/B)). Write u=v/(8B). The exact log-coordinate density is
    p_B(v)=[15/(8B g(B+1))] exp(-v) H(u),
    H(u)=exp(-u)Q(exp(-u))=4 exp(-u)-2 exp(-4u)-exp(-5u)-exp(-6u).
Since 0<=Q(t)<=15(1-t), and g(B+1)>=60/[(8B+1)(8B+2)], we have 0<=p_B(v)<=6 v exp(-v) for B>=1. In particular M_(B,k)=int x^k p_B<=6(k+1)! (x<=v).

An explicit finite signed-measure transport cost is available. H(0)=0,H'(0)=15, |H''(u)|<=97 on u>=0. Put A=225/64, d=97/240 and h_B(v)= (15 B/(8A)) H(v/(8B)). Taylor's theorem gives |h_B(v)-v|<=d v^2/B. With m_B=B^2 g(B+1)/A=int exp(-v) h_B(v)dv, |m_B-1|<=2d/B, so m_B>=1/2 for B>=2. Thus
    |p_B(v)-v exp(-v)| <= (2d/B)(v^2+2v)exp(-v).
For fixed integer k>=0, 0<=v-x<=v^2/(2B), and |x^k-v^k|<=k v^(k+1)/(2B) (zero if k=0). Integrate to obtain
    int |x^k p_B(v)-v^(k+1)exp(-v)|dv <= C_k/B,
    C_k=(1+k/2)(k+2)!+2(k+1)!.
This also justifies the fixed-rank moment limits in PLANES.md and the two kernel limits in SEAMS.md. It is uniform over every bounded test, including literal varying shell phases.

Now f in log coordinates is
    f_B(v)=B^-1 sum_i z_i exp(-s_i v),  s_i=i/B, |z_i|<=1.
Since |f_B|<=1, its reference Gamma energy differs from E_(B,k) by at most C_k/B. Let a=k+2, and for ell>=0 define the signed reception-plane coefficient
    c_ell=B^-1 sum_i z_i w_ell(s_i),
    w_ell(s)=(1+s)^(-a) (s/(1+s))^ell.
The classical Laguerre generating function (DLMF 18.12.13) gives
    exp(-s v)=(1+s)^(-a) sum_(ell>=0) L_ell^(k+1)(v)(s/(1+s))^ell.
For s in [0,1], the parameter is at most 1/2. Orthogonality with weight v^(k+1) exp(-v) gives squared norm N_ell=(ell+k+1)!/ell!. Thus the series converges in that Hilbert norm, uniformly in s (summable squared tail). Its limit equals the pointwise generating function: an L2-convergent sequence has an a.e. convergent subsequence, and pointwise series converges everywhere. Sum over the finite clock and use Parseval. We obtain
    |E_(B,k)-sum_(ell>=0) N_ell |c_ell|^2| <= C_k/B.       (RE-MODES)
The phase signs are retained in every c_ell before squaring. This is not an independent ensemble or a phase-averaged covariance.

Since |c_ell|<=2^-ell, for integer r>=max(1,k) the tail from ell=r is at most 2 N_r 4^-r, using consecutive ratio N_(ell+1)/[4 N_ell]=(ell+k+2)/(4(ell+1))<=1/2 for ell>=k. The resulting finite certificate is
    E_(B,k) <= sum_(ell<r) N_ell |c_ell|^2+2 N_r 4^-r+C_k/B. (RE-TRUNC)
A corresponding lower bound is the retained sum minus C_k/B (clip at zero). This is a uniformly accurate low-rank representation of the actual echo energy. At fixed k and tolerance the number of resolved modes is independent of shell size; for error O_k((log B)^(k+1)/B), take r=max(k,ceil(log_4 B)). Exact recovery of the full finite z-vector from the first B c_ell is possible in the ideal exact algebra (distinct s_i/(1+s_i), invertible Vandermonde and nonzero weights). That exact inversion can be extremely ill-conditioned and is NOT required for the truncated energy. The observer learns enough of the projected causal line for this target, not necessarily every original digit. The linear records are dependent; no count of extra independent information or exponential speedup.

The new mode basis is for the signed chronological seam envelope exp(-s_i v), not the earlier November logarithmic character v^(i omega). Positive source-only echo Gram and mode weights are blind to the seed; only the actual z_i distinguish histories.

## RE-08. Uniform transfer to the actual complementary current (paper proof with inherited arithmetic estimate)

This section explicitly imports #781 TA-PROGRESSION/TA-LOCAL and #783 HO-VERTEX (pin d55ed578dfea5820499436348259ca5a3a7af750 and cb46296c49670990eadbfa1249b7b3167e8915b8). Fix h!=0 and actual terminal N=2B+1, retain complete 3/5 prime powers Q and the distinguished reduced numerator. HO-08 supplies
    z_i = A(t)F(t) + err_t,    t=B-i,
    A(t)=e(h[c b^-t]_Q/Q), F(t)=e(h[w]_(b^t)/b^t),
    B^-1 sum_(t=1)^B |err_t|=O_h(1/B).
Here z_i is the RAW orbit phase, c,w are exact terminal grouped CRT charge and complementary winding. The estimate uses HO-VERTEX's geometric mean error plus original O_h(B^-2) raw tail, not arbitrary smoothing. A is defined on the full relative shift bank.

Let H=floor(B^(11/12)), d=0,...,H-1. For each ell use the actual weight p_t=B^-1 w_ell((B-t)/B). This is a nonnegative (not necessarily normalized) deterministic weight. Extended by zero, sum p_t<=2^-ell and total variation sum_t|p_(t+1)-p_t|<=2*2^-ell/B: w_ell is unimodal because its log derivative for s>0 is (ell-a s)/(s(1+s)); the ell=0 weight is decreasing. These are source-independent announced instrument weights, not adjusted to a desired signed result.

Define the actual signed return mode
    I_ell=(1/H) sum_(d=0)^(H-1) sum_(t=1)^(B-d)
              p_t A(t+d)[F(t+d)-F(t)].
With the same weights the relative response C(d)=sum_(t=1)^B p_t A(t+d)F(t) has shift-average bounded by O_h(2^-ell B^(5/6)log(2B)/H) from TA-PROGRESSION, by averaging A(t+d) first for each t and then summing the fixed weights. This is a reference port rotation, NOT an advance of the whole source. The inherited TA-CURRENT reindexing identity (also obtained directly by cancelling overlapping sums) gives the difference from the selected pairing minus C(d) minus the true current bounded by sum_t|p_(t+d)-p_t|<=2d 2^-ell/B. Add grouped transport. Thus uniformly for every ell>=0,
    c_ell=I_ell+O_h(2^-ell B^-1/12 log(2B)).              (RE-CURRENT)
No arbitrary relative displacement is interpreted as an authentic clock shift. The literal F(t+d)-F(t) and its sign are retained; the same-forcing lock compensates the reference cancellation rather than passing it.

Since sum N_ell 4^-ell=(k+1)!(1-1/4)^(-k-2)<infty, the weighted l2 distance between the complete c and I vectors is O_(h,k)(B^-1/12 log B). Their weighted norms are uniformly bounded (|I_ell|<=2*2^-ell). Consequently
    E_(B,k) = sum_(ell>=0) N_ell |I_ell|^2
                  + O_(h,k)(B^-1/12 log(2B)+1/B).
Truncate r>=max(1,k) with additional O_k(N_r 4^-r) error. This is a fully paid vector-valued current reduction and can be combined with RE-PASS. It requires no new uniform-in-ell phase theorem: unimodality and the geometric size pay the entire bank. The unsigned/primary-only reference energy vanishes using the inherited uniform incomplete primary estimates and RE-ENERGY's prefix upper bound. It does NOT follow that the coupled literal phase energy vanishes. The difficult signed selected current is now a small bank of explicitly transported, higher-order knowledge-plane projections.

Next discriminating target: for every fixed h and ell prove I_ell=o(1) on the selected zero-seed history, with hostile tests that preserve source-only echo geometry and the full old-charge screen. Dominated convergence using |I_ell|<=2^(1-ell) then closes RE-GATE at fixed k. Alternatively prove the finite weighted l2 current bound directly. Any successful theorem must use actual chronological seed/carry coupling, not replace F by noise, discard cross-sector terms, count scalar returns as independent evidence, or infer path geometry from a passing witness. This packet establishes a new operator/analytic reduction, not the required signed upper bound.
