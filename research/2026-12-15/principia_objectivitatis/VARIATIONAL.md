# PRINCIPIA OBJECTIVITATIS II — least action, arithmetic height and coordination entropy

2026-12-15. Additive continuation of OB-01–06, parent af33e1a543e78c1b1b7106b8703c1e674a65e25f, main 58fc90ef24ef75d0dd070b023979db06a1524b5d. Author's refinement: the zero origin need not uniquely select the BBP path; it might select an efficient equivalence class of paths. Steelman: derive an actual variational distinction, identify the costs of coherent boundary compensation, and seek an admissible source-sensitive comparison. No headline promotion.

## Passport

Use the literal r_n, b=16, U_0=0, U_n=b U_(n-1)+r_n, alpha=pi/16, T_n=sum_{j>=1}b^-j r_(n+j), U_n+T_n=b^n alpha and 0<T_n<(8n+1)^-2 from the [proof spine](../../../docs/principia/PROOF_SPINE.md). Read [C2-3 null family](../../2026-11-05/main_xx_forge/front_c/PROOFS.md), [BF-08–10 radial compensation](../../2026-12-12/principia_bifurcationis_bbp/SIGNED_UNIT.md), [ACTIONIS](../../2026-12-12/principia_actionis/README.md), [AC-08](../../2026-12-09/principia_activationis/ARITHMETIC.md), OB-01–06. The one-dimensional rational nullspace and endpoint identity are inherited, not re-proved by this packet. All variational results specify the admissible space and declared cost; no physical action, thermal law, algorithmic complexity lower bound, or scholarly priority claim.

## OB-07 — a whole interval of action exponents selects the canonical representative [PROVED LOCAL]

In the rational period-eight BBP family let q_n=sum_{j=1}^8 v_j/(8n-8+j) with v=(8,-8,-4,-8,-2,-2,1,0). C2-3 identifies the complete rational fixed-endpoint fiber as r_n+lambda q_n, lambda in Q. The known zero relation also gives the same endpoint for real lambda. The asymptotics are r_n=15/(64 n²)+O(n^-3), q_n=-15/(8n)+O(n^-2), by expansion of the four/eight rational terms. Thus for any real theta satisfying 1<=theta<3,

    S_theta(lambda)=sum_{n>=1} n^theta |r_n+lambda q_n|²

is finite iff lambda=0. Proof: at zero the summand is O(n^(theta-4)), summable; at any fixed nonzero lambda it is asymptotic to (225 lambda²/64)n^(theta-2), nonsummable. For theta<1 all members have finite action; for theta>=3 even the canonical representative diverges. This is a sharp exponent-window result within the declared null family. In BF-10 language the order-one radial contribution has been canceled while preserving the endpoint.

At theta=1 define A_N=sum_{n<=N}n r_n², C_N=sum n r_n q_n, D_N=sum n q_n². Then D_N=(225/64)log N+O(1), C_N converges absolutely, A_N converges. Exact quadratic minimization gives

    S_N(lambda)=A_N+2 lambda C_N+lambda² D_N,
    lambda_N=-C_N/D_N,
    min S_N=A_N-C_N²/D_N.

Hence lambda_N=O(1/log N), and the finite-volume saving from the exact canonical value is O(1/log N). For rational coefficients lambda_N is rational and the minimizer belongs to the inherited fiber. An infrared action criterion selects the canonical representative asymptotically, even when the finite cutoff optimizes at a nonzero lambda. This is a real variational selection theorem, not a normality theorem.

Next test: extend the fixed finite-dimensional source class using source-preserving BBP transformations; establish the true nullspace before claiming minimality. Cost n^theta is declared, not inferred as a unique intrinsic geometry.

## OB-08 — local endpoint-preserving variation defeats unrestricted least forcing action [PROVED LOCAL / REFUTED shortcut]

Fix theta=1 and enlarge the admissible space to positive decreasing rational taps with the same endpoint, zero seed and all-order asymptotics as the literal source. For n>=2 write a=r_n, c=r_(n+1), D=n+b²(n+1), G=b(n+1)c-n a. Change just two consecutive taps by (a,c)->(a+t,c-b t). Their weighted endpoint contributions cancel exactly since b^-n t-b^-(n+1)b t=0. The new U_(n+1) equals the original and all later U agree. The local action changes by

    S_new-S_old = D t²-2G t.

Since G~(b-1)15/(64n)>0 for sufficiently large n, take positive rational t<2G/D and sufficiently small to keep the strict ordering of neighboring taps (r_n is strictly decreasing from the proof spine). The action strictly decreases while the endpoint, all-order asymptotics, chronology after n+1 and zero seed are unchanged. The unconstrained optimum is t=G/D, with saving G²/D. The exact probe checks five constrained choices including n=2.

This does not refute OB-07: the edited taps are not generally in the eight-pole fixed rational family, nor in the exact local denominator/support contract. It refutes interpreting OB-07 as a least-action theorem over all rational chronological histories. The arithmetic admissibility constraints, not smooth positivity/monotonicity, are load-bearing.

## OB-09 — uniform endpoint transport on action-bounded paths [PROVED LOCAL]

Let theta>0 and consider any real tap tape a=(a_n) with sum n^theta |a_n|²<=M, origin zero and endpoint beta=sum b^-n a_n. Its chronological state is V_n=b^n beta-T^a_n. Cauchy–Schwarz gives the uniform tail bound

    |T^a_n| <= sqrt(M) (n+1)^(-theta/2)/sqrt(b²-1).

For any two such tapes with the same beta (even chosen anew at each shell), the corresponding raw circle phases differ by at most twice that bound, uniformly n>=B. For fixed h their normalized shell Weyl sums therefore differ by O_h(sqrt(M) B^(-theta/2)). The Green energy with kernel B_2({x-y})/2 differs by the same order since the kernel is Lipschitz. This proves that the normality verdict and fixed-frequency asymptotics are invariant throughout a uniformly action-bounded fixed-endpoint class. For a single theta=0 square-summable tape the tail norm tends to zero but there is no uniform-in-tape rate from the total bound alone.

This is the precise affirmative part of the author's efficiency reframe: uniqueness of microscopic representative is unnecessary. But merely choosing a more efficient representative within a fixed-endpoint bounded-action fiber cannot prove the shared asymptotic law. A comparison whose endpoint is known normal would already change or solve the endpoint problem. The needed variational comparison must yield a bound from *independent arithmetic constraints*, not just interchangeable tap descriptions.

## OB-10 — rational-tail impostors and an arithmetic-height rigidity threshold [PROVED LOCAL]

There is an explicit source of hostile zero-seeded tapes even when positivity, decreasing forcing, polynomial denominator height and arbitrarily many (fixed) asymptotic coefficients are prescribed.

Fix K>=3. For k>=1 define the exact rational coefficient R_k=sum_{(w,a)=(4,7),(-2,4),(-1,3),(-1,2)} w a^(k-1)/8^k. Then r_n=sum_{k=1}^K R_k n^-k+O_K(n^(-K-1)); R_1=0, R_2=15/64. Define c_2,...,c_K recursively:

    (b-1)c_k = R_k - b sum_{j=2}^{k-1} binom(k-1,j-1)c_j.

Put Q_K(n)=sum_{k=2}^K c_k/n^k. Expanding (n-1)^-j shows exactly that

    a_n=b Q_K(n-1)-Q_K(n)=r_n+O_K(n^(-K-1)).

In particular c_2=1/64, c_3=-7/512, c_4=55/4096. Telescoping the exponentially weighted future gives sum_{j>=1} b^-j a_(n+j)=Q_K(n) for n>=1. Thus T_n-Q_K(n)=O_K(n^(-K-1)) by the absolutely convergent tail comparison. The coefficients need no unknown digits or real fitting.

For any sufficiently large N retain the genuine taps through N and then use a_n for n>N. Both the tail and the edited tape are rational at every clock. Its new endpoint is the explicit rational

    beta_N=b^-N(U_N+Q_K(N)).

The exact future identity is V_n=b^n beta_N-Q_K(n), n>=N. Because beta_N is rational, the completed circle orbit is eventually periodic; Q_K(n)->0, so the raw orbit is not normal. The genuine and fake tapes share the entire first N chronological states and their first K inverse-clock asymptotic coefficients. For sufficiently large N positivity and strict decreasing order hold through the splice and tail: r_n~15/(64n²), r_n-r_(n+1)~30/(64n³), and the uniform O(n^(-K-1)) errors are o(n^-3). The new taps have denominator <=C_K n^(2K) since Q_K(n) and Q_K(n-1) have denominators dividing fixed constants times n^K and (n-1)^K. At K=2 the leading coefficient is matched and the tail is still positive decreasing, but the splice monotonicity is not asserted asymptotically by this argument; the finite probe checks the example at N=64.

For 1<=theta<3 the mutant has finite action; the weighted squared difference is O_K(N^(theta-2K-1)), by summing n^(theta-2K-2). Its action tends to the canonical action as N increases. Hence even a finite-action rule combined with an arbitrary fixed number of smooth asymptotic moments and a polynomial-height bound whose exponent is allowed to grow with K does not establish normality. This is a stronger quantitative mutant than simply dropping the source after a finite prefix.

**Height threshold.** For rational x,y of denominators D,D', if x!=y then |x-y|>=1/(DD'). The literal r_n has denominator <=(8n)^4. Suppose a rational mutant has denominator <=C n^d for one fixed d and |a_n-r_n|<=C' n^-s for some fixed s>d+4. Then for all sufficiently large n the inequality forces exact equality. Consequently any such tape differs only finitely from r_n. For zero or any rational origin its endpoint differs from alpha by a rational number and cannot itself be rational. By the rational-translation invariance already proved in C2-2(c), the normality verdict is identical to alpha's, not thereby established. If a nonzero edit is bounded by b^-n², its denominator must be >= b^(n²)/(8n)^4. This is an exact cost of hiding a nonzero source edit under a very deep smooth aperture.

This threshold is an actual source-rigidity result: analytic matching and arithmetic height couple quantitatively. It does not exclude biases in the literal source. Also, endpoint beta_N is not alpha; the rational-tail impostors are admissible only for the relaxed source class, never the exact fixed endpoint/BBP law. The finite probes at N=64 verify exact coefficient matching and telescoping for K=2,3,4,6,8.

Next lamp: obtain a similarly quantitative *coherence-to-height* implication for the genuine selected carry/complement, not just forcing perturbations. That implication is open.

## OB-11 — an exponentially small origin can buy a whole coherent shell [PROVED LOCAL]

The OB-05 dyadic origin had order-one magnitude in one lift. We now enforce an exponentially small magnitude AND preserve the exact odd-prime rails.

Let N=2B-1 and choose eta>0 and B large enough that r_j<=(b-1)eta and (b+1)eta+r_j<1 for B<j<=N. Mutate only the origin s in [0,b^-B). Consider the event A that all circle phases U_n+b^n s, B<=n<=N, lie at circular distance <=eta from 0. Use the unique lift y_n in [-eta,eta] (eta<1/2). If A holds, y_(n+1)=b y_n+r_(n+1)-m for integer m. The bound on m forces m=0. Conversely, any terminal y_N in [-eta,eta] yields via inverse recursion

    y_n=b^(n-N)y_N-sum_{j=n+1}^N b^(n-j)r_j.

The positive tail is bounded by eta(1-b^(n-N)), so all earlier y_n are in [-eta,eta]. Thus the event is exactly a single circular interval of initial shell phase y_B, of length

    2 eta b^(-(B-1)).

Uniform s on [0,b^-B) maps to uniform initial shell phase. Hence the above is the *exact* event probability, independent of the original phase and of the detailed forcing values satisfying the bounds.

On the dyadic grid s=j/b^J, 0<=j<b^(J-B), J>=N, the number of locking origins differs from 2 eta b^(J-N) by at most 1 (closed endpoints; seam counted once). If this quantity is an integer and neither endpoint is on the grid, equality holds. With eta=1/64 and J=N+3 there are exactly 128 such origins whenever endpoints miss the grid; in all cases there is a locking origin. Every seed is dyadic, so every odd-primary component of every U_n is unchanged. Also 0<=s<b^-B and |b^n s|<=b^(n-B) at early n<B. For the phase bank on the shell |W_h(s)-1|<=2 pi |h| eta. One may take eta=eta_B tending to zero subject to r_j<=(b-1)eta_B and increase J-N to ensure a grid witness. For example eta_B=B^-1 for sufficiently large B, J=N+ceil(log_b B)+2. Then coherence tends to one. For the R1 return Y_n the lifted equation gives Y_n mod1=(b²-1)y_n/b + r_(n+1)+r_(n+2)/b plus an integer/b term depending on the winding; the earlier phase lock alone need not fix that term. The exact lock from OB-05 or a stronger unwrapped control must be used to certify raw R1 failure, not the mere circle lock. OB-12 instead handles the return directly.

Thus any continuous magnitude-only origin penalty with cost tending to its minimum at zero, plus any forcing-only cost, has no shell-uniform positive action gap separating lock from zero. A fixed dyadic s is eventually an integer translation, so this is a family of finite-shell controls, not a single dyadic nonnormal real. Their relative *precision* cost is very different: the uniform shell-origin reference assigns locking a fraction 2 eta b^(-(B-1)). The minimum relative entropy of any law supported on A, with respect to this reference, is

    -log Pr(A)=(B-1)log b-log(2 eta).

Proof: D(Q||P)=D(Q||P(.|A))-log P(A) for Q supported on A, with equality at the conditional law. This is an exact extensive statistical coordination cost in nats, not a lower bound on the denominator of every individual locking seed, its physical work, or its program description length. The explicit lock algorithm may have a short description conditional on B and the source. No inference from Kolmogorov simplicity.

## OB-12 — exact finite-word coordination action and an R1 ensemble bound [PROVED LOCAL; selected OPEN]

Here the allowed comparison family is *actual same-forcing rational origins*, not OB-03's arbitrary character readouts. Fix B>=4, L=B-3, and sample

    s_j=j/b^(B+L), 0<=j<b^L

uniformly. All lie in [0,b^-B), and their entire odd-prime field is unchanged. Let completed Y_n^*(s)=(b²-1)b^(n-1)(alpha+s) mod1 for n=B+1,...,2B-3, exactly L clocks. At the first clock this phase is a fixed offset plus (b²-1)j/b^L mod1. Since gcd(b²-1,b)=1, it is precisely a translated uniform grid of size b^L. Every length-L radix-b cylinder contains exactly one point of a translated grid of spacing b^-L (half-open bins). The subsequent completed Y_n^* follow T, so their leading digit word is exactly uniform on all b^L words. This requires no normality input and no random actual forcing. In particular, the number of words with given counts n_a, sum n_a=L, is L!/prod n_a!. For type p_a=n_a/L, its reference probability is

    P(type p)=b^-L L!/prod n_a!,
    -log P(type p)=L D(p||uniform)+O_b(log(L+1)).

The latter follows from log m!=m log m-m+O(log(m+1)), including empty counts. Conditioning on any type costs exactly this negative log probability in relative entropy, as OB-11. For fixed block width k and L a multiple of k, identical reasoning on the nonoverlapping k-digit blocks gives the same exact formula with alphabet b^k and sample count L/k. This is a statistical coordination action generated by the radix recursion itself, not an assumed cost proportional to observed bias. It is a cost on a specified ensemble of actual origin perturbations.

**R1 lower rung with an explicit exponential rate.** For raw Y_n(s)=(U_(n+2)(s)-U_n(s))/b, the distance to completed Y_n^*(s) is |T_n-T_(n+2)|/b<1/b. Any completed leading digit in {5,6,7,8,9,10} therefore guarantees that the raw return lies in [1/4,3/4]. The number X of these robust digits under the finite origin ensemble is exactly Binomial(L,3/8). If raw middle-half fraction is <3/16, then X<3L/16. By applying Markov to 2^-X,

    P(raw fraction <3/16) <= 2^(3L/16) (13/16)^L = exp(-c L),
    c=log(16/13)-(3/16)log 2>0.

Positivity follows, for example, from 8*(13/16)^16<1 by integer arithmetic. Thus this fully authenticated forcing ensemble has an exponential-in-B R1-type concentration, stronger than the OB-03 character-ensemble rate for this observable. Deleting the few shell endpoints costs O(1/B). The exact-zero origin is one member of mass b^-L. An exceptional set of measure exp(-cL) need not exclude it. Every fixed s_j is rational and has the same eventual normality verdict by C2-2(c); the distribution depends on B, so finite uniformity does not establish that shared verdict.

Crucible: the same grid/word proof works if alpha is replaced by *any* real endpoint, including a rational endpoint, with the appropriate forcing/tail. Hence this entropy and the generic radix recursion cannot select a normal endpoint. The exact probe certifies the completed words using rational BBP endpoint bounds and checks the robust-digit implication against actual raw returns for B=4,5,6 (4,368 seeds total).

## OB-13 — entropy-budget transfer: the precise conditional bridge [PROVED LOCAL lemma; source construction OPEN]

For the reference P_B of OB-12, let A_B be the low-return event with P_B(A_B)<=exp(-c L). For ANY comparison law Q_B on the same grid, the data-processing/log-sum inequality yields

    D(Q_B||P_B) >= Q_B(A_B) c L - log 2.

Proof: project to the two-event partition, use binary relative entropy, and bound the binary Shannon entropy by log 2. If one could construct Q_B with D=o(B) and with Q_B(A_B)>=rho>0 whenever the literal selected source violates an appropriately slackened R1 target, this would prove R1. The slack is essential if the comparison observable has boundary effects. This is a conditional proof route, not a free change of prior.

The naive transport fails sharply. A Dirac at s=0 costs L log b. A distribution constrained to origins in an interval of length O(b^-N) to keep every late phase uniformly close has at most O(1+b^(B+L-N)) grid points; hence its entropy deficit is L log b-O(1) at the OB-12 depth. More generally a prescribed initial seed subinterval of relative length b^-k costs at least k log b-O(1) when the grid resolves it. Near-zero amplitude alone does not pay the information budget, and source simplicity alone does not imply a low KL law. To exploit this bridge, the objective CUCC must supply a lawful low-entropy-cost *comparison with a protected coarse readout*, using the exact arithmetic origin/complement coupling. Such a Q_B is not constructed here.

The next concrete goal is a source-derived height/entropy estimate for R1: use authenticated denominator/prime births, binary origin and actual recurrence to bound the size of the low-return consistency class or the selected restriction cost. An estimate must distinguish OB-10 rational-tail impostors, OB-11 small-origin controls, OB-05 dyadic return lock, and fixed rational endpoints. The fixed-source problem remains OPEN; do not replace it by a typical-seed result.

## Claim ledger

| ID | Verdict | Scope |
|---|---|---|
| OB-07 | PROVED LOCAL | finite action unique in inherited fixed-period family, sharp exponent window and finite minimizer |
| OB-08 | PROVED LOCAL / REFUTED | unconstrained smooth forcing action not minimized by canonical tape |
| OB-09 | PROVED LOCAL | uniform endpoint transport for action-bounded paths |
| OB-10 | PROVED LOCAL | rational-tail impostor at any fixed order; height/matching threshold |
| OB-11 | PROVED LOCAL | exact shell-lock cylinder measure, vanishing amplitude dyadic controls, entropy cost |
| OB-12 | PROVED LOCAL | exact origin word counts, type action and R1 ensemble concentration |
| OB-13 | PROVED LOCAL conditional lemma | low-KL transfer principle; lawful selected comparison remains OPEN |

TLICA: contact is exact rational recurrence and exact finite counting, source-map adequacy requires zero origin AND exact denominator/support rules; ensemble cost differs from selected point; no independent physical law or blind witness. Pathway gap is the source-sensitive coercivity, not availability of a positive ruler. R0, R1, TARGET PS and pi normality remain OPEN.
