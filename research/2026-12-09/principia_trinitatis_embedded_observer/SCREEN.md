# TR-07–09 — selected source, clock separation and a quantitative screen test

Use the literal zero seed R_0=0, R_n=16 R_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). For N=2B+1, b=16 and R_N=a/q reduced (q odd), extract Q=Q3 Q5, the full actual 3/5 prime powers, E=q/Q. HO-08 gives c=[a E^-1]_Q, u=[a Q^-1]_E, z=(a-cE-uQ)/q, w=[z+c Q^-1]_(b^B). With e(s)=exp(2 pi i s),
    P(t)=[c b^-t]_Q/Q,
    F(t)=[w]_(b^t)/b^t,
    W_B(h)=mean_(1<=t<=B) e(hP(t))e(hF(t))+O_h(1/B)
for completed 15-times orbit, each fixed h!=0. The selected numerator and complementary winding are not randomized. The grouped formula and normality transfer are inherited from #783. The depth and chirp lemmas are from TC-01/RV-04/05 (#778), with IC-01 short-window differencing (#782, read-only). We use only the stated analytic bounds, not their unknown signed-current conclusion.

## TR-07. Short-row matrix operator norm (paper proof)

Let H=floor(B^(8/9) log(2B)^(2/9)), m=floor(B/H) for sufficiently large B, and t=1+iH+j, 0<=i<m,0<=j<H. Discard at most H-1 clock samples, with bounded-function mean error <=2H/B. Define A_ij=e(hP(t)), F_ij=e(hF(t)); write calligraphic F for the matrix if needed. Set delta_B=||A||_op^2/(mH).

Actual fixed-h conductors q_p=Q_p/gcd(Q_p,h)=Theta_h(B). For two distinct rows the positive lag d=|i-i'|H<B. Their inner product is a length H incomplete two-port lag chirp; its reduced conductors q'_p=p^max(0,log_p q_p-1-v_p(d)) obey q'_3 q'_5 >= q_3 q_5/(15d) >>_h B. Hence one driver p0 in {3,5} has q'_p0 >>_h sqrt B, and both are O_h(B). Protect this larger port and choose nuisance prime p1. Take the largest p1-power L<= (B log(2B))^(2/3); K=floor(H/L)+1. Then K<< B^(2/9), H>=L and q'_p0>p0^2(K-1) eventually. For shifts rL, 1<=r<K, LTE reduces the nuisance conductor to <=max(1,q'_p1/(p1 L)), while the protected driver remains nonconstant. The product of derivative conductors is O_h(B^2/L+B). CRT completion and the inherited complete DFT maximum sqrt(conductor) give incomplete derivative sum O_h((B log(2B))^(2/3)). Zero-extended translate averaging + Cauchy-Schwarz gives for each length-H row correlation S
    |S|^2 <= [H+(K-1)L][H/K+O_h((B log(2B))^(2/3))].
Thus |S|/H <<_h B^(1/3) H^-1/2 log(2B)^(1/3), uniformly in both rows and their selected charges. There is no wrap around a full period, and no requirement that one fixed port drive every row pair. The Gram G=A A*/H has diagonal 1 and offdiagonal at most this bound; row-sum norm bounds give
    delta_B <= 1/m+O_h(B^(1/3)H^-1/2 log(2B)^(1/3))
            <<_h B^-1/9 log(2B)^(2/9).
This is a new matrix aperture of the actual primary field. The reference rank-one predictor is uniformly suppressed, as are a controlled number of separable predictors, irrespective of actual row offsets.

## TR-08. Approximate separation rank and communication obstruction (paper proof)

Let F_k be the best rank-at-most-k Frobenius approximation of the literal complementary phase matrix F, and epsilon_k=||F-F_k||_F/sqrt(mH). By singular-value decomposition ||F_k||_F<=sqrt(mH). Frobenius pairing with conjugate(A) and the nuclear norm bound ||F_k||_*<=sqrt(k)||F_k||_F prove
    |W_B(h)| <= sqrt(k delta_B)+epsilon_k+O_h(H/B+1/B).
The same inequality holds for any rank-k bounded-entry approximation (norm <=sqrt(mH)); otherwise include its normalized Frobenius norm in the first term. Sufficient condition for all fixed h is k=o(1/delta_B), epsilon_k=o(1) on dyadic shells. In particular k=o(B^(1/9)/log(2B)^(2/9)) suffices. This is NOT asserted for the actual F. Persistent bias >=eta>0 forces k >= c_eta/delta_B whenever epsilon_k<=eta/4 on witnessing sufficiently large shells.

Suppose a deterministic two-party binary protocol receives row i and column j separately, shares fixed source calibration, communicates at most C bits, and returns a bounded complex predictor of F with normalized Frobenius error <=eta/4. The input pairs reaching a leaf form a rectangle (induct along transcript). If one designated party emits the output depending on its own input and transcript, the leaf contribution is a rank-one outer product with the other party's rectangle indicator; same if designated party is leaf-dependent. At most 2^C leaves imply rank<=2^C. Persistent bias therefore requires
    C >= (1/9) log_2 B - (2/9) log_2 log(2B) - O_(h,eta)(1).
This is within O(1) of the bit cost of sending the entire row index for this chosen H. It is a worst-case deterministic approximate-reconstruction lower bound, NOT a physical screen-area law or a bound on randomized, quantum or joint-input arbitrary circuits. A joint one-bit predictor sign(Re A_ij) has real pairing mean |Re A_ij|, which need not be small. Counting output alphabet alone is not enough; the location of the causal information matters. A physical observer/talisman interface must be independently shown to realize the protocol partition and its communication cost. Same-envelope changed-seed lock is a strong negative control: it preserves primary bank and binary register, has high matrix rank and near-unit signed return.

## TR-09. Concrete paid block dictionary for the actual winding (paper proof)

Use row depth t=iH+j with j=1,...,H. Write w mod b^((i+1)H)=s_i+b^(iH) v_i, 0<=s_i<b^(iH), 0<=v_i<b^H. Then
    F_ij=e(h[(v_i mod b^j)/b^j+s_i/b^(iH+j)]).
Discarding the inherited lower suffix costs average absolute phase error <=2 pi |h|/(H(b-1)) (and NOT zero pointwise). Approximate each length-H base-b word v_i by a dictionary of at most k length-H prototype words, with average digit Hamming fraction D_H. A changed digit at index l (least significant index zero) affects the quotient only at j>=l+1; its total absolute effect across j is <=(b-1) sum_(j>=l+1)b^(l-j)<=1. Telescoping across changed digits gives mean phase error <=2 pi |h| D_H. The prototype phase matrix has at most k distinct rows, rank<=k, bounded entries. Therefore
    |W_B(h)| <= sqrt(k delta_B)+2 pi |h| D_H+O_h(1/H+H/B).
This converts the screen proposal into a concrete approximate dictionary problem on the *literal* complementary word, retaining the distinguished numerator and all source information. If bias persists, every k=o(1/delta_B) dictionary incurs asymptotically a positive Hamming fraction (at least eta/(2 pi |h|) in liminf along a witnessing subsequence). No such compression theorem or converse normality claim is established. High rank may coexist with very small signed pairing, as the actual source diagnostics demonstrate. The next probe should exploit native retarded source/carry dynamics, not choose an observer that simply computes the joint sign.
