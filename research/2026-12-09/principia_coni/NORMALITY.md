# CNX-06–09 — critical zeta screen profile and the actual normality gate

## Setup

Use literal R_0=0, R_n=16 R_(n-1)+g(n) with four signed lanes (parent #811, #809); beta=15pi/16, completed phase y_n={16^n beta}. All integer B->infinity unless otherwise stated; dyadic shells suffice for the final normality criterion. For finite complex tape f_t, 1<=t<=B, |f_t|<=1, define empirical inner product/mean with weight 1/B. Write P_(B,m) for conditional expectation given t mod m on this finite window. It is NOT the profinite Haar projector from ZETA.md: unequal cell sizes mean its products need not satisfy gcd composition. For m>=B it is identity. Define
    C_B(m;f)=||P_(B,m)f||_2^2,
    A_B(c;f)=sum_(m>=1)m^-s C_B(m;f)/zeta(s),
    s=1+c/log B, T_B(c)=sum_(m>=B)m^-s/zeta(s).
The universal singleton term is T_B(c)||f||_2^2; the nonnegative residual is D_B=A_B-T_B||f||^2. By CNX-05 T_B->e^-c. Also D_B >=(1-T_B)|mean f|^2, because conditional projection retains the constant.

## CNX-06. Elementary rational-mode screen asymptotic (paper proof)

For reduced rational frequency a/d mod1 set
    F_B(a/d)=B^-1 sum_t f_t e(-at/d), R_B(d)=sum_(a mod d,gcd(a,d)=1)|F_B(a/d)|^2.
For d=1 include frequency zero. If m<B, elementary cyclic Parseval on residue sums S_r=sum_(t=r mod m) f_t gives
    P_B(m)=m/B^2 sum_r |S_r|^2 = sum_(d|m) R_B(d).
The actual projection norm is C_B(m)=B^-1 sum_r |S_r|^2/n_r, with n_r the cell sizes. Since |m n_r/B-1|<=m/B, 
    |P_B(m)-C_B(m)|<= (m/B) C_B(m) <=m/B.
Thus the entire weighted discrepancy for m<B is O(1/log B): sum m^(1-s)/(B zeta(s)) <=1/zeta(s). Or, on a truncated range m<=J, the error is <=J/B.

Elementary spacing lemma: for all D>=2,
    sum_(d<=D) R_B(d) <= (1+C D^2 log(2D)/B)||f||_2^2.
Proof: normalized Fourier columns for distinct reduced rational frequencies of denominator <=D have Gram entries at most min(1,1/(2B||theta-psi||_T)) off the diagonal, by summing a geometric series. Distinct circular frequencies are spaced at least 1/D^2. At most two directions of nearest points, the kth distance is at least a constant times k/D^2, and there are at most O(D^2) columns. The absolute off-diagonal row sum is at most C D^2 log(2D)/B. The Gram operator norm is bounded by the largest absolute row sum (Hermitian); the analysis operator has squared norm equal to that Gram norm. This proves the displayed inequality. It is an elementary large-sieve-type bound with a logarithmic loss, sufficient here. No prime equidistribution input or unknown BBP estimate.

For any fixed c>0 and integer D>=2,
    limsup_(B->infty) | D_B(c;f) - (1-e^-c) sum_(d<=D) R_B(d)/d | <= C/D.    (CNX-PROFILE)
This holds uniformly over choices of bounded tapes f=f_B (absolute constant C, or any larger constant independent of B and D). To prove, first fix 0<epsilon<1, J=floor(B^(1-epsilon)), and discard m in (J,B), whose total weight tends to e^(-c(1-epsilon))-e^-c and costs at most that mass. Replace C with P at cost J/B. Group the weighted sum by divisors:
    sum_(m<=J) m^-s P_B(m)/zeta(s)
      =sum_(d<=J) R_B(d) [d^-s/zeta(s) sum_(k<=J/d)k^-s].
The bracket is <=1/d for s>1. For fixed d it tends to (1-e^(-c(1-epsilon)))/d by CNX-05 integral comparison. The tail d>D is at most C/D+O(J log(2J)/B) by dyadic grouping and the spacing bound: on [L,2L] multiply that bound by 1/L, sum geometric 1/L and L log(2L)/B. For fixed D the low-frequency sum is bounded by 1+o(1), so replacing the coefficient with (1-e^-c) costs at most the discarded tail limit. Now let B grow, then epsilon decrease to zero. This order of limits proves the uniform limsup estimate, not an interchange of unproved infinite sums.

Consequence: A_B(c;f)-T_B||f||^2 ->0 iff all fixed rational frequency coefficients F_B(a/d)->0. Sufficiency follows from CNX-PROFILE letting D grow after B. Necessity also follows directly from the nonnegative divisor grouping for m<B and |C-P| weighted O(1/log B), since every fixed d gets strictly positive limiting weight (1-e^-c)/d. In particular for unit tape and fixed c the universal minimum asymptotic profile is e^-c. A zero mean alone does NOT suffice for general tapes: f_t=(-1)^t has R_B(2)=1 and R_B(1)->0, giving profile e^-c+(1-e^-c)/2 (other fixed rational frequencies vanish). This is a calibration control for incorrectly testing just the DC mode of an arbitrary screen. Constant tape gives exactly one. All formulas are on empirical finite clock space, no Haar averaging of the selected source.

## CNX-07. Critical Green profile is equivalent to base-16 pi normality (paper proof; no decay assumption)

For fixed nonzero integer h use the selected unit tape f_t=e(h y_(N-t)), N=2B+1, 1<=t<=B. Define the finite screen Green energy
    G_B(c)=sum_(h!=0) [1/(2 pi^2 h^2)] A_B(c; f_h).
The weights sum to 1/6. Equivalently it averages the circle inverse-Hamiltonian discrepancy of the conditional phase law in each residue cell, including its self-pair diagonal. By the singleton term
    G_B(c)>=T_B(c)/6.
For ANY fixed c>0,
    pi is normal in base 16  iff  G_B(c) -> e^-c/6.                      (CNX-NORMAL)
The statement holds through all integer shells, or equivalently through dyadic shells with the same fixed c.

Proof of forward direction: normality of beta gives Haar empirical limits of y_n under T:x->16x mod1. On the B-shell these limits are still Haar (subtract two prefix sums of length B and 2B). For any fixed m, take a joint subsequence of the m progression empirical laws; each sublimit is T^m-invariant by the two endpoints, and their equal-weight mixture is Haar. Positivity implies every one is absolutely continuous w.r.t. Haar. A T^m-invariant absolutely continuous probability equals Haar: Fourier coefficients at h and 16^(jm)h agree and tend to zero by Riemann-Lebesgue for nonzero h. Thus each progression law tends to Haar, so every fixed rational temporal Fourier coefficient of f_h tends to zero (linear combination of the residue-cell means). Time reversal t=N-n only changes the order and phase label, not the conclusion. CNX-PROFILE gives A_B(c;f_h)->e^-c for every fixed h; summable domination gives CNX-NORMAL. This argument does not require uniform distribution in a growing modulus.

Conversely all residuals are nonnegative, and G_B-T_B/6 >= (1-T_B)|mean f_h|^2/(2pi^2 h^2) for each fixed h!=0. If the Green limit equals e^-c/6, every such mean vanishes. The Weyl criterion gives Haar on the completed shells; dyadic shell-to-prefix summation (discard a fixed early fraction, then let the number of last shells grow) gives normality. Normality of beta and pi are equivalent: a radix shift does not affect empirical Haar limits, integer multiplication by 15 commutes with the radix map and preserves Haar. Conversely if the 15-multiple has Haar empirical law, every invariant sublimit of the original law pushes forward to Haar under the finite covering multiplication by 15. Null sets lift/push to null sets, so each original sublimit is absolutely continuous and therefore Haar by the same Fourier argument. This is the inherited fixed-rational scaling firewall. No claim that the observed finite profile proves its asymptotic limit.

## CNX-08. Literal source transport, prime aperture, and paid signed residual

Use the actual grouped CRT vertex HO-08/#808: N=2B+1, R_N=A/q in lowest terms, Q=3^v3(q)5^v5(q), E=q/Q, c_Q=[A E^-1]_Q, u=[A Q^-1]_E, z=(A-c_Q E-u Q)/q, w=[z+c_Q Q^-1]_(16^B). Put P(t)=[c_Q 16^-t]_Q/Q, F(t)=[w]_(16^t)/16^t and Z(t)={P(t)+F(t)}. The exact transport is
    y_(N-t)=Z(t)+(u/E+T_N)16^-t mod1,
where T_N=16^N beta-R_N is the authentic positive tail bounded in #808. For every h, mean_t |e(hy)-e(hZ)| <= min(2,C|h|/B). Since conditional expectation contracts L1 and unit-bounded functions,
    |C_B(m;e(hy))-C_B(m;e(hZ))|<=2 mean|e(hy)-e(hZ)|,
uniformly in m. Sum the Green weights using sum_(h<=B)1/h=O(log B) and sum_(h>B)1/h^2=O(1/B). Hence G_B(c) changes by at most O(log B/B) under this EXACT grouped-source replacement. The criterion can be evaluated on literal rational numbers with no floating trigonometry: Bernoulli B2({x-y})={x-y}^2-{x-y}+1/6 equals sum_(h!=0)e(h(x-y))/(2pi^2 h^2). In a cell with k points x_i, its Green energy is k^-2 sum_(i,j)B2({x_i-x_j}); weighted over empirical cells. The singleton value is exactly 1/6. The replay uses common rational denominators, sorted pair-sum formulas and a direct pair oracle.

Let A_h=e(hP), F_h=e(hF). Inherited RV-06/HO-TWO bounds C_B(m;A_h)<=min(1,2m/B+O_h(B^-1/6 log B)) uniformly for m<=B/2 on the actual 3/5 bank. Truncate at m<=B^(1-epsilon), integrate this bound over the zeta weights, and let epsilon->0 as before. Hence for every fixed h!=0,
    D_B(c;A_h)->0,   A_B(c;A_h)->e^-c.
The primary sector satisfies the critical profile unconditionally. This does NOT imply the same for A_h F_h.

For each m, orthogonality in the finite empirical space gives the exact signed bilinear identity
    mean A_h F_h=mean (P_(B,m) A_h)(P_(B,m) F_h)
                +mean ((I-P_(B,m))A_h)((I-P_(B,m))F_h).
(No conjugate was silently inserted: conditional expectation commutes with conjugation and both mixed terms vanish.) Average over m<B with conditional weights m^-s/sum_(j<B)j^-s. The predictable first term is at most sqrt(D_B(c;A_h)/(1-T_B)), which tends to zero by the primary bound and Cauchy-Schwarz. The other term is exactly the remaining charged cross-correlation with vanishing paid error, plus the O_h(1/B) terminal transport to the selected Weyl mean. This is the zeta-aperture version of the actual signed carry defect. Its decay remains OPEN. In particular it must not be replaced by independent reference laws for the two arms.

Hostile comparison from #808: keep terminal Q charge c_Q and replace the complementary word by w*= [c_Q Q^-1]_(16^B). Then P(t)+F*(t)=c_Q/(Q16^t) mod1; the signed mean tends to one for every fixed h, despite the identical primary. It can be realized as a shell-dependent same-forcing dyadic seed change as proved in #808; it does NOT retain the literal zero origin or every binary record. F*_h is L1-close on average to conjugate(A_h) by O_h(1/B), so its marginal critical profile also tends to e^-c. The joint profile tends to 1 (Green 1/6), not the normality floor. Thus even if both marginal screens are complete in the critical sense the signed coupling can survive. This is the load-bearing distinction for the proof.

## CNX-09. Topological completion versus measured normality (paper counterexample)

The graph of an arbitrary digit tape over the clock can be dense in Zhat x {0,...,15}^N, while its digits have limiting zero frequency one. Construct it by enumerating every triple (m,r,finite digit word w) infinitely often. Start with the all-zero tape. At stage i insert w on a fresh disjoint interval starting at n_i= r mod m, chosen arbitrarily far beyond previous intervals so that n_i >= i^2 times the total inserted length through stage i. Choose the positions increasing. Such choices exist in each residue progression. For all N between insertions, the number of possibly nonzero digits through N divided by N tends to zero: inside the latest interval use its total-length bound at n_i, outside it use the same bound until the next start. Nevertheless every product basic cylinder (clock residue mod m and prescribed initial word of the shift) is hit infinitely often. Thus every finite question in that topology is reachable and the graph has the full product closure; empirical law is not Haar on the digit coordinate. This explicit countermodel is not a BBP zero-seed history. It refutes the universal inference from accessible/topological knowledge completion or a cofinal walk to statistical normality.

Verdict: the completed observer corresponds to a limiting ability to distinguish states, while normality is a measured statement about relative frequencies along the particular causal walk. Zeta weights and causal geometry give calibrated observation instruments; they do not replace the native signed interaction. The best next target is an authenticated map from the retained present screen (including past orientation and actual carry history) to the selected cross residual in CNX-08, with a bound that beats the matched-primary lock. No generic covariance, zeta reference ensemble or source identification proves that bound.
