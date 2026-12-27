# PRINCIPIA GRADATIONIS FERMIONICAE
## Chronological cut CAR, integral Fibonacci debt, covariant Gamma and reciprocal cycle zeta
2026-12-26 | Research-only | Collatz remains OPEN. Additive child of MC #1119 at d57bc0909484901af05f0e380023209ccf3a818b. Sister FR/GT/TS/LC/PCC read as pinned sources, not merged. All algebra below is over characteristic zero. CAR and exterior algebra are classical; the new coupling is the explicit signed arithmetic carrier, its filtered defect and debt-resolved cycle obstruction. No physical fermions, RH, or analytic continuation of a Collatz zeta asserted.

### GF-01 — Exact cut occupation of the signed integer carrier
Let T(x)=(3x+1)/2^a(x) on nonzero odd signed integers, a(x)=v2(3x+1)>=1. Sign is invariant. For a positive exponent word w=(a1,...,an), A=sum(a), let P=2^A, H=3^n and C=sum_{i=0}^{n-1} 3^{n-1-i}2^{A_i}, A_0=0. Then P T^n(x)=Hx+C when w is its true itinerary. CCa and MC provide the canonical lattice x=x_w+2Pq, y=y_w+2Hq, q in Z, with 0<x_w<2P, 0<y_w<2H; every such x replays the entire word, neither sign discarded. Indeed the terminal odd congruence fixes x mod 2P, and inverse reconstruction or CCa.decode recovers all exponents from n,A,C. q records the complete unbounded signed deck.

Fix A>=1. Every subset S of {1,...,A-1} is a composition of A by taking successive differences of (0,S,A). Its number of turns is n=|S|+1. Conversely every word with total A has exactly this cut set S. At fixed A the chart (S,q) is a bijection onto the signed odd sources whose accelerated clock ever hits A, because increasing prefix clocks cannot hit A twice. Different words at fixed A cannot describe the same source. Across A these charts overlap; do not sum them as independent copies of the integers. This is a finite occupation cube times an infinite intact signed deck, not an identification of arbitrary subsets with arithmetic states. At A=1 there are no interior modes.

Orient the cuts by increasing binary depth. In the free Hilbert basis |S,q>, or finite-support rational vector space, define
    c_j^+ |S,q> = (-1)^{#(s<j)} |S union {j},q> if absent, else 0,
    c_j^- |S,q> = (-1)^{#(s<j)} |S minus {j},q> if present, else 0.
The signs count prior occupied cuts. The two possible orders of toggling distinct available modes differ by exactly one preceding cut, so their signed contributions cancel; otherwise both vanish. At the same mode the only nonzero two-step return is delete-after-insert or insert-after-delete, with sign squared +1. Thus
    {c_i^+,c_j^+}={c_i^-,c_j^-}=0,
    {c_i^-,c_j^+}=delta_ij I.
These are the canonical anticommutation relations (CAR). The creation/annihilation edits are between admissible integer cylinders, not T itself. They preserve q, not x, y or continuation. Unoriented insertions commute; the chronological orientation is essential. Every elementary insertion square carries a -1 relative sign between paths. Any other +/- edge signing with this property differs by a vertex sign change: the ratio signing is flat on all squares, and any two monotone paths to a vertex differ by adjacent swaps. Choose the empty-set sign and extend along a path; deletion signs must be adjoint to insertion. Hence the sign is rigid up to this gauge within the stipulated orientation model, not forced by Collatz without an orientation convention.

### GF-02 — Exact carry creation and suspended word sewing
Let j not in S, and index s in (0,S) starting at i=0. Inserting j gives
    Delta_j C = 2 sum_{s<j} 3^{n-1-i(s)}2^s + 3^{#(s in S:s>j)}2^j.
All prefix terms before j acquire an extra factor 3; later terms retain their old weight; the new term is as displayed. P is fixed and H is tripled. In particular C strictly increases though the signed basis amplitude may be negative. The complete endpoint records are recomputed by GF-01, not replaced by a signed difference of carries. Deleting the mark reverses this change. Numerical signs in the exterior module and arithmetic signs of x are independent.

Chronological concatenation of u of A and v of B is S union {A} union (A+T), with mandatory seam A. It is the ordered wedge e_S wedge e_A wedge shift_A(e_T), an associative sewing (not ordinary wedge at unchanged clock), with cut degree |S|+|T|+1. Suspended parity (-1)^n is multiplicative. Marks compose exactly:
    P_uv=P_uP_v, H_uv=H_uH_v, C_uv=H_v C_u+P_u C_v.
For actual glued trajectories the lattice payloads must match at the terminal/source seam, as in CCa.glue. Arbitrary independent q assignments cannot be concatenated as a single trajectory.

### GF-03 — Fibonacci charge, complete cube supertrace and its loss under selection
FR's integral rank D_k=F_(k+1)n-F_k A has adjacent Cassini coordinates of determinant (-1)^(k+1), retaining its conjugate residual psi^k n in D_k=F_k(phi n-A)+psi^k n. Fix A and define D_k diagonally. It follows exactly that
    [D_k,c_j^+]=F_(k+1)c_j^+,
    [D_k,c_j^-]=-F_(k+1)c_j^-.
It is additive under ranked word sewing. E=D_9=55n-34A. (F_9=34,F_10=55.) The FR Fibonacci words w1=(1), w2=(2), w_(k+1)=w_k w_(k-1) have budgets b_k=(F_k,F_(k+1)), not necessarily successive prefixes of the same source. Their seams combine by GF-02, not scalar Fibonacci addition of C.

On a fixed q sheet the occupation supertrace, graded by (-1)^|S|, is
    Str(z^n t^D_k)=z t^(F_(k+1)-F_k A)(1-z t^F_(k+1))^(A-1).
Proof: sum independently over occupied/unoccupied interior modes. At z=t=1 it cancels for A>1. At A=1 it is 1. Infinite q multiplicity must not be called a finite trace. The cancellation pairs distinct integer sources; it is not an orbit descent.

Let Pi be any diagonal selection projector (e.g. periodic words, extremal histories). Compress c to Pi c Pi. Inserting I=Pi+(I-Pi) into the full CAR gives
    {Pi c_j^- Pi,Pi c_j^+ Pi}
      =Pi-Pi c_j^- (I-Pi)c_j^+ Pi-Pi c_j^+ (I-Pi)c_j^- Pi.
On an allowed vertex the defect is exactly 1 iff the toggle neighbor is excluded. Mixed anticommutators can likewise fail. Every nonempty subset closed under all toggles is the full cube by connectivity. For any fixed j,
    Str(Pi)=sum_{S:j notin S} (-1)^|S| (pi_S-pi_(S+j)).
Thus |Str Pi| is at most the number of crossing j-edges, for each fixed q or pure word selection. The residual is boundary, not an automatically signed dissipation rate.

Explicit hostile example: A=3 periodic cut sets are {1},{2},{1,2}; empty S has word (3), C=1, P-H=5, hence is not an integer cycle. On |{2}> the mixed compressed anticommutator of c_1^+ and c_2^- is -|{1}>; the missing route through empty S would cancel it. Also the same-mode compressed anticommutator at S={1}, j=1 is zero, not I. This falsifies unconditional CAR on the actual cycle filter even at two modes. Q=sum c_j^+ squares to zero and {Q,Q*}=A-1 on the full cube, not on a general filter.

### GF-04 — Common-clock covariant computational Gamma with exact signed deck
At a fixed A, use tape i=0,...,A and k(S,i)=number of completed cuts (including terminal A) at or before i. Let M_{S,i}=[[H_k,C_k],[0,P_k]], and
    B_{S,i}=M_{S,i} [[2P,x_w],[0,1]].
Both are invertible triangular rational matrices. Applied to (q,1), B produces the homogeneous numerator and denominator of the actual last-completed odd state. Keep the whole matrices and word, not only their ratios; intermediate positions are declared held-state samples, not new Collatz turns. Block-diagonal B transports CAR to B c B^-1. The minus operator is the dual in the pulled-back metric, not necessarily the standard Euclidean adjoint. The edit transport B_T,i B_S,i^-1 telescopes across each square: the same arithmetic target is reached and only the declared exterior sign changes.

On the marked common clock use the nilpotent lag shift L. Native GC/CCa Gamma is (I-rL)^(-s). FR's Fibonacci lift is
    G_s^F=(I-rL-r^2 L^2)^(-s)
         =(I-phi*rL)^(-s)(I-psi*rL)^(-s).
By the finite binomial expansion (nilpotence), its coefficient of L^l is
    r^l sum_{j=ceil(l/2)}^l (s)_j/j! binom(j,l-j).
At s=1 the scalar coefficients are r^l F_(l+1). G_s G_t=G_(s+t), G_-s inverts, exactly on finite tapes. This is a declared common-clock lift; actual carry still obeys CCa, not a Fibonacci scalar recurrence. Before conjugation, Gamma acts on the common time axis while CAR acts on the cut axis, hence they commute. Consequently the covariant operators B G_s^F B^-1 and B c B^-1 commute exactly. Matrix lag sums are
    (G_s^cov V)_(S,i)=sum_{j<=i} g_(i-j) B_(S,i) B_(S,j)^-1 V_(S,j).
This proves an intertwiner and not dissipation; a compressed selection introduces the GF-03 defect, and a different sampling clock requires a new intertwiner. Native MC.mask_tape additionally retains CCa fractional Gamma, ring gauge Gamma, bipolar impulses, signed VP phase wraps, all chronological seams, deck translations and ramified CRT.

For Talisman use the authentic CCa row100 R with conductor D, born modulus d=27 divides D. Report actual signed x,y,C,E,q,cut positions, states as masked_report(R,v,d)=v/d mod1. Choose declared L>=max |v| and binary b power of two with b>2L. CRT from v mod b and v mod d, then signed decode on bd, reconstructs every value, including integer carry. The alias v+d leaves the odd phase identical but changes the binary residue. This is a supplied arithmetic comparator, not an independent BBP extraction oracle. The ring gauge and oriented sign are retained separate from the masked integer report. A non-born odd modulus may be used as the exact rational character extension, not claimed as native conductor visibility.

### GF-05 — Reflected inverse and reciprocal zeta: quotient vs actual cycles
The affine map F_w(x)=(Hx+C)/P has R F_w^-1 R(x)=(Px+C)/H for R(x)=-x. Its unique real fixed point is -C/(P-H), the sign reversal of F_w's fixed point. This reflected inverse swaps P,H and retains C; it is not the actual forward negative Collatz map. The integer diagonal translation C/P is invisible on S_{2,3}=(Q2 x Q3 x R)/Delta Z[1/6]; retain MC's deck to observe signed integers. Multiplication H/P is a solenoid automorphism, with fixed-point count at iterate m equal to |P^m-H^m| (its kernel is torsion of coprime-to-6 order, equivalently the dual quotient of Z[1/6] by P^m-H^m). Its oriented formal zeta is
    Z_or(w;z)=exp(sum_{m>=1}(P^m-H^m) z^m/m)=(1-Hz)/(1-Pz).
Swapping H,P reciprocates this formal ratio. It is an oriented fixed-point count, not the usual unsigned Artin–Mazur zeta and not an Euler product over arithmetic primes. No equality between this base zeta and the full integer Collatz zeta follows.

On the integer deck a chronological word is periodic iff d=P-H divides C; then x=C/d is odd and nonzero (both odd), belongs to the unique source congruence since Hx+C=Px, and replays. Its sign is sign(d). Thus the exact finite character projector is 1/|d| sum_{h=0}^{|d|-1} exp(2pi i h C/|d|). This is the discrete Fourier orthogonality identity, not an asymptotic estimate. For all signed integer cycles, multiplying 2^a= (3+1/x)x/y shows 2^A=product(3+1/x)<=4^n, so n<=A<=2n. Negative cycles have 2^A<3^n. Every coefficient uses a finite complete enumeration. Talisman rational character on |d| may test the residue, with born visibility only if |d| divides D.

Define formal signed dynamical zeta with rank marker u:
    Z_pm(z,u)=exp(sum_{n>=1} z^n/n sum_{w:|w|=n,d|C,sign(d)=pm} u^A).
Over Q[u,u^-1][[z]], orbit decomposition by primitive period p gives
    Z_pm=product_{primitive cycles of sign pm}(1-z^p u^A)^-1.
Indeed a primitive cycle contributes p distinct fixed points at each multiple n=mp, with rank mA. No division by word orbit multiplicity is omitted. Let Z_sign=Z_+/Z_-. This is a signed-count reciprocal quotient, not a theorem pairing each negative cycle with a positive one. Occupation sign (-1)^(n-1) can be included in the logarithmic counts by replacing the ratio by 1/Z_sign(-z,u); the occupation and spatial sign are separate gradings.

### GF-06 — Protected extremal Fibonacci debt pole (formal)
Put u=t^-34 and replace z by z t^55. Primitive cycle monomials become z^p t^E, E=55p-34A. The positive vacuum x=1 has (p,A,E)=(1,2,-13); the negative vacuum x=-1 has (1,1,21). Negative cycles have E>0 since 3^34<2^55, and 2^A<3^p. For a positive nonroot cycle every odd state is >=13: the six smaller positive odd states reach 1 by literal finite replay (receipt). For one inverse step to output y>=m,
    (y+1)/(x+1)=(3/2)*(y+1)/(2^(a-1)y+1)
               <= (3/2)*((m+1)/(2m+1))^(a-1).
The ratio of successive denominators implies the inequality for every a. Multiply along the cycle with m=13, raise to 34, and substitute E:
    1 <= [(3/2)^34 (14/27)^21]^p (27/14)^E.
The bracket equals 7^21/(2^13 3^29)<1 by exact integer comparison. Therefore E>0 for *every* positive nonroot cycle, independently of whether any exist. No asymptotics or RH used.

Consequently, for the debt-refined formal signed zeta,
    Z_sign(z t^55,t^-34) = (1-z t^-13)^-1 R(z,t),
where every nonconstant monomial of R has strictly positive t degree. Each coefficient of z^n is a finite Laurent polynomial, so
    [z^n t^-13n] Z_sign(z t^55,t^-34)=1 for all n>=0.
The negative sector cannot cancel this extremal positive-vacuum contribution. This is a formal coefficient rigidity, **not** a meromorphic pole or proof of convergence. It does not prohibit additional cycles with E>0 or aperiodic positive escape.

The four explicitly witnessed primitive cycles have words (up to rotation) and debts:
    +1: (2), E=-13
    -1: (1), E=21
    -5,-7: (1,2), E=8
    -17,-25,-37,-55,-41,-61,-91: total A=11, p=7, E=11.
Their truncated Euler ratio is
    (1-z t^21)(1-z^2 t^8)(1-z^7 t^11)/(1-z t^-13).
At t=1 the two period-one vacuum factors cancel; keeping rank separates them. Full exhaustive scan n<=10 supports exactly these four in that window, not an all-period classification.

### GF-F — The missing coercivity
The question is whether the native selected histories have enough signed boundary control to force entry into the positive vacuum. Full cube CAR cannot assert this: the GF-03 exact counterexample is a load-bearing obstruction, and no bound relates its compression defect to atomwise real descent. Debt rigidity GF-06 singles out the vacuum but permits positive debt indefinitely, including hypothetical positive cycles. The next discriminator is a carry-sensitive estimate of selected boundary flux per original source, against the exact MC inverse-minimum central windows and PCC zero-splice-current adversary, retaining the q deck and every cut. Any claim of universal disappearance must prove more than finite total mass or cancellation. See FRONTIER and CLAIMS.
