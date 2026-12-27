# PRINCIPIA TOTIENTIS SIGNATAE
## Signed projective totient, chronological parity and the affine carry Cayley geometry

**2026-12-26. Research-only; Collatz remains open.** Stack directly on PRINCIPIA LIMITIS CAUSALIS (#1112). See SOURCE_BLOBS, CLAIMS, VALIDATION and exact Python implementation. All assertions below concern the stipulated arithmetic model, not a physical observer or an independent oracle. "Signed totient" names this particular contrast, not a claim to have invented Euler's totient, Dedekind's psi, the Cayley transform, or the classical Euler product.

### TS-01 — A signed totient really is a normalized projective count

For a positive integer N, write N=prod p^e. Let phi(N)=N prod_{p|N}(1-1/p) and psi(N)=N prod_{p|N}(1+1/p). Define b(q)=(1-q)/(1+q), q>0. Then

    T(N) := phi(N)/psi(N) = prod_{p|N} b(1/p).

There is an actual finite signed geometric count, not merely an analogy. On the projective line over R=Z/p^eZ, every primitive pair modulo unit scaling belongs uniquely to one of the two charts (a:1), a arbitrary in R, or (1:b), b in pR. Assign sign + to the first (second coordinate a unit), - to the second. This fixes an orientation; it is not invariant under arbitrary swaps of projective coordinates. The charts have p^e and p^{e-1} points respectively. Thus their **sum** is psi(p^e), and their **difference** is phi(p^e). CRT gives the global projective line as the product of the local lines; multiply signs on product cells. The total number is psi(N), the signed count is phi(N). Over N=1 use the empty product one. This proves the identity and the exact counting interpretation.

At N=6 the four cells have counts 6,2,3,1 in the order ++,+-,-+,--; plus count 7, minus count 5, total 12. The signed quotient is (7-5)/(7+5)=1/6.

    b(1/2)=1/3, b(1/3)=1/2, b(b(q))=q for 0<q<1.
    T(6)=1/6=zeta(2)/pi^2=-2 zeta(-1).

The last identity uses the classical special values; it is an exact normalization match to the SUCC Bernoulli trace, not an identification of the chronological operator with the SUCC Hamiltonian. In particular T(72)=T(6), so this scalar erases prime exponents. The full source and its multiplicities must remain.

### TS-02 — Computational Gamma, parity and escape diagonal

The inherited GC formal kernel on a chronological shift Z is (1-qZ)^(-s). On the 2-cycle fold with normalized positive integer shape s and 0<q<1, the zero-frequency eigenvalue equals 1 and the sign-frequency eigenvalue equals b(q)^s. Proof: evaluate the normalized series at Z=+1 and Z=-1. Equivalently the local stochastic matrix has diagonals (1+b^s)/2 and off-diagonals (1-b^s)/2. Its determinant is b^s. This is the precise transported sign (chronological age mod 2), not an unspecified spectral phase. For real s>0 the same analytic formula follows from the absolutely convergent binomial series; the code uses integral shape for the exact folded probability.

For shape one the age law is g(j)=(1-q)q^j. Its even/odd probabilities are 1/(1+q), q/(1+q). Its signed parity mean and collision probability *coincide*:

    E[(-1)^J] = b(q) = sum_j g(j)^2.

Thus the chronological escape diagonal of #1112 (injective history) is simultaneously a parity eigenvalue. At q=1/p the law is exactly the uniform oriented projective chart distribution above, at every p^e. Independent clocks J_p give product parity expectation phi(N)/psi(N); for shape s the value is its s-th power. The full Walsh table is the product law over local signs; not only the all-sign moment. Shape one joint collision also equals this mean. For s=2 the local collision is

    (1-q)^4(1+q^2)/(1-q^2)^3
      = b(q)*(1+q^2)/(1+q)^2,

which generally differs from b(q)^2. Do not equate parity and collision at arbitrary shape.

**Synchronization firewall.** Independence is a specified product construction, not a property inferred for actual Collatz clocks. One common age J used twice produces (-1)^(2J)=1. Even with q=1/2 and q=1/3 fixed marginal parity means, shared coupling can achieve a different joint sign expectation: e.g. align odd events maximally, P(odd,odd)=1/4, P(odd,even)=1/12, P(even,odd)=0, P(even,even)=2/3, giving signed mean 5/6 instead of 1/6. The joint parity law is a necessary extra measurement. The finite source projector count does not license a stochastic replacement for Oily-Macaroni.

For a real Euler exponent t>1, independent q_p=p^(-t) give the absolutely convergent Euler product

    prod_p b(p^(-t)) = zeta(2t)/zeta(t)^2.

Indeed (1-r)/(1+r)=(1-r)^2/(1-r^2). Equivalently a geometric prime exponent has signed mean of the Liouville parity, and the normalized Dirichlet series of lambda(n)=(-1)^Omega(n) is the same ratio. For t=2 this is 2/5 using the classical even zeta values. At t=1 the finite products tend to zero: prod_{p<=M}(1-1/p) <= 1/(sum_{n<=M}1/n), since its reciprocal sums the reciprocals of all M-smooth integers and includes n<=M. The extra psi denominator can only reduce this product. No nonzero all-prime t=1 mass and no probabilistic Collatz independence conclusion. The finite 2/3 product is special to the chosen carrier.

### TS-03 — The native noncommutative signed Cayley chart

Take a finite authentic accelerated odd word a_0,...,a_{n-1}, a_i=v_2(3x_i+1). Let P=2^(sum a), H=3^n, C=0 at the empty word and C_next=3C+P (P before the turn). The exact arrow is

    P*y = H*x+C;     x,y positive odd.

Use normalized affine transport A=[[H/P,C/P],[0,1]], so chronological concatenation w then v is A_v A_w. Define the signed totient transport pair

    b=(P-H)/(P+H),   k=C/(P+H).
    K=(I-A)(I+A)^(-1)=[[b,-k],[0,0]].

The inverse is A=(I-K)(I+K)^(-1), i.e. h=H/P=(1-b)/(1+b), c=C/P=2k/(1+b). Recover the *rational affine arrow* exactly. The integer homogeneous scaling and the chronological word must still be retained, as any projective normalization erases common scale and chronological decomposition. For our P,H coprime, the ratio determines the primitive diagonal. We retain P,H,C, labels, and PP quotient marks explicitly.

The composition law, obtained by substituting h,c in (h_v h_w, h_v c_w+c_v), is

    (b,k) then (d,l)
      = ((b+d)/(1+bd), ((1-d)k+(1+b)l)/(1+bd)).

The domain |b|,|d|<1 ensures positive denominator. On positive-diagonal rational affine maps with arbitrary real/rational translations, the chart is a group (associativity inherited, inverse=(-b,-k), identity=(0,0)). Actual Collatz arrows are the positive-carry marked semigroup in that group; inverse charts do not automatically certify legal inverse edges. Homogeneous b has an abelian addition law; full carry k is noncommutative. For example the formal steps a=1 then 3 and 3 then 1 have the same P=16,H=9 but C=5 and 11, respectively. Both words have authentic sources by PP. The order cannot be erased. In the expanding sector h>1, b<0 is a signed algebraic chart, not a probability from q>1; one may orient a geometric observer with q=1/h and negate its sign.

### TS-04 — Actual descent, carry rapidity, vacuum and three-observer transport

A scalar homogeneous signed contrast is insufficient. Define the integer signed numerator D=(P-H)x-C and positive denominator S=(P+H)x+C. Then

    D=P(x-y), S=P(x+y),
    sigma(x;w)=D/S=(b*x-k)/(x+k).

This is the correct signed endpoint contrast; strict descent iff D>0 iff b*x>k. The numerator is divisible by 2P on legal odd arrows, so nonzero actual margin has |D|>=2P. Root capture additionally requires R=P(y-1)=0, not sigma>0. After one accelerated turn y is a ternary unit; nonzero R>=4P. R is exactly the #1112 quantized Borwein/Gamma wrapping residue. The three-place marks (P,H,C) preserve binary, ternary and real reconstruction.

For a local arrow 3x+1=2^a*y, define beta=b(3/2^a) and epsilon=b((3x+1)/(3x))=-1/(6x+1). For signed contrasts u⊕v=(u+v)/(1+uv), the exact actual local contrast is beta⊕epsilon. Chronological concatenation composes these actual contrasts by ⊕ because the endpoint ratios telescope. On a positive word, let rho=prod_i (1+1/(3x_i)); then y/x=(H/P)*rho and

    sigma = b ⊕ b(rho),
    artanh(sigma) = (V log 2 - n log 3 - log rho)/2.

The logarithmic formula is an identity, not a Diophantine bound. It is legal for positive endpoint ratios and all finite prefixes. In the contracting sector, sigma>0 iff b>(rho-1)/(rho+1), i.e. the slope must pay the entire signed carry budget. In a cycle equality holds, not a strict inequality. For an orbit segment with distinct unit states all >=x, the bipolar occupation envelope rho<=G_x(n) yields the sufficient threshold b>(G_x(n)-1)/(G_x(n)+1) for an earlier strict descent. This is exactly DB's envelope in signed coordinates, not a new unconditional descent estimate.

Hostile receipt: 165 after 17 turns reaches 167, P=134217728, H=129140163, C=1106233681. Although b=5077565/263357891>0, sigma=-1/166. This prefix already contains earlier descent, so it does not claim to be a least-counterexample trajectory. All-a=1 growth words of arbitrary finite length exist (seed 2^(n+1)-1), ruling out universal contraction per step or fixed small window.

On the trivial loop a=2, repeated n times, P=4^n,H=3^n,C=4^n-3^n. Thus b=k and sigma(1;w)=0. The word also occurs at x=1+2*4^n, whose output is 1+2*3^n; same b,k, different endpoints and positive R. As n grows, b approaches 1 along known root histories while exact sigma remains zero. The scalar is not a root detector even in the most favorable branch.

### TS-05 — The integer carry is a native Gamma and Talisman lane

The recurrence C_i=3C_{i-1}+P_{i-1} is exactly the inherited chronological Gamma GC.apply(1,3,[0,P_0,...,P_{n-1}]). Its inverse GC.apply(-1,3,C) recovers the forcing, including every P prefix. For each of P,H,C,D,S,R,b,k and rho-1 the finite chronological operator GC.apply(s,q,history) is invertible by GC.apply(-s,q,filtered). This follows from multiplication of formal power series (1-qZ)^(-s) with Z nilpotent. The implementation also preserves ALL inherited PP channels (a,trit,k,h,q,binary_birth,ternary_change). Name collision warning: PP's k is a binary extension digit; this paper's k is the signed affine-chart carry. The signed coordinate is rational, but no fractional approximation replaces integer carries.

Apply inherited DB.masked_seam(D,S,source,odd_q,binary_depth), using a genuine Talisman source row and combined aperture Q=2^depth*odd_q>2S. The paired ternary readout and explicit binary residue CRT reconstruct D uniquely in [-S,S]. Signed natively encoded ratio D/S needs the positive denominator too. If x is a ternary unit, PP.anchor_bridge checks against actual 21-renormalized DB aggregate margin. The separate initial multiple-of-3 domain uses literal chronology and joins unit domain after one turn; no unsupported unit anchor is invented. A fixed finite modulus without a declared bound cannot identify sign or root. The Talisman is a source-faithful conditional reconstruction, not an independent measurement of an unknown orbit.

For co-terminal words with endpoints y, from positive odd x_L and x_R, compute sigma_L=(x_L-y)/(x_L+y), sigma_R=(x_R-y)/(x_R+y). Then sigma_L ⊕ (-sigma_R)=(x_L-x_R)/(x_L+x_R). The signed order at a common target is exact even when the two words have different lengths and binary budgets. PP.seam supplies the shared quotient and the affine source-difference (Aq+B); no unjustified geometry between rails is inferred.

### TS-06 — Uniform contracting tails and finite exception repair

On every canonical PP word w the source odd index is P*q+U and the target H*q+W, q>=0. Thus D=2P[(P-H)q+U-W]. If P>H, define

    q_min=max(0, floor((W-U)/(P-H))+1).

Then **every** q>=q_min has strict descent; all remaining possible failures are the explicit finite payload list 0<=q<q_min. This is an exact threshold, including equality cases. The theorem says nothing about q_min for P<=H; for nonempty actual words, C>0 forces growth in that sector. (The empty word is identity.) The allowed finite list can be repaired by any verified legal path to a smaller odd integer, or by recognizing x=1. A certificate therefore excludes the entire cylinder from being the least positive nonterminating seed, without asserting that all its members are proved terminating independently. For the 165 hostile word q_min=1; the exception x=165 takes one step to 31. For the root a=2 cylinder q_min=1, the sole exception is the root.

The code constructs a finite prefix-free cover: expand only uncertified words; omit a>cap with exact mass 1/(P*2^cap), since exact valuation cylinders have conditional weights 2^-a; keep every unexpanded word as live. Stop each certified cylinder at its first certificate. Each fixed finite word corresponds to one residue class modulo P on odd indices; its natural density is 1/P; disjoint prefixes give finite additive density. At each round total certified + omitted + live=1. The extra finite repairs are explicit, not counted as a repeated density contribution. The direct cover is not a replacement for #1108's stronger co-terminal cover.

A proof-quality strategy is to exhaust the still-live exact cylinders (possibly using co-terminal alternatives) in a finitely constructible well-founded cover, or to show for every nonroot seed a prefix with an actual strict descent. Either sufficient condition yields Collatz via strong induction; the latter is itself equivalent to Collatz, not a shortcut. A density approaching one, even exactly one in the limit, does not resolve the remaining integer points. A uniform global lower bound on carry-adjusted signed drift, a global-history exclusion of every survivor, or a genuinely constructive recursive cylinder descent is still missing. The present result is a fully retained signed coordinate and finite arithmetic certificate, not a solution of Collatz.

### Next attack

Replace slope-only screening with the signed pair and exact root residue in global-history recurrence. Keep the native prime parity table separately from correlated chronological marks. Search for an induction invariant on live cylinders calibrated against all-1 growth, the root rail, nearly balanced valuation words and fixed-modulus Talisman aliases. Require a constructive bound covering each remaining ordinary integer, not merely vanishing natural density. The central question: does the authentic carry-constrained survivor tree admit a well-founded rank that the real signed transport, rather than an externally inserted probability, strictly decreases?

### TS-07 — Exact coupled valuation-parity Gamma law (Haar source, not an integer proof)

There is a sharper discriminator than a synthetic correlation. Choose the initial odd index m in Z_2 under Haar measure. For each finite positive valuation word, PP proves that its exact cylinder is one residue mod 2^V. Hence P(a_0=j_0,...,a_(n-1)=j_(n-1))=2^(-sum j_i)=prod_i 2^(-j_i). This defines the finite joint laws, and the countable exceptional histories with an undefined valuation at some step have Haar measure zero (at each finite step the exact cylinders sum to 1). The one-step exponent generating function is f(z)=sum_{a>=1}(z/2)^a=z/(2-z) for |z|<=1. Let N be an **exogenous**, independently selected positive-shape normalized Gamma age, with support N>=0, discount q in (0,1) and integral shape s (the analytic extension s>0 is also valid). For V=sum_{i<N} a_i, the actual cylindrical parity law is

    E[z^V u^N] = ((1-q)/(1-q*u*z/(2-z)))^s.

Proof: condition on N and use the exact cylinder measure. At (z,u)=(-1,1),(1,-1),(-1,-1), respectively, obtain

    E[(-1)^V]     = ((1-q)/(1+q/3))^s,
    E[(-1)^N]     = b(q)^s,
    E[(-1)^(V+N)] = ((1-q)/(1-q/3))^s.

At q=1/3,s=1 these are 3/5,1/2,3/4. The product of the two actual marginals is 3/10, not 3/4; the independent natural-prime Euler bank value 1/6 is a **different object**. Inverse Walsh gives the authentic joint four-cell parity law: (1+(-1)^a E_V+(-1)^b E_N+(-1)^(a+b) E_joint)/4 for bits a,b. The finite exhaustive probe enumerates legal PP cylinders through an exponent and depth cap, retaining the missing measure and checking that every partial cell lies below its full cell and within the missing mass. No fabricated tails. This law arises from the known exact binary cylinder partition, not 3-adic mixing. It controls an ensemble of Haar starting indices and independent age budgets, NOT the future of a prescribed finite ordinary integer; the nonnegative ordinary indices form a countable Haar-null subset. No law of large numbers over the Haar ensemble can settle their universal stopping.

This also separates two different compositions. In TS-01/02 independent projective or parity marks multiply their signs, giving ordinary products of b. In TS-03 the homogeneous transport multiplies ratios, giving Cayley addition. For the native P=2^V,H=3^n:

    b(H/P) = b(1/2) ⊕ ... ⊕ b(1/2) [V times]
             ⊕ (-b(1/3)) ⊕ ... ⊕ (-b(1/3)) [n times].

The affine carry then acts by TS-03's ordered noncommutative law. These are three typed levels (independent sign product, homogeneous ratio composition, ordered affine composition); the coupled Haar law explicitly falsifies their indiscriminate identification.
