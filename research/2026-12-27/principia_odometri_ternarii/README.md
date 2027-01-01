# PRINCIPIA ODOMETRI TERNARII

Native inverse-rail ternary counting, hierarchical valence shells, chronological clock invariance and the exact rail through 3 expressed through the trivial rail through 1. Starting point: Leah observes (3,13,53), (213,853,3413), ... in inverse fiber of 5 and asks why grouping occurs in threes. Parent aa890a6fb69fd4821e580a254aa4f4af631ad7, existing draft #1138. Actual positive odd accelerated Collatz T(x)=(3x+1)/2^a, a=v2(3x+1). For the rail atlas use uncut T(1)=1; actual rooted navigation and remaining cost stop at first 1. No universal root-arrival claim.

## OT-01. The complete marked inverse-fiber atlas

Let f(x)=4x+1. For any positive odd y with 3 not dividing y, define a0(y)=2 if y=1 mod3, and a0(y)=1 if y=2 mod3, and A_y=2^a0 y. Then every lawful accelerated predecessor of y is exactly

    R_y(j)=(A_y 4^j-1)/3, j>=0;
    actual valuation a=a0+2j and T(R_y(j))=y.

Necessity: for (2^a y-1)/3 to be integral, 2^a y must equal 1 mod3, selecting one parity among positive exponents. Sufficiency: each numerator yields positive odd x, and the actual valuation follows since y odd. If y divisible by 3 there is no predecessor. The unique actual valuation on every positive odd x supplies its unique y and j. In particular the uncut odd source set is literally in bijection with (positive odd ternary units) x N_0 as **one-step** marked fibers, T corresponding to projection on y. This does not identify infinite forward histories or imply all y root.

f(R_y(j))=R_y(j+1); one algebraic calculation also proves T(f(x))=T(x), increasing entrance valuation by 2. The f arrow is a sibling shift between two inverse edges with common endpoint, not a chronological Collatz step. It is represented in the marked path localization by x -> y <- f(x), keeping both labels; root-cut x=1 is a special endpoint, not a new forward self-loop in a certificate. On labeled rail charts (y,j), index translation is a genuine successor action; changing rail labels can intertwine that action while changing suffix chronology. This realizes the user's categorical equivalence at its correct domain.

## OT-02. Exact ternary isometry and compatible odometer tower

For k>=1,

    f^k(x)=4^k x+(4^k-1)/3;
    f^k(x)-x=(3x+1)(4^k-1)/3.

The factor 3x+1 is always a ternary unit. Cubing 1+3^(m+1)u proves inductively that (4^(3^m)-1)/3^(m+1) = 1 mod3: u initially 1, binomial terms after the linear term vanish mod3. Raising this unit to an exponent coprime to 3 preserves first nonzero valuation (another binomial expansion). Thus v3(4^k-1)=1+v3(k). For unequal nonnegative j,k,

    v3(R_y(j)-R_y(k))=v3(j-k).
    f^(3^m)(x)=x+3^m mod3^(m+1).

In particular for each depth m, j mod3^m -> R_y(j) mod3^m is injective by the valuation equality, hence a permutation of all 3^m residues. Prefix reduction commutes between depths. The inverse limit defines a unique isometric homeomorphism theta_y: Z_3 -> Z_3 extending R_y on nonnegative j, and theta_y(j+1)=f(theta_y(j)). Proof: compatible residues give the unique point in the complete inverse limit, inverses are compatible by injectivity, and the same first differing digit proves the isometry. The finite moduli maps are equivariant bijections; the tower and extension have the usual inverse-limit uniqueness. This is successor arithmetic on each actual rail's ternary completion, despite real exponential growth. It is NOT an isomorphism of positive integer Collatz graphs or a global connectedness proof.

For y=5, j=0..8 gives residues mod9 [3,4,8,6,7,2,0,1,5]. Every group of three successive j encounters exactly one x divisible by 3 (leaf), one x=1 mod3 (even inverse valuations) and one x=2 mod3 (odd inverse valuations), with cyclic order. The next group advances by 3 at mod9, and the triple marker repeats at all higher powers. Once a leaf occurs no positive inverse exists; further digit refinement does not turn a leaf into a unit. Multiples of 3 are a direct rail valence partition, not independent absorbing dynamics in forward Collatz.

## OT-03. All hierarchical valence shells, exact finite enumeration and Newton digits

A fixed ternary target N mod3^m selects exactly one canonical rail index j_m in [0,3^m-1]. All candidates in this class are j=j_m+3^m t, t>=0. Their actual integer states form the stride rail

    x(t+1) = 4^(3^m) x(t)+(4^(3^m)-1)/3;
    a(t)=a0+2j_m+2*3^m t.

These are three disjoint children at the next depth, indexed by j_m+d 3^m (d=0,1,2). The proof in OT-02 implies the displacement at the next digit equals d 3^m mod3^(m+1). For explicit carry define integer Q_m=(R_y(j)-N)/3^m on an admitted index. Let L=3^m, change j'=j+d L>=0, and retain

    J=2^(a0+2j) y (4^(dL)-1)/3^(m+1);
    3 Q_(m+1)=Q_m+J;
    d=-Q_m mod3.

This is necessary and sufficient for the next lift because the signed J is integral and J=d mod3 by cubing; negative d uses rational unit inversion and requires j'>=0. Least-positive class lift uses d in {0,1,2}; the balanced negative representative -1 can replace 2 if j>=L. A negative index is never silently made into a legal predecessor. Actual signed decrement example at y=5,N=3,m=0,j=4 gives x=853,Q=850; d=-1 yields j'=3,x'=213,Q'=70,J=-640; 3*70=850-640. Balanced sign is a choice, not a proof of descent or root contact.

Count shells with source cap X: the number n of rail members <=X is zero if A_y>3X+1, else 1+floor(log_4(floor((3X+1)/A_y))), evaluated by bit length. A class j_m contains max(0,1+floor((n-1-j_m)/3^m)) of them. The minimum ternary depth separating these n known rail members is least m with 3^m>=n; smaller depth aliases two of them. This separates members of a given rail, not an arbitrary positive target from nonmembers: 3-adic equality at finite precision does not prove exact integer equality without a separating CRT or real bound as in NC.

For clarity, give each inverse edge weight 2^(-a) (binary cost weight, not an independence claim). A stride-shell total is

    W(y,m,j)=2^(-a0-2j)/(1-4^(-3^m)).
    total rail weight = 2^(-a0)*4/3.

The three children exactly sum to parent; unweighted finite index residues are balanced, but weights of first, second, third in any group are in ratio 16:4:1, not equal. Finite counts and weighted masses are different. Test both independently. The recursive tree rooted at 1 with total valuation budget V<=B is exactly enumerated by the finite j menus at each node, cutting root loop and stopping at leaves; every returned source has its actual forward word to 1. Conversely every positive odd x reaching 1 within B occurs uniquely (deterministic forward word to first root). Native integer carry implies x<=2^B since P=2^V=H3*x+C with C>=0 and H3>=1, so exhaustive literal division on that cap independently verifies small budgets. Increasing B is a semidecision only; subtree valence alone does not prove coverage.

## OT-04. The rail through 3 in terms of the trivial rail

Put R_j=R_1(j)=(4^(j+1)-1)/3, starting 1,5,21,85,..., and S_j=R_5(j)=(10*4^j-1)/3, starting 3,13,53,213,... . Then

    S_j = (5 R_j+1)/2 = 10 R_(j-1)+3  (R_-1=0 only a formal index).
    E(x)=(5x+1)/2; E(f(x))=f(E(x)).

The first formula holds for every j>=0. On R_j the value is an actual positive odd integer; the second uses the convenient algebraic R_-1=0 only, not a legal odd Collatz vertex. Both f actions have the same rational fixed point -1/3, and E scales x+1/3 by 5/2; this is the affine intertwiner rather than a numerical fit. Diagram as actual inverse fiber map: E maps 1-fiber into 5-fiber at same j; T(E(R_j))=5, while T(R_j)=1. It does not commute with T on the same target. In particular E is not an automorphism of the full Collatz graph preserving all clocks.

Generalization for any unit targets y,z with A_y,A_z as OT-01:

    E_(y,z)(x) = ( (A_z/A_y)(3x+1) - 1 )/3.
    E_(y,z)(R_y(j))=R_z(j).
    E_(z,t) E_(y,z)=E_(y,t); E_(y,y)=id; E_(y,z) f=f E_(y,z).

The ratio is a 3-adic unit equal to 1 mod3, so E is an isometric affine automorphism of Z_3 (difference coefficient A_z/A_y, translation integral there). On actual rail points it is an integer-valued bijection of marked indexed fibers. These arrows form a coherent family of chart transports; they carry both y,z labels. They are not maps of forward trajectories past the distinct fiber targets. The entire group of three through 3 is generated by f^3=64x+21 in three staggered charts. In particular the leaves 3,213,13653,... are the j=0 mod3 progression, exactly one per triple; next ternary digit then refines these shells.

## OT-05. Chronological clock covariance and Gamma/Talisman coupling

For any rooted target y and j with x=R_y(j)>1, raw remaining clock is HF-01:

    c(x) = c(y) + ell(a0+2j), ell(a)=(1,1[a!=2],a).

So H invariant along a rail, V increases by 2, M invariant except initial a=2 ->4 jump by one, D increases by 2, G decreases by one at that crossing. The root seed x=1 is cut, not a remaining step; uncut reference tick must be explicitly marked if used. Across the two rails for j>=1,

    R_j: H=1,M=1,V=2j+2,G=0,D=2j.
    S_j: H=2,M=2,V=2j+5,G=0,D=2j+1.
    difference: H+1,M+1,V+3,G+0,D+1.

j=0 differs because R_0=1 has zero cut clock. Thus S_j is a two-accelerated-step computation for ALL j, and each rail triple shares H,M while V advances by 6 across adjacent triples. Ordinary Collatz runtimes (H+V) differ: the claim of fixed runtime is only for the accelerated clock. Full word (a)+suffix, P,H3,C,B,Dcarry and actual integer replay retained.

The native Gamma lane on rail index j is

    R_y(j+1)=4 R_y(j)+1;
    Gamma(order 1,rho 4)(R_y(0),1,1,...)=entire rail prefix.
    Gamma(order 1,rho 4^L)(R_y(0),(4^L-1)/3,...)=stride prefix.

Use inverse order -1, finite fractional roundtrip, and the same raw scale; grouping changes the chronological observer, not the underlying marked rail. This is an independent index clock from the accelerated trajectory, not an extra Collatz step. Native Gamma(order 1,rho 1/3) on (Q_0,J_0/3,J_1/3,...) yields the signed Newton quotient lane of OT-03; inverse recovers every carry. Talisman at admitted depth m reads the actual integer mask modulo 3^m; for a known target rail the turn decodes the unique index residue by theta_y inverse. Depth 2 at epoch 7 is tested on 18 actual points, confirming exact period 9 and alias between indices 0 and 9. On Newton inputs the mask gives Q mod3 (depth 2 read also provides it); the raw signed operands and corrections remain. Neither bank nor Gamma reconstructs an unbounded index or another target rail without added observation. 0 and 9 are an explicit underpaid alias.

Nesting from the prior conversation is preserved: put L(x)=2x+1 and y=T(x), a=v2(3x+1). Then T(L(x))=2^a y+1 (upper valuation 1). When a=1, this commutes with L along that segment. When a=2, T(L(x))=f(y), hence the next actual move merges with T(y). For 7 ->11 ->17 ->13 ->5, the lift 15 ->23 ->35 ->53 ->5 is the exact two-rail merger; for 9 ->7 ->11, lift 19 ->29 ->11. Along a prefix of label-1 moves ending with a2 and one further step, both paths have same H, lift has one extra M and V, D+1 (prefix shorter in ground count), then suffix common. For a>2, do not assume immediate merger. This supplies the real chronological link between nested lift and inverse f-fiber.

## OT-06. The cross-place seam: fixed ternary address does not fix chronology

For a chosen rail y, theta_y has every finite ternary address. It follows even stronger that the graph of actual T on positive odd integers is dense in Z_3 x Z_3^units: given output unit residue and input residue, choose a positive odd unit y matching the first and the rail index j matching the second. Thus no continuous map Z_3 -> Z_3 can agree with actual T on all positive odd integers. Two different fixed unit targets have sequences of predecessor states tending to the same 3-adic point but their T outputs tend to different constants. This rigorous projection obstruction is not a failure of the marked global graph; the 2-adic entrance label is missing.

Let the input observer know x=r mod2^b (r odd, b>=1) and x=t mod3^(m-1), m>=1. If u=(3r+1) mod2^b is nonzero, the exact a=v2(u)<b is resolved; then

    T(x) = (3t+1)*2^(-a) mod3^m.

Only a mod(2*3^(m-1)) is required for this ternary output (2 is primitive root as in NC). If u=0, no valuation is resolved: every a>=b is possible via x=(2^a-1)*3^(-1) mod2^(a+1). For any desired output unit z mod3^m there is a residue of a mod(2*3^(m-1)) producing it because 2 generates the unit group. Choose a>=b and use CRT to intersect the just-stated exact valuation cylinder with x=t mod3^(m-1). This produces an actual positive odd integer with specified a and output z. Thus the image of the unresolved gate is exactly ALL ternary units at that depth, not just a larger heuristic uncertainty. With no additional real bound, the minimum source binary precision for determinate output given those ternary bits is precisely a+1. With a real bound the set of alternatives may shrink, so do not apply this unbounded-domain dichotomy to a cap without testing realizability. The native joint seam has a sharp transition; not binary/ternary independence of a fixed source.

## OT-07. Fixed-source rail exhaustion and the analytic boundary

A fixed positive odd target N has exactly one actual inverse-fiber coordinate y=T(N), j from OT-01. For a *different* current rail y, the coherent canonical indices j_m=index_y(N,m) satisfy j_(m+1)=j_m+d_m 3^m. They are nondecreasing. If bounded then stabilize, and R_y(j)-N divisible by arbitrarily high powers of 3 implies exact equality—contradiction for a wrong rail. Thus j_m->infinity and real candidate values diverge. Even allowing all integer indices cannot realize N on a wrong rail: for negative j the factor 2^(a0+2j) y has a negative binary exponent, except a0=2,j=-1 gives odd factor y and (y-1)/3 is even if integral; none gives a positive odd predecessor. Therefore the compatible 3-adic index on any wrong rail is not an ordinary integer. This precisely distinguishes completed addresses from integer chronology.

The increasing-index real divergence coexists with R_y(j)->-1/3 in the 2-adic place as j->infinity, since 3R_y(j)+1=A_y4^j. This limit is not a positive integer and is common to all rails; both completions together cannot force fixed positive target contact except by actual finite index match. There is no independent reserve consumed just by exhaustive ternary odometer sampling. The complete inverse-fiber atlas and bounded enumeration leave the global rooted coverage question open. A future proof would need to show finite navigation between marked fibers to ground for every fixed source, not that every individual rail covers all ternary digits.

Reproduce: python research/2026-12-27/principia_odometri_ternarii/probe.py; python -m unittest discover -s tests -p 'test_*.py'. Exact integer/Fraction, native chronological carry checks, independent literal division, brute finite address permutations, weighted shell and bounded inverse tree controls.
