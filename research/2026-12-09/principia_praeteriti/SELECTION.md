# PT-07 — finite negative-rail regularity versus old-charge alias capacity

## Setup and purpose

This theorem connects PT-02's all-depth selected origin to the actual old-charge comparison states in #790 NU-09 and #791 APX-01–05. Those packets prove that the native old omitted conductor has enough mass to realize arbitrary future words while retaining terminal denominator and selected primary/binary screen. We now impose an additional finite negative-clock condition and pay its exact cost. No physical prehistory is assumed; the rational negative source extension is fixed as in RAIL.md. The authentic zero seed is never randomized.

Let B>=1, N=2B+1, actual R_N=A/q reduced, q odd, q=Q E with Q the retained coprime complete-primary divisor (e.g. 3 and 5), log Q=o(B). Fix 0<lambda<=1, E0=gcd(E,D_floor(lambda B)), D_n the native lcm of reduced positive forcing denominators. Inherit NU-09/PF-05:
    log E0=(6 lambda+o(1))B.
The comparison seed s=k/E0 is a NORMALIZED REAL RATIONAL LIFT, 0<=k<E0. Set R_n(s)=R_n+b^n s for all integer n using the bilateral recurrence, original forcing unchanged. Terminal denominator q is preserved exactly when gcd(u+Ck,E)=1, u=[A Q^-1]_E, C=b^N E/E0. For the primes p with 0<v_p(E0)=v_p(E), this excludes exactly one residue of k mod p. Partial-depth primes impose no restriction; all these claims are inherited from NU-09. Set P to this set, m=|P|, rho=prod_(p in P)(1-1/p). Then m=O(B/log B), log(1/rho)=o(B). These alternative histories preserve the actual terminal Q-charge, elapsed binary register, and native scaled grids from their positive onset; they do NOT preserve the full earlier source history.

## Exact negative-rail restriction and integer-lift boundary

For L>=0 integer, PT-02 and R_-L in Z_2 imply
    R_-L(s) in Z_2 iff k=0 mod b^L.
If the condition fails, v2(R_-L(s))=v2(k)-4L exactly. If it holds, the state is integral at every integer clock n>=-L. With the normalized real lift this is a true reduction in the set of allowed seeds. At L>=ceil(log_b E0), only k=0 can survive; requiring all L also uniquely selects zero independently of any finite denominator cap.

CRITICAL caveat: negative-time integrality depends on the chosen REAL/RATIONAL lift, not only the fractional phase. If integer lifts s=k/E0+t, t in Z unbounded, are allowed, for ANY fixed finite L one may solve k+t E0=0 mod b^L (E0 is odd). This passes that negative-depth test without changing ANY forward fractional phase. One single fixed rational lift passes all depths iff it is zero. Thus a finite-depth discrimination theorem must declare its lift or an independently paid height bound. Neither raw coordinate zero nor a Q/Z observation supplies that datum automatically.

## Uniform relative count after imposing backward regularity (paper proof)

Write k=b^L r, 0<=r<E0/b^L. The forbidden congruences at odd full-depth primes transport to one forbidden residue each in r (b^L a unit). For every half-open interval I inside [0,1), the reference grid count of allowed normalized seeds now obeys the exact APX-SIEVE bound
    |C_I-rho X |I|| <= e_a X |I|+M_a, X=E0/b^L,
where a is any positive even truncation order, e_a the elementary symmetric function of degree a of (1/p)_(p in P), M_a=sum_(j<=a) binom(m,j). Here X need not be integral: counting integers r in X I differs from interval length divided by each CRT product by at most one. The Bonferroni proof is identical to APX-01 with the new step; there is no independence assumption about the source.

For d>=1, d<=B, and a seed cylinder I of radix depth H<=B and arbitrary position, define the completed target word
    Z_d(s)=[floor(b^(B+1+d)(beta+s))]_(b^d), beta=15pi/16.
Its preimage for each target z inside I has total length |I|/b^d, by period b^-(B+1), and at most b^(B+1-H)+1 interval pieces. Sum the interval bounds as in APX-02. Each allowed word count has relative error <=
    eps_a(B,d,L)=e_a/rho + 2 b^(B+1+d+L) M_a/(rho E0)  (PT-NEG-WORD)
from the common expected count mu=rho E0 b^(-L-H-d). If eps<1, EVERY word occurs in EVERY such cylinder and the conditional uniform allowed-seed word law lies between (1-eps)/[(1+eps)b^d] and (1+eps)/[(1-eps)b^d] pointwise. This is a uniform relative finite counting statement on the comparison ensemble.

Asymptotic threshold: suppose L/B->ell>=0 and d/B->delta in (0,1]. If
    6 lambda>(1+delta+ell) log b,
then choose full inclusion-exclusion (even a>m, e_a=0, M_a=2^m); since m and -log rho are o(B), eps decays exponentially uniformly over H<=B and all prefix positions. Conversely if 6 lambda<(1+delta+ell) log b, choose H=B. Even before removing the forbidden congruences, at most E0/b^(L+B)+1 seeds lie in that cylinder. The fraction of supported words is at most min(1,(E0/b^(L+B)+1)/b^d), which tends to zero exponentially. An empty cylinder cannot realize all words; its conditional probability is undefined. Equality is not settled. Thus the first-order capacity threshold away from equality is SHARP in the normalized-lift family:
    lambda_c(ell,delta)=(1+delta+ell)log(16)/6.
For lambda=1, delta=1, full B-digit seed prefix and output word, the critical additional negative-depth fraction is
    ell_c=6/log(16)-2=0.16404256... .
Even a negative rail of length less than this fixed fraction of the shell does not remove whole-word ambiguity at sufficiently large B. This does not say that a physically implemented observer has that capacity or that the full zero-seed source is unidentifiable.

## Exact constructive controls

For d=B, write S=b^B, K_N=b^N. For each prescribed word z and any H<=B seed cylinder choose the first interval
    z+j S+1/4 <= R_N+K_N s < z+j S+3/4
fully contained in it. Such a choice exists since the left endpoints are spaced S/K_N and the cylinder length is at least b^-B=b S/K_N. The interval length is 1/(2K_N). PT-NEG-WORD at d=B is also the relative count error bound for this interval (expected rho E0/(2 b^(N+L))). The authentic positive completion tail 0<K_N beta-R_N<1/4 (inherited APX-04/#808), so the completed target word is exactly z. For other d use the analogous raw cutoff B+1+d and the terminal constraints at N. This construction does not consult pi's target digits to choose the word or the root.

At B=1024 and L=128 the executed optimized even-order sieve gives log10 eps approximately -10.13282708, a strict exact integer comparison eps<1. Thus all words exist after 128 negative-clock checks in the normalized lift, with identical retained terminal primary and binary screen. The finite replay constructed 12 distinct target/prefix trials there (four words, three prefix positions); no claim to have enumerated all 16^1024 words. At L=204 the bound is vacuous and no trial found a seed; this is a finite diagnostic, not the sharp impossibility proof. Across six shells, 132 successful alias constructions, 132 exact backward rational integrality checks and 72 one-numerator mutations failing the depth test. The proof above, not finite examples, establishes the general threshold.

Consequent selection obstruction: the authentic full negative rail is a legitimate mathematical origin mechanism, but a finite observer may still see identical terminal constraints and a radically different hidden winding within a long, fully checked negative aperture. In particular the all-zero completed word comparison has near-unit late-shell real signed mean (APX-04), despite finite negative-rail regularity. Do not claim that any universal bound based only on these finite screens forces pi normality. The all-depth boundary identifies the trajectory; identifying it and proving its selected Weyl cancellation are different obligations. The new neutral quadratic zero and signed prime-band aperture in this packet are source-specific, but the missing bound is transport/coupling to the actual late signed contraction, not another prior on unselected states.
