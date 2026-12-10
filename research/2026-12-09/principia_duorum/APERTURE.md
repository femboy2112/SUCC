# DUORUM II — sharp binary–ternary clock aperture on the selected BBP source

## DA-01. A source-authenticated joint low-digit clock

Keep the actual four-pole recurrence U_0=0, U_n=16 U_(n-1)+r(n), r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), R_n=15U_n, N=2B+1. Write R_N=a/q in lowest terms, Q_0=3^e the exact 3-primary denominator and c=[3^e R_N]_(3^e) its actual unit charge. #767 TC-01 proves Q_0 asymp B and determines the orientation, including depth-loss bands. Define the actual terminal chirp
    X_t=[c 16^-t]_(Q_0)/Q_0, t=1,...,B.
The associated chronological raw clock is n=N-t. We do not randomize c, change the terminal numerator, or vary the embedding. All averaging is over this very interval.

For 1<=k<=e, the low k ternary digits of the terminal charge at t, i.e. [c16^-t]_(3^k), agree between two times iff their difference is divisible by 3^(k-1). This follows from v_3(16^d-1)=1+v_3(d), by binomial lifting (or LTE), and c a unit. The sign mod3 is fixed; the other k-1 trits encode a clock. By #768 CV-01, the low m bits of the actual rational R_(N-t) similarly encode n mod2^m whenever m<=4(B+1). Combine these and any eligible original SE-01 frozen prime clock residues. Equality of the joint label is exactly t congruent mod
    J=lcm(2^m,3^(k-1),ord_p(16) for retained frozen p).
With binary and ternary alone the period is 2^m3^(k-1). The set of possible binary/ternary label pairs is a Cartesian product, but a B-point clock need not sample the whole product. The empirical law is within exact TV s(J-s)/(BJ) of uniform on all J residues, where s=B mod J (each class has floor(B/J) or ceil(B/J) visits). This is finite clock counting, not an assertion of independence of actual real BBP phases.

For the sequel the same theorem applies to ANY integer J>=1; if labels are actual observed coordinates, the above equal-label condition must be verified. Extra contiguous macrointerval labels are considered separately. For a finite label Lambda define Pi_Lambda the orthogonal conditional expectation on L^2({1,...,B}, uniform). Let
    D_Lambda=sum_lambda Pr(lambda) E(law(X_t|lambda))
            = sum_(h>=1) ||Pi_Lambda exp(2pi i h X_t)||_2^2/(pi^2 h^2).
Here E is the FULL (not primitive) Green energy relative to Haar. This identity follows by the Fourier kernel; convergence is absolute since every character has modulus one. The corresponding bra-ket has components divided by sqrt(B). D measures the remaining conditional chirp bias, not the full selected digit law.

## DA-02. Exact conductor collapse under clock autocorrelation

For any Q=3^a, a>=2, unit c', let f(t)=exp(2pi i c'16^-t/Q). It has period T=Q/3 and zero mean on a complete period, since 16 generates the units congruent to 1 mod3. The exact normalized cyclic autocorrelation is
    T^-1 sum_(t mod T) f(t+d) conjugate(f(t))=0 unless (T/3)|d,
and for those three shifts it is exp(2pi i c'(16^-d-1)/Q). Indeed summing over the coset c'(1+3z) reduces to a complete geometric sum of T roots; the valuation condition for a nonzero sum is v_3(16^-d-1)>=a-1. At shifts d=l T/3, the nonzero values are a character in l since 2(a-1)>=a. Fourier transform of this autocorrelation gives squared normalized DFT magnitudes 3/T on one residue class mod3 and zero elsewhere. This is TC-02's complete flat spectrum with actual signed orientation. The unnormalized DFT has modulus <=sqrt(Q). Inversion over any consecutive interval, after removing complete periods, and sum_(m=1)^(T-1) min(T,1/[2||m/T||])<=T(1+log T) give the explicit incomplete bound
    |sum_(t in I) f(t)| <= sqrt(Q)(1+log Q)                 (DA-COMP)
for every interval I of arbitrary length. This part is inherited from #767/#773; the following averaged use of it is new.

Fix h!=0 and reduce its actual charge to conductor Q_h=3^max(0,e-v_3(h)); when Q_h=1 the character is constant. Set A_h(t)=exp(2pi i hX_t). For a positive lag d the product A_h(t+d) conjugate(A_h(t)) has EXACT reduced conductor
    Q_(h,d)=3^max(0,log_3 Q_h-1-v_3(d)).
This is LTE on 16^-d-1. Its coefficient is a unit whenever Q_(h,d)>1; for Q_(h,d)<=3 the phase is constant in t. Hence the autocorrelation along a lag divisible by J uses lower ternary conductors, not the high-stride incomplete sum that was difficult in IF-01. No assumption of statistical independence.

## DA-03. A sharp joint clock aperture — no restriction on v_3(J)

For the single label Lambda=t mod J let u=v_3(J). For all B,1<=J<=B/2 and h!=0,
    ||Pi_Lambda A_h||_2^2
      <= 2J/B + 4 sqrt(Q_h/3^u)(1+log Q_h)/B + 36*3^u/Q_h.       (DA-H)
For J>B/2 the first term already dominates the trivial bound one. Proof: for residue r let N_r be its visit count and S_r=sum_(t in r)A_h(t). All N_r>=B/(2J), so
    ||Pi_Lambda A_h||^2 = B^-1 sum_r |S_r|^2/N_r
          <= 2J/B^2 [B+2 sum_(d=J,2J,...<B)
                          |sum_(t=1)^(B-d) A_h(t+d) conjugate(A_h(t))|].
The equality before taking absolute values is the exact grouping of all same-label pairs by their chronological gap; the possible negative sign from a real part is bounded above, not dropped from the original complex phase. For Q_(h,d)>=9, DA-COMP bounds each inner sum by sqrt(Q_h/3^u)(1+log Q_h). There are at most B/J such lags. Write a=log_3 Q_h. The remaining resonant lags have v_3(d)>=a-2. Among multiples of J the count is <=(B/J)3^-max(0,a-2-u); their sums cost at most B each. This gives the last term, with slack when a<=2. The Q_h=1 case is covered trivially by the same last term. Crucially no upper restriction on u was needed, and no orientation was averaged.

Sum (DA-H) over h with positive Green weights. We use
    sum_(h>=1) 1/(pi^2 h^2)=1/6,
    sum_(h>=1) 3^v_3(h)/(pi^2 h^2)=2/9,
the latter by geometric factorization of the 3-primary valuation in the absolutely convergent inverse-square sum. Q_h<=Q_0 and Q_h^-1<=3^v_3(h)/Q_0. We obtain the fully explicit bound
    D_Lambda <= J/(3B)
         + 2 sqrt(Q_0/3^u)(1+log Q_0)/(3B)
         + 8*3^u/Q_0.                                    (DA-ENERGY)
This estimate is unconditional on the ACTUAL terminal charge and applies also to the declared comparison chirps. With Q_0 asymp B and 3^u<=J it implies O(J/B+(log B)/sqrt(B 3^u)). No cutoff in harmonic order is needed.

A matching qualitative necessary condition comes from the universal atomic Green floor SS-06: an empirical law of N equal observations has E>=1/(6N^2), even allowing collisions. If M denotes the number of nonempty label cells, then
    D_Lambda >= (1/(6B))sum_(lambda)1/N_lambda >= M^2/(6B^2).
The final inequality is Cauchy–Schwarz. For the single period label M=min(J,B). Therefore, on the authentic terminal port, for arbitrary growing J_B,
    D_(t mod J_B)->0  iff  J_B=o(B).                     (DA-THRESHOLD)
In the singleton regime J>=B the energy equals 1/6 exactly. Already at J=Q_0/3 it equals 1/6, because each clock class determines the whole ternary chirp. This is not a per-cell uniform small bound: it is an averaged squared conditional-amplitude theorem, and high-stride exceptional cells in #773 IF-01 remain valid. It sharpens IF-02/03 for one macrointerval from a power-scale clock budget and low v_3(J) to ANY sublinear J, including arbitrarily high ternary valuations allowed by that budget. It is not a statement about arbitrary partitions with the same number of cells.

For binary and ternary alone, (DA-THRESHOLD) translates to the exact asymptotic resolution condition
    log B - m log 2 - (k-1) log 3 -> +infinity.
In units of information this is a causal sample/analytic clock aperture, not a physical energy threshold. Local information can be retained almost up to log B, but once only a bounded number of visits per class remain, a nonzero statistical floor is unavoidable for the conditioned law. The fact that this happens even for normal orbits is the correct hostile interpretation of overconditioning.

## DA-04. Macrointerval labels and removal of the IF-02 valuation restriction

If Lambda also includes one of K arbitrary disjoint contiguous intervals partitioning the B clocks, apply DA-ENERGY separately to their lengths M_l. For M_l<2J use the point cap 1/6. Weight by M_l/B and sum. The exact same argument gives
    D_Lambda <= JK/(3B)
         + 2 K sqrt(Q_0/3^u)(1+log Q_0)/(3B)
         + 8*3^u/Q_0.                                    (DA-MACRO)
This is useful for moderate K without a Weyl input.

There is a stronger power-budget result using the existing IF-01 unit-stride incomplete polynomial estimate (P=0). Fix eta in (0,1), suppose JK<=B^(1-eta). Then D_Lambda=O_eta(B^-kappa) for some kappa>0, with NO separate bound on v_3(J). Proof: discard macrointervals of length M<max(2J,B^(eta/2)); their total weight <=K(2J+B^(eta/2))/B=O(B^-eta/2). For a remaining interval, take a nonresonant lag d multiple of J, with reduced autocorrelation conductor Q'=Q_(h,d)>=9. Let H be its paired interval length (<=M). If Q'<=B^(eta/4), remove complete periods and bound the remainder by Q', costing at most M B^-eta/4. If H<=B^(eta/4) the trivial bound does the same. Otherwise Q'>B^(eta/4) and H>B^(eta/4), Q'<=Q_0<<B. If H>Q'^2 use complete cycles and the residual at most Q', giving H/Q'<=H B^-eta/4 as an upper bound. In the remaining case, H>=c Q'^(eta/4), H<=Q'^2, apply IF-01 at stride one and parameter epsilon=eta/4. It gives H Q'^-gamma <=M B^(-eta gamma/4). Thus uniformly in h and these nonresonant lags the inner sums are <= const_eta M B^-kappa0, kappa0=min(eta/4,eta gamma/4)>0. Repeat the same-label pair proof on this interval (N_r>=M/(2J)): the right side becomes 2J/M+O_eta(B^-kappa0)+36*3^u/Q_h. Sum over intervals, with harmonic weights as before. The error is O_eta(JK/B+B^-eta/2+B^-kappa0+3^u/Q_0)=O_eta(B^-min(eta/2,kappa0)) since 3^u<=J. The strong macro result inherits IF-01’s classical Weyl input and does not establish the same polynomial-twist statement in individual cells. The elementary DA-03/DA-MACRO theorem is independent of that input.

## DA-05. Selected signed residual, and exactly what the new theorem pays

For fixed h!=0, use the actual complementary terminal word w^(3) of #767 TC-01 and #773 IF-03. Define F_h(t)=exp(2pi i h w^(3)/16^t), a unit modulus function. The authentic no-global-floor transport and terminal completion give
    W_B(h)=B^-1 sum_t A_h(t)F_h(t)+O_h(log B/B)
for the selected completed 15-times orbit (moment chart incurs its additional O_h(B^-1/4)). In normalized clock Hilbert space, define |a_h>=B^-1/2 sum conjugate(A_h(t))|t>, |f_h>=B^-1/2 sum F_h(t)|t>. Since Pi_Lambda commutes with conjugation, its projected contribution is at most ||Pi_Lambda A_h||_2||Pi_Lambda F_h||_2<=||Pi_Lambda A_h||_2. For every sublinear J on one macrointerval we have now proved
    W_B(h)=<a_h|(I-Pi_Lambda)|f_h>
       + O_h(sqrt(J/B + (log B)/sqrt(B 3^u)) + log B/B).   (DA-RESIDUAL)
The fixed-h bound uses Q_h asymp_h B and 3^u<=J; the macro result has a corresponding power error with its stated hypotheses. Thus the entire joint binary/ternary and frozen-prime clock-predictable component is paid even on banks with almost log B bits of joint clock information. For nested divisibility J|J', the Pythagorean identity for Pi_J' A_h-Pi_J A_h gives an exact telescoping resolved-power budget; all subcritical levels together have vanishing projected power at the finest such bank. This is a quantitative extension of the bra-ket frontier, not another independent Haar reference.

If W_B(h) has a subsequence bounded below by a>0 in modulus, the remaining signed overlap must be >=a-o(1), and ||(I-Pi_Lambda)F_h||_2>=a-o(1). It can retain large norm without a large overlap, so driving its whole norm to zero is unnecessarily strong. The uncontrolled component still contains actual binary winding and the complete complementary odd-primary phase. The one-unobserved-prime same-forcing aliases IF-04, and same-denominator controls S3/VQ-02 in #773, survive the paid label projection and can preserve a locked comparison. Those rivals alter the seed; they are not alternate original trajectories. This prevents upgrading DA-RESIDUAL to full normality. In particular DU-01's zeta constants and DU-03's mixed primitive capacity impose no such cancellation automatically.

Next offensive: use the literal complementary numerator and winding to estimate the signed residual in (DA-RESIDUAL), not merely its norm or a generic average. In the CHRONOS direction, seek a source-specific relation between short successor-digit conditional balance and this newly enlarged low-clock projection, retaining all transported errors and testing IF-04. If a new result uses joint 2–3 Green projections, pay the ternary defect in DU-COERCIVITY, rather than assuming T_3 stationarity. The first genuinely sufficient selected estimate remains OPEN. No TARGET PS, R0/R1, pi normality or RH proof.

Validation: see README and exact probe.py. The incomplete uniform constant and averaged L2 estimates are paper derivations, not inferred from numerical fits. The initial cyclotomic reducer in the probe used r+2T rather than (r mod T)+2T for the second coefficient bank; exact assertions caught it, the correction was applied and the final probe passed. No failed mathematical implication is hidden by that implementation correction.
