# PRINCIPIA FOLIORUM — canonical Collatz leaves and a constructive SUCC/CUCC residue compiler

2026-12-12. Author cue: construct finite Collatz representations of multiples of three; use recursive 4k+1 sibling chains to reach multiples of three from any starting position. Steelman: an explicit reduction preserving the common accelerated successor, a canonical inverse-leaf grammar, and a constructive prescribed-word/ternary-residue compiler. The maps are integer arithmetic, not physical energy or retrocausality. No universal termination proof.

Stacked additive child of LEXICOGRAPHIAE #902 c9373234bcbed980f3d80acade034da0d74b614a, inheriting DEBITI #901 9466d1aa70f846a7516a40ed924a78825615f122 and Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. AGENTS.md read. No core/archive/ledger edits or merge. Related read-only context: CN-03/04 (CONVOLUTIONIS #879, ternary odometer), LX-01/02 (binary inverse rails and affine branches), DE-03/04 (ternary rescue clock), FD-12 (#890 finite-word rescue lifts), DIAGONALIS #900 observed at 9b847854f936b96b5fd904ff58db0969e7046744 (PR metadata). Classical prior art is load-bearing: Kenneth M. Monks, The sufficiency of arithmetic progressions for the 3x+1 conjecture, Proc. Amer. Math. Soc. 134 (2006), 2861–2872, Theorem 1.1, https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf ; Keenan Monks et al., Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Math. 313 (2013), 468–489, DOI 10.1016/j.disc.2012.11.019, https://arxiv.org/abs/1204.3904 . Monks already proves sufficiency of EVERY nonconstant positive arithmetic progression; this packet gives direct constructions in the accelerated odd model for the specific leaf lanes and mixed 2/3-adic cylinders, with a specified finite word and common successor. No priority claim or full literature audit.

## FO-01. Same-successor rail and ternary digit lift (PROVED LOCAL / classical sufficient-set context)

Let O be the positive odd integers, C(x)=(3x+1)/2^a(x), a(x)=v2(3x+1). Define G(x)=4x+1. Exactly:

    3G^r(x)+1=4^r(3x+1)
    a(G^r(x))=a(x)+2r
    C(G^r(x))=C(x).

G is a sibling operation, NOT a forward Collatz step. Since 3 never divides any accelerated output, an orbit beginning outside the multiples of three cannot forward-enter them. Nonetheless G(x)=x+1 mod3, so exactly one of x,G(x),G²(x) is divisible by three. Thus all positive integers converge iff all odd multiples of three converge. If two odd numbers share an accelerated successor their convergence status agrees, including the trivial fixed point. Even seeds reduce to their odd part.

More generally, for r>s,

    G^r(x)-G^s(x)=(4^s)(4^(r-s)-1)(3x+1)/3,
    v3(G^r(x)-G^s(x))=v3(r-s).

Proof: v3(4^d-1)=1+v3(d) by the elementary lifting exponent identity (first d coprime to 3, then cubing). Thus r -> G^r(x) modulo 3^q is a permutation of all 3^q residues for 0<=r<3^q. Its inverse can be computed digit by digit, without any forward Collatz orbit: if r is known modulo P=3^i and target is specified modulo 3P, then G^(r+jP)(x)=G^r(x)+jP mod3P, j=0,1,2. This follows from 4^P=1+3P mod9P, by cubing induction, and 3G^r(x)+1=1 mod3. Select j by the difference quotient, add jP, repeat. Modular computation of G^r uses 4^r modulo 3^(q+1) so division by 3 is exact. This is the CN-04 odometer shifted to arbitrary initial x, with constructive digit lift. It permits a sibling in any prescribed 3-adic cylinder. It is not mixing of the selected Collatz orbit.

## FO-02. All odd multiple-three leaves from six exact branch lanes (PROVED LOCAL)

For y odd positive with 3∤y, all its odd inverse Collatz inputs have form I_a(y)=(2^a y-1)/3 with a>=1 and 2^a y=1 mod3. The subset with input divisible by 3 is characterized by

    2^a y=1 mod9.

Since 2 generates (Z/9)^*, exactly one a0 in {1,...,6} satisfies this, and all a=a0+6t, t>=0, are legal. These are leaves in the inverse odd tree because no odd predecessor of a multiple of three exists. They are NOT leaves in the full unaccelerated graph with even-doubling edges. The minimal leaf L(y)=I_a0(y) is explicit and <=(64y-1)/3. Its entire leaf rail is G^(3t)(L(y)), with G³(x)=64x+21. On leaf quotient x=3q this is q->64q+7.

For a fixed a=1..6, the exact leaf lane and its image are:

    a    input x                   C(x)
    1    3+12j                    5+18j
    2    9+24j                    7+18j
    3    45+48j                   17+18j
    4    69+96j                   13+18j
    5    117+192j                 11+18j
    6    21+384j                  1+18j

j>=0. Derive each row by taking y_a as the least positive odd representative of 2^-a mod9, writing y=y_a+18j, and applying I_a. Every odd multiple of three has a unique representation as G^(3t) of a member of exactly one row: strip G³ while a(x)>6. This follows from the exponent residue a modulo6, exact inverse, and positivity. The minimal six-lane leaf set is bijective with the positive odd ternary units by C. That set has density 63/64 among odd multiples of 3 (the excluded a>=7 condition is one odd residue modulo 128 in q=x/3). Enumeration by formula is NOT certification of reachability from 1.

One can do better than all six lanes: for arbitrary odd x choose the unique r<9 with G^r(x)=5 mod9 and let

    z=I_1(G^r(x))=(2G^r(x)-1)/3.

Then z=3 mod12, a(z)=1, C²(z)=C(x). This is a bounded (r<9) explicit reduction to one arithmetic progression, no search of a selected orbit. For example x=7, r=4, G^4(7)=1877, z=1251; C(1251)=1877, C(1877)=11=C(7). Hence universal Collatz is equivalent to reachability of all 12j+3, j>=0. In fact choose any single row of the table (use the corresponding target mod9 and I_a). For arbitrary s>=1, choosing G^r(x)=2^-a mod3^(s+1) gives a leaf divisible by 3^s with prescribed a. This is a special constructive case of the already-known Monks theorem.

## FO-03. Exact inverse language and a two-instruction certificate grammar (PROVED LOCAL)

Given finite forward chronological valuation word w=(a_1,...,a_m) with all a_i>=1, let K_i=sum_(j<=i)a_j, K_0=0, A=2^K_m, B=3^m and

    D=sum_(i=0..m-1)3^(m-1-i)2^K_i.

For any positive odd terminal y, x=(A y-D)/B is an integer iff Ay=D mod B. This single congruence suffices for a legal positive trajectory with exact word w and terminal y: induction backwards, writing D=3D_prev+A_prev; reduce mod3 to show (2^a_m y-1)/3 is integer, hence positive odd, and apply the shortened identity. Conversely compose literal forward steps. For y=1, this yields a finite certificate reaching the trivial cycle. A leaf certificate satisfies Ay=D mod3^(m+1); for y=1, the single-lane proof obligation is exactly

    for every j>=0, there exists m>=1 and w with a_1=1 such that
    2^K_m-D=3^(m+1)(4j+1).

This is necessary and sufficient for all 12j+3 to have certificates, not a solved Diophantine surjectivity claim. Fixed a_1=1 captures the 3 mod4 part of the leaf lane. Note m need not equal first-hit time if trivial a=2 steps are appended.

There is a finite alphabet emitter. Start at 1 with empty certificate; on any emitted x with certificate, apply either
    G(x)=4x+1, increments the first valuation by 2 (if empty, emit 5 with [4]);
    I(x)=(2^a0 x-1)/3, guarded by 3∤x, with a0=1 if x=2 mod3, a0=2 if x=1 mod3; prepend a0 to certificate.
Both emit valid certificates by direct calculation. Conversely any terminating x occurs: induct on a finite first-hit word; to emit x from its already emitted successor y, first emit I(y) and then G^t(I(y)), where a(x)=a0+2t. Thus the language is exact for the basin. A finite program enumerating its words only semidecides arbitrary membership. The missing constructive step is a total certificate constructor for the single lane, or a total successor-on-certificates operation sending 12j+3 to 12(j+1)+3 from the base 3->[1,4]. Do not assume such an operation exists with proved totality.

## FO-04. Arbitrary finite instruction plus arbitrary ternary target, exact common-future compiler (PROVED LOCAL)

Fix any nonempty finite valuation word w, s>=0, and residue c modulo 3^s. For any positive odd n, choose the unique 0<=r<3^(m+s) such that

    y=G^r(n)= A^-1(D+B c) mod3^(m+s).

A is a ternary unit; FO-01 gives a finite modular digit-lift algorithm. Put x=(Ay-D)/B. By FO-03 it is positive odd, executes w exactly, and ends at y. Moreover x=c mod3^s and

    C^(m+1)(x)=C(n).

No unknown termination assumption enters the compiler. If n>1, its first-hitting time of 1 (including infinity) changes by exactly m, because y>1 and shares its first accelerated successor; the prescribed word cannot hit 1 earlier when y>1. For n=1 use common-future statement or take r plus one period to ensure y>1. Replacing r by r+t 3^(m+s) gives infinitely many distinct x with the same word, residue and shared future. For two legal odd terminals y,y' the corresponding x,x' differ by A(y-y')/B, so all constructed x share one binary class modulo 2^(K_m+1). In the same fixed-word chart v2(x-x')=K_m+v2(y-y'), v3(x-x')=v3(y-y')-m for unequal pairs. This is precise place-precision transport.

In particular choose a positive odd representative of ANY desired odd residue modulo 2^d; compute a finite word from it with K_m>=d-1 (at most max(1,d) actual accelerated steps suffice because each a>=1, even if it hits 1 and loops). The compiler preserves that binary residue while prescribing any ternary residue. So every mixed 2/3 cylinder of odd numbers is sufficient, even after requiring the chosen finite word. This recovers part of classical arithmetic-progression sufficiency with explicit word and endpoint constraints. It also shows: such a cylinder contains infinitely many terminating integers (choose n=1); IF any nonterminating positive odd integer exists then every such cylinder also contains infinitely many nonterminators (choose that n). Neither finite-place completeness nor availability of arbitrary finite words certifies the global basin. This is a conditional countercontrol, not evidence that a nonterminator exists.

## FO-05. Depth obstruction for finite-word coverage (PROVED LOCAL)

For x<=X with a certificate of length m, final y=1, telescope 2^a_i=(3x_i+1)/x_(i+1) to obtain 2^K<=4^m x, since x_i>=1. Thus K<=floor(log2 X)+2m. There are at most binom(L+2m,m) positive valuation words of length m with this total bound (stars and bars; L=floor(log2 X)); each word defines at most one x by FO-03. Fixed maximum certificate depth M covers O_M((log X)^M) positive seeds <=X, zero relative density even in the single lane. More generally if M=o(log X), number with length <=M is at most sum_(m<=M) binom(L+2M,m)=exp(o(log X)); use binom(N,m)<=(eN/m)^m and monotonicity of binomial coefficients up to N/2. Hence covering all lane seeds up to X requires depth of order at least log X along some seeds (conditional on their having certificates). This is a depth lower bound, not an upper bound proving coverage.

## Ledger / next verdict-changing probe

FO-01–05: PROVED LOCAL with scopes above; classical sufficient-set provenance credited. FO-R1: literal forward reachability of multiples of three from a ternary unit REFUTED by C(x) unit. FO-R2: bounded inverse depth covers all leaf seeds REFUTED by FO-05. FO-C1: complete constructive coverage of the single leaf lane (equivalently Collatz) OPEN. Finite emitter surjectivity onto O is NOT proved; it enumerates the actual basin. Focus next on a total successor-on-certificates rewrite for the lane, or a new height/debt bound proving all its seeds admit a finite word. Local exact transport C(12j+3)=18j+5 also intertwines leaf translation by 12 with output translation by 18, but neither equality gives closure of the basin under these translations. If a proposed closure relies only on modular correctness or arbitrary word realizability, FO-04 is the hostile gate. Keep actual seed, marked word, and verified finite certificate distinct from an alternative representative. TLICA: exact local contact and inverse branch discrimination; global source coverage remains unresolved, not a truth probability.

Validation: probe.js and VALIDATION.md. No repository-wide, Lean or hosted CI result claimed. Draft only.
