# BF-04–07. From multiplicative causal observers to a genuine arithmetic saving

Write b=16, e(t)=exp(2pi i t), U_0=0, U_n=b U_(n-1)+r(n), with literal
r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).
The inherited BBP identity is x_n=b^n pi/16=U_n+T_n, 0<T_n<=47/[225(n+1)^2]. All observations below use the literal source; any altered seed is separately labelled. Let a_h(n)=e(h U_n), h fixed nonzero integer. Define C_(p,q,h)(N)=N^-1 sum_(n<=N) a_h(pn)overline{a_h(qn)}.

## BF-04. A finite weighted prime-bank theorem and the correct strength of the target

For ANY sequence |a(n)|<=1, finite distinct prime bank P of size m and least prime p0, set L=sum_(p in P)1/p, omega(n)=sum_p 1_{p|n}, K=floor(N/p0), A_N=N^-1 sum a(n). Let v(j)=sum_(p in P: pj<=N) a(pj), j<=K. Then
\[
T=N^{-1}\sum_{j\le K}v(j)=N^{-1}\sum_{n\le N}a(n)\omega(n),\quad
|LA_N-T|^2\le V_N=N^{-1}\sum_{n\le N}(\omega(n)-L)^2.
\]
Expansion using floor(N/p)/N and floor(N/pq)/N gives V_N<=L-sum_p p^-2+2Lm/N (use floor upper bounds for E omega² and lower for E omega). Define G=N^-1 sum |v(j)|². Cauchy–Schwarz gives |T|²<=(K/N)G. Moreover
\[
G\le \sum_p\frac{\lfloor N/p\rfloor}{N}
+2\sum_{p<q}\frac{\lfloor N/q\rfloor}{N}\operatorname{Re}C_{p,q}(\lfloor N/q\rfloor)
\]
with C for this tape, terms with floor=0 defined as zero; equality for |a|=1. The off-diagonal signs are retained, and the whole right side is nonnegative. This gives the exact finite mean bound
\[
|A_N|\le L^{-1}\left(\sqrt{V_N}+\sqrt{(K/N)G}\right).
\]
For a fixed bank with every distinct pair C->0, limsup |A_N|<=(1+p0^-1/2)/sqrt L. By divergence of prime reciprocals, take finite banks with arbitrarily large L AFTER the N limit. Thus pair orthogonality for all pairs, or just pairs among sufficiently large primes, suffices for mean zero. This is the f=1 consequence of Kátai's criterion, derived here without invoking a more general multiplicative-function theorem. Applied to each h and paid T_n error, Weyl gives base-16 normality. A weaker signed aggregate suffices: if for a sequence of finite banks L->infinity, limsup_N G=o(p0 L²) (bank limit), then mean zero. Conversely persistent |A_N|>=eta forces G>=(N/K)(L eta-sqrt V_N)_+² along that subsequence if K>0. This is a quantitative collective coherence requirement, not a proof of any fixed pair's cancellation. Use signed Gram sums instead of overpaying every pair if possible.

**Strictness of the pair criterion (normal countermodel, existence proof).** Fix distinct primes p,q. Assign independent uniform base-16 digits to each positive integer core c coprime to pq. Define d_j for j>=1 by the digit of core j/(p^v_p(j) q^v_q(j)); choose d_0 arbitrarily. Interpret d_j as the leading digit of {16^j x} (the digit at position j+1). For a fixed word length w, a consecutive block has two positions with the same core only when that core <=w-1, since the difference is a nonzero multiple of the core. There are O_w(log² N) such positions and exceptional blocks in the first N. Other blocks have expectation 16^-w for each prescribed word. A core appears O(log² N) times among j<=N+w. Each word indicator shares core variables with at most O_w(log² N) other indicators. Hence variance of its empirical count is O_w(N log² N); expectation is N/16^w+O_w(log² N). Chebyshev on N=k² gives summable failure probabilities for each fixed positive error tolerance. Borel–Cantelli, interpolation between squares using bounded indicators, and a countable intersection over words/tolerances prove normality almost surely. But d_(pn)=d_(qn) for every n, so the fractional phases lie in the same first-digit cell and Re e(16^(pn)x-16^(qn)x)>=cos(2pi/16)>0. Thus this normal x does NOT satisfy the prime-pair criterion for h=1. No assertion that this is pi, and no exact BBP source perturbation is implied. This countermodel corrects any proposed equivalence of normality and full FUCC orthogonality.

## BF-05. An authentic primary sector on every prefix, without synchronizing two fresh birth clocks

Fix 1<p<q (genuine primes for BF-04), and a fixed odd prime ell>max(q,5). For each N choose k minimal positive with D=ell^k>=8qN. Let T be the FIRST positive forcing clock with D dividing some lane denominator 8j-a, a in {7,4,3,2}. Existence and bounds:
\[
qN<T,\qquad T\le(D+1)/2,\qquad D<8\ell qN
\]
for all sufficiently large N (the last strict inequality follows by minimality). The first bound uses 8T-a>=D; the second uses lane a=4 at j=(D+1)/2. At T at most one lane is divisible by ell (differences <=5); its numerator coefficient is ell-unit and its denominator is <ell D by the upper bound and ell>=7, so valuation is exactly k. Earlier denominators have depth <k. The literal recurrence therefore has v_ell(U_T)=-k: its previous term is ell-adically less singular, cannot cancel this injection. This holds for all prefixes and supplies the actual distinguished terminal numerator, not a random prime charge. T=O_{ell,q}(N) is a mathematical future-clock/leader cost, not zero-cost causal access.

Write U_T=A/L0 in lowest terms; L0 is odd from the literal combined source formula (the denominator (2n-1)(4n-1)(8n-7)(8n-3) is odd). Put E=L0/D, c=[A E^-1]_D, z=floor(U_T-c/D), f=U_T-z-c/D in [0,1). Then ell does not divide c. For any m<=T, t=T-m, define the CRT split
\[
P_m=[c b^{-t}]_D/D,\qquad F_m=[z+cD^{-1}]_{b^t}/b^t
\]
(inverses in indicated moduli, F=0 when t=0). The identity P_m+F_m=(z+c/D)/b^t mod 1 follows by multiplying by D b^t and reducing in the two coprime moduli. As x_m=b^{-t}(U_T+T_T), the circular error of U_m versus P_m+F_m is bounded by T_m+b^{-t}(f+T_T). Sum for m=pn or qn, n<=N: sum T_m=O(1), sum b^{-(T-m)}=O(1), so phasor mean error is O_h(1/N).

Define the actual common-reference primary and complementary tapes
\[
A_N(n)=e(h(P_{pn}-P_{qn})),\qquad B_N(n)=e(h(F_{pn}-F_{qn})).
\]
Both modulus one. Exactly
\[
A_N(n)=e\big(a(b^{pn}-b^{qn})/D\big),\quad a=[hc b^{-T}]_D,\qquad
C_{p,q,h}(N)=E_n A_N(n)B_N(n)+O_h(1/N).
\]
For fixed h and large k, cancel the fixed ell^v_ell(h) from a,D to get unit coefficient modulo M=ell^(k-v_ell(h)), M asymp N. The terminal complementary winding B_N depends on the original z and c, not on a fresh random choice. This construction differs from merely observing low prime rail marginals or selecting independent birth clocks.

## BF-06. Uniform stationary-phase estimate for the actual primary

We prove a self-contained prime-power polynomial character estimate. Fix 1<p<q<ell, ell prime, F(X)=X^p-X^q. For unit a mod M=ell^k and every multiplicative character chi of (Z/M)^*, claim
\[
\left|\sum_{x\bmod M,\ \ell\nmid x}\chi(x)e(a F(x)/M)\right|
\ll_{\ell,q} M^{3/4}.
\]
For k=1 the trivial bound is absorbed into the fixed ell constant. For k>=2 let s=ceil(k/2), d=floor(k/2), write x=y+ell^s t with unit y mod ell^s and t mod ell^d. The polynomial expansion mod M is F(x)=F(y)+ell^s t F'(y), since 2s>=k. On the subgroup 1+ell^s z the multiplication law is additive mod ell^d, so chi(1+ell^s z)=e(c z/ell^d) for some c mod ell^d. Thus the inner t sum vanishes unless
\[
g(y)=a y F'(y)+c=a(p y^p-q y^q)+c=0\bmod\ell^d.
\]
If it does not vanish its magnitude is ell^d. We bound the number of unit roots of g modulo ell^d by 2q ell^floor(d/2), uniformly in c. Mod ell there are at most q roots (leading coefficient unit). A simple root lifts uniquely one digit at a time. At a unit root with g'(y)=0 mod ell, g''(y)=a p²(p-q)y^(p-2) mod ell is a unit (use q² y^(q-p)=p²). Suppose three roots x_i in that same mod-ell class occupy distinct residues mod ell^ceil(d/2). Their second divided difference is sum_i g(x_i)/prod_(j!=i)(x_i-x_j). Every term has positive ell-adic valuation because each denominator has valuation <=2(ceil(d/2)-1)<d. But for a polynomial with integral coefficients the second divided difference is an integral polynomial of the three nodes, reducing to g''(y)/2 mod ell. This contradiction shows at most two classes mod ell^ceil(d/2) per multiple root. Each has ell^floor(d/2) lifts. Combining all mod-ell root classes proves the bound. The number of admissible y is at most that bound times ell^(s-d), so the full twisted sum is bounded by 2q ell^(s+floor(d/2))=O_{ell,q}(M^(3/4)). All constants depend on fixed clock scales and ell, not on the numerator or twist.

Let H=<b> in (Z/M)^*, J=ord_M(b). Each character of H extends to the finite abelian unit group (successively extend along cyclic cosets using complex roots). The indicator of H is the average of its annihilator characters. Consequently every unnormalized temporal DFT coefficient of f(n)=e(a F(b^n)/M) over J is bounded by the full twisted-sum bound above. For odd ell, writing j0=ord_ell(b), c0=v_ell(b^j0-1), the binomial valuation induction gives J=j0 ell^max(0,k-c0) (unit exponents preserve depth, ell multiplication raises by one). Hence J asymp_ell M. Fourier inversion and the geometric series bound on every consecutive interval I and arbitrary real tilt theta yield
\[
\left|\sum_{n\in I} f(n)e(-\theta n)\right|
\ll_{\ell,p,q}M^{3/4}(|I|/J+\log(2J)).
\]
Indeed separate the nearest of the J frequencies to theta (bound |I|), and sum inverse circular distances of all others (O(J log(2J))), paying the 1/J DFT normalization. On the actual BF-05 primary, M asymp N and |I|<=N. We obtain the unconditional all-prefix estimate
\[
\sup_{\theta,I\subset[1,N]}
\left|\sum_{n\in I} A_N(n)e(-\theta n)\right|
\ll_{\ell,p,q,h}N^{3/4}\log(2N).
\]
This is a new arithmetic sector bound, not a bound on the product with the selected winding. It also holds for any matched terminal unit c; the flat primary estimate alone cannot select the original zero.

## BF-07. Projection away from actual low forward FUCC observations

If the reference clock [1,N] is partitioned into K consecutive pieces, and a bounded test v(n) on each piece is a function of n mod R (possibly chosen after seeing actual data), Fourier expansion of its periodic extension has normalized coefficient l1 norm <=sqrt R by Parseval/Cauchy–Schwarz. Extend missing residues by zero. BF-06 yields
\[
|E_n A_N(n)v(n)|\ll K\sqrt R\,N^{-1/4}\log(2N)
\]
for |v|<=1. This controls the whole declared nonlinear readout algebra, not merely individual moments; it does not assume independence.

Here is a native family of such algebras. Let L_T be lcm of the forcing denominators through T (use unreduced lane odd parts or reduced source denominators; at primes lambda>=7 they have identical maximal depths). Fix a bank of s odd primes lambda>=7. Let Q_lambda=lambda^K_lambda be its exact maximal depth by T; Q_lambda asymp_lambda T by BF-05's birth-window argument (largest power <=8T, and a power <=2T-1 already occurs in lane 4). Choose m_lambda=lambda^j_lambda<=Q_lambda. The genuine forward port is V_lambda(m)=[Q_lambda U_m]_(m_lambda), with co-moving u_lambda(m)=[b^-m Q_lambda U_m]_(m_lambda). All are defined since the remaining denominator is a lambda-unit. Then
\[
u_\lambda(m)-u_\lambda(m-1)=[b^{-m}Q_\lambda r(m)]_{m_\lambda}.
\]
It is zero unless some lane at m is divisible by lambda^(K_lambda-j_lambda+1). There are O(1+m_lambda) marked updates over 1<=m<=T by the explicit congruence classes and Q_lambda asymp T. Split reference n intervals where either sampled clock pn or qn crosses a marked update. Each mark causes at most one cut per sampled clock, K=O(1+sum m_lambda). Within a piece both u_lambda(pn), u_lambda(qn) are constant. The native paired forward port tuple is periodic in n modulo R=lcm_lambda ord_(m_lambda)(b)<=prod m_lambda (trivial m_lambda=1 omitted). Thus the sigma algebra G_N of piece index and all paired port values satisfies the bound above. Set m_lambda=lambda^floor(delta log_lambda N), delta=1/[4(s+2)]. For fixed bank, large N these depths are allowed; then K sqrt R=O(N^(1/8)), giving
\[
\left|E_n A_N(n)(\Pi_{G_N} B_N)(n)\right|
\ll N^{-1/8}\log(2N),
\quad \Pi_{G_N}=E[\cdot\mid G_N].
\]
Apply the bound to the conditional mean of the actual complement, which has modulus<=1, with no randomized registration. In particular C_(p,q,h)(N) equals the remaining high-resolution overlap E A_N(B_N-Pi B_N) up to O(N^-1/8 log N). This is an unconditional source-authenticated power saving for a growing low forward multiplicative observer sector on ALL prefixes. Every fixed bank admits the estimate, but no uniform growing-bank constants or sufficiency of these apertures are proved.

**Hostile same-forcing control.** Let Z=floor U_T and set a moving dyadic seed s_N=-Z/b^T. The same recurrence has U'_m=U_m+b^m s_N. For every odd prime the difference is integral locally, so all odd principal parts, including the full ell-primary at T, are unchanged. The completed comparison state is b^(m-T)({U_T}+T_T), giving C'_(p,q,h)(N)=1+O_h(1/N) by the geometric and source-tail sums. This does not satisfy the original zero seed, and is a shell-dependent seed, not a second admissible pi. It falsifies deriving full cancellation from any of the principal-part information alone. Some regular digits may distinguish it; do not assert identical regular ports. Compare CS-06–08 for extensive winding recovery. Even the exact sector bound does not settle selected winding cancellation.

Next theorem: derive a signed constraint on the literal B_N residual using the actual zero-boundary and inter-scale winding, perhaps via the common pair terminal and a third complexity-clock orientation. Retain every coefficient; prove the weighted aggregate BF-04 if pairwise estimates overpay. Compare exact locks, arbitrary artificial rail labels, a normal-but-pair-coherent countermodel, and fake primes/lane mutations before any claim promotion.
