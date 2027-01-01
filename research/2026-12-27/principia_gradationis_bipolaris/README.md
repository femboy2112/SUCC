# PRINCIPIA GRADATIONIS BIPOLARIS

Native Z2-graded computational Gamma, recursive rail intertwining, ternary character rigidity and Talisman, with authentic marked carry. Follow-up to OT-01–07, HF and the signed affine signal. Immutable parent 8a28bd5371621e4a1a53a4da161f0d004b01d762, draft #1138. Leah's observation: the 1 and 3 inverse rails look like even and odd functions. We also compare the through-85 chart and the new inverse fiber feeding into 85. Domain throughout: positive odd integers, T(x)=(3x+1)/2^a, a=v2(3x+1). Uncut T(1)=1 allowed only where explicitly using the atlas or word domains; a certificate reaching 1 stops on first arrival. No global termination claim.

## GB-01. The categorical grading and its exact character witness

Let H be the free path category of the actual marked accelerated edges x --a--> y, keeping the integer states and all valuation labels. A chronology is an occurrence-specific lift, not an assertion that distinct runs with equal endpoints are the same occurrence. The assignment a -> a mod 2 extends uniquely to a functor H -> B(Z/2), the one-object group category: empty word maps to 0, concatenation adds grades, and induction gives uniqueness. The induced rational path algebra (finite support, composable multiplication, otherwise zero) has two homogeneous summands. We call a grade-1 arrow odd, a grade-0 arrow even. The square of an odd arrow need not vanish. No exterior or supercommutative algebra assertion.

Define chi(y)=0,+1,-1 on residue 0,1,2 modulo 3, respectively. For every actual edge, 2^a y=3x+1 implies y is a ternary unit and (-1)^a=chi(y). For a composable word w=(a_1,...,a_n), V=sum a_i,

    (-1)^V = product_{i=1}^n chi(x_i).

This gives two exactly agreeing realizations of ONE character on the same witnessed path. It is not a claim of independent statistical evidence, nor that chi(source) stays constant. At identity grade is even. It extends to formal marked inverses with inverse sign (same sign here), retaining the actual witness; in a localization an arrow is not thereby a performed chronology. On the root-cut tree the grade is the ratio of endpoint root-clock phases, because suffix concatenation holds; a global vertex potential beyond certified components is not assumed.

For fixed target y unit, permitted inverse exponents are precisely a0(y)+2j (OT), a0=2 for chi=+1 and a0=1 for chi=-1. The formal generating function for the legal entrance labels is E(z)=z^2/(1-z^2) or O(z)=z/(1-z^2). E(-z)=E(z), O(-z)=-O(z), E+O=z/(1-z), O-E=z/(1+z). Leaf sector has zero series. These are formal series, also analytic on |z|<1; not functions of the rail index j with ordinary even/odd parity. Their poles belong to the formal/analytic entrance-count observer, not inferred physical resonances or the Riemann zeta function.

## GB-02. Native fractional Gamma with occurrence grading

Use the actual implementation observational_succ.ascensio_observers.gamma, the finite nilpotent shift L on n+1 chronological occurrence coordinates. G(alpha,rho)=(I-rho L)^(-alpha), rational alpha,rho; coefficient at i,j (j<=i) is (alpha)_(i-j) rho^(i-j)/(i-j)!. All manipulations are finite polynomials in L. Semigroup for fixed rho follows from the formal binomial law (or multiplying truncated series); inverse G(-alpha,rho). No unbounded domain/infinite trace claim.

For a specific legal word define e_i=(-1)^(a_1+...+a_i), e_0=1, E=diag(e_i). E^2=I. The character-twisted shift L_chi=E L E has entry chi(x_i) on edge i-1 -> i. Hence E G E=(I-rho L_chi)^(-alpha), whose (i,j) entry is the native coefficient times the product of characters on that exact intervening subword. The grade projections of any endomorphism K are

    K_even=(K+E K E)/2, K_odd=(K-E K E)/2.

These are complementary projections onto the even/odd endomorphisms of the occurrence module (the +/- state eigenspaces of E). For G these retain precisely subpaths of total valuation even/odd. For two orders at fixed rho:

    G_even(alpha+beta)=G_even(alpha)G_even(beta)+G_odd(alpha)G_odd(beta);
    G_odd(alpha+beta)=G_even(alpha)G_odd(beta)+G_odd(alpha)G_even(beta).

Proof: conjugation is an involutive algebra automorphism, multiply decompositions and collect homogeneous sectors. More generally the product grade adds. The sum is full native Gamma, inverse is full G(-alpha), not individually inverting projections. Twisted Gamma is gauge conjugate to the ungraded Gamma; in finite dimension all eigenvalues of G are 1 (triangular diagonal), so no independent new eigenvalues are produced by sign twisting. The odd square need not be zero; w=(1,1), legal e.g. 7->11->17, alpha=rho=1 gives G_odd^2 applied to (1,0,0)=(0,0,1).

Important: accelerated index i and binary clock V_i are different. An edge with a=2 is even despite changing i by one. On the distinct uniform BINARY tick module E=diag((-1)^i) so E L E=-L and G_even=(G(rho)+G(-rho))/2 etc; order 1 gives G_even=(I-rho^2 L^2)^(-1), G_odd=rho L G_even. Do not substitute this uniform index rule for the authentic valuation history. The implementation uses e_i from the actual valuations. No inference from a clock-conjugate model to root capture.

## GB-03. Retaining both signed carries, actual Gamma and chronology

Use native Signal for w: P=2^V, H=3^n, C for Py=Hx+C and B,D for root-centered complementary carry, with B+D=C and D-B=P-H. All prefixes retained. Raw lanes at step i (prefix P_prev) are P_prev, P_prev*(2-2^(a_i-1)), P_prev*(2^(a_i-1)-1) respectively, with initial 0. Native order-one Gamma rho=3 integrates them into C_i,B_i,D_i. Root-relative lane starts x-1, impulses P_prev*(4-2^a_i), and integrates into P_i*(x_i-1). No absolute-value projection or discarded compensation.

Apply GB-02 separately to each raw lane with the SAME occurrence phases. Linearity gives B_even+D_even=C_even and similarly odd; reconstruct both sectors to recover raw impulses via native inverse Gamma; D-B=P-H retained on the reconstructed prefixes. Each prefix stores P,H,C,B,D,V and word, actual states, first-root flag; phases independently verified. Semigroup identities also tested for rational signed orders and scales via direct coefficient sums on actual subword valuations, not by projecting accelerator-index parity. This is a graded *observer of marked history*, not a new physical force or a conserved positive reserve. Signed carries can cancel within a sector; no monotonicity asserted.

## GB-04. All through-seed charts and recursive valence

For every positive odd seed s, F_s(j)=((3s+1)4^j-1)/3, j>=0. This is the tail of its unique OT inverse fiber. It has target T(s), entrance valuation a(s)+2j, and identical grade along it. Set coordinate u=x+1/3; f is dilation u->4u, and

    E_(s,t)(x)=((3t+1)/(3s+1))*(x+1/3)-1/3.

The maps commute with f, send F_s(j) to F_t(j) exactly, and compose E_(t,u) E_(s,t)=E_(s,u), E_(s,s)=id. They are marked chart arrows, not arbitrary lawful Collatz edges. They form the pair groupoid of seed-indexed charts (objects retain labels even if tails overlap), realized by rational affine maps, with a coherent transition character chi(T(t))*chi(T(s))= (-1)^(a(t)-a(s)). This character is a *chart* cocycle, not an invented chronological path from s to t. On ternary completion the scale is a unit congruent to 1 modulo 3, so the chart maps are isometries commuting with the odometer; see OT-02. For equal j, F_s(j)-F_t(j)=4^j(s-t), yielding exact conservation of v3 and binary gain 2j for distinct seeds; real separation scales 4^j.

R=F_1 and S=F_3: F_s=((3s+1)R+s-1)/4=((3s+1)S+s-3)/10. In particular F_85=64R+21=(128S+41)/5=R_(j+3), clock +6 binary ticks relative to R for j>=1 (root cut exception). The distinct fiber feeding into 85 is U=F_113=85R+28=34S+11, with word (2j+2,8) to 1. F_3 word (2j+1,4) to 1. General rooted suffix clocks add letter(a(s)+2j), except cut x=1. No actual Collatz edge f is asserted.

Recursive children of a trivial-rail vertex y=R_k:
- k=0 mod3: U=y R_j+(y-1)/3.
- k=1 mod3: U=(y/2)R_j+(y-2)/6.
- k=2 mod3: empty.
Proof by substituting the exact inverse formula and R_j=(4^(j+1)-1)/3. In general use OT point(y,j), and at each next target recompute char and a0, rather than treating the entire tree as a parity product. All reachable rooted states can be generated in increasing finite V shells (OT), but every source reaching the root is still the missing universal assertion.

## GB-05. Exact terminal cylinders, finite Talisman coding and rigidity

For any positive valuation word w of length n, not necessarily rooted, let r=C*P^(-1) mod 3^n (n=0 trivial). Every positive odd terminal y is realizable by the word exactly iff y=r mod 3^n. Necessity from Py=3^n x+C. Sufficiency induct backwards: writing C=3 C_prefix+P_prefix, the relation mod3 yields 2^(last a)y=1 mod3. Hence x_prev=(2^a y-1)/3 is a positive odd integer with exact valuation a. Divide the full congruence by 3 to obtain P_prefix*x_prev=C_prefix mod3^(n-1). Repeat. This gives unique positive odd source and all intermediate states. It is uncut; apply first-root tests separately. This is the odd-coordinate version of the existing Signal canonical complementary deck. All finite positive valuation words have realizations (choose a positive odd endpoint in their cylinder). Thus parity/rank constraints without fixed-source chronology cannot exclude arbitrary finite expansion words.

**Minimal alphabet theorem**: if all a_i belong to {1,2}, the map from words of length n to terminal residues r mod3^n is injective, image exactly 2^n of 3^n residues. Decoder reads low ternary digit: r=0 mod3 fails; r=1 selects a=2; r=2 selects a=1. Then replace r by (2^a r-1)/3 mod3^(n-1); recurse until n=0 and reverse tape. This operation is well-defined modulo the lower conductor; the congruence proof gives exactly the inverse. For n=0 the empty residue and word are unique. No uniform density or termination claim for larger alphabet. The apparent Cantor counting is an exact finite codeword count for this selected minimal alphabet.

Use actual Talisman paid reads masked_family via OT paid_ternary, first_birth(3,m), raw residues retained. Depth m>=n suffices to run the minimal-alphabet decoder of length n; general words require more chronology than terminal address. For a known actual rail depth m resolves j mod3^m via OT inverse index, and a depth-1 read of actual target resolves grade. At depth 2 epoch 7 verify 108 paid actual source/target masks (54 paired), period 9 in j, 0/9 alias with different raw carry. Do not confuse Talisman readout with the unbounded integer, or claim all depths are already paid. For a direct counterexample to terminal-only phase, 3->5->1 has word (1,4), grade 1, while 113->85->1 has (2,8), grade 0; same terminal and accelerated length, different authentic graded histories. Even with full terminal integer the grade of the past is not determined.

**Stronger finite flexibility theorem**: for a fixed positive odd ternary-unit terminal y, any nonempty finite binary grade word ending in the grade of chi(y) can be realized by a lawful marked inverse history into y, avoiding any intermediate 1. Induct backwards. Current target's chi fixes current exponent parity. For the next backwards target choose a predecessor on the OT rail with residue 1 or 2, whichever realizes the preceding grade; the rail contains all ternary residues modulo 3. Use j in {0,1,2}, replace j by j+3 if candidate is 1, preserving residue; for final source no further constraint, choose j=0 unless root cut would fail. This yields all bits with actual integer states. Empty word identity. If y=1 the constructed word is a first-arrival certificate, not a word repeated through the ground loop. Thus even at the fixed root, arbitrarily long compatible parity tapes exist, each on its own source. Quantifier is existential over source, not a fixed-source failure of termination. This proves why no finite arbitrary-grade prohibition can alone be a global Collatz proof.

## GB-06. Ternary valence spectrum and weighted survival boundary

On every rail f increments x mod3 by 1. Its character cycles through +1,-1,0 in some cyclic order; every triple has character sum 0. Equivalently chi(x)=(exp(2pi i x/3)-exp(-2pi i x/3))/(i sqrt(3)), so the nonzero local Fourier modes are the two primitive cube-root characters. At depth m>=1 these are pullbacks from the low ternary digit; higher digits distinguish phase positions of the full odometer, not new values of chi. This is a literal finite cyclic character, not a claim of cancellation across different integer trajectories.

If each inverse edge has cost weight 2^-a, as in OT, normalize the total mass for a unit target y (4/3)*2^-a0. Group the inverse series by j mod3; the normalized probabilities of the first, second, third residues are 16/21,4/21,1/21, rotated by R_y(0) mod3. Derived by summing each geometric stride of ratio 1/64. The three states (leaf, even, odd) are therefore not equally probable. The character expectation has absolute value <=5/7, and leaf mass >=1/21. Rotation depends on y mod9 rather than solely chi(y): y=1,7,13 all +1 but leaf masses respectively 1/21,16/21,4/21. Thus the normalized transition does not close as a fixed three-state Markov chain of chi alone. One needs the next digit.

In the explicitly defined auxiliary random backward process choosing each predecessor according to these normalized weights, every unit vertex has conditional probability >=1/21 to hit a leaf on its next selection. By induction survival for n selections <=(20/21)^n, so almost-sure finite leaf arrival in that process. This uses only the stated kernel; at 1 use uncut inverse fiber (if root cut excludes 1, renormalize and recheck, not invoked here). This is not a fixed-source forward measure or a claim of typicality for integer enumeration. In particular ending a randomly sampled inverse branch does NOT show each source appears in the rooted tree. The proof debt persists: show fixed-source rooted contact without selecting a new source to fit each tape.

## Reproduction and boundaries

python research/2026-12-27/principia_gradationis_bipolaris/probe.py
python -m unittest discover -s tests -p 'test_*.py'

All calculations exact integer/Fraction and authentic inherited Gamma, Signal and Talisman. Scope: categorical grading, algebra, finite word cylinders, affine charts, bounded probes. Arithmetic carry is not eliminated by parity; signed phases distinguish some subwords but are insufficient to recover chronology. The next discriminating probe is a fixed-source bound on authentic graded compensation across increasing lengths, not another finite-code equivalence.
