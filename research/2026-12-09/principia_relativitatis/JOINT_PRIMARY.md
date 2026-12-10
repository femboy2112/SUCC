# RV-04–06. Authentic quinary depth and all-sublinear joint 3–5 aperture

Use the literal four lanes at zero seed, R_n=15U_n, N=2B+1. The deepest ternary port is from #767 TC-01 (82174cf3f150e8eaec836903f58e944588ba87c1). The mixed-port theorem in #773 IFX-01 was a fixed-bank Weyl argument on a power-budget clock bank with a ternary-valuation restriction. Below is a different elementary completion/differencing argument for the genuine 3–5 pair. No claim of priority. The new result controls selected primary characters against clock-label predictors, not the whole selected real phase.

## RV-04. Exact 5-adic depth and orientation

For ANY integer N>=1 let A=floor(log_5(8N)), K=floor(8N/5^A) in {1,2,3,4}. The deepest possible denominator multiple has the form j*5^A, 1<=j<=K. If A is even, 5^A=1 mod8; if A odd, 5^A=5 mod8. Of j=1,2,3,4 only j=1 and j=4 have active lane addresses in either parity: the respective weights in U_N are 4 (even A) or -1 (odd A) at j=1, and -2 at j=4. Each available address really occurs by clock N. Modulo 5 the radix 16 is 1, so the earlier-clock multipliers are all 1. After clearing by 5^A, all lesser-depth terms vanish mod5. The normalized deepest contribution in either parity is 4 mod5 without j=4, and 4-2/4=1 mod5 with j=4. It never vanishes.

Thus v_5(U_N)=-A, v_5(R_N)=1-A, Q_5=5^(A-1). When Q_5>1, the actual normalized charge c_5= [5^(A-1) R_N]_(Q_5) satisfies c_5=2 mod5 if K<4 and 3 mod5 if K=4 (multiply by 3 after removing the 5 in 15). Q_5 is between (8N)/25 and (8N)/5, with strict lower inequality. Therefore both genuine Q_3,Q_5 are Theta(B) at N=2B+1. Exact streaming p-adic validation and separate reduced-Fraction checks cover all four top-multiple bands and both parities. No sampling or random numerator.

## RV-05. Uniform incomplete two-port cancellation

Write e(x)=exp(2pi i x). For p=3,5 and Q=p^a, a>=2, a unit c, the function f(t)=e(c[16^-t]_Q/Q) has period T=Q/p, orbit c(1+pZ) modulo Q, and zero mean. LTE gives ord_Q(16)=T. Its normalized cyclic autocorrelation at lag d equals zero unless p^(a-2) divides d, by the exact geometric sum over that coset. For d=l p^(a-2) it equals e_p(- (15/p)c l), where e_p(x)=exp(2pi i x/p), since 16=1+15 and binomial lifting gives 16^(-l p^(a-2))=1-(15/p) l p^(a-1) modulo Q. Thus normalized squared DFT magnitudes are p/T on the signed class m=-(15/p)c mod p, zero elsewhere, with the DFT sign convention exp(-2pi i mt/T). Unnormalized DFT magnitudes are <=sqrt Q. For a=0,1 the phase is constant (period one), so its unnormalized DFT has modulus 1.

Given two conductors Q_3,Q_5 (powers including 1), take any unit charges on the nontrivial ports. If at least one conductor is >=p^2 at its prime, the combined chirp f_3(t) f_5(t) has complete period T_3 T_5 with zero mean and maximum unnormalized DFT modulus <=sqrt(Q_3 Q_5). This follows from the coprime CRT periods and factorization of the character sums (the coordinate frequency is relabeled by a unit). Fourier inversion, removing complete periods and bounding the geometric progression sums, gives for any consecutive interval I
    |sum_I f_3 f_5| <= C sqrt(Q_3 Q_5) (1+log(Q_3 Q_5)).
Use T_3 T_5<=Q_3 Q_5, and sum the geometric bound min(T,1/(2||m/T||)) divided by T over m; the constant is absolute.

THEOREM. If Q_p<=C_0 B for p=3,5, and at least one port is nonconstant, uniformly in both charges, conductors and every interval of length <=B,
    |sum_I f_3 f_5| <<_(C_0) B^(5/6) log(2B).             (RV-INCOMPLETE)
If Q_3 Q_5<=B^(5/3), this is the preceding completion bound. Otherwise both conductors exceed B^(2/3)/C_0. Pick L=3^floor((2/3)log_3 B), H=floor(B^(1/3)), for sufficiently large B. Use a single averaged Cauchy/van der Corput step with shifts 0,L,...,(H-1)L on the zero-extended interval of length M=|I|+(H-1)L<=2B. It gives
    |sum_I f|^2 <= M [|I|/H + 2 sum_(1<=j<H) (H-j)/H^2 Re sum_(t,t+jL in I) f(t+jL) conj(f(t))].
Each derivative is again a two-port chirp with conductors
    Q'_p=p^max(0,a_p-1-v_p(jL)).
The 3-conductor is O_(C_0)(B^(1/3)); the 5-conductor is at most C_0 B and at least Q_5/(5j)>=B^(1/3)/(5 C_0), hence nonconstant for all sufficiently large B. (L is a pure power of 3.) Their product is O_(C_0)(B^(4/3)). The complete estimate therefore bounds each valid correlation by O_(C_0)(B^(2/3) log(2B)); an empty interval costs zero. The diagonal |I|/H has the same power without the logarithm. M<=2B proves the stronger large-product bound O_(C_0)(B^(5/6) sqrt(log(2B))). The low-product branch gives RV-INCOMPLETE. No selected interval is completed to a full-cycle average without the explicit Fourier cost. The auxiliary global shift need not preserve the later label J; it bounds a chronological autocorrelation BEFORE summing it over labels.

## RV-06. All-sublinear selected 3–5 clock projection

Fix nonzero h_3,h_5. Extract the literal two-port character
    A_35(t)=e(h_3 [c_3 16^-t]_(Q_3)/Q_3 + h_5 [c_5 16^-t]_(Q_5)/Q_5).
Use reduced conductors q_p=Q_p/p^min(e_p,v_p(h_p)), both Theta_(h)(B), and the corresponding actual unit charges. For a lag d, the autocorrelation conductors are q_(p,d)=p^max(0,log_p q_p-1-v_p(d)). Both would be constant only if d is divisible by (q_3/9)(q_5/25)=Theta_h(B^2) for sufficiently large B. This is impossible for 1<=d<B once B is sufficiently large. For smaller B the constant-lag contribution must be retained; exact finite probes include such cases.

For t mod J, J<=B/2, all nonempty cells have >=B/(2J) visits. Expand their squared sums, grouping every same-label pair by d=J,2J,...<B:
    ||Pi_J A_35||_2^2
      <= (2J/B^2)[B+2 sum_(d positive multiple of J<B) |sum_(t<=B-d) A_35(t+d) conj(A_35(t))|].
RV-INCOMPLETE and q_(p,d)<=C_0 B imply
    ||Pi_J A_35||_2^2 <= 2J/B+O_(h_3,h_5)(B^(-1/6)log(2B)).        (RV-JOINT)
This is uniform in J, including arbitrary v_3(J),v_5(J), odd J and high valuations; trivial bound one covers J>B/2. With K arbitrary contiguous macrointervals subdivided into the same residue classes, perform the same expansion on each interval of length m. For m<2J use trivial bound one <=2J/m; otherwise use RV-INCOMPLETE with the original global B. Weight by m/B and sum:
    ||Pi_(J,K) A_35||^2 <= 2JK/B+O_h(K B^(-1/6)log(2B)).
This does not require interval-length or depth hypotheses beyond the stated bound. In particular fixed K and ANY sublinear J work. One-port characters on either axis satisfy the DA-H argument at the corresponding prime: direct completion after lag reduction, and count resonant lags by v_p(d)>=a-2, give O_h(J/B+log B/sqrt B). Thus for every nonzero fixed integer pair (including axes) the selected conditional joint character power vanishes when J=o(B). Summing any fixed summable positive Fourier weights proves averaged conditional two-torus Green discrepancy convergence. If such a norm contains the full ternary-axis Green weights, the DA-03 atomic floor makes J=o(B) also necessary; this is a conditional law of these PORTS, not of the final real phase.

For h_3=h_5=h, MP-01's authenticated no-floor transport with bank {3,5} gives
    W_B(h)=mean_t A_35,h(t) F_35,h(t)+O_h(log B/B),
    F_35,h(t)=e(h w^({3,5})/16^t),
    W_B(h)=<conj(A_35,h),(I-Pi_J)F_35,h>
          + O_h(sqrt(J/B+B^(-1/6)log(2B))+log B/B).
All signs and actual complementary charges are retained; the new paid part is the joint 3–5 port's clock-predictable pairing at ALL sublinear periods. For the moment chart add only the inherited paid transport. No independence from the actual complement asserted.

Hostile control: with the same forcing, choose a seed r=m/7^j where 7^j>16^N B^2, m=ceil(-R_N 7^j/16^N). Then R'_N=R_N+16^N r lies in [0,B^-2), all 3/5 local fractional charges are preserved by integrality there, and all elapsed binary residues are preserved by divisibility at 2. The raw late shell is near the completed lock by the small forcing/tail bound. This is the #773 IF-04 construction with a different unretained prime; it may enlarge the denominator envelope. It refutes deriving the selected full cancellation merely from the new paid 3/5 clock component. RV-04–06 are paper deductions, exact finite checks and floating finite diagnostics recorded separately. The authentic signed complementary estimate is OPEN.
