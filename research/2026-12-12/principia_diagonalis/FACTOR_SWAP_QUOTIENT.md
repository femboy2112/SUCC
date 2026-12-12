# DIAGONALIS — factor substitution, base-four peeling and the reduced odd carrier

Author cue: "I think theres a trick too. If a rail ends at 4k+1 and k is even, I think you can just swap a 4 for a 3: 17 = 4*4+1 ->( 3*4+1)/2=13". The last division in the cue is a slip; the intended example 17->13 is exactly (3*17+1)/4=3*4+1. Interpret this as factor exchange on the +1 reference branch, together with base-four suffix peeling on the inverse rail. Additive continuation of DG-80–85 (BRANCH_PAIR_RAIL.md), pinned predecessor 532a3fd250476630b3075ddd62abd57fcdeaa573, draft PR #900. Read earlier DG-26, DG-38, DG-73 and the source guards in DG-80. CN-03 in CONVOLUTIONIS #879 already gives the reference contraction, and the prior inverse rail identities are inherited; the new organization is the full core rule, the minimal representative quotient and the combined smallest-counterexample reductions. No literature priority claim, proof of universal Collatz, or physical quantum claim.

## DG-86 — two centered factor exchanges (PROVED LOCAL)

Let A(n)=(3n+1)/2^k(n), k(n)=v2(3n+1), on positive odd integers. For a positive even integer b,
A(2b-1)=3b-1 with k=1,
A(4b+1)=3b+1 with k=2.
This is literal substitution of 2 or 4 by 3 in the displayed factor, while preserving the signed unit offset. It is equivalent to the separated x+1 and x-1 reservoirs of DG-73. For the second identity, 3(4b+1)+1=4(3b+1), and the even guard makes 3b+1 odd. For n=17, b=4 and A(17)=13. If b is positive odd instead, A(4b+1)=A(b) because their numerators differ by the exact factor 4. Thus the k>2 case is a shared inverse fiber, not the same direct reference event. The b=0 case gives n=1 with A(1)=1.
Along a sequence of legal k=2 returns starting at n=4^a u+1, after j such returns n_j=3^j4^(a-j)u+1 for j<=a. For u odd the last swap need not be legal; DG-73 gives the exact maximal length floor((v2(n-1)-1)/2) for n>1. The other centered factor exchange gives n_j+1=(3/2)^j(n+1) on legal k=1 runs. No free substitution of coefficients in unguarded integer states.

Write B(b)=3b+1 and R(b)=4b+1 as integer affine expressions. The primitive successor is their noncommutation defect:
R B(b)-B R(b)=1.
Equivalently [R,B]=R B (B R)^(-1) is translation by +1 as a formal affine map on Q. H R(b)=B(b) and R H(b)=B(b)+1 for H(b)=(3b+1)/4. This is an exact affine identity with fixed zero and unit, not a claim that both compositions are lawful accelerated Collatz paths for every b. The source's +1 is essential; replacing both unit offsets by c changes the first difference to c.

## DG-87 — full base-four core and exact odd gap (PROVED LOCAL)

For positive odd n let a be the number of trailing base-four digits equal to 1, peeling by b->(b-1)/4 until the remaining nonnegative core c is not 1 mod4. Uniqueness follows from ordinary finite radix representation. Then
n=4^a c+L_a, L_a=(4^a-1)/3,
3n+1=4^a(3c+1).
If c is even then 3c+1 is odd. If c is odd then c=3 mod4, so v2(3c+1)=1. Consequently
k(n)=2a+1_(c odd),
A(n)=(3c+1)/2^1_(c odd).
This includes root repunits c=0 and a>=1, which have A-image 1. At a=0 the odd input is already a core c=3 mod4. Thus trailing 1 digits give the complete binary clock count up to the parity of the remaining core, not just a lower bound. This extends the earlier inverse-rail suffix identity to an arbitrary odd input. It does not say how the next core will evolve. On the rail rooted at 3, 3,13,53,213 are base-four 3,31,311,3111, with gaps 1,3,5,7 and common endpoint 5. Separate this inverse-rail peeling (which removes trailing digits) from the +1-centered reference factor exchange in DG-86.

## DG-88 — exact minimal inverse-fiber quotient (PROVED LOCAL)

On positive odd integers define Q(n) by repeatedly replacing n=4b+1 by b only when b is odd (n=5 mod8). Stop otherwise. The process decreases positive integers and hence terminates. It is not the full core peeling of DG-87, because the quotient must retain an odd representative. By DG-26 each nonempty odd inverse fiber of A is exactly one R-rail, with unique least odd representative q. Thus Q(n) is this representative, A(Q(n))=A(n), Q(Q(n))=Q(n), and for n,m odd,
Q(n)=Q(m) iff A(n)=A(m).
Explicitly with y=A(n) and k=k(n),
Q(n)=(2y-1)/3 if k odd, (4y-1)/3 if k even.
Alternatively d=floor((k-1)/2), Q(n)=(n-L_d)/4^d. Every representative q belongs to the set O_red={odd n>0:n!=5 mod8}; its actual next gap is 1 if q=3 mod4 and 2 if q=1 mod8. The high gaps have been absorbed into the quotient, not asserted absent from the full actual history.

Define C(q)=Q(A(q)) on O_red. Exact semiconjugacy Q A=C Q holds because A Q=A. The original trajectory reaches 1 iff its reduced trajectory reaches 1: forward implication by semiconjugacy and Q(1)=1, reverse because Q(n)=1 implies A(n)=A(1)=1 at the corresponding original clock. In particular quotient termination is equivalent to Collatz, not a proof of it. No inverse reconstruction of the erased rail index without retaining that index. For q>1:
- If its gap is 2, then C(q)<=A(q)=(3q+1)/4<q.
- If its gap is 1 and Q(A(q)) differs from A(q), then C(q)<=(A(q)-1)/4=(3q-1)/8<q.
- Otherwise its gap is 1 and no rail is peeled, giving C(q)=A(q)>q.
These cases exhaust the representative domain. Every nontrivial rail-pruning event forces a strict descent in this reduced carrier; only unpruned growth can increase it. A least positive counterexample would be odd and a least representative, but a descent from a large later state need not fall below that initial seed. This distinction is load-bearing.

## DG-89 — resolve high exits for the *least* counterexample (PROVED LOCAL)

Let n=2^(r+1)u-1 be odd with r>=1 initial growth returns and positive odd u. Its exit is z=2*3^r u-1. By DG-80 k(z)=2 iff u=3^r mod4. The other possibility k(z)>=3 is therefore equivalent to u=3^(r-1) mod4. The lower seed l=(n-1)/2=2^r u-1 has r-1 initial growth returns and satisfies the k=2 exit guard of DG-80 exactly in this latter case. Thus n=P(l) is the upper member of a lawful pair, with the same termination fate as l. This covers ALL growth seeds whose own exit gap is >=3, regardless of length. The previously unhandled large-gap exit for a proposed *lower* pair need not coalesce with that proposed upper neighbor; instead the high-exit seed pairs with its smaller neighbor. This is the correct direction change of the pairing, not a claim that arbitrary adjacent pairs merge.

Consequently a hypothetical smallest positive counterexample must begin with a growth run and have reference gap k=2 at its exit. Seeds n=1 mod4 descend at their first odd return (unless n=1). The high-exit class has exactly one quarter of the odd integers, as already counted in DG-84 (same upper-pair classes, now characterized by their own exit). Combined with the 1 mod4 class, this rules out three quarters of odd integers as candidates for the *smallest* counterexample. This is not a termination-density result.

For the remaining k=2 exit write y=A(z)=(3^(r+1)u-1)/2. If y=5 mod8, the rail quotient gives Q(y)<=(y-1)/4=(3^(r+1)u-3)/8. For 1<=r<=4, (2^(r+4)-3^(r+1))u>5, so Q(y)<n. This proves a further exact finite descent/reduction certificate. For each of these four r, y=5 mod8 is equivalent to 3^(r+1)u=11 mod16 and implies the k=2 exit condition. It specifies one class of n modulo 2^(r+5), disjoint for distinct r and disjoint from the previous excluded classes. Their total ordinary density is 15/512, or 15/256 among odds. Together the explicitly counted classes exclude 207/256 of odd integers from being the *smallest* counterexample; only 49/256 remain under these particular necessary conditions. Counts are not new record claims, nor upper bounds on the density of all nonterminating seeds. Other known descent and modular restrictions may exclude more.

Example n=7: 7->11->17->13, then Q(13)=3, with A(13)=A(3)=5. For 15 the high-exit criterion instead supplies smaller partner 7. These are two distinct ways to justify reduction. No assumption about eventual termination in deriving the equivalences. The proof of a global claim would require every remaining seed to admit a valid finite reduction or an alternate argument.

## DG-90 — boundary and next target (OPEN)

The author's factor exchange is exact, and full suffix peeling exposes a quotient on which all rail-pruning events descend. The previous pair mechanism resolves the high-exit class of potential least counterexamples by reversing which neighbor is smaller. The remaining obstruction is a reference-exit growth seed avoiding enough cumulative quotient descent to fall below its initial state, possibly with a nontrivial cycle. Arbitrarily long growth runs remain possible on the actual map (DG-75). No global monotonicity of C is claimed: C(7)=11>7; a large state can grow through many successive unpruned growth events. Changing the additive unit changes the distinguished cycle and the exact suffix/guard identities, so these reductions cannot be imported from general affine geometry alone. Next: keep the actual root index erased by Q as a marked clock cost and constrain the residual reference-exit grammar using real height, paired-rail phase and normalized debt of DG-74/78. This is a proposed proof obligation, not an estimate already established.

## Validation

Executed factor_swap_probe.mjs in JS BigInt: 65,536 odd inputs through 131071, 65,536 full suffix and quotient comparisons each, 32,768 direct swap checks, 65,536 unit commutation identities, 16,384 high-exit upper-pair coalescences, 14,336 short high-exit direct reductions, 3,840 additional reference-exit reductions (2048,1024,512,256 at r=1,2,3,4). The finite residue counts match the derived densities at this aperture. 2,048 finite trajectory replays of Q A=C Q on odd seeds through 4095, 56,299 checks, all reached reduced root within the explicit finite cap; largest observed reduced first-hit length 86. No extrapolation of this finite result to universal Collatz.
Separate Python replay actually executed: base-four string suffix extraction rather than numerical peeling, canonical root computed directly from endpoint and gap parity rather than iterative removal. 32,768 suffix comparisons, 32,768 quotient comparisons, 8,192 high-exit pair replays, 1,920 extra reductions, 24,414 semiconjugacy transitions on seeds through 2047. The committed Python fixture adds a finite replay cap to that executed loop (observed execution completed normally). Same authoring model, independent implementations, not independent human certification. No full root/provenance/observer/ordinal/Lean suite or hosted CI verified. Additive draft only, no main/core/canonical ledger edits, merge or release.
