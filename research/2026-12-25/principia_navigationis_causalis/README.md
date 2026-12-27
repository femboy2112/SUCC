# PRINCIPIA NAVIGATIONIS CAUSALIS
## Absolute-response navigation by raw cofactor transport, nonbirth block energy, and origin-sensitive carry

Research continuation of VIATORIS #1065, pinned cbd26e589849322070e734608549545714cac358; VI-03/04 literal Euler–Gamma switch calculus, VI-06 shape fleet, VI-07 two-head primitive Green readout, VI-08 dual gate, VI-09 shell criterion. Read-only FO-02/03 #1050 (tail derivative theorem and prime packet persistence), CP-11/13/14/15 #1056 (two-rail normalized conductor, nonbirth shadow, sparse event innovations); do not identify the latter rail coordinates with the raw BBP lift. See SOURCE_BLOBS.txt. All results below are finite exact or explicitly derived asymptotic statements. This is research, not a proof of pi normality.

**Mission.** Prove H_X(h)->0 for each fixed nonzero primitive h, on ALL integer shells [X,2X), h primitive means 16 does not divide h. In VI-07 the actual raw accrued deck and virtual tail, on one Gamma fleet, provide H_X(h)=c_h W_X(h)+O_h((log X)^(-1/3)), c_h=1/(2 pi² h²), W_X(h)=mean e(hG_n), e(t)=exp(2 pi i t). The positive head numerators, normalizers and omitted mass remain present. Sparse prime events alone are not an absolute-phase estimate.

**New dependency cut.** Prove a raw, integer-cofactor-only criterion on sublog blocks, with no analytic future oracle, exact no-birth mass accounting, and a classical triangular lag-energy alternative expressed in VIATORIS responses. Explicit uniform-fiber baseline 1/L is NOT licensed for the authentic cofactor. A stronger hostile test constructs a single zero-origin modified source having an exponentially small edit at each of arbitrarily distant nonbirth clocks, all normalized anchors and new birth digits unchanged forever, yet containing cofinal positive-relative-length nearly locked absolute phase intervals. Its edit denominators and exact nonbirth force are not the authentic instantaneous source, so it does not refute normality of pi. It refutes a relaxed proof shortcut.

## NC-01 — Raw conductor and complete integer cocycle

**PROVED LOCAL.** Let b=16, r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_n=b U_(n-1)+r_n. B=pi/16 by the BBP identity and
```
T_n = sum_(j>=1) b^(-j) r_(n+j),
G_n = U_n+T_n = b^n B.
```
Use the actual source in observational_succ/duck_bbp.py: r_n=(120n²-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)] and 0<T_n<=47/[225(n+1)²]. The reduced r_n denominator is odd. This is NOT the CP P/Q upper-reference rail, and its original law must not be altered in a positive proof. Define
```
H_0=1, H_n=lcm(1,3,...,2n-1),
lambda_n=H_n/H_(n-1), L_n=b lambda_n,
theta_n={H_n U_n}, m_n=floor(H_n U_n), k_n=m_n mod H_n.
```
These are typed separately: H historical odd conductor, theta normalized surviving angle, m unwrapped integer, k stored cofactor, raw state U. In particular {U_n}=(k_n+theta_n)/H_n. From zero initial values:
```
v_n = L_n theta_(n-1) + H_n r_n,
c_n = floor(v_n), theta_n = v_n-c_n,
m_n = L_n m_(n-1)+c_n,
k_n = [L_n k_(n-1)+c_n]_(H_n).
```
Proof expand H_n U_n=L_n H_(n-1) U_(n-1)+H_n r_n, use integrality of L_n m_(n-1), then reduce modulo H_n. Reduction does not remove m_n from the ledger. At a growth clock 2n-1=p^a, lambda_n=p; otherwise lambda_n=1 (every maximal primary power of a non-prime-power odd integer is smaller than that integer). Hence at a genuine birth k_n mod p=c_n mod p. The **new birth digit is not the full selected cofactor**.

Independent residual port replay: multiply each original lane by H_n b^(n-t), take its canonical CRT primary phases and retain the integer wrap. Sew same-prime phases, then sew all primes. This gives theta_n exactly, without previous U as a computational input. For an odd prime p let Q=p^(v_p(H_n)+1)>2n-1. Any residual p-primary denominators come from lane addresses divisible by Q, and 8n bounds all addresses. Thus residual p-exponent <=1 for p>=5; <=2 for p=3. Dyadic residue vanishes when sewn, since r_t has odd denominator. Retain all primary powers and zero ports, and all original lane data. The independent finite replay uses the literal lanes, not an approximation by random primes. This raw variant credits CP-01/02/13 but proves the actual map for U, not the P/Q rail identification.

## NC-02 — Sparse event routing and exact nonbirth plateau transport

Define the structural event E(n) iff lambda_n>1 or at least one of the literal odd address factors (2n-1,4n-1,8n-7,8n-3) does not divide H_n. This is a conservative mark, even if a numerator cancels the offending prime. All events retained; no claim of equality to the CP P/Q union or its constants. If E(n) is false, H_n=H_(n-1), H_n r_n is integral, and
```
theta_n={b theta_(n-1)},
c_n=H_n r_n+floor(b theta_(n-1)).
```
Thus normalized angle has pure radix transport while k_n still pays the full signed integer input and floor. On an interval from s to s+j free of events after s the fixed H=H_s gives exactly
```
H U_(s+j) = b^j(m_s+theta_s) + H sum_(i=1)^j b^(j-i) r_(s+i).
```
Every nonbirth c is reconstructible; no lossless claim after erasing k or the force.

**PROVED LOCAL plus elementary prime counting:** structural event count through N is O(N/log N). Besides H entries at odd prime powers <=2N-1, an offending odd denominator at n must contain a smallest missing power Q>2n-1 dividing that address. Q>=2n+1, address <8n, quotient k<=3, so it satisfies kQ=8n-r for one of finitely many lane forms (4n-1 translates to 2kQ=8n-2, 2n-1 to 4kQ=8n-4). More directly use the unreduced original addresses 8n-c_i; if a missing Q divides the odd part it divides the unreduced address, whose quotient is <=3. For each Q only a bounded number of (k,r) possibilities yield a clock; higher powers count O(sqrt(N) log N), ordinary primes count O(N/log N) by the elementary central-binomial dyadic prime bound from FO-03. This uses no conjecture on prime gaps or independent event flags.

For any integer L>=1 define good start g_s=1 iff no structural event in s+1,...,s+L-1. For s in [X,2X) all bad starts have count <=(L-1) times the event count on the enlarged window, so for L=o(log X),
```
rho_X = mean(1-g_s) = O(L/log X).
```
This estimate covers ALL nonbirth block interiors, NOT just event cohorts. For the full VI-07 B_h(s) (including labelled unknown tail with its bounded completion), |B_h|<=C_b=(1+b^-2)/6. The bad-start response is bounded by C_b rho_X. For a finite measurement, separately retain known signed numerators on the two cells and their shared-age completion budgets C_b tau times their real masses; never divide by their selected cell counts. In particular the genuine event-near component is asymptotically negligible; the nonbirth component is where absolute debt lives. This is an actual absolute-response cancellation statement on that sparse contribution only. It is not cancellation of the normalized innovation extrapolated to the full output.

## NC-03 — Sublogarithmic raw cofactor navigation

Define x_s=k_s/H_s, rational; f_s=e(h G_s) and local block mean
```
F_L(s)=L^-1 sum_(0<=j<L) f_(s+j),
P_L(s)=L^-1 sum_(0<=j<L) e(h b^j x_s).
```
The orbit law G_(s+j)=b^j G_s is exact, including winding. Since G_s differs from x_s by an integer plus theta_s/H_s+T_s,
```
|F_L(s)-P_L(s)| <=
 eta_X(h,L)=7 |h| b^(L-1) [1/min_(X<=s<2X) H_s +47/(225(X+1)^2)].
```
Use |e(u)-e(v)|<=2 pi |u-v|<7|u-v| for turns; discarded integer times b^j is integral. No assumption on g_s is needed. H_s>=largest power of 3<=2s-1>= (2s-1)/3, so eta_X=o(1) when L=o(log X). This is a real reduction: **the analytic future and normalized angle can be omitted for these specific paths with a quantitative error, while the integer cofactor cannot.** Long paths amplify the same terms exponentially; that is a boundary, not a promise to ignore them. Finite receipt includes a hostile long-block control whose completed phase is locked but cofactor block is not, and a short block on the same carrier that is locked.

Word quantization: choose m>=1 and M=b^(L+m), w_s=floor(M x_s). Replace x_s by w_s/M, yielding P_{L,m}(w_s). For this fixed word,
```
|P_L(s)-P_(L,m)(w_s)| <= 7 |h| b^(-m-1).
```
The remainder x_s-w_s/M is kept or charged, never identified with zero. Choose L=m=max(1,floor(sqrt(log_b X))) for sufficiently large X. This is a subpolynomial-size alphabet M=X^o(1), not a fixed finite window or an independent observer ensemble. Word labels are computed from the exact integer recurrence (NC-01) with seed zero; never from the target absolute pi phasor. The orbit-fragment family can therefore be encoded as a fresh collection of finite observers with intrinsic word and error metadata, but does not create independent histories. The source recurrence, residual primary ports, cocycle and full word remainder remain the reconstruction ledger.

## NC-04 — Quantitative block energy bound for the absolute response

For fixed h !=0, define normalized empirical cofactor energy on good starts:
```
E_X(h,L) = X^-1 sum_(X<=s<2X) g_s |P_L(s)|².
```
It is nonnegative, at most 1-rho_X. The use of X rather than the number of good starts is mandatory. Moving averages preserve the shell mean to within (L-1)/X: shift by j changes at most 2j endpoints, then average j. By Cauchy-Schwarz,
```
|W_X(h)| <= sqrt(E_X(h,L)) + rho_X + eta_X(h,L) + (L-1)/X.
```
Proof compare to the moving means, charge missing g=0 by their actual mass, replace good F by P paying eta, use E|gP|<=sqrt(E g)*sqrt(E_X)<=sqrt(E_X). No measure-independence assumption.

By the VI-07 calibration (given FO-02) for primitive h:
```
|H_X(h)| <= |c_h| [sqrt(E_X) + rho_X + eta_X + (L-1)/X]
             + O_h((log X)^(-1/3)).                 (NC-4)
```
All source precision/head normalizer debt is explicit in the finite implementation; analytic VI-07 includes the Gamma tail. For quantized word energy one may use the square-root error 7|h| b^(-m-1) by the triangle inequality in L²; no need to amplify it by table size. This is a **sufficient** native absolute cancellation theorem conditional on cofactor block energy tending to zero. The force, prime and Gamma laws supplied so far do not establish that hypothesis.

## NC-05 — Cofactor block gate is an equivalence, not an unproved stronger demand

Take any deterministic L=L(X)→∞ with L=o(log X), e.g. NC-03. Then base-16 pi normality iff E_X(h,L(X))→0 for every fixed positive primitive h over all integer X. Sufficiency: NC-04 and VI-09. Necessity: for any fixed integer K, normality and Weyl yield
```
X^-1 sum_s |F_K(s)|² -> 1/K.
```
Expand all K² pairs; the diagonal contributes K and every off-diagonal character has fixed nonzero integer harmonic h(b^j-b^i). To pass to growing L, write F_L(s) as the average of disjoint successive K-block means within the length L block (plus fewer than K final entries). Discarding/renormalizing the remainder costs at most 2K/L in the means, and at most 4K/L in squared modulus. Jensen bounds the squared mean of the full K-blocks by their average squared means. Each shifted shell average of |F_K|² differs from the reference by at most 2L/X; hence limsup_X mean |F_L|²<=1/K. Let K increase afterwards. The good cofactor energy is <=full moving energy plus the vanishing NC-03 error in squared modulus (<=2 eta since both moduli <=1). The converse is proved without claiming uniform rates for growing h or using fitted L. The word gate is equivalent too when m→∞.

This identifies a source-specific finite-state observable whose path-length growth is much smaller than the carrier horizon. It does not prove the required energy vanishing. It is exactly equivalent under the stated rules, not necessarily easier analytically.

## NC-06 — Uniform-fiber calibration and the signed, low-information missing moment

At fixed H, a hypothetical uniform cofactor k in Z/HZ has exact block energy
```
H^-1 sum_(k=0)^(H-1) |P_L(k/H)|²
 = L^-2 #{(i,j): H | h(b^j-b^i)}.
```
Finite geometric-series orthogonality; no stochastic source model. When H>|h|(b^(L-1)-1), off-diagonal differences cannot be nonzero multiples of H, and this equals 1/L. Native H_s grows sufficiently for any fixed h and sublog L; also Q=b^(L+m) satisfies the bound eventually for the quantized word lattice. Small conductors can alias: b=16, H=17, L=3, h=1 gives 5/9 rather than 1/3; H=15 gives 1. Fixture tests check both alias and nonalias cases by direct interval phasors.

Let p_X(w)=X^-1 # good starts carrying word w, sum p=1-rho. Let Phi(w)=|P_(L,m)(w)|² and define u_X(w)=(1-rho)/M, M=b^(L+m). Exact uncentered moment:
```
E_X^word = (1-rho_X)/L + sum_w (p_X(w)-u_X(w)) Phi(w).
```
The last *signed* weighted discrepancy is the remaining load-bearing moment. Full conditional uniformity of words or all primary combinations is not necessary; only this quadratic functional needs an asymptotic upper bound. A total variation bound would suffice but is generally stronger. No requirement to be close to uniform on the immense full H fiber (indeed almost all cofactor labels are unseen on finite shells). This is the mission-specific partial information target, not a false independent CRT recombination. Finite tests validate the equality algebraically; empirical finite energy is not an asymptotic bound. The next probe should target actual word-weighted discrepancy rather than arithmetic event prevalence.

## NC-07 — Signed triangular lag closure with the original Gamma bridge

Classical Fejer/van der Corput block expansion, specialized to the actual radix orbit:
```
mean_s |F_K(s)|² =
 1/K + (2/K²) sum_(d=1)^(K-1) (K-d) Re W_X(h(b^d-1))
 + O(K/X).
```
Indeed for j=i+d the pair is e(h b^i(b^d-1)G_s)=e(h(b^d-1)G_(s+i)); moving the shell by i costs <=2i/X. For primitive h, m_d=h(b^d-1) is primitive (gcd(b,b^d-1)=1). Thus each term admits the actual VI-07 readout H_X(m_d)/c_(m_d) with error tending to zero for every FIXED K. The signed Fejer sum can cancel across lag families; replacing every term by an absolute value creates a stronger sufficient gate. A sufficient and necessary condition for W_X(h)->0 in the joint normality mission is that the double-limit lim_(K→∞) limsup_(X→∞) of this nonnegative block energy be zero for each primitive h. Necessity as in NC-05; sufficiency by moving-average Cauchy-Schwarz. The *inner* limit is for fixed K; no growing-frequency FO theorem asserted. This is an alternative direct bridge-report proof instrument, not an assertion that CP-15 innovation lags equal these absolute lags.

In particular the CP-15 sparse, conductor-normalized cross-primary lag cancellation does not pay the m_d absolute harmonic. NC-02 does pay the sparse contamination of the full output. What remains in NC-06 is the weighted integer cofactor occupation (or these uncentered absolute lags), not the relative prime clock itself. Two proof routes share the source and the orbit law, so neither is an independent empirical witness.

## NC-08 — Exponentially small nonbirth shadow with *one fixed modified source*

**REFUTED shortcut in stated relaxed class / PROVED countertheorem.** Full normalized anchor trajectory, every new prime-birth digit, exact protected p-primary marks at all later clocks, and arbitrarily small pointwise additive force error of exponential order do not force normality when the exact instantaneous source denominator law is relaxed. This strengthens VI-08's bank-dependent wrong seed in a different direction: zero origin and one fixed infinite edited history. CP-11 is credited for the nonbirth shadow concept, but its instantaneous denominator-preserving edits are a different class; our edits are expressly allowed denominators dividing the historical conductor and need not obey the instantaneous denominator. It is NOT a counterexample to literal BBP or to conclusions using that exact law.

Let s be in the progression s=8 mod15; then 2s-1 divisible by 3 and 5 so no H birth. At that clock only, edit r_s by delta=d/H_s, d integer. At all t>=s, the raw difference is b^(t-s) delta and H_t times this is integer. Therefore theta_t unchanged exactly, all future integer c_t unchanged (including birth carry), c_s changes by d, and at every later birth lambda_t=p the difference m'_t-m_t divisible by p because H_t/H_s divisible by p. All new k_t mod p remain unchanged. Protected FO-03 primes at subsequent t lie above 2s-1, so no such prime divides H_s and the edit is p-integral at those ports, including every transported later age whose birth is >=s. Source lane coefficients/instantaneous denominator law, full m,k and nonbirth carry are NOT invariant. Do not call the mutant an authentic prime tape. If multiple such edits occur, add their integer effects, preserving these invariances at all clocks.

Quantitative conductor lower bound: for prime p, Legendre floor counting shows v_p(binomial(2s,s))<=floor(log_p(2s)), each summand floor(2s/p^k)-2 floor(s/p^k) is 0 or 1. Its odd part therefore divides H_s. The central term >=4^s/(2s+1), and its removed power of 2 <=2s. Thus
```
H_s >= 4^s/[(2s+1)2s] = b^(s/2)/[(2s+1)2s].
```
This proof does not require a prime number theorem. Choose a=L=floor(s/8) (s large), n=s+a. Suppose previous finitely many edits have been installed. Let g=G_n^prev=U_n^prev+T_n, using the actual unedited analytic tail since all previous edits precede n. Compute a rational enclosure [g_lo,g_hi] from the original BBP remainder; depth s suffices, retain its midpoint g0 and radius eps. Choose
```
d = nearest_integer(H_s b^(-a) (nearest_integer(g0)-g0)),
delta=d/H_s.
```
No pi digit oracle or nonconstructive rounding needed; all nearest choices use the certified RATIONAL midpoint. Then
```
|delta| <= 1/(2 b^a)+1/(2 H_s),
dist(G_(n+j)^new, Z) <= b^j [b^a/(2H_s)+eps],
0<=j<L.
```
The first follows from midpoint-to-integer distance <=1/2 plus nearest d error <=1/2. The second follows by multiplying g0+b^a delta-nearest(g0) by b^j and paying b^j eps. Using the H lower bound and tail precision, the right side uniformly decays exponentially since a+L<=s/4. The edit magnitude is exponentially small; forces can even remain positive for sufficiently large s because r_s>=6/(64s²) by grouping the positive lane differences (the term 2[(8s-7)^-1-(8s-4)^-1] alone suffices). Enlarged smallness constants do not imply literal equality.

Construct ONE source: choose increasing s_m=8 mod15, with s_(m+1)>=4s_m, s_1 sufficiently large. Inductively use the preceding rational algorithm at each s_m based on its finite predecessors. The edited series B'=B+sum_m b^(-s_m) delta_m converges absolutely, defines a fixed real, with U'_0=0 and all of the above anchor/birth invariances. For n_m+j<=s_m+a_m+L_m-1, future edits contribute at most
```
sum_(t>=s_(m+1)) b^(n_m+j-t) <= b^(n_m+j-s_(m+1))/(1-1/b),
```
using |delta_t|<=1 and at most one edit per integer. This tends to zero exponentially. Consequently e(h b^(n_m+j) B')->1 uniformly on the locked block for every fixed h. The block length is asymptotically s_m/8, i.e. a positive fraction of its starting clock. A normal base-b sequence would have every such growing interval mean ->0, by subtracting its full-prefix Weyl means at the two endpoints, whose ratios to interval length are bounded. Contradiction at h=1. This establishes nonnormality of the **one edited real** without treating finite experiments as an infinity proof.

The tail of this infinite edited real is not the original analytic T before future edits; the explicit last bound pays that discrepancy. The shadow cannot be admitted by a proof that actually uses the original pointwise lane force and zero-origin contract, because its changed c_s and new rational denominator are recorded. The original raw force is not replaced or assumed to tolerate such a perturbation. This is why actual nonbirth carry and its chronological amplification are central. The honest next lamp must detect the exact literal integer cocycle, not only exponential force accuracy or every birth digit.

## NC-09 — Conductor-priced local stability, and why the new shadow is expensive

The root audit already distinguishes conductor-priced common-null action from ordinary pointwise force smallness (CURRENT_FRONTIER and registry: prior P/Q conductor-priced action; do not claim the rails are identical). In our RAW coordinates suppose two initialized lifts agree through s, and during [s+1,s+J] differ by edits e_t=d_t/H_t with integer d_t. For any u in that interval, exact recurrence gives
```
|U'_u-U_u| <= sum_(s<t<=u) b^(u-t) |d_t|/H_t
           <= b^J/H_s sum_(s<t<=s+J) |d_t|.
```
With an entry offset Delta U_s, add b^(u-s)|Delta U_s| exactly as a separate budget. For an L² priced action P=sum |d_t|², the second bound is <= b^J sqrt(J P)/H_s by Cauchy-Schwarz. The phasor difference is at most the minimum of 2 and 7|h| times this unwrapped bound. If no edits follow u, its completed analytic-tail difference is zero; otherwise carry the actual weighted future tail difference separately. On a local interval J<=gamma s for fixed gamma<1/2 and sum|d_t|=exp(o(s)), the bound vanishes exponentially by NC-08's H_s lower bound. This is a sufficient **local stability** theorem, not a global normality implication: old entry offsets can be amplified without bound, and a proof must authenticate them.

Conversely to lock a phase g at distance D0=dist(g,Z) using a single edit d/H_s at a lead a, with achieved distance <=eps0 at the target, one needs
```
|d| >= H_s b^(-a) max(0,D0-eps0).
```
Proof triangle inequality for distance to integers. The rounding construction in NC-08 has the exact finite price bound |d|>=H_s b^(-a) dist(g0,Z)-1/2, alongside the tiny amplitude. There is no universal positive D0 lower bound for the true carrier, so retain the actual D0 receipt. A tiny unpriced edit can be astronomically expensive in conductor units. This reconciles the shadow with the motivation for source-native conductor-priced action, without assuming the correct variational bound. Finite tests record both measures. The remaining NC-06 proof must exploit the authentic source, not just a stability estimate under a hypothetical price restriction.

## Verdict and next proof gate

**Disclosed:** raw source all-clock integer transport plus primary reconstruction; sparse absolute-response contamination vanishes; cofactor-only short-path error and subpolynomial word compression; quantitative conditional cancellation NC-04; exact normality equivalences NC-05/07; uniform-grid control and signed word discrepancy identity; rigorous infinite relaxed shadow and conductor-priced local stability. **OPEN:** show actual NC-06 signed discrepancy tends to zero (or NC-07 triangular absolute lags); establish uniform rates if needed; normality of pi or any other named constant. The new equivalences do not by themselves imply the missing bound. The source-faithfulness requirement is narrower than robustness to arbitrary small rational errors, as NC-08 proves. No canonical claim promotion, RH, Collatz, physical, or new base theorem.

A meaningful next discriminator is a source-specific estimate for the weighted occupancy of actual k_s/H_s words, with no product replacement for primary residues. First falsify any proposed bound on the NC-08 source and trace which precise hypothesis fails. The bound should exploit exact nonbirth c_n=H_n r_n+floor(b theta_old) on plateaus (and exact changes at births), not just count events or center the retained frame. Maintain full signed forces and integer windings, not merely phases; explicit g=0 mass, theta/H and actual analytic tail bounds; exact word truncation, finite interval rounding and Gamma omitted-age/normalizer debts. If the proposed estimate cannot distinguish the authentic source from the shadow, stop rather than promote the absolute cancellation.

Replay: python research/2026-12-25/principia_navigationis_causalis/probe.py [--full].
