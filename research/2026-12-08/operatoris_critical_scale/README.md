# PRINCIPIA OPERATORIS II — critical scales and the delayed spectral sieve

Research-only child of #763 at d700658e9ead34756a8e7f0c380581398c8f5062. Main XXVII a050f794e65363fd52d619068240e853390bd98a; #762 at 60420c6e6c7076b49ab9d637b516035a3adc39fb is a read-only sibling. Parent #761 and its authentic #758 and #759 donors are inherited. No modification of the original four lanes (1,4,5,6), signs (4,-2,-1,-1), literal zero seed, source passports, proof frontier or existing tests. All theorem status labels below mean paper deductions under the named premises, not independent referee or formal proof. The actual selected scalar discrepancy, TARGET PS, R0/R1, pi normality and RH remain OPEN.

## Why this packet

The author distinguishes a realized computational state from its scalar label, and asks whether reflected evaluations can agree when their observations are transported, and whether an apparently lower-dimensional local observer loses information by crossing a spectral resolution boundary. #763 proves parity-state equivalence on the invariant algebra, theta reflection, and noncommuting prime projection/finite part. #762 supplies a positive reflected heat experiment on the actual signed source. Neither should be repeated as a purported new normality result.

The new objects here are (i) a continuous family of prime-projection/heat critical paths, (ii) a sharp mesoscopic rank transition in the genuine rational innovation tape, (iii) a conditional extension over authentic ternary observations, and (iv) a delayed large sieve with a sharp universal B^(1/4) lookaround threshold. The latter gives a new selected arithmetic matching target with an explicit exceptional-count budget. There is no claimed upper bound on the original selected mode.

## CS-01 — The same unit state can retain an arbitrary positive spectral moment surplus

Let N|n>=n|n> on the positive sector, Q_P the projector retaining 1 and positive integers with all prime factors >P. Its ordinary inverse-square trace at P=1 is zeta(2); the full unit-circle inverse rotor has trace 1/6=-2 zeta(-1), as in OP-01/02. These are not ordinary negative-order probability weights. Define the positive trace-one diagonal operator rho_(P,t)=Q_P exp(-tN)/Tr(Q_P exp(-tN)), for t>0. For fixed r>0, c real, put
    a_P=(r+1) log P-2 log log P+c,  t_P=a_P/P.
For P large a_P>0. For every fixed u>=0,
    Tr(Q_P N^u exp(-t_P N)) - exp(-t_P)
       ~ [exp(-c)/(r+1)] P^(u-r).
In particular rho_(P,t_P) converges in trace norm to |1><1|, yet Tr(N^r rho_(P,t_P)) -> 1+exp(-c)/(r+1). Lower positive orders tend to 1; higher ones diverge. Every prescribed positive surplus at a given positive order is attained by some c. For the oriented sector |−1> use the parity-transported |N| and the identical proof.

Proof. A composite surviving Q_P is greater than P^2. Its total weighted heat contribution is bounded by the corresponding integer tail, exponentially negligible relative to any fixed power of P. For primes in (P,2P], write the sum as a Stieltjes integral against pi_prime(x)=Li(x)+O(x exp(-d sqrt(log x))) with d>0, the classical quantitative prime number theorem. Integration by parts bounds the error by O(P^(u+1) exp(-a_P) exp(-d' sqrt(log P))) (also allow a harmless factor 1+a_P). This is little-o of the main term. The prime tail beyond 2P is bounded by the integer tail O(P^(u+1) exp(-2a_P)/a_P), negligible relative to the main integral since log(P) exp(-a_P)->0. In the main integral substitute x=P(1+v/a_P). Dominated convergence, with exponential domination times a fixed polynomial in v, yields
    int_P^(2P) x^u exp(-t_P x)/log x dx
       ~ P^(u+1) exp(-a_P)/(a_P log P).
Substitution gives the asserted formula. The trace norm distance to the unit ket is twice the surviving mass outside 1, O(P^(-r)), while the normalized r-th moment has the finite nonunit limit. The state convergence alone therefore does not imply moment convergence. Uniform integrability of N^r in the states suffices, by bounded truncation; here it fails at exactly the selected order. This is a real positive observation, not identification of a finite part with a probability. It is compatible with OP-04's separate noncommutation of meromorphic finite parts. Countermodel to transport of unbounded moments by trace-norm convergence: the theorem itself. Opposite orientation remains distinguishable by a fixed directed sensor. No new zeta functional equation, nor implication about pi digits.

Reference: de la Vallee Poussin quantitative PNT, https://encyclopediaofmath.org/wiki/De_la_Vall%C3%A9e-Poussin_theorem ; K. Kedlaya, Analytic number theory, Ch. 8, https://kskedlaya.org/ant/chapter-8.html . Finite heat sums in probe.py are FLOAT diagnostics, not PNT proofs.

## CS-02 — A vacuum-inclusive state preserves the missing energy scale

For a finite signed circle measure sigma of total mass zero, define the Green amplitude Psi_h=sigmahat(h)/(sqrt(2) pi |h|), h!=0. J=||Psi||^2 is OP-05. For sigma=mu-nu with probability marginals, J<=1/2 by Jensen over independent pairs and the exact point-pair squared distance 2d(1-d). Introduce an extra orthogonal vacuum ket |v> and define
    R_sigma=(1-2J)|v><v| + 2 |Psi><Psi|.
This is positive trace one; its trace distance in the norm convention (not half-norm) from the vacuum is exactly 4J, since the two blocks are orthogonal. For the difference from Haar, E<=1/6 by the inverse-rotor trace, so the sharper calibration R_mu=(1-6E)|v><v|+6|Psi(mu-Haar)><Psi(mu-Haar)| has norm distance 12E. This explicitly turns the original signed scalar gate into a trace-norm state convergence criterion with no physical measurement assumption. For every nonzero sigma, conditioning on the nonvacuum sector alone normalizes away J: sigma and a sigma, 0<a<1, have the same normalized pure state, and different J. Such scalings are realizable by mixing each marginal with the same Haar component. Therefore equality of conditional realized kets cannot pay an energy bound. For the selected #761 path use the literal sigma_B; its convergence to the vacuum is exactly normality, not known. This calibration differs from #762's fixed diagonal preparation and success operator; both are legitimate, and neither makes the source-selected outcome vanish.

## CS-03 — Sharp mesoscopic innovation rank

Use the exact #758 rational registers P_k=P_(0,k), Y_k=16^k P_k, I_k=Y_(k+1)-16Y_k, X_k=15Y_k+I_k. All calculations use the authentic moment germ; X_k tracks 15*16^k*pi/16 modulo one. For p=15/16, set
    C=Gamma(1/8)^2 p^(7/4)/30,
    D=-13 C/192-Gamma(5/8)^2 p^(3/4)/120,
    E=-Gamma(3/4)^2 p^(1/2)/120.
The single-lane relative expansion and remainder in #758 DIAGONAL_DRIFT, applied also to lane z=3/4, give
    e_k=16^k(pi/16-P_k)
       = C k^(3/4)-pi/64+D k^(-1/4)+E k^(-1/2)+O(k^(-1)).
Indeed the omitted first correction to the z=1/2 constant is O(k^-1); the next omitted z=1/8 and 5/8 terms are O(k^-5/4); the next z=3/4 term is O(k^-3/2). This uses the fixed-lane expansion with O_z(k^-2) relative remainder from the donor, not differentiation of an unspecified big-O. Consequently
    I_k=F(k)+O(k^-1),
    F(x)=A x^(3/4)+b+f x^(-1/4)+g x^(-1/2),
    A=15 C, b=-15 pi/64, f=15D-3C/4, g=15E.
These constants are determined by the original four signed lane labels.

Fix integer d>=0, 0<alpha<1, lambda>0, integers H_B~lambda B^alpha. Sample the shell B<=k<2B and read L_j=Delta_(H_B)^j I_k, j=0,...,d, on the circle, retaining t=k/B as a macroscopic clock. Define beta_j=3/4-j(1-alpha). The joint weak limit of (t,L_0,...,L_d) exists and is:
  * t uniform on [1,2];
  * all coordinates with beta_j>0 are jointly independent Haar, independent of t;
  * if beta_j=0, its value is {A (3/4)_(falling j) lambda^j t^(3/4-j)};
  * if beta_j<0, its value is zero.
There is at most one critical j. The triangular integer map from I_k,I_(k+H),...,I_(k+dH) to differences L_j has determinant 1, so the theorem also describes the original delayed sensor bank. The critical exponent for acquiring a new j-th independent spectral direction is alpha=1-3/(4j), j>=1. In particular the first three thresholds are 1/4,5/8,3/4. At equality there is a deterministic profile rather than Haar. For alpha>1-3/(4d), all d+1 delayed phases are jointly independent Haar. No assumption on pi normality.

Proof. A finite difference of the leading smooth power is its j-fold integral of the j-th derivative; uniformly for t in [1,2],
    Delta_H^j (A k^(3/4)) =
      A (3/4)_(falling j) H^j k^(3/4-j) (1+O_d(H/B)).
For j>=1 the constant b disappears, and the lower-order terms and original pointwise errors cost O_d(B^-1/4), or less. For j=0 retain the harmless constant. This proves the critical and vanishing limits uniformly. For an integer character of the diverging coordinates, let r be the least index with nonzero coefficient. Derivatives of orders 1 and 2 of the corresponding smooth leading phase have constant signs and sizes comparable to B^(beta_r-1) and B^(beta_r-2). Higher-index differences are smaller by powers of H/B, so no leading cancellation is possible. The first derivative is monotone, tends to zero, and B times its magnitude diverges. Cotangent telescoping (or the elementary first-derivative exponential-sum estimate) gives O(B^-beta_r) for the normalized sum on every macroscopic subinterval. Lower smooth terms can be discarded with uniform o(1) phase error. Weyl uniqueness on torus characters with interval tests gives joint Haar and independence of t. The claimed deterministic coordinates follow by uniform convergence. This is a proved resolution-dependent change of effective observation rank, not a change of physical dimension or quantum law.

Hostile control: fixed H gives all nonzero differences tending to zero while each single innovation is Haar. Conversely growing H below B^(1/4) retains the same phase asymptotically, so pretending the first two phases independent is refuted. Test at critical profiles, including the signed second derivative, instead of merely sampling marginal histograms.

## CS-04 — The rank law survives a growing authentic ternary sensor

In #759 TERNARY_STATE_OBSERVER let D_k denote the reduced ternary denominator depth of U_k, W_s(k)=3^D_k U_k mod 3^s; reveal these and k mod M. The donor's sparse-address proof partitions the shell into O(3^s) intervals; on each, the entire readout is determined by k mod Q=lcm(M,3^(s-1)). Retain its hypotheses s+1<=floor(log_3(8B)), M3^(s+1)<=B/2. For a fixed nonzero character of the diverging coordinates of CS-03 with least index r, beta=beta_r>0, let Z_k denote its value. Uniformly for any bounded |a|<=1 of these actual labels,
    |B^-1 sum a(D_k,W_s(k),k mod M) Z_k|
       << B^-1/4 + Q B^(beta/2-1) + 3^s B^(-beta/2).
The same bound allows restriction to a macroscopic subinterval. Proof: discard the lower-order pointwise terms at O(B^-1/4). On each sparse interval and progression, the smooth phase has second derivative in progression coordinate comparable in magnitude to Q^2 B^(beta-2). The second-derivative exponential-sum estimate bounds a length L piece by O(L Q B^(beta/2-1)+ B^(1-beta/2)/Q). Sum over at most Q*O(3^s) pieces with total length B, normalize by B. If the derivative parameter is >=1 use the trivial bound. This is the same method as the donor, now with the actual derivative order and resolution exponent beta of the new lag character. A simultaneous authentic ternary state window of radius H_obs<=B/2 adds O(3^s(H_obs+1)/B) for sparse boundaries by the donor. Thus the diverging directions are independent of every fixed ternary readout in the weak limit, with growing budgets 3^s<<B^(beta/2) and Q<<B^(1-beta/2) in the little-o sense. Critical profiles must not be treated as independent Haar. None of these estimates bounds an arbitrary selected real winding: the conditional projection removes only the part predictable from these labels, not the residual. Refutation opportunity: search for a source clock/valuation label outside the sparse-address hypotheses that predicts one of these paid characters. It is not a contradiction to exhibit prediction using the entire exact order or real phase.

Reference: Graham and Kolesnik, Van der Corput's Method of Exponential Sums, Theorem 2.2, and the proof of #759 TERNARY_STATE_OBSERVER. The conditional labels are the original U, not an ensemble of numerators.

## CS-05 — Delayed large sieve, source-uniform and sharp resolution threshold

For every integer B large and 1<=L<=B, every arbitrary sequence of circle points x_k on B<=k<2B (including the authentic X or 16X), and fixed nonzero integer c, define
    nu_(B,j)= B^-1 sum_(k=B)^(2B-1) delta_(x_k+c I_(k+j)),  0<=j<L,
    E(mu)=sum_(h!=0) |muhat(h)|^2/(2 pi^2 h^2).
Then
    (1/L) sum_(j<L) E(nu_(B,j)) <<_c B^(1/4)/L.          (CS-SIEVE)
In particular the entire length-B bank averages O(B^-3/4), and EVERY delay bank starting at zero with L/B^(1/4)->infinity has vanishing mean energy, uniformly in the input sequence. The bound is unconditional on the actual I tape, not on the unknown selected X distribution. The single selected j=0 may remain bad. This is a different bank from OP-10's integer shear coefficients or #759's order dilations.

Proof. Use e(x)=exp(2 pi i x). For integer h>=1 replace I by F from CS-03. For arbitrary |Z_k|<=1 define a_j=B^-1 sum Z_k e(hc F(k+j)). A Gram row-sum estimate for the test vectors indexed by j bounds sum |a_j|^2 by their Gram operator norm. For low h<=c0 B^(1/4), with c0 sufficiently small for fixed c, smooth the clock weight: choose nonnegative C-infinity w supported in (1/2,5/2) with w>=1 on [1,2]. Extend Z by zero, use normalized Hilbert weight w(k/B)/B, and test vector Z_k/w(k/B) on the shell. It has norm <=1; its inner products are exactly the unsmoothed a_j (up to complex conjugation convention).

For j!=l, delta=|j-l|, the phase f_(j,l)(x)=hc(F(x+j)-F(x+l)) on the enlarged support has |f'| comparable to |h| delta B^-5/4, monotone, at most 1/2, and derivatives of order v=2,3 bounded by O(|h| delta B^(-1/4-v)). Poisson summation expresses the weighted Gram entry as the sum over m in Z of integrals in t=x/B with phase f_(j,l)(Bt)-mBt. The m=0 term, by two integrations by parts when T=|h|delta B^-1/4>=1 (otherwise the trivial bound), is O((1+T)^-2). Here the phase derivative is comparable to T and its next two derivatives are O(T); the smooth amplitude vanishes at its endpoints. The m!=0 phase derivative has magnitude >=B|m|/2, and the same two integrations bound it by O(B^-2 m^-2). Sum over m. The diagonal is O(1). Summing the squared-decay kernel over delta yields row norm
    O(1+B^(1/4)/h+L/B^2).
Thus sum |a_j|^2 << 1+B^(1/4)/h for the low frequencies, with no logarithmic loss. Smoothing the Gram, not the original data, is essential to this sharp count.

For h>c0 B^(1/4), use the unweighted Gram on the original shell. Its offdiagonal phase has |f''| comparable to h delta B^-9/4, since F''' has constant sign and size B^-9/4. The second-derivative bound gives entry
    O(sqrt(h delta) B^-9/8 + B^(1/8)/sqrt(h delta)).
Consequently average_j |a_j|^2 is bounded by
    O(1/L + sqrt(h L) B^-9/8 + B^(1/8)/sqrt(h L)).
Both row bounds are uniform for arbitrary Z, in particular Z_k=e(h x_k). Replacing F by I costs at most O_c(h/B) in each coefficient; bounding the square by twice each square adds O_c(h^2/B^2) per coefficient. Let K=floor(B^(3/4)). Sum all bounds with h^-2 over 1<=h<=K, and bound higher harmonics trivially by O(1/K). The low-frequency contribution is O(B^(1/4)/L). The high-frequency offdiagonal terms sum to O(sqrt(L) B^-5/4 + B^-1/4/sqrt(L)), both <= O(B^(1/4)/L) for L<=B. The other terms contribute O(1/L+K/B^2+1/K) and are absorbed. Negative h double the bounds. This proves CS-SIEVE.

Sharpness of scale: on the very same innovation tape choose hostile input x_k=-c I_k, not the authenticated X. If L=o(B^(1/4)), then all x_k+c I_(k+j) tend uniformly to zero modulo one because the smooth F derivative is O(B^-1/4) and the residual is O(B^-1). Their mean energy tends to 1/6, the maximum. For L<=small_constant*B^(1/4) the displacements stay in a sufficiently short fixed arc and the first mode remains bounded away from zero. Hence the scale B^(1/4) cannot be improved in a uniform result for arbitrary inputs. The separate lock x_k=0 shows why the vanishing delayed average does not entail ordinary Haar; its unmodulated energy remains 1/6. Both controls leave the source I unchanged but replace the selected ordinary input.

## CS-06 — A many-delay matching target for the literal source

For the original zero-seeded moment source take x_k=16X_k, c=10, mu_B=law_B(x_k), and nu_(B,j) as in CS-05. Let L_B<=B and L_B/B^(1/4)->infinity, e.g. floor(B^(1/2)). Define the exact rational signed Green statistic
    J_B(j)=J(mu_B-nu_(B,j)).
The j=0 statistic is exactly #761's scalar shuffle. All J_B(j) are evaluable via the sorted cumulative field (OP-06), with no alteration of source or weights. Put M_B(eps)=#{0<=j<L_B: J_B(j)<=eps}, eps>0. Then the following is equivalent to pi normality in base 16:
    for every eps>0, M_B(eps)/B^(1/4) -> infinity as integer B->infinity. (CS-MATCH)
Moreover the averaged comparison is calibrated:
    |L^-1 sum_j J_B(j) - E(mu_B)|
      <= avg_j E(nu_(B,j)) + 2 sqrt(E(mu_B) avg_j E(nu_(B,j)))
      = O_c(sqrt(B^(1/4)/L)) when L>=B^(1/4).
For L=B the error is O(B^-3/8). This follows by expanding the Hilbert norm of the signed difference and Cauchy-Schwarz. It quantifies the selected ordinary energy against a source-generated reference bank, whose average goodness is proved without normality.

Proof of CS-MATCH. Sum_j E(nu_(B,j)) <= C_c B^(1/4). If E(mu_B)>=a>0 on a subsequence, then any J_B(j)<=a/4 forces E(nu_(B,j))>=a/4 by the Hilbert triangle inequality. Hence at most 4 C_c B^(1/4)/a such delays exist on the witnessing subsequence, contradicting the condition. Conversely if E(mu_B)->0, then for any eps>0 and all late shells, J_B(j)>eps implies E(nu_(B,j))>eps/4 by the same inequality. All but O_c(B^(1/4)/eps) delays then match. Since L_B/B^(1/4)->infinity the condition follows. Haar equivalence for mu_B is inherited from #758 and #761, using the actual 15-times completed digit orbit and radix invariance. This is a necessary-and-sufficient arithmetic alternative that tolerates failure of any single delay including zero. A sufficient weaker-looking route is a positive fraction of matching delays at every fixed tolerance, on a prescribed longer-than-critical bank. A weaker per-character test follows from the low-h Gram: if |mean e(h x_k)|>=2 eps, at most O_(h,c,eps)(B^(1/4)) delays have their coefficient within eps of the ordinary one. Normality implies all but this many match. No claim that CS-MATCH is already established, or that averaging proves the selected equality.

## Fan-out with distinct proof obligations and rejection tests

1. SELECTED DELAY MATCH (priority): derive CS-MATCH on L=floor(B^1/2), or positive fraction matches at every tolerance. Work with the exact Y/I recurrence and actual numerator. A proof that most delayed shears are individually Haar is already paid by CS-05 and is NOT sufficient. Seek a source identity transporting the unshifted reading to the delayed bank beyond B^(1/4); explicitly charge integer winding and distinguish same/altered seed. Shorter delay continuity is at or below the critical scale and does not pay the count. Negative control x=0 on the original I tape must fail the matching conclusion.
2. PRIME-PRIMARY ARITHMETIC: use #758 ADDRESS_RECIPROCAL's rational P_k=a_k/q_k, log q_k=Theta(k), and literal selected numerator. Bound its incomplete modular phase sums or the selected matching count through actual retained prime coordinates; complete-cycle cancellation, prime-projected spectra, or typical numerators do not suffice. Use #759 and #760 prime-specific donors, plus the precise actual denominator twin/changed-source controls.
3. CONDITIONAL DELAY PROBE: exploit CS-04 to subtract predictable components on the authentic growing ternary/CRT windows. Derive a bound on the signed residual correlation with the real winding, not another marginal Haar theorem. At a critical beta=0 the deterministic macroscopic profile is the required negative calibration. Test both same-origin and shifted labels; keep the source passport unchanged.
4. SPECTRAL REFLECTION: transport the prime cutoff, heat subtraction, and actual signed source weights together; compare CS-01 critical paths to OP-04 finite parts, and CS-02 vacuum mass to #762 fixed spectral success probability. Reject a conclusion drawn from equality of normalized kets, or a convergent low moment with missing uniform integrability. Do not use physical quantization or completed Weil positivity as a shortcut.
5. HOSTILE/INTEGRATION: separately verify the original source, rank theorem, smoothed Poisson estimate and exact matching quantifiers. Attempt to break CS-05 at short scale and CS-MATCH on the changed-amplitude lock. Compare #762's temporal echo and swept-arc targets against the new matching gate; identify an actual inequality, not a diagram. No new research branch is to change main or frozen source.

## Claim ledger supplement and validation

CS-01: PROVED LOCAL from classical quantitative PNT; explicit positive observation schedule, not meromorphic evaluation.
CS-02: PROVED LOCAL exact operator identity; no source vanishing.
CS-03: PROVED LOCAL conditional on the named already-proved fixed-lane expansion; authentic source, rank law.
CS-04: PROVED LOCAL conditional on inherited sparse-address proof; finite observer budget, not complete winding.
CS-05: PROVED LOCAL conditional on CS-03 expansion; arbitrary input, sharp threshold hostile example. CS-MATCH: PROVED equivalence, actual selected matching count OPEN.
Probe: exact Fraction reconstruction of nine P_k from independent Newton differences versus normalized D recurrence/Wronskian, 24 exact delayed Green identities against pair sums; numerical critical profiles and heat estimates explicitly FLOAT. Initial invalid diagnostic (missing highest forward-difference term) recorded and corrected; no inference from that run. The slower third profile is not suppressed. No full checkout, root test campaign, provenance replay, Lean formalization or external independent referee. Local probe uses the same parent formulas, not an independent validation of their asymptotics. No new theorem about the statistical behavior of pi digits has been proved beyond the conditional criteria and unconditional auxiliary innovation estimates.
