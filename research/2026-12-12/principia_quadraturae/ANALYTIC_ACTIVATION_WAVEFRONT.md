# PRINCIPIA ACTIVATIONIS ANALYTICAE — binary Euler births, retained origins, and the moving prime wavefront

**Research continuation, 2026-12-13.** Author cue: derive the completed reflected-zeta probability sheets from original prime-power couplings; use the arithmetic activation wavefront, Chebyshev/binary relation, J*0, and the continuum Euler–Mascheroni/Oily boundary. Each prime's activation must preserve its original arithmetic address. Steelman: distinguish first prime births, binary exponent slots, all ordinary prime powers, and the moving support actually sampled by the reflected derivative order. Prove their coupling and the leading continuum cancellation; do not infer the all-depth sheet sign from a positive local reference. Parent 590385d5f8177720137dc960a22ea83a6d29ce68 on draft PR #915. Main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. AGENTS.md read. Additive only.

## Passport

Direct branch donors: ZETA_REFLECTED_ANCHOR.md ZR-01–08 (completed -1/2 reflection meaning -1 paired with 2, exact divisor Green law, Hausdorff sheets); SPECTRAL_CURVATURE_PASSIVITY.md CS-01–07 (binary variance and passive response); TRIGONOMETRIC_CUCC.md TG-01–07 (Chebyshev, compensated prime bands); REFLECTED_CUCC.md RF-01/02 (anchored reflection and generator); CAUSAL_LOGARITHMS.md CL-01–03 (Cayley/rapidity and Oily finite parts). Read-only historical donors: [ACTIVATIONIS #842](https://github.com/femboy2112/SUCC/tree/ed3d41f9ce0f66088e04f690428872d44a1ab0ae/research/2026-12-09/principia_activationis), WAVEFRONT.md blob a03413fbe30b85c3f15b33eaa9d58eb3e2626f51 (AC-01/02 actual divisor launch fan, Gamma factorial increments, neutral reference) and ARITHMETIC.md blob 00f37dd1aa6c8118edd6dae7327f665df5101b8f (AC-08 phase-blind graph control); [ORIENTATIONIS #799](https://github.com/femboy2112/SUCC/blob/63c60e25323190799a8c66b75da906e0c4f11c8c/research/2026-12-09/principia_orientationis/RAILS.md), OT-01–03, blob 3551719b9c652498c18c74b06d9ce92ebd0308dd (retained differential and exact local radix/Cayley transport); [DILATION ATOMS #754](https://github.com/femboy2112/SUCC/blob/957a2edd10d1564aaa8ec402e361a5a383130c44/research/2026-12-08/interferentia_dilation_atom/SIGNED_FILTER.md), DA-08–10, blob cb07f8e82ffc2a6683150b6b08450d3a30f41b3b (different Chebyshev BBP source filter, binary valuation and actual prime ports). #790, #757, #761 metadata also inspected. No claim to have audited all sibling proofs. No borrowed BBP phase law.

Classical inputs checked: NIST DLMF 25.2.1, 25.2.3, 25.2.4, 25.2.11 (https://dlmf.nist.gov/25.2): ordinary zeta Dirichlet series, alternating factor, Laurent/Stieltjes expansion, Euler product and its zero-free domain Re s>1. DLMF 5.9.16 (https://dlmf.nist.gov/5.9) for the digamma normalization. No nontrivial zero coordinates read or supplied. All coefficient asymptotics below use only the pole and analytic continuation on an unspecified small neighborhood of the closed Euler-side disk, not RH, a numerical zero-free strip, or a selected-zero model. The resulting asymptotic wavefront is a paper deduction; scholarly priority is unverified. Independent RH proof by SUCC remains unpaid; no physical nucleation, GR, ER=EPR, selected BBP normality, or Collatz conclusion follows.

## AA-01 — actual zero-origin divisor wavefront and binary carry (PROVED LOCAL)

At actual integer address n>=1 put F(n)=log(n!), F(0)=0. Unique factorization gives
    log n=F(n)-F(n-1)=sum_(d|n) Lambda(d),
    F(n)=sum_(d<=n) Lambda(d) floor(n/d),
where Lambda(1)=0 and Lambda(p^k)=log p for k>=1, zero at every other address. At each n, the previously emitted proper divisor weights determine the new residual:
    Lambda(n)=log n-sum_(d|n,d<n) Lambda(d).
Equivalently this is Mobius inversion. It is the original arithmetic launch fan, not a rule that a Chebyshev curve by itself decides primality. No division by zero or prime at n=0. For genuine prime powers, each new exponent has the source mark of its base prime; a repeated divisor incidence at a later multiple is not a fresh prime birth.

The Gamma clock admits a precise binary carry readout:
    log binom(2n,n)=sum_(d<=2n) Lambda(d) [floor(2n/d)-2 floor(n/d)].
The bracket is zero or one, namely the least significant binary digit of floor(2n/d), and is one for every d in (n,2n]. This is an exact signed-log identity: at every prime the exponent of the binomial coefficient is the sum of the carry indicators at its prime-power divisors. An old prime-power rail can contribute again. It is not an enumeration of only fresh primes. The whole factorial fan also satisfies the finite binary telescoping decomposition
    F(n)=sum_(j>=0) 2^j [F(floor(n/2^j))-2F(floor(n/2^(j+1)))].
All nonzero terms are finite. This is an integer-level Gamma/floor coupling; the separate Archimedean factor Gamma(s/2) in xi is not inferred from factorials by fiat.

## AA-02 — Euler binary exponent slots and exact Chebyshev transport (PROVED LOCAL)

For each authenticated prime p and nonnegative j, define the slot r_(p,j)=p^(2^j), alpha_(p,j)=log r_(p,j)=2^j log p. For Re s>1 the actual Euler product factors absolutely and locally uniformly:
    zeta(s)=prod_p prod_(j>=0) (1+exp(-s alpha_(p,j))).
Indeed the finite local product equals (1-p^(-2^m s))/(1-p^(-s)); the limit is the usual Euler factor. Every positive integer n is uniquely a product of a finite subset of these slots by ordinary unique factorization and binary expansion of its prime exponents. Each chosen slot is <=n, so the finite activation front r<=H contains the full encoding of every 1<=n<=H. Its finite subset-product support can also extend beyond H: it is not a natural-number prefix. Slot birth at p,p²,p^4,... is distinct from von Mangoldt emission at every p^k.

Each factor 1+exp(-s alpha)=2 exp(-s alpha/2) cosh(s alpha/2). Doubling j is therefore exactly the Chebyshev identity cosh(2x)=2cosh²(x)-1 in centered local coordinates; on imaginary x it gives ordinary cosine doubling. In the retained hyperbolic Cayley coordinate t=tanh(s alpha/2) the next depth obeys t->2t/(1+t²). This is the same algebraic doubled-rapidity chart as OT-01, with the indicated generator and domain; it is not a new physical Wick rotation or a proof of a law of prime spacing. The scale log p is inherited from the actual prime, not produced by a common initial zero.

For the normalized local germ at the convergent reflected anchor s=2, set
    B_(p,j)(x)=(1+exp(-(2+x)alpha))/(1+exp(-2alpha)).
Then B(0)=1, -B'(0)=alpha/(1+exp(2alpha)), and
    (log B)''(0)=alpha² exp(-2alpha)/(1+exp(-2alpha))².
The value of B-1 is zero at its origin while its derivative preserves the source mark. This is a precise retained-origin analogue of J*0, not the assertion J times the scalar 0 is nonzero. Equivalently B is the Laplace transform of a Bernoulli variable taking 0 or alpha. The complex phase of B(i theta) uses that declared sign.

For a finite m-bit local exponent register at s=0, normalization by 2^m yields the uniform distribution of k=0,...,2^m-1. Its log-derivative curvature in s is (log p)²(4^m-1)/12=(log p)² V_m/4, the CS-01 raw-clock normalization. The centered signed coordinate has the factor of four specified there. This neutral finite chart does not license evaluating the infinite Euler product at s=0.

## AA-03 — signed binary ladder restores the ordinary prime-power tape (PROVED LOCAL)

On the convergent half-plane, logarithmically differentiate each slot:
    -partial_s log(1+p^(-2^j s))
      =2^j log p sum_(ell>=1)(-1)^(ell-1) p^(-ell 2^j s).
For k=2^r u with u odd, the coefficient at p^-ks after summing all slots is log p times
    2^r - sum_(j=0..r-1)2^j = 1.
Hence the complete binary birth decomposition yields exactly the genuine von Mangoldt source -zeta'/zeta. The individual slot expansion is signed although the full prime-power weight is positive. Keeping only j<m yields coefficient 1-2^m 1_(2^m|k) in units log p, not a mere omission of all high exponents. The missing term is the logarithmic derivative of the remaining Euler factor with exponent 2^m s. This is the exact boundary correction. A fake prime slot at a composite destroys the unique product representation and the source normalization; the identity alone does not authenticate labels.

## AA-04 — the actual reflected Green integer law is a binary activation law (PROVED LOCAL)

At s=2 use independent Bernoulli bits E_(p,j) with
    Pr(E_(p,j)=1)=r_(p,j)^-2/(1+r_(p,j)^-2).
These probabilities are summable since the slots are distinct integers >=2 and sum r^-2<infinity. Almost surely only finitely many bits are nonzero (elementary union-tail bound or Borel–Cantelli). The random positive integer D=prod r^E has exactly
    Pr(D=n)=n^-2/zeta(2).
Proof: the probability all bits are zero is prod (1+r^-2)^-1=1/zeta(2); each prescribed finite subset changes the odds by the product of its r^-2. Unique arithmetic decoding gives the law on actual integers, no completion of the carrier required.

If all slots r<=H are retained and the rest are set to zero, D_H has normalization Z_H=prod_(r<=H)(1+r^-2). Its law is the full law conditioned on absence of every unactivated bit. Couple by the same actual bits; D_H differs from D only when at least one discarded slot is present. That event implies D>H. Thus
    TV(law D_H,law D)=1-Z_H/zeta(2)<=Pr(D>H)<=1/[zeta(2) H]
for integer H>=1. Equality at the first step holds because D_H is the conditional law on a finite subset support of the full law. This supplies a different exact cofinal coupling to ZR-02's primitive-order Green law, with the same ordinary integer distribution. The binary exponent bits are independent in this declared inverse-square ensemble. This is not a premise of independence between primes on a selected orbit, and it is NOT the completed xi spectral Hausdorff measure of ZR-04.

## AA-05 — explicit prime birth response in the squared reflected coordinate (PROVED LOCAL)

Retain ZR's notation a=3/2, A=a²=9/4, z=a sqrt(1-v), s=1/2+z, principal root near v=0. The genuine completed response is
    H(v)=X'(A(1-v))/X(A(1-v))
        = 1/[A(1-v)-1/4] + [psi(s/2)-log pi]/(4z) - P(v),
    P(v)=(-zeta'/zeta)(s)/(2z).
This follows from the actual Gamma/pole/prime logarithmic derivative at s=2; no completion term is dropped. Define the positive polynomial birth kernels c_n(x) by
    (1-v)^(-1/2) exp[x(1-sqrt(1-v))]=sum_(n>=0)c_n(x)v^n.
They have the explicit reverse-Bessel form
    c_n(x)=(1/(2^n n!)) sum_(j=0..n) [(2n-j)!/(j!(n-j)! 2^(n-j))] x^j.
Proof: differentiate e^(-b sqrt u)/sqrt u n times in u; with x=b sqrt u the successive numerator polynomials Y_n obey
    Y_0=1, Y_(n+1)=(x+2n+1)Y_n-x Y_n',
and induction gives the displayed coefficients. Dividing by 2^n n! gives the Taylor coefficient in v=1-u/A. Equivalently the reverse-Bessel three-term recurrence yields
    c_0=1, c_1=(1+x)/2,
    c_(n+1)=(2n+1)c_n/[2(n+1)]+x² c_(n-1)/[4n(n+1)].
All coefficients are positive for x>=0.

For real or complex tilt lambda near 0 set
    P_lambda(v)=(-zeta'/zeta)(s-lambda)/(2z),
    B_n(lambda)=[v^n]P_lambda(v)
      =(1/(2a)) sum_(q>=2) Lambda(q) q^(-2+lambda)c_n(a log q).
Absolute convergence near v=0 justifies the derivatives and sum. Each nonzero term is a marked genuine birth at an integer q=p^k, with its half-density and derivative kernel retained. In particular B_n(0)>0. The full source coefficients h_n equal the pole term plus archimedean term minus B_n(0). A source term is not already a passive spectral mass: even the positive single-birth sequence c_n(a log q) fails the decreasing moment inequality, because a log2>1 and c_1>c_0 for every q>=2. The negative of it cannot be a positive measure either. More generally its contribution to the sheet W_(m,k) of ZR-05 is
    -binom(m,k) Lambda(q) q^-2/(2a)
      * sum_(j=0..m-k)(-1)^j binom(m-k,j)c_(k+j)(a log q).
This is a source-side signed polynomial response at a literal tape address, not a local positive decomposition of the completed sheet. The global coupling is load-bearing.

## AA-06 — the moving analytic activation front (PROVED LOCAL; classical analytic inputs)

**Theorem.** For the genuine B_n(lambda) above there exist r>8/9, r<1, and delta>0 such that, uniformly for complex |lambda|<=delta after shrinking delta if needed,
    v_lambda=1-(1/2+lambda)^2/A,
    B_n(lambda) = 1/(A v_lambda^(n+1)) + O(r^-n).
No numerical zero positions, RH or PNT error estimate used.

Proof: for |v|<=v_0=8/9, Re sqrt(1-v)>=sqrt(1-|v|)>=1/3; equality at the boundary occurs only at v=v_0. Hence Re s>1 except at that real point, where s=1. In the open Euler half-plane zeta is zero-free; at s=1 it has a simple pole, with -zeta'/zeta(s)=1/(s-1)-gamma+O(s-1). Subtract the explicit singular part in P_lambda:
    1/[2z(z-b)] = 1/[A(1-v)-b²] - 1/[2z(z+b)],
    b=1/2+lambda.
The remainder is jointly holomorphic in v and lambda on a neighborhood of the compact disk |v|<=8/9 at lambda=0: near v_0 the removed log-derivative pole has a holomorphic regular part; elsewhere this follows from the Euler half-plane and compactness. Enlarge to some disk radius r>8/9 strictly less than 1, and choose a sufficiently small closed lambda disk. The remaining function is bounded there and |v_lambda|<r. Cauchy estimates give the stated coefficient error. The argument supplies existence of r and delta, not an explicit optimized numerical radius.

Define an actual positive reference probability law on prime-power addresses q>=2 at analytic order n:
    Pr(Q_n=q)=Lambda(q) q^-2 c_n(a log q)/(2a B_n(0)).
This normalizes the UNCOMPLETED positive prime contribution, not the selected arithmetic tape or completed xi measure. Its logarithmic address L_n=log Q_n has moment-generating function B_n(lambda)/B_n(0). The theorem yields
    E exp(lambda L_n)=(v_0/v_lambda)^(n+1) [1+O(kappa^n)]
for some kappa<1 uniformly on a sufficiently small complex disk. Taking the log near 0, differentiating with Cauchy bounds on the remainder, gives
    E L_n = (n+1)/2+O(kappa_1^n),
    Var L_n = 5(n+1)/4+O(kappa_1^n)
for some kappa_1<1. The constants follow from the first two derivatives of log(v_0/v_lambda). A Taylor expansion at lambda=it/sqrt(5(n+1)/4) gives the characteristic-function limit
    [L_n-(n+1)/2]/sqrt(5(n+1)/4) -> standard normal in distribution.
This is a classical local analytic pole-asymptotic deduction (characteristic-function continuity theorem); NOT a statement about Gaussian prime gaps. Real exponential tilts also give for each epsilon>0 an eta_epsilon>0 with
    Pr(|L_n/n-1/2|>epsilon)=O(exp(-eta_epsilon n)).
For example the upper-tail exponent is -lambda(1/2+epsilon)+log(v_0/v_lambda)<0 for sufficiently small positive lambda, and similarly negative lambda handles the lower tail. Thus the analytic order n selects a moving arithmetic front at exp(n/2), with multiplicative fluctuations exp(O(sqrt n)) in distribution. The theorem concerns normalized derivative contribution weights, not the counting distribution of primes.

**Fresh births dominate:** the sum over q=p^k with k>=2 in P_lambda is analytic on every fixed disk |v|<=r'<1 for sufficiently small lambda. Indeed Re(s-lambda)>1/2 uniformly there, and sum_p log p sum_(k>=2)p^(-k Re(s-lambda)) converges absolutely. Hence at lambda=0 its n-th coefficient is O(r'^-n). Taking any r'>8/9 gives exponentially vanishing share of B_n(0). The same absolute-convergence argument applies to the derivative slot sum for j>=1, since its denominators have exponent 2^j and 2^j times the geometric tail is summable. The j=0 first-slot source supplies the leading pole; deeper slot contributions are not discarded, but are part of the regular remainder. This sharpens the distinction between first prime births and later powers without assuming prime positions are determined by Chebyshev.

## AA-07 — continuum boundary cancellation and Euler–Mascheroni (PROVED LOCAL)

Use log address t>=0 and the actual locally finite measure nu=sum Lambda(q) delta_(log q). The continuum measure e^t dt has exactly the pole Laplace response:
    int e^(-s t) e^t dt=1/(s-1), Re s>1.
The signed source residual is therefore
    int e^(-s t)(d nu-e^t dt) = -zeta'/zeta(s)-1/(s-1).
By the Laurent expansion its Abel limit as real s decreases to 1 is -gamma. This limit is not termwise subtraction of divergent totals. At the reflected v_0 pole, the positive prime channel has regular value
    lim_(v->v_0) [P(v)-1/(A(1-v)-1/4)] = -1-gamma.
Indeed use the AA-06 decomposition at b=1/2: the extra rational term tends to -1 and -gamma/(2z) tends to -gamma. The complete H then has finite value at v_0
    H(v_0)=1+gamma/2-(log(4 pi))/2
using psi(1/2)=-gamma-2 log2. The pole/Gamma source and the prime continuum residual are kept together. These are exact boundary identities, not a claim that the continuum generates every prime address. They give a concrete Euler–Mascheroni term to compare with the author's Oily-Macaroni ideas. The earlier Oily constant 1/phi-gamma is not automatically this same term; a golden-clock identification would require an additional source-preserving transport.

The ordinary dyadic alternating factor is a separate exact boundary chart. Since eta(s)=(1-2^(1-s))zeta(s), eta(1)=log 2 and
    -eta'(1)/eta(1)=(log 2)/2-gamma.
This follows by multiplying the two local series at s=1, with no divergent manipulation. It gives an explicitly normalized binary-log boundary scale; it does not change the integer prime tape or prove positivity.

## AA-08 — finite-frontier obstruction and what the wavefront actually pays (PROVED LOCAL)

The complete pole contribution has coefficients p_n=(1/2)(9/8)^n. AA-06 gives B_n(0)=p_n+O(r^-n), and the archimedean term is analytic for |v|<1 (Re s>1/2, z nonzero), so the true h_n=O(r_1^-n) for some r_1>8/9, r_1<1. Thus the leading exponential growth cancels exactly to an exponentially smaller relative error. This is an unconditional local analytic estimate, not the required sign or a uniform absolute estimate as n->infinity. For any fixed finite-difference order k, the same cancellation holds after applying (-1)^k Delta^k. More quantitatively the residual is O(r_1^-n(1+r_1^-1)^k), while the pole contrast is p_n(-1/8)^k. The relative residual tends to zero if k=o(n), or for sufficiently small k/n with the implicit radius fixed. No conclusion of nonnegativity follows from relative cancellation of two much larger terms.

A fixed finite genuine-prime cutoff H retains P_H(v)=sum_(q<=H) Lambda(q)q^-s/(2z), analytic on |v|<1. The same is true of any fixed finite set of binary Euler slots: their factors are zero-free in Re s>1/2, and their logarithmic derivatives analytic there. Keeping the original completed pole/Gamma normalization, the truncated response has an uncancelled pole at v_0. Consequently for each fixed H,
    h_n^(H)=(1/2)(9/8)^n+O_H(r_2^-n), any r_2 in (8/9,1),
    h_n^(H)-h_(n+1)^(H) ~ -(1/16)(9/8)^n.
Thus every fixed finite source truncation eventually fails even the first-difference Hausdorff condition. This is a rigorous obstruction to proving all-depth probability-sheet signs by simply retaining a finite set of active primes. Artificially canceling the pole in each finite model changes the model and must be paid by an authenticated residual.

The actual wavefront gives a moving-cutoff theorem: if log H_n <=(1/2-epsilon)n, then the retained positive prime contribution B_n(0; q<=H_n) is exponentially small relative to p_n. If log H_n >=(1/2+epsilon)n, the OMITTED contribution is exponentially small relative to p_n. This is exactly the exponential concentration estimate AA-06 multiplied by B_n(0)/p_n->1. At H_n with log H_n=(n+1)/2+y sqrt(5(n+1)/4), the retained fraction tends to the standard normal distribution function at y. For the below-front cutoff H_n, use the same H_n at orders n and n+1: both have retained prime contribution o(p_n), the archimedean term is o(p_n), so their first difference has the same negative leading asymptotic as the fixed-frontier obstruction. This is a necessary activation scale for this particular truncation strategy, not a computational complexity lower bound against analytic acceleration. An above-front cutoff pays relative leading mass recovery, NOT the much smaller absolute error required to certify the remaining sheet.

**Remaining source theorem:** prove for the actual untruncated H that all signed binomial contrasts of h_n are nonnegative (ZR-04), rather than only leading pole cancellation. Exact binary carries, convergent Euler reference positivity, the new prime activation wavefront, and Euler–Mascheroni regular part do not imply this. The pole-side analytic argument deliberately does not cross into a global claim about nontrivial zeros. A useful next test is a rigorous source-side bound for the compensated remainder on the moving front, including the high-order alternating Bessel-kernel polynomial in AA-05 and the Gamma response; compare against matched pole controls and true source mutations. Standard prime estimates that only control the leading continuum mass do not settle the residual sign. Keep the original source and all boundary terms.

## AA-09 — executed evidence and claim ledger

Executed connector JS activation_chebyshev_probe.mjs, exact integer/Fraction-style BigInt arithmetic: 6,605 activated slots, 6,635 actual prime-power addresses through 65,536, all 65,536 literal integer reconstructions, 72,985 finite signed-depth carry checks, 4,096 divisor-wavefront residual checks, 171,983 exact binomial/Gamma carry checks, 10 finite Euler slot laws with 5,759 subset-product checks, 931 formal reverse-Bessel coefficient checks against independently composed formal square-root/exponential series, 45 local decreasing-moment countercontrols, 171 tilted continuum pole-split checks. All passed. Counts and exact finite normalization rationals in activation_chebyshev_receipt.json. These are finite controls, not the proof of the analytic theorem.

Executed independent local Python activation_wavefront_independent.py, Git blob 8feff672d248983d5c77921c3da4efcdbb775f2b matched remote readback: actual sieve through 2^20 (82,267 prime-power addresses), floating positive recurrence for c_n and finite-source partial mass; independent mpmath numerical Cauchy coefficient extraction using radius .72, 192 sample points, three real tilts -0.05, 0, +0.05 and 36-digit arithmetic, 30 reported coefficients, all evaluation points in Re(s-lambda)>1. At lambda=0 and orders 8,16,32,48 the extracted coefficient divided by its pole prediction is respectively approximately .890114,.966878,.996219,.999519. The fixed 2^20 tape captures .882349,.843373,.347089 of the pole prediction at orders 8,16,32 respectively, demonstrating the eventual cutoff problem (these finite ratios use pole prediction, not the exact full mass). Floating arithmetic, finite DFT alias and omitted tape tail are NOT interval-certified; these are diagnostics, not independent proofs of the limit or a confidence estimate. Raw local receipt and committed compact summary distinguished. Both implementations authored by the same model; no independent human review. No zero ordinates used. No new full repository provenance/root unit/observer/ordinal/Lean validation or external proof replay in this turn; hosted CI checked separately if available.

Disclosed within scope: AA-01–04 exact source activation, binary signed cancellation, retained germ and inverse-square law; AA-05 explicit birth kernel and local obstruction; AA-06 unconditional weighted prime-wavefront and leading first-birth dominance; AA-07 exact continuum Abel and dyadic boundary constants; AA-08 rigorous finite and moving-front truncation obstruction plus relative leading cancellation. Refuted: a normalized origin by itself determines prime positions; finite binary slots equal simple exponent truncation without a boundary; every prime contributes a positive spectral Hausdorff sheet independently; a fixed activation frontier proves global passivity. Open: direct completed source residual positivity at all n,k and the actual matched-conductor non-Euler comparison. No modifications to main, core, archive, canonical ledger, other live branches, release, tag or merge.
