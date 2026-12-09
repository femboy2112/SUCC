# Audit: sharper vertex norm and a quantitative raw thermal certificate

## 1. The proposed l1 sharpening is valid

Use the normalized finite Fourier convention c_r(nu)=16^(-1) sum_d v_r(d)e(-nu d/16), v_r(d)=e(hd/16^(r+1)). Parseval and Cauchy–Schwarz give

    ||c_r-delta_0||_1
      <=4 ||c_r-delta_0||_2
      =4 (16^(-1) sum_(d=0)^15 |v_r(d)-1|^2)^(1/2)
      <=120 pi |h| /16^(r+1).

The last inequality uses d<=15. Thus, since ||c_0||_1=1 exactly,

    ||C_(h,L)||_1
      <=product_(r=1)^(L-1)(1+120pi|h|16^(-r-1))
      <=exp(pi|h|/2).

This clean constant is correct. Keeping the exact mean square 16^(-1)sum d^2=155/2 instead yields the slightly stronger exp(pi sqrt(310)|h|/60), but exp(pi|h|/2) is simpler. Both are fixed-h constants, not uniform control when h grows without a paid budget.

## 2. Exact source centering and completed Weyl error

Let N=2B+1, beta_BBP=15pi/16, and R_N+T_N=16^N beta_BBP. The positive source tail satisfies

    0<T_N<=15/[(8N+1)(8N+2)]<=15/(8N+1)^2.

For an independent derivation: P(t)=4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4)<=15(1-t). Therefore g(n)=15 int_0^1 t^(8n-8)P(t)dt <=225/[(8n-7)(8n-6)], and summing 16^(-j)g(N+j) over j>=1 gives the displayed bound.

Use the actual R_N=a/q, q=QE, c=[a E^-1]_Q, u=[a Q^-1]_E, z=(a-cE-uQ)/q, w=[z+cQ^-1]_(16^B), P_t=[c16^-t]_Q/Q, x_t=[w]_(16^t)/16^t. In the E=1 case set u=0. Exactly, modulo one,

    P_t+x_t = (z+c/Q)/16^t,
    16^(N-t) beta_BBP = (z+c/Q+(u/E)+T_N)/16^t.

Hence no sign, conjugation, or extra centering is hidden in the source pairing A_h(t)F_h(t)=e(hP_t)e(hx_t). Let D_(B,h,L)=mean_t A_h(t)e(h x_t^(L)) equal the finite signed digit-diagram sum. Then

    |W_B(h)-D_(B,h,L)|
      <=2pi|h| [16^-L + ((u/E)+T_N)(1-16^-B)/(15B)]
      <=2pi|h| [16^-L + (1+T_N)/(15B)].          (NW)

Here W_B(h)=B^-1 sum_(n=B+1)^(2B)e(h16^n beta_BBP), exactly the completed shell used in CX-03. The index reversal t=N-n maps the two sets bijectively. The sharp transport term with u/E is available from the exact finite terminal data. Using 1+T_N is a uniform simplification. In particular the claimed bound in the parent's request is valid.

## 3. Raw thermal negativity: a finite two-sided certificate

Fix integer k>=1 and q_0 in (0,1). The inherited raw CX-06 state has

    Neg_B = sum_(d>=1) q_0^(d/2) |C_B^(k)(d)|,
    C_B^(k)(d)=B^-1 sum_(n=B+1)^(2B)e(d Delta^k R_n).

The actual source tail identity is

    Delta^k R_n = 15^k 16^n beta_BBP - Delta^k T_n.

Its positive-integral bound gives, for n>=B,

    |Delta^k T_n|<=eps_(B,k),
    eps_(B,k)=(15/8)(k+1)! B^(-k-2).

One can independently obtain this from T_n=15 int_0^1 t^(8n)P(t)/(16-t^8)dt, substituting z=t^8 and bounding P(t)<=15(1-t)<=15(1-z). It yields (15/8)Beta(n+1/8,k+2), then the displayed elementary upper bound. Consequently

    |C_B^(k)(d)-W_B(15^k d)|<=2pi d eps_(B,k).    (HC)

There is no new seed average and no independence assumption. The factors 15^k and d have distinct origins; the thermal weight remains q_0^(d/2), NOT q_0^(15^k d/2).

Let x=sqrt(q_0), D>=1 integer, use one digit cutoff L, and put

    nu_(B,L)=16^-L+(1+T_N)/(15B),
    S_D(x)=sum_(d=1)^D d x^d
          =x[1-(D+1)x^D+D x^(D+1)]/(1-x)^2,
    A_(B,k,L,D)=sum_(d=1)^D x^d |D_(B,15^k d,L)|,
    E_(B,k,L,D)=2pi S_D(x)[eps_(B,k)+15^k nu_(B,L)],
    R_D(x)=x^(D+1)/(1-x).

Combining (NW), (HC), the reverse triangle inequality for absolute values, and |C_B^(k)(d)|<=1 gives

    max(0,A_(B,k,L,D)-E_(B,k,L,D))
       <= Neg_B
       <= A_(B,k,L,D)+E_(B,k,L,D)+R_D(x).       (THERMAL-CERT)

This is a finite certificate for the RAW thermal negativity of the actual prepared family. It is not an attenuation estimate for an extra bath. Each D amplitude is the finite signed diagram sum with source frequency h_d=15^k d. The tail is exactly q_0^((D+1)/2)/(1-sqrt(q_0)); an upper bound q_0^(D/2)/(1-sqrt(q_0)) is valid but unnecessarily loose if retained indices are d=1,...,D.

One may use separate L_d and exact u/E in each frequency term; then simply sum the corresponding individual error bounds. For a single L, choose L>floor(log_16 D) if every retained finite diagram is required to contain a nonzero local digit charge. Since 15 is coprime to 16, v_16(15^k d)=v_16(d). A harmonic divisible by 16 has neutral newest vertices until r=v_16(d); the first charged digit is there. Do not incorrectly call its newest-digit charge nonzero. Keeping L smaller is still legal for the numerical inequality, but does not exhibit that charged vertex.

To deduce an asymptotic conclusion from selected diagram estimates: choose D to make R_D small; choose L large enough for the digit error at those FINITELY MANY frequencies; then let B grow. The finite coherent amplitudes A must actually be bounded on the literal source. Convergence of coefficients, a low number of diagram types, or a gauge average alone does not provide that estimate. The previous normality equivalence of raw Neg_B is inherited from CX-04/CX-06 and remains explicitly conditional on their scope.

## 4. Ward-TV smallness is sufficient, substantially stronger, and not equivalent

For a primitive newest-digit charge (16 does not divide h), the exact Ward defect identity yields

    |D_(B,h,L)|<=||mu-T_a mu||_variation/|1-e(ha/16)|.

The corresponding r-th-digit shift works at the first charged vertex if 16 divides h, provided L includes it. Small total variation of this signed-word defect would imply small D; the converse fails even for elementary finite laws.

Counterexample for h=1,L=1: let the primary mark A=1 and newest digit have probability 1/2 at 0 and 1/2 at 8. Then D=(1+e(1/2))/2=0, while shifting that law by one digit gives disjoint supports {0,8} and {1,9}, so ||mu-T_1 mu||_variation=2. This is a finite signed-measure control, not a claim about the literal source. It proves that the norm target is stronger than the single selected charged observable. Different charged diagrams can also cancel in the coherent weighted sum while their individual moments and Ward-TV defects remain large.

Thus retain the signed Ward pairing or the explicit selected diagram sum as the weakest target. Advertise Ward-TV decay only as a stronger sufficient lemma. Never describe it as equivalent to normality without an independent converse theorem.

## 5. Independent index/sign replay

`thermal_probe.py` reconstructed the actual Fraction recurrence through the required future k states at B=8,16,32, k=1,2, retained d=1,...,5, L=4,8 and q_0=1/4. It checked 147 inequalities/identities using 180-decimal mpmath evaluation, including the positive terminal tail, completed-shell reversal, the 15^k d harmonic conversion, and the two-sided thermal enclosure against a 40-mode partial sum (remaining geometric tail paid). No failed check; largest observed completed diagram error divided by its stated bound was below .266. This is a numerical calibration of signs/indices/constants, not a rigorous interval certificate. The uniform 1/B term is conservative and several small-B thermal upper bounds exceed the trivial pure-TFD maximum. Use the exact u/E correction or larger B for useful finite numerical bounds, and always allow the trivial cap sqrt(q_0)/(1-sqrt(q_0)).
