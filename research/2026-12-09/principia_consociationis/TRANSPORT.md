# CS-01–05. From prime birth to the actual common-clock history

Conventions: b=16, e(x)=exp(2 pi i x), natural logarithm unless otherwise specified, all residues least nonnegative. p-adic residues of a rational number are used only when that rational is p-integral. Use the literal four poles and zero seed
    R_0=0, R_n=bR_(n-1)+g(n),
    g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)],
    D_N=lcm_(1<=n<=N) den(g(n)).
D_N is odd, and R_n has denominator dividing D_N for n<=N. The inherited source tail gives
    beta=sum_(n>=1) b^-n g(n)=15pi/16,
    R_n=b^n beta-T_n,
    0<T_n<=15/(8n+1)^2.
For instance the Laplace numerator Q4(X)=2(1-e^-3X)+(1-e^-4X)+(1-e^-5X) is bounded by 15X, so 0<g(n)<=225/(8n-7)^2. Summing the future geometric weights gives the displayed tail. Define N=2B+1 and I_B={B+1,...,2B}; B is an integer shell length, not required to be dyadic in the finite estimates. All empirical means and Hilbert norms on I_B are normalized by B.

## CS-01. Second birth and protected signed charge (PROVED LOCAL)

For p>=7 prime, q=p^k, k>=1, let tau and sigma be the first and second distinct clocks where any lane denominator is divisible by q. At a clock at most one lane is divisible by p: the four address offsets 7,4,3,2 have pairwise differences of magnitude <=5, and the four numerator coefficients after multiplication by 15 are p-units. Thus the forcing at such a clock has negative valuation exactly the valuation of that lane denominator. At other clocks valuation is greater than -k.

Allowed positive multiples tq have residues 1,4,5,6 modulo 8. If q=1 or 5 mod 8, the first two admissible multipliers are 1,4. If q=3 or 7 mod 8, they are 2,3. Hence
    tau_p(k)=ceil(t1 q/8), sigma_p(k)=ceil(t2 q/8),
    (t1,t2)=(1,4) if q=1 mod4, (2,3) otherwise.
The sorted clocks are distinct: the gaps are at least 3q or q before dividing by 8; in the only small case q=7 the first two are 2,3. Both multipliers are <p, so each event has exact depth k. No earlier deeper injection occurs. At birth the previous state has v_p(R_(tau-1))>=-(k-1). Therefore
    q R_tau = q g(tau) mod p,
    [q g(tau)]_p = [60]_p (q=1 mod8),
                   [-15]_p (q=5 mod8),
                   [-15/2]_p (q=3,7 mod8).
These are nonzero. For tau<=n<sigma,
    q R_n = b^(n-tau) q g(tau) mod p,
    v_p(R_n)=-k, v_p(D_n)=k.
The same local residue survives any seed that is p-integral (or has depth strictly below k); the selected zero seed is still retained. This is a protected birth state, not full determination of the p^k residue. In bra-ket terms |[q R_n]_p> propagates under the permutation |a> -> |b a mod p> between the two injections. At a new higher-depth injection the lower part of the state must be retransported; no independent random kick is asserted.

More generally for fixed p>=7 and all large N, k_p=v_p(D_N) is exactly the largest k with tau_p(k)<=N. Put Q_p=p^k_p. BW-03 gives Q_p asymptotic in order to N, with constants depending on p: Q_p<=8N and next power p Q_p exceeds 4N, so Q_p>4N/p. This does not claim every terminal R_N has that reduced denominator; survival is guaranteed on the protected intervals above.

## CS-02. Synchronize two actual rails (PROVED LOCAL, classical log-form input)

The equal-depth clock of BW-04 is NOT simultaneous physical time. For any fixed distinct p,q>=7 with p,q=1 mod4, define the fresh terminal windows
    J_(p,k)=[p^k/3,5p^k/12].
For large N in J_(p,k), all integers n between ceil(N/2) and N lie in [tau_p(k),sigma_p(k)); the endpoint slack follows from N/2>=p^k/6 and N<=5p^k/12< p^k/2. This ensures a whole native half-shell with unit leading charge, not just isolated births.

At common real logarithmic time s=log t use the continuous torus coordinates
    a_p(s)={(s+log3)/log p}, a_q(s)={(s+log3)/log q}.
The window condition at t is exactly a_p in [0,log(5/4)/log p], and similarly for q (for large t so depths are positive). For integer vector h!=(0,0), the flow frequency
    lambda_h=h_1/log p+h_2/log q
is nonzero: otherwise h_1 log q+h_2 log p=0, contradicting distinct prime valuations. For H=max(1,|h_1|,|h_2|), Matveev's effective classical lower bound for the two fixed positive algebraic bases p,q gives
    |lambda_h|>=c H^(-C).
Indeed apply the nonzero product-minus-one form to p^h2 q^h1; when the logarithmic form has absolute value <=1, its exponential minus one is at most e times its modulus, and outside that range a constant bound suffices. Reference: Matveev, Izv. Math. 64 (2000), 1217–1269, https://doi.org/10.1070/IM2000v064n06ABEH000314. No numerical value of C is computed.

The Fourier mean on ANY log-time interval of length L satisfies
    |L^-1 integral e(h_1 a_p(s)+h_2 a_q(s)) ds|
       <= min(1,1/(pi L |lambda_h|)).
Thus even the growing cutoff H<=L^(1/(2C)) has a vanishing bound (enlarge C to >=1). By Fourier approximation, the law of these two log-time coordinates tends to Haar, uniformly over starting log times, for each fixed continuous test. Approximate the rectangle from inside and outside by continuous functions (its boundary has Haar measure zero). The simultaneous windows have log-time density
    delta=log(5/4)^2/(log p log q)>0.
The integral of an interior supported nonnegative bump also gives a uniform bounded-gap statement in log time.

To restrict to terminal N=2B+1, compare the integral of the indicator of the simultaneous windows over [2B+1,2B+3) with 1/B times its value at N (using the dt/t measure). For cells not crossing an endpoint the error is O(B^-2). Crossing cells cost O(1/N) per endpoint, summable because each prime's endpoints grow geometrically. The finite initial discrepancy is harmless. Hence exactly
    lim_(X->infinity) (log X)^-1 sum_(B<=X) (1/B) 1_{2B+1 in both windows} = delta.
This is logarithmic density in the terminal shell parameter B; it is NOT natural density or a statement covering every dyadic shell. Integer rounding is also harmless for the bounded logarithmic gaps by using a smaller interior rectangle with positive measure and t sufficiently large. No assertion of rational independence of three or more reciprocal prime logarithms is needed or made.

For p=37,q=73, k=6,j=5, the integer N interval is [855242137,863779830]. The probe checks endpoints and all-half-shell membership algebraically, does NOT run the recurrence to these huge clocks. For p=37,q=41, k=j=2 the interval is [561,570], and the separate Fraction replay checks every actual state of the three odd terminal half-shells N=561,563,569. Both examples are consequences of exact inequalities, not evidence establishing the infinite density.

## CS-03. Spectral estimate for transported fixed-prime powers (PROVED LOCAL)

We prove the needed elementary completion bound rather than infer cancellation from a diffuse picture. Fix finitely many odd primes. Let M be a product of arbitrary powers of these primes, with b a unit, a a unit mod M, and T=ord_M(b). LTE or the elementary binomial valuation induction gives for each fixed prime p:
    d_p=ord_p(b), c_p=v_p(b^d_p-1)>=1,
    ord_(p^k)(b)=d_p p^max(0,k-c_p), k>=1.
Indeed raising a unit 1+cp^v with p odd and p∤c to the p-th power increases v by exactly one, and raising it to a p-unit power preserves v. The order is divisible by d_p and then by the necessary power of p. Since the prime-power orders' lcm contains each distinct p^max(0,k-c_p), we have T>=C_bank^-1 M uniformly over exponents; T<=M. Trivial modulus 1 may be treated separately.

For f(n)=e(a b^n/M), its unnormalized temporal DFT over T has every coefficient <=sqrt(M). Proof: H=<b> is a subgroup of the units of Z/M. A character on H extends to a character of the finite abelian unit group (e.g. extend one generator at a time by taking the required complex root). The subgroup indicator is the average of its annihilating characters. Thus the DFT is an average of full Gauss sums G_psi(a)=sum_units psi(x)e(a x/M). Parseval over all a mod M gives sum_a |G_psi(a)|^2=M phi(M); on unit a the magnitude is constant by the substitution x->a^-1 x. Therefore |G_psi(a)|<=sqrt(M) for unit a, whether or not psi is primitive. The triangle bound proves the assertion for H.

Fourier inversion, with the nearest temporal frequency to theta treated by the interval length and the remaining frequency distances by the geometric-series bound, now gives for ANY consecutive interval I and real theta
    |sum_(n in I) e(a b^n/M)e(-theta n)|
       <= C sqrt(M)(|I|/T+log(2T))
       <= C_bank [|I|/sqrt(M)+sqrt(M) log(2M)].          (CS-COMP)
In particular a single fresh prime with Q_p~B, nonzero fixed harmonic h, and a unit terminal residue has arbitrary-tilt bound O_(p,h)(sqrt(B) log B) on intervals of length<=B. The term |I|/sqrt(M) must not be discarded for short-period derivatives.

For a paired primary with two fixed primes p,q and both terminal unit charges at moduli Q_p,Q_q~B, its fixed nonzero h character reduces to e(a b^n/M), M~B^2, with unit a. We can do better than direct completion. Choose
    L=d_p p^floor((2/3)log_p B), K=floor(B^(1/3)).
For every 1<=j<K, the correlation at shift jL has coefficient multiplied by b^(jL)-1. Its reduced p-conductor is <=C B^(1/3) by valuation lifting; its reduced q-conductor is >=c B^(2/3), because v_q(jL)<=v_q(d_p)+log_q K and when d_q does not divide jL the valuation is zero. That conductor is also <=CB. Thus the reduced joint modulus M' satisfies
    c B^(2/3)<=M'<=C B^(4/3).
Apply CS-COMP to this correlation over the overlap interval: both B/sqrt(M') and sqrt(M') log(2M') are O(B^(2/3) log B). The initial temporal tilt contributes only the constant e(-theta jL), so the bound is uniform in theta. Extend the original interval tape by zero. Average K translated sums, apply Cauchy-Schwarz on the containing interval of length <=B+KL=O(B), then expand the square. Diagonal terms contribute O(B^2/K), correlations contribute O(B * B^(2/3) log B). Therefore for fixed h and all consecutive I contained in I_B,
    |sum_(n in I) A_h(n)e(-theta n)| <= C B^(5/6) sqrt(log(2B)).       (CS-PAIR)
Constants depend on fixed primes and h; an enlarged log factor is harmless. This is an independent proof of a paired-prime bound for the new fresh bank, not an application of Matveev to modular exponentials. In particular we have not assumed 16 has maximal order mod p. It also applies to fixed 3,5 root harmonics on the inherited actual terminal depth hypothesis Q3,Q5~B of CM-05. The uniform polynomial-echo aperture from that packet is invoked separately in CS-05, not re-established for all h,d by this fixed-h proof.

## CS-04. An actual forward prime-history readout, with joint equidistribution

For ANY fixed finite bank P of primes >=7, let k_p=v_p(D_N), Q_p=p^k_p, and choose l_p<=k_p, m_p=p^l_p. For large shells all k_p>=1. Define the actual forward normalized charge and its co-moving residue:
    V_p(n)=[Q_p R_n]_(m_p),
    u_p(n)=[b^-n Q_p R_n]_(m_p).
These are defined on I_B because the denominator depth is at most k_p; b^-n is a modular unit. EXACTLY
    u_p(n)-u_p(n-1)=[b^-n Q_p g(n)]_(m_p) mod m_p.
A nonzero update can occur only at a lane clock satisfying p^(k_p-l_p+1)|(8n-a), a in {7,4,3,2}. When l_p=0 the trivial readout can be dropped. Each such congruence class has O(1+B/p^(k_p-l_p+1)) points over the shell, so a joint partition into consecutive pieces between all these marked update clocks has
    K_B<=C_P(1+sum_p m_p)
pieces, since Q_p~B. On every piece all u_p are constant, including the value at its first clock (cut immediately at each possible update). Thus V_p(n)=b^n u_p mod m_p on that piece. No terminal numerator is replaced by a random value; forward changes from lower valuation forcing are accounted for. The piece labels are deterministic functions of the actual source clock and prescribed aperture.

On a synchronized two-prime fresh window, all u_p are units. Take m_p=p^floor(delta log_p B), m_q=q^floor(delta log_q B), delta in (0,1/4). For each fixed integer frequency vector h!=(0,0), the phase of the pair V_p/m_p,V_q/m_q on each piece equals e(a b^n/M) with unit a after reducing each active conductor by gcd with its harmonic. The product M lies between c B^delta and C B^(2delta); at least one conductor grows. CS-COMP summed over K_B=O(B^delta) pieces bounds the shell mean, uniformly for temporal tilt, by
    C [B^(-delta/2)+B^(2delta-1) log(2B)].
This also bounds the corresponding sum on every subinterval divided by B. For theta=0 and intervals of length comparable to B, Weyl gives convergence to Haar on the two-dimensional torus of these forward local residues. Approximating a continuous function of n/B by step functions shows joint Haar with the uniform scaled successor clock. This is actual common-clock prime-charge equidistribution on the synchronized subsequence, unlike BW-04's equal-depth log-birth phases. The new readout observes the leading l_p digits of Q_p R_n, not the entire p^k_p terminal CRT phase, and is not the actual real BBP root. The proof does not imply joint equidistribution with the unknown complementary winding.

## CS-05. Remove a concrete part of the selected complementary overlap (PROVED LOCAL)

Define the finite sigma algebra G_B generated by the piece index and all forward V_p(n) of CS-04 (one can also include the analogous low terminal residues, which are periodic with the same period). Let Pi_B be the empirical conditional projection. Put
    T_B=lcm_(p in P) ord_(m_p)(b)<=prod_p m_p.
On each piece EVERY G_B-measurable tape v of modulus<=1 is the restriction of a T_B-periodic tape of modulus<=1: equal time residues mod T_B give equal readout tuples on that piece. Extend to unvisited time residues with value zero. Its normalized discrete Fourier coefficients have squared sum<=1 and hence absolute sum<=sqrt(T_B). The coefficients and table may be chosen after observing the actual tapes; no independence is needed.

If a unit primary A satisfies sup over all real theta and consecutive I inside I_B of |sum_I A(n)e(-theta n)|<=B Delta_B, apply Fourier inversion on each piece and sum:
    sup_(v G_B measurable, |v|<=1) |E A v|
       <= K_B sqrt(T_B) Delta_B =: eps_B.                    (CS-PROJ)
The bound may be truncated at one. Taking the phase of the conditional mean shows ||Pi_B A||_1<=eps_B and ||Pi_B A||_2^2<=eps_B. This is an unconditional signed pairing estimate with the entire declared nonlinear readout algebra, not just one Fourier basis or a conditional predictor assumption.

Apply this in TWO exact source charts.

(i) On the fresh synchronized windows of CS-02 choose the full p,q prime-power divisor D of the actual reduced terminal denominator (unit charges guaranteed by CS-01). Write R_N=A_num/q_den reduced, E=q_den/D, c_D=[A_num E^-1]_D, z=floor(R_N-c_D/D), f_omit=R_N-z-c_D/D in [0,1). At backward depth t=N-n put
    P_t=[c_D b^-t]_D/D,
    F_t=[z+c_D D^-1]_(b^t)/b^t.
The exact CRT identity is P_t+F_t=(z+c_D/D)/b^t mod1, since multiplying by D b^t and reducing separately mod D and b^t proves the equality. Thus the literal completed root satisfies
    y_n={b^n beta}=P_t+F_t+(f_omit+T_N)b^-t mod1.
For fixed nonzero h, the error in the averaged character after this transport is O_h(1/B); transferring raw R_n costs O_h(B^-2). The pair primary A=e(hP_t) satisfies CS-PAIR. The complementary tape C=e(hF_t) is its ACTUAL integer winding, not re-registered, and includes the full selected terminal numerator. Therefore E AC is the actual selected Weyl amplitude up to O_h(1/B).

(ii) On ALL large shells use CM-05's actual primary/complement A_(d,h),F_(d,h) from the 3,5 terminal chart. In the aperture |h|d<=B^(1-epsilon), its inherited CM-TILT gives Delta_B<<B^-1/6 log(2B) on consecutive intervals with arbitrary theta. See #818 ECHO.md and #822 LOCALIZATION.md for the proof and audited depth/tilt hypotheses. We do not extend that imported uniform bound beyond its aperture. The new G_B can use any fixed prime bank >=7; no fresh-window assumption is needed for the partition or CS-PROJ. Thus for either chart, fixed number s of new primes, m_p<=B^delta,
    |E A (Pi_B C)| <= C B^[-1/6+delta(1+s/2)] log(2B).
For bank {37,73} and delta=1/24 this is O(B^-1/12 log(2B)), even on shells where the new primes are not fresh, for the inherited CM echo. The complete common-clock mixing assertion CS-04 applies only on fresh windows; the projection theorem does not require it. The log power in the display is a conservative bound also for (i). The result holds uniformly on the CM lag/harmonic aperture for fixed epsilon and bank, using the imported constants.

Write |Omega>=B^-1/2 sum_n |n>, |P>=conj(A)|Omega>, |C>=C|Omega>. Then EXACTLY
    <P|C>=<Pi_B P|Pi_B C>+<(I-Pi_B)P|(I-Pi_B)C>.
The first term is bounded as above. In particular persistent amplitude eta>0 forces
    ||(I-Pi_B) C|| >= eta-eps_B
on that subsequence. This controls a source-authenticated complementary component unconditionally. It is not a claim that the second term tends to zero. In the CM communication-band criterion, sum this bound with the nonnegative summable harmonic and lag weights within the paid aperture; the omitted tails are bounded as in CM-06. The surviving signed residual must be high relative to these forward records.

There is also a noncanonical increasing bank schedule: for each fixed number s use delta_s=1/[6(s+2)], giving a power saving B^-1/12 up to fixed constants, and depths floor(delta_s log_p B) eventually <=k_p and tending to infinity for every included fixed prime. Choose successive thresholds large enough that each fixed-bank estimate is <=1/s and every included depth >=s, then let s increase at those thresholds. This ensures arbitrarily many fixed primes and arbitrarily many of their leading normalized digits are eventually included, with vanishing predictable overlap (for the inherited all-shell CM chart). This is an existence diagonal choice, not an effective uniform growing-bank theorem. These moving leading digits do NOT form a full cofinal representation of the entire unwrapped state; the regular part, the integer winding and the dyadic seed constraint still matter. A small readout cannot identify the phase merely because the set of included primes eventually expands. WINDING.md supplies explicit lock controls and a quantitative reason.

No conclusion about vanishing of <P|C> as a whole has been earned. The asymptotic source-specific task is to control the remaining (I-Pi_B) term rather than assume the complement is well approximated by G_B, or use the proved Haar-reference/forward-birth law to randomize the actual root.
