# TS-06–08 — A single scalar shuffle, its reflected energy and the remaining source debt

This is a final refinement of TS-01/02, with #759 at fbd789f2f304a63a48b999a92e6991bf0cec1c5f (DILATED_CLOCKS, TWO_THREE_OBSERVER, TERNARY_STATE_OBSERVER) a read-only parallel donor. It uses the authentic #758 readouts and their unconditional Haar innovation. It does not assume ordinary tripling invariance of the real orbit.

## TS-06. Only a scalar comparison is required

Write x={15y+i}, S(y,i)=(16y+i,i), A(y,i)=(3y,i). Apply the SAME scalar linear readout L(y,i)=5y+11i to the two orders:
    L(SA(y,i))=16x;
    L(AS(y,i))=16x+10i.
All equalities are on the circle. For every limiting source law mu, the joint law of (X,I) is invariant under (X,I)->(16X,I), and I has Haar marginal, by #758. Thus the two scalar marginal laws of these paths are exactly the laws of X and X+10I. The following is a more economical test than requiring equality of the full joint path laws or of the additional j-bank in TS-02.

**Scalar theorem.** Under the two inherited hypotheses just stated, X is Haar if its law equals that of X+cI for ANY fixed nonzero integer c. Conversely for the actual #758 observer, normality implies product Haar by OBSERVER_INFORMATION, and hence equality of these scalar laws for every such c. In particular c=10 is supplied by the binary/ternary order comparison above.

Proof: disintegrate over the Haar innovation, and write g_h(i)=E[e(hX)|I=i], |g_h|<=1. The inherited invariance gives g_(16^r h)=g_h almost everywhere for integer r>=0, by testing against arbitrary functions of I. Equality of the scalar laws gives
    E e(hX) = E e(16^r h X)
             = E e(16^r h X+c16^r h I)
             = int g_h(i)e(c16^r h i) di.
For fixed h !=0 the frequencies on the right are distinct integers. By Bessel, their squared moduli sum to at most int|g_h|²<=1; alternatively use Riemann–Lebesgue. A constant nonzero coefficient would contradict this bound. Hence all nonzero Fourier coefficients of X vanish. This proof does not require positive entropy, joint ergodicity, or invariance under multiplication by 3 of X. It requires the specified actual scalar equality, which remains OPEN.

Consequently on genuine shells it suffices to prove
    Delta_B(h)= B^-1 sum_k [e(16h X_k)-e(h(16X_k+10I_k))] ->0
for every FIXED nonzero integer h. This is D_B(5h,11h) from TS-02 (j=0 only). Compactness and the scalar theorem give necessity and sufficiency for pi normality under the inherited #758 facts. This does not make the arithmetic bound automatic. The locked comparison X=0 with I Haar gives Delta(h)=1 for every nonzero h.

## TS-07. Finite quantitative cost and a single signed Bernoulli energy

The authentic recurrence implies exactly on unwrapped rationals
    X_(k+1)-16 X_k=I_(k+1)-I_k
where X_k=15Y_k+I_k. For a fixed integer R>=1 write v_B=max ||i_(k+1)-i_k|| for B<=k<=2B+R; v_B->0 by #758. For 0<=r<R set ell_r=10*16^r*h. Iterating the recurrence and shifting the sample costs
    |Delta_B(16^r h) - (W_B(h)-C_B(h,ell_r))|
       <= 4(r+1)/B
          +2pi[2|h|(16^(r+1)-1)/15+|ell_r|(r+1)] v_B,
where W_B(h)=mean e(hX_k) and C_B(h,l)=mean e(hX_k+l I_k).
Indeed the first term of Delta advances r+1 steps and the second does likewise while also replacing the old I by its shifted value. Both shell endpoint changes are charged. These are bounds in the circle metric, not estimates on the unwrapped winding.

Let epsilon_B be the maximum of these paid errors for r<R, and eta_B=max_(r!=s<R)|mean e((ell_r-ell_s)I_k)| (zero for R=1). By the Gram row-sum bound on the distinct innovation characters, as in TS-02,
    sum_(r<R) |C_B(h,ell_r)|² <=1+(R-1)eta_B.
It follows that
    |W_B(h)| <= max_(r<R)|Delta_B(16^r h)| + epsilon_B
                + sqrt((1+(R-1)eta_B)/R).
For each fixed R,h both epsilon_B and eta_B tend to zero. Thus a persistent witness of amplitude eps forces a scalar order difference of amplitude at least eps/2 somewhere in a finite bank of R>16/eps² radix translates, eventually on the witnessing shells; a further subsequence fixes the witnessing translate. This improves the earlier individual difference threshold (order eps³ in TS-02), at the expense of much larger fixed frequencies. There is no uniform claim for R growing with B.

There is also a single exact rational metric for the two scalar distributions. Let sigma_B be the signed difference of empirical laws of {16X_k} and {16X_k+10I_k}, with mass zero. Put b(t)=B_2({t}), and
    J_B=int int b(u-v) d sigma_B(u)d sigma_B(v)
        =sum_(h !=0)|Delta_B(h)|²/(2pi² h²)>=0.
This is the squared negative-Sobolev distance for the two signed empirical distributions. It is computed by three exact rational Bernoulli pair sums (two within-chart and one signed cross-chart), or by the one signed histogram. Absolute summability and the uniform bound |Delta_B|<=2 prove J_B->0 iff every fixed Delta_B(h)->0. Therefore J_B->0 on all shells iff pi is normal. The factor B_2(0)=1/6=-2 zeta(-1) supplies exactly the quadratic normalization studied in #758 BERNOULLI_GAPS and TS-04. This is an equivalent signed comparison, NOT an established upper bound. The focused finite probe validates the scalar identities and Bernoulli calculation; no empirical limit inferred.

## TS-08. Relation to the actual ternary-state observer in #759

The new #759 TERNARY_STATE_OBSERVER derives a uniform weighted innovation estimate conditional on the genuine ternary denominator depth, low-order normalized residue, CRT clock labels and specified windows of original raw states. Its DILATED_CLOCKS theorem provides sixteen independent innovation directions in the limit. These are valuable actual source constraints but they do not assert independence from the full real winding. In particular their order dilation k->dk is not our coordinate action A.

For example on the power-budget regime of that theorem take 3^r,M<=B^(1/4), window H<=floor(sqrt B), and let C denote the actual observed finite labels. For fixed h set Z_k=e(240hY_k), P_k=E[Z|C](k) with respect to uniform clock sampling. (Here P denotes a conditional predictor, not the moment approximant of #758.) The #759 bound implies mean P_k e(l I_k)=o(1) uniformly over bounded predictors for every fixed l!=0. In the scalar order difference both innovation frequencies 16h and 26h are nonzero. Hence
    Delta_B(h)=mean (Z_k-P_k)(e(16h I_k)-e(26h I_k))+o(1).
In particular its modulus is at most 2||Z-P||_(L² shell)+o(1). The part predictable from this growing local observer has actually been removed, with the conditional theorem paying its cancellation. An upper bound on the remaining signed residual, or a suitable stronger prediction approximation, would suffice. No such approximation follows from the proven uniformity of the local records. The locked control explicitly retains a residual capable of carrying the entire defect. This is a source-sensitive decomposition of the open scalar criterion; the residual remains unbounded here.

**Verdict:** TS-06/07 are mathematical deductions under the authenticated #758 limiting hypotheses; TS-08 imports the specified #759 conditional estimate, not its unproved selected tripling/collision targets. We recommend the scalar signed Bernoulli comparison or its fixed Fourier tests as a compact attack on the author's 2/3 shuffle hypothesis. The known finite-place shuffles and the Basel denominator do not prove this real order equality. No proof of TARGET PS, normality or RH.
