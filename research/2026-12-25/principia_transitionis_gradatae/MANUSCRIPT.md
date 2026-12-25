# PRINCIPIA TRANSITIONIS GRADATAE
## Recursive totient addresses, finite Euler expansion, centered carry and certified Collatz macro switching

Research-only child of GRADATIONIS ARITHMETICAE #1066. Arithmetic source and history only. No Collatz termination, cycle exclusion, normality, RH or physical interpretation is established.

### 0. Hole contract and source conventions
The proposal is to recursively expand p-1=2^ν_p u_p along its smaller odd primaries, construct the resulting finite addresses, and test whether addressing alone supplies a global terminating Collatz path. Preserve prime labels, multiplicities, parent/child incidence, the dyadic count, odd factors, reciprocal sign, legal branch and actual-vs-equivalent endpoint. GAx-01 distinguished capacity ν_p from occupation parity. GAx-07–09 gives positive-odd accelerated T(n)=(3n+1)/2^a (a=v₂(3n+1)), T(1)=1; χ₄(n)=-1 iff a=1 and growth, +1 iff a>=2 and descent (n>1), with Jacobi reciprocal exchange against 3 when gcd(n,3)=1. Retain GAx-06 diagonal overlap when 3 divides n; after one actual step 3∤T(n). The raw Gamma source AP/AR/CC/RC/GAx and full holonomy are not replaced by a Collatz path. We use the same prime label/occupation and exact arithmetic, not an assertion the two chronologies are identical.

**Target and status:** derive an injective constructive recursive address, Euler-style expansion, exact switch block compiler with legal inverse, and a quantitative descent condition for actual switches. Strong proposed inference "finite address implies finite Collatz trajectory" is unproved and does not follow from the source. A more useful weaker theorem provides certified first-descent blocks without simulating each constituent step, plus an exact telescoping ledger and explicit hostile switching family. Tests target same-φ collisions, loss of root labels, omitted overlap, malformed inverse, growth-only and sign-balanced blocks, deep-merge semantics, and unbounded centered-height jumps despite near-zero logarithmic change. Proof languages: triangular integer linear algebra, Euler product and geometric log expansion, exact affine return maps and divisibility. Novelty tax: the recursion and totient height are elementary/classical (no priority claim); the new coupling is the labeled vector and its exact centered-switch carry and macro certificate in this source. No uniform small-height or asymptotic switch bound is assumed. Current frontier's parity-word and finite odd-prime aperture countermodels remain valid. All finite probes use actual positive odd integers. No external data or digits as proof inputs.

### TG-01 — Recursive prime addresses and the terminating emission graph
**Disclosed.** For each odd prime p, ν_p=v₂(p-1)>=1, u_p=(p-1)/2^ν_p. The canonical address of p is (ν_p, sorted distinct odd-child addresses A(q) with multiplicities v_q(u_p)). Every q divides p-1 hence q<p, so recursion terminates. Empty child list is allowed. Decode from leaves by p=1+2^ν_p prod q^b; verify ν_p>=1, positive unique child multiplicities, strict smaller child values and primality of decoded p (e.g. finite trial division; no complexity gain assumed). Thus a fully labeled or recursively structured address is injective by unique factorization and decoding. For n>0, attach a₂=v₂(n), and canonical odd-prime address list with multiplicities a_p=v_p(n). This includes n=1 by empty list and zero dyadic depth. This is related to prime-factor/Pratt recursion, but factorization of p-1 alone is not a primality certificate without checking p. It does not encode all future valuations as an already finite trajectory.

For a finite odd-primary bank closed under smaller p-1 factors set a=(a_p), and
\[
B_{q,p}=v_q(p-1)\quad(q,p\ \text{odd primes}),\qquad \nu=(\nu_p).
\]
B is strictly triangular in increasing prime order; on a finite closure B^m=0. A single rewrite consumes one token p and emits ν_p dyadic tokens and odd children B e_p. On the full positive integer (value of outstanding tokens times emitted twos) the rewrite replaces a factor p by p-1, strictly lowers value and thus terminates. Every complete legal firing schedule has the same counts f, since a+(B-I)f=0. Therefore
\[
\boxed{f=(I-B)^{-1}a=\sum_{j\ge0} B^j a,\quad H(n)=a_2+\nu^T f.}
\]
The sum is **finite** on each input closure. The dyadic terminal state is 2^H. Generation j has odd population B^j a; chronological order of different legal rewrites may differ. Keep tree paths or a schedule word when this difference matters; aggregate f does not recover schedule. The full address pair (H,f) with known prime labels is lossless:
\[
a=(I-B)f,\quad a_2=H-\nu^T f .
\]
Conversely any finite nonnegative integer labeled f and integer H satisfying (I-B)f>=0, H>=ν^T f on its closure are the address of exactly one positive n. Negative or omitted components are rejected. Changes of finite bank by adding unused parents commute with inclusion (local finiteness). This is an exact triangular inverse, not an oracle for future prime support.

Euler φ(n) itself fires one token of each occupied odd prime simultaneously and consumes one 2 if present. Its odd output exponent vector is a'=a+(B-I)1_(a>0), and total address
\[
f(\phi(n))=f(n)-1_{a>0},\qquad H(\phi(n))=H(n)-1_{2\mid n}.
\]
The odd-part iteration alone drains f componentwise; it preserves emitted dyadic count in the full address if those twos are stored. The terminal height is the standard additive totient-depth count: for even n the number of ordinary φ iterations to 1 is H(n); for odd n>1 it is H(n)+1, since φ(n) is even and the first step leaves H unchanged. For 1 it is 0. Proof: φ(n)<n for n>1; φ(n) is even above 2 by the prime factor formula. H decreases by one per even step. No conclusion about T from this independent terminating dynamical system.

The scalar collapse is lossy: n=7 and n=9 both φ=6 (same subsequent totient chain 6→2→1) and H=2, but χ₄(7)=-1 and χ₄(9)=+1, hence T(7)=11 and T(9)=7. The full recursive addresses differ. This refutes any branch selector using only the completely telescoped dyadic/odd totals or unlabeled totient iterate chain. In the complete address for odd n, occupation sign is
\[
\chi_4(n)=(-1)^{d^T(I-B)f(n)},\qquad d_p=(1-\chi_4(p))/2 .
\]
GAx reciprocal overlap is likewise computed from a, not f treated as independently occupied raw primes. Descendant overlap can be nonzero even when original supports are disjoint.

### TG-02 — Exact Euler defect and analytic address generating functions
**Disclosed.** H and f are completely additive by the triangular formula. A p firing lowers log-value by log(p/(p-1)). Telescoping the **actual finite expansion**, with no discarded odd tail,
\[
\boxed{\log n=H(n)\log2+D(n),\qquad D(n)=\sum_{p>2} f_p(n)\log\frac{p}{p-1}.}
\]
Consequently
\[
D(n)=\sum_{p>2} f_p(n)\sum_{m\ge1}\frac1{mp^m}.
\]
This is the exact Euler-style infinite series of the recursive address, all prime ancestry in f. All terms nonnegative. Truncation at m=M>=1 obeys
\[
0\le D(n)-D_M(n)\le
\sum_p\frac{f_p(n)p^{-M-1}}{(M+1)(1-1/p)}
\le \frac{H(n)}{2(M+1)3^M}.
\]
The second inequality follows from p>=3 and Σ f_p<=H since ν_p>=1. Rational bounds are available, no floating certification. D(3)=log(3/2), D(2)=0. For all n>=1,
\[
2^{H(n)}\le n\le 3^{H(n)}.
\]
Lower from rewrites. Upper: induct on prime size, use full multiplicative additivity. For odd p, p-1 is even; by smaller prime bounds p-1<=2·3^(H(p-1)-1) since at least one factor 2 contributes 2 instead of 3. Thus p<=2·3^(H(p)-1)+1<=3^H(p) for H(p)>=1. Multiply over factors. Finite sets at bounded H result, but H is not a Collatz monotone.

For complex variables |z|<=1, |w_q|<=1 (any bounded array, each finite address uses only finitely many), Re s>1, unique factorization and absolute convergence give
\[
\mathscr Z(s;z,w)=\sum_{n\ge1}\frac{z^{H(n)}\prod_q w_q^{f_q(n)}}{n^s}
=\prod_p\left(1-z^{H(p)}\prod_q w_q^{f_q(p)}p^{-s}\right)^{-1}.
\]
For p=2, f=0. Absolute convergence dominated by ζ(Re s). At w=1, z=1 derivative in z (interior and one-sided dominated at 1; H(n)<=log₂ n) yields
\[
\sum_{n\ge1} H(n)n^{-s}=\zeta(s)\sum_p\frac{H(p)}{p^s-1}.
\]
Similarly for any fixed firing coordinate f_q. Ordinary formal series Σ_n z^H(n) has finite coefficients since n<=3^H(n); converges absolutely for |z|<1/3, with Euler product ∏(1-z^H(p))^-1 (same argument). These are exact *address population* identities, not a selected Collatz path measure. The usual φ series is Σ φ(n)n^-s=ζ(s-1)/ζ(s) on Re s>2, from φ(p^a)=p^a-p^(a-1) and geometric local sums. The new recursive refinement is f/H/D, not a discovery of that classical series. No continuation outside stated convergence region or zero-free assertion needed.

### TG-03 — Exact centered address transport and its switching ledger
**Disclosed.** For n>1 odd set σ=χ₄(n), center c(n)=n-σ>0, vector address \mathcal A(n)=(H(n),f(n)). Extend it additively to positive rational ratios by subtraction on a common prime bank; an actual positive integer address remains subject to TG-01 validity. Let center \mathcal H(n)=\mathcal A(c(n)) and scalar H_c(n)=H(c(n)). Keep 1 as a separate stopping mark, never use center 0 or log0. Given T(n)=y>1 and a=v₂(3n+1), inherited center is y-σ>0. Exactly
\[
2^a(y-\sigma)=3(n-\sigma)+\delta,\quad \delta=1+3\sigma-2^a\sigma .
\]
For σ=-1 (a1) or σ=+1 and a2, δ=0. Thus on either unshifted centered rail the **complete** address moves by
\[
\Delta \mathcal A=(1-a,e_3),\qquad \Delta D=\log(3/2),
\]
because f(3)=e_3, H(3)=H(2)=1. The growth rail keeps H constant, the ordinary contracting rail decreases H by one, and both emit the same Euler defect log(3/2) per step. Not a continuous approximation.

For deep a>=3, σ=+1, define exact additive-address carry
\[
K=\mathcal A(3(n-\sigma)+\delta)-\mathcal A(3(n-\sigma)).
\]
At any sector switch σ'=χ₄(y), define
\[
S=\mathcal A(y-\sigma')-\mathcal A(y-\sigma),
\qquad
\boxed{\mathcal H(y)-\mathcal H(n)=(1-a,e_3)+K+S.}
\]
K=0 on both pure rails, S=0 when sector unchanged. All positive arguments valid for y>1. This gives exact cumulative height H_c(n_r)=H_c(n_0)+r-Σ a_i+Σ(K_H+S_H) on every root-free legal prefix, and full firing-vector version f_c(n_r)=f_c(n_0)+r e_3+Σ(K_f+S_f). The prime labels of K,S are retained; subtracting height scalars alone loses the occupation update. At root stop and retain the actual final word.

At a sector switch the two centers y±1 have gcd=2, so their odd prime supports are disjoint. Thus every original occupied odd prime of inherited center leaves the new center and new odd primes enter; no claim of disjoint **descendant** firing vectors. If a_\pm are odd exponents, Δf=(I-B)^-1(a_+-a_-) (sign according to orientation), invertible back to original supports. This is an exact support renewal, not independent sampling or a sign-only invariant. Log and Euler carry satisfy
\[
(S_H)\log2+\Delta D_{\mathrm{switch}}
=\log\frac{y-\sigma'}{y-\sigma},
\]
even when the log ratio is tiny but each summand large. The reciprocal prime exchange between two coprime odd cores can be read by GAx-05; it does not recover their size or totient descendant weights. Shared descendants and all low/2/3 carry remain marked.

### TG-04 — Unbounded switch debt despite asymptotically vanishing log-ratio
**Disclosed negative theorem.** Let r=2^t with t>=1, n=2^(r+1)-1. The exact r-step negative run of GAx-08 ends at y=2·3^r-1 (positive sector). Inherited centered height =H(y+1)=r+1=H(n+1); new height H(y-1)=1+H(3^r-1). For r=2^t, v₂(3^r-1)=t+2 by factoring successive squares starting at 3²-1=8 and each later 3^(2^i)+1≡2 mod8. Let b=t+2. Using TG-02 on the odd part,
\[
S_H=H(3^r-1)-r
\ge b(1-\log_3 2)+\log_3(1-3^{-r})\to\infty.
\]
For an entirely elementary rough bound, 3^r-1>3^(r-1) for r>=1 and log₃2<2/3 (8<9), giving S_H>b/3-1. But
\[
\frac{y-1}{y+1}=1-3^{-r}\to1.
\]
So the **native Euler defect jumps oppositely without bound**, since ΔD=log(1-3^-r)-S_H log2. This proves that the centered totient height is not monotone, no uniform bound on individual switch height cost exists, and replacing the two nearly equal centers by equality in a log/analytic quotient loses unbounded discrete address carry. The examples are actual finite runs and do not exhibit an infinite orbit, nor rule out a different Lyapunov functional or multi-switch cancellation. No prime-distribution hypothesis. The proof uses only the exact decomposition the user proposed.

### TG-05 — Whole switching blocks computed without following each odd step
**Disclosed.** On any positive odd n>1 define the following deterministic macro, using the exact centered valuations on actual integers. If σ=-1 write n+1=2^(r+1)u (r>=1, u odd), then after exactly r a1 steps y=2·3^r u-1≡1 mod4. If σ=+1 set r=0,y=n; do not invent u in this case. Now y-1=2^(d+1)v, v odd, d>=1. Write h=floor(d/2).
- d even (d=2h, h>=1): precisely h successive a2 steps, end at z=1+2·3^h v in negative sector. Set macro endpoint M(n)=z. Actual chronological identity T^(r+h)(n)=z.
- d odd (d=2h+1): precisely h ordinary a2 steps, end at w=1+4·3^h v, with next exponent a_deep=2+v₂(3c+1), where c=3^h v. Exact T(w)=T(c), so define M(n)=c as a **same-successor reduction**. Actual chronological identity T^(r+h+1)(n)=T(c), not c. c may be 1 (root), and c odd positive. Keep that extra step and its real endpoint. For r=0 this reduces a positive starting n to c<n. For n=1 stop.

No per-step reconstruction is needed to calculate this macro: compute r, 3^r, d, 3^h and in deep case one valuation of 3c+1. This is an exact run-length compiler, not complexity claim about factorization or total numbers of blocks. All preceding intermediate states in the block exceed1. The macro can be computed cheaply from full address by decoding the center and evaluating exponent/valuations; the next shifted odd factorization is new arithmetic work. There is no presumption of a precomputed finite valuation itinerary for the entire trajectory.

Explicit affine carry of the actual run: after a1 block affine triple (3^r,3^r-2^r,2^r), after a2 block (3^h,4^h-3^h,4^h), and if deep append (3,1,2^a_deep). Interpret (L,C,D) as (L n+C)/D; compose triples (L₂L₁,L₂ C₁+C₂D₁,D₂D₁). The final integer identity checks actual endpoint, total division exponent A and total count, with full carry rather than multiplying scalars only.

**Inverse and certificate.** Given marked mode, r,h,d and counterfactual/actual endpoint:
- in return mode recover y=1+4^h(z-1)/3^h,
- in capture mode recover y=1+4^(h+1)c/3^h.
Recover n=2^r(y+1)/3^r-1 (r=0 gives y). Demand exact integrality, positive odd n,y>1, re-check starting sector, valuations, h, actual final endpoint and affine identity using the forward formulas. Reject altered branch, root flag, timestamp or endpoint; never silently accept a rational/negative/nonlegal source. The macro plus marks reconstructs original state, even though endpoint alone (especially a merged core) can collide. It preserves run-length word, full captures, source/endpoint addresses, reciprocal sector and overlap; does not infer nonvisited c as a physical or chronological event. If desired replay every step to cross-check, not needed for certification.

### TG-06 — Exact reduction equivalence, not a Collatz proof
**Disclosed.** For every positive odd n, n reaches 1 under T iff finitely many iterations of M reach 1 (stop at 1). Each individual macro preserves basin membership by TG-05; the reverse implication follows. Forward implication must not assume iteration of a basin-preserving compression has no cycles. For a terminating n let τ(n) be its ordinary accelerated stopping time. In return mode actual τ decreases r+h≥1. In capture mode with c>1, equality of T^(r+h+1)(n) and T(c) gives τ(n)=r+h+τ(c) (no earlier root); if c=1 we finish. If r+h>0 τ decreases; if r+h=0 (positive depth-two), c=(n-1)/4<n and τ same. Thus (τ,n) strictly decreases lexicographically until root in the terminating basin. This is the missing logical check for the compression equivalence. On unknown n, τ may not exist; it is **not** a finite address computable without the very recurrence question. The theorem certifies finite run skipping, not finite total number of macros.

### TG-07 — Explicit signed switching inequalities and least-counterexample gate
**Disclosed.** For a negative start n=2^(r+1)u-1, r>=1, put M₀=3^r u, d=v₂(M₀-1) and v=(M₀-1)/2^d. Exact depth from this power-and-subtract expression is the remaining arithmetic coupling (computed modulo powers 2, not predicted from a scalar height). For d=2h, return endpoint z satisfies
\[
2^{d-1}(z-n)=(3^{r+h}-2^{r+d})u+2^d-3^h.
\]
For d=2h+1, capture core c satisfies
\[
2^d(c-n)=(3^{r+h}-2^{r+1+d})u+2^d-3^h.
\]
These follow from the explicit y, v and endpoints in TG-05, not a mean drift approximation. Either leading coefficient is strictly nonzero (powers 3 and 2 with positive exponents); constant positive and <2^d. If coefficient positive the macro endpoint exceeds n. If coefficient negative, endpoint <=n: numerator <2^d in both, so difference <2 in return mode or <1 in capture mode, and endpoint and n odd. It is strictly smaller iff u>(2^d-3^h)/(-coefficient), automatically for u>=2^d. Equality tested by exact numerator zero, not silently discarded; in return mode equality closes a legal cycle word, in capture mode equality closes a cycle at the common successor (n is not asserted to be visited by that cycle). For a hypothetical least odd nonterminating n (which must be negative since any positive n>1 has T(n)<n), any strictly contracting macro is impossible by basin equivalence. Thus only expanding-coefficient cases or exact equality remain on that minimal seed. This is a sufficient local descent gate, not a new bound guaranteeing a finite descent for every n. All legal equality/expansion cases retained.

Actual address update: let S₁=\mathcal A(y-1)-\mathcal A(y+1) and growth-start center H_c. At d even,
\[
\mathcal H(z)-\mathcal H(n)=S_1+(-h,(r+h)e_3)+S_2,\qquad
S_2=\mathcal A(z+1)-\mathcal A(z-1).
\]
At d odd,
\[
\mathcal A(c)-\mathcal H(n)=S_1+(-h-2,(r+h)e_3).
\]
When r=0 replace S₁ by zero (start already positive); same formulas with r=0. The last quantity in capture uses address of c, not its centered address: if c>1 add explicit recenter \mathcal A(c-χ₄(c))-\mathcal A(c) before comparing centered heights there; for c=1 stop. These identities follow by r growth steps, h a2 steps, and division of w-1 by4 for capture. They can be verified using just endpoints rather than evaluating all intermediate addresses.

At a negative run exit old M₀=3^r u and new v=(M₀-1)/2^d are coprime, with 3∤v. For return departure new odd core w'=odd(3^h v+1) coprime to 3^h v. Exact Jacobi reciprocity at these two changes supplies the signed exchange of GAx, but does not bound the magnitude of S₁,S₂. Their child-descendant firing vectors can overlap, retained by inverse triangular map. Thus switches have native source-dependent prime renewal rather than independent random prime samples. GAx-08's arbitrary long increasing followed by one a2 step counterexample is recovered by d=2; macro can strictly grow even with both sector signs.

### TG-07b — Exact residue gate and hostile multi-switch windows
**Disclosed.** For prescribed r,d>=1, the odd core u of the negative start is in exactly one residue class
\[
u\equiv 3^{-r}(1+2^d)\pmod{2^{d+1}}.
\]
The inverse exists since 3 is odd. This is both necessary and sufficient for exact exit depth d, so the sign of the leading coefficient in TG-07 is a certified function of two depths, with the finite affine carry retained for equality. For d=2h the slope is (3/2)^r(3/4)^h; for d=2h+1 the slope of the reduced core is (3/2)^r(3/4)^h/4. A contracting slope gives the exact weak-descent gate of TG-07 and strict descent except its explicit equality case. This puts the high-depth compensation required after growth on a computable arithmetic cone, not a probabilistic frequency forecast.

There is **no uniform finite bound on the number of compiled switches until first descent**, even within any compatible fixed odd-primary residue aperture. For any m>=1 prescribe the finite odd valuation word (1,2)^m followed by 1. The standard legal-word lifting can be proved by induction: a legal word of sum A has one odd residue modulo 2^(A+1). On replacing its seed by n+2^(A+1)k, its endpoint varies by 2·3^length k; since the multiplier is odd after dividing by 2, imposing a specified exact next valuation b determines one class of k modulo 2^b. Start with the unrestricted odd class modulo 2. Thus the word has a nonempty whole residue class, with arbitrarily large positive seeds; CRT permits any additional residue modulo a fixed odd Q. Each pair (1,2) followed by 1 is precisely a complete return macro with r=1,d=2,h=1: its slope is 9/8 and its positive constant gives strict growth. Indeed its actual map is (9n+5)/8. All first m macro endpoints strictly exceed the preceding endpoint and the original seed. No capture substitution occurs in these words. Consequently no fixed number of switches, nor fixed finite odd aperture, can furnish a universal strict-descent certificate. Any successful control must be adaptive in depth/address/history or use a nonlocal obstruction. This is a finite-window adversary, not an infinite positive orbit: compatible residues can converge 2-adically without corresponding to a positive integer.

### TG-08 — What the address/Euler route does and does not yet settle
**Disclosed exact diagnostic.** Bounded centered height H_c along any root-free actual orbit implies bounded n by TG-02 (n<=3^H_c+1), hence eventually periodic by determinism. Converse (bounded n gives bounded H_c) also holds. Therefore the exact cumulative balance
\[
\sup_{r\ge0}\{r-\sum_{i<r}a_i+\sum_{i<r}(K_{H,i}+S_{H,i})\}<\infty
\]
is equivalent to boundedness for an infinite root-free orbit, NOT a weaker sufficient theorem masquerading as progress; periodic non-root orbits still require exclusion. To prove termination by a stronger route one needs an actual finite descent block at every minimal bad seed or rule out infinitely revisiting nontrivial macro states with their full carry. In particular GAx-08's finite CRT word result means arbitrary negative runs share any prescribed finite odd-primary aperture; Euler population statistics in TG-02 do not control an individual selected switching path. TG-04 proves against uniform single-switch height debt. The useful dependency cut is a **multi-switch signed compensation bound** conditioned on actual odd-core shifts and their labeled f renewal, or an arithmetic obstruction to all indefinite expanding/cycling macros. That is Dark. The address, triangular inverse, exact Euler defect, macro legality and gate are actual proof steps; the global bound is not proved by them. Neither infinite divergent orbit nor nontrivial cycle is excluded. No finitary proof that all positive integers exhaust a terminating encoding. No inference from infinite series continuation into global Collatz dynamics.

### Provenance and carry
Stack on GAx #1066 remote 4f5670cffa082cbc09b9e945c19bc2f8fa45cc7a, local bc85ac7f22fcf09f5653518c5d6e3e2e1566451e, identical tree 4eea9bfa981ea05db034410d037fa1ea2be9fa57. Read GAx-01/06–09, RC-09 and CC/AR source chart scope, native Oily Collatz guards/current frontier (especially existing word and long-run obstructions), docs/CUCC.md. No existing imported module or ledger rewritten. No claim of new proof of Euler product or classical totient height. Novel source coupling: recursive address coordinate with exact carry and certified switching map; proof and probe evidence scoped. Exact state tuple includes root label, prime tree factors, H/f and raw valuation vector, Euler defect tail bound instead of fake truncation equality, full legal block marks r,d,h and actual endpoint, same-successor equivalence, affine numerator, integer/deck and prime overlaps. Unknown future supports, genuine recurrence/descent bound, all unclassified singularities of any continued Euler ensemble and full BBP raw phase correlations remain distinct unknowns.
