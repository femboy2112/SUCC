# PRINCIPIA COERCIVITATIS QUARTICAE
## Causal altitude, source-relative carry coercivity, paid seven-seam reconstruction and consecutive crossing gaps

**Research only.** December 27, 2026. Direct mathematical and Git child of PRINCIPIA QUARTICAE CAUSALIS (#1147, remote commit 757457110f1c16fc24a16e255fead2949ce7b6e4), which is still a draft. This packet uses the exact modular correspondences and carries of KQC-03–08, ASC-F1–2/6/9, AX1–2, AO-1–5 and RC-01/07. No imported theorem is changed. [Ledger](CLAIMS.md), [pair receipt](pair_receipt.json), [probe receipt](receipt.json), [validation](VALIDATION.md), [code](../../../observational_succ/quartic_coercivity.py), [tests](../../../tests/test_principia_coercivitatis_quarticae.py). No priority, universal Collatz proof, physical realization, RH or BBP normality claim.

**Steelman.** Negative curvature alone cannot order the integers. We start with a single selected positive odd source, the lawful marked path category and the real lift of the modular correspondences; we ask what quantity is genuinely paid along that history. The outcome is (i) a coercive occupation identity on a marked geometric lift, (ii) a sharp-order Talisman information budget for bounded-height crossings, (iii) a rigorous extra exclusion on two consecutive minimum gaps, and (iv) a fixed-source exact word-repetition bound. The new object is not a free random trajectory on the Klein quartic.

## QC-01 · Causal altitude and exact angle-charge identity (PROVED LOCAL)

Use the accelerated odd map T(y)=(3y+1)/2^a, a=v₂(3y+1), with positive odd selected source x. At cut i, let y_i=T^i(x), V_i=Σ a_j, P_i=2^V_i, H_i=3^i, C_0=0, C_(i+1)=3C_i+P_i. Then

    P_i y_i = H_i x+C_i.

These are the same matrices as KQC-03: an accelerated valuation a expands into a marked 1 followed by a−1 zeros of the shortcut word. The matrix product is [[H_i,C_i],[0,P_i]]. The modular tower X(7·6^n) above the Klein quartic X(7) realizes each marked shortcut arrow by a map dropping one level; the accelerated word drops the corresponding V_i levels. Keep the original source, word and endpoints. Do not identify these matrices with the finite surface automorphism group.

Lift the initial coordinate to z_0=x+ix in the upper half-plane (here the second i is the imaginary unit; in indexed formulas use j for chronology). The chosen representative and its affine frame are part of the mark. Apply the *same* matrices to z_0, not an independently chosen upper-half-plane point at every cut:

    z_j = y_j + sqrt(-1) h_j,     h_j=H_j x/P_j >0,
    A_j = Re(z_j)/Im(z_j) = y_j/h_j = 1+C_j/(H_j x).

The upper triangular matrix acts by positive dilation plus translation, so it is a real Möbius isometry of the upper half-plane. Its log altitude increment is exactly the signed rank log(3)−a log(2); this is the Busemann coordinate for the marked cusp at infinity with the convention b=log(Im z). The cotangent of the polar angle at the origin is A_j. This angle is not a distance in X(7), and neither b nor A is an invariant scalar on an unmarked modular quotient. Translation by 7, for example, changes A at fixed height. They are legitimate quantities of the **marked lift** selected by x and the matrices. A different initial frame would change the scale; x fixes it.

Since z_(j+1)=(3 z_j+1)/2^a,

    A_(j+1)−A_j = 1/(3 h_j) >0,
    A_N−1 = (1/3) Σ_(0≤j<N) h_j^(-1).

This is an identity, not fit. All carry appears in A. Equivalently A_j is the exact positive correction product ∏_(l<j)(1+1/(3y_l)) from RC-01. The tilt is monotone even on the root loop, where altitude tends to zero and A grows. The hyperbolic isometry itself is not a dissipative flow; it is the selected translation in a common affine frame that contributes the positive term.

**Source-relative coercivity theorem.** Assume an actual prefix from x with A_N<R, where R>1 is a declared *strict* ceiling. For every real L>0,

    #{0≤j<N : h_j≤L} < 3L(R−1).

Proof: each charged index adds at least 1/(3L). Thus the integer upper bound is ceil(3L(R−1))−1. No charge is made for the final cut unless its outgoing arrow is included. On a hypothetical infinite injective orbit satisfying the uniform correction bound, h_j→∞, because every finite altitude region has finite occupation. In particular the strict coefficient crossings (h_j<x) are eventually absent. This is the geometric form of the inherited RC-07 escape asymptotic, not a new contradiction to escape.

For a least positive odd exceptional source x≥2^70, ASC-F1–2 supplies R=1051/1000 for distinct inputs through the first repeated cut; all y_j≥x by determinism. Consequently the fixed band at every strict crossing obeys

    x/R < h_j < x,     x≤y_j<Rx,     1<A_j<R.

The lower h bound follows from y_j≥x and A_j<R. The charge at a nonterminal strict crossing is >1/(3x). For every such distinct prefix the number of charged strict crossings is <3x(R−1). The finite odd real band itself gives a sharper counting bound, floor((ceil(Rx)−1−x)/2)+1, on distinct crossing states. These are separate budget and packing inequalities. Neither supplies a uniform bound on times at large altitude. At a genuine repeated nonroot cycle the correction bound can only be used once through distinct inputs; repeated laps make A unbounded, so the occupation argument cannot silently reuse the first-lap ceiling.

**Hostile controls.** The source 165 has actual cut 17 with V=27, y=167, C=1106233681, strictly crossed rank and y in [165,R·165). Yet the very first step goes to 31<165, and A_17=22414360576/21308126895>R. A bounded endpoint alone does not establish the least-source hypotheses. The positive root loop violates any uniform A ceiling; all-one words from growing sources give arbitrarily long ascent while altitude grows. Neither vanishing phase nor nonnegative cone energy proves termination.

## QC-02 · A bounded real crossing band compresses the entire carry (PROVED LOCAL)

Fix a **known actual source** x, positive odd, and ceiling R>1. Put

    U=ceil(Rx)−1,  h=floor((U−x)/2).

The possible odd endpoints in the band are exactly x+2t, 0≤t≤h. Use a declared bank of odd coprime prime powers M, here restricted to 5, 7, 11. CRT sews the three endpoint residues into r. If M>h, invert 2 modulo M to get t=(r−x)/2 mod M; reject if its canonical value is outside [0,h]. This is the unique possible odd endpoint. Conversely M≤h admits x and x+2M as distinct endpoints indistinguishable on the entire bank. Thus M>h is sharp for decoding every odd point in this band, not merely a sufficient generic unwrapping condition. The odd parity bit halves the required interval capacity. Different spectral phases cannot replace the signed real interval.

Given strict crossing ranks (m,k)=(V_j,j), recover the actual carry exactly:

    C=2^m y−3^k x.

Use KQC-07 to decode the complete shortcut word, then collapse each 1 followed by its zeros to an accelerated exponent. Verify literal replay from the selected x; reject malformed ranks, carry, or endpoint. For the actual source 165 above, the bank 5·7·11=385 at epoch 4 recovers the full C=1106233681 from y=167 and ranks (27,17). The prior descent and excessive tilt remain recorded. This demonstration of compression does not assume a nonterminating source.

This is different from KQC-07's bound on the carry itself growing with the word length: **on a fixed real band, precision can be independent of chronology while full carry grows arbitrarily in the algebraic representation.** The rank and original source are indispensable side information. It is not compression of arbitrary parity words at no cost, nor a method for predicting future payloads without running the source. For two crossing endpoints on the same bank, equality of the full endpoint residues implies equality of the actual odd states; mere equality of quadratic phases does not. Before first repeat, every distinct crossing consumes a new residue in the paid band; after a repeat the statement diagnoses a cycle, not necessarily the root.

The same lifting argument determines any known-sign displacement with bounded integer interval of length <M, or any bounded odd interval of span <2M. Without sign/interval at a finite seam, nonzero multiples are invisible. The local path object is the pullback of the shared seven-tape and the two private sectors over the **same** source context and marked word, as in KQC-05. The real band is an additional predicate on its realized positive integer image, not a postulated statistical independence.

## QC-03 · The 5 × 7 × 11 conductor advantage (PROVED LOCAL)

The exact native AO-5 scaled Talisman first birth at odd p and depth d is a function of q=p^(d+1) for p=3,5, and q=p^d otherwise: according to q modulo 8 it is (q+7)/8, (q+3)/8 or (2q+2)/8 as in the actual implementation. These formulas imply q≤8τ and τ≤(q+1)/4 for q≥5. The latter bound follows directly from the three cases; equality in the larger branches is allowed. We never presume a port before its native epoch.

At fixed source band h define the integer r≥1 by (r−1)^3≤h<r^3. At each of 5,7,11 choose the smallest positive prime power ≥r. Each is at most p r, hence the combined conductor M≥r^3>h. The largest q is ≤25r (the scaled 5 penalty); simultaneous admission needs at most ceil(25r/4) up to the harmless +1/4 in the formula, or the exact integer bound floor((25r+3)/4) used in code.

Conversely at epoch t each prime power admitted satisfies 5^a≤8t/5, 7^b≤8t, 11^c≤8t. Thus M≤(8t)^3/5. The all-band reconstruction condition requires

    512 t^3 > 5h.

Consequently the earliest epoch for a **full declared three-prime bank** is Θ((h+1)^(1/3)), whereas seven alone has epoch Θ(h+1). The constants are loose, the power law sharp for this whole-band certification problem and this fixed prime menu. No assertion that a particular known source requires this amount to decode one chosen state, or that every available prime is used. Actual earliest triad epoch is computed by binary search: at every t≥4 take the maximal depth at all three ports, test M>h, and return first success; the schedule is monotone. All asymptotics here concern native BBP admission epoch, **not** physical Collatz time or total bit complexity of the reference conductor. In a demand-driven instrument an unavailable epoch must remain unpaid.

For a genuine integral chronological lane (y_0,...,y_N) take native Gamma G_s=(I−16L_-)^(-s), integer s. At constant paid precision M, G_s has integral coefficients and G_(-s) is its finite inverse by nilpotence. Apply G_s before reading the native Talisman paired turns at its authentic BBP offset, sew constant-modulus reports by CRT, then apply G_(-s). This recovers the state residues at each original cut, after which QC-02 reconstructs the carries at marked crossings. The module calls the original Gamma and Talisman functions, including actual historical offset and conductor when a small paid epoch is replayed. The large symbolic birth computations do not simulate millions of BBP epochs. Do not apply Gamma to a compressed list of cuts and pretend it represents native chronology, or re-use a growing nonuniform precision tape without AO-4's input depth schedule. No BBP-to-Collatz source identity or independent resource limitation is inferred.

## QC-04 · Constraining successive minimum crossing gaps (PROVED LOCAL)

ASC-F1–2 gives the first allowable odd-state gap (12,19), meaning 12 odd arrows and 19 shortcut halving ticks. Its gain is

    g=3^12/2^19=531441/524288>1.

Let i be an initial strict coefficient crossing on the same least exceptional source under QC-01's declared floor/occupation ceiling, and let j consecutive subsequent gaps all have (12,19). At the final crossing, y_(i+12j)>g^j y_i≥g^j x and y_(i+12j)<R x. Since g^3<R<g^4, **four consecutive minimum gaps are impossible**. Stronger, the initial coefficient h_i/x=3^i/2^V_i must satisfy

    1/R < 3^i/2^V_i < g^(-j).

For j≥4 there is no interval. For j=0,1,2 the first allowable integer pair (i,V_i) is (17,27). For j=3 it is (111,176). The exact finite comparison checks all previous i: since R<2, for any i only V_i=bit_length(3^i) could satisfy the strict band. The focused tests independently scan all i≤111 and V from i to 2i. Thus a run of three shortest gaps cannot START before odd cut 111, and cannot END before 147; this is a rank gate, not an existence claim. Other positive gains spend the same band, and a sequence with negative gains may recharge it. In particular (17,27) admits gain <1, so the cap on runs is not a bound on the total number of minimum-gap appearances. For all these conclusions the hypotheses stop at the first repeated cut inclusive.

### QC-05 · Full ordered two-gap competitor test

Start with the 602 surviving twelve-letter words of ASC-F6. For their ordered pair (w,v), complete carry is

    C_(wv)=3^12 C_w+2^19 C_v.

The terminal residue modulo 3^24 is C_(wv)/2^38, computed with an inverse mod 3^24. A word u of n≤24 positive exponents, total cost B, with 3^n/2^B≥R and having a legal inverse from this residue, is a stronger competitor. Indeed every actual positive odd endpoint Z with that residue lifts the reverse path: allowed a parity is determined modulo 3, each inverse (2^a Z−1)/3 is positive odd integral, and consumes one trit. A terminal multiple of three is legal but cannot be reversed farther. Positive carry implies Z> (3^n/2^B)z for its actual inverse source z. Since Z<Rx, z<x, contradicting the least exceptional source if Z is on its orbit.

At reverse depth n, cost B, allow a next exponent a only while R·2^(B+a+23−n)≤3^24. That is a complete bound: choosing all remaining exponents one maximizes gain even over shorter continuations. Check the attained gain before stopping for a multiple of three. No ordering collapsed, no lookahead past the declared 24 trits.

The deterministic exhaustive certificate shows:

| Candidate ordered pairs | Count |
|---|---:|
| 602² | 362,404 |
| Excluded by new common-history gain witness | 8,708 |
| Not excluded by this test | 353,696 |
| Identical-word pairs not excluded | 588 of 602 |

Witness ranks from the fixed DFS order are (18,28): 1110; (19,30): 5215; (21,33): 2231; (23,36): 152. They are the first witnesses found, not a classification of all competitors. Every one of the 49 possible carry-residue pairs modulo 7 remains represented among the survivors. This pinpoints the remaining obstruction: a full prior word and source-relative history matter; a multiplicative-seven gate by itself cannot eliminate these ordered pairs. The full pair search is independently calibrated on all terminal residues at depths through six against *forward* composition enumeration of high-gain words. Both an exploratory literal inverse pass and the committed algorithm returned the same counts; they share inverse logic, so do not count them as blind independent proofs.

The first excluded pair is the repetition of w=(1^9,2,4,4). Each alone survives ASC-F6. A legal 21-letter, cost-33 competitor supplied in the receipt excludes their pair. Literal large-seed replay in tests verifies both histories reach the same endpoint with a smaller competing source. This is a finite local exclusion, not a claim that the excluded pair otherwise occurred on an exceptional orbit.

## QC-06 · Seven holonomy and exact repeated-word debt (PROVED LOCAL)

For every minimum-gap word, k=12,m=19; the native slope characters at 5,7,11 are (−,+,−), satisfying χ₇=χ₅χ₁₁. At seven the multiplier is 4, of order three, and the translation is C_w/2^19 mod 7. Every such affine map has exactly one fixed residue and its cube is the identity mod seven, regardless of C_w. Since v₇(3^36−2^57)=1, the genuine multiplier order modulo 7^d is 3·7^(d−1) by elementary binomial lifting. For a fixed repeated word F(Y)=gY+t, g−1 a 7-unit,

    F^j(Y)−Y=(F(Y)−Y)(1+g+...+g^(j−1)).

The second factor has seven-valuation zero when 3∤j, and 1+v₇(j/3) otherwise. Proof: the numerator g^j−1 has the same valuation by factoring first at 3 and lifting the near-one power; g−1 is a unit. This is an exact full translation test, not only a slope test. If three identical gaps are ever executed, every initial residue returns modulo seven at the third cut, but the real state strictly increases. Thus **seven's algebraic closure does not imply chronological endpoint closure**. It can even occur on an actual finite locally legal three-gap word, via the standard binary cylinder, without rank crossing requirements.

There is also an exact fixed-source rigidity law for **every nonempty** accelerated word, not only minimum gaps. Put A=3^k, B=2^m, C=C_w, D=B−A (odd), and E=D Y−C. The formal repetitions satisfy

    D F^j(Y)−C=(A/B)^j E.

All input and output states are required positive odd. If j repetitions really occur, the right side is an even integer, because D and C are odd and the endpoint is odd. Hence v₂(E)≥mj+1. Conversely, if this inequality holds, solve the same equation: with D odd the formal endpoint is an odd integer (it is dyadic by forward composition; the displayed relation gives odd denominator, so it is integral; parity follows). Positivity is automatic since each formal affine step is positive on positive reals. Any intermediate cut is both a dyadic rational by forward application and a rational with odd denominator by backward application from the terminal integer. Thus each is integral and odd, and every prescribed exponent is exact. It follows that

    max lawful consecutive repetitions = floor((v₂(E)−1)/m),  E≠0.

If E=0 and Y positive odd, the fixed point executes the word exactly by the same integrality argument, for every j. This is a genuine cycle (possibly root or a repeated word of a smaller cycle), not an excluded case to discard. The −1 is essential: source 3 and word (1) would otherwise erroneously predict two repeats; its first odd successor is 5, whose next exponent is 4. For a positive gain word E never vanishes on positive Y, so each fixed source has a finite repetition budget. The bound is exact, detects binary precision hidden by the seven closure, and is independent of a random model. Varying or aperiodic words can evade a fixed-word limit; this result alone does not exclude an escaping path.

## QC-07 · The exact local source-window compiler and remaining wall

The implementation intersects a common starting band X≤Y<RX (X is the same selected source), every internal cut y_l≥X, and chosen additional crossing cuts y_l<RX. Each inequality acts on Y using the exact affine prefix A_l Y+C_l, integer ceiling/floor with no unsigned surrogate. A fixed full word demands the single class Y=(B−C)A^(-1) mod 2B by the odd endpoint and backwards-integrality argument. An optional full good-prime source report combines via CRT with this class. The output is exactly a finite arithmetic progression, not a fitted point; empty means the declared local window has no legal realization. Exhaustive small literal checks calibrate it. A nonempty progression does not show that the unknown earlier path from the actual X reaches a member. Supply that prefix or preserve this as a local necessary test.

The strongest newly disclosed source-relative result is therefore geometric finite occupation plus complete band-carry decoding, not universal descent. The remaining probe is a source-native bound on high-altitude occupation or a uniform source-specific upper bound on **all** reset mechanisms, not just repeated words. A least-source counterexample could escape with heights→∞ and decreasing charges summable, or have a genuine cycle where the uniform first-lap ceiling no longer applies. Further pair classifications and paid seam depth refine the honest local constraints; they do not establish the missing selected-source lower-height recurrence. This is a pathway/probe gap, not a theorem of impossibility.

Next discriminating experiments: (1) attach actual earlier prefixes to the 353696 pair survivors and use source-window progression intersection at consecutive coefficient crossings; (2) test combinations of positive- and negative-gain gap types, with repeated-word debt, paid band evidence and total exact tilt; (3) derive, or refute by growing fixed-source controls, a recurrence statement forcing infinitely many bounded-altitude visits on a hypothetically injective no-descent history; (4) for a cycle, retain one complete primitive return and all signed divisibility through the actual Talisman bank. A positive verdict on (3) combined with QC-01 would rule out escape, not the cycle arm. No finite experiment should be promoted to that verdict.
