# PRINCIPIA CYCLOTRONIS — causal root towers, fermionic determinants and the relative Collatz partition boundary

2026-12-12 (US Eastern). Author cue: equal computational-arrival slices of Collatz may be roots of unity, with a hierarchy of polynomials, quantized interaction and logarithmic spreading. Steelman: retain actual first-hitting time and parity, distinguish two orientations of the causal root spectrum from a complete arithmetic cyclic spectrum, then construct a logarithmic invariant whose failure cannot be erased by normalized spectral equidistribution. The "Newton's cradle" and fermionic language motivate specified mathematical operators; no physical particle dynamics, energy conservation law of nature or universal termination claim.

## Provenance and scope

Additive stacked child of ACTIVATIONIS FOLIORUM #904 at 9fa969be2145c3eb1f7350403654d9f68ca9686e; inheriting FOLIORUM #903, LEXICOGRAPHIAE #902, DEBITI #901 and Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. AGENTS.md re-read at the pinned parent. Read-only current inventory #905 COMPLETIONIS 7ac424c5, #906 Main XXIX integration fe74bada, #900 DIAGONALIS 62f8db8f; no sibling merge or independent audit of these proofs. Prior AF-01/02/04/05 distinguish native zero-origin variance, finite parity transport, actual component closure and conditional field amplification. FO-01/02 prove the exact sufficient lane, and DE-01 supplies signed clock/real height accounting. Main MACHINAE and dual-radix parity work (pinned in #904) credit Bernstein–Lagarias's classical parity bijection. Main October 24 cyclotomic/Witt BBP work was located by path inventory, not recertified. The present tower concerns actual Collatz first-hit words and a relative Euler partition product, not the original BBP signed Fourier problem.

External prior art: Bernstein–Lagarias, The 3x+1 conjugacy map, Canad. J. Math. 48 (1996), DOI 10.4153/CJM-1996-060-x; Kenneth Monks, The sufficiency of arithmetic progressions for the 3x+1 conjecture, Proc. AMS 134 (2006), DOI 10.1090/S0002-9939-06-08567-4, https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf; Bell and Lagarias, 3x+1 inverse orbit generating functions almost always have natural boundaries, Acta Arith. 170 (2015), DOI 10.4064/aa170-2-1, https://arxiv.org/abs/1408.6884. Bell–Lagarias already gives the rationality/natural-boundary reformulation for the basin's ordinary generating function. Do not claim this as new. Classical Pólya–Carlson theorem: integer-coefficient power series of convergence radius one is either rational or has the unit circle as natural boundary (stated in Bell–Lagarias and e.g. https://actamath.cjoe.ac.cn/Jwk_sxxb_en/EN/10.1007/s10114-025-4213-3). Imported, not reproved. Classical exterior-power determinant and Euler-product/Möbius identities are elementary here. No scholarly priority claim for the particular synthesis or exhaustive literature review.

## CY-01. Exact causal slices and their root-of-unity guard (PROVED LOCAL)

Use shortened Collatz T(x)=x/2 for even x, (3x+1)/2 for odd x, x positive integer. Define tau(x)=min{n>=0:T^n(x)=1}, infinity if empty; S_n={x:tau(x)=n}. The first-hit convention avoids multiple assignment due to the 1<->2 cycle. Each S_n finite, since T(x)>=x/2 implies x<=2^n. S_0={1}, and S_(n+1)=T^-1(S_n) minus {1}. For y>=1, inverse candidates are 2y (always) and (2y-1)/3 iff y=2 mod3. The latter is a positive odd integer. All candidates are distinct, different parents cannot have the same child, and the excluded vertex 1 would otherwise first arise at n=1.

For x in S_n, let b_j=T^j(x) mod2, s=sum b_j. The shortened time n counts total binary divisions; s counts ternary/odd instructions. The unshortened step count for the same first-hit orbit is n+s. To specify a more refined computational slice one may retain both n and s, rather than equating the number of accelerated odd steps (which alone can have unbounded binary cost).

For an arbitrary independently emitted n-bit word w, let A=2^n, B=3^s, P=sum_(j<n) b_j 2^j 3^(sum_(l>j)b_l), exactly the AF-02 polynomial at 3. This is P_w(3) with P_w(1) equal to the little-endian binary address. The terminal-at-one expression is

    x=(2^n-P)/3^s.

It is a legal positive trajectory for w ending at 1 iff 2^n>P and 3^s divides 2^n-P. Divisibility is a literal root-of-unity gate:

    exp(2 pi i (2^n-P)/3^s)=1.

Sufficiency follows by backward removal of symbols from y=1: if b=0 use 2y; if b=1 the congruence implies 2y-1 divisible by 3, so (2y-1)/3 is odd positive. Reduce the remaining congruence, induct. For n=0 the empty word gives 1. For membership in the first-hit slice also exclude an earlier prefix endpoint 1, equivalently exclude 3^(s_j)x+P_prefix=2^j for j<n. The ternary guard, positivity and first-hit guard are indispensable. This is an exact finite polynomial-word test, not a theorem that every x has a word passing it.

## CY-02. Causal dyadic root tower, opposite chronology, and coherent branch transfer (PROVED LOCAL)

Define chronological root xi_n(x)=exp(2 pi i d_n/2^n), where d_n=sum_(j<n) b_j 2^(n-1-j). For n=0 set xi_0(1)=1. Distinct x in S_n have distinct journals: either use the terminal affine formula above or the classical parity-cylinder theorem. T deletes first bit, so

    xi_(n-1)(Tx)=xi_n(x)^2, n>=1.

The other orientation uses r_n=sum_(j<n)b_j 2^j/2^n in [0,1); opposite root exp(2 pi i r_n). Prepending an inverse bit e gives r_(n+1)(x)=r_n(y)+e/2^(n+1). Thus forward chronology squares the first root; inverse chronology extends the binary cylinder of the opposite chart. Do not silently identify these roots or discard the depth. The native AF-01 rail V_t=(4^t-1)/3 for t>=2 belongs to S_(2t), with word 1 followed by 2t-1 zeros, so xi_(2t)(V_t)=-1 and r_(2t)(V_t)=2^-2t. V_1=1 instead has first-hit time zero.

Let p_n(z)=prod_(x in S_n)(z-xi_n(x)), then p_n divides p_(n-1)(z^2) in C[z], indeed in the corresponding cyclotomic coefficient field. It is a subpolynomial selected by actual arithmetic guards, not generally a rational-coefficient cyclotomic product. For n=6, S_6={6,20,21,64}, chronological exponents mod64 are {24,8,32,0}. Galois automorphism zeta64->zeta64^5 moves exponent 8 to 40, absent. Thus p_6 not rational. Making the polynomial rational by Galois saturation would invent unguarded branches. A depth-tagged root is injective within its slice, not across different depths (e.g. all powers of two have xi=1).

On the exact Hilbert space with orthonormal basis |x> for x in S_n define V_n|x>=|T x> tensor |b_0>. It is an isometry into H_(n-1) tensor C^2 because the pair uniquely determines its source; the image obeys the ternary guard. Equivalently record the square-root sign in the phase tower. With a clock register carrying n, the first-hit clock drops by one; if a separate register counts elapsed steps, their sum is conserved on this already certified domain. On a finite aperture an isometry can be completed using additional orthogonal registers to a reversible operation; no free cloning or dissipative erasure is assumed. This is a mathematical realization of a marked transfer, not literal physical fermions or proof that a nonrooted state eventually enters this domain.

## CY-03. Opposite history fractal and explicit dimension bounds (PROVED LOCAL)

Let K be the image in [0,1] of all infinite backward paths from 1 that do not revisit 1, reading the inverse parity bits as ordinary binary fractional digits. Every finite first-hit path has infinite extensions by even doubling (once positive x>1), and the finitely branching guarded tree is compact in its path topology; K is compact under the continuous digit map. Dyadic endpoint ambiguities do not affect coverings/dimension. Cover K by the closed dyadic intervals of length 2^-n determined by the reversed first-hit words at depth n.

Every two inverse steps give at most three descendants: if y=0 mod3 only the even child and its even child exist; if y=1 mod3 the even child is 2 mod3 and has two; if y=2 mod3 the even child is 1 mod3 and has one, while its odd child has at most two. Excluding 1 only decreases counts. Thus |S_(n+2)|<=3|S_n|, and

    dim_H K <= log_2(sqrt(3)) < 1.

Lower bound: start at 5 (first-hit shortened depth 4). At every positive odd ternary unit y, exactly three a in 1..6 satisfy 2^a y=1 mod3; exactly one of these gives inverse odd x=(2^a y-1)/3 divisible by 3, by order of 2 mod9. Keep the two unit children, sorted by a. Their clock costs are <=4 and <=6 respectively. All nodes in this rooted subtree are first-hit descendants of 5, not revisits to 1. Their backward binary codes from the parent are 0^(a-1)1, distinct and prefix-free. Let delta>0 solve 2^(-4delta)+2^(-6delta)=1; assign those probabilities to the two branches at every node. For a depth-n dyadic cylinder of an infinite subtree path, completed block cost >=n-4-6, and its probability is at most 2^(-delta(n-10)), since each declared cost bounds actual cost. The dyadic endpoint convention can be handled by adjacent cylinders; every real interval intersects at most two dyadic intervals at a scale with length at least its own. The resulting measure obeys mu(I)<=C |I|^delta, so the mass distribution bound gives

    delta <= dim_H K <= log_2(sqrt(3)), delta approximately 0.203.

In particular opposite histories form a Lebesgue-null fractal. This is a history-space theorem independent of whether all positive integers are rooted, not a claim about the limiting distribution of forward chronological roots or the density of the basin. The ordinary real height and reverse binary fractional chart have distinct notions of resolution.

## CY-04. Logarithmic scale of a computational slice (PROVED LOCAL)

For x in S_n, write its states x_j=T^j(x), and s=number of odd steps before 1. Multiply the exact one-step ratios:

    1/x=2^-n 3^s prod_(j:b_j=1)(1+1/(3x_j)).
    log x = n log2 - s log3 - Delta(x),
    Delta(x)=sum_(j:b_j=1) log(1+1/(3x_j)) >=0.

All states before the first hit are distinct (otherwise the path repeats forever without reaching 1). All odd pre-hit states are >=3. Sorting them gives ith >=2i+1, so

    Delta(x)<=sum_(i=1..s) 1/[3(2i+1)] <= H_s/6 <= (1+log s)/6  (s>=1).

For s=0 Delta=0, x=2^n. Thus at fixed pair (n,s) all height addresses lie between

    exp(-H_s/6) 2^n/3^s <= x <= 2^n/3^s.

The additive logarithmic correction is uniformly O(log(s+1)), not a fitted law or an iid assumption. This is a precise logarithmic stratification of the equal-time slices, with binary divisions and ternary multiplications as separate clocks. It is conditioned on finite first hit, so cannot be used to assert the same correction for an arbitrary nonterminating path without a separate distinct-state argument and terminal value.

## CY-05. The arithmetic determinant, exact fermionic realization, and log decoding (PROVED LOCAL)

This is a DIFFERENT root spectrum from p_n. For each integer x in S_n take the cyclic shift U_x on C^x, U_x|j>=|j+1 mod x>. Form U_n=direct sum_(x in S_n) U_x, of dimension D_n=sum_(x in S_n)x. Then

    Z_n(z)=det(I-z U_n)=prod_(x in S_n)(1-z^x).

It has integer coefficients, and all roots are roots of unity, with marked multiplicities. This explicit cyclic-register choice, unlike the chronology isometry CY-02, is not itself the Collatz map. The roots of each factor are the x equally spaced phases. Standard exterior powers give the exact finite fermionic Fock-space formula

    Z_n(z)=sum_(k=0..D_n)(-z)^k Tr(wedge^k U_n),

the trace on antisymmetric k-particle sectors. This is a mathematical fermionic representation with occupation number, not a derivation of a physical force or physical conservation. Its dimension may be enormous; no efficient FPGA or quantum speedup claimed.

Two equivalent decoders retain arithmetic information:
- Multiplicity of each primitive d-th root = M_n(d)=#{x in S_n:d|x}. Recover indicator 1_(S_n)(x)=sum_(k>=1) mu(k) M_n(kx), finite sum, where mu is Möbius.
- For |z|<1,

    -log Z_n(z)=sum_(m>=1) a_n(m) z^m/m,
    a_n(m)=Tr U_n^m=sum_(x in S_n,x|m)x.

  Recover x 1_(S_n)(x)=sum_(d|x)mu(x/d) a_n(d). If Z_n=sum c_j z^j, c_0=1, the exact Newton/log-derivative recurrence is a_n(m)=-m c_m-sum_(j=1..m-1)c_j a_n(m-j). No numeric phase cancellation needed.

The polynomial evolution is explicit:

    Z_(n+1)(z)=Z_n(z²) prod_(y in S_n,y=2 mod3) (1-z^((2y-1)/3))
                     / (1-z)^[n=1].

The first-hit removal occurs only at n=1. For additive slice polynomials B_n(z)=sum_(x in S_n) z^x define the guarded transfer L on a polynomial F(z)=sum c_y z^y by L F=F(z²)+sum_(y=2 mod3)c_y z^((2y-1)/3). Equivalently with omega=exp(2pi i/3), L F(z)=F(z²)+(1/3) z^(-1/3) sum_(j=0..2)omega^(-2j) F(omega^j z^(2/3)); regard as formal monomials, with fractional exponents canceling under the root filter. Then B_(n+1)=L B_n-[n=1]z. For B(z,u)=sum u^n B_n(z) the exact formal recursion is B=z+u L B-u²z (operator on z variable). At u=1 the basin series is analytic in the disk, coefficients 0 or 1, and satisfies B=L B. This is the familiar inverse orbit generating function of Bell–Lagarias. The full candidate z/(1-z) also satisfies this; uniqueness in the admissible coefficient class is precisely the unresolved point.

## CY-06. Unconditional equidistribution of determinant zeros, despite possible missing integers (PROVED LOCAL)

Let nu_n be the empirical measure on all D_n roots of Z_n, counting multiplicity. For any half-open circular arc I, the number of x-th roots in I differs from x Haar(I) by at most one. Hence

    sup_I |nu_n(I)-Haar(I)| <= |S_n|/D_n <= 2/(|S_n|+1).

Distinct positive integers sum to at least k(k+1)/2. Moreover |S_n|>=2^floor((n-4)/6) for n>=4: use the binary unit subtree of CY-03 from 5; depth d has 2^d distinct odd children, each first hits in time t<=4+6d. Pad by initial even doubling 2^(n-t), so their first-hit times equal n and distinct odd cores ensure distinct seeds. Therefore the root-distribution discrepancy is O(2^-n/6). This is an unconditional exponential equidistribution theorem for the arithmetic determinant construction, not for the individual forward parity roots and not for all integers' termination. In fact its Fourier coefficient at fixed integer h!=0 is exactly a_n(|h|)/D_n and eventually zero, since the finitely many divisors of |h| either never hit 1 or have fixed finite first-hit times.

Hostile control: for the shortened 5x+1 variant the same arithmetic cyclic determinant exists and its roots converge to Haar as n->infinity even though there is a distinct cycle (accelerated 13->33->83->13, shortened returns to 13 in seven steps). Indeed each first-hit layer is finite and nonempty (2^n first hits at n), and its smallest address tends to infinity: each fixed finite set has only finitely many finite first-hit times. The elementary arc discrepancy bound <=1/min S_n then tends to zero without any growth theorem. Thus normalized zero spreading can conceal missing arithmetic components. The exact log coefficients and unnormalized degree marks cannot be silently dropped.

## CY-07. Relative logarithmic partition defect: unit-circle natural-boundary dichotomy (PROVED LOCAL with classical Pólya–Carlson)

Use sufficient lane L={12j+3:j>=0}, whose sufficiency is explicit in FO-02 and covered by Monks. Let L_good be members with finite first-hit time, L_bad=L minus L_good. For |z|<1 define

    Z_target(z)=prod_(x in L)(1-z^x)=(z^3;z^12)_infinity,
    Z_good(z)=prod_(n>=0) prod_(x in S_n intersect L)(1-z^x),
    Q(z)=Z_good(z)/Z_target(z)=prod_(x in L_bad)(1-z^x)^-1.

All products converge locally normally to nonzero holomorphic functions in the disk (sum |z|^x/(1-|z|^x) finite). Q has nonnegative integer coefficients by the restricted partition interpretation. Collatz iff Q identically 1. Its normalized logarithm at 0 gives

    log Q(z)=sum_(m>=1) d_m z^m/m,
    d_m=sum_(x in L_bad,x|m)x,
    1_(L_bad)(m)=(1/m)sum_(d|m)mu(m/d)d_d.

Here d_d means the coefficient sequence d indexed by d. If a least bad leaf b exists, Q=1+z^b+O(z^(b+1)) and log Q=z^b+O(z^(b+1)). No smaller signal exists in either series; exact logarithmic readout locates it. These are global coefficients, not finite-time estimates: unresolved at finite time need not be nonterminating.

One bad leaf implies infinitely many in the SAME sufficient lane. For a bad x in L put y=C(x)=(3x+1)/2=5 mod9, y odd, C the odd accelerated map. By FO-01, G(x)=4x+1 has same C successor and period nine modulo nine. For j>=0 set

    x_j=(2 G^(9j)(y)-1)/3 = c lambda^j - 5/9,
    lambda=4^9, c=2(3y+1)/9.

Every x_j is positive, in L, and shares the common future C(y), hence is bad. These are distinct. For t>0 small put L_t=log(1/(ct)), ell=log lambda. Since 1-e^-u<=u, sum the first floor(L_t/ell)+1 factors to get

    log Q(e^-t) >= sum_(0<=j<=floor(L_t/ell))(L_t-j ell)
                  >= L_t²/(2 ell).

Consequently Q(r) as r increases to 1 grows faster than every fixed power of (1-r)^-1 if Collatz fails. In particular Q is not rational. Its Taylor radius is exactly 1 since it is holomorphic in the unit disk but diverges at 1; its coefficients are integers. By Pólya–Carlson, its unit circle is a natural boundary. Thus the exact dichotomy:

    Collatz true: Q(z)=1, entire.
    Collatz false: |z|=1 is a natural boundary of Q and log Q.

The latter for log follows by exponentiating any hypothetical analytic continuation. This is a relative-partition analogue of Bell–Lagarias's known basin generating-function dichotomy; no claim of priority for a variant not comprehensively searched. It does not prove analytic continuation. It does give a concrete sufficient estimate: log Q(e^-t)=o(log²(1/t)) along any sequence t->0 would force Collatz. AF-05's proved conditional polynomial count can also yield a power-growth lower bound, but the single rail above suffices and avoids depending on quantitative inverse-tree estimates.

At finite time N define Q_N by replacing L_bad with L minus union_(n<=N) S_n. Q_N decreases coefficientwise to Q, and at real 0<r<1 decreases to Q(r), by monotone convergence of log products. An upper bound log Q_(N(t))(e^-t)=o(log²(1/t)) along any sequence, using actual certified slices and an independently derived time/height bound, suffices. One cannot substitute the normalized determinant zero measure (CY-06), or presume an unproved effective N(t) covering all small x. Fixed N always misses all x>2^N; the limiting analytic defect is not finite-time coverage. This is a precise target for the wavefront and its logarithmic construction.

## Ledger / next probe

CY-01–07 PROVED LOCAL within stated domains, with classical imports (especially Bell–Lagarias background and Pólya–Carlson). CY-R1 "all causal root polynomials have rational coefficients" REFUTED by n=6 Galois control. CY-R2 "Haar limit of arithmetic roots forces complete coverage" REFUTED as an inference by 5x+1. CY-C1 selected relative partition defect identically one / analytic extension / sufficient radial estimate OPEN (Collatz equivalent for exact extension). CY-C2 physical Newton cradle, energy interaction or literal particle model UNVERIFIED.

Next verdict-changing probe: bound the unnormalized guarded multiplicities across the causal polynomial tower, with the original integer addresses and first-hit clocks; prove a radial bound on the actual Q_N after an explicit clock schedule or find a source-specific continuation theorem for Q. The mere existence of a finite root or a reverse branch at each aperture is not global membership. Trace log and positive Möbius-recovered defect remain distinct from normalized spectra. TLICA: exact causal contact and source maps for marked finite slices, asymptotic spectral blindness demonstrated, global defect unresolved; no aggregated truth score.

Validation: probe.js, independent.py, VALIDATION.md. No existing code/archive/ledger/main edits, no sibling merge or manual CI dispatch. Full checkout DNS blocked; root/provenance/observer/ordinal/Lean/hosted CI not verified; independent analytic referee owed. Draft only per AGENTS.md.
