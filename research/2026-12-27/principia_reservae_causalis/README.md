# PRINCIPIA RESERVAE CAUSALIS
## Seed-relative compensation, first-passage frontiers, and signed renewal supply

2026-12-27. Additive research child of OM #1130 (remote 79da1b911d80a56e99719b96d10d79efbeca2857); SV #1131 (cc230a88c45414b093845d45001e0a258b3a799c) read-only mathematical sister. No main merge. Genuine positive odd accelerated Collatz, exact original source/deck, no claimed physical energy constraint. The 5-unit compensation count is the declared CV/SV model, not matter particles or a measured resource.

**Steelman.** A source-relative reserve should be an independently constrained cost of an actual common history. We first derive the finite inverse problem *which sources can sustain any prescribed reserve before descent?* No source-age or binary-bit resource ceiling is assumed. Passing the global proof gate would require the minimum such source to tend to infinity. A finite exact search at each level and zero asymptotic density are not that theorem.

## RC-01 — Exact signed clock, source-relative coercivity and first passage

For positive odd x=x_0>=3, T(x)=(3x+1)/2^a, a=v2(3x+1), define V_i=Σ_{j<=i} a_j, P_i=2^V_i, H_i=3^i, full affine carry C_i, C_0=0 and C_(i+1)=3C_i+P_i. Then P_i x_i=H_i x+C_i. Define unit reserve r_i=2i-V_i, d_i=5r_i (SV), E_i=55i-34V_i (FR/OM).

    r_0=0, Δr_i=2-a_i<=1.
    d_i=5r_i=B_i-F_i; E_i=34r_i-13i.
    B_i=5 # {a_j=1}, F_i=5Σ(a_j-2)_+.

These are not merely phases. OM's root commutator kick 1+d_local=4/2^a, hence 2^r_i=product(1+d_local); the mixed 11/13 signs alone alias, while the unsummed full dyadic lift recovers each a_j. Full C_i and ordered word remain independent lanes. SV-02's exact product gives

    2^r_i=(4^i x_i)/(x product_{j<i}(3+1/x_j)).
    A_i=product_{j<i}(1+1/(3x_j))=1+C_i/(H_i x).

Let J(x) be first strict descent below original x (infinity if absent), and tau_k(x) the first i>=1 with r_i=k (infinity if absent). We select tau_k<J, strictly BEFORE descent, not an equality at the descent event. For every 0<i<J and x>=m>=3,

    2^r_i >= b_m^i, b_m=4m/(3m+1)>=6/5,
    r_i>i/4, since (6/5)^4>2.

r_i is integer; all safe nonempty prefixes have r_i>=1 and V_i<=2i-1. Each next letter satisfying no-descent must obey 1<=a<=r_i+1; only a=1 out of root. At first passage r=k exactly, never overshoot. Moreover FR's exact shifted height estimate for all states>=m gives

    1 <= (x_i+1)/(x+1) <= (3/2)^i ((m+1)/(2m+1))^(V_i-i)
       = g_m^i R_m^r_i,
    g_m=3(m+1)/(2(2m+1))<1, R_m=(2m+1)/(m+1)>1.

For m=13 the equivalent FR/OM certificate is beta^i R_m^E_i>=1, beta=FR.contraction(13,34,55). Thus the 13/34 Fibonacci debt is not a competing clock: it is the same rank on a different affine axis. Exact proof of the sharper horizon: let h=h_m(k) be the first n>=k-1 such that either b_m^n>2^(k-1) or g_m^n R_m^(k-1)<1. For n<tau_k and n<J, r_n<=k-1 (no skipping), impossible at h. Therefore by h turns either strict descent or reserve k BEFORE descent has occurred. h>=k (at n=k-1 the two tests cannot fail since b_m<2, g_m R_m=3/2>1). For k>=1, h<=4k by the first inequality; implement rational comparisons only. This is a finite horizon in turns for an arbitrary actual seed, even a hypothetical counterexample. It is not a stopping bound.

For any m>=3 with m a certified basin floor, all survivors lie above it; the formulas sharpen automatically. No external stopping range is presumed.

## RC-02 — Exact causal interval compiler on canonical Oily-Macaroni decks

By inherited PP, each finite word w has canonical U,W, P,H and

    x=2(Pq+U)+1, x_i=2(Hq+W)+1, q>=0,
    P x_i=H x+C, C=P(2W+1)-H(2U+1).

In every node store a single integer interval I=[L,Umax] of deck quotients, with +infinity allowed, meaning every prefix is >= the ORIGINAL x and x>=m (optional upper seed cap X). On empty word L=ceil((m-1)/2), Umax=floor((X-1)/2) or infinity. PP.extend(a) gives canonical new word and birth lambda in [0,2^a-1], q_old=2^a q_new+lambda. Transport the entire interval:

    L'=max(0,ceil((L-lambda)/2^a)),
    Umax'=floor((Umax-lambda)/2^a) (or infinity).

Intersect with the actual signed affine displacement, not its absolute value:

    (H'-P') q_new + W'-U' >= 0.

If slope positive take additional lower ceiling; if negative take additional upper floor; if zero reject negative intercept. Reject empty intervals. This is exact both directions by PP replay and induction; no merging states having the same V,n or phase. The compiler carries every C_i (via ordered word and exact Mark updates), the ternary output index and binary source index, birth digits and actual q. Each surviving interval is a disjoint arithmetic progression in x.

Independent normal form for a fixed finished word: the unique odd residue t=(P-C)H^{-1} mod 2P belongs to [1,2P-1]. Every selected source equals t+2Pq. The only extra upper bounds on x are

    x <= floor(C_i/(P_i-H_i)) whenever P_i>H_i.

Intersect with [m,X] or [m,∞); convert to q bounds. If P_i<=H_i there is no extra constraint because C_i>=0 and x>0. Exact equivalence to recursive interval transport proves the code's independent comparator. This isolates the old handoff's C-Q L, here C_i-(P_i-H_i)x=P_i(x_i-x). We neither invoke nor prove first-coefficient-cross descent (RSS/CSTC).

Branch only a<=r+1; prune empty intervals; accept at r=k. Depth at most h_m(k) by RC-01, so the entire tree is finite without assuming Collatz. Accepted words are prefix-free (first hit) and their cylinders disjoint. Finite bounds on q are NOT replaced by infinite cylinders. For any finite X, exact count

    sum_leaves max(0,min(Umax,floor((X-t)/(2P)))-L+1),

where min with infinity is allowed. Every leaf carries a witness of k passage, not of nontermination. Every failed branch is rejected by an exact valuation or signed interval inequality, not by a heuristic.

## RC-03 — Minimum seed frontier and its precise open asymptotic

Let M_m(k) be the minimum positive odd x>=m with tau_k(x)<J(x). Write M(k)=M_3(k). There are always witnesses: all-one word length k has source 2^(k+1)-1 (and arbitrarily large sources in the same cylinder), x_i=2^(k+1-i)3^i-1, so M(k)<=2^(k+1)-1. Since r rises by at most one, accepted seed sets are nested, and M(k) nondecreasing. For minimum calculation prioritize nodes by their smallest admissible x; all children have first>=parent.first. The first accepted node popped has globally least first, because all unvisited descendants are under queue nodes with no smaller lower bound. This complete finite algorithm need not enumerate the full exponential frontier nor presuppose an empirical source cap. It is not uniformly efficient.

    Collatz iff M(k) -> infinity.

Proof: if every x hits 1, each x>=3 strictly descends in finite time. Any finite source window has finite maximum attained pre-descent r. Thus M eventually exceeds any X. Conversely, if a positive counterexample exists, take the least positive odd one x. Every state >=x, since any smaller state would reach 1 and force x to do so. RC-01 forces r_i->infty and hence all levels are hit. Thus M(k)<=x forever. Equivalently if M is bounded, its eventual constant seed realizes arbitrarily large r before first descent and never descends. No assertion that M diverges.

For old repo's no-descent time frontier L(n)=min{x>=3 odd: x_j>=x for j<=n}, on the same no-strict-descent convention,

    M(floor(n/4)+1) <= L(n) <= M(n), n>=1.

First inequality follows from RC-01 and no skipped levels. Second follows from r<=i, so first hit n requires at least n no-descent turns. Hence unboundedness of either frontier is exactly equivalent to the other. A positive exponential lower growth rate is sufficient but not necessary. This identifies our reserve coordinate with the old no-PD minimum-source wall, not an independent proof of it.

A universal bound r_i<=f(x) before first descent for any finite-valued source function f would prove Collatz. Bounded reserve on a full positive history is SV's stronger direct root equivalence; the pre-descent version uses strong induction. Requiring f proportional to log(x) is a stronger hypothesis, not necessary. For x=27, r_32=20 before strict descent, d=100, whereas x+1=28. In particular 2^20>28^4, so a unit-reserve cap <=4 log2(x+1) is FALSE. Already its original binary deck quotient is zero after turn 3 and remains zero; r then grows from 2 to 20. Exhaustion of original binary payload does not imply exhaustion of reserve.

## RC-04 — Exact asymptotic density, and a carry-bearing separation of finite fibres

At a fixed k, the selected set is a FINITE disjoint union of deck intervals. An unbounded q interval survives iff P_i<=H_i for every prefix, since any P_i>H_i gives finite upper cap and positive carry gives automatic no-descent otherwise. These are the old prefix-deficient words. Their source densities relative to positive odds are 1/P=2^-V by exact PP parity coding. Finite q intervals have zero natural density but may contain the minimum! Thus

    delta_k = sum_{unbounded first-hit w} 2^-V(w).

The contribution from finite fibres is counted exactly by RC-02 at finite cap, and cannot be replaced by its asymptotic density. This is a way of separating *actual* carry rescues from coefficient survival, without assuming the older CSTC wall is true.

Compute delta by rank DP: at n=0,r=0 weight 1. At each step a=1,...,r+1, r'=r+2-a, V'=2n-r' (n now new length); keep if 2^V'<=3^n. Accumulate integer word multiplicities. At first r'=k add count/2^(2n-k) to delta and do not continue this path. Every deficient first-hit word has (4/3)^n<=2^k, and (4/3)^3>2, so n<3k. This finite DP does NOT decide M: it discards finite q fibres and source residue heights within unbounded ones.

An exact exponential upper bound follows by treating the normalized odd 2-adic cylinder measure as a word-count measure. Under it a_j independent with mass 2^-a; for t>1, E[t^(2-a)]=t^2/(2t-1). Markov at length n<=3k gives

    Pr(r_n>=k) <= t^-k (t^2/(2t-1))^n.
    delta_k <= 3k (12500/13824)^k

using t=5/4, t²/(2t-1)=25/24. Exact inequality, not a real-integer probabilistic assumption. The union bound does not control the least positive representative; old crossing-depth study quantifies the obstruction to transferring a growing union of cylinders naively. RC-02 instead retains the exact finite integer lattice count and the signed carry constraints. This is density-zero of indefinitely reserve-exceeding seeds at most, NOT emptiness. No assumption that finite fibres are absent (CSTC).

## RC-05 — Oily renewal supply and the zero-price recharge hostile family

Define local binary fuel b(x)=v2(x+1)-1>=0 and ternary mark c(x)=v3(x+1). For an a=1 step, 2(y+1)=3(x+1); hence b decreases by exactly 1 and c increases by exactly 1. This is the native binary-to-ternary rail. For a>=2, x≡1 mod4 and b(x)=0, while

    2^a(y+1)=3x+1+2^a,
    c(y)=0 if a even; c(y)>=1 if a odd.

The latter mod3 law is exact since 2^a invertible mod3; b(y) is an unrestricted reset, computed from the full sum. Define J_i=0 for a_i=1 and J_i=b(x_i)-(a_i-2) otherwise. Then

    r_n + b(x_n)-b(x_0) = sum_{i<=n} J_i.

Consequently every no-descent history requires cumulative reset supply >n/4-b(x_0), including after original q exhaustion. A uniform-in-time bound on this signed renewal supply for each fixed seed would force strict descent and by induction prove Collatz. The reverse pre-descent bound is also finite if Collatz holds. No such law follows from local fuel alone. c is kept, not counted as interchangeable fuel without proof.

Exact adversary: for k≡5 mod6, k>=5, choose x=4(2^(k+1)-1)/9-1 (integer because 2^6=1 mod9), then

    x --a=1--> (2^(k+2)-5)/3 --a=2--> 2^k-1
      --a=1 repeated k-1 times--> 2·3^(k-1)-1.

The first a=1 follows from v2(x+1)=2, a=2 follows from 3 x_1+1=4(2^k-1); all states after x remain >=x because 2^k-1>x (9/8 relative scale) and subsequent a=1 grow. On the a=2 turn Δr=0, yet binary fuel jumps from 0 to k-1 and c resets to zero. First hit reserve k occurs after k+1 turns. Thus arbitrarily large free local recharge can happen *inside* a strict-no-descent excursion. All carry is explicit. The source cost grows with k, so the family is not a counterexample to seed-relative boundedness; it destroys any seed-independent or local-zero-price coercivity.

## RC-06 — Reading the reserve through native Gamma and Talisman

Keep the actual DT Event, every prefix GT Mark, q_i for the SAME original seed, PP U_i,W_i, OM K_i,d_local_i, unwrapped E_i,L_i,L1_i, full signed budget lanes B,F,d plus b,c renewal rows. The implementation calls OM.prefix_history and OM.gamma (authentic GT, RT, GC) and checks native exact inverse Gamma on the added lanes. At s=1,rho=1 cumulative filter recovers r_i, B_i,F_i,d_i. At positive s,rho, Gamma transports the no-descent linear lower envelope by nonnegative convolution, e.g. with initial zero tape r_i>i/4 for i>0,

    (G_s r)_n >= (G_s i)_n/4,  E_i=34r_i-13i.

Under a true history even floor 13 uses the stronger exact shifted inequality. But G_s is invertible; it cannot establish an upper bound on unseen future inputs. SV's positive smoothing trap is inherited, not erased: a prefix reserve is evaluated raw after inverse, not from a terminal smoothed scalar. RT.ports authentic 81*143 source contact plus per-lane adequate binary depths decodes original C, x, q, E and the additional signed budget/deck lanes. Preserve all signed values, validate exact literal replay. We declare the aperture from known bound, not a source oracle. SV first-born conductor already supplies arbitrary finite chronological counts, so no encoding starvation is inferred.

FR.coordinates(n,V,9) gives D=F_10 n-F_9 V=55n-34V=E and an adjacent unimodular rank; both are retained. The old 11/13 mixed quadratic alias and equal-rank different-C order mutation are negative controls. Finite rotation/phase data are not a resource law.

## RC-07 — Old C-0366 and the excess-reserve trichotomy

Read-only old collatz research at 9fc94e742ca86c463beb71b9119d8687cf809bd1, C0366_SELF_CONTAINED_SPARSITY.md, and related collatz-proof state at 9e132eb17fca0e2b714d2a9ffb2e682001184d7c. The latter records independent audit but formalization not complete; no old ledger promotion is made here. We checked the old sparsity derivation as follows: finite shortcut parity bijection gives translation by 2^N as output translation 3^s for a fixed odd count s. For N=floor(log2 X), the sources <=X that fail to drop by a factor X^-1/25 have size O(X^39/40) by the exact affine carry bound c<=3^N-2^N, splitting at X^13/20 and the binomial tail for s>3N/5 (strict integer gaps 3^15<2^24, 3^100<2^161). Partition any equal-time-separated set by residue block and s; pigeonhole on small translated images gives O(X^39/40 log X) occupancy. An injective orbit is equal-time-separated. Dyadic summation gives Σ 1/x_i<∞. This is a conditional structural theorem, not existence/exclusion of escape. The old repository's test suite was not run.

Set alpha=log2(4/3), excess z_n=r_n-alpha*n=n log2 3-V_n. Exact product/carry telescope:

    A_n=1+C_n/(3^n x)=1+(1/(3x))Σ_{j<n}2^(-z_j),
    z_n=log2(x_n/x)-log2 A_n.

On a hypothetical injective orbit, old sparsity gives A_n -> A_infty finite positive and Σ 2^-z_j<∞, hence z_n->+∞. The correction z_n-log2(x_n/x) converges to -log2 A_infty. This sharpens the merely polynomial occupation correction of SV on the escape channel, using the pinned old theorem. On a positive nonroot cycle of length l, product over one period is A_l>1 and 2^V=3^l A_l, so z_n has strictly negative linear drift on its periodic tail, while r_n grows positively (all x>=3). Root tail gives bounded r_n, z_n->-∞. Thus two axes (boundedness of r_n; signed excess slope or divergence) discriminate root, nonroot periodic, and injective escape. Neither survivor arm is excluded. A finite prefix cannot be assigned its infinite category solely by this test.

### Origin-refined uniform carry bound (new derivation on the old parity method)

For the origin interval [1,X] with X=2^N, the equal-time separation hypothesis makes the old translation/odd-count partition unnecessary: U^N is injective on the selected set S itself, where U is the one-halving shortcut map. Write U^N(x)=(3^s x+c)/X, 0<=c<=3^N-X; parity words biject with residues mod X. For x>=X^(13/20) and s<=3N/5,

    U^N(x)/x <= X^(-1+ (3/5)log2 3) + X^(log2(3/2)-13/20).

For N>=256 the right side is strictly below X^(-1/25), since 3^17<2^27 and the two exponent margins against 1/25 exceed 1/256 (exact rational comparisons in uniform_carry_constants). Each term is < half the target. Heavy parity words (s>3N/5) number at most X^(39/40), without floating Hoeffding: use t=3/2 and ((1+t)/2)^40/t^24<1/2. Hence exceptional sources number <= X^(13/20)+X^(39/40). All nonexceptional sources in S map to distinct positive integers below X^(24/25) by equal-time separation. Therefore

    # (S intersect [1,X]) <= 3 X^(39/40), X=2^N, N>=256.

For N<256 the trivial X bound is <=128 X^(39/40) (2^256<128^40). Thus for ALL dyadic X>=1 the bound 128 X^(39/40) holds, with an explicit universal constant. This improves the origin occupancy bound of the pinned C-0366 argument by dropping the log X factor; not a claim about arbitrary translated intervals. The same proof applies to a finite equal-time-separated set or to members of a genuine positive cycle (permutation), but not to arbitrary finite prefixes which may merge at a later equal time.

If every x in S is >=m>=3, let L=floor(log2 m). Summing dyadic shells [2^j,2^(j+1)) for j>=L, and using (64/63)^40<2,

    Σ_{x in S} 1/x <= 256 Σ_{j>=L} 2^(-j/40)
                    <= 32768 m^(-1/40).

If L>=255, all upper window exponents >=256 and use 3 instead of 128, giving the sharpened 768 m^(-1/40). Both constants deliberately loose, exact inequalities, uniform in S. An injective infinite accelerated orbit is a subset of an injective shortcut orbit (any repeat would force eventual periodicity). Its odd states are equal-time-separated. For a hypothetical such orbit avoiding all states <m, with starting x,

    0 <= log A_n <= (1/3) Σ_{j<n}1/x_j <= (32768/3)m^(-1/40),
    0 <= C_n/(3^n x)=A_n-1 <= exp((32768/3)m^(-1/40))-1,

for **every** n. If x is the minimum of the orbit use m=x. The exact signed reserve price therefore has uniformly source-relative error tending to zero as the minimum source grows:

    0 <= log2(x_n/x)-(r_n-alpha*n) <= (32768/(3 ln 2))m^(-1/40).

No independence assumption on the fixed orbit was used. For a genuine primitive cycle, apply the same sum to its DISTINCT odd states for one revolution, obtaining 0<V_l ln 2-l ln 3<= (32768/3)m^(-1/40). This quantifies (but cannot exclude) a cycle's near-resonant rank gap. For repeated revolutions correction grows, so the uniform-in-time conclusion applies only to injective orbits. A lower bound excluding the rank gap or a fixed-source residue anti-concentration theorem is still needed. Finite parity calibration of the exact constant proof is in the receipt; no hypothetical orbit fabricated.

## RC-08 — Old research routing and verdict

Old RSS handoff and full synthesis: precise signed descent inequality is C<Q x at a coefficient crossing (and C<Q is a simple sufficient fragment); the claim of universal crossing descent is flagged CSTC. Our interval method doesn't assume it: it carries the finite q constraint. Old FIXED_SOURCE_TAPE_AND_TERMINATION_DUAL explicitly distinguishes moving 2-adic approximants, cycles and ordinary unbounded orbits, and already disproves zero-lift compactness. RC-03 gives a source-ordered reserve analogue of those fixed leader tapes; its eventual constant minimum would be an actual least no-descent witness, not an abstract compactness ghost. Old crossing-depth exactness horizon is a second reason not to infer pointwise termination from our density DP. The sister collatz-proof campaign's no-PD and cycle gaps remain open; no changes made to either older repository.

**Disclosed:** exact signed reserve first-passage theorem, finite complete source interval transfer and minimum algorithm, frontier comparison/equivalence, finite-vs-infinite fibre density law and exponential upper bound, local binary/ternary reset law with explicit hostile family, old audited sparsity translated into excess-reserve coordinates and a self-contained uniform origin occupancy/carry refinement. **Observed:** receipt for k<=39 (independent literal finite check), exact density DP plus full enumeration small levels. **Refuted:** bounded original binary quotient or bounded seed-independent local recharge implies reserve bound; unit reserve <=4 log2(x+1) on all no-descent prefixes. **Open:** M(k)->∞, or a source-derived uniform bound on pre-descent reset supply; the old source realizability barrier persists. A density proof cannot promote this. The decisive next probe is a lower bound on the smallest positive *actual* residue in first-hit intervals as k grows, with separate treatment of finite carry-rescue intervals and infinite deficient fibres. Better minima at finite k are useful calibration, not proof of their divergence. No claim of novelty against the full literature, universal Collatz, physically necessary anomaly support, RH or pi normality.

Reproduce from root: python -m unittest discover -s tests -p test_principia_reservae_causalis.py; python research/2026-12-27/principia_reservae_causalis/probe.py. See CLAIMS.md, SOURCE_BLOBS.txt, VALIDATION.md.
