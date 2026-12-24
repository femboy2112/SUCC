# Native elliptic coalescence: higher-order rails, signed discrepancy, and height
2026-12-21 — research-only additive child of 02483afecd05226a0f98a581b34824718a6135b5 (#977), inheriting #976's actual Gaussian curve. No core, prior paper, canonical registry, Wiki, main or #975 edits.

## 0. Hole contract and provenance

Target T: every actual positive integer source n>2 reaches an iterate smaller than n. Convention: shortened T(x)=(3x+1)/2 on odd x and x/2 on even x, with reference cycle 1↔2. Induction over ALL positive integers would close Collatz; do not replace this with descent to a smaller arbitrary integer from a ternary-root-only induction. Under a cap an undecided orbit is UNKNOWN, not divergent.

Frontier: [Main XXXI A](../../../docs/integration/main_xxxi/FRONTIER.md), [RN-68–74](../../2026-12-14/principia_renormalizationis/CHEBYSHEV_SHADOW_DESCENT.md), [SX-01–04](../../2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md) give exact source-below gate and the local-only/height amplification obstruction. [ES-01–04](../../2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md) supplies the marked Gaussian curve and fold (1+i)^8=16. [CA-01–06](../../2026-12-20/principia_cohaerentiae_analyticae/COHERENT_BALANCE.md) preserves spectral types and restricts admissible readout complexity. These are not interchangeable clocks. No publication priority asserted for elliptic formal groups, parity conjugacy, Jacobi sums, Frobenius or CRT.

Rival A: equal finite-field points or increasingly small local derivatives force integer coalescence. Rival B: the hidden higher-order response is a conductor-carry rail; an apparent equality is only congruence until an independent height aperture precludes all nonzero multiples. A predicts impossibility of arbitrarily precise joint false closure. B predicts the explicit positive family in EJ-06. We also test ordinary-affine higher-jet blindness and characteristic-3 ordinary derivatives against independently computed rational multiplication maps.

Principal cut: replace a sampled finite-field point by the generic formal arc, observable modulo t^L, and retain its scalar endomorphism/action. This is a different instrument (formal completion, not more sampled points); it recovers higher primary information and the full marked affine word without a termination assumption. The new structural lemmas do not assert uniform selected depth growth. Remaining hole: a source-specific bound/payable signed height aperture making the RN/SX gate fire. Exact equality from a cofinal jet family is a criterion, not proof of its occurrence. Cheapest falsifier is the family EJ-06; fresh finite probes run on generic points, prime orientations, literal RN shadows, and hostile controls, with no fitted parameters.

Classical sources (theorem assumptions used below):
- Sutherland, [MIT 18.783 F25 lecture 8, §8.2 / theorem 6.18](https://ocw.mit.edu/courses/18-783-elliptic-curves-fall-2025/mit18_783_f25_lec08.pdf), Frobenius characteristic polynomial for a good elliptic curve over a finite field.
- Gross and Koblitz, [Gauss sums and the p-adic Gamma-function](https://annals.math.princeton.edu/1979/109-3/p06), Annals 109 (1979), 569–581, Morita gamma/Teichmüller normalization; for the sign in the positive-sum convention see algebra in EJ-01.
- Bernstein and Lagarias, [The 3x+1 Conjugacy Map](https://websites.umich.edu/~lagarias/doc/bernstein.pdf), 1996: the parity coding on Z_2 conjugates T to shift. We give the elementary finite-prefix comparison directly and do not import Haar typicality into an individual positive integer orbit.

## EJ-01. Gamma/Frobenius folding at the same Gaussian curve (PROVED LOCAL, classical ingredients)

E:y²=x³−x, discriminant 64; p odd, all statements below in good reduction. Char zero Gaussian multiplication gives (1+i)^8=16. Reduction at 2 is BAD; do not introduce a good-reduction formal group there.

Let chi be the quadratic character of F_p, zero at 0. The Frobenius trace a_p=-sum_x chi(x³−x). If p=3 mod 4 the x↦−x pairing gives a_p=0. For p=1 mod 4 choose a quartic character psi, psi²=chi; J=sum_u psi(u)chi(1-u). Substitute u=x² into sum_x chi(x)chi(x²−1); chi(-1)=1, chi(x)=psi(x²), and nonzero u has 1+chi(u) roots. Therefore a_p=−J−Jbar. By the Gauss-to-Jacobi quotient and nontrivial Gauss-sum magnitude (all three characters psi,chi,psi*chi nontrivial), J in Z[i], J Jbar=p. Both Re and Im are nonzero; 0<|a_p|≤2 sqrt(p)<p for split p>=5. This also gives the ordinary/supersingular split without an unverified CM reduction claim.

In a compatible p-adic embedding choose psi=omega^(-a) for a=(p−1)/4, omega the Teichmüller character. Use G(eta)=sum_x eta(x)zeta_p^x, i.e. positive sum. Gross–Koblitz G(omega^-j)=−varpi^j Gamma_p(j/(p−1)), varpi^(p−1)=−p, oriented by zeta_p. Thus

    J = G(psi)G(chi)/G(psi chi)
      = −Gamma_p(1/4)Gamma_p(1/2)/Gamma_p(3/4).

This is Morita p-adic Gamma, not Euler Gamma. The chosen p-adic embedding makes this J a unit; the ideal (J) corresponds to the OTHER reduction embedding. With J=A+iB, the explicit quotient map sends i to −A/B mod p; it has kernel (J) by norm/index, hence Z[i]/(J)≅F_p. For inert p, Z[i]/(p)≅F_(p²) by irreducibility of x²+1; (1+i) gives F_2 in the Gaussian lattice in characteristic zero, NOT good reduction at 2. Higher prime-power quotients are rings, not those finite fields. A complex CM isogeny kernel realizes the additive quotient, with multiplicative action from the endomorphism ring; do not identify it with a characteristic-p rational point set.

Let Phi be p-Frobenius. Its characteristic equation is Phi²−[a_p]Phi+[p]=0. In the split reduction i↦−A/B, the endomorphism −J has zero differential while −Jbar has nonzero differential. Both commute with Phi (i defined over F_p), and their sum/product give its characteristic polynomial, so (Phi−[-J])(Phi−[-Jbar])=0. Nonzero endomorphisms of an elliptic curve are isogenies, so no zero divisors under composition. Phi must be the zero-differential factor −J. Conjugate reduction reverses the orientation. Thus the Gamma ratio selects a prime factor of the carrier, not an arbitrary aesthetic twist.

The trace D_r=alpha^r+beta^r has D_0=2, D_1=a_p, D_(r+1)=a_p D_r−p D_(r-1) and D_m(D_n(a_p,p),p^n)=D_mn(a_p,p) by root powers. This spectral Chebyshev fold is distinct from the Lattès map induced by multiplication on E. Field size p^r and curve cardinality p^r+1−D_r are distinct. No physical or computational speedup claim.

## EJ-02. The higher-order carrier and sharp scalar jet separation (PROVED LOCAL)

Let t=−x/y be the uniformizer at O on E/F_p. Write F_p(X,Y) for the formal group law here (not the field; denote it F when unambiguous). It has F=X+Y+terms of degree >=2, inverse [-1](t)=−t. Write [m](t) for the power series of multiplication, [m](t)=m t+O(t²). The formal arc A(n)=[n](t) is NOT a finite-field point, and t is not the original BBP analytic tail or Chebyshev angle.

Frobenius sends t↦t^p. Its characteristic equation gives the **actual formal-group equation**

    [p](t)=F([a_p](t^p), −t^(p²)).
    inert p: [p](t)=−t^(p²) exactly.
    split p: [p](t)=H_p(t^p), H_p(w)=F([a_p](w),−w^p),
             H_p(w)=a_p*w+O(w²) has compositional inverse.

Set h=2 for inert or 1 for split; c=−1 or a_p mod p respectively. Then [p](t)=c t^(p^h)+... with c nonzero. For nonzero integer d=p^k u (p∤u), composition of multiplication maps, leading-power multiplication and coefficients in F_p imply

    ord_t [d](t)=p^(h k),
    leading coefficient = u*c^k mod p.                     (1)

The unit claim holds as stated for negative d too. F(X,−Y) is divisible by X−Y because the formal inverse is −Y; the quotient has constant term 1. Thus ordinary series difference A(n)−A(m) has exactly the same leading degree and coefficient as the formal group difference [n−m](t). When n=m both differences are zero; use order infinity, not a finite sentinel.

Define jets j_L(n)=A(n) mod t^L for integer L>=1 (retain degrees STRICTLY below L). Equation (1) gives

    j_L(n)=j_L(m)  iff  n=m or p^(h v_p(n−m))>=L
                 iff  n≡m mod p^k(L),
    k(L)=min{k>=0:p^(hk)>=L}.                                (2)

All residues occur, so there are exactly p^k(L) distinct scalar jets. Extending by compatible residues gives an injective continuous Z_p scalar action as a formal inverse limit; no literal infinite computation. In particular ALL Hasse derivatives (coefficients) agree iff the two scalar integers are equal; at any finite L, arbitrary positive aliases exist. Ordinary first derivative only gives n mod p, and in positive characteristic repeated ordinary differentiation need not see the higher monomials.

Constructive digit readout: at step j let a be the already recovered representative n mod p^j, 0<=a<p^j. The coefficient of t^(p^(hj)) in A(n)−A(a) is c^j*(n−a)/p^j mod p (including zero when divisible by another p). Divide by c^j to recover the next ternary/prime digit. Induction decodes n mod p^k from L=p^(h(k−1))+1 for k>=1. This aperture is sharp for all scalar residues: n and n+p^(k−1) alias just below it. This uses known scalar prefixes, not arbitrary time-dependent readout.

At p=3 specifically [3](t)=−t^9, and multiplication by 3^s gives EXACTLY

    [3^s k](t)=(-1)^s ([k](t))^(9^s).

Coefficients of F_3 are fixed by Frobenius; replace exponent d by d*9^s and multiply by (−1)^s. The full coefficients can be moved up or down the scale ladder with the recorded s. There is no cancellation and no loss; an unread low-order observer sees zero. At selected odd primes this is a genuine higher-order version of the carried elliptic spectral fold.

The exact rational-function oracle in probe.py does not compute the predicted valuations. It uses chord/tangent formulas on the generic point, X(x),y Y(x), and calculates ord of −(X_n/Y_n−X_m/Y_m)/y from rational polynomial degrees (x has pole order 2, y pole order 3); the LC ratio gives the leading coefficient. Independently checks the p=3 tripling identity (x^9,−y^9), split/inert leading orders, reversed signs, equal maps, and decoded residues. Only sampled pairs are checked, while (1)–(2) are proved.

## EJ-03. Two-port marked word compiler (PROVED LOCAL)

For a chronological word e_j∈{0,1}, j=0,...,r−1, let s=Σe_j, s_j=Σ_(i<j)e_i and B=Σ_j e_j 2^j 3^(s−s_(j+1)). The shortened affine replay satisfies

    2^r T_w(n)=3^s n+B.                                     (3)

This is legal for the actual word of n, otherwise merely a chosen formal affine operator. It has higher ordinary derivatives zero on its fixed cylinder, and different words 10 and 01 have the same slope 3/4 with different B. Merely retrieving all ordinary derivatives of positive order fails.

Over F_3 use independent formal carrier and marked impulse Q,G in the formal group. Cleared map is [3^s]Q ⊕ [B]G. Evaluating the two independent variable axes measures [3^s](t) and [B](t); no fake claim that the single physical orbit supplies an independently varied input. For r>=1, s<=r and 0<=B<=3^r−2^r (recursive B_(j+1)=3^e B_j+e 2^j, all-odd extremum). By (2), L=9^(r−1)+1 gives residues mod 3^r; the first residue determines s (0 means s=r), the second determines B exactly. Decode first bit e_0=B mod 2. Remove e_0*3^(s−1) if it is 1, divide by 2 and reduce s by e_0; repeat until r bits are emitted. This is exact since all other summands carry 2^j and 3 is odd. Therefore a finite declared two-port all-order jet aperture distinguishes every chronological word, including words with equal slopes. It authenticates the chosen affine operator and chronology, not the realization of such a word on a specific n. A bounded positive integer history must still be checked under actual parity.

The scalar aperture is sharp; no minimum for the two-port *word* problem is claimed. The witness exhausts words through depth 10 in residue-signature form using (2), not by materializing doubly expensive degree 9^9 formal series. Mutate one bit at depths <=5; each signature must change.

## EJ-04. Native discrepancy equation, binary/ternary exchange, and signed seam (PROVED LOCAL)

For actual x_j=T^j(x), y_j=T^j(y), positive integers first, or rationals with odd denominators, fix an odd positive scale d clearing both starting denominators and all differences during the shared prefix. For the RN reference q in {4,1/3}, choose d=1 or 3 respectively; d=3 works throughout because after the first tick q becomes integral. In a shared legal prefix no new denominator survives except possibly the stated odd scale (halving preserves odd-denominator domain with parity-correct branch). Let D_j=d(x_j−y_j) when this is an integer. For shared bit e_j, D_(j+1)=3^e_j D_j/2, and D_j remains integral under the common parity. If D_0≠0, r=v2(D_0) is exactly the number of initial common bits (proof: valuation drops one until odd; then next parities differ). For k<=r, s_k=sum_(j<k)e_j:

    D_k=3^s_k D_0/2^k,
    v2(D_k)+k=v2(D_0),
    v3(D_k)−s_k=v3(D_0),
    ord_t [D_k](t)=9^s_k ord_t [D_0](t) at p=3.              (4)

At unequal parities, with d=1 for integer pair, the exact signed impulse is

    2D_(j+1)−3^f_j D_j=(e_j−f_j)(2x_j+1),

where e_j=parity x_j and f_j=parity y_j. It is nonzero odd iff the next branches disagree; the full formal arc sees it. Telescoping gives convolution
2^r D_r=3^S D_0 + sum_j 2^j 3^(S−S_(j+1)) (e_j−f_j)(2x_j+1),
S=Σ f_j. Dropping this signed seam replaces actual dynamics by an autonomous linear shadow, and even all multiplicative jets of the selected branch could miss it. For fixed odd denominator d use d(2x_j+1) with the same clearing caveat. A finite p-adic aperture can miss a nonzero seam divisible by high p-powers; binary parity sees the branch difference. Distinct selected paths with infinitely many common bits would force D_0 divisible by every 2^k, hence D_0=0. Distinct finite paths can share arbitrary prefixes, so this assertion is not a recurrence theorem.

## EJ-05. Native RN odd shadow pays ALL apparent ternary depth (PROVED LOCAL)

For actual positive integer u, choose q=4 for even u or q=1/3 for odd u as RN-68, not an arbitrary cycle reference. Clear the odd denominator, D0=u−4 or 3u−1 respectively (d=1 or 3). Exception u=4 is exact capture. For all others r=v2(D0)>=1 and k=D0/2^r odd. At terminal shared depth r, y_r=t_* in {1,2}. The count is s=floor((r−1)/2) even-reference or s=1+floor(r/2) odd-reference. Thus D_r=3^s k and

    T^r(u)=t_* +3^s k/d.

This recovers the actual RN-70/SX formula, NOT the different cycle-shadow q=1 or 2. The next parity differs. In the odd case 3u−1 is a 3-adic unit, so k is a 3-adic unit and k ≡ −(−1)^r mod3. Therefore

    ord_t[D_r](t)=9^s,
    first nonzero coefficient = (−1)^s k ≡ −(−1)^(s+r) mod3.

Both depth and this signed leading coefficient are predetermined by the common word. For the *unscaled* terminal integer difference in the odd case, the order is 9^(s−1); do not read a spurious gain from denominator clearing. Higher layers above that known first jet recover k, but no raw ternary suppression signals integer contact. In particular 1/3 cannot be encoded by a characteristic-3 inverse [3] formal germ: [3] is noninvertible as a formal coordinate. Clearing is load-bearing. At 107,r=6 the exact endpoint is 137 (not descent); at u=2308,r=8 it is 244 (local descent, not below sources 27,31). These native controls survive.

## EJ-06. Joint finite jet/height certificate; a sharp no-go (PROVED LOCAL / REFUTED shortcut)

For a common prefix of length r and s odd activations, suppose endpoint jets of cleared differences vanish modulo t^(L_p) in a finite set of DISTINCT odd primes p (include p=3 if desired, all good reduction). Set e_p=k_p(L_p) from (2) and take

    M_eff=2^r * product_(p) p^max(0, e_p−s*1[p=3]).          (5)

Equations (2),(4) and CRT show M_eff|D0. Thus if an independently certified |D0|<M_eff, D0=0, the two sources are genuinely equal and can share the future. Equivalently the endpoint discrepancy is divisible by 3^s times the odd part of M_eff. For an integer reference already reaching 1 this gives a genuine capture certificate; for RN odd q=1/3, D0=0 is impossible at a positive integer, so the joint premises cannot hold. Source-below descent is different: use positivity and the exact endpoint t_*+3^s k/d<n, with reference to the ORIGINAL source. More general marked residues can reconstruct k in an interval shorter than the effective odd modulus: CRT on its primary residues, unique integer in the interval if present. Formula (3) or RN supplies the signed endpoint. Do not infer the height interval from the same congruence.

Sharp counterfamily for arbitrary finite apertures: choose squarefree prime bank plus required powers as in (5), q=1, r>=1, and u=1+M_eff times any positive odd multiplier coprime to 2. The reference parity word through r is shared, endpoint difference is nonzero and satisfies all declared jets, and at multiplier 1 equality holds at the height threshold. At p=3 raw terminal congruence for e_3<=s is FREE. Taking bigger jets (even every finite derivative order tested so far) permits a larger positive alias, not an infinite fixed-source result. For the exact odd RN shadow no extra 3-primary conductor exists before the fold; full terminal jet is not zero as EJ-05 proves. Explicit finite controls u=1+2^r(3*5*7)^k, r in {1,2,7,16,31,64}, k in {1,2,4}; same next-word depth, jet apertures L_3=9^(s+k), L_5=5^k, L_7=49^k. Endpoint difference 3^s(3*5*7)^k!=0. Equality in (5)'s height threshold demonstrates necessity of strictness. These are not counterexamples to eventual Collatz termination; no later orbit or global fate is assumed.

The new observation supplies no independent bound on |D0|. It characterizes exactly what a jet bank really buys. No arbitrary finite-order derivative approach can certify capture without the height/winding contract. At a fixed finite field, even all rational point observations can alias multipliers: E(F_3) has four points all of order <=2, hence [1] and [7] agree there; their formal jets differ first in degree 9. A true cofinal formal jet closure does distinguish them.

## EJ-07. Literal BBP conductor jets: same algebra, separate statistical target (PROVED LOCAL)

Retain authentic r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2), U_0=0, U_n=16U_(n−1)+r(n). Source: observational_succ/bbp_natural_carrier.py and succ_internal_matrix_walk.py at the pinned parent.

Let D_n=lcm of the reduced denominators of r(1)..r(n), D_0=1, A_n=D_n U_n. Then
A_n=16(D_n/D_(n−1))A_(n−1)+D_n r(n).
The swept jet arc [A_n](t) obeys this affine recursion in the formal group at each good odd prime; the factor 16 has its native Gaussian representation on the characteristic-zero curve and is prime-to-p. At p=3 a conductor birth p^e transports the full formal difference by the exact 9^e scale reindexing of EJ-02 plus a prime-to-3 multiplication. At any p odd the leading-order exponent transport is p^(h e). One cannot use an inverse formal endomorphism of a p-multiple without unfolding the marked composition and paying its conductor.

For two unwrapped BBP seeds differing by integer c≠0 and identical force, A'_n−A_n=16^n D_n c. Its local depth growth is v_p(D_n)+v_p(c), entirely forced by common-conductor multiplication. On the real circle these integer-shift seeds have identical fractional phases (not a nonnormality counterexample); they have distinct unwrapped origin and winding. Thus increasing raw elliptic jet agreement does not, by itself, measure signed Weyl cancellation. To reach normality apply source-relative primary observables with known conductor depth removed, keep literal signed carries and true origin, and bound the actual selected fixed-h average; no such bound proved here. The 128-step replay compares two pinned source implementations and the third direct recurrence, not external pi digits.

## EJ-08. Persistent ternary first-jet rail: signed one-sided descent beyond the SX aperture (PROVED LOCAL)

Here the comparison is explicitly the integral cycle y_j in {1,2}, alternating y_(j+1)=3−y_j. It is NOT the RN layer-one reference q in EJ-05. Start at actual positive u, choose y0=u mod3 if it is nonzero. Observe the *literal* first scalar jets, which equal y_j mod3 precisely when x_j≡y_j mod3. Suppose they agree at times 0..L inclusive. Assumption is an achieved finite window, not a forecast. Every x_j>=y_j (least positive representative of its class). If y_j=2 then x_j MUST be even for j<L: an odd actual step produces (3x+1)/2≡2 mod3, whereas y_(j+1)=1. When y_j=1, either parity produces residue 2. Thus the only allowed mismatched parity during this window is x even at y=1; it is dissipative, not arbitrary.

Let D_j=x_j−y_j>=0, e_j actual parity, and b_j=1 precisely at y_j=1,e_j=0 (zero otherwise). Direct subtraction in the three permitted cases gives

    2 D_(j+1)=3^e_j D_j −3 b_j.                            (6)

For S_j=sum_(i<j)e_i, the native accumulated signed reset is

    2^L D_L = 3^S_L D_0 − R_L,
    R_L=3 sum_(j<L) b_j 2^j 3^(S_L−S_(j+1)) >=0.          (7)

Proof by induction with R_(j+1)=3^e_j R_j+3 b_j 2^j. The term is oriented, selected and not a Haar/reference average. All odd activations must occur on y=1 ticks, so S_L<=ceil(L/2) for y0=1, floor(L/2) for y0=2. For any two-tick block in the achieved window, D_(j+2)<=3D_j/4. The two actual branch words need not be the same as the reference; this is not an RN shared-prefix theorem.

For original n>2 and actual prefix u=T^j(n), the new independently checkable sufficient gate is

    2^L(n−y_L)>3^S_L(u−y0)                               (8)

using only checked first-jet alignment, actual odd activation count, original source height and time. It implies T^(j+L)(n)<n by (7); retaining R_L sharpens it to the exact transport gate, not a claim of independent proof leverage from evaluating the endpoint. Without actual count use the explicit upper bound on S_L. If 3^S_L D0<3*2^L, D_L<3, and since divisible by 3, D_L=0: capture. In particular an infinite alternating first-jet suffix (equivalently y_j mod3 after an initial time) implies capture: two-tick contraction drives D down to 0 by discreteness. Conversely any terminating trajectory eventually has that suffix. Universal *eventual* alternation is equivalent to Collatz, not proved or asserted to be easier. The finite gate is useful without assuming such an infinite tail.

**Higher-jet reset:** if D_j≠0, v3(D_j)>=2, and next parities differ, then for y=1 we have 2D_(j+1)=D_j−3 so v3(D_(j+1))=1; for y=2 (actual x odd) we have 2D_(j+1)=3D_j+5 so v3(D_(j+1))=0. Hence a deep matched jet is reset abruptly to first differing degree 9 or 1. Two consecutive matches modulo t^10 (v3>=2) force identical next branch, even without a separate direct parity inspection. An arbitrarily long succession of such high-jet matches supplies that many binary agreement bits; an independently paid height aperture then certifies contact. Do not equate one high derivative match with sustained coherence: x=10, y=1 matches first jet for one tick but exits at the next. Coalescing paths can cross at a mismatch (x=4 vs y=1 both send to 2), so reset statements explicitly require deep nonzero D_j, excluding D_j=3.

**Exact native strict-gate witnesses.** RN-72 reports u=2308 from n=27 at time 46 and n=31 at time 43, r=8 and SX endpoint 244, local-only. At SAME prefix choose y0=1 (u≡1 mod3), not RN q=4. Actual 13-tick window:

    2308, 1154, 577, 866, 433, 650, 325, 488,
    244, 122, 61, 92, 46, 23.

Residues alternate 1,2 throughout this window, actual S_13=4, y_13=2. The one-sided upper bound is 2+81*2307/8192 = 203251/8192 <25<27<31. Thus (8) fires below both actual original sources whereas SX at that prefix is silent. Exact replay verifies 23 and signed R_13=14835. This certifies actual descent with a different, longer achieved aperture that survives the first RN mismatch; NOT a claim that SX never fires elsewhere, nor an asymptotic result. Note (8) would be invalid on arbitrary trajectories; the forbidden odd step at y=2 is the discipline that fixes the sign. Fresh held-out scans over positive ternary roots, bounded prefix/window lengths, compare same-prefix SX and (8), with positive calibration and a broken first-jet alternation control.

This pays a small novelty tax: the earlier binary gate assumes shared parity with its reference for r ticks; the new gate allows a rigorously one-sided class of mismatches, measured by a ternary elliptic first-jet rail, and fires on an explicit old local-only obstruction. It is a stronger instrument on that witness, not global dominance (both gates have different successful windows). The high-order jet reset characterizes which departures break the deep agreement, and why merely throwing all higher derivatives into an average loses the signed information. Still OPEN: prove every actual source has an achieved window whose signed height budget pays (8) or another valid gate. A finite first-jet trajectory is not the entire return theorem.

## EJ-09. Global ternary-rail stall rent (PROVED LOCAL / conditional necessary bounds)

After at most finitely many initial halvings of a positive multiple of 3 and its first odd step, the trajectory is a ternary unit (a unit stays a unit). Within one more step it attains residue 2. Sample actual successive visits to residue 2, including a repeated residue 2 after one odd step. Every return block has exactly one of three types, with D=x−2>=0 at input and output:

- stall S: odd at residue 2, return in one tick; 2D'=3D+3.
- loop L1: even at residue 2 then odd at 1, return in two ticks; 4D'=3D.
- loop L0: even at residue 2 then even at 1, return in two ticks; 4D'=D−6.

These are the complete possibilities, directly from T and its residue law. Until capture D>=3. Thus stall D'<=2D; L1 D'<=3D/4; L0 D'<=D/4. If c stalls and l1,l0 loops have been actually observed, write l=l1+l0. A finite certificate of capture is

    D_start 2^c 3^l1 < 3*4^l,                              (9)

since D_end<=D_start 2^c 3^l1/4^l and D_end is a nonnegative multiple of 3. The product bound need only be applied up to first capture; if an earlier block reaches D=0 the claimed capture already holds. This is a coarser global signed-height gate admitting stalls, not a uniform firing statement. The independent stall_probe.py confirms the three exact cases, product bound and finite positive controls on 4,999 starting residue-2 points with a 40-block cap. A further coarsening replacing l1 by l had zero strict-capture certificates in that exploratory scan; keeping the all-even skip distinction buys 51 scope-limited strict-budget certificates. See STALL_RECEIPT.json for executed refined result.

For a hypothetical nontrivial positive cycle sampled at residue-2 returns, D_min>=3. Each stall factor is 3/2*(1+1/D)<=a=3/2*(1+1/D_min), so a necessary cycle constraint is c log(a)>=l1 log(4/3)+l0 log 4 (by telescoping log D over a period). For a non-eventually-periodic trajectory never capturing, D tends to infinity along these samples, because otherwise a bounded integer recurs and determinism gives periodicity. For every epsilon>0 take a sufficiently late start with stall factor <=3/2+epsilon. Over all subsequent finite prefixes,

    c log(3/2+epsilon) - l1 log(4/3) - l0 log 4
       >= log(3/D_start).

In particular liminf c/(c+l) >= log(4/3)/log 2 when the block index tends to infinity (let epsilon↓0; l0 term only strengthens). This is a pointwise NECESSARY stall-density constraint on a hypothetical divergent/nonperiodic orbit, NOT an assumed average for typical integers and NOT an exclusion theorem. The original tick clock is c+2l, not c+l. Its corresponding necessary stall-tick fraction is at least log(4/3)/(2 log 2−log(4/3)). In a cycle c/(c+l) must be at least log(4/3)/log((4/3)*a); any L0 returns impose strictly greater rent. This exact accounting suggests a further target: a native upper bound on selected stall rent (or a signed budget paid by a compatible smaller source), not arbitrary eventual ternary alternation. The constraint alone does not establish such a bound.

## Verdict and next lamp

EJ-01–09 bank the exact Gamma/Frobenius-to-formal-jet compiler and calibrated higher-order rail conservation. Compared with the old finite point view it dominates for reconstructing the marked scalar or operator at a declared prime aperture: recovers lower observations, exposes precisely their missing primary information, independently checked difference coefficients reject the ordinary-derivative hypothesis. This is a finite-observer theorem and a new explicit instrument, not universal descent. At fixed p its information is exactly the corresponding p-adic congruence, not an independent witness to another statistical law.

Next hole: for each actual positive source n>2, use its unmodified trajectory and a declared independently bounded observation to force signed source-below contraction despite all live RN-72/SX controls. In particular derive a joint estimate for residual normalized k and source growth, not a marginal high-jet frequency. The weakest hoped-for advance is an extension of EJ-08's nonvacuous signed-window gate to a source-complete family; universal firing needs separate proof. On the BBP side target fixed-character signed cancellation at time-first limit with forced prime conductor gain removed. Local Bessel/jet flattening is not selected zero atom exclusion. No numerical proof of divergent or exceptional orbits, no claim of new classical theorem priority.

Diagnostic vector: contact=literal source and declared generic arcs; source map=marked denominators/parity/sign/orientation plus height; path=finite scalar/operator reconstruction resolved, global selected recurrence unresolved; probes=exact rational generic-point and integer controls; independence=chord oracle vs formal leading-degree proof vs integer residue/trajectory replay (shared curve and sources disclosed). Not a truth score.
