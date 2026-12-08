# MH-04/05 — Analytic escaping-source rivals and a fresh-forcing denominator obstruction

This is a stronger negative control for the proposed use of all-order binary rigidity. Extend #725 RO-05/06, using the actual P,Q envelopes and source differences from #709. These are modified-source histories, NOT two solutions to the literal four-pole program. No claim that they pass the exact finite source contract. The new features are an analytic perturbation preserving ALL even-step mixed valuations, and large-prime occupancy preservation in each actual reduced state.

## MH-04. All-order analytic perturbations can still change the real normality verdict

Use nested odd G_n=gcd(L_P(n),L_Q(n)), log G_n=(4+o(1))n, G_n dividing the odd lcm through 4n. Given a fixed binary precision c>=0, set for n>=1
    k_n=n+c+v_2(n!),
    S_n={odd primes p<=sqrt(n)},
    L_n^prec=1+floor(log_2 n),
    M_n=prod_(p in S_n) p^(v_p(G_n)+L_n^prec),
    s_n=2^k_n M_n/G_n.
The symbol L_n^prec denotes precision, not the source envelope. The protected-prime modulus has logarithmic size O(sqrt(n) log^2 n)=o(n): each v_p(G_n) log p=O(log n). Since v_2(n!)=n-s_2(n)=n+O(log n),
    log s_n=-(4-2 log 2)n+o(n).
Thus a linearly increasing Newton congruence budget, much larger than RO-05, leaves an exponentially fine real grid.

Choose N sufficiently late and a target x'=x+delta close enough to x=pi/16. Take beta_j=0 for j<=N. Given previous coefficients with den beta_j | G_j, let
    P_n=sum_(j<n) binom(n,j) beta_j.
Nested divisibility makes G_n P_n integral. Impose the two congruences on a_n:
    a_n=G_n P_n mod 2^k_n,
    a_n=0 mod M_n.
CRT gives a residue class modulo 2^k_n M_n. Set z_n=a_n/G_n, beta_n=z_n-P_n. Choose a_n on this class close to G_n b^n delta, with one more restriction as follows.

For each odd prime p dividing G_n with p>n^(3/4) and p^2>8n, the maximum envelope depth is one. At each such p occupied by den U_n^W, require that p remain occupied in den(U_n^W+z_n), for W=P,Q. This excludes at most one residue of a_n modulo p per occupied chart, hence at most two. The CRT spacing is coprime to these p (they are larger than sqrt(n)). Among J=8n+1 consecutive grid candidates, the number excluded is at most
    2 J sum_(n^(3/4)<p<=4n) 1/p + 2 pi(4n).
By classical Mertens' second theorem sum_(p<=X)1/p=log log X+B_M+o(1), the sum tends to log(4/3); 2 log(4/3)<1. The elementary consequence pi(4n)=o(n) of PNT (already an inherited input) makes the second term o(J). Thus for every sufficiently large n at least one candidate is allowed. Reference: Andrew Sutherland, MIT 18.785 Lecture Notes 18, Theorem 18.3, https://math.mit.edu/classes/18.785/2018fa/LectureNotes18.pdf . Only this classical statement is imported; the avoidance proof is a union bound, not a sieve independence assumption.

Start at a grid point nearest the real target and search the next 8n spacings. For a computable target one can approximate the real target to less than a quarter spacing, then round the rational approximation and search. This avoids exact tie decisions. The resulting sequence obeys
    z_n=sum_(j<=n) binom(n,j) beta_j,
    G_n z_n integral, den beta_n|G_n,
    v_2(beta_n)>=n+c+v_2(n!),
    |z_n-b^n delta|<=(8n+1)s_n,
    v_p(z_n)>=L_n^prec for p in S_n.                 (MH-8)
The last condition makes all original fixed odd primary observations agree eventually, at every fixed p. The extra occupancy condition applies to both charts, and if p does not divide G_n then adding z_n cannot cancel an occupied p-primary contribution.

The perturbation now extends to a restricted power series on the entire Z_2. In beta_j binom(t,j), use the integer falling-factorial polynomial divided by j!. Every coefficient has valuation >=j+c. Consequently summing over j converges uniformly as a restricted series; its coefficient of degree i>=1 has valuation >=i+c. Its translation about any t in Z_2 has the same lower bound by the integer binomial expansion. At nonnegative integer t=n only finitely many Newton terms contribute and the resulting analytic value is the original z_n. The perturbed P extension F+z therefore has exactly the same local coefficient valuations i-1 as F at every t. The proof of MH-1 applies without change: ALL its even-step mixed valuations, at every order m and all t, agree with the literal source. Indeed the perturbation's own mixed valuations are at least V+c+1. Its fixed low binary congruence is arbitrarily prescribed by c; it does not converge to zero in Q_2 as n->infinity unless identically zero (RO-07), and no such convergence is claimed. The state isometry also persists, either directly from its odd linear coefficient and even higher coefficients or the first-order difference argument of #646.

Define U'_n=U_n^P+z_n and Q'_n=U_n^Q+z_n, with common new forcing difference
    delta r(n)=z_n-b z_(n-1).
Both exact zero seeds, prescribed finite initial history, pairwise differences and canonical common tacks are preserved. All denominators still divide their original envelopes. By the extra large-prime avoidance condition and CC-04, every p>epsilon n in the two actual original state denominators is preserved for sufficiently late n (for any fixed epsilon>0). Dropping smaller primes costs at most O(epsilon n)+o(n) in logarithmic prime weight, and higher powers cost o(n), as in CC-04. Thus BOTH modified state denominators still have log den=(6+o(1))n. This does NOT imply that the modified short filters satisfy MH-7's fresh-forcing alternative.

Write e_n=z_n-b^n delta. For any 0<lambda<4-2 log 2 and n late,
    e_n=O(e^(-lambda n)),
    delta r(n)=e_n-b e_(n-1)=O(e^(-lambda n))          (MH-9)
after the first changed injection. Both real forcings remain positive for sufficiently late N: their original positive decays are polynomial (P order n^-2, Q order n^-1) whereas this bound is exponential; at the first changed injection choose delta small enough that b^(N+1)|delta|+(8(N+1)+1)s_(N+1) is less than half of both original forcing values. The modified real endpoint is x+delta. The modified real tails are T'_n=T_n-e_n for P. For each fixed m, all positive-lag mixed tail integrals from MH-2 have order at least c_m n^(-m-2) uniformly over the lag lengths. Their new error is at most 2^m sup_(k>=n)|e_k|, so their signs and leading relative asymptotics are preserved as n->infinity for that fixed m. This does not prove preservation of the exact original moment integral, nor a uniform estimate in growing m.

There is a nonempty open aperture of possible targets x+delta satisfying the first-change restriction. Pick an arbitrarily long common base16 prefix cylinder inside it, then append a normal concatenation of positive integers or an irrational zero-density square-position suffix (as in RO-06). Both targets can be computable; the appended finite prefix does not change normality. For each we obtain one all-clock comparison history, with opposite endpoint normality truths, preserving all the above properties. The finite exact probe matches through clock 32 and uses targets sharing the certified original first 64 hexadecimal endpoint digits; the paper theorem allows sufficiently large N and sufficiently long prefix rather than assuming that all finite fixtures suffice.

This refutes an implication from all-order mixed valuations + asymptotic occupied state conductor + growing fixed odd precision + positive/real-asymptotically-matched forcing to a unique normality truth in this enlarged class. It does not preserve the exact original source pole law, exact original binary coefficients, or all conceivable observer instruments.

## MH-05. Why these rivals must pay a fresh-source arithmetic cost

Suppose a rational modified source has the original zero seed, is eventually exponentially close to the genuine real forcing,
    |r'(n)-r(n)| <= C e^(-lambda n), lambda>0,
and at every late n has log den r'(n)=o(n). The genuine r(n) has a denominator of size O(n^4), by its literal rational formula. If delta r(n)!=0, its absolute real value is at least 1/den(delta r(n)); its denominator divides den(r'(n)) den(r(n)). Therefore
    log den r'(n) >= lambda n-O(log n)                 (MH-10)
at every sufficiently late nonzero changed injection. This contradicts the assumed sublinear denominator growth if there are infinitely many changes. Thus the sources agree EXACTLY after some finite time. Their completed endpoints differ by the finite rational sum of b^-n delta r(n), hence have the same base16 normality truth by the rational-affine invariance in RO-04.

In particular in MH-04 at least one of the two opposite-truth target histories must have infinitely many changed injections (otherwise both endpoint shifts would be rational relative to x). At each sufficiently late nonzero change its new force denominator has an exponential lower bound, despite the exponentially small real force error. These are not counterexamples to MH-7's A(b)=0 implication for the literal source: its one-step fresh output U_(n+1)-16 U_n=r(n+1) has only a polynomial denominator. The analogous output of the modified program pays exactly the altered forcing. This is a concrete source-sensitive separator between a low-height injection law and an exponentially fine shadow construction.

This does not turn nonnormality into such a shadow construction. A statistical defect form is not automatically a rational change of forcing; the real selected orbit remains fixed. The useful remaining target is to exploit the literal fresh-source budget together with the global carry and clock, rather than expect the full mixed valuation hierarchy alone to force mixing. No nonnormality-to-small-forcing lift or real off-diagonal saving has been proved.

Status: MH-04 paper construction under CC-03/04, classical Mertens/PNT and the explicitly enlarged source class; MH-05 elementary height rigidity with paid exponential-smallness and rationality hypotheses. Exact finite Newton/CRT and source replay receipts calibrate the constraints. No physical topology or external information-injection theorem.

