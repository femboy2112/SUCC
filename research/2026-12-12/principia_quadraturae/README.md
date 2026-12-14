# PRINCIPIA QUADRATURAE — arithmetic square, Oily finite parts and the anchored CUCC carrier

**Research draft, 2026-12-12.** Author's cues: "analytic math is just (arithmetic)^2 semantically"; the golden ratio is a geometry of relations of realized carrier points, whereas Euler–Mascheroni and the continuum concern what could be; keep developing SUCC × FUCC ~ CUCC. This is a scoped mathematical steelman, not an assertion that every analytic object is a square or that mathematics establishes an ontology of physical reality. The common source remains fixed. The positive-integer Collatz map, literal additive unit, chronology, and all original BBP source data remain unchanged.

## Provenance and scope

The preceding DIAGONALIS draft #900 was observed closed, and its final OILY_GEOMETRIC_CHARGE.md was verified on main at c856e376f5df297aa961849280fb90b530fd8ecf (same blob 01ea31338dcab99fc28533831a0c1b911049f26f as predecessor db75b485f93cdfc3fb37ec9ff17cf563fc779ca4). This continuation is a new non-main research branch from that pinned main, not a reopening or rewriting of #900. Read AGENTS.md on both references. Direct donors: DIAGONALIS DG-128–134 (CYCLOTOMIC_DECODER_RINGS.md), DG-135–142 (CYCLIC_FORCING_OBSTRUCTION.md), DG-143–148 (OILY_GEOMETRIC_CHARGE.md); CONIUNCTIONIS and SOCIETATIS as inherited there. Earlier Oily provenance #365 fixes lambda=phi^-1, Omega=lambda-gamma; #368 PASCAL_GOLDEN_HARMONIC.md and #381 RESEARCH.md provide the earlier golden/harmonic and opposing-observer calibrations. No priority claim for elementary Fibonacci, Gram, discriminant-group, harmonic, Abel or matrix identities. The classical zeta Laurent expansion and Stieltjes limit are recorded in NIST DLMF 25.2.4–5 (https://dlmf.nist.gov/25.2); harmonic asymptotic in DLMF 2.10.8 (https://dlmf.nist.gov/2.10); psi(1)=-gamma in DLMF 5.4.12 (https://dlmf.nist.gov/5.4). These entries were checked in this round. No physical quantum/Einstein identification, universal Collatz, pi normality or RH claim.

## QD-01 — a typed arithmetic-square construction (PROVED LOCAL)

Let M be any nonsingular p-by-p integer matrix; in the periodic Collatz application its rows implement 2 x_(i+1)-3^e_i x_i=e_i, cyclically, with the actual binary word e. Define H=M^T M and f=M^T e. Over the real Euclidean chart H is positive definite, x=H^-1 f=M^-1 e, and
||M z-e||²=(z-x)^T H(z-x).
This follows by expansion, without a stochastic or dynamical assumption. The minimizer over R^p or Q^p is always the decoded rational state, even for a fractional cycle. The integer minimization has zero residual iff x is integral. On integer z the residual is integral and its squared norm is at least one when no integral solution exists; existence of a minimum follows from positive definiteness and discrete sublevel sets. For a specified positive primitive Collatz word, this is an exact integer-compatibility test, not a way to infer that the residual is nonzero at every other word.

The literal cyclic determinant is det M=(-1)^(p-1)(2^p-3^s), s=sum e; call Delta=2^p-3^s and D=|Delta|. Then det H=D². SUCC supplies the actual marked affine equations, FUCC the declared reciprocal or adjoint computation, and CUCC the joint source-preserving form and its dual pairings. The particular transpose here is with respect to counting inner products and common ordered coordinates. In arbitrary observation metrics a different adjoint must be declared. Do not identify the abstract adjoint with an independently realized physical inverse.

## QD-02 — exact discriminant pairing and a maximal isotropic arithmetic sector (PROVED LOCAL)

Set A=Z^p/H Z^p. This is finite of size D². Define b([a],[c])=a^T H^-1 c mod Z, a symmetric perfect pairing into Q/Z. Well-definedness follows because changing either representative by H times an integer changes the value by an integer. If b([a],[c])=0 for every integer c then H^-1 a is integral by the standard coordinate probes, hence [a]=0. This proves nondegeneracy and, by the equal cardinalities of a finite abelian group and its character dual, perfectness.

There is an exact sequence
0 -> Z^p/M Z^p --M^T--> A -> Z^p/M^T Z^p -> 0.
The first map is well-defined and injective because M^T is nonsingular; the last is reduction modulo M^T Z^p, and its kernel is L=M^T Z^p/H Z^p. Its order is D. For integers u,v,
(M^T u)^T H^-1 (M^T v)=u^T v.
Thus L is isotropic for the pairing and equals its annihilator L^perp: it is contained there, and perfectness gives |L^perp|=D²/D=D. No self-pairing, or even all pairings restricted to the source-lifted subgroup, detects its nonzero classes. In particular f^T H^-1 f=||e||²=s for the actual binary forcing, whether or not x is integral.

The ordinary obstruction [e] in coker M embeds as [f] in L, retaining its exact order q. A coordinate basis probe E_j (not the jth parity bit) measures b([E_j],[f])=x_j mod Z. For a genuine rational periodic Collatz word every x_j has common reduced denominator q=D/gcd(D,B_w), by DG-129/131. Therefore a SINGLE marked coordinate probe has exact order q and detects nonintegrality iff q>1. More generally the lcm of the orders of all such probes gives the denominator for any M,e. Difference probes E_i-E_j give geometric displacement charges; their joint lcm on a partition is Q_P of DG-145. These are prescribed cross-pairings, not independent statistical experiments. The full quotient A/L pairs perfectly with L. In this precise sense the quadratic carrier has a reciprocal source sector and a complementary detector sector. It need not be a direct product, and its order, pairing and source label are distinct pieces of data.

Hostile control: same Delta=119 and s=2 for chronological words 0000011 and 0000101. Both have equal det H and equal forcing self-pairing 2, yet q=119 versus 17. This already disproves sufficiency of determinant and self-action for recovering arithmetic realizability. For a source-free example, the two real systems M and -M have the same H; the signed source must be transported as well, not inferred from H. No claim that all possible mathematical truths are encoded by this form.

## QD-03 — chronology controls the gluing of the two cyclic obstruction groups (PROVED LOCAL)

For the Collatz cyclic M, coker M and coker M^T are cyclic of order D, by the odd and power-of-two minors argument in DG-129. Consequently A is generated by at most two elements, by the exact sequence QD-02. Its invariant factors, omitting trivial factors, have the form g,D²/g with g|D. For p=1 use g=1 (D=1 here); for p>=2, g is the gcd of the entries of adj H, i.e. the (p-1)st determinantal divisor. The invariant-factor statement follows since at most two factors exceed one, their product is D² and the smaller divides the larger.

Put C=Delta M^-1, an integral matrix (a signed adjugate); its row 0 consists of the exact chronological coefficients c_j=2^j 3^sum_(l>j)e_l. This follows by substituting a general right-hand side into the finite affine recurrence and imposing the period. The equation M C=Delta I gives C_(i+1),j = 3^e_i 2^-1 C_i,j mod D, where 2 is a unit. Thus modulo D every row of C is a unit multiple of row 0. Since adj H=C C^T, each entry is a unit multiple of sum c_j² mod D, and the (0,0) entry is exactly that sum. As g|D, this proves the exact formula
g=gcd(D,sum_j c_j²).
Hence
A ~= Z/gZ direct sum Z/(D²/g)Z
with trivial factors omitted. The exact sequence need not split: g=1 makes A cyclic of order D², while g=D yields two equal factors as abstract groups. This is the group structure, not a classification of the full discriminant pairing or of extensions with additional source marks.

Exact fixtures (word; D; q; g; D²/g):
00011011;175;35;5;6125
00101101;175;25;25;1225
00110101;175;175;7;4375
0000011;119;119;1;14161
0000101;119;17;1;14161.
Thus quadratic gluing can distinguish same-count words, but even a gluing invariant cannot substitute for the actual forcing class. No nontrivial integer cycle excluded by gluing alone.

## QD-04 — Oily harmonic completion is an exact squared-return determinant (PROVED LOCAL)

Use DG-143's actual block fractional-part clock of order h=ord_q(YX^-1), h=1 for q=1. Its h distinct states form one cyclic permutation U_h, not the full Collatz orbit or its chronological cyclotomic conductor. Tr U_h^d=h times the indicator h|d. With z in (0,1), L_h(z)=(I-zU_h)^*(I-zU_h). Its determinant is (1-z^h)^2, because the eigenvalues of U_h are the h-th roots of unity. At z=1 the nonzero eigenvalues of L_h(1) are 4 sin²(pi j/h), j=1,...,h-1; the empty product is 1 for h=1. The pseudodeterminant is h²: the product of (1-zeta_h^j) over nontrivial roots equals h, by evaluating (t^h-1)/(t-1) at t=1, and take squared modulus. Equivalently remove the constant mode of L_h(z) and take z to1.

The same clock admits a hard chronological and exponentially weighted analytic readout:
A_N=sum_(d<=N) Tr U_h^d/d=H_floor(N/h);
B_N=sum_(d>=1) exp(-d/N)Tr U_h^d/d=-log(1-exp(-h/N))=-1/2 log det L_h(exp(-1/N)).
The power series for -log(1-z) converges absolutely here. At fixed h, A_N-B_N -> gamma. More explicitly, with x=h/N<=1 and m=floor(N/h)>=1,
A_N-B_N-gamma=(H_m-log m-gamma)+log(mx)+log((1-exp(-x))/x).
The first term lies between 0 and 1/(2m); the second between -log(1+1/m) and 0; the third between -x/2 and 0 by the identity exp(-x/2)sinh(x/2)/(x/2) and the inequality 1-exp(-x)<=x. This proves an explicit uniform matched-resolution error at most log(1+1/m)+x/2, or 1/(2m) on the other side. At cofinal N=hm the second term vanishes and the standard harmonic expansion plus the Taylor expansion of the third gives
A_(hm)-B_(hm)=gamma-1/(24m²)+O(m^-4).
No uniform limit when h/N is not small is implied. At N=h the comparison is 1+log(1-e^-1), not gamma.

For Re s>1 the convergent Dirichlet trace is Z_h(s)=h^(1-s) zeta(s). NIST DLMF 25.2.4–5 gives the Laurent finite part gamma-log h at1. Thus the same inherited Oily constant is
Omega_h=lambda-FP_(s=1) Z_h(s)=lambda-gamma+log h
=lambda-gamma+1/2 log det' L_h(1).
Euler–Mascheroni is a regularized response of these matched cutoff procedures, NOT an eigenvalue of U_h. The determinant square is a precise interpretation of the author's idea of pairing arithmetic directions; it is not a universal definition of analysis. The return order h does not specify q, and h=1 can occur for nonintegral cycles. DG-148's q=55,h=1 fixture remains a decisive control.

## QD-05 — golden realized geometry, matched continuum, and an explicit coupling (PROVED LOCAL)

Take the elementary integer shear S=[[1,1],[0,1]] on Z² (det1). Its Euclidean Gram A=S^T S=[[1,1],[1,2]] has determinant1, eigenvalues phi² and phi^-2, with positive expanding eigenvector (lambda,1), lambda=phi^-1. Its integer point configurations are A^m(1,0)=(F_(2m-1),F_(2m)) for m>=1 by the Fibonacci recurrence. Put r_m=F_(2m-1)/F_(2m). Binet's formula gives
r_m-lambda=sqrt(5) lambda^(4m)/(1-lambda^(4m)).
This is a concrete relational geometry of exact discrete points and its projective limit. The choice of primitive shear and Euclidean metric is explicit, not derived from all arithmetic or physical reality.

Using F=F_(2m), choose the cofinal native return aperture N=h F. Then a finite golden/hard-clock normalization is
Omega_(m,h)=r_m+log(h F)-H_F,
Omega_(m,h)-(Omega+log h)=(r_m-lambda)-(H_F-log F-gamma).
The absolute error is bounded by sqrt(5)lambda^(4m)/(1-lambda^(4m))+1/(2F). The analytic paired comparison r_m-[A_(hF)-B_(hF)] converges to Omega itself. The exact h cancellation in that second comparison is a calibration, not erasure of the distinct log h defect in the first.

A separate declared continuum reference makes the Gamma term operational. Let E have Exp(1) density e^-t on t>0 and define the discrete return index K_epsilon=ceil(E/epsilon), epsilon>0. Its distribution is geometric on positive integers with mass (1-e^-epsilon)e^(-epsilon(k-1)), supported on the allowed arithmetic return strides h k. Rescale them by epsilon, Y_epsilon=h epsilon K_epsilon. On this coupling, hE<=Y_epsilon<h(E+epsilon) almost surely. Its Laplace transform for real s>=0 is
E exp(-s Y_epsilon)=(1-e^-epsilon)e^(-s h epsilon)/(1-e^(-(1+s h)epsilon)) -> 1/(1+s h).
The limiting Mellin transform is E[(hE)^z]=h^z Gamma(1+z), Re z>-1. In particular the derivative of its log at z=0 is log h-gamma, by psi(1)=-gamma (DLMF 5.4.12). Also
0<=E log Y_epsilon-(log h-gamma)<=epsilon[2 log2+log(1/epsilon)+e^-1], 0<epsilon<=1.
Proof: bound the difference by integral e^-t log(1+epsilon/t) dt, split at epsilon and1, and use integral_0^epsilon log(1+epsilon/t)dt=2epsilon log2 and log(1+u)<=u elsewhere. This proves the convergence without interchanging an uncontrolled infinite log moment. Thus
lambda+E log(hE)=Omega+log h
=lambda+(d/dz) log[Gamma(1+z)(det' L_h)^(z/2)] at z=0.
This is a precise selected reference law on the return lattice, not a stochastic assertion about actual Collatz or BBP digits. It transfers the golden/harmonic convention to an analytic Mellin completion, with all clocks and normalization marks retained. Replacing the exponential reference by a different scaled distribution changes its log moment. A shear mutant S_c=[[1,c],[0,1]] has Gram trace c²+2, determinant1; for c=2 the expanding eigenvalue is 3+2 sqrt2 rather than phi². The geometry is source/model dependent. Neither gamma nor lambda is asserted to be a uniquely forced scalar of the full SUCC carrier.

## QD-06 — squared displacement energy forces a period-dependent geometric charge (PROVED LOCAL)

Return to the literal equal-count block decoder DG-138: r>=2 blocks of common length ell and odd count k, X=2^ell>Y=3^k, b_i the literal signal, x_i the actual periodic boundary states. Suppose the r boundary states are pairwise distinct (automatic for a primitive word sampled at distinct block boundaries). Let Q be the least common denominator of displacements x_i-x_0, R=max b_i-min b_i, and Var the uniform variance. Write delta_i=x_(i+1)-x_i. Expanding the quadratic square and using cyclic shift gives
Var(b)=(X-Y)² Var(x)+(XY/r) sum_i delta_i².
Equivalently the centered block operator X U-Y I has Gram (X-Y)² I+XY(2I-U-U^*) in the uniform metric. Thus a pairwise quadratic real observable carries an exact arithmetic lattice constraint.

The Q-scaled boundary states are integer translates with distinct values. Their pairwise squared differences are at least those of the ordered integers 0,...,r-1, giving Q² Var(x)>= (r²-1)/12. The cyclic tour of these scaled points covers their diameter in both directions, so sum Q|delta_i|>=2(r-1). Each Q|delta_i| is a positive integer, and n²>=3n-2 for n>=1. Hence Q² sum delta_i²>=4r-6. This is sharp on a consecutive set by visiting alternate increasing integers and returning along the remaining decreasing integers; all jumps are 1 or2. It follows that
Q² Var(b)>=(X-Y)²(r²-1)/12+XY(4r-6)/r.
Since Var(b)<=R²/4 (from (b-min b)(max b-b)>=0 and completing the square around the mean),
Q² R²>=(X-Y)²(r²-1)/3+4XY(4r-6)/r.
An additional linear bound follows by taking the incoming edges to the largest and smallest boundary states: b_in,max>=(X-Y)x_max+Y/Q, b_in,min<=(X-Y)x_min-Y/Q. Since Q(x_max-x_min)>=r-1,
Q R>=(X-Y)(r-1)+2Y.
At r=2 this is exactly DG-139's X+Y bound; for r>2 it grows with the number of distinct states. It is an exclusion for any periodic word with the specified block structure whose signal range violates this requirement at Q=1. It is stronger than the earlier length-independent bound in that domain, not a universal cycle exclusion.

Exact held-out word 110000|110000|000011: X=64,Y=9, b=(5,5,80), R=75 >=73, so DG-139's raw spread threshold alone does not exclude Q=1. The new linear bound requires R>=128 if Q=1; contradiction. Actual boundary states (66193,13393,5968)/52283, permanent q=52283 and Q=4753. This is a concrete improved discriminator, not a novel counterexample to Collatz. The finite sweep through period12 found no further fixture satisfying this particular strict improvement; the explicit longer fixture is reported separately.

## QD-07 — weighted arithmetic square with unequal block counts and lengths (PROVED LOCAL)

For a cyclic partition with possibly unequal blocks, require each X_i=2^ell_i>Y_i=3^k_i. Define c_i=b_i/(X_i-Y_i), rho_i=Y_i/(X_i-Y_i)>0 and eta_i=1/rho_i. The actual boundary equation becomes
c_i=x_(i+1)+rho_i delta_i.
Let W=sum eta_i, mu=sum eta_i x_(i+1)/W. Since sum delta_i=0, mu is also the weighted mean of c_i. Squaring yields the exact identity
sum eta_i(c_i-mu)²
=sum eta_i(x_(i+1)-mu)²+sum (1+rho_i) delta_i²,
using sum 2(x_(i+1)-mu)delta_i=sum delta_i². This is a weighted positive quadratic relation with the chronology and its variable coefficients retained. It avoids assuming a common divisor of total length and odd count.

For distinct boundary states and charge Q, the integer spacing argument of QD-06 gives
Q² sum eta_i(c_i-mu)² >= eta_min r(r²-1)/12+(1+rho_min)(4r-6).
By weighted Popoviciu, with R_c=max c_i-min c_i,
Q² W R_c² >= 4[eta_min r(r²-1)/12+(1+rho_min)(4r-6)].
Also Q R_c>=r-1+2rho_min by the incoming extrema. The bounds concern a partition with r>=2, not arbitrary expanding subblocks.

There is always a constructive partition into contractive blocks for a word with positive total determinant: let P_j=2^j/3^sum_(i<j)e_i, choose a rotation starting at the unique largest P_j for 0<=j<p. Extend P_(j+p)=P_p P_j, where P_p>1. Every preceding prefix product in the rotated period is strictly smaller than its ending product; equivalently every suffix of the rotated word has ratio >1. Greedily close the first prefix of the remaining word whose ratio exceeds1; because each remaining suffix has ratio >1, the partition ends exactly at the period boundary. Every block closes with an even event (factor2), and its preceding partial ratio is <=1; hence each block has 1<X_i/Y_i<=2, rho_i>=1. All comparisons can be made with integers; no log rounding. This yields r with 2^r>=2^p/3^s. It may yield r=1, and the resulting c_i may have very large spread. No conclusion that every positive primitive cyclic word violates one of the bounds. The separate aperiodic gate remains open.

## QD-08 — finite closure for an unrestricted number of repetitions of a bounded block palette (PROVED LOCAL / COMPUTATION)

Fix ell>=1, k>=1, X=2^ell>Y=3^k. All length-ell, weight-k blocks have integer signals in [b_min,b_max] with b_min=3^k-2^k and b_max=2^(ell-k)b_min, by DG-135. Any positive integral periodic word assembled from such blocks has every boundary state in the finite interval
ceil(b_min/(X-Y)) <= x_i <= floor(b_max/(X-Y)).
Indeed at a maximum, x_max=(Y/X)x_prev+b/X <= (Y/X)x_max+b_max/X; similarly at a minimum. Thus to exclude all periodic words in this entire grammar, regardless of block count r, construct the partial deterministic graph on the positive integers in this interval: retain edge n->T^ell(n) only if its actual ell-bit word has weight k and the result is in the interval. Any candidate cycle must be a directed cycle in this finite graph, and any such directed cycle gives a lawful periodic history. The primitive period of the boundary map may differ from the literal shortened period. This is a uniform-in-r certificate algorithm for each fixed palette, no assumption of universal termination, no bound on unbounded ell.

Exact exhaustive test ell=1..40, 1<=k<ell and X>Y: 497 palettes, total 606664 interval candidates (counting repeated integers across palettes), 38841 retained edges. The directed cycle search found 40 cycles of the boundary maps; every cycle consists only of states in {1,2}. These are the two fixed boundary nodes for each even ell with the matching k=ell/2, not forty distinct Collatz cycles. The k=0 case cannot have a positive periodic orbit because all steps halve; k=ell has negative determinant. This is a computer-verified sublanguage exclusion for all block counts at these specified block lengths; it does NOT improve the established computational verification range for individual positive seeds, nor does it cover all arbitrary variable-weight periodic words. No assertion of new literature priority. Abstract countercontrol: with X=5,Y=2, states 0,2,3,1, choose signals 10,11,-1,-2; the equations and energy bounds hold for an integral four-cycle. A common translation makes states positive and shifts all b by (X-Y) times that translation, preserving the spread; this shows the general affine-square argument alone cannot rule out integer cycles. Literal Collatz guards and signals matter.

## QD-09 — verdict, proof obligations and receipts

**Disclosed within scope:** quadratic decoder, perfect discriminant pairing and isotropic source subgroup, chronology-dependent gluing invariant, exact hard/Abel/Mellin/Oily finite part, golden shear and explicitly calibrated continuum limit, uniform and variable contractive block quadratic charge bounds, finite palette closure algorithm. The finite palette census is computed within its complete finite domain. **Refuted:** determinant/self-energy alone identifies the integer source; every coarse geometric return period determines permanent charge; every primitive relation forces the golden ratio; arbitrary contracting affine cycle graphs are necessarily acyclic. **Conjectured/research direction:** an exact source-conditioned comparison of the realized Collatz forcing with the full dual arithmetic carrier gives a uniform nonzero obstruction for every nontrivial positive periodic word. The current results do not prove that claim. **Open:** source-specific forcing-class nonvanishing at unbounded periods; the distinct aperiodic/escape problem; any transfer to selected BBP cancellation, pi normality, RH or physical EHHS. The geometry of "what is" and "what could be" is a typed interpretation of these models, not an ontological theorem.

Next decisive probe: derive a source-specific uniform bound on the possible literal block fixed-point centers c_i for a hypothetical positive primitive integer cycle, strong enough to violate QD-07's lower bound, OR construct explicit legal fractional residual families evading those bounds. The decoder's dual phase detects nonintegrality when present; a theorem is still needed that the nontrivial positive integer case cannot occur. Avoid replacing this with reference-ensemble typicality. Investigate whether the marked pairing and weighted energy can be transported through the true pentadic gate sequence with exact width and source anchors, and whether variable partitions/refinement supply a compatible global inequality. Aperiodic proof remains independent.

### Executed validation, exact scope and repository status

Local commands actually run in /mnt/data/succ_quadraturae:
- python quadratic_probe.py (exact Fraction Gauss–Jordan inversion, direct cyclic replay and boundary tests): 510 quadratic matrices, 7172 anchored/self pairings, 40 exact cycle Laplacian cofactor checks, 8190 binary words through period12, 1338 equal-block bound checks, 42594 unequal-block spread tests, 7 exact minimal-travel enumeration checks through r=8. Explicit period18 holdout Q=4753 and abstract affine control passed. The finite period<=12 sweep had zero examples counted in its strict-improvement counter; the longer fixture was tested separately. Original local probe.py had one fewer blank line than the previously committed file; added that blank line and reran the exact remote-matching quadratic_probe.py, Git blob 62e0ba1899a25acfc628486c0c61329cfc20c032. Raw quadratic_receipt.json retained.
- python anchored_square_probe.py (independent explicit cyclic inverse numerator matrix, adjugate gcd, actual cycle replay and direct weighted forms): 2046 gluing checks through p=10, 18434 marked coordinate checks, 169978 isotropic generator-pair checks, 8279 weighted partitions, 1635 constructive greedy partition tests, 100 exact Fibonacci/Gram iterates, complete 497-palette finite graph as above. Local executed and remote verified blob 5b9f538d4501e941dda6fc97184e9a6d7b3fa353. Raw anchored_receipt.json retained.
These are separate exact implementations for overlapping identities, not independent human referees. The analytic cutoff and Mellin bounds above are proved directly (no claimed numeric floating experiment). No full checkout/root/provenance/observer/ordinal/Lean test run or hosted CI success claimed. All new files are additive on the new draft branch; no main, core, archival, canonical ledger or workflow changes, merge, release or manual workflow dispatch.
