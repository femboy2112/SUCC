# PRINCIPIA HOROLOGIORUM GEMINORUM
## Native elliptic twin clocks, differential normalization and carried prime jets

Research only. Stacked on CONNEXIONIS OBSERVATORUM (#1084); read-only sister input GENESIS ARITHMETICAE (GA-05–09, #1061 at the exact pin in SOURCE_BLOBS). No new normality claim, no substitution for the authentic signed selected source. The actual arithmetic is the parent connection recovery, not a newly sampled walk.

**Result.** The 5/11 pair contains a 3/2 pair of finite elliptic return clocks, and their higher jets admit an exact, uniquely anchored *local* correspondence with the two adjacent native Talisman conic sheets via their invariant differential. There is no global rational isogeny between these curves. Nor is the 5/11 completion the full 2/3 completion; unwrapped lattice coordinates and carry are essential. We distinguish the two meanings of "clock": the finite prime-to-primary return order, and the entire primary-depth return history.

## HG-01. The two native sheets and their elliptic differential

GA-05 gives the rational comparison to the analytic tail, with constant 73 fixed by actual BBP moments. At integer clock n let

    x=16n-9, u=x+8=16n-1,
    y0²=(u-8)²-73, y1²=(u+8)²-73,
    v=(y1+y0)/2, w=(y1-y0)/2, z=w(v²-64)/8.

The two signed sheets are retained. Subtracting the conic equations gives vw=8u; adding gives v²+w²=u²-9. Hence

    (v²-64)w²=64(v²+9),
    z²=(v²-64)(v²+9)=v⁴-55v²-576.

Set X=2(z+v²)-55, Y=2vX. Then

    E_T: Y²=X(X²+110X+5329).

Indeed (X+55-2v²)²=4(v⁴-55v²-576) gives X²+110X+5329=4v²X. The inverse is v=Y/(2X), z=(X+55)/2-v², w=8z/(v²-64), y0=v-w, y1=v+w, u=vw/8. This is a birational chart, not the sign-forgetting product quotient. The projective smooth model supplies exceptional charts. At 5 and 11 the constant 73 is nonsquare, so both radicands are units at every integer clock. Each sign lifts uniquely from the unramified quadratic residue field by the simple-root Hensel criterion. Moreover v²-64 cannot vanish by the equation for w and 73 being a unit, and X cannot vanish by the X equation and 5329 being a unit. All 20 and 44 finite marked sheets, respectively, are checked exactly by the implementation.

Differentiate: z'=v(2v²-55)/z, so dX/dv=2vX/z. Also dv/du=(uv-8w)/(y0y1)=z/(y0y1). Thus, as an identity of differentials (extend across removable chart zeros),

    ω_T=dX/(2Y)=dv/(2z)=du/(2y0y1)=8 dn/(y0y1).       (1)

This is the essential native clock: the *adjacent, signed, differential* convolution, not a fitted golden recurrence. It uses the exact algebraic conic comparator and its native coefficients, not an identity between the comparator and the full analytic remainder. The parent analytic defect remains charged in the original source.

## HG-02. The golden Gaussian twin

The two identities

    (2+i)^3=2+11i, 5³=11²+4,
    φ^5=(11+5√5)/2, where φ=(1+√5)/2,

give the point P=(5,11) on E_G: Y²=X³-4 (the Gaussian norm gives the curve exactly). The golden identity follows by the Fibonacci recurrence for powers of φ. It labels this candidate; it does not by itself determine an elliptic map.

Both curves have good reduction at 5 and 11: their discriminants are respectively 16*73^4*(-9216) and -16*27*16. Exact point counts give

| p | #E_T(F_p) | #E_G(F_p) | ord(P mod p) |
|---|---:|---:|---:|
| 5 | 8 | 6 | 3 |
| 11 | 12 | 12 | 2 |

P mod 5=(0,1); its doubling is (0,-1), hence order 3. P mod 11=(5,0), hence order 2. At 5 the distinct counts rule out a Q-isogeny (good-reduction Frobenius trace equality for isogenous elliptic curves). Equality at 11 alone is not evidence for a global isogeny. We neither assume nor require a global algebraic map; other algebraic correspondences are not ruled out by this test.

Let m_5=3, m_11=2, R_p=[m_p]P, t=-X/Y at infinity. Exact chord-and-tangent addition gives

    t(R_5)=13153622415/21077984917,
    t(R_11)=-17270/5497,
    v_p(t(R_p))=1.

On E_G, write w=-1/Y, w=t³H; w=t³-4w³, H=1-4t^6 H³. The unique integral formal power series with H(0)=1 follows by coefficient recursion. Substitution gives

    ω_G=(1+(t/2)H'/H)dt,
    ℓ_G(t)=∫_0^t (1+(r/2)H'(r)/H(r))dr.

Invariance of ω_G under translations implies the local logarithm is additive: the derivative of ℓ_G(t(A+B)) with respect to either argument equals the corresponding invariant differential, and the constants are fixed at the identity. This is a local statement on the kernel of reduction. Its coefficients after t=pq have integral tails and ℓ_G(pq)/p=q+p times a 1-Lipschitz restricted series (proof as in HG-03). Thus v_p(ℓ_G(t))=v_p(t). In particular v_p(t([a]R_p))=1+v_p(a) for nonzero integer a, and the kernel of reduction mod p^k is the chart t∈p^k Z_p. Consequently

    ord(P mod 5^k)=3*5^(k-1),
    ord(P mod 11^k)=2*11^(k-1).

The joint return period for depths e,f (moduli 5^(e+1),11^(f+1)) is 6*5^e*11^f. This is an exact binary–ternary *return skeleton* coupled to genuinely quinary–undenary formal jets, not binary or ternary *primary* topology.

## HG-03. Canonical anchored normalization from the authentic differential

Fix the actual integer native base n and p=5 or 11. Use an auxiliary local disk coordinate q, n'=n+pq; this is not a replacement chronological trajectory. Let

    x_j=16n-9+16j, A_j=x_j²-73 (j=0,1),
    B_j(q)=1+32p*x_j/A_j*q+256p²/A_j*q²,
    f(q)=(B_0(q)B_1(q))^(-1/2),
    H(q)=∫_0^q f(r)dr,
    η_{p,n}(q)=H(q)/H(1).                               (2)

The branch of each reciprocal square root has constant 1. This is the Taylor expansion of the ratio of the coefficients in (1) at n+pq and n. Both sheet signs cancel in the ratio, *not* in the sheet-labelled carrier itself. No selection of an unobserved sign or reset of the physical source is needed: (2) works with each of the four sheet labels; the rational source and label set are retained. The actual base is not chosen to optimize cancellation.

**All-depth theorem.** η is a bijective isometry Z_p→Z_p and defines a compatible family of bijections mod p^e, for every integer n. For each f_m, v_p(f_m)≥m: the binomial expansion (1+s)^(-1/2) has denominators powers of 2 and B_j-1 has each degree d coefficient divisible by p^d. Thus the coefficient of q^(m+1) in H has valuation at least m-v_p(m+1), at least 1 for m≥1, and tending to infinity. Write H(q)=q+pG(q) for a restricted integral power series G; differences G(q)-G(r) are divisible by q-r. As H(1) is a unit and H(q)-H(r)=(q-r)(1+p integral), η preserves exact distances. Mod p η is the identity and at each ensuing digit there is exactly one lift: the increment p^k d changes η by p^k d modulo p^(k+1). Taking the inverse limit proves surjectivity and continuity of its inverse. The same coefficient bound permits exact evaluation mod p^e with f_m only for 0≤m<2e. The executable cross-checks the binomial expansion against the independent linear ODE 2(B_0B_1)f'+(B_0B_1)'f=0.

**Uniqueness qualification.** There are many abstract p-adic isometries fixing 0 and 1. Equation (2) is unique under the additional, source-derived requirement dη proportional to (1), η(0)=0, η(1)=1, in the analytic disk. The primitive constant follows by coefficient integration in characteristic zero, and H(1) fixes scale. Let Q(q) be the corresponding native point on a fixed marked sheet of E_T and let log_T be integration of its invariant differential in the kernel of reduction. Translation invariance gives

    η(q)=log_T(Q(q)-Q(0))/log_T(Q(1)-Q(0)).

The denominator equals p times a unit in the unramified quadratic ring (by (1)), with log values along one rational Z_p line. Even when individual curve coordinates are exceptional, the identity is a statement on the smooth disk. Define the normalized golden chart

    γ_p(a)=ℓ_G(pa)/ℓ_G(t(R_p)),
    N_{p,n}(q)=γ_p^(-1)(η_{p,n}(q)).                  (3)

By the integral logarithm estimate in HG-02 the golden map is a bijective isometry; its linear coefficient is a unit, not necessarily 1. Thus (3) is an isometry, unique with the two specified differential scales. The golden point has parameter t=p N(q), with formal log η(q) log_G(R_p). In the native translated local subgroup, log_T maps exactly onto log_T(Q(1)-Q(0))*Z_p; the formal group logarithm is injective on p times the unramified ring by the integral estimate. Equation (3) is the unique continuous group isomorphism on this line to the golden formal subgroup sending Q(1)-Q(0) to R_p: the integer multiples of the anchor are dense. This is a native *local* elliptic correspondence, not an isogeny over Q. The source n-dependence is visible in η, not swept into a universal scalar.

## HG-04. The binary–ternary multiplicative lattice

Your 5=2*3-1 and 11=2²*3-1 exactly identify the two unit relations

    2*3=1+5, 2²*3=1+11.

For unwrapped exponents (a,b) of 2^a3^b, the reduced multiplicative phase lattice is

    L(a,b)=(s,t)=(a-b,a-2b); reduce s mod 4, t mod 10.

Here 2 generates F_5^× and F_11^×. The determinant is -1, so on Z² the inverse is a=2s-t, b=s-t. After reduction the kernel is the inverse image of 4Z×10Z, index 40; retaining the two winding numbers makes reconstruction unique. Do not confuse these multiplicative phase orders 4,10 with the elliptic orders 3,2.

At deeper prime powers, 2 remains a primitive root: v_5(2^4-1)=1 and v_11(2^10-1)=1, hence elementary binomial valuation lifting gives orders 4*5^(e-1), 10*11^(f-1). Replace the reduced relation by the exact discrete logarithms c_{p,e}=log_2(3) modulo those orders (e≥1). The output lattice is (a+c_{5,e}b mod M_5,a+c_{11,f}b mod M_11). At depth two these logarithms are 7,88; 3^5-1=242=2*11², showing the delayed principal-unit rail at 11 is real. For any positive e,f the gcd of M_5,M_11 is 2 or 10, and the difference of c residues is odd and prime to 5 when the gcd is 10 (use c_{5,2}=7 mod 20 and c_{11,1}=8 mod 10; for e=1 the gcd is 2). Thus one may solve for b modulo the gcd and then a by CRT, proving surjectivity and kernel index M_5*M_11. This is a finite lattice normalization with carried winding, not a cross-characteristic formal group identification.

## HG-05. What the 2/3-adic target can and cannot mean

The closure of the cyclic golden joint clock is C_3 × Z_5 × C_2 × Z_11 by the periods above. Any continuous homomorphism from it to Z/2^k or Z/3^k kills the pro-5 and pro-11 components: their finite continuous quotients have orders powers of 5 and 11. The remaining finite components have at most one digit at 2 and 3. Even a continuous timestamp decoder agreeing with integer clocks cannot recover the full 2/3-adic realizations: L_j=6*5^j*11^j tends to zero in the joint clock topology, but v_2(L_j)=v_3(L_j)=1, not infinity. In particular the claimed uniquely continuous normalization into full Z_2×Z_3 is impossible from these two completed primary clocks alone. This does NOT rule out reconstructing them with the authentic integer lift, unwrapped winding, or an explicitly enlarged carrier. The finite modulus 6 is a legitimate native binary/ternary mark. The additional digits need additional source information. This is the reason "retaining all carry" is a mathematical condition rather than a bookkeeping preference.

## HG-06. Delivering the literal carried forces

Use CONNEXIONIS's actual two-rail recovery U_n^W, W=P,Q (here rail P is unrelated to the golden elliptic point P), 16 base, literal force r_n^W=U_n^W-16U_(n-1)^W. No selected-phase proxy, common fresh seed, or sign rectification. For p=5,11, let D_{p,n} be the running maximum denominator valuation of the literal two-rail forces (initial zero). For reduced rational x=N/(p^d b), p∤b, d≤D, define

    π_{p,D}(x) = N b^(-1) p^(D-d) mod p^D,
    a_{p,n}^W=π_{p,D}(U_n^W), f_{p,n}^W=π_{p,D}(r_n^W).

The reduction is additive at the envelope, because p^D x is p-integral. At a birth, the previous rational primary component is the element p^(D-Dold)a_old of the enlarged cyclic lattice. Thus exactly

    J=16 p^(D-Dold) a_old + f,
    a_new=J mod p^D, C=floor(J/p^D).                    (4)

At each clock keep the signed rational force (not just its local residue), clock, old depth, old charge, new charge, C, and complement

    K_n^W=U_n^W-a_(5,n)^W/5^D5-a_(11,n)^W/11^D11.

K is p-integral at both primes, and recombination recovers U exactly. The replay retains the original source rows, null constraints, actual births, all vertices and rational winding floor(U); complement includes other primes and integer components. This construction does not replace the inherited Gamma history, attention susceptibility or origin labels. It merely supplies an invertible enrichment of the parent exact carried history. Under (2)–(3) the primary delivery is exactly [16 p^(D-Dold)] applied to the old integer charge lift, plus [f]R_p, in the new quotient of the formal cyclic subgroup; equivalently it is nonlinear conjugation by η of (4) between the two labelled native disks. The lift choice at changed depth is the retained canonical charge representative plus separately carried integer C; a bare residue reduction would be the wrong functor. At depth D, a charge a corresponds to formal point [a]R_p mod p^(D+1). Independently mark n mod m_p; the finite elliptic clock exponent with desired torsion and principal residue is the unique ℓ mod m_p p^D with ℓ≡n mod m_p and ℓ≡m_p a mod p^D. This is a bookkeeping correspondence on the product, not an assertion that n itself equals ℓ. Depth-zero primary charge is zero while the torsion mark survives.

The normalized coordinate is an auxiliary local offset, not the actual n advanced into a future trajectory. Sign-pair labels are symbolic choices available at every base; both differential ratios and the primary integer code are independent of them, so the replay does not choose or materialize four redundant local jets. Recover original signs only where they were specified; the full label set remains admissible.

## HG-06B. Sister integration: CORRESPONDENTIAE AUREAE (AU-01–09)

While this branch was being written, sister #1061 advanced to the
read-only AUREAE pin in SOURCE_BLOBS. Preserve its split Gaussian 5
sheet, ramified golden 5 sheet, split golden 11 sheet, and unramified
native conic sheet. Its short-Weierstrass quarter-turn is an exact
map to the **opposite signed constant** curve, not a symmetry of the
same full curve. Our differential (1) is a different structure: it
integrates the original two-conic curve and maps its translated formal
line to E_G at *the same prime*. It does not equate those extensions or
discard AU-03's signed constant.

AU-02's multiplicative relative clock has order 2*5^k*11^(l-1).
HG-02's additive elliptic [n]P clock has period 6*5^k*11^l at
depths k,l as defined here. Neither replaces the other. AU-4's
valid period for its finite report is 4*5^k*11^l, hence a valid common
period with the full elliptic clock report at those depths is
12*5^k*11^l, by lcm. No minimal-period claim about the entire joint
set-valued report or actual chronological selected source follows.
In particular the AU report must retain its own signed sheet label,
relative unit rail and chronological exponent.

AU-04 supplies the genuine density-one 11-depth estimate; AU-05/06
give selected 5/11 primary character cancellation including the
shared period correction by splitting the ONE actual time into
five residue classes. AU-07 conditions at a growing but subcritical
finite clock resolution. Those estimates carry *unchanged* through
(2)–(4) if the characters are pulled back faithfully: for every
primary character e(h a/p^D), its expression in the native local
coordinate is e(h η(q)/p^D), or e(h γ_p(u)/p^D) on E_G.
These are identical at every row, with h, original prime threshold,
time, Gamma weights and seam marks unchanged. Thus the already
proved AU estimates for the same literal born-bank characters
apply also in their transported charts. This is equality of
observables, NOT a new independent estimate or permission to use
the raw formal coordinate itself as a linear character. The
implementation's full p-primary ledger is distinct from AU-05's
high born bank: apply this observation to the exact bank extraction,
not to an uncharged replacement.

AU-08 supplies a stronger hostile control: conditioning at full
resolution reconstructs time, while same-force suffix controls
preserve 3/5/11 marks and geometric clocks and nevertheless lock
completed phase. This is precisely why HG-05's winding firewall and
HG-06's absolute source/complement are indispensable, and why the
actual selected orthogonal cofactor/current of AU-09 remains OPEN.

## HG-07. Cancellation boundary and next discriminating probe

All the results above concern exact transport, local rigidity and obstruction to naïve normalization. They are not an inequality for the authentic high-ridge selected response. GA-01–03's late restart controls preserve native force and late envelope while changing the selected anchor; CONNEXIONIS's frame obstruction and source selection claim are not removed by any invertible local re-encoding. The 5/11 chart isometries only authenticate the primary coordinates given the signed source. At fixed depth they cannot distinguish other complementary primes or integer offsets; the explicit K makes this visible. Discarding a high jet aliases charges 1 and 26 at 5-depth 2, although they differ at depth 3. Mutation checks reject nonintegral residues, insufficient envelopes and noninvertible chart operators. These are discriminating local controls, not statistical evidence for π normality.

**Next lamp:** express the two literal signed primary numerators after the adjacent differential normalization in a *joint* transported susceptibility of the actual Gamma/attention receiver, keeping complementary CRT coordinates and absolute signed phase. Bound the signed selected numerator ridge (not just a reference average or a modular lift) and establish that the true zero-origin input cannot follow a coherent compensated chart path. The underlying GENESIS GA-09, AUREAE AU-09, EXPOSITIONIS selected ridge and CONNEXIONIS path-superposition gate remain OPEN. A uniform proof must beat the known same-force restart controls and preserve the analytic comparator debt. Pointwise invertibility is not cancellation.

## Reproduction

Python standard library only. From repository root:

    python -m unittest discover -s tests -p test_principia_horologiorum_geminorum.py
    python research/2026-12-25/principia_horologiorum_geminorum/probe.py
    python research/2026-12-25/principia_horologiorum_geminorum/probe.py --full

The compact receipt hashes eight canonical exact payloads; --full includes every rational in those payloads as [numerator,denominator]. See VALIDATION.md, CLAIMS.md, SOURCE_BLOBS.txt and SHA256SUMS.
