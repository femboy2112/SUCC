# NV-08–10 — Signed rational periodic partition, negative-sector normalization and square-root boundary

Additive companion to README.md NV-01–07; Main XXIX 4f36fefefd779962d8dd1f76a36e103bd8972408. This is the complete rational periodic-word spectrum of the literal shortened Collatz map on rationals with odd denominator, NOT a census of actual integer cycles. The ordinary Artin–Mazur-type periodic-orbit generating functions are defined here by their explicit power series. They are not Riemann/Hurwitz zeta and are not assigned its special values. Classical ingredients: word/period counting, Stirling, geometric sums and elementary Abelian asymptotics. No external priority claim. No universal Collatz or physical inference.

## NV-08 — exact negative periodic counts and positive-partition coupling (PROVED LOCAL)

Every binary word of length L>=1 has a unique genuine rational periodic point of T in Z_(2), by NV-01. Distinct words distinguish the initial state; a word with least period d|L represents a d-cycle point. Thus the set of fixed points of T^L within this rational carrier has cardinality exactly 2^L. The all-zero word contributes the single fixed zero. With alpha=log 2/log 3 (irrational), write
    k_L=floor(alpha L)+1, N_L^- = sum_(s=k_L)^L binom(L,s),
    N_L^+=2^L-1-N_L^-.
These count negative and positive rational periodic points, including those of smaller period dividing L. The threshold can be evaluated entirely by integer comparison 3^s>2^L, avoiding floating logs at the boundary. The exact number of primitive negative periodic POINTS of period L is P_L^-=sum_(d|L) mu(L/d) N_d^-; its primitive cycle count is P_L^-/L (analogously positive). This follows by partition into least periods. All coefficients and counts are well-defined even if there are unknown integer cycles.

Define
    Z_±(z)=exp(sum_(L>=1) N_L^± z^L/L).
The series converge absolutely on |z|<1/2, and formal expansion as an Euler product over primitive sign-specific rational cycles is justified by -log(1-z^d)=sum_(k>=1) z^(dk)/k and the exact least-period counts. The zero factor is (1-z)^-1. Since sum 2^L z^L/L=-log(1-2z), exact identity:
    Z_+(z) Z_-(z) = (1-z)/(1-2z).
The known actual negative integer cycles through -1,-5,-17 contribute the factors (1-z)^-1, (1-z^3)^-1, (1-z^11)^-1 INSIDE Z_-, because they are also primitive rational cycles. All other negative rational cycles, including any further negative integer cycles, remain in the other factor. No exhaustivity or universality of those known cycles is assumed.

For an elementary uniform bound,
    N_L^-/2^L <= [(1+sqrt(3))/(2sqrt(2))]^L <= (97/100)^L.
Proof: for an expanding word (3^s/2^L)^(1/2)>1; sum the positive bound over ALL words and use the binomial theorem. The last numerical inequality follows by squaring: (2+sqrt(3))/4<15/16<(97/100)^2. Thus Z_- is holomorphic and nonvanishing on at least |z|<(1/2)/(97/100), including a neighborhood of 1/2. The positive rational factor extends meromorphically there with a simple pole at 1/2, with exact positive normalization
    C_+ = lim_(z→1/2) (1-2z)Z_+(z)= 1/(2 Z_-(1/2)).
This is a genuinely load-bearing negative-sector contribution to the positive RATIONAL periodic partition, conditional only on the complete rational word compiler. It does not say negative cycles act causally on positive integer trajectories. The same normalization cannot be transferred to the integer-only periodic partition unless the missing integer-selection theorem is paid; the 2^L total is a rational-periodic count, not an integer count. The known actual negative integer cycles contribute a definite part of Z_- but the remaining negative rational words cannot be dropped.

## NV-09 — analytic boundary of the negative word sector (PROVED LOCAL)

Let H=-alpha log alpha-(1-alpha)log(1-alpha), r=(1-alpha)/alpha∈(0,1), and R_-=exp(-H)>1/2. Let d_L=k_L-alpha L∈(0,1) and A_L=N_L^- R_-^L sqrt(L). Stirling's formula applied at k_L, uniformly for d_L∈(0,1), gives
    binom(L,k_L)=exp(LH) L^-1/2 [r^(d_L)/sqrt(2pi alpha(1-alpha)) + o(1)].
Indeed H'(alpha)=log r and the Taylor remainder in L H(k_L/L) is O(1/L), while k_L/L stays in a compact subinterval of (0,1). Successive ratios above k_L are (L-k)/(k+1), bounded by a fixed number less than 1 for large L; for each fixed offset they tend to r. Therefore the tail-to-first-term ratio tends to 1/(1-r) by dominated geometric summation, uniformly in the bounded rounding offsets. This proves the sharper counting asymptotic
    A_L= r^(d_L)/[(1-r)sqrt(2pi alpha(1-alpha))]+o(1).
The rounding oscillation must be retained; there is not in general a single pointwise constant prefactor. In particular N_L^- is bounded above and below by fixed positive multiples of exp(LH)/sqrt(L) for large L, and the fraction of expanding words among all binary words is exponentially small, with exponential rate H-log2<0. Those are counting facts on possible periodic words, not selected orbit probabilities. Primitive negative points have the same leading count: proper divisors of L are at most L/2 and their negative counts are O(exp(H L/2)) each (absorb finite initial terms); this total is o(N_L^-). Thus primitive negative cycles are asymptotic to N_L^-/L.

The log-series of Z_- has radius R_-; its value is finite at that positive radius because sum A_L/L^(3/2) converges. Its derivative diverges there. A sharper radial result retains the arithmetic rounding oscillations in a rigorous Cesaro step. Irrationality of alpha implies {alpha L} is equidistributed (the geometric sum for every nonzero Fourier character tends to zero under averaging, then Weyl's criterion). The bounded Riemann-integrable function r^(1-u) on 0<=u<1 has integral (1-r)/log(1/r). Consequently A_L has Cesaro mean
    C=1/[sqrt(2pi alpha(1-alpha)) log(alpha/(1-alpha))].
For t↓0,
    log Z_-(R_-)-log Z_-(R_- exp(-t))
      = sum_(L>=1) A_L L^(-3/2)(1-exp(-tL))
      ~ 2sqrt(pi) C sqrt(t).
Proof: divide by sqrt(t) to get t sum_(L>=1) A_L f(tL), f(u)=u^(-3/2)(1-exp(-u)). On each fixed compact positive interval, the weighted Riemann sum tends to C integral f, by Cesaro convergence on subintervals followed by step-function approximation. The uniformly bounded A_L and f(u)<=u^-1/2 near zero, f(u)<=u^-3/2 at infinity give uniform small-tail controls O(sqrt(delta)) and O(M^-1/2) for the truncated intervals [delta,M], via elementary decreasing power sums. Thus the limit is C integral_0^infty f(u)du=2sqrt(pi) C by integration by parts and the Gaussian integral. The radial square-root asymptotic is proved here, not fitted from finite counts. It is not a claim of a particular full complex-plane branch continuation or natural boundary. Since the derivative diverges while Z_-(R_-) is finite and positive, R_- is also the radius of analyticity of Z_- itself. Numerically R_-≈0.51764841881 and 2sqrt(pi) C≈5.46559016907 (these displayed constants are approximations).

This supplies a genuine negative-periodic-spectrum normalization and an analytic threshold; both depend on the real drift sign, not ordinary Riemann negative arguments. NV-06 supplies the complementary chronological special-value decoder. Neither partition implies how often a single actual positive trajectory enters a negative-shadow cylinder.

## NV-10 — exact finite certificate of the positive rational normalization (PROVED LOCAL)

Set M=512 and r_*=97/100 from NV-08. Compute the exact integer counts by binomial recurrence and exact comparisons of 2^L and 3^s. Put
    A_M=sum_(L=1)^M N_L^-/(L 2^L),
    T_M=r_*^(M+1)/[(M+1)(1-r_*)].
Then A_M<=log Z_-(1/2)<=A_M+T_M, because the remaining tail is nonnegative and bounded by the geometric series. This estimate requires no numerical entropy/Stirling approximation. For x>=0 the odd Taylor partial sum of exp(-x) is a lower bound and the even partial sum an upper bound by the sign of the Lagrange remainder. Hence
    (1/2) sum_(j=0)^35 (-A_M-T_M)^j/j! <= C_+
       <= (1/2) sum_(j=0)^36 (-A_M)^j/j!.
All terms are rational; outward rounding by integer arithmetic gives
    log Z_-(1/2) in [1.25066129064691, 1.25066130128005],
    C_+ in [0.14315769675226, 0.14315769827449].
The analytic tail upper bound is less than or equal to 0.00000001063313 at the outward display precision. See periodic_zeta.py, executed in the local container, Git blob b17ebf0d05d5d8c185041cbfffa9707a57240426, and the exact rational enclosure strings in RECEIPT.json. The same run computed exact binomial-tail counts at L=16,64,256,1024,4096,16384 and floating evaluations of the Stirling ratio (0.9989511721 at 16384), explicitly numerical smoke checks only. No floating approximation used in the rational normalization certificate.

Claim ledger: NV-08–10 PROVED LOCAL in the stated rational-periodic carrier. Refuted: transfer the 2^L total or the analytic negative-sector normalization unchanged to the positive integer partition; NV-05 supplies explicit fractional rational periods and NV-01 the integrality gate. The actual number of negative and positive integer cycles beyond the finite tested periods is not known from these results. Next source-bound discriminator: quantify the fraction of signed word closures for which the exact denominator detector vanishes, separately in each sign and with actual integer height. A bound on count of rational periodic words or asymptotic normalization cannot replace the missing positive integer cycle exclusion or aperiodic escape proof. Preserve the marked word, sign, and actual forcing. No physical thermodynamics, zeta zero, RH or BBP inference.
