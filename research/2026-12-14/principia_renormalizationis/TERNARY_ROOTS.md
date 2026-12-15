# PRINCIPIA RADICUM — canonical ternary roots and finite inverse minima (RN-17–21)

2026-12-14 local date. Additive continuation of RN-01–16 on draft PR #930, predecessor e47274f33e313d14ad4f152ff6dc151810d17fda, Main XXX base 4830c1eecf1cbe99955fafebd6b47a60b9930053. Author cue: multiples of three are the causal source boundary, so construct finite Collatz-respecting representations of all such integers; 4k+1 supplies a common-future representative from every starting point.

Read AGENTS.md, canonical COLLAtZ frontier (docs/COLLATZ_FRONTIER.md, including the existing ternary-valuation join obstruction), [FOLIORUM FO-01–05](../../2026-12-12/principia_foliorum/README.md), [DIAGONALIS DG-91–96](../../2026-12-12/principia_diagonalis/TERNARY_LEAF_GRAMMAR.md) and [DG-97–104](../../2026-12-12/principia_diagonalis/WAVEFRONT_FELLOWSHIP.md), plus [RN-01–08](README.md), [RN-09–10](RECIPROCAL_CLOCKS.md) and [RN-11–16](PHASE_TRANSITION.md). FO/DG already prove the canonical leaf, root conjugacy, complete basin grammar, arbitrary mixed-residue terminating representatives, bounded-depth counting obstruction, and explicit sufficient lane. General progression sufficiency is classical (Monks 2006, cited in FO). RN-17 recovers these as the interface; RN-18–21 investigate exact fixed-depth inverse optimization, its finite residue envelope, and a constructive obstruction to uniformly bounded asynchronous search. No priority claim or independent human audit. No imported/archive/core changes.

## RN-17 — source boundary and root-observer interface [PROVED LOCAL; inherited]

Write O for positive odd integers, U for members of O not divisible by 3, M for members divisible by 3, and C(n)=(3n+1)/2^a(n), a(n)=v2(3n+1). C maps O into U. No member of M can have an odd predecessor. Its ordinary ancestors are only the larger even doublings (and itself).

G(n)=4n+1 obeys C(G(n))=C(n), a(G(n))=a(n)+2, and G(n)=n+1 mod3. Thus some one of n,G(n),G²(n) lies in M and has the same future after one odd step. Universal termination on M is equivalent to Collatz.

For y in U, let ell(y) be the unique exponent in 1..6 with 2^ell y=1 mod9 (2 generates the units mod9). Put L(y)=(2^ell y-1)/3. This is the smallest member of M having C-image y, and every member of its root fiber is G^(3t)(L(y)), t>=0. The repeated root digit is n->64n+21, equivalently q=n/3 ->64q+7. The canonical set M0={n in M:a(n)<=6} is bijective to U by C and L. Q=L C C on M0 is conjugate to C on U, with fixed terminal representative L(1)=21. These are FO-02 and DG-92/93, not new theorems. Q is not an actual forward root-to-root odd edge.

The still smaller sufficient lane is M1={n=12j+3:j>=0}. FO-02 constructs, for arbitrary odd n, z=(2G^t(n)-1)/3 in M1 by choosing t in 0..8 with G^t(n)=5 mod9. Then C²(z)=C(n). Thus universal certification of this single lane suffices. The exact basin grammar and its termination problem are DG-93; this packet does not mistake the sound grammar for surjectivity onto all roots.

## RN-18 — finite exact minimum at prescribed inverse causal depth [PROVED LOCAL]

Fix y in U, depth d>=1. Define

    M_d(y)=min{x in M : C^d(x)=y},
    L_d(y)=min{x in M1 : C^d(x)=y},

with infinity if a fiber is empty. Unlike a forward path search or a bounded seed census, these minima admit an unconditional finite inverse compiler for arbitrary y,d. They do not assert that y terminates.

For chronological gap word a_1,...,a_d (each >=1), K_i=sum_(j<=i)a_j, K_0=0, put

    A=2^K_d,
    D=sum_(i=0..d-1) 3^(d-1-i) 2^K_i,
    x=(A y-D)/3^d.

The legal root guard is exactly A y=D mod3^(d+1). To prove sufficiency, first reduce the numerator mod3: the last inverse (2^a_d y-1)/3 is an integral positive odd number (an odd positive numerator divisible by 3). Repeatedly remove the last branch. Each earlier inverse is integral, positive and odd; the final source is divisible by 3 because of the extra modulus. Conversely compose actual branches. A lane source is exactly a legal root with a_1=1.

**Finite exponent cap.** In a height-minimal root word at fixed depth d, necessarily

    1 <= a_i <= 2*3^i   (i=1,...,d).

Proof: at chronological position i, reduce a_i, if above that cap, by p_i=ord_(3^(i+1))(2)=2*3^i. The order formula follows by cubing 1+3^k u for a ternary unit u, starting with 2²-1=3. If y_i is the unchanged actual endpoint of step i, replacing a_i by a_i-p_i changes its predecessor y_(i-1) by

    Delta=(2^a_i-2^(a_i-p_i))*y_i/3 >0,

a positive multiple of 3^i. Thus the earlier i-1 inverse steps still give integral odd values, and the final source change is 2^(K_(i-1))*Delta/3^(i-1), a positive multiple of 3. All newly computed inverse values are positive by the inverse-integrality argument. The later word is unchanged, the source is strictly smaller, and the exact depth and endpoint are unchanged. Equivalently use the root congruence for the entire altered word. For the lane, a_1=1 is never changed, so the same proof applies. Iterate until every exponent lies in its cap. No minimizer can violate the cap.

This is not a cap on gaps of arbitrary actual trajectories. It is a cap on the search for a MINIMUM among all legal root sources of the same endpoint at a specified number of accelerated returns. It may replace a source with another root, not reconstruct the original source's chronology.

Recursive implementation: at depth 1 return L(y), or return (2y-1)/3 for the lane iff y=5 mod9. At depth d>=2 try a_d=1..2*3^d, retain integral odd unit predecessor z=(2^a_d y-1)/3 (it must be a unit since it is not the initial root), recursively compile depth d-1 at z, and take the least finite result. Store the chosen exponent and witness. Every retained result is legal. No excluded word can be minimal by the cap proof.

For each y there are exactly 2*3^(i-1) possible live predecessor gaps at position i>=2 in the cap: one parity is legal modulo 3, and one third of those gaps gives a nonunit predecessor modulo 9 and is excluded. The final root has one possible gap in 1..6. Thus the capped full-root search has exactly

    2^(d-1) * 3^(d(d-1)/2)

legal complete words per y (counted as words, not distinct numerical sources; in fact different words at fixed depth and endpoint give distinct sources by deterministic chronology). This is finite but very expensive. It is not an efficient solution to Collatz. At d=1 the lane fiber may be empty; at d>=2 it is nonempty: choose any live chain of d-2 steps, then choose a_2 in 1..18 with 2^a_2 y_2=16 mod27. This is possible uniquely, and y_1=5 mod9, so a_1=1 gives the desired lane root. This is also a direct fixed-depth variant of FO-02, without any termination assumption.

## RN-19 — finite phase envelope of the inverse minimum [PROVED LOCAL]

For fixed depth d, root legality of every capped word depends only on y mod3^(d+1). For each unit residue c modulo that modulus, retain the finite set W_c of capped words satisfying the root congruence. For positive odd y in that class,

    M_d(y)= min_(w in W_c) (A_w*y-D_w)/3^d.

Use only a_1=1 for L_d. This is an exact lower envelope of finitely many affine functions with rational coefficients, defined on a discrete positive odd residue ray. It is a constructive FUCC instrument: precompile all candidates by the ternary phase, then evaluate the minimum for an authenticated real endpoint. No probabilistic mixing or amplitude-only identity is needed. Empty envelope means no legal source at that depth and lane, not failure to terminate.

For two words with equal total winding K, the larger D gives the smaller source for every y in the common legal class. For unequal winding, the smaller slope eventually dominates: since a_i>=1,

    D/A <= sum_(j=1..d) 3^(j-1)/2^j = (3/2)^d-1 = H_d.

For y>2H_d and A_v>=2A_w, one has

    (A_v*y-D_v)/3^d >= A_v*(y-H_d)/3^d
                         > A_w*y/3^d
                         >= (A_w*y-D_w)/3^d.

Hence above this explicit threshold the minimizer is the minimum-winding legal capped word, with maximum D as the tie-breaker. Below the threshold evaluate the finite envelope exactly. This is an endpoint-minimal inverse selection theorem, not a bound on the winding of a selected forward orbit. It supplies a finite residue-indexed compiler of exact smaller-root certificates when the output minimum is below a given source. Retain the actual word and use a literal path replay, not simply its slope.

## RN-20 — asynchronous root certificate filter [PROVED LOCAL; coverage OPEN]

For n in M (or M1), define the accelerated-clock lower-root aperture

    J_h^M(n)=min {x in M : exists j,k in 0..h, C^j(x)=C^k(n)}.

For n in M1 use J_h^M1 analogously. This is the accelerated-clock analog of RN-09, whose J used the whole-block clock; do not identify the two. At k=0, C^j(x)=n is impossible for j>=1 since n is a root. At k>=1 the endpoint is a unit, so j=0 is impossible for a root x. Thus exactly

    J_h^M(n)=min(n, M_j(C^k(n)) : 1<=j,k<=h),

and likewise with L_j for the lane. The fixed-depth inverse compiler is enough to compute the full bounded asymmetric aperture without enumerating every smaller seed. It can supply a finite strict smaller-root witness, at different causal clocks. A strict inequality proves the same convergence verdict as that smaller root, not necessarily a chronological descent of n. It gives an inductive certificate provided the smaller root is already certified.

In contrast to RN-09's all-odd seed aperture, a direct descent to a smaller unit is not automatically a root-to-root certificate. This distinction is necessary to avoid using a unit state as an unproved smaller same-lane premise. At n=27, depth 1..3 equal-clock root minima are all 27, with endpoints 41,31,47. The lane minima are likewise 27. Merely switching to canonical roots does not resolve the first phase transition.

Universal root induction with this aperture requires a base set: every root terminating to 1 eventually shares endpoint 1 with the terminating root 3 (in M and M1, C²(3)=1). Thus the assertion that every root n>3 has J_h(n)<n for some finite h is equivalent to Collatz, with base 3 certified. It is a legitimate global target, but no theorem of finite h for every root is established.

## RN-21 — exact hostile family defeating every fixed accelerated horizon [PROVED LOCAL]

This obstruction strengthens the bounded-depth counting observation by constructing explicit TERMINATING roots with no smaller common-future source in a prescribed accelerated aperture, even allowing unequal clocks and smaller nonroot odd sources. It uses the previously audited valuation obstruction in docs/COLLATZ_FRONTIER.md and the FO-01 ternary odometer, combined with a terminal repunit construction.

For every integer h>=1, set A=2^h, B=3^h. Choose y=G^t(1)=(4^(t+1)-1)/3, t>=1, satisfying

    A*y=B-A mod B².

FO-01 implies t has one residue class modulo B²: G^t(1) permutes ternary residues at every depth, since v3(G^t(1)-G^u(1))=v3(t-u). Increase t by multiples of B² until the following source is positive:

    n=(A*y-B+A)/B.

There are infinitely many such t. By construction 3^h divides n. Also y=1 mod4, so n+1=A*(y+1)/B has exact binary valuation h+1. In particular n=3 mod4 and n belongs to the sufficient lane M1. For its first h accelerated returns the gaps are all 1:

    C^k(n)+1=(3/2)^k*(n+1), 0<=k<=h.

At k=h the endpoint is exactly y>1, and C(y)=1. Thus the actual first-hit depth is exactly h+1. This is an explicit terminating root family, not merely a conditional family of long legal prefixes.

Now suppose x<n is positive odd and C^j(x)=C^k(n) with 0<=j,k<=h. If k=0 then n divisible by 3 has no odd predecessor; j=0 also cannot equal a distinct source. If j<=k with k>=1, every C step satisfies C(z)+1<=(3/2)(z+1), so C^j(x)+1 < (3/2)^k*(n+1)=C^k(n)+1. It remains to exclude j>k>=1.

For clarity recover the relevant part of the Main XXIX join obstruction directly. Let u=C^(j-k)(x), and consider its actual last k gaps b_1,...,b_k, total K. If all are 1 then injectivity of the common affine map forces u=n, impossible since u is a unit. Otherwise K>k, and the affine intercept for u is strictly below the all-gap-one intercept ((3/2)^k-1). Equating endpoints gives

    u=rho*n+d0, rho=2^(K-k), 0<d0<rho.

Indeed the lower bound uses the strict intercept inequality; the upper bound follows by iterating f_a(z)+1>=(3/2^a)*(z+1) for each marked branch, giving u+1<=rho*(n+1). The difference d0 is integral. Walk backward through the first j-k gaps of x's actual path, updating (rho,d) -> (2^a*rho/3,(2^a*d-1)/3). Since j-k<=h and 3^h divides n, rho*n remains integral at each inverse update. Thus d remains an integer by subtraction from the actual odd state. Positivity of d is preserved, and rho-d remains strictly positive. At x, d>=1 and rho>d imply rho>1 and x>n, contradiction.

Therefore no smaller positive odd source can share any endpoint with n when both accelerated clocks are at most h. The all-odd accelerated J_h(n) is n exactly. This also implies J_h^M1(n)=n. At depth h+1 the all-odd aperture drops to 1 (use x=1). The root-only and lane apertures drop to 3 because C²(3)=1; h+1>=2 and 3 is their smallest member (for n=3 there is no strict drop in the root aperture). Take t large enough to have n>3 for strict root drop.

This provides, for EVERY fixed horizon, infinitely many terminating members of the actual sufficient lane defeating *all* smaller-source common-future witnesses in that horizon. Thus no proof of Collatz based solely on a uniformly bounded accelerated-clock asynchronous minimizer, even allowing finitely many base cases, can cover every target. It does not obstruct a genuinely source-dependent horizon, a block-clock criterion (one block may contain many accelerated steps), or a proof with other instruments. In particular the constructed n has a single whole block to 1: the first h gaps equal 1 and the next gap is that of the repunit y, greater than 1. This is a direct clock-sensitive control; the obstruction is about accelerated depth, not absolute causal complexity.

Example modular clock representatives t mod 3^(2h), h=1..7: 1,76,418,5548,13243,152725,3019153. Materialized first five witnesses have binary lengths 2,152,835,11095,26484 respectively. The h=1 representative gives n=3; adding a period gives other roots. These are constructed witnesses, not minimal seeds of the obstruction.

## Ledger and next discriminator

| Claim | Verdict and boundary |
|---|---|
| RN-17 source root quotient, lane, conjugacy | PROVED LOCAL, inherited FO/DG; not forward root dynamics |
| RN-18 finite minimum and exponent cap | PROVED LOCAL; exact depth, no selected-path gap cap |
| RN-19 phase lower envelope and winding dominance | PROVED LOCAL; root congruence and endpoint anchoring essential |
| RN-20 finite asynchronous root compiler | PROVED LOCAL; universal source-dependent strict descent OPEN |
| RN-21 exact terminating hostile family | PROVED LOCAL; uniform accelerated horizon REFUTED; block-clock inference explicitly excluded |

Next lamp: transport RN-18 through the variable-time maximal block compiler RN-03. The cap proof currently preserves accelerated depth and legal gaps, not necessarily a chosen whole-block decomposition. To obtain an actual improvement, prove a comparable finite optimization for prescribed whole-block depth with legal terminal runs and compare against RN-14/15's arbitrarily large amplification families. Then look for a source-conditioned ordinal or arithmetic height bound on a strict smaller lane representative, or another genuine certificate rule. Pass: explicit replayable finite witness or proved total well-founded construction. Fail: exact family defeating the proposed bounded instrument. Ambiguous: a finite residue envelope or statistical rate without same-integer coverage. Preserve the already-audited Main XXX selected-source firewall. Universal Collatz remains OPEN.

## Executed validation

- root_compiler_probe.mjs: executed BigInt function in JS isolate and byte-matched serialized remote source (blob 674a9701605cc86e3b1d820807c2357617e61433). 2731 unit endpoints checked for root section/conjugacy, 8193 root rail applications, 5630 root/lane fixed-depth minimum comparisons at depths 1,2,3 against an exhaustive positive root bank through 65535; finite cutoff comparisons only. Includes exact RN-21 modular classes h=1..7 and materialized terminal witnesses h=1..5. Raw root_compiler_receipt.json. The standalone Node wrapper is provided but not separately run in a local full checkout. Some unused output keys are zero/empty and do not count as tests.
- root_oracle.py: independent implementation using literal accelerated forward enumeration to height 131071 and a conservative height bound for brute inverse search, without the new exponent cap. Executed locally on disjoint terminal slab 4097..8191, 8196 root/lane comparisons over depths 1..3; four materialized horizon controls using a separate modular search. Exact executed Git blob 6f0beefdec8b57168b55307e152c7ee0974833af verified remote. Raw root_oracle_receipt.json. This is different code/endpoint slab, not an independent human proof review and not a direct execution of the new cap on the holdout slab.
- Full repository checkout, provenance, root unittest suite, foundations/ordinal checks, Lean and hosted CI not established by this session. No merge, release, historical or sibling changes. Draft review only.
