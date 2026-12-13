# RO-07–12 — Cyclotomic closure: the actual periodic/escape decomposition of the positive Collatz response

2026-12-13 (America/New_York). Author's proposal: use Collatz cycles which land on the unit circle/roots of unity to attack the positive-source trigamma response of RO-05. Steelman: build an exact temporal spectrum retaining the full arithmetic state, separate the cycle contribution from nonrepeating escape, and compute the return moments by inverse-word compilation rather than forward seed search. Do not identify a rational periodic anchor with a positive integer orbit.

## Source passport

Additive continuation on draft PR #923, predecessor 33855c441324656a603649e3e62cafc02b409768. Main observed 4f36fefefd779962d8dd1f76a36e103bd8972408. Read pinned AGENTS.md and ROTATIONIS README RO-01–06. Read-only donor cuts: NEGATIVORUM #922 b2399a22413275bf34ce52d4c78df7d7f55ba4f1 (PERIODIC_PARTITION.md NV-08–10; rational periodic-word count, not integer count); GANDALF #921 4045a42531935e2a241469dacc722cfac2da7f68 (NEGATIVE_ACTIVATION.md GA-56, actual rational anchor and arithmetic denominator; prior GA-38–42 inverse bank and adjoint); main docs/COLLATZ_FRONTIER.md and IN-04–06's marked killed occupation. QUADRATURAE #915 latest observed a7fcb44248ba55c7a9e41dd734bde4b817b76f0c, not merged or reaudited here. No donor, main, canonical ledger, workflow, or archival source modification.

Classical ingredients: Bernstein–Lagarias, The 3x+1 Conjugacy Map, Canad. J. Math. 48 (1996), 1154–1169, DOI 10.4153/CJM-1996-060-x (publisher abstract and abstract of author-hosted paper inspected, https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/3x-1-conjugacy-map/6975BB4A8C46CF6842217043AAF9EC13); finite Fourier orthogonality, ordinary Poisson kernel, Möbius inversion, Abel summation. The fixed-word and finite inverse-word gates are inherited. The new assembly is a state-marked, source-weighted unit-circle measure with an exact positive atomic/Haar decomposition, direct finite inverse compilation of its nonzero moments, period-mass inversion, and a normalized moving root comb. No priority claim for general spectral methods, no quantum/gravitational inference, no proof of universal Collatz or pi normality. All new results have direct proofs.

Notation: shortened T(x)=(3^b x+b)/2, b=x mod2. Unless explicitly marked otherwise use actual positive integers. For the original law w_n=8/[pi²(2n-1)²], sum w_n=1, inherited from RO-05. Let x_j(n)=T^j(n), d(x)=1_(x mod2 = T(x) mod2), and let f be either 1 or d (formulas for any state function 0<=f<=1 apply when square-root marks are used). A_n^f(rho)=(1-rho) sum_(j>=0) rho^j f(x_j), A_+^f=sum_n w_n A_n^f. The earlier actual defect A_+ is A_+^d. No statistical independence of chronology is assumed. In what follows r in (0,1) is an amplitude radius; rho=r² is the Abel probability radius except where explicitly written otherwise.

## RO-07 — Two independent circle grades: temporal period and arithmetic integrality (PROVED LOCAL; inherited gates)

For a marked word v of length p>=1, s ones, define A=2^p, B=3^s, C=sum_(j<p) b_j 2^j 3^(sum_(ell>j)b_ell), D=A-B. The affine fixed point is uniquely y=C/D (D!=0 by unique factorization; for s=0, A>1). It is a genuine rational periodic state in Z_(2) by the NV-01 parity/rotation identity: D odd, its first parity is b_0 since C=b_0 3^(s-b_0)+2 C_tail; moving b_0 to the end gives 2 C_rot=3^b0 C+b_0 D. Iterate this identity. A word repeated from a shorter word may give a shorter primitive period.

Write q=|D|/gcd(C,D) for the reduced denominator. The arithmetic circle phase e(y)=exp(2pi i y) is a root of unity of exact order q. In particular e(y)=1 iff y is an integer. Positivity is an additional real-place test, not encoded in this phase. The actual positive periodic bank is

    F_p = { C_v/(2^p-3^s_v) : |v|=p, C_v/(2^p-3^s_v) is a positive integer }.

Every member is a genuine fixed point of T^p and conversely each such fixed point occurs exactly once in this bank. This is the exact integer gate, not the 2^p rational-word count. The time period of an actual periodic state is a separate positive integer ell dividing p. Its time spectrum below consists of ell-th roots of unity, while its arithmetic anchor phase is identically 1. Neither order recovers the other.

Hostile control: word 100 has rational fixed point 1/5, with genuine rational orbit 1/5->4/5->2/5->1/5 and arithmetic phase of order 5, not order 3. The actual positive integer 5 has that same length-three word, but 5->8->4->2 does not close. Even exact finite repeating-word support and a root-of-unity phase need not select an integer cycle. Known signed cycles are also excluded by the positivity gate; e(-1)=1 does not admit -1 to the positive source. No identification with a physical loop or a continuation through infinity.

## RO-08 — The marked unit-circle response and exact Poisson decomposition (PROVED LOCAL)

Use H=ell²(N_{>0}) with distinct orthonormal kets |x> for actual arithmetic states (not their residues, parity or unmarked circle samples). For fixed seed n and state mark f, form the H-valued power series

    |F_{n,f}(z)> = sum_(j>=0) z^j sqrt(f(x_j)) |x_j>, |z|<1.

It converges in H absolutely for |z|<1, since sqrt(f)<=1. This is a declared analytic compilation of one deterministic orbit; no assertion of physical preparation. At each finite depth its state and f marks may be read from the RO-01 bank (with n retained).

On the temporal circle set

    P_{n,r}^f(theta) = (1-r²) ||F_{n,f}(r exp(i theta))||²,
    dnu_{n,r}^f = P_{n,r}^f(theta) dtheta/(2pi).

With normalized circle Haar m, Fourier convention hat(nu)(k)=integral exp(-ik theta) dnu. Orthogonality of temporal characters gives

    nu_{n,r}^f(T)=A_n^f(r²).
    hat(nu_{n,r}^f)(k)
        =r^k (1-r²) sum_(j>=0) r^(2j) f(x_j) 1_(x_(j+k)=x_j), k>=0.

The equality of states guarantees equality of their f marks. Coefficients are real and nonnegative, and negative k coefficients equal positive ones. At fixed radius all series may be integrated termwise by absolute convergence. This expression is not the Fourier transform of the scalar parity tape: full-state orthogonality is load-bearing. With f<=1, P_{n,r}^f<=P_{n,r}^1 pointwise, since multiplying each state basis amplitude by sqrt(f(x)) is a contraction. 

**Nonrepeating case.** If the orbit has no repeated state, all vectors are orthogonal. Therefore its density is constant for EVERY r:

    P_{n,r}^f(theta)=A_n^f(r²).

For f=1 this is identically one. Its spectrum is exactly Haar for this full-state recurrence instrument. On the actual positive integer carrier a nonrepeating orbit leaves every finite set, but no such 3x+1 orbit is known. Haar here means absence of exact state returns. It is not a proof of random or normal parity digits, mixing in the source, or of physical vacuum. A synthetic shift through distinct labels is a useful control. A scalar periodic observable on that shift can instead have an artificial atomic temporal spectrum; removing the label erases the discriminator.

**Eventually periodic case.** Let tau be the first entry time and p the primitive period of the eventual cycle. All transient labels are distinct and disjoint from the cycle; the p cycle states are distinct. The vector series splits orthogonally into the finite transient and the p periodic geometric tails. Put rho=r²,

    a_{n,f}(rho)=(1-rho) sum_(0<=j<tau) rho^j f(x_j),
    b_{n,f}(rho)=(1-rho) rho^tau
                     sum_(i=0)^(p-1) rho^i f(x_(tau+i))/(1-rho^p).

Then a+b=A_n^f(rho), and the exact density identity is

    P_{n,r}^f(theta) = a_{n,f}(rho)
                       + b_{n,f}(rho) K_(r^p)(p theta),
    K_u(phi)=(1-u²)/|1-u exp(i phi)|².

Proof: each cycle state has amplitude sqrt(f(x_(tau+i))) z^(tau+i)/(1-z^p). Squared norms of the different labels add. K_u has normalized Haar integral 1 and Fourier expansion sum_(l in Z) u^|l| exp(i l phi), obtained from the elementary geometric series. In the unweighted case a=1-rho^tau and b=rho^tau. As r↑1, a->0 and b->bar f_C=(1/p) sum_(x in C) f(x). The limit measure is

    nu_{n,r}^f => bar f_C sigma_p,
    sigma_p=(1/p) sum_(k=0)^(p-1) delta_(exp(2pi i k/p)).

To see weak convergence, each fixed Fourier coefficient tends to bar f_C if p divides k and zero otherwise, which are exactly those of sigma_p; bounded mass and trigonometric polynomial approximation give weak convergence. The trivial cycle produces sigma_2=(delta_1+delta_-1)/2 with f=1, but zero limiting mass with f=d, since parity alternates. All other actual positive cycles have strictly positive mean d by RO-03; the signed and 5x+1 cycles provide nontrivial controls. The full-state mark captures the actual primitive period even when the scalar defect pattern repeats more often. Thus the roots of unity arise as true time-return phases in the declared instrument, not an arbitrary embedding of integers on a circle.

## RO-09 — The positive trigamma ensemble has a cyclotomic/escape spectral decomposition (PROVED LOCAL)

Average the measures, not the untagged coherent kets:

    nu_r^f = sum_(n>=1) w_n nu_{n,r}^f.

Equivalently use the direct sum of source-tagged vector series, so no cross-source interference. The density series converges uniformly for fixed r because each density is bounded by (1+r)/(1-r). Its total mass is A_+^f(r²); nu_r^d<=nu_r^1. Use E for the set of actual positive nonrepeating seeds and B_C for the set of seeds eventually entering a primitive positive integer cycle C. A deterministic trajectory either repeats and is eventually periodic or never repeats, so these sets partition the actual positive source. Let W_E=sum_(n in E) w_n and W_C=sum_(n in B_C) w_n. Define the period masses

    B_p^f=sum_(C:period(C)=p) W_C bar f_C,
    B_p^1=sum_(C:period(C)=p) W_C.

All weights are nonnegative, sum_p B_p^f<=1, and W_E+sum_p B_p^1=1.

The unweighted spectral limit exists unconditionally in the weak topology:

    nu_r^1 => nu_* = W_E m + sum_(p>=1) B_p^1 sigma_p.

Proof: exact per-seed formula RO-08 and dominated convergence of bounded continuous tests with summable w_n. The second term is a finite positive pure-point measure on the countable union of roots of unity, not necessarily supported on a closed finite subset; its support may be dense. It is singular relative to Haar. W_E is exactly the mass of the absolutely continuous component. No other singular continuous component occurs under this full-state observation. This is a classification, not a calculation of the coefficients.

For the defect measure put a_E(rho)=sum_(n in E) w_n A_n^d(rho). Then for every continuous test h,

    integral h d[nu_r^d - a_E(r²)m - sum_(p>=1) B_p^d sigma_p] ->0.

This follows from the same dominated convergence on the periodic seeds, with the exact escape term subtracted. Do NOT claim that a_E necessarily has a limit. Any weak limit along a subsequence on which a_E converges has this atomic part and the corresponding Haar component. In particular

    A_+(rho) = sum_p B_p^d + a_E(rho) + o(1), rho↑1.

On nonrepeating positive orbits the height/parity bound from RO-04 gives liminf A_n^d(rho)>=gamma_*:=2log(2)/log(3)-1>0 (Abel summation of the prefix density bound). By Fatou, boundedness, and positivity,

    gamma_* W_E <= liminf a_E(rho) <= limsup a_E(rho) <= W_E.

Each actual nontrivial positive cycle has bar d_C>=1/7 by the uniform survivor bound. Hence the exact two-sector Collatz criterion is

    Collatz iff [sum_p B_p^d=0 AND W_E=0].

The first condition excludes nontrivial cycles (positive mass at even one state of such a cycle forces positive basin mass and mean defect). The second excludes nonrepeating escape. Negative cycles are never included in these weights. RO-05's target liminf A_+=0 has thus been decomposed without assuming a limit or mixing hypothesis for a possible escaping orbit. The conditions are open; no positivity argument here makes either vanish.

## RO-10 — Read the genuine return moments directly from the inverse bank (PROVED LOCAL)

For integer t>=0 and k>=1 set

    R_{t,k}^f=sum_(n>=1) w_n f(T^t n) 1_(T^(t+k)n=T^t n),
    C_k^f(rho)=(1-rho) sum_(t>=0) rho^t R_{t,k}^f.

RO-08 gives the exact nonzero Fourier coefficients of nu_r^f:

    hat(nu_r^f)(k)=r^k C_k^f(r²), k>=1.

All the quantities in R_{t,k}^f have a finite inverse-word evaluation with NO selected trajectory replay. First construct the positive integer cycle bank F_k by RO-07. For each y=C_v/D_v in it, compile all length-t prefix words u with B_u=3^s_u, C_u as in RO-01, and set

    n_{u,v}=(2^t y-C_u)/B_u.

Retain precisely the positive integer candidates. The inherited binary parity-cylinder induction (reduce the affine relation modulo 2, remove the first bit, and induct on t) proves that n_{u,v} really reaches y with word u. Conversely every return event contributes exactly one pair (u,v) by literal deterministic chronology. Therefore

    R_{t,k}^f=(8/pi²) sum_(v: y_v in F_k)
                     sum_(u:n_(u,v) positive integer)
                         f(y_v)/(2 n_(u,v)-1)².

For f=d, f(y_v) is determined by the first two bits of the periodic word v, taking the next bit cyclically when k=1. No ambiguity from a nonprimitive repeated word. The integrality and positivity tests are exact; a periodic rational word that fails the integer gate cannot enter the sum. The infinite trigamma residue lattice of RO-05 has collapsed to finitely many atoms for this return coefficient. The compiler is expensive (exponential word banks); no efficiency or shortcut for infinite-time termination is claimed. A finite bound useful for independent verification is n<=2^t max(F_k) for nonempty F_k since B_u>=1 and C_u>=0.

There is also a single continuum integral expression for this finite weight. Let I_(t,k)^f(z)=sum_(admitted pairs) f(y_v) z^(n_(u,v)), a finite polynomial, equivalently the GA-38/41 inverse transfer R_t applied to the finite cycle polynomial sum_(y in F_k) f(y) z^y. Then

    R_{t,k}^f=(8/pi²) integral_0^1 (-log x) x^(-2) I_(t,k)^f(x²) dx,

because integral_0^1 x^(2n-2)(-log x) dx=1/(2n-1)². This is an exact marked FUCC inverse polynomial plus the original positive half-cell weighting; no replacement prior or selected forward search. The use of the finite inverse transfer is inherited; the response and its integration are the new spectral interface.

For fixed rho<1, truncating t at M leaves error at most rho^M, since 0<=R<=1. At fixed r, the density can also be recovered by the absolutely convergent cosine expansion of its moments, with tail beyond K bounded uniformly by 2r^(K+1)/(1-r). The zero moment is the original RO-05 trigamma sum for f=d and 1 for f=1. Thus all finite-radius spectral observations admit exact or rigorously truncated source-bank evaluation. This does not give uniform control as r↑1.

## RO-11 — Period-mass inversion, exact residual and a source-conditioned upper bound (PROVED LOCAL)

For k>=1, only periodic seeds whose primitive period divides k contribute in the Abel limit. The per-seed return event is exactly 1 when j>=tau and p divides k, and zero otherwise. Therefore by periodic Abel averaging and dominated convergence,

    M_k^f := lim_(rho↑1) C_k^f(rho) = sum_(p|k) B_p^f.

The primitive-period masses are determined by the finite divisor inversion

    B_p^f = sum_(k|p) mu(p/k) M_k^f,

where mu is the number-theoretic Möbius function. All nonzero moments exist even for f=d when its zero moment has no limit. In the unweighted case the missing mass W_E=1-sum_p B_p^1=1-lim_(L→∞) M_(L!)^1. For each fixed k, R_{t,k}^1 is monotone in t; its first difference (take R_{-1,k}=0) gives the exact weighted mass entering eligible cycles for the first time at t. In particular C_k^1(rho)=sum_(t>=0) rho^t(R_{t,k}^1-R_{t-1,k}^1). This is the prior killed-occupation/first-entry identity with the explicit integer cycle compiler attached. Its asymptotic mass is M_k^1.

At any particular root of exact order q, the atomic mass of the limiting spectrum's periodic part is

    s_q^f = sum_(p:q|p) B_p^f/p.

This is a second inversion (over multiples, rather than divisors):

    B_p^f = p sum_(j>=1) mu(j) s_(p j)^f.

Absolute convergence and a quantitative tail: for each p, sum_(j>=1)|mu(j)|s_(p j)<=sum_(m>=1) B_(pm)^f tau(m)/(p m)<=1/p using tau(m)<=m. For j>J, multiplying by p, the tail is <=sum_(m>J) B_(pm)^f tau(m)/m<=2/sqrt(J), since tau(m)<=2sqrt(m). Thus one may invert either exact return-lag moments or the individual atomic masses, but not equate a single scalar phase peak with a unique primitive cycle. In particular the mass at +1 is shared by all periodic sectors. The divisor inversion separates them.

There is an especially simple actual source upper bound at all finite radii:

    C_Q^d(rho) <= A_+(rho) <= C_Q^d(rho)+1-C_Q^1(rho).

Indeed the remaining defect is bounded by the probability of the nonreturn event at lag Q (d<=1). For Q=2, the only positive integer fixed points of T² are 1,2 (inspect the four words: anchors 0,2,1,-1). Thus C_2^d=0 and A_+<=1-C_2^1. Also M_2^1=B_2^1, exactly the mass of the trivial-cycle basin. In particular RO-04 and the bounds above imply

    (1-M_2^1)/7 <= liminf A_+ <= limsup A_+ <= 1-M_2^1.

This is an explicit upper bound in terms of an inverse-bank return observable, not a proof of its decay. The equality Collatz iff M_2^1=1 is the original basin-coverage criterion in temporal spectral language.

For a family Q(rho) divisible eventually by each fixed positive integer (e.g. a growing factorial), the exact lag filter C_Q^d(rho) converges to sum_p B_p^d by the per-seed event and dominated convergence; escape never contributes. Then A_+-C_Q^d equals a_E(rho)+o(1). In this exact return test no requirement Q(1-rho)->0 is needed, though the word bank can be prohibitively large. This permits separating the two missing estimates with positive, non-subtractive coefficient gates. If a finite cycle bank certifies only trivial positive points at a specified period Q, then C_Q^d=0 identically; a finite bank cannot exclude unexamined periods. The existing rational periodic partition's exponential counts are not substituted for these integer tests.

## RO-12 — A genuinely unit-circle root comb isolates all cycle mass (PROVED LOCAL)

The preceding exact lag filter can be supplemented by a spectral observation of the roots themselves. For Q>=1 define the normalized positive root-comb observation

    L_Q^f(r)= (1-r^Q)/[Q(1+r)]
              sum_(zeta^Q=1) P_r^f(arg zeta),

where P_r^f is the density of nu_r^f. This is finite at each r<1. The prefactor calibrates the changing Poisson peak widths: simply summing the unnormalized heights would not be a probability. At the per-seed level finite root orthogonality gives

    L_(n,Q)^f(r)=(1-r^Q)(1-r)
         sum_(j,k>=0: j=k mod Q) r^(j+k) f(x_j) 1_(x_j=x_k).

This positive expression obeys 0<=L_(n,Q)^f(r)<=A_n^f(r)<=1. Indeed regroup the vector sum into Q time residues. By weighted Cauchy–Schwarz, for each residue a,

    ||sum_(j=a mod Q) r^j sqrt(f(x_j)) |x_j>||²
        <= [r^a/(1-r^Q)] sum_(j=a mod Q) r^j f(x_j).

Multiplying by (1-r^Q)(1-r) and summing yields the bound. Averaging over the original w_n preserves it. This is not a claim that an unmarked finite DFT of the parity signal measures actual cycle mass.

For a nonrepeating seed the comb is exactly

    L_(n,Q)^f(r)=(1-r^Q)/(1+r) A_n^f(r²).

For an eventually periodic seed, put L=lcm(p,Q). The Poisson expansion and finite root orthogonality imply

    L_(n,Q)^f(r)= (1-r^Q)/(1+r)
        [a_{n,f}(r²) + b_{n,f}(r²) (1+r^L)/(1-r^L)].

The factors are exact, and the primitive period is p, not the word length used to compile it. For fixed Q, as r↑1 this converges to (gcd(p,Q)/p) bar f_C, and to zero for escape. This differs from the exact lag filter (which accepts p|Q and rejects other periods); keep the two instruments distinct.

Now let Q=Q(r) satisfy both (i) every fixed positive integer divides Q eventually, (ii) Q(1-r)->0. Such a schedule exists, e.g. Q=m(r)! where m(r) is the greatest positive integer with m! <= (1-r)^(-1/2). Then on every eventually periodic seed p|Q eventually, r^Q->1, and the last formula tends to bar f_C. On an escaping seed the factor 1-r^Q tends to zero. The uniform bound by one and summable w_n justify dominated convergence:

    lim_(r↑1) L_(Q(r))^f(r) = sum_(p>=1) B_p^f.

This is an operational cyclotomic isolation theorem: with enough roots to include each fixed period, but still narrow enough total angular aperture relative to radial resolution, the moving spectral comb separates the full atomic response from the flat nonrepeating response. No interchange of infinite roots and radial limits is assumed. An explicit finite normalization and horizon relation are supplied. The mathematical spectral measure is not a physical observer energy spectrum. The existence of the comb does not bound the cycle mass or the escaping contribution. If Q grows too fast, the escape term need not vanish (e.g. the all-marked synthetic shift with Q(1-r)->infinity gives limit 1/2); if Q remains fixed, unrepresented periods are only fractionally detected. These are direct countercontrols against dropping either condition.

## Verdict, next lamp, and execution receipts

**PROVED LOCAL:** two separate closure grades; positive state-marked Poisson/Haar spectral decomposition; inverse-word and integral evaluation of return moments; exact primitive period mass inversions; two distinct positive spectral isolation protocols. **OPEN:** exclusion of all nontrivial positive integer cycles, exclusion of actual positive nonrepeating escape, and hence the upper decay of the original trigamma-weighted response. A direct analysis target is to estimate the positive integer-gated fixed-word banks at arbitrarily large primitive periods (not rational counts), separately from bounding the marked escape component. Equivalently prove that the actual unweighted temporal spectrum concentrates entirely on sigma_2. No claim that general positivity, a finite root bank, a continuum transform, or rational/negative shadow enumeration proves this. A useful next discriminator is a source-derived uniform inequality on inverse-bank integer closure and basin weights, tested against positive mutant cycles and the rational 1/5 anchor; a separate inequality is needed to rule out residual Haar occupation.

Frodo retains actual integer state and chronology; Sam retains positive trigamma source, affine word marks, integer/sign gate and radius normalization; Smeagol proposes reciprocal compilation and spectral filter; Gandalf checks exact equality of full states, Poisson normalization, and Möbius inversion. Gollum is a rational closure passed as integer, scalar phase alias passed as full-state recurrence, or a Haar escape spectrum mistaken for disappearance of probability. CUCC is the marked source/return relation, not the product of separate marginals. No evidence for physical braiding or gravity.

Executed exact cyclotomic_probe.mjs in the tool isolate: 12,282 rational words for odd multipliers a=3,5,9 through length 11, 122,886 literal rational transitions/returns; 117 integer and 34 positive integer word-point occurrences (repeated periods and different multipliers counted, not distinct cycles). 216 finite return-compiler configurations with 769 compiled labels checked, and 57,120 independent exhaustive bounded integer label checks using n<=2^t max(F_p). These include empty banks. 66 marked spectral configurations (verified eventual cycles and synthetic shift; an unresolved 9x+1 finite run is excluded, not called escape), 1,122 exact finite Gram coefficient/remainder comparisons, 1,056 exact nonzero lag coefficient identities, and 396 root-comb Gram/remainder comparisons. All assertions passed. Rational remainder bounds compare finite positive double sums with the derived closed geometric expressions; no floating precision is used. 

Executed independent local Python circle_holdout.py, Git blob 11a26e3f954b4f6d38138616679ce0a31320d0f8, exact match with committed file. Direct one-position signal formula and rational replay on 32,768 words in four disjoint longer banks (a,p)=(3,12),(3,13),(5,12),(5,14). Backward integer enumeration versus affine prefix compiler: 446 exact labels, 20 exact positive source-weight sums in prefix configurations, with and without defect mark. 240 finite Möbius inversion checks and 48 reduced-root atom checks on a separately tagged finite model including actual signed cycles, positive 5x+1 controls, and an explicitly synthetic escape mass 1/7. Its periodic mass is 6/7 and its periodic defect atom mass is 10226/24255, not statistics of the actual positive 3x+1 ensemble. The 3x+1 fixed-point bank at every length 1..13 contained precisely {1,2} at even lengths and no positive points at odd lengths. This is a finite exact calibration only, not a claim about longer periods. Both implementations same researcher, independent formulas/test ranges, not blind witnesses.

Run node cyclotomic_probe.mjs; python circle_holdout.py. Full repo checkout, root provenance/unittest/observer-foundations/ordinal-report suite, Lean and hosted CI not certified in this round. Draft only; no main merge.
