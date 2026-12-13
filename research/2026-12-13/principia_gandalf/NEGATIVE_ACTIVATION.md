# PRINCIPIA GANDALF XI — signed Collatz activation, Hurwitz finite parts and the arithmetic square

2026-12-13. Additive continuation of [GA-50–55](TOTAL_CUCC_CENTER.md), parent efa87061663a538816d690fb0d7796dc87a1fc7d, on draft PR #921. Author's moonshot: negative integer Collatz cycles may be load-bearing to forward arithmetic support in the same sense that negative zeta values encode the order of arithmetic/algebraic activation. Steelman: construct a literal marked positive support rail anchored at a signed periodic Collatz state, extract its regularized moments without changing its integer source, and test whether the same arithmetic obstruction seen in CUCC's quadratic geometry appears in the zeta boundary coefficients. Separate sign, integrality, actual positive itinerary, and termination.

## Provenance / concurrent updates

Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408, unchanged during initial and pre-write checks. AGENTS.md read. The recent PR inventory through #921 includes #920 BIFURCATIONIS, #919 TRANSDUCTIONIS, #918 HOLOGRAPHIAE, #917 VACUI, #916 FIBONACCII RECURSIVA, #915 QUADRATURAE, #914 CURVATURAE, #912 ACTIONIS and #907 CYCLOTRONIS. This session specifically read the updated #915 head 02f7ad5da71d812d0414cc69ff19599f4f0ed90b, [README, QD-01–04 and QD-06–08](https://github.com/femboy2112/SUCC/blob/02f7ad5da71d812d0414cc69ff19599f4f0ed90b/research/2026-12-12/principia_quadraturae/README.md), including the exact periodic denominator q as an obstruction order, square discriminant group and Oily finite part. The new q^2 denominator identity below is a scalar Hurwitz/Green detector, not a recertification of the full discriminant pairing or its group gluing. The QD-04 block return order and the repetition-index order below are different clocks. Read #916 [FIBONACCII RECURSIVA](https://github.com/femboy2112/SUCC/blob/research/principia-fibonacci-recursiva-2026-12-12/research/2026-12-12/principia_fibonacci_recursiva/README.md) by named branch (blob c825c89162b53f67d8848f6fd6c0b0da1e61d3f9); initial pinned-head content lookup returned 404, so do not claim the branch read is independently pinned to that failed lookup. FR-02's analytic excess and source/continuum distinction are relevant, not a Collatz proof. Read #907 at 2afade5eb4fae9918c66f144330ac5a2e61b6e91, [CYCLOTRONIS](https://github.com/femboy2112/SUCC/blob/2afade5eb4fae9918c66f144330ac5a2e61b6e91/research/2026-12-12/principia_cyclotronis/README.md), especially its source-marked root and coefficient coverage firewall. No sibling merges or modifications. Donor claims not independently audited in entirety.

Earlier dialogue recovered the negative-zeta activation kernel 1/(exp(t)-1)-1/t, parity of Bernoulli coefficients, and the distinction between a finite part and positive counting mass (Oct 6–8, Oct 31 and Dec 9 discussion). Read GA-03–05, GA-08, GA-31–39 and GA-45–55 for the inverse Hamiltonian, parity-word construction, objective completion and joint moment ledger. The literal signed Collatz cycles below are checked by direct replay. Classical references: Bernstein–Lagarias, [The 3x+1 conjugacy map](https://doi.org/10.4153/CJM-1996-060-x), for the 2-adic parity bijection (our finite cylinder proof already established in GA-38); NIST DLMF [25.11.14](https://dlmf.nist.gov/25.11.E14), [25.11.15](https://dlmf.nist.gov/25.11.E15), [24.4](https://dlmf.nist.gov/24.4), [24.8.1](https://dlmf.nist.gov/24.8.E1) for the classical Hurwitz values, multiplication, reflection, finite difference and Fourier expansions. No priority claim for classical ingredients or a complete literature audit.

## GA-56 — signed periodic anchors and exact forward support rays [PROVED LOCAL]

Extend the literal shortened Collatz rule to Z and to Z_2: C(x)=(3^b x+b)/2, b=x mod2 in {0,1}. On integer x<0 the output remains negative, x=0 is fixed, and x>0 remains positive. In particular reflection is not a legal path between signs: for positive x, -C(-x)=(3^b x-b)/2, the minus-one rule, not C(x).

Use any nonempty marked parity word w of length m with s>=1 odd bits. Set A=2^m, B=3^s, c=P_w(3)>0. The common relation Ay=Bx+c is necessary and sufficient for the actual finite word on integer x,y, now of either sign: reduce modulo 2 to determine the first bit using c=b_0 3^(s-b_0)+2 c_tail; divide the resulting even numerator and repeat. This extends GA-38 without changing the positive rule. The unique rational affine fixed point is

    a=c/(A-B)=p/q, gcd(p,q)=1, q>0.

Since A-B is odd and prime to 3, q is coprime to 6. The same parity induction works for rationals in Z_2, so a realizes the repeated word and is periodic there. Every intermediate periodic state has the same reduced denominator q: multiplication by 3^b and division by 2 are units modulo q, and the integral injection does not change the numerator's coprimality. An actual signed integer periodic orbit occurs iff q=1; if the word has repeated periods, its primitive period can be smaller than m. Its sign is negative for B>A, positive for A>B. The all-zero word has fixed point 0 and is a separate boundary case (B=1); it is not included in the nonzero-word claims.

Repeat w k>=1 times. Composition gives the exact relation

    A^k y=B^k x+(A^k-B^k)a,
    x=a+A^k t,   y=a+B^k t.

All admitted common lift coordinates t are characterized by integers j with

    t=j/q,  A^k j=-p mod q.

Indeed q x=p+A^k j and q y=p+B^k j; since A=B mod q, the two integrality congruences coincide. Conversely a legal integer input satisfies q x-p divisible by A^k by its actual binary word cylinder; this follows also by multiplying the affine relation by q and using coprimality with B^k. Thus the full bilateral integer cylinder is one shifted lattice t=alpha_k+Z, where alpha_k=j_k/q, j_k is the representative in {1,...,q} of -p A^(-k) mod q; for q=1 take j_k=1. For q>1, j_k is a unit, 1<=j_k<q. The phase has exact additive order q. Its evolution j_(k+1)=A^-1 j_k mod q has exact period ord_q(A) if q>1, period one at q=1. This is a repetition-index clock, not automatically QD-04's block fractional-return order.

For k sufficiently large that min(A^k,B^k)>|p|, t>0 gives actual positive x,y and t<0 actual negative x,y. The t=0 point is admitted iff q=1, in the sign of a. Every positive half-rail point is generated by the same literal word w^k, not by substituting a negative trajectory for the positive source. For B>A, x>0 implies y>x on this cylinder; the negative a is the real repelling affine boundary. For A>B, t>0 gives y<x; the positive a is the contracting affine boundary. Both cases are exact. For q=1 and a=-h<0, the whole positive word cylinder once A^k>h consists of x=A^k n-h, y=B^k n-h for n>=1.

Explicit negative cycle anchors (direct signed replay; not a claim these are the only negative cycles):

| a | primitive shortened word | A | B | c |
|---:|---|---:|---:|---:|
| -1 | 1 | 2 | 3 | 1 |
| -5 | 110 | 8 | 9 | 5 |
| -17 | 11110111000 | 2048 | 2187 | 2363 |

For -5, k=n=1 gives 3->5->8->4. For -17, k=n=1 gives source 2031 and endpoint 2170. The -1 rail is the familiar all-odd growth family. Negative periodic words support unbounded finite expanding trajectories, not actual positive-to-negative transitions.

## GA-57 — zeta activation order on the actual common displacement lattice [PROVED LOCAL with classical Hurwitz identities]

On the positive t-ray the normalized oriented displacement is (y-x)/(B^k-A^k)=t=n+alpha_k, n>=0. This normalization retains the marked word, anchor and scale; use the oriented ratio also in the contracting case. For u>0 the heat kernel and its Laurent germ are

    K_alpha(u)=sum_(n>=0) exp[-u(n+alpha)]
              =exp(-alpha u)/(1-exp(-u))
              =1/u+sum_(r>=0) (-1)^r zeta(-r,alpha) u^r/r!.

Proof from the Bernoulli generating function u exp((1-alpha)u)/(exp(u)-1), reflection B_j(1-alpha)=(-1)^j B_j(alpha), and zeta(-r,alpha)=-B_(r+1)(alpha)/(r+1). The expansion is local at u=0, no sum of ordinary divergent positive powers claimed. In particular FP at u=0 of (-partial_u)^r K_alpha(u) is zeta(-r,alpha); the leading pole is r! /u^(r+1), with no other negative powers after differentiation. For r=1, the unnormalized absolute displacement sum with cutoff exp(-epsilon |y-x|) has finite part |B^k-A^k| zeta(-1,alpha), by scaling u=epsilon |B^k-A^k|. The marked signed version uses B^k-A^k with its sign. Specify cutoff and units before comparing finite parts.

The literal activation-order identity is

    zeta(-r,alpha)-zeta(-r,alpha+1)=alpha^r.

It follows by removing the first lattice point from the convergent heat sum, or the Bernoulli difference law. Thus the negative indices are precisely successive polynomial moment responses to advancing the same marked activation boundary. At q=1, alpha=1, K_1=1/(exp(u)-1), recovering the earlier zeta origin germ and all ordinary negative-integer values. At q>1 the shifted Hurwitz values retain the fractional offset. For a genuine negative integer cycle, once k is sufficiently large, its positive expanding ray has normalized first displacement finite part zeta(-1)=-1/12 exactly. This is a source-derived identification of the same finite-part kernel, not a proof that negative cycle states are physical negative mass.

## GA-58 — inverse Hamiltonian and the square of the exact arithmetic obstruction [PROVED LOCAL]

Let H=-(1/2)partial_theta² on the unit circle theta in R/Z, with constant mode removed, as in GA-04/08. For integer l>=1 define the finite spectral quadratic form

    J_l(alpha)=<delta_alpha-delta_0, H^(-l)(delta_alpha-delta_0)>
              =sum_(h!=0) |exp(2 pi i h alpha)-1|²/(2 pi² h²)^l.

This is well defined for the signed dipole via the absolutely summable Fourier weights, not necessarily an L² vector. The classical Fourier series for Bernoulli polynomials yields the entire hierarchy

    zeta(1-2l,alpha)-zeta(1-2l,1)
        =(-1)^(l+1) (2l-1)! / 2^(l+1) * J_l(alpha).

Proof: B_(2l)(alpha)=(-1)^(l+1) 2(2l)!/(2pi)^(2l) sum_(h>=1) cos(2pi h alpha)/h^(2l). Subtract B_(2l)(1), multiply by -1/(2l), and use J_l=4/(2pi²)^l sum_(h>=1)(1-cos(2pi h alpha))/h^(2l). The signed coefficient above follows. Every J_l>=0, zero exactly alpha=1 on (0,1]. The lowest Green form has the explicit GA-08 dipole value J_1=2 alpha(1-alpha). Thus

    Delta_zeta = zeta(-1,alpha)-zeta(-1) = J_1/4
               = j(q-j)/(2q²).

This tests exact integer-periodic realization on the marked word (q=1 iff Delta_zeta=0). Since q is odd, j(q-j) is even. Its half is coprime to q for q>1, by gcd(j,q)=1. Consequently

    den(Delta_zeta)=q²

also for q=1 with den(0)=1. This is an exact scalar readout of the square of the QD-02/DG-131 forcing obstruction order. It does NOT assert that this scalar specifies the discriminant group, its pairing or gluing, whose extra data depend on the chronological cyclic matrix. The arithmetic and normalized circle coordinates must be marked. q, order ord_q(A), and q² have different types. For q>1 the bound Delta_zeta >=(q-1)/(2q²)>0 follows from 1<=j<=q-1.

The odd negative values are reflection-even (quadratic Green norms up to alternating signed constants). Negative even values carry orientation: zeta(-2,alpha)=alpha(1-alpha)(alpha-1/2)/3. For Delta_zeta>0,

    alpha=1/2+3 zeta(-2,alpha)/(2 Delta_zeta).

Together these two coefficients recover the reduced phase, and hence its exact order q. For q=1 choose the declared representative alpha=1. This is more informative than the first regularized moment alone. The coefficients are finite parts, not probability masses. Same-count hostile control: w=110110 has A=64,B=81,a=-5, q=1; w=111100 has the same A,B but a=-65/17. At repeat k=2 the first positive upper-ray point of the former is 4091->6556, alpha=1, Delta=0. For the latter it is 719->1154, alpha=3/17, Delta=21/289, denominator 17². Both are legal expanding trajectories. The boost alone cannot distinguish the integer negative cycle from a fractional negative periodic state.

There is NO uniform numerical threshold. For the family w=1^m 0 (m>=3 ones), A=2^(m+1), B=3^m, c=3^m-2^m, gcd(c,B-A)=1, so a=-c/q, q=3^m-2^(m+1). At arbitrarily large k divisible by ord_q(A), A^k=1 mod q, hence j_k=c mod q=2^m (strictly less than q). Then alpha_k=2^m/q ->0 as m->infinity and Delta_zeta->0, while q->infinity and every anchor is nonintegral. This is an exact obstruction to uniform numerical seam classification, even within the expanding word family, not just an arbitrary rational phase counterexample. Fixed finite tolerances require a proved height or denominator cutoff.

## GA-59 — the total signed activation moment balance [PROVED LOCAL]

For sufficiently large k as in GA-56, the signed integer branch is exactly two opposite actual support rays and, iff q=1, one central periodic point. If 0<alpha<1, negative t values have magnitudes n+1-alpha; if alpha=1 the negative t magnitudes are n+1 and t=0 is the marked integer periodic anchor. Bernoulli reflection gives for each integer r>=0

    zeta(-r,1-alpha)=(-1)^(r+1) zeta(-r,alpha)     (0<alpha<1).

Consequently the signed regularized rth t-moment cancels between both rays with the SAME cutoff exp(-epsilon |t|). At the integer seam, for r>=1 the odd powers cancel by sign and the even powers have zeta(-2j)=0. For r=0 the two nonzero rays each have finite part zeta(0)=-1/2. The central atom contributes +1, exactly balancing them. This finite-part count requires the integer periodic atom; when a<0 that atom is a negative Collatz state. It is a precise sense in which the negative periodic boundary is load-bearing in the *signed regularized support ledger*. It is not required as an input to forward computation of positive integers.

In particular, for any polynomial R(x,y) of finite degree, the finite part

    FP_(epsilon=0) sum_(legal signed x,y on w^k)
                R(x,y) exp(-epsilon |(x-a)/A^k|) = 0.

Proof: expand R(a+A^k t,a+B^k t) as a finite polynomial in t, and apply the entire signed moment balance just established, including the t=0 contribution of the constant term. This is a joint all-order extension of the total-system moment requirement of GA-50, in the declared centered heat regularization. It would be false to substitute independently sampled forward and inverse marginal cutoffs. This is a finite-part cancellation, not vanishing of the actual positive count, positive energy or density. No normalized countably additive probability on the infinite signed carrier is obtained.

Independent global normalization check: at any fixed m, the positive source residue cylinders r=1,...,A partition the positive integers, with r=A the zero residue. For Re z>1,

    A^(-z) sum_(r=1..A) zeta(z,r/A)=zeta(z).

Continue analytically to negative integers. Thus the total SOURCE-index activation moment zeta(-d) is independent of which actual output the positive word map has. In particular merely recovering zeta(-1) from an unmarked positive residue partition does not certify a periodic anchor or a new Collatz mechanism. For a separate, explicitly original-source cutoff observable, the finite part of sum_(x>=1) C(x) exp(-epsilon x) is 1/24: even x=2n gives zeta(-1), odd x=2n+1 gives 3 zeta(-1,1/2)+(1/2)zeta(0,1/2)=1/8, total 1/24. This is -zeta(-1)/2, the earlier 1/24 scale, but holds before using any cycle theorem. It is distinct from the normalized displacement test and cannot by itself establish integer-cycle support.

## GA-60 — negative anchors saturate finite parity support, but do not determine the actual positive future [PROVED LOCAL]

For any finite word, A,B,c as above, and any target integer t!=0 coprime to 3, there are infinitely many signed source integers x with the given word followed by a string of even steps ending at t. For s>=1, c is a unit mod3 (the last odd term is a power of2, all other terms divisible by3). The multiplicative group modulo B=3^s is generated by 2: order 2*3^(s-1) follows from v_3(4^n-1)=1+v_3(n). Choose e solving A 2^e t=c mod B, increase e by multiples of that order, and set x=(A 2^e t-c)/B. The finite word is legal by GA-56, with endpoint 2^e t, and sign(x)=sign(t) by sign preservation. Then e halving steps end at t. For s=0 the congruence is vacuous and the same argument holds. This gives arbitrarily large absolute heights, for each sign target.

Taking t=1 and t=-1 shows that the positive and negative respective terminating basins both project onto EVERY finite binary aperture and are both dense in Z_2. The same holds for the basin of each of the known negative cycles separately, by taking one of its unit representatives. This extends the one-sign rescue in TE-06/GA-48. Thus these negative cycles really do realize the whole finite support language of the observer when regarded as completion anchors. But their full support language is also shared by the known positive cycle; **finite support saturation cannot imply that an already fixed positive source terminates**. Negative integer states cannot literally belong to a positive causal path, and the full signed graph has at least the three sign/zero regions. Do not infer positive Collatz connectivity from a formal bilateral topology or regularized moment identity.

More source-sensitive negative-shadow gate: for any fixed rational expanding periodic anchor a=-h/q<0, h>0, positive x, the number k of full periods of w shared by its actual parity path is exactly floor(v_2(qx+h)/m), by the finite word-cylinder bijection at depth km. In particular if k periods are shared,

    x >= (A^k-h)/q,
    x_(km)-a=(B/A)^k (x-a),
    v_2(q x_(km)+h)=v_2(qx+h)-km.

The initial binary closeness to the negative periodic anchor is CONSUMED by each matched period while the real height grows. For a negative integer anchor this becomes the exact height bound x+h>=A^k. The same fixed positive seed cannot match the negative word forever; if a later actual trajectory enters another such neighborhood, its height and its new integer lift must pay again. This is an explicit finite-source restriction, not a bound on how often a hypothetical escaping orbit enters those neighborhoods.

## GA-61 — the remaining moonshot [CONJECTURE / OPEN]

The proved negative-sector contribution is twofold: signed periodic boundary atoms restore the full regularized moment ledger, and genuine integer periodic words are distinguished from fractional periodic words by the exact Hurwitz Green seam and squared-denominator test. These results organize the negative/positive support language at all orders. The stronger claim that the known negative cycles alone generate, control or force all actual positive arithmetic convergence is not established. Indeed all finite words have negative or positive rational periodic anchors and all finite words have both signed terminating representatives; the full integer negative-cycle hypothesis is not required for forward support generation in GA-41. The nonzero rational periodic controls and the near-seam family prevent replacing exact integrality by small Green energy. The 2-adic boundary is not a sign-changing physical trajectory.

For positive NONZERO periodic words, A>B; exclude nontrivial integer cycles by proving Delta_zeta>0 for every primitive contracting word other than the marked cycle 10/01. This is equivalent to the nontrivial-positive-cycle part of Collatz, not to the whole conjecture (aperiodic escape remains). The q² formula provides an exact discriminating arithmetic instrument for candidate word bounds, not a uniform proof of their sign. For a hypothetical escaping source, a more appropriate next probe is to track actual entries into neighborhoods of negative periodic anchors, the exact consumption v_2(qx+h), the real height gate and the GA-52 signed quadratic work ledger, with independently verified source chronology. A proof that limits the cumulative weighted injections or contradicts the GA-53 denominator debt must use actual selected trajectories; neither Hurwitz reflection nor common finite-word support supplies it. Test against negative integer cycles, nonintegral repeated words, the growing-height all-odd family, and genuine positive terminating sources with long matching prefixes. Preserve phase orientation, prime-to-6 factors, the selected height and normalization; no physical mass, zeta zero or pi normality inference.

## Executed validation and claim ledger

- [verify_negative_activation.js](verify_negative_activation.js): exact JavaScript BigInt/reduced-rational execution in tool runtime before commit 328f331d3201a07d8a96370924dfcd179b11500c. Enumerated 4,083 nonzero words at lengths 1..11, independently replayed their rational periodic states, 973 expanding and 3,110 contracting words, 31 negative-integer and 10 positive-integer word occurrences (including rotations and repetitions). For each word three repeat depths with min(A^k,B^k)>|p|: 12,249 phases, 36,747 literal positive/negative replay cases, 73,494 signed finite-part reflection and corresponding activation difference checks through degree five, 12,249 squared-denominator and height checks. 78 independent formal Laurent series divisions through degree five. 247 paired positive/negative terminating lifts for nonzero words through length seven. Explicit known-cycle and same-count controls. Counts concern finite words, not a census of all signed cycles.
- [verify_activation_boundary.js](verify_activation_boundary.js): separately executed finite-difference Bernoulli calculation (not a supplied table), 40 source partition moments through degree three at depths 0..9, 4,092 bilateral residue reflection checks, eight expanding near-seam order/phase examples, and exact one-step finite part 1/24. Initial commit 4c22baef852b3e7afdffb7c9f22b762ef41e23a1; replaced redundant modulus assertion by an independently executed set of eight binary modular-exponentiation return checks, committed at e9eea78b05accd52acfe76c1c231ca958ed01662. The initial full script and the replacement checks ran separately; the modified full script has not been rerun as a single file.
- [negative_activation_holdout.py](negative_activation_holdout.py): independently executed in Python 3.13.5, enumerates actual source residues and their direct chronological images at depths 12,13,14 instead of using the word-bank polynomial. 28,672 residues, 28,669 nonzero words, 86,007 signed replays, exact Fraction seam and denominator comparisons. Negative integer word occurrences 4,1,1; positive integer 2,0,2; fractional 4089,8190,16380 respectively. Local executed Git blob SHA 1356d4cf9207498033589a3d953df0d2a5b2fc1a, committed at f035067f5f90b834893285250de51cd42c1beba5. Finite control families were selected to separate exact hypotheses, not to estimate an asymptotic success probability.

GA-56–60: PROVED LOCAL / DISCLOSED under stated word, signed source, rational arithmetic and regularization domains, with classical Hurwitz/Bernoulli facts imported. GA-61: source-selected positive cycle exclusion, aperiodic escape exclusion and universal Collatz remain OPEN. Finite tests are implementation calibration, not proof of universal coverage. Full repository checkout, provenance/unittest/foundations/ordinal tests, Lean or hosted CI not run. No main merge.
