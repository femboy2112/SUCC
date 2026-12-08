# TF-01–04 — Fresh injection rigidity and the source-reconstructing talisman

Parent #744 b26a649be9081c8541bcc6ad5847176cb749a3c7. Read MH-01–05, #646 BC-0/3, #709 CC-03/04, #733 BP-01–03 and #734 RZ-06 at 239d287addf6b63b60ba91e1c8c157ed3982f6c1; related #745 and #746 are read-only parallel work. The original source remains r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_n=16U_(n-1)+r(n). The comparison class below withholds the weights but supplies a strong authenticated signature. No claim of independent verification of all inherited results.

## TF-01. A local, finite, arithmetic reconstruction contract

Let D(n)=(2n-1)(4n-1)(8n-7)(8n-3) and J_n=lcm of these four positive odd factors for n>=1. Pairwise gcds are one except gcd(2n-1,8n-7)|3 and gcd(4n-1,8n-7)|5, as follows by subtracting integer multiples of the linear factors. Thus J_n|D(n), D(n)/J_n<=15, and J_n asymp n^4. The authentic forcing is (120n²-89n+16)/D(n), belongs to J_n^-1 Z, and 0<r(n)<=4/n². For example n=1 gives 47/15<4; for n>=2 each factor is at least respectively (3/2)n,(7/2)n,(9/2)n,(13/2)n, while the numerator is <=120n². These inequalities give the bound. Positivity follows from the original numerator.

Let an unknown comparison history V satisfy V_0=0, V_n=16V_(n-1)+a_n/J_n, a_n integer, 1<=a_n<=T_n=floor(4J_n/n²). Assume all relevant past states are 2-integral, as they are by the recurrence. The observer is given the repeated step-two valuation contract of MH-01:
    v2(Delta_2^m V_t)=2m-1+v2(m!)=:s_m,
for every t>=0 and m>=1 (or just the specific instances used below). This is a substantial source axiom, not a consequence of polynomial denominator size or mere clock isometry. The literal original satisfies it by MH-01.

For n>=2m, put Q_m=2^(s_m+1) and
    P_(n,m)=sum_(i=0)^(m-1) (-1)^(m-i) binom(m,i) V_(n-2m+2i).
The exact signature is equivalent to Delta_2^m V_(n-2m)=Q_m/2 mod Q_m, since a 2-integral rational with valuation s_m has precisely that residue. Hence
    a_n = J_n [Q_m/2 -16 V_(n-1)-P_(n,m)] mod Q_m.       (TF-1)
All past rational values are evaluated modulo Q_m using their odd denominators. The current unknown numerator appears with unit coefficient. No unwrapped current state is supplied. If Q_m>T_n there is at most one candidate in the positive bounded interval. If a candidate exists, it is the least nonnegative residue and must lie in [1,T_n]; otherwise this declared model/record combination is inconsistent.

For n>=32, m=ceil(log2 n)+6 satisfies 2m<=n and Q_m>=2^(2m)>=4096 n²>4J_n/n², since D(n)<512 n^4. Thus the observer needs O(log n) previously retained states, each known modulo an explicitly O(log n)-bit binary modulus. This is a local reconstruction of the fresh scalar from a paid signature and the past, not a method to acquire arbitrary inaccessible past readings. The precision can be obtained by replaying the already recovered rational injections; resource use for that replay must be charged. Given the authentic prefix through n=31, induction with TF-1 reconstructs the whole selected rational sequence. This conditional uniqueness does not infer the signature from finite observations.

## TF-02. Exact local dual deficit and critical depth

At the authentic past, write a*=J_n r(n), an integer in [1,T_n]. Every candidate satisfying the order-m constraint is a*+Q_m k in this interval. Therefore the number of surviving candidates is exactly
    C_(n,m)=1+floor((a*-1)/Q_m)+floor((T_n-a*)/Q_m).      (TF-2)
Since Q_m divides Q_(m+1), these sets are nested; agreement at the largest order implies agreement with all smaller orders at that same endpoint, conditional on the identical authentic past. The structural dual volume can retain this count or log2 count, not a posterior probability unless a prior is supplied. For fixed n the first order giving unique recovery may depend on a*; a uniform sufficient threshold is Q_m>T_n. For Q_m<=T_n/2 every authentic a* has at least one other allowed candidate. Since T_n asymp n² and s_m+1=3m-s_2(m) (Legendre's identity; s_2 counts binary ones), the least uniqueness depth and the uniform sufficient depth both have asymptotics (2/3)log2 n+O(log log n). The restriction n>=2m holds eventually. These are counts for THIS lattice instrument, not general query-complexity lower bounds or global histories extending each candidate.

If a comparison path matches all prior states but differs at n, the difference of the two order-m expressions is exactly its fresh forcing difference. Under both signature contracts it is divisible by Q_m in Z_2. If both satisfy the same denominator and positivity bound, the integer numerator difference is a nonzero multiple of Q_m, impossible once Q_m>T_n. More generally a rational change delta with odd denominator dividing J_n is detected whenever 0<|delta|J_n<Q_m. This is the finite first-departure separator, not a proof that any statistical nonnormality witness generates a changed injection.

## TF-03. Infinite source grammar collapses to six coefficients

Suppose now V is an all-clock comparison history under the full TF-01 hypotheses. Set f(n)=V_n-16V_(n-1) and p(n)=D(n) f(n) in Z for n>=1. Its absolute real size is O(n²). For every j>=1 the two repeated state differences in Delta_2^j f(n) have the same valuation s_j, and multiplication of the older difference by 16 raises valuation by four; thus v2(Delta_2^j f(n))=s_j. At j=0 f is integral.

The polynomial D(n+2t) has integer coefficients divisible by 4^i at degree i: its four factors are affine with slopes 4,8,16,16 in t. A degree-i monomial's jth unit difference is divisible by j! (surjections/inclusion-exclusion, equivalently Stirling numbers), and vanishes for i<j. Therefore v2(Delta_2^j D(n))>=2j+v2(j!). The discrete product rule, obtained by iterating Delta(fg)=(Delta f) times shifted g + f times Delta g, now yields, for m>=1,
    v2(Delta_2^m p(n)) >= 2m-1+v2(m!).                  (TF-3)
Indeed each term with j differences on D has the binomial factor binom(m,j) and the indicated divisibilities, also when m-j=0 by integrality. The one-bit-weaker bound in TF-3 (rather than 2m+v2(m!)) is sufficient; we do not claim a stronger product valuation.

For n=1 or 2 fixed, the integer Delta_2^m p(n) has absolute value <=C(n+2m)^2 2^m, while a nonzero such integer has magnitude at least 2^(2m-1+v2(m!)). Eventually the latter exceeds the former. Thus all sufficiently high differences at each of the two base clocks vanish. The finite Newton expansion
    p(n+2k)=sum_(j<=k) binom(k,j) Delta_2^j p(n)
then gives a rational polynomial on each parity. Its O(k²) real growth forces degree <=2. There are at most six rational coefficients, even though no finite-dimensional weight family was assumed. This uses exact infinite mixed constraints, not a finite polynomial fit. A parity-dependent quadratic numerator is a legitimate control for this conclusion alone, and need not meet the full anchor and mixed signature.

If one separately assumes a single restricted analytic 2-adic extension of f on the full unit disk, then D f is a restricted series and the odd-parity polynomial agrees with it on a sequence converging to an interior point. The analytic identity principle (expand about that point and compare its first nonzero coefficient) makes the two parity polynomials identical. This additional analyticity is unnecessary in the next result.

## TF-04. The original source is selected by the cofinal anchor theorem

This step explicitly inherits the paper theorem RZ-06 of #734, including its Baker–Brumer input through BP-02. It is not a new independent proof of those deep results.

Each parity's quadratic numerator divided by D is a proper rational function with four distinct simple poles. Partial fractions give rational coefficients in the four denominators 8n-a, a=7,4,3,2. Combine consecutive injections:
    R(k)=16 f(2k-1)+f(2k), V_(2k)=256 V_(2k-2)+R(k).
This is precisely a regular width-16 block grammar, numerator polynomial W of degree <=14, with support only at one-based lanes {1,4,5,6,9,12,13,14}. Its absent lanes are structural, not chosen by a fit. The blocked zero-seeded state extends continuously to Z_2: the Newton series for k->V_(2k), with coefficients Delta_2^m V_0 of valuations s_m tending to infinity, converges uniformly on Z_2. Indeed binom(k,m) is continuous and integral on Z_2 by density of nonnegative integers and continuity of its rational polynomial. At every natural k the expansion is the exact finite Newton identity. Thus the hypotheses of RZ-06 at k=2 are met.

RZ-06 implies W=(16+t^8)(lambda P+mu Z), where P=4-2t³-t⁴-t⁵ and Z has coefficient 1 at t^6. The absent lane 7 forces mu=0. Comparing the disjoint simple poles of the blocked rational injection identity yields f(n)=lambda r(n) separately on both parities. The first two envelopes give 47lambda and 106lambda integral, since J_1 r(1)=47, J_2 r(2)=106. Their gcd is one, so lambda is an integer. Positivity forces lambda>=1 and f(1)<=4 implies lambda=1. Thus the all-clock contract uniquely selects the literal original source without supplying its weights. No empirical normality input is required. This identifies the program, not the statistical behavior of its orbit.

An alternative conditional-free (relative to MH-01) source reconstruction uses TF-03 and six exact numerator readings, three at distinct clocks of each parity; no deep period/anchor theorem is then needed. The source rank proof and calibration are in OBSERVER.md.

Status: TF-01–03 exact elementary paper deductions; TF-04 exact deduction conditional on the inherited RZ-06 theorem and its hypotheses. All-clock contracts are mathematical hypotheses verified for the literal source by the referenced proofs, not established for unknown physical carriers by a finite probe. The exact local decoder, nested counts and finite polynomial/block identities have separate executed receipts. The full normality assertion remains OPEN.
