# PRINCIPIA SELECTOR — frozen-prime aperture, reverse clock martingales, and the signed valuation frontier

Research-only child of #771 at efc6dd6260f0127a13e059901f2ffe607e5b383d. Read #770 SS, #768 CV, #765 VT, #764 CS, #767 TC and #769 UNIT_COUNT/PASCAL_SQUARE as donors, not independent witnesses. Main at a050f794e65363fd52d619068240e853390bd98a. Original four signed lanes, literal zero seed and canonical frontier unchanged. The aim is to attack the actual temporal-power bound, not assume generic mixing or relabel normality as a proof.

## SE-01. A larger authenticated frozen packet and a one-dimensional CRT aperture

Let b=16, g(n)=15r(n), r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), R_0=0, R_n=bR_(n-1)+g(n). Let D be the odd common denominator of all g(n), 1<=n<2B, and write A_n=[D R_n]_D. Work on a dyadic shell B<=n<2B. Put
    P=prod {p prime: 4B<p<=8B-7, p=1 mod4}.
For sufficiently large B these primes each occur to exact exponent one in D. Indeed p itself is an active lane address: n_p=(p+7)/8 for p=1 mod8, or (p+3)/8 for p=5 mod8. In either case n_p<=B. The multiples 2p and 3p have inactive residues mod8; 4p>16B, and p^2>16B. Thus throughout the entire shell the literal primary phase register is
    Z_p(n)=[(D/p)^(-1) A_n]_p
          =s_p b^(n-n_p) mod p, s_p=60 or -15 respectively.
In particular it is a unit. The fixed-modulus prime number theorem in progressions gives log P=(2+o(1))B, as the interval length is (4+o(1))B and the density is 1/2. The previous CV-05 packet was narrower; this enlargement is useful because log P exceeds (B/2)log b. Classical PNT input; no short-interval or moving-modulus conjecture.

For any nonempty subpacket F|P put Q=D/F. Condition the uniform Galois frequency a in (Z/DZ)^* on any one fixed unit value a mod Q. For any contiguous block of length L inside the shell, beginning at s, all actual rational phase conjugates on this fiber have the EXACT form
    {a R_(s+i)}={c_i+b^i t}, 0<=i<L,
where c_i=[a A_(s+i) F^(-1)]_Q/Q is fixed by the retained complementary coordinates, and t=u/F ranges uniformly over units u mod F. This follows from CRT and the frozen primary evolution; the coefficient of a mod F at the start is a unit, so u is a bijective reparameterization. There are no independent draws for different clocks. Conditioning here is on EMBEDDING coordinates of a single authentic rational source, not on the chronological random clock; the two must not be conflated with CV-05's clock identifier. The literal selected observation a=1 is one member, not an expectation.

## SE-02. Reverse martingale and exact primary-fiber concentration

Use K(t)=B_2({t}), K_*(t)=K(t)-b^-2 K(bt), C=K_*(0)=85/512. Its nonzero Fourier weights are exactly those on h not divisible by b. Consequently |K_*|<=C, it is (1+1/b)-Lipschitz, and the sum of its b equally spaced translates is zero. These facts also follow from the explicit spline in SE-04.

For a fixed block and lag 1<=d<L set
    f_i(t)=K_*(c_(i+d)-c_i+(b^d-1)b^i t), i=0,...,L-1-d,
    c_d(t)=L^-1 sum_i f_i(t).
Under the *Haar comparison* t on T, let G_i=sigma({b^i t}), a decreasing filtration. f_i is G_i measurable and E(f_i|G_(i+1))=0: the b inverse branches have equal weights and b^d-1 is a unit modulo b. In decreasing i these are bounded martingale differences, even though the forward histories overlap and the shifts c_i are arbitrary fixed complementary phases. In particular their conditional exponential moments are bounded by exp(lambda^2 C^2/2) by convexity on [-C,C] and cosh x<=exp(x^2/2); iterate conditional expectations in reverse order, optimize lambda and take both signs. Hence
    Haar{|c_d|>=a} <= 2 exp(-L^2 a^2/[2 C^2(L-d)]).
This is NOT a probabilistic assumption about the selected BBP seed.

To transport to the actual finite fiber, for any circle Lipschitz function f, inclusion-exclusion over divisors of squarefree F gives
    |phi(F)^(-1) sum_(gcd(u,F)=1) f(u/F)-int f|
       <= Lip(f) 2^omega(F)/phi(F).
Indeed the complete M-point equally spaced sum differs from M int f by at most Lip(f), and sum_(d|F) mu(d)F/d=phi(F). The c_d Lipschitz constant is <=(1+1/b)(b^d-1)sum_(i<L-d)b^i/L <= const_b b^L/L. Majorize 1_{|c_d|>=a} by the continuous ramp that is zero for |c_d|<=a/2, one for |c_d|>=a, and linear between. Its Lip is <=2 Lip(c_d)/a. Therefore the conditional actual CRT fraction obeys
    Pr_F(|c_d|>=a) <= 2 exp(-L a^2/(8C^2))
                   + O_b(b^L 2^omega(F)/(L a phi(F))).          (SE-TAIL)
All constants uniform in the retained complementary residues, actual block start and lag. No denominator or phase randomly substituted for the actual source; variation is explicitly only a common arithmetic embedding on F.

For F=P and L=B/2, log phi(P)=(2+o(1))B and 2^omega(P)=exp(o(B)). Fix 0<delta<1 and a=B^(-delta/2). The quadrature error is exp(-c'B) for any c'<2-(log b)/2, eventually (with polynomial prefactors absorbed). Union over the two half-blocks and their lags proves that outside conditional fraction
    O_b(B exp(-c_b B^(1-delta)) + exp(-c'B))
all their lag coefficients have absolute value <=a. Here c' can be any smaller positive constant as above. On each block QN-PURITY gives Lcal_L<=C^2+2L a^2. The full shell power density is pointwise bounded by the sum of the two normalized half-block power densities by the Hilbert triangle/Cauchy inequality; its squared integral is at most twice the sum of their squared integrals. Thus the actual common-embedding shell purity Lcal_B is <=4C^2+4 B^(1-delta) outside that exceptional set. This is exponential rarity of a large purity ON A DECLARED FIBER, including all complementary information, not a proof of the selected value. The constants are not presented as optimal.

The result has an honest information-theoretic boundary. If another probability Qpost on the declared fiber has relative entropy D_KL against its uniform distribution, then for any event E with uniform probability p in (0,1),
    Qpost(E) <= (D_KL+log2)/log(1/p)
by applying the log-sum inequality to E and its complement. A Dirac at the literal identity has D_KL=log phi(P)~2B; the exponentially rare bound with exponent B^(1-delta) cannot exclude it. One cannot replace the selected point by a posterior of low information cost without a new source theorem.

## SE-03. Even one free prime supplies a conditional reference, but not selection

For arbitrary nonempty F|P the Haar comparison mean block primitive energy is exactly C/L: diagonal terms give C and every distinct pair has a nonzero integer phase multiplier b^j-b^i, so its integral is zero even with arbitrary shifts. The block energy as a function of t has Lip <=const_b b^L/L by summing the pairwise differences of the multipliers and using sum b^i. Transfer by the previous totative quadrature. For dyadic B, choose L the largest power of two <=min(B, log_b F/2) for sufficiently large B (and at least 1). Then L divides B and is at least const_b log B since F>=4B. Convexity of the squared Hilbert norm bounds the full-shell primitive energy by the average of the block energies. Hence, uniformly over every retained complementary embedding,
    E_F E_*(mu_B(a)) <= C/L + O_b(b^L 2^omega(F)/(L phi(F))).
Because each p|F is >4B, phi(F)=F exp(-O(omega(F)/B)), and 2^omega(F)<=F^(log2/log(4B)); b^L<=F^1/2. In particular the mean is O_b(1/log B) even with ONE free prime. A fixed nonzero bias is exceptional on every such one-prime line, but this does not preclude an exceptional common point. A singleton set in a Cartesian product already satisfies that line-wise rarity property. This matters for the finite observer: retaining virtually all other arithmetic data is consistent with a good conditional average, but the source selection remains a different obligation.

Hostile source control: keep exactly the four-pole forcing and choose an alternative rational initial R_0 with denominator 3^k, close enough to -15pi/16 that the completed orbit is uniformly close to zero throughout any prescribed finite shell. Such a seed exists by rational rounding using a finite BBP interval; it is allowed to depend on the shell. For all packet primes, the added b^n R_0 is p-integral, so the frozen Z_p are IDENTICAL to the original. The extended denominator includes 3^k but retains the same squarefree packet. SE-TAIL still applies, while the selected identity embedding for this changed seed is near the lock. This is a counterexample to inferring the actual selected statistic solely from the frozen packet, fiber size, or uniform conditional rarity. It does not obey the literal zero-seed passport and does not decide pi normality.

## SE-04. The selected lag sum retains an exponentially large denominator

This is an unconditional SELECTED arithmetic result, not a conditional expectation. For either half-shell of length L=B/2 write D,A_n as above (same D for both), and put Lambda=(b^2-1)D. For d=1,...,L-1 and 0<=i<L-d let
    A_(i,d)=[A_(s+i+d)-A_(s+i)]_D,
    j_(i,d)=floor(b A_(i,d)/D), k_(i,d)=2 j_(i,d)+1-b,
    u_(i,d)=Lambda+6[b k_(i,d) A_(i,d)-j_(i,d)(j_(i,d)+1)D],
    S_d=sum_i u_(i,d), W_d(X)=sum_i k_(i,d) X^i.
All entries are exact integers from the actual recurrence. On j/b<=x<(j+1)/b, direct expansion gives
    K_*(x)=C+[(b(2j+1-b)x)-j(j+1)]/b^2.
Hence u/Lambda=K_*(A/D)/C, |u|<=Lambda, and the actual signed lag coefficient c_d=C S_d/(L Lambda). The coefficients of W_d are odd and bounded in absolute value by b-1. Thus W_d(b) is odd, nonzero, and |W_d(b)|<=b^(L-d)-1.

For p|P, the exact frozen residues in SE-01 yield
    u_(i,d) = 6 b (D/p) Z_p(s) (b^d-1) k_(i,d) b^i mod p,
    S_d = 6 b (D/p) Z_p(s) (b^d-1) W_d(b) mod p.
Every p not dividing (b^d-1)W_d(b) is large enough to make both u and S units. The product of discarded packet primes divides the absolute value of that nonzero integer, which is <b^L. The retained product P_d therefore satisfies, uniformly in every lag and either half-shell,
    log P_d >= log P-L log b = (2-(log b)/2+o(1))B.
All these primes occur to exponent one in Lambda; none divides L or the fixed numerator/denominator of C for large B. Consequently
    den(c_d) >= P_d, and c_d != 0.                            (SE-NONZERO)
This is an actual arithmetic rigidity of the dense signed lag sum, with no summation over embeddings. It establishes an exponentially deep finite rational distinction from exact white noise. It does NOT bound the real magnitude away from zero at fixed tolerance. The common denominator D has log D=O(B), since it divides the odd lcm through 16B; c_d can be as small as exp(-O(B)). No nonnormality inference. The new signed digit polynomial is a concrete algebraic target for improving a bound on the true numerator.

## SE-05. Replace squared temporal purity by an exact positive rational product

Define, for a length-L actual block, X_i=u_(i,d)/Lambda, normalized lag sum s_d=sum_i X_i=S_d/Lambda, and the positive rational number
    M_d=prod_(0<=i<L-d)(1+s_d X_i/(2L))
       =prod_i (2L Lambda^2+S_d u_(i,d))/(2L Lambda^2).
Define M_block=prod_(d=1)^(L-1) M_d. Every factor lies in [1/2,3/2]. On this interval log(1+t) is between t-t^2 and t (for |t|<=1/2, by differentiation). Sum t=s_d^2/(2L); sum t^2<=s_d^2/(4L) since |X_i|<=1 and at most L terms. Thus
    s_d^2/(4L) <= log M_d <= s_d^2/(2L).
In particular every M_d>=1, and SE-NONZERO makes each M_d>1 eventually. Since c_d=C s_d/L and Lcal_L=C^2+2 sum_d c_d^2,
    L(Lcal_L-C^2)/(8C^2) <= log M_block
                         <= L(Lcal_L-C^2)/(4C^2).             (SE-PRODUCT)
No logarithmic approximation or randomness is used. The tilt s_d/(2L) is chosen from the actual data, so M_d is NOT a fixed predictable martingale with mean one. This is an algebraic conversion of the selected sum of squares. The fixed-tilt martingale proof in SE-02 is separate.

On dyadic shells the TWO actual half-block products having log M_block=o(B^2) are equivalent to base16 normality. Sufficiency: SE-PRODUCT gives each half-block purity o(B); the two-block inequality of SE-02 gives full purity o(B), and #771 QN-06 pays normality. Necessity: normality gives Haar limiting laws on each fixed proportional block by subtracting prefix sums; QN-06's fixed-lag Fourier and nonatomic spectrum argument applies verbatim, giving each block purity o(B), and SE-PRODUCT applies. This is a new exact arithmetic interface for the existing selected gate, not a proof of its vanishing.

The primary advantage is that the remaining estimate is a signed valuation balance of positive integers:
    log M_block = sum_p [sum_(i,d) v_p(2L Lambda^2+S_d u_(i,d))
                      - L(L-1)/2 v_p(2L Lambda^2)] log p.
For every good p|P_d in SE-04, both S_d and u_(i,d) are units and p does not divide 2L. The numerator factor is a unit, while v_p(2L Lambda^2)=2. Each such lag factor contributes exactly -2 to the signed exponent. In total this explicit known negative sector has magnitude at least
    2 sum_d (L-d) log P_d >= (2-(log b)/2+o(1)) B L(L-1)
which is Omega(B^3). The full log product is nonnegative and O(B^2) from SE-PRODUCT (or the factor bounds), so huge positive contributions from other factors must compensate to leading order. The required NEW source estimate is that their net residual is o(B^2), i.e. cancellation at one further scale, not simply that the leading cubic terms balance. Do not discard numerator primes not in the original denominator or count this negative contribution alone as a real bound; the product formula forces the rest. The rational product is also not a physical partition function or an Euler product of Riemann zeta. It is an explicit candidate for modular/resultant/valuation analysis, with selected signed digit polynomial W_d as an input.

## SE-06. Proof priorities, controls, and validation

The best immediate attack is the SELECTED residual: either prove log M_block=o(B^2) for the two actual blocks, or derive a deterministic bound on their actual c_d using the source-specific signed polynomial and the original primary complement. Exponential rarity on fibers is a reference and an obstruction map, not selection. A new lemma connecting the literal identity to those exceptional sets must be validated against the changed-seed lock. Do not spend the whole next round proving generic mixing again.

Useful parallel routes: (i) derive further selected modular identities for S_d and joint numerator factors, control their signed valuation balance without unproved independence; (ii) analyze the actual frozen CRT offset u_s/F with complementary phases fixed and compare to the exceptional intervals from SE-TAIL, but do not infer avoidance from size alone; (iii) exploit #769's arbitrarily slowly growing local time blocks to seek direct short-filter cancellation, rather than all middle lags at once; (iv) seek source-authenticated analytic inequalities for #770 A(q), including its integrated boundary, that do not amount to presupposing normality; (v) audit #771's temporal equivalence and #765/#768 transport hypotheses. A full proof of any genuinely sufficient selected bound must be independent of the comparison Haar input and carry all orders of limits. #767's signed ternary chirp can help only with a bound on its actual complementary pairing. See MOONSHOT.md for the Codex execution plan.

Validation: run python probe.py. The initial narrower-packet run used (5B,7B), L=B/8, B=32,64,128,256,512; it passed 44,032 actual primary identities, 124 CRT checks, 2,666 kernel identities and 145,868 selected negative-prime factor checks. The final widened packet run uses L=B/2, B=16,32,64,128,256 and passed 204 exact reverse-preimage identities, 23,328 actual frozen source checks, 248 selected CRT checks, 10,788 exact kernel/product-factor checks, and 618,334 negative-prime factor modular checks. For L<=16 the complete integer product is checked against its denominator power; larger blocks test factors directly. Float log1p displays and log-bound comparisons are diagnostics only; inequalities have paper proofs. No pi digit oracle, no fitted asymptotics. The receipt tests the first half-block of each shell; the proof covers both, and independent second-half, non-dyadic, changed-seed and larger-scale replay remains a requested holdout. No full repository checkout, root/provenance/Lean campaign, CI claim or independent referee. Classical references: fixed-modulus PNT (Ze'ev Rudnick, Primes in Arithmetic Progressions: Fixed Modulus, https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf); bounded martingale concentration (Azuma-Hoeffding, proof included above). No priority claim.

Ledger: SE-01 exact source/CRT identities and PNT asymptotic; SE-02 paper-proved conditional concentration; SE-03 exact conditional reference bound and logical countermodel; SE-04 proved selected nonvanishing and denominator bound; SE-05 proved rational product equivalence and explicit negative valuation sector. Selected net valuation cancellation, selected exceptional-set exclusion, QN-SELECT, SS-SELECT, D_B(v_B), M_B, TARGET PS, R0/R1, pi normality and RH remain OPEN. No physical quantization claim.
