# OP-09–12 — Quantitative spectral budgets on the selected BBP observer

Use the exact #758 readouts Y_k=16^k P_k, I_k=Y_(k+1)-16Y_k, X_k=15Y_k+I_k. Inherited #758 DIAGONAL_DRIFT gives equidistribution of I_k modulo one, I_k=C0 k^(3/4)+C1+O(k^-1/4) with real C0!=0, and ||i_(k+1)-i_k||=O(k^-1/4). X tracks the original 15·16^k pi/16 orbit with o(1) circular error. Its limiting joint law with I is invariant under (x,i)->(16x,i), I Haar. The original source, actual chronological clock and literal zero seed are retained. #761 TS-06 supplies the selected scalar gate (compare the two paths 16X and 16X+10I); #759 is a read-only conditional-state donor. We establish new quantitative consequences but do not establish that gate.

Use b=16, e(t)=exp(2pi i t), and E(mu)=||Psi(mu-lambda)||². For any probability E(mu)<=1/6, since |hat mu(h)|<=1 and sum_h!=0 (2pi² h²)^-1=1/6. The sign convention of the Fourier coefficients is immaterial for squared norms; use positive exponents in the following scalar tests.

## OP-09. A total shear sum rule and a quantitative inverse modulus

For any limiting joint law of (X,I) with Haar I, let nu_c be the law of X+cI for c in Z, and g_h(i)=E[e(hX)|I=i], ||g_h||_2<=1. Then
    sum_(c in Z) E(nu_c) <= 1/6.                    (OP-1)
Indeed each h!=0 gives distinct integer modes ch, so Bessel bounds sum_c |int g_h(i)e(ch i)di|²<=1. Sum over h with the nonnegative summable Green weights. This bound does not require X to be stationary. It implies that the total budget for shears with energy >=epsilon is at most 1/(6 epsilon), and E(nu_c)->0 as |c|->infinity. It is an actual limiting property of every genuine BBP observer law under the inherited uniform innovation theorem, even if pi is nonnormal. It does NOT identify the unmodulated marginal as Haar.

Now impose the inherited conditional stationarity. Put J=||Psi(nu_0-nu_c)||², for fixed c!=0. This is also the limiting #761 scalar shuffle energy, since nu_0=Law(16X) and (16X,I) has the same law as (X,I). Push nu_0-nu_c forward by multiplication by b^r; conditional invariance gives nu_0-nu_(c b^r). By OP-07 the amplitude norm is at most b^r sqrt(J). For each integer R>=1, OP-1 supplies at least one r in [0,R) with E(nu_(c b^r))<=1/(6R). Therefore
    sqrt(E(nu_0)) <= b^(R-1) sqrt(J) + 1/sqrt(6R).  (OP-2)
In particular for J small and positive, choose R=max(1,floor(log(1/J)/(4 log b))). Then E(nu_0)=O_b(1/log(1/J)) as J->0. At J=0 send R->infinity. This is a global quantitative strengthening of the scalar rigidity theorem: the original entire Green energy is controlled by a single signed observable, with a logarithmic inverse modulus. Conversely an energy >=epsilon>0 requires a strictly positive J>= c_b exp(-C_b/epsilon), by choosing R>2/(3 epsilon) in OP-2 so that 1/sqrt(6R)<sqrt(epsilon)/2. It is not a coercive linear spectral gap. No uniform claim that this particular logarithmic modulus is optimal is made.

## OP-10. Genuine finite-source growing-shear saving

The inherited drift expansion gives a uniform finite character bound, including a growing frequency regime. For integer 0<|m|<=c1 B^1/4 (c1 sufficiently small depending on C0), 
    |B^-1 sum_(B<=k<2B) e(m I_k)|
      <= C ( |m| B^-1/4 + B^-3/4/|m| ).             (OP-3)
The pointwise error in replacing I by C0 k^(3/4)+C1 costs O(|m|B^-1/4). The main phase increments have one sign, monotone absolute sizes comparable to |m| B^-1/4 and are <=1/2 in this regime. The cotangent telescoping argument in DIAGONAL_DRIFT bounds the main sum by O(B^1/4/|m|); divide by B. Constants independent of the integer m in the stated range. This is not a claim of uniform cancellation for all frequencies.

Let nu_(B,c) be the empirical law of X_k+cI_k in the literal shell. For H,L>=1, HL<=c1 B^1/4, use the Gram row-sum bound for the L vectors e(-h c I_k), 1<=c<=L, on the uniform clock Hilbert space. For 0<|h|<=H, their off-diagonal correlations are bounded by eta=O(HL B^-1/4+B^-3/4) by OP-3. Test them against e(hX_k), of norm one. Then
    L^-1 sum_(c=1)^L |hat nu_(B,c)(h)|² <= 1/L+eta.
For |h|>H use the trivial bound one and sum the Green tail <=1/(pi² H). Thus
    L^-1 sum_(c=1)^L E(nu_(B,c))
        <= (1/6)(1/L+eta)+1/(pi² H).                (OP-4)
Choose H=L=floor(B^1/12) eventually. This gives an unconditional O(B^-1/12) average Green-energy bound for actual selected chronological data with a growing bank of INTEGER observation shears, without changing any seed. The distribution being averaged is the instrument choice, not the actual digit orbit. In a locked comparison X=0 the c=0 energy is 1/6 despite all nonzero shears of the limiting law being Haar. The average estimate cannot bound the exceptional selected c=0, nor show equality with c=10.

## OP-11. A paid finite inverse estimate for the genuine scalar shuffle

Define J_B=J(Law_B(b X),Law_B(b X+c I)) with c=10 in TS-06 (formally any fixed nonzero integer c works for the conditional mechanism). Set R>=1 with r<R and r+1<=B. From the exact projected recurrence X_(k+1)=b X_k+(I_(k+1)-I_k), let v_B=max_{B<=k<=2B+R} ||i_(k+1)-i_k||. Iterating gives
    ||X_(k+r+1)-b^(r+1) X_k|| <= v_B (b^(r+1)-1)/(b-1).
Shifting the sample r+1 positions pays OP-06's endpoint bound. The same shift replaces I_k by I_(k+r+1) at circular cost <=(r+1)v_B. Consequently the amplitude of nu_(B,0)-nu_(B,c b^r) differs from the b^r pushforward of the signed path measure defining J_B by at most
    e_(B,r) <= 2(r+1)/(sqrt(2)B)
         + sqrt(2 v_B (b^(r+1)-1)/(b-1))
         + sqrt(2 v_B [(b^(r+1)-1)/(b-1)+|c| b^r(r+1)]).
This follows by pairing actual clocks and using the atomic Hilbert transport bound, then the triangle inequality. Thus its norm is at most b^r sqrt(J_B)+e_(B,r).

For |h|<=H and the R shears c b^r, use the same Gram argument as OP-10, with eta=O(|c| H b^R B^-1/4+B^-3/4), provided |c| H b^R<=c1 B^1/4. The average E of those R shears is at most (1/6)(1/R+eta)+1/(pi² H). Selecting one of them gives
    sqrt(E(nu_(B,0))) <= b^(R-1) sqrt(J_B)+ max_(r<R) e_(B,r)
              + sqrt((1/6)(1/R+eta)+1/(pi² H)).     (OP-5)
Unlike a bare weak-limit argument this has a finite explicit error budget. For H=floor(B^1/16), 1<=R<=floor(log_b B/16), the character bound is O(B^-1/8); the transport error is O(sqrt(log B) B^-3/32+log B/B). With J_B small, choose R as the smaller of that maximum and max(1,floor(log(1/J_B)/(4 log b))); if J_B=0 use the maximum. If J_B->0 then R->infinity and E(nu_(B,0))->0. For example a genuine polynomial bound J_B=O(B^-delta) with delta>0 gives E(nu_(B,0))=O_delta(1/log B). A vanishing J_B remains the OPEN selected arithmetic obligation. No numerical extrapolation from the finite tests.

## OP-12. A necessary correction to the two-prime deletion idea

Prime-deletion traces concern the spectrum of an operator, not the actual signed probability amplitude. On the joint fixed space for A_2 and A_3, the ladder h=2^a3^b k, gcd(k,6)=1, has entries 2^-a3^-b psi_k, so total squared amplitude equals (1-2^-2)^-1(1-3^-2)^-1 times the squared primitive-root amplitude, i.e. factor 3/2. This follows directly from the two exact stationarity equations and unique prime decomposition. But we have neither of those separate real invariances established for the original base16 limit. Even when only A_16 invariance is known, deleting all 2- and 3-divisible modes could hide a persistent defect: Haar on the three-point subgroup of T is invariant under x->16x (indeed under x->2x), and every frequency coprime to six vanishes, while the frequency 3 is nonzero. It fails invariance under x->3x. Thus the normalization at 2 and 3 and the exact operator projections cannot themselves prove maximal shuffling. The proper proof needs the selected scalar commutator equality or another sufficient source bound. Preserve this hostile control.

Status: OP-09–11 mathematical deductions from the named actual source drift and finite orthogonality, with a genuine growing-shear average saving and quantitative selected inverse estimate; no selected J_B upper bound. OP-12 exact operator/countermodel. #759 conditional ternary-state theorem remains useful to subtract the predictable component as in TS-08; it does not yet control the residual. No claim of pi normality, R0/R1, RH or physical quantum evolution.
