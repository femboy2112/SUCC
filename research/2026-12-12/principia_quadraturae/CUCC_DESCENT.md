# PRINCIPIA DESCENSUS CUCC — original-carrier cross-grade descent

**Research draft, additive continuation of QUADRATURAE QD-22–28.** Author cue: "collatz by CUCC descent". Use the actual subset/superset carrier and source-lowering physical cospans, not a completion of the carrier. All arithmetic below uses shortened T(n)=n/2 if even, (3n+1)/2 if odd on positive integers (zero only as a parity-cylinder reference). C denotes the accelerated odd map only where explicitly stated. The global Collatz conjecture remains OPEN.

## Provenance and source cut

Active draft PR #915, predecessor f6e35b416e2d5037c2daa5154d5a2ebc499f8cf1; AGENTS.md read there. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408, read docs/COLLATZ_FRONTIER.md (sufficient lane, record-time obstruction, ternary valuation delay theorem) and read-only DIAGONALIS WAVEFRONT_FELLOWSHIP.md DG-101–104. No merge of main or sibling branches. QD-22–28 (ORIGINAL_CARRIER_CONES.md) retains actual reachability polars, balanced carry maxima, prefix/ternary marks and the two-clock cocycle. Earlier same-slope lower-source criterion: July 28 sibling collatz source-locked common-future program, pinned 9fc94e742ca86c463beb71b9119d8687cf809bd1, research/aletheia_source_locked_cofinality_ten_round_2026_07_28/COMMON_FUTURE_AND_CARRY_SPECTRUM.md (read previous round). This packet replaces the one-forward-port / same-slope search by complete intersections of two marked integer source rays, and constructs a finite bounded-cost inverse-port cover. Earlier Monks arithmetic-progression sufficiency is credited by FOLIORUM FO-01–04 and main; neither sparse sufficient sets nor density-one finite stopping arguments are claimed as new in the literature.

Latest PR inventory checked; FIBONACCII RECURSIVA #916, ACTIONIS #912, CURVATURAE #914, DAEMONIS #911, CYCLOTRONIS #907, FOLIORUM #903 and ACTIVATIONIS FOLIORUM #904 inspected by current PR descriptions and the already recovered source packets. The donor used load-bearing here is the FOLIORUM inverse-guard and same-lane reduction integrated on main, together with DIAGONALIS's exact consumed-bit/ternary-remainder compiler, and QD-24/26's marks and relative grade. The separate golden address tree and arithmetic-action results are not silently identified with Collatz reachability. No physical ER=EPR, RH, pi normality, quantum computation advantage, or academic priority claim.

## CD-01 — actual source lowering and the two marked source rays (PROVED LOCAL)

Use L={12j+3:j>=0}, already sufficient by FO-02. A finite descent certificate for n in L is a positive z in L strictly smaller than n and two literal words u,v with T^p(n)=T^l(z). Counts can differ. By strong induction on L, coverage of every n>3 plus the explicit certificate for 3 proves Collatz; conversely if Collatz holds each n>3 admits a common future with 3. This is an induction target, not a proof of coverage.

For any shortened binary word u of length p>=2 with first two bits 11, put X=2^p,G=3^s where s is the number of odd events, and B_u=sum_(i<p)e_i 2^i 3^sum_(j>i)e_j. The unique source residue r in [0,X) satisfies G r+B_u=0 mod X. It is 3 mod4 and positive. By DG-108/QD-23, z_u=(G r+B_u)/X=T^p(r) is in [0,G). All sources n=r+X h with h>=0 realize the literal word and endpoint z_u+G h. Let h0=[-r X^-1]_3. All and only sources of this word in L are
    N_u(k)=n_u+3X k,       Y_u(k)=y_u+3G k, k>=0,
    n_u=r+X h0,           y_u=z_u+G h0.
Indeed the first two odd bits fix residue 3 mod4; the ternary condition fixes h mod3. These are positive actual arithmetic rays. The starting endpoint y_u lies in [0,3G), hence is the least nonnegative representative of its endpoint class. Analogous data for v of length l>=2, weight t are X'=2^l,G'=3^t,n_v,y_v. There is no forward or reciprocal access to an alternative source without these guards.

## CD-02 — exact cross-grade compiler by intersecting endpoint rays (PROVED LOCAL)

For each pair of marked words u,v as in CD-01, a common endpoint exists iff
    y_u = y_v mod 3^(1+min(s,t)).
This is because their endpoint steps are nested powers of 3. If compatible, all their common endpoints, without any missed positivity case, are
    Y(j)=Y0+H j,  j>=0,
    Y0=max(y_u,y_v), H=3^(1+max(s,t)).
Indeed each starting endpoint is less than its own step; the least representative of the larger-step ray must be at least the smaller one in the shared class. The actual sources at this common endpoint are
    n(j)=N+A j,   z(j)=Z+D j,
    N=n_u+X(Y0-y_u)/G,   Z=n_v+X'(Y0-y_v)/G',
    A=XH/G,             D=X'H/G'.
Their integrality, positivity, lane marks, exact words and endpoint equality follow from the ray parameterizations. In particular A,D are multiples of12. The quotient of source increments is
    D/A=(2^l/3^t)/(2^p/3^s).
It is the ratio of the two beta-normal forms, or equivalently the exponential character of the marked two-clock grade. The history carries and residue compatibility determine the base points, not just this slope.

If A>D, strict source descent holds exactly for all integer j>=j_min=max(0, floor((Z-N)/(A-D))+1). If A=D, it holds for all j iff Z<N, and for none otherwise. If A<D, at most finitely many j satisfy Z+D j<N+A j, namely j>=0 with (D-A)j<N-Z. Thus the compiler is complete for each prescribed pair of words and accounts for the increasing-slope finite exceptions. The census below intentionally keeps only A>=D and at least one descending pair (the unbounded-progression grammar). For A>D the base may fail but every sufficiently large pair works. For A=D use the strict base guard. Call a rule UNIFORM if j_min=0; call it EVENTUAL if it has some finite j_min. These definitions do not assert that every base or progression terminates. Each strictly smaller same-lane representative transfers its certificate to the larger source by literal common future.

A concrete cross-grade witness with an actually growing upper trajectory:
    n=63, u=11111100 (p=8,s=6);
    z=27, v=1101111101 (l=10,t=8);
    T^8(63)=T^10(27)=182.
The exact source rays intersect at Y0=182,H=19683. Therefore
    n_j=63+6912j, z_j=27+3072j, T^8(n_j)=T^10(z_j)=182+19683j.
Both belong to L, z_j<n_j and the upper endpoint exceeds n_j for every j>=0. Relative grade (8-10,6-8)=(-2,-2); D/A=4/9. This is an actual infinite CUCC descent rule, not a probability statement or a termination proof for all its lifts independent of the induction hypothesis.

## CD-03 — exact bounded-grammar census and cofinality of the rule system (PROVED LOCAL / finite computation)

Fix upper depth p and lower budget L0>=2. Enumerate all upper words with prefix11 at p, all lower words with that prefix and lengths 2..L0, and compile CD-02. For each upper ray, its index k must lie in one congruence class modulo 3^d with d=max(0,t-s) for a given compatible lower word: k=k0+3^d j, k0=(Y0-y_u)/(3G), 0<=k0<3^d. A uniform rule covers the whole class. An eventual rule covers its tail, and has the same asymptotic density. Congruence classes of this form are nested or disjoint. Retain the prefix-free union by sorting by d and discarding every class that is a subset of a retained class; the weight of a retained class is exactly 3^-d. Average these weights over the 2^(p-2) upper binary residues, which have equal density relative to L. For EVENTUAL density ignore each finite initial excluded part; for UNIFORM count only j_min=0. No random-digit assumption is used. The finite A<D exceptions are not part of this grammar and cannot change an asymptotic density.

Exact two-implementation census, L0=p+2:
p | word-pair eventual rules | retained uniform cells | uniform fraction | eventual fraction
4 | 1 | 1 | 1/36 | 1/36
6 | 8 | 7 | 7/144 | 5/48
8 | 126 | 56 | 20861/69984 | 21833/69984
10 | 1007 | 228 | 69083/139968 | 69569/139968
12 | 8174 | 856 | 90923/139968 | 182089/279936
14 | 65816 | 3437 | 6692675/8957952 | 6694619/8957952
16 | 477683 | 14105 | 28847959/35831808 | 28849903/35831808
At p=16 there are 16384 upper rays; 13081 are completely uniformly covered, 476889 accepted word pairs have nonzero relative two-clock grade. Uniform relative density is ~0.8050935917, eventual ~0.8051478452. Every accepted uniform residue class admits an infinite valid arithmetic rule. The counts are fractions of the specific sufficient lane, not probabilities that Collatz is true, not universal coverage, not a new record verification of terminating seeds. The exact one-port restricted DG-102 census has a different clock and grammar; no direct comparison of percentages as if the domains were identical.

Increasing both p and L0 by the same amount cannot remove a previously covered uniform source: append the common actual shortened tail to both paths. For a fixed finite pair of words, refining their shared endpoint by any such tail subdivides the old parameter ray into compatible subprogressions, retains the slope ratio, and preserves strict descent at the new base. Formally each extended pair restricts the original pair by the common additional parity word, a congruence modulo a power of2 of the common endpoint; the new minimal compatible source-ray intersection belongs to the original nonnegative ray, so the original uniform guard holds on it. Thus the family is cumulative along such budget increases.

Unbounded uniform rule coverage is Collatz-equivalent on L. Sufficiency is strong induction. For necessity, suppose n>3 terminates. Choose z=3 and paths from each to 1. Append trivial shortened cycle turns (length2, weight1) independently until both source bit widths fit their marked lengths and the upper beta exceeds the lower beta (each upper loop multiplies beta by4/3). Now n,3 are the actual consumed binary residues, both divisible by3, so h0=0 and both endpoint rays start at1. Their least pair is n,3, already strictly ordered, and the slope A>D gives a uniform rule through n. This argument is conditional on the two finite certificates, not a way to manufacture them. A nonterminating n might have smaller nonterminating companions; the theorem does not identify the basin simply with the set of all uniform rules. A least nonterminator in L can have no smaller same-lane companion.

## CD-04 — complete lane-port cover with bounded arithmetic cost (PROVED LOCAL, explicit finite certificate)

We want an inverse history from a positive ternary-unit endpoint y to some z in L, WITHOUT assuming y terminates. A simple exact construction selects the unique b in {2,...,19} with 2^b y=5 mod27 (2 has order18 mod27, by direct residues). Put z=(2^b y-5)/9. Its numerator is positive (it is congruent5 mod27 and divisible by4 before subtracting5), divisible by27, and z=3 mod4, hence z in L. Directly
    T(z)=(2^(b-1)y-1)/3, an odd integer,
    T^2(z)=2^(b-2)y,
and b-2 even steps reach y. Thus z< (2^19/9)y. This is the elementary two-odd port. It refines the general bounded-sibling construction of FO-02 to a marked shortened endpoint (including even y), with a concrete maximum time and height multiplier.

The stronger certificate uses t>=2 odd events and positive gap lengths a_1,...,a_t with a_1=1. Interpret each gap as one shortened odd event followed by a_i-1 even events; the last gap need NOT be a full accelerated odd-to-odd gap when terminal y is even. Put K=sum a_i, G=3^t, X=2^K, B=sum_(i=1)^t 3^(t-i) 2^sum_(j<i)a_j. The word has prefix11, and the required residue cell is
    y = X^-1 B mod 3^(t+1).
For all positive y in that cell, z=(X y-B)/G is a positive multiple of3 with exact literal word to y. Proof of legality: remove the final block by reducing the affine numerator modulo3; its inverse (2^a y-1)/3 is integral, positive and odd. The shortened equation for the prefix follows on dividing the remaining numerator by3. Induct on the odd-event count. Each inverse realizes one odd event and the prescribed even steps, so no unknown Collatz tail is used. Prefix11 gives z=3 mod4. Also z<Xy/G since B>0. This is a local whole-cell theorem for every accepted row of the certificate.

The committed cucc_descent_ports.json lists 108 such cells (t,least y residue,gaps). They are pairwise disjoint and cover all 354294 ternary-unit residues modulo 3^12. Because every cell modulus divides 3^12, coverage of this finite set proves coverage of ALL positive ternary-unit endpoints, not just sampled y. Every row has K<=24, t<=11 and X/G<=262144/2187<120. The exact finite-certificate theorem is:
    for every y>0 with 3 not dividing y, there exists z in L and ell<=24
    with T^ell(z)=y and 0<z<120 y.
The selected word has at least two and at most eleven odd events. It may be much smaller in particular cells; no optimality over unrestricted words or smallest possible constant is claimed. The certificate compiler can select the unique covering cell by finite residue lookup and compute z directly.

Construction: start with residues 1,2 modulo3. At successive t=1..11 lift the unresolved residue cells to modulus 3^(t+1); skip t=1 (two odd events required). For t>=2 enumerate all positive gaps with a_1=1 and total K<=floor(log2(128*3^t)), checked by exact integer comparisons. Use the residue formula above and record one witness for each newly covered cell, then remove it before lifting. The exact (t, newly covered, remaining) ledger is (2,9,9),(3,15,12),(4,28,8),(5,18,6),(6,14,4),(7,10,2),(8,4,2),(9,5,1),(10,2,1),(11,3,0). K cap is at most24 and selected actual slopes obey the sharper bound <120. Independent backward residue solver recursively divides (2^a y-1) modulo 3^remaining, searches actual legal gap residues subject to the same total budget, and enforces first gap1 at the final inverse. It independently reproduces the entire coverage ledger and slope bound, not merely a transcribed table.

Hostile bound: a library applicable to ALL units cannot have every slope <=3, since at y=1 its source is in L and hence >=3, while B>0 implies z<beta*y. A failed search for a better constant at finite depth is not a universal lower bound. An exploratory attempt at cap16 exhausted its computational time budget; no coverage or noncoverage claim beyond the completed runs is made. None of the ports forces z<y for arbitrary y. This theorem is a bridge between cone strata and a quantitative source-height budget, not an unconditional halting algorithm.

## CD-05 — unbounded same-lane compression and sparse residual (PROVED LOCAL, using finite port certificate)

For n in L, n>3, let m=floor(log2 n) (integer bit length minus one), X=2^m. The first m shortened bits start with11, so s=s_m(n)>=2 and the endpoint y=T^m(n) is a ternary unit: any odd step gives residue2 mod3 and even steps keep unit status. Since n belongs to [X,2X), the compiler of CD-01 gives y=3^s+z_w with 0<=z_w<3^s. Apply CD-04 to y. If
    240*3^s <= 2^m,
then the port z in L has z<120*y<240*3^s<=X<=n, and the two exact words give a strict same-lane common-future certificate with lower length <=24. This is a grade-changing source descent rule for an unbounded set of actual integers, not an estimate obtained by choosing favorable future bits for the selected source.

If this bound fails, we may still apply the balanced same-lane projection of QD-24 at depth m (same first two bits and same ternary residue) whenever it supplies a smaller source. Thus define a decidable residual set R_CUCC={3} union the n>3 in L that are both balanced lane records at their binary shell and satisfy 2^m<240*3^s_m(n). Every n outside it has a finite strict lower-source certificate in L by one of these two rules. Consequently Collatz is equivalent to convergence of every member of R_CUCC by strong induction. This is stronger than retaining either of the respective residual sets alone. It does not decide membership in the actual terminating basin.

The counting bound is unbounded. Let theta=log(2)/log(3) in (1/2,1), kappa=log(240)/log(3), and H_2(theta)=-theta log_2(theta)-(1-theta)log_2(1-theta). In shell m, the residual must have s>theta*m-kappa. The parity-word map is a bijection on the X binary residues; restricting to the lane and to carry records only lowers the count. For a=theta/(1-theta)>1,
    #R_CUCC in shell m
    <= sum_(s>theta*m-kappa) binom(m,s)
    <= a^kappa [(1+a)/a^theta]^m
    = a^kappa 2^(m H_2(theta)).
Here the inequality is the finite binomial tilt, not a typicality assertion about a fixed orbit. Summing geometric shells gives #R_CUCC intersect [1,H]=O(H^eta), eta=H_2(theta)=0.949955527...<1. Its harmonic mass is finite and its Dirichlet series absolutely converges on Re z>eta. The exponent improves our previous QD-24 elementary sufficient-set count bound (~0.97095), but no best-known Collatz density/sufficient-set theorem is claimed. This is not a proof of convergence on the remaining sparse set. Such a residual set could still contain the minimum of an unknown nonterminating component.

## CD-06 — uniform rule density tends to one, but bounded grammar never closes (PROVED LOCAL)

In fact the full uniform grammar of CD-03 with L0=p+2 has relative density tending to1 exponentially as p->infinity, even without a Collatz conjecture. For p>=22 the inverse budget includes the entire CD-04 library. Consider upper word u, residue r, X=2^p,G=3^s. If r>=120 G, then X>r>=120 G and for every h>=0 in its lane ray,
    n=r+Xh>=120G(h+1)>120(z_u+Gh).
The port selected for the actual endpoint supplies z<n, with beta_v<120<X/G=beta_u. Every compatible pair of this upper word and an applicable port has A>D and strict inequality even at its least positive source pair, so belongs to the uniform grammar. The library covers every such endpoint (the first two bits ensure ternary-unit output). Consequently entire upper rays satisfying r>=120G are uniformly covered.

For a quantitative bound, discard words with s>3p/5 or residues r<120*3^(3p/5). The former are at most (5/2)^p (2/3)^(3p/5) by binomial tilt a=3/2; the latter are at most 120*3^(3p/5)+1 even without prefix11 restriction. Let rho=max(3^(3/5),(5/2)(2/3)^(3/5))<2 (same exact fifth-power inequalities as QD-24). Dividing by the 2^(p-2) equally dense upper lane rays proves that the relative uncovered density of the full uniform grammar is O((rho/2)^p). This result supplies convergence of the finite combinatorial aperture fractions, rather than an unsupported inference from the observed numerical trend. It is deliberately distinct from the sharper shell-dependent residual bound in CD-05.

It cannot be upgraded to pointwise coverage from this density theorem. Indeed Main XXIX's ternary-valuation lower bound for all-gap-1 prefixes already supplies an obstruction for EVERY fixed p,L0. Choose h>=max(1,L0) and a positive integer n with n=-1 mod 2^(p+1), n=0 mod3^h (CRT). There are infinitely many, all in L for p>=2. Their first p accelerated gaps equal1, since v2(n+1)>=p+1 and the affine all-gap-1 formula gives v2(C^j(n)+1)>=p+1-j. Thus T^p(n)=C^p(n) is odd. Any positive odd smaller z with T^ell(z)=T^p(n), ell<=L0, has completed t<=L0 odd returns (the endpoint is odd), hence C^t(z)=C^p(n). The integrated main theorem forces t>p+h, contradiction. This uses the original source and actual positive odd inputs; it is not a hypothetical nonterminating example. It proves no fixed upper/lower budgets suffice for all sources, EVEN THOUGH the finite-grammar covered fractions tend to1. It also illustrates the cost of large ternary valuation. An adaptive per-source budget or a different certificate grammar is required.

## CD-07 — fellowship and next proof obligation

SUCC provides the actual word and its endpoint ray; FUCC supplies the inverse-word bank, residue cell and affine center; Sam retains the two word marks, real source bounds, lane mark and slope; CUCC intersects the actual source rays and verifies strict numerical source descent with common future. Cross-grade comparison is no longer a formal diagram: CD-02 is a complete finite arithmetic compiler for the declared grammar. The inverse-port library is a reusable total constructor on the unit endpoint carrier, but it does not choose a favorable actual forward history. The subset/superset interpretation is the finite certificate bar that must reach a strictly smaller actual member of the growing backward cone.

**Disclosed:** CD-01–03 algebra and induction equivalence; CD-04 exact finite cover theorem within its certificate, CD-05 sparse sufficient set and analytic counting consequence, CD-06 exponential relative coverage and fixed-budget obstruction. **Observed:** finite grammar counts and actual replay receipts. **Refuted:** a fixed two-clock budget universally suffices; density approaching1 implies pointwise coverage. **Open:** every source outside the base eventually admits a strict lower same-lane cospan, equivalently unbounded uniform cross-grade rule coverage. More precise target: on the actual residual R_CUCC, show a source-specific finite adaptive forward/reciprocal strategy finds a smaller lane source, possibly through different port cells and multiple grade changes, or emits a direct terminal certificate. A useful next test is to focus on large ternary-valuation residuals and record first-hit sources, and compare the least available inverse-port multiplier along the actual forward histories with the corresponding beta spiral. No assumption that endpoint phases mix, no removal of the source inequality, no extrapolation of finite grammar. Collatz remains OPEN.

## Exact validation receipts

- cucc_descent_crossgrade.mjs executed in the connector's JS isolate. It uses the parity-cylinder triangular recurrence and direct endpoint-ray intersections, instead of the local Python h-coordinate congruence solver. All seven depth-pair census rows above reproduced exactly, 56070 literal two-path lift checks on retained uniform cells (j=0,1,19), four growing-family holdouts including j=1000000. At p=16 verified counts as above; thresholds checked at first successful index and immediately preceding index when nonzero. All integer computations in its finite range are exactly representable; literal trajectory replays use BigInt.
- cucc_descent_ports.mjs executed, independent forward gap enumeration of 1612158 bounded words, exhaustive 354294 residue cover, 540 inverse/forward lift replays and 5360 literal shortened branch checks. Maximum slope numerator 262144 denominator2187, maximum length24. The generated actual table is committed as cucc_descent_ports.json. Exact checks on the powers-of-two budgets accompany the numerical bit-length helper.
- cucc_descent_independent.py actually executed locally: direct literal T on every consumed source residue rather than the JS recurrence; solves the two source-height congruences directly, checks thresholds and prefix-free coverage fractions. Independent backward residue search produces 108 cells with the same level counts and complete 354294-residue cover, 432 inverse/forward lift replays (including large holdouts), 4772 literal steps; same maximum slope 262144/2187. 37380 two-path lift comparisons for all retained uniform cells, at j=2,23. All seven exact census rows agree. The initial local exploratory scripts' workspace disappeared between calls; reconstructed the independent script, actually executed it again, local Git blob 80dea5be67feb02b7ee92d4304665cd3bb1d0548, committed blob read back equal. The cap16 exploratory timeout is recorded above, not presented as completed evidence. Same authoring model, different methods, not independent human review.
- The full checkout, root/provenance/observer/ordinal/Lean suites were not executed. Hosted CI status checked separately. New files only; no main/core/archive/canonical ledger edits, merge, release or manual workflow dispatch. No universal convergence or physical claim.
