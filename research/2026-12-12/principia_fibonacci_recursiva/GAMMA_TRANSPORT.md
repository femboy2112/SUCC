# FR-08–11 — Gamma transport and the oriented cyclotomic completion

2026-12-12. Additive continuation of FR-01–07 at 082e2ae5e2072f6ddabd372e4d671894002578a1, draft PR #916. Author selected FR-05's Fibonacci cyclotomic quarter-turn and said "BRO: you just unlocked the gamma function." Scope: exact Gamma reflection transport, ordered finite root product completion, and the irrational golden routing word's weighted Gamma finite part. Read pinned FR-05/06 and AGENTS.md. No change to original source or other research packets. Classical ingredients explicitly credited to NIST DLMF 5.5.1/3/4 (recurrence/reflection), 5.8.1/2 (Euler/Weierstrass product), 25.11.13/18 (Hurwitz value and Lerch derivative), https://dlmf.nist.gov/5.5, https://dlmf.nist.gov/5.8, https://dlmf.nist.gov/25.11 (entries checked). No novelty claim for Gamma itself, finite sine products, Hurwitz zeta or continued fractions. No proof of RH, π normality, Collatz, physical Gamma/virtual-field identification or ER=EPR.

## FR-08 — Gamma-valued Fibonacci reflection transport (PROVED LOCAL, classical identities)

Use FR-05's q=F_(j+1), p=F_j, omega=exp(2πi/q), R(h)=-p^-1 h mod q and exact Fourier coefficient c_h. For h nonzero set x=h/q and y=R(h)/q using canonical representatives in (0,1). On even j, R²=-I; the four-step path is x,y,1-x,1-y,x (some nonprimitive modes may have shorter periods). Euler reflection gives G(x)=Gamma(x)Gamma(1-x)=π/sin(πx). Since 1-exp(2πix)=-2i exp(πix)sin(πx),

    -q c_h = exp(iπ(x-y)) G(y)/G(x).

This is an exact Gamma-pair amplitude and phase transport law in the common root basis. The orbit product is one by telescoping. In particular the product of the first two factors on an even-j orbit equals exp(iπ(2x-1)); the amplitude cancels because G(1-x)=G(x). This is a coherent algebraic relation, not a proof of physical quantum phases. The ratio identity is valid for every coprime p/q, whereas the Cassini square-to-reflection property is the special Fibonacci feature.

Reflection is insufficient to select the full Gamma function. For any real c, the mutant F(z)=Gamma(z) exp(c sin³(2πz)) has exactly the same reflection product, recurrence F(z+1)=z F(z), normalization F(1)=1 and logarithmic derivative at 1. It differs for c!=0; hence even a single slope anchor does not fix a periodic gauge. This distinguishes the full oriented continuation from a reflection-only transformer. Log-convexity on positive reals plus recurrence/normalization would select Gamma by the classical Bohr–Mollerup characterization; below use an explicit ordered finite spectrum instead.

## FR-09 — full Gamma from an ordered finite root carrier (PROVED LOCAL)

Let q>=2, m=floor(q/2). On the ordered half-circle define the shifted chord product for complex z,

    C_q = (q/π) sin(π m/q),
    G_q(1+z) = C_q^z ∏_(n=1)^m sin(π n/q)/sin(π(n+z)/q).

The positive real C_q uses the real log; the product itself retains complex signs. This uses the marked root order, analytic shift and an explicit normalization, not merely the unordered orbit of R. It is meromorphic, G_q(1)=1. The exact finite recurrence, by telescoping, is

    G_q(2+z)/G_q(1+z) = C_q sin(π(1+z)/q)/sin(π(m+1+z)/q).

This tends to 1+z as q increases. More strongly,

    G_q(1+z) -> Gamma(1+z)

locally uniformly off z=-1,-2,..., with relative error O_K(q^-2) on every compact K disjoint from those poles. Thus the Fibonacci denominators give a cofinal Gamma construction; arbitrary q tending to infinity works too. The special quarter-turn is not required for the one-sided limit.

Proof: let g(t)=log(sin(πt)/(πt)), analytic on |t|<1 with g(0)=g'(0)=0. Then

    G_q(1+z)= [m^z ∏_(n=1)^m n/(n+z)] exp(z g(m/q)+Σ_(n=1)^m [g(n/q)-g((n+z)/q)]).

The first bracket tends to Gamma(1+z) by Euler's product. The exponential tends to one by Taylor expansion and the Riemann sum of g'. For the stated sharper bound, the logarithm of the ratio of the first bracket to Gamma(1+z), with the branch near 1 for large m, is

    z(log m-H_m+gamma)+Σ_(n>m)[log(1+z/n)-z/n]
    = -z(z+1)/(2m)+O_K(m^-2).

This follows from the classical harmonic expansion H_m-log m-gamma=1/(2m)+O(m^-2), and Σ_(n>m)n^-2=1/m+O(m^-2), Σ n^-3=O(m^-2). Uniform Taylor expansion on a compact neighborhood of [0,1/2] gives the exponent in the second bracket as

    z g(m/q) - (z/q) Σ g'(n/q) - (z²/2q²) Σ g''(n/q) + O_K(q^-2).

Trapezoid summation gives (1/q)Σ g'=g(m/q)+(g'(m/q)-g'(0))/(2q)+O(q^-2); also (1/q)Σ g''=g'(m/q)-g'(0)+O(q^-1). Hence that exponent equals -z(z+1)g'(m/q)/(2q)+O_K(q^-2). Since g'(m/q)=π cot(πm/q)-q/m=-q/m+O(q^-1), the first-order errors cancel. This proves the relative error. The sign of the first product at negative real z is not discarded by taking real logarithms of its individual factors: the logarithmic comparison used above is a tail product near 1. No singularity crosses a fixed compact away from negative integers for sufficiently large q.

The first derivative at the normalized basepoint gives an explicit Euler–Mascheroni boundary:

    gamma = lim_(q→∞) [(π/q)Σ_(n=1)^floor(q/2) cot(π n/q) - log C_q].

By the proved locally uniform analytic error and Cauchy's formula the convergence error is O(q^-2). This is the derivative of the selected ordered root product, not a new assertion about the algebraic nature of gamma. Oily normalization is lambda minus this limit.

The full, unordered nonzero-root sine product instead gives

    ∏_(n=1)^(q-1) sin(π(n+z)/q)/sin(πn/q)
       = sin(π z)/(q sin(π z/q)).

The identity follows from the factorization of t^q-1 (or its sine form, fixing sign at 0<z<1); values at removable singularities are taken by continuity. As q→∞ this gives sin(πz)/(πz)=1/[Gamma(1+z)Gamma(1-z)], only the symmetric reflection pair. The oriented half-spectrum and its normalization supply the separate factor. A different multiplicative normalization exp(cz) of the half-spectrum changes the limiting factor, the recurrence scale and the gamma slope; it cannot be silently ignored. The construction is a specified analytic completion of arithmetic roots, not a theorem that any unordered finite spectrum canonically determines a Gamma factor.

## FR-10 — the Fibonacci routing word carries an actual Gamma determinant (PROVED LOCAL)

Let alpha=p/q be a rational clock in FR-05. Define a_alpha(n)=floor((n+1)alpha)-floor(n alpha), f(n)=a_alpha(n)-alpha, and D_alpha(s)=Σ_(n>=1) f(n)n^-s initially on Re s>0. For the rational periodic word, mean zero implies, first on Re s>1,

    D_(p/q)(s)=q^-s Σ_(r=1)^q f(r) zeta(s,r/q).

This extends to an entire function (the only Hurwitz pole cancels). The Hurwitz identity zeta(0,a)=1/2-a and Lerch's identity zeta'(0,a)=log Gamma(a)-log(2π)/2 give

    D_(p/q)(0)= -q^-1 Σ r f(r) = (2p-q+1)/(2q),
    D'_(p/q)(0)+log(q) D_(p/q)(0)=Σ f(r) log Gamma(r/q).

The explicit D(0) also follows by telescoping f(n)=v(n)-v(n+1), where v(n)={np/q}-(q-1)/(2q); Σ_(r=1)^q r f(r)=-q v(1). The log Gamma common constant cancels by Σ f=0. Thus

    exp(D'_(p/q)(0)) = q^-D_(p/q)(0) ∏_(r=1)^q Gamma(r/q)^f(r).

All arguments are positive; no log branch ambiguity. This is a signed, source-marked weighted Gamma product, not an unweighted determinant over a freely chosen phase family. The q-dependent normalization is mandatory: D_(p/q)(0) tends to lambda-1/2!=0, so the unnormalized product generally diverges.

We can prove convergence of this quantity along the actual Fibonacci clocks, beyond FR-05's Re s>0 comparison.

## FR-11 — extension through zero, with an irrational golden Gamma finite part (PROVED LOCAL)

For the irrational clock alpha=lambda define v_alpha(n)={n lambda}-1/2. For rational Fibonacci convergents alpha=p/q define v_alpha(n)={np/q}-(q-1)/(2q). In each case f(n)=v_alpha(n)-v_alpha(n+1). Uniformly over these clocks,

    |Σ_(n=1)^N v_alpha(n)| <= 5[1+2 bitlength(N+1)].

Proof: for each Fibonacci denominator Q=F_(i+1) not beyond the rational clock's own denominator, write P=F_i. The consecutive convergents bracket lambda in nested intervals (the next fraction is their mediant), so |alpha-P/Q|<=1/(Q F_(i+2))<=1/Q²; the irrational case obeys the same bound. For any initial shift x, the Q points {x+nP/Q}, 0<=n<Q, are an equally spaced grid. Their centered sum relative to 1/2 is {Qx}-1/2. Perturbing by n(alpha-P/Q) displaces each by less than 1/Q before taking fractional parts; at most two grid points can wrap, and the sum of the absolute pre-wrap perturbations is at most one. Thus the block centered sum has magnitude at most 4 (Q=1 is trivial). Greedy decomposition of a positive N into Fibonacci lengths uses at most 1+2 bitlength(N+1) blocks, since F_(i+2)>=2F_i and indices strictly decrease. For rational alpha remove complete periods if N>q, since v_alpha has exact mean zero. On the remaining length <=q the different centering adds at most 1/2 in total. This gives the uniform bound above. The block argument applies with any initial shift; no independence of the mechanical word is assumed.

Summation by parts yields

    D_alpha(s)=v_alpha(1)+Σ_(n>=2) v_alpha(n)[n^-s-(n-1)^-s].

The series converges normally in the sense of locally uniform analytic convergence on Re s>-1: the weight is O_K(n^-Re(s)-1) and its consecutive difference O_K(n^-Re(s)-2); the O(log N) bound on potential sums gives uniform tail O_K((1+log N)N^(-1-min_K Re(s))) by a second summation by parts. On Re s>0 the first summation by parts already identifies it with the original Dirichlet function. For each fixed n, rational Fibonacci v_alpha(n) tends to irrational v_lambda(n), since n lambda is not an integer. The uniform tail proves locally uniform convergence on Re s>-1, including derivatives by Cauchy's formula. In particular

    D_lambda(0)=lambda-1/2,
    D'_lambda(0)=Σ_(n>=2) ({n lambda}-1/2) log((n-1)/n),

with convergence by the same partial-sum estimate. This provides an explicit conditional series, not an absolutely convergent uncentered harmonic sum.

Therefore the normalized, finite Fibonacci Gamma products converge:

    lim_(p/q→lambda) q^-[(2p-q+1)/(2q)] ∏_(r=1)^q Gamma(r/q)^[a_(p/q)(r)-p/q]
      = exp(Σ_(n>=2) ({n lambda}-1/2) log((n-1)/n)).

The derivative difference is O((1+log q)/q): for n<q, floors agree by FR-05, and |v_(p/q)(n)-v_lambda(n)|<=n/q²+1/(2q). Multiply by |log(1-1/n)|<=1/(n-1) for n>=2 and sum to q-1; each remaining series tail is O((1+log q)/q) by the uniform bound. This is a specific source-weighted Gamma limit derived from the golden natural routing grammar. It is not equal to the Gamma function itself as a variable function, nor a new claim of a closed form for the limit. The half-spectrum construction FR-09 reconstructs the full function and is a separate result.

## Claim boundaries and Fellowship ledger

FR-08–11 PROVED LOCAL with classical Gamma, Fourier, Hurwitz and elementary summation ingredients explicitly credited. The physical interpretation and scholarly priority remain UNVERIFIED. The reflection-compatible periodic mutant rejects an unrestricted reflection-only identification. Non-Fibonacci q also reconstruct Gamma, so Cassini does not uniquely create it; Cassini supplies the finite orientation/reflection coupling in the native Fibonacci carrier. The weighted product uses actual periodic routing values rather than just a chosen spectrum. None of these results identify the selected BBP or Collatz source with the golden grammar. No RH, π-normality or physical energy theorem follows. The next load-bearing probe is an authenticated transport from a different arithmetic carrier to these exact Gamma factors, with its source anchor and chronology preserved; generic finite sine products cannot establish that transport.

Frodo follows the marked natural clock; Sam keeps the ordered half-spectrum, the rational residues, q normalization and the phase sign. Smeagol proposes the reciprocal Gamma factors. Gandalf checks both reflection and oriented completion. Gollum is a periodic gauge or a source substitution that leaves the reflection law intact while altering the individual factor. The user’s integration-constant intuition thus requires not merely a point normalization, but a sufficiently restrictive source-derived completion law.

## Validation receipt

Executed gamma_probe.py locally, Python with mpmath 55 decimal digits: 22 rational Fibonacci clocks, 121,390 exact discrete-potential sites, 46,356 exact quarter-turn label checks, 364 high-precision Gamma-reflection ratio checks. Tested G_q at z=1/4,1.3,0.4+0.8i,-1.4 over five Fibonacci denominators 377,610,987,1597,2584. Maximum observed relative error at q=2584 was 8.839268811e-7; derivative error 8.211872385e-8. Five weighted Gamma finite parts compared to a separately truncated 100,000-term irrational series; difference at q=2584 was 0.001485588954. The truncated sum evaluated to approximately 0.0911723646513052. These are numerical smoke checks, NOT certified numerical intervals; the analytic convergence and error orders are proved separately above. The Python exact integer probe also checked the D(0) numerator and conservative potential partial-sum bound. Source blob 8b76719cc79de51523a67b521934a8c5e5a91406 matches the locally executed file. No full project test, Lean or hosted CI result asserted. Additive continuation of the open FR draft, no main/sibling edits.
