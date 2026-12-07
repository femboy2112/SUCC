# NW-04–06 — Real scalar jets, a dual-place normalization and the causal precision threshold

Use the literal original four-pole P and b=16. The common-clock source parameters are n, x=8n, offsets a=(7,4,3,2) and weights w=(4,-2,-1,-1). This packet compares exact gauge transformations with approximations whose omitted terms constitute a separately declared residual. Do not silently substitute an approximate source for the original.

## NW-04. A common-center scalar-jet twin

Let mu_k=sum_i w_i a_i^k. The exact real expansion at n>=1 is
    r(n)=sum_(k>=0) mu_k/(8n)^(k+1).
Here mu_0=0, mu_1=15, mu_2=151, mu_3=1209. The characteristic polynomial of the offset bank is
    prod_i (z-a_i)=z^4-16z^3+89z^2-206z+168,
so the entire weight ledger obeys the four-dimensional scalar recurrence
    mu_(k+4)=16mu_(k+3)-89mu_(k+2)+206mu_(k+1)-168mu_k.
In particular all higher coefficients are determined by four initial moments; no independent new signal is invented at each order. The common zeroth-order scalar normalization vanishes in the P readout because sum_i w_i=0. That zero represents cancellation of nonzero labelled contributions, not absence of computational support.

A finite alternative retaining the original four-node basis is Newton divided differences at the nodes delta=(0,3,4,5), where A=8n-7 and f(delta)=1/(A+delta). The exact coefficient row is (0,-15,-14,-10), and the divided difference of order k is (-1)^k/prod_(j<=k)(A+delta_j). Therefore
    r(n)=15/[A(A+3)]-14/[A(A+3)(A+4)]
                  +10/[A(A+3)(A+4)(A+5)].
This is a rank-preserving triangular change of the four scalar basis functions before the final weighted projection; the zeroth coefficient vanishes only on the selected P weight row. The formula makes the weighting-differential hierarchy explicit, without altering the original recurrence.

For the common-center Taylor chart define r_K^c(n)=sum_(1<=k<=K)mu_k/(8n)^(k+1), K>=0 (empty sum for K=0). For all k>=1,
    (12/7) 7^k <= mu_k <= 4*7^k
because the three negative weights have total magnitude 4 and all their offsets are at most 4. Put q=7/(8n). The positive real omitted tail E_K^c=r-r_K^c satisfies
    (12/(7*8n)) q^(K+1) <= E_K^c(n)
                          <= (4/(8n)) q^(K+1)/(1-q).    (NW-1)
In particular the Taylor approximation is quantitatively controlled at every real clock. But mu_k is odd for every k>=1. Thus at a fixed n, K>=1, the last term of r_K^c has unique smallest 2-adic valuation, giving
    v_2(r_K^c(n))=-(K+1)(3+v_2(n)).
The truncations diverge in Q_2 even though they converge in R to the authentic rational forcing, which is 2-integral. The normalization is not a faithful binary observer. Likewise at any odd p>7 dividing an active original denominator but not 8n, these finite truncations are p-integral whereas the genuine pole is not. It is invalid to use their real analytic agreement as a simultaneous all-place reconstruction.

## NW-05. A two-place normalized weight series

One can repair the binary failure without sacrificing real convergence. Keep the actual two even-denominator lanes grouped as
    -2/(8n-4)-1/(8n-2)
      =-(1/2)[1/(2n-1)+1/(4n-1)].
The grouped term is 2-integral on Z_2; neither half-weight alone need be integral. Put M=8n-1 and normalize the two odd-denominator lanes to their common odd anchor M:
    r_0^o(n)=3/M-(1/2)[1/(2n-1)+1/(4n-1)],
    r(n)=r_0^o(n)+sum_(k>=1)(4*6^k-2^k)/M^(k+1).       (NW-2)
This follows by expanding 4/(M-6) and -1/(M-2) around M. The coefficients 4*6^k-2^k are positive and have exact v_2=k; all odd anchor factors are 2-adic units. Thus (NW-2) converges absolutely in R for n>=1 (ratio at most 6/7) and in Q_2 for n in Z_2, uniformly there for the geometric correction. The algebraic geometric identities sum to the same literal rational r in both places. This is not the same as the common-center expansion, and the grouped base r_0^o is not necessarily positive. Keep the labelled underlying lane support, even where weights combine in the base term.

Define r_K^o by retaining corrections k=1,...,K. The exact omitted rational is
    E_K^o(n)=4/(M-6)*(6/M)^(K+1)
                     -1/(M-2)*(2/M)^(K+1).             (NW-3)
Since (11/3)*6^k <=4*6^k-2^k<=4*6^k for k>=1, the real tail satisfies uniform positive bounds comparable to
    M^(-1)(6/M)^(K+1).
The valuation of the first term in (NW-3) is K+3 and that of the second is K+1. Therefore
    v_2(E_K^o(n))=K+1.
This is an exact equality for every n>=1, K>=0, and the approximations are themselves 2-integral. The uniform binary error is precisely known, not inferred from a small real remainder.

The same chart does NOT converge at an original omitted odd pole: if p>7 divides 8n-7 or 8n-3, it cannot divide any of the three anchor factors M,2n-1,4n-1 (check their scaled differences, all nonzero with magnitude <=6), nor any other original pole at this clock. The authentic r has v_p<0, while every r_K^o lies in Z_p. Hence v_p(E_K^o)=v_p(r)<0 for all K, and the discrepancy cannot tend to zero there. This gives an actual source-specific instance of virtual invisibility: increasingly accurate simultaneous real/binary observations conceal an EXACT unresolved odd-primary source injection. There is no universal all-place convergence theorem in this normalization.

## NW-06. A sharp weight-injection depth budget along the causal program

Take a block of H>=1 injections at clocks B,...,B+H-1, with B>=1. Start original and truncated recurrences from the identical retained state at B-1 (it can be the actual U_(B-1)). For either jet chart the signed unwrapped state error at the last clock is
    D_(B,H,K)=sum_(j=0)^(H-1) b^(H-1-j) E_K(B+j).
Both real omitted tails are positive decreasing functions of n from their positive coefficient expansions. Therefore
    b^(H-1) E_K(B) <= D_(B,H,K)
        <= [(b^H-1)/(b-1)] E_K(B).                    (NW-4)
This is independent of the retained initial state but requires the initial states to agree. Substituting NW-1 or NW-3 yields uniform comparability (absolute constants for b=16)
    D^c asymp b^H/(8B) * (7/(8B))^(K+1),
    D^o asymp b^H/(8B-1) * (6/(8B-1))^(K+1).
For the odd-anchor chart the *last* error injection has strictly smallest 2-adic valuation, since all earlier terms gain at least four powers of 2. Thus the whole block has exactly
    v_2(D^o_(B,H,K))=K+1.                             (NW-5)

For example, for any cofinal B,H,K schedule, the odd-anchor unwrapped real error tends to zero iff
    (K+1) log((8B-1)/6) + log(8B-1) - H log16 -> +infinity.
To make the error o(1/q_B) at a moving real bin scale q_B, subtract log q_B from the left side. This controls distance/interval errors, not exact bin equality at seams. For a specified binary report modulo 2^ell the exact sufficient-and-necessary condition for state equality is K+1>=ell. Thus for H=B and a fixed real tolerance, a transition occurs at K of order B/log B, with leading coefficient log16 (natural logarithms). Choosing K>(1+epsilon) B log16/log B gives vanishing unwrapped error; below (1-epsilon) times that scale it grows. This is the scalar-jet analogue of #722's packet grade threshold; it is not a universal computational lower bound. Large unwrapped error alone need not imply large circle error. At omitted odd-prime poles the previous obstruction persists for forcing even when both stated real and binary reports are extremely accurate.

This supplies an exact separation of a simple carrier, a finite-rank scalar weight law and a resolution-dependent reinjection ledger. The cost is not simply the number of nonzero weights: the radix propagator amplifies early real defects and contracts earlier 2-adic defects. Exact NW-01/NW-03 transformations do not have these truncation errors; NW-04/05 do.

## Remaining arithmetic obstruction

The new source-normalized description is exact if the weights are all retained. The uniform estimates above compare a truncated program restarted from the same state on a block; they do not bound distribution of that retained selected initial state or of the weighted real phase. In particular, a proof that the normalized unweighted graph mixes does not imply mixing after the deterministic weight ledger is reinserted. One must estimate the signed interaction between the actual differential injections and the actual selected phases, or derive a noncircular transport of a hypothetical nonnormality witness into a rigid correction class. The old #723 full-order obstruction and #729 seed-selection barrier are unchanged. A next useful probe is to use the exact common-support binomial decomposition and odd-anchor jet to bound the residual prime-primary interaction at the original shell mesh, while retaining exact pole injections. No such bound is proved here; base-16 pi normality, R0, HARMONICA and RH remain open.

