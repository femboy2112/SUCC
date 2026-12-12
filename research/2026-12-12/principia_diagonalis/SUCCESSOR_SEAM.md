# DIAGONALIS — successor seam and the ternary odometer

Author cue: "And the link to 3 is that its both succ(2) and inverse_succ(2²)." Additive continuation of DG-32–37 (SPIRAL_CLOSURE.md), DG-26–31 (FUCC_ARITHMETIC_SPIRAL.md), pinned predecessor 7d59d47ce8633d2210e32c3aa623a55960f384f9, draft PR #900. S denotes the primitive successor x->x+1 (not the shortened Collatz map T). The inverse successor is x->x-1 in the appropriate domain. No assertion that an algebraic identity proves universal Collatz termination, pi normality or physical dynamics.

## DG-38 — successor seam and base-four repunit rail (PROVED LOCAL)

The two hypotheses of DG-34 selecting a=q+1 and a=q²-1 become a=S(q)=S^{-1}(q²). Since q²-q-2=(q-2)(q+1), q=2 is the unique positive integer satisfying this equality, and a=3. This is the author's exact successor-predecessor reformulation of the existing parameter characterization, not an independent proof of its hypotheses. In particular 3=2+1=4-1, so 4=1+3 and 2=-1 mod 3. These explain the two-clock return of 2^k mod 3 and the elementary lifting law v3(4^t-1)=1+v3(t) of DG-27.

For the genuine affine rail R(x)=4x+1, write L(t)=(4^t-1)/3 for nonnegative integers t. Then
R^t(x)=x+(3x+1)L(t)=-1/3+4^t(x+1/3),
3R^t(x)+1=4^t(3x+1).
For t>=1, L(t) is the base-4 repunit of length t (binary alternating 1 and 0, starting and ending with 1). It is an odd predecessor of 1 under the accelerated odd-return map. For t>=2, its first hit of 1 takes exactly 2t shortened Collatz clocks: the odd step produces 2^(2t-1), then repeated halvings reach 1. At t=1 the seed is already 1, first-hit time zero; the marked odd-return loop nevertheless has two clocks. At t=0 the seed is zero, outside the positive odd domain. This is an explicit unbounded family of terminating seeds, not coverage of all positive integers.

## DG-39 — simultaneous local dynamics (PROVED LOCAL)

For t,u nonnegative integers, t!=u, v3(L(t)-L(u))=v3(t-u), by DG-27 (factor out 4^min(t,u) and use the elementary lifting identity). In particular for every r>=1, L(t), t=0,...,3^r-1, gives each residue modulo 3^r exactly once. The maps on successive apertures are compatible, so L extends uniquely to a bijective isometry of Z_3. Its group law follows by expanding 4^(t+u)=(1+3L(t))(1+3L(u)):
L(t+u)=L(t)+L(u)+3L(t)L(u).
Continuity extends this identity to Z_3. Equivalently x op y=x+y+3xy is an abelian group law on Z_3 with identity zero and inverse -x/(1+3x); x->1+3x identifies it with the multiplicative principal units 1+3Z_3.

For any x in Z_3, H_x(t)=x+(3x+1)L(t) is a bijective isometry, since 3x+1 is a unit. It obeys H_x(t+1)=R(H_x(t)). Thus the actual affine map R:Z_3->Z_3 is conjugate to translation by one on Z_3, an odometer. It has exact period 3^r at every finite residue aperture, for every starting point. It preserves normalized additive Haar measure (multiplication by 4 is a unit, translation by 1 preserves Haar) and is uniquely ergodic: each finite cylinder has frequency 3^(-r), with empirical discrepancy at most 1/N for a single residue over N iterates; any invariant probability must assign equal mass to the members of each finite cycle. Finite cylinder functions approximate continuous functions uniformly, proving the asserted equidistribution. This is exact along R's actual rail, not a reference random ensemble.

On Z_2 the same affine map is a strict contraction, |R(x)-R(y)|_2=|x-y|_2/4. It has unique fixed point -1/3, and R^t(x) tends to that point for every x in Z_2. On the ordinary real line it is expansive and R^t(x) tends to +infinity for x>-1/3. For integer x, all three statements concern evaluations of the same rational sequence. They do not make the full positive Collatz forward dynamics a ternary odometer.

## DG-40 — exact recurrence, spectrum and hexadecimal decimation (PROVED LOCAL)

For integer x and r>=0 put t=3^r. Then
v3(R^t(x)-x)=r,
v2(3R^t(x)+1)=2*3^r+v2(3x+1).
The first follows since R^t(x)-x=(3x+1)L(t), 3x+1 a 3-adic unit. The second follows from the exact signal scaling. Thus at each ternary return depth r the same integer orbit has achieved an additional 2*3^r binary digits of proximity to -1/3 (the denominator 3 is a 2-adic unit). For x>=0 its real distance from that center has grown by 4^(3^r).

At a fixed ternary aperture r and a marked x, define theta(z)=H_x^{-1}(z) mod 3^r. The character psi(z)=exp(2 pi i h theta(z)/3^r) satisfies psi(R z)=exp(2 pi i h/3^r) psi(z). These are transported phases with a declared origin and orientation. The Koopman eigenfunctions from all finite apertures span the cylinder functions and hence a dense subspace in L²(Haar). Therefore the odometer has pure point spectrum; for h nonzero mod 3^r its correlation with its t-step translate has modulus one, despite equidistribution. It is not mixing. No claim of physical interference or probabilistic independence.

R²(x)=16x+5, the exact affine two-rail-step map. It remains a cyclic permutation of every ternary aperture: in H_x coordinates it adds 2, which is coprime to 3^r. Thus the hexadecimal radix step in this inverse-rail model is conjugate to two ternary odometer ticks and preserves the same uniform residue frequencies. The translation 5 is forced by R's affine composition, not a free fit. Also 16-1=3*5, so the principal unit 16 is another topological generator of 1+3Z_3. This is an exact relation with the scale 16, not an intertwiner with the original BBP forced carrier or its chronology. DG-02/03 still require the actual four pole residues, tail, zero and source marks.

## DG-41 — joint limit and hostile control (PROVED LOCAL)

For an authenticated positive odd inverse rail x_t=R^t(x_0) with common odd endpoint y coprime to 3 and initial gap k0, DG-28 gives C_read(x_t)=1/2+2^(-k0)4^(-t) C_read(y) for the real chronological parity readout. Thus C_read(x_t) tends to 1/2. On Z_3 the same x_t is equidistributed by DG-39. Consequently its empirical joint law in Z_3 x [0,1] converges weakly to Haar_Z3 tensor delta_(1/2). Proof: replace the second coordinate by 1/2 in every continuous test function, using uniform continuity on the compact product and Cesaro of the vanishing error, then apply the odometer equidistribution to the first coordinate. The same limit holds on the decimated rail x_(2t).

In particular perfect ternary residue equidistribution, even with the literal 3x+1 affine inverse rail, is compatible with a totally non-Haar real CUCC readout. This provides an actual-source inverse-rail countermodel to inferring normality from complementary-place uniformity alone; it is not a claim about the selected forward BBP orbit. The needed additional constraint concerns chronological transitions between marked rails. Separately T_(3,5) has the mutant rail 4x+5, still a ternary odometer because 3x+5 is a 3-adic unit, and has a positive odd fixed point 5 under the accelerated map. Thus local spectral/odometer structure does not imply global termination; the fixed-coordinate successor closure and actual legality remain essential, but still do not imply the conjecture.

## Validation and boundary

Executed successor_seam_probe.mjs before committing: 98 full-period controls for R and R² at seven ternary depths (1..7) from seven signed integer seeds; 22,953 exact residue visits for each map, 42 exact ternary return/binary depth comparisons, 707 repunit/signal scaling checks, 1,089 finite group-law comparisons, and 63 first-hit clock replays of positive repunits (root convention checked separately). All passed. These finite regressions are not independent human verification; the universal scoped statements have explicit proofs above. No root/provenance/observer/ordinal/Lean tests or hosted CI verified. No main, core or ledger edits, merge or release.

OPEN: find a source-authenticated mixed-place transport between the BBP selected chronology and the inter-rail transitions of the positive-integer Collatz tree. Uniformity of a single ternary rail is not that transport. No proof of pi normality, Collatz, RH or physical spacetime.