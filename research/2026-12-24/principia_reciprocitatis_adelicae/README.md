# PRINCIPIA RECIPROCITATIS ADELICAE
## Native Gaussian–Eisenstein Gamma rigidity and the 2/3-adic fold–twist

Research-only additive child of DISTRIBUTIONIS SELECTIVAE #1040 (8f30b17d5e860c177fbbeb8859f4c57149f142bd). ES #1037, DG #1035, CA, VS, VA are inherited. Read-only OC #960 (raw 3-power births and unbounded forcing), RI #967 (ternary exponential curvature), VC #963 (ternary conductor and real payload), DLG #1041 (finite analytic Gamma order), PC #1039 (geometric zero-seed selection). No alteration of original four signed lanes, zero origin, cut plateaus, prime phases, winding, or real analytic source. No selected π-normality, RH, or physical GR/EHHS result claimed.

### RA-01 — Reciprocal cyclotomic local geometry and the genuine zeta carrier

Let i²=−1 and ω²+ω+1=0. The identity (1+i)²=2i gives ramification over 2 in Q(i); (1−ω)²=−3ω gives ramification over 3 in Q(ω). At the opposite places, the defining polynomials are irreducible and separable modulo the prime: i over F3, ω over F2. Thus the opposite local extensions are unramified quadratics.

    place     Gaussian Q(i)           Eisenstein Q(ω)
    2         ramified (e=2,f=1)     inert (e=1,f=2), Frobenius ω→ω²
    3         inert (e=1,f=2), i→i³  ramified (e=2,f=1)

The conjugation is the inverse root on both unramified rails. The common cyclotomic field K=Q(ζ_12)=Q(i,ω) is biquadratic; at 2 and 3 its local extension has e=f=2, one prime above each. For odd p>3 the Frobenius characters χ4(p)=(-1/p) and χ3(p)=(-3/p) are respectively 1 on p=1 mod4 and p=1 mod3, −1 on the other unit classes. Extend as primitive Dirichlet characters of conductors 4 and 3, zero at their ramified primes. χ12=χ4χ3. Table:

    p mod12     χ4    χ3     χ12       decomposition in K
       1         +     +      +       four primes of residue degree 1
       5         +     −      −       two primes of residue degree 2
       7         −     +      −       two primes of residue degree 2
      11         −     −      +       two primes of residue degree 2

The exact classical factorization, for Re(s)>1 and thereafter by continuation, is

    ζ_Q(i)(s)=ζ(s)L(s,χ4),   ζ_Q(ω)(s)=ζ(s)L(s,χ3),
    ζ_K(s)=ζ(s)L(s,χ4)L(s,χ3)L(s,χ12).

At 2 and 3 the Euler factor of ζ_K is (1−p^(-2s))^(-1) in both cases; for p≡1 mod12 it is (1−p^(-s))^(-4); for the other unramified classes (1−p^(-2s))^(-2). Proof is standard Frobenius factorization of Dedekind zeta; see Sharifi, [Iwasawa Theory, Prop. 4.1.21](https://www.math.ucla.edu/~sharifi/notes/iwasawa-ch04.html). No independent Euler factors at composite 12.

The Gaussian norm a²+b² and Eisenstein norm a²−ab+b² are Euclidean: round both real coordinates of a quotient to nearest integers, bounding the error norm by 1/2 and 3/4 respectively. Thus both rings are PIDs, with four and six units, so principal ideal norm counts give the classical Epstein identities

    4 ζ_Q(i)(s)=sum' (a²+b²)^(-s),
    6 ζ_Q(ω)(s)=sum' (a²−ab+b²)^(-s).

Equivalently their norm representation counts are 4 sum_(d|n)χ4(d) and 6 sum_(d|n)χ3(d). Exact independent lattice enumeration tests these formulas. This explains the actual Eisenstein–zeta connection, rather than identifying Eisenstein lattice points with BBP digits.

Area-normalize the Eisenstein lattice (covolume √3/2) by squared scale 2/√3, and set Θ_E(t)=sum exp(−π t (2/√3)(a²−ab+b²)). The Gaussian square lattice already has covolume one. A covolume-one oriented planar lattice has dual equal to its quarter-turn (matrix identity A^(−T)=J A J^(−1)), hence ordinary Poisson gives Θ_E(t)=t^(−1)Θ_E(1/t). Termwise Mellin integration for Re(s)>1 gives

    ∫_0^∞ t^(s−1)(Θ_E(t)−1) dt
      =6 (√3/(2π))^s Γ(s) ζ_Q(ω)(s).

The Gaussian counterpart is 4 π^(−s) Γ(s) ζ_Q(i)(s). This is the **genuine** Gamma normalization of the two lattice zeta functions; the finite BBP Gamma-force law below is a different object, and DLG's finite analytic lift is not automatically this theta Mellin transform. No identification without a new intertwiner.

### RA-02 — The same radix has two exact local memory laws

For nonnegative integers n≠m, set G(n)=(16^n−1)/15. Factor 16^n−16^m (assume n>m for the proof). At 2, 16^(n−m)−1 is odd. At 3, 16=1+15 and elementary lifting of the exponent gives v3(16^d−1)=1+v3(d). For completeness, the binomial theorem shows cubing a principal 3-unit with v3(x−1)>=1 increases that valuation exactly by 1; raising to an exponent prime to 3 keeps it unchanged. Consequently

    v2(G(n)−G(m))=4 min(n,m),     v3(G(n)−G(m))=v3(n−m).

G induces bijections modulo every 3^l and extends uniquely to a bijective isometry Z3→Z3. At 2 the chronological images converge to −1/15 for n→infinity in the ordinary nonnegative ordering. This is the geometric clock (also related to RI's exponent estimates), not the full Gamma force or an assertion of 3-adic analyticity for the original zero-seeded history.

Use V_J=b^J B_J (CA/DG's actual upper lift; their U(z) is its steady dyadic analytic address), b=16, a=8J+1, r_a=4/a−2/(a+3)−1/(a+4)−1/(a+5), g_J=(r_a−r_(a+8))/15. Exact native block:

    V_(J+t)=b^t V_J − sum_(l=0)^(t−1) b^(t−1−l) g_(J+l).

For two histories with the same force word and initial change δ≠0, the terminal difference is b^t δ: v2 gains 4t, v3 gains 0. Thus the dyadic homogeneous memory contracts, while the ternary homogeneous memory retains **all** initial-place precision. This is not a permission to vary the native seed. For finite words choose 3^E clearing every actual denominator at 3 (including initial state and signed forces): the scaled recurrence is integral and reversible in its initial coordinate because b is a 3-unit. No unbounded future tail is set to zero. DLG's finite-order operator acts on the same finite words, but an infinite Q3 extension cannot be assumed.

### RA-03 — Native 3-adic Gamma numerator and its three charts

Combining the literal eight denominator terms, exactly

    g_J=8 P(a)/(5 D(a)),
    D(a)=prod_(d in {0,3,4,5,8,11,12,13})(a+d),
    P(a)=10a^5+381a^4+5464a^3+36657a²+115432a+137280.

This is NOT discarding poles: D and all eight signed terms remain, and P=(5/8)D g. The polynomial is the cleared numerator of the differentiated Gamma force, not the un-cleared force. OC-02 already proves a ternary numerator isometry for the undifferenced r and excludes continuous raw history. The new chart here is the actual Gamma difference.

Direct expansion in a=c+3z for c=0,1,2 gives

    P(3z)/3 ≡ z+1 (mod 3),
    P(1+3z)/3 ≡ −1 (mod 3),
    P(2+3z)/3 ≡ −1 (mod 3)

as coefficientwise polynomial congruences. Define F_0(z)=[P(3z)−P(0)]/3 and F_c(z)=[P(c+3z)−P(c)]/9 for c=1,2. Then

    F_0=z mod3,  F_1=z² mod3,  F_2=−z²−z mod3.

The first chart is a global onto isometry on Z3: (F_0(x)−F_0(y))/(x−y)≡1 mod3 by integral coefficients. Hensel lifting gives a unique root α∈3Z3 of P with α≡6 mod81, and v3(P(a))=v3(a−α) for a≡0 mod3, elsewhere v3(P(a))=1. This is a simple root in the a-variable, not the critical root of a quadratic chart.

For c=1,2 the derivative F_c' reduces to a nonconstant affine polynomial mod3 and is itself an onto isometry after unit normalization. Let β_c be its unique critical root. Taylor expansion at β_c gives F_c(z)=F_c(β_c)+(z−β_c)² H_c(z) with H_c≡λ_c mod3, λ_1=1, λ_2=−1. Since H_c/λ_c is 1 mod3, its unique square root t_c in 1+3Z3 exists by bit/trit lifting. Moreover v3(t_c(z)−t_c(w))>=1+v3(z−w), since H_c/λ_c has all nonconstant coefficients divisible by3 and t_c(z)+t_c(w) is a unit. Hence z→W_c(z)=(z−β_c)t_c(z) is an onto isometry. The exact Morse fold is

    F_c(z)=F_c(β_c)+λ_c W_c(z)².

This is a full signed fold, not choosing a square-root branch and forgetting its source address. At modulus 3^n the fiber cap is 2·3^floor(n/2) (critical square value zero has 3^floor(n/2); a nonzero square with valuation 2r<n has at most 2·3^r). The complete character sum for F_0 vanishes for any nontrivial harmonic mod3^n; the two F_c charts have |S|²=3^(n+v3(h)) for h not divisible by3^n, by bijective conjugacy to the quadratic sum. For a unit h, compute squared modulus by setting x=y+d and summing over y, exploiting invertibility of 2hλ to leave only d=0; strip common 3-powers for other h. Exact cyclotomic count tests verify this; NO chronological incomplete selected phase cancellation concluded.

### RA-04 — Exact pole/root density in actual Gamma transport

From RA-03, v3(g_J)=v3(P(a))−sum_d v3(a+d) (8/5 is a unit). Every pole −d is distinct mod27; all eight have nonzero principal coefficient ±w/15 with w∈{4,2,1}. At any a≡−d mod27 the other seven terms have denominators of valuation at most 2, so their 3-adic valuations are >=−3, while the pole term has v3=−1−v3(a+d)<=−4. No cancellation of the uniquely dominant pole term occurs.

For the root chart a≡6 mod27, a has valuation 1 and a+3,a+12 have valuation 2, all other factors units. Hence v3(g)=v3(a−α)−5. The remaining residue classes mod27 have constant valuations (direct substitution/denominator count):

    valuation −3: 1,4,5,7,9,10,13,18,25
    valuation −2: 3,12,21
    valuation −1: 2,8,11,17,20,26
    root ball: 6
    pole balls: 0,14,15,16,19,22,23,24.

Thus the following exact chronological congruence laws hold for all J>=0:

    v3(g_J)>=t  iff  8J+1≡α mod3^(t+5),    t>=0;
    v3(g_J)<=−k iff  8J+1≡−d mod3^(k−1) for one d in POLES, k>=4.

Since a=8J+1 is invertible in the ternary address, the ordinary natural densities are exactly 3^(-(t+5)) and 8·3^(-(k−1)). In any interval of L integer cuts, deviation from predicted counts is <=1 and <=8 respectively. In particular fraction of 3-integral Gamma kicks is **1/243**, not a fitted observation. Complete shallow valuation densities follow from the residue table and the root ball: P(v=−3)=1/3, P(v=−2)=11/81, P(v=−1)=56/243, P(v>=0)=1/243, P(v<=−4)=8/27. Large positive precision and deep poles both occur arbitrarily far along the zero-origin chronology. These are exact place-valuations, not events defined by real angular collision.

The force itself does not have a bounded analytic extension to all Z3. For example take a=3^(2l), J=(a−1)/8, l>=1. For l>=1 with a divisible9, g has v3=−2l−1 by the pole law if 2l>=3 (and directly at l=1). Similarly r_a has v3=−2l, from OC or its rational numerator/denominator. Since 16 is a 3-unit, these terms do not tend to zero in Q3; neither the naive infinite BBP series nor the analogous unrestricted infinite Gamma series defines a Q3 completion by summing these terms. Finite source certificates are required.

### RA-05 — A native dyadic/ternary lag intertwiner (no alias in the labelled fiber)

For c=a mod3 choose r_c=1 for c=0,1 and r_c=2 for c=2; then a→a+8r_c crosses between the linear chart c=0 and one of the quadratic residue classes. Introduce the exact local signed cleared-numerator lag

    T_c(z)=[P(c+3z+8r_c)−P(c+3z)]/3.

Both P(c+3z)/3 polynomials have integral coefficients. The crossing derivative in z is ±1 mod3 from RA-03: one chart is z+1, the other constant, with fixed integer shift of z at the residue crossing. Thus T_c is an onto isometry of Z3. It is computed from both original rational Gamma forces with their known pole factors. This is a **normalized source report**; not a claim that just observing g_J modulo 3^m without denominator information would recover J.

DG-01 supplies the dyadic normalized history lag

    L_r(J)=[U(J+r)−U(J)−4r²]/(8r),

an onto isometry of Z2 for each r>=1. For the authentic upper lift V_J this matches the requested residue when 4J>=n+3+v2(r) (CA's finite-history agreement); otherwise the mathematical steady address is not asserted to be the available native prefix. With c retained, combine

    J -> (c, L_(r_c)(J) mod2^n, T_c((8J+1−c)/3) mod3^m).

For every n,m>=1 this is a bijection on integers mod 2^n 3^(m+1) to the indicated triple space. Proof: lift dyadic J by DG, lift z over 3 by T_c, recover J≡(c+3z−1)/8 mod3^(m+1), and CRT them. At fixed c complete mixed Fourier characters are exactly orthogonal (product of complete finite geometric sums); no independent random samples or selection of a new prime phase. This is a joint **chronological-label** reconstruction, with two authenticated local reports; it does not determine the fractional real phase by itself. Both raw denominators and the normalized reports are recorded.

Additionally, for any dyadic lag r and residue u mod2^n, each RA-04 valuation condition intersects the single dyadic preimage class in exactly one CRT class per 3-adic event class. The chronological interval count differs from L/(2^n·3^(t+5)) or 8L/(2^n·3^(k−1)) by <=1 or <=8, respectively; full joint periods give equality. This is a genuine non-averaged mixed-place count bound for the analytic labels and hence the actual native addresses on the mature portion; any immature prefix is retained separately. High mixed resolution may still exceed the observed interval length. There is no assertion that the actual odd-prime complement is invariant along the mixed CRT partners.

### RA-06 — Ternary birth records and actual 3-primary phase refinement

OC-03 already proves the first raw zero-seeded clock r-birth depths a>=1 at ticks N_a=(3^a+7)/8 (even a), (3^a+1)/4 (odd a), with v3(r(N_a))=−a and normalized leading residue 1. Earlier raw forces and raw partial lift have depth <a. Our selected *upper* reference V_J differs by r(J+1)/15. Therefore its first depth >=a+1 is **one cut earlier**, J=N_a−1, with exact v3(V_J)=−a−1 and 3^(a+1)V_J≡2 mod3. Proof: the raw term at J has higher valuation by OC, and division of r(N_a) by 15 adds one negative valuation and multiplies its normalized unit by 1/5=2 mod3. Earlier upper references have valuation >−a−1. At tick J=N_a for a>=3, the next force r(N_a+1) has all poles of valuation <=1 (offsets shifted by 8 from the just-born deepest pole); its correction has valuation >=−2, so V_(N_a) has exact depth a and leading unit 1 by OC. The initial records a=1,2 have overlapping next births; retain explicit finite cases. This is a first-record theorem for the **upper** clock, not a replacement of OC's raw result.

Since b is a 3-unit, B_J has the same depth d_J=max(0,−v3 V_J). For q_ij=(b^k−1)b^(s+i)(b^(j−i)−1),

    v3(q_ij)=2+v3(k)+v3(j−i),
    exact 3-order of q_ij B_J = 3^max(0,d_J−2−v3(k)−v3(j−i)).

If the row is mature enough that d_J−2−v3(k)>0, each extra loss of t trits (up to that depth) occurs exactly when 3^t divides j−i; among all j columns the count is floor(j/3^t). At the upper record cuts d_J=a+1. This connects actual 3-primary phase attrition to the authentic 3-adic chronology, rather than simply inserting the trivial order of b.

**Actual ES refinement:** let e=v3(L_J) from the inherited odd denominator envelope L_J, q=3^e. The protected odd packet excludes 3. Compute the scaled raw recurrence modulo q using literal 3^e r(n) for n<=J, and then add 3^e r(J+1)/15. The envelope ensures all these terms are 3-integral. Thus one obtains 3^e V_J mod q without evaluating the actual real sum B_J. The generator x=m(b−1)b^s B_J gets its true ternary primary x3 by scaling, b^(−J) and reduction, just as ES recovers the binary primary. CRT now reduces the original fiber x0+Z/M_J to

    x0+x3+Z/(M_J/3^e).

The same authentic real screens and backward ES decoder apply without change, with strictly smaller residual lattice. This keeps every protected odd mark and the complete remaining complement/winding; 3-adic report supplies an additional *actual primary coordinate*, not the index-only address of RA-05. At J≥1 e<=1+floor(log_3(8J+6)); the gain is O(log J) in the logarithmic conductor, not a new exponential margin. Exact finite screens do certify more windows: j=20,35,60,80,100,160 with respectively 17,30,54,68,86,125 consecutive edges starting at zero (s=0,k=1) are uncertified in the unaugmented ES lattice and unique after the native 3-primary refinement. The authentic rational generator is evaluated directly only after decode to audit. No claim of efficiency, independence of the finite source data or asymptotic selected cancellation.

**Hostile control after the refinement:** in the smaller authenticated fiber choose a wrong member within 3/(2(M_J/3^e)) of zero in its signed lift. DS-06 applies verbatim with M_J replaced by M_J/3^e since its log remains (7/3+o(1))J. Thus wrong candidates still cluster an asymptotic fraction 7/(3 log16) of columns in a shrinking arc, while preserving dyadic, ternary and every protected odd-prime coordinate. The native real screens reject them. Finite controls at j=20,60,100 cluster 14,51,85 columns and are rejected; they are not alternative BBP histories or Gamma-sewn sources. The actual signed selected real correlation, not generic CRT compatibility, remains load-bearing.

### RA-07 — The cyclotomic zeta characters in the original signed birth packet

DS-02 gave rho_p=1/4 for χ4=+1, −1/8 for χ4=−1 (p>5). In exact mod-p form this is

    16 rho_p ≡ 1+3χ4(p).

So the signed raw real birth portion of 8 B_J is S_J=sum_p w_p/p, w_p=(1+3χ4(p))/2=2 or −1, and its p-integral complement remains. Refine the actual DG packet at fixed r by the four Frobenius sectors modulo12. PNT-AP gives log products, divided by J, tending to

    sector       1     5     7     11
    packet      3/2   3/2   1/3   1/3
    envelope     2     2     1     1
    residual    1/2   1/2   2/3   2/3.

For the envelope, prime powers beyond first power contribute o(J) (ES); exceptional primes 2,3,5 contribute only O(log J). The residual sector log weights sum to 7/3, and each χ3 sign contributes 7/6. Both ternary character sectors carry extensive odd-prime information. The ternary local primary removes only its own 3-power, not these other primes.

Actual packet character-weighted log sums resolve to (11/3,7/3,0,0)J+o(J) in (1,χ4,χ3,χ12); and weighted reciprocal-prime twists sum_p w_p χ3(p)/p and sum_p w_p χ12(p)/p are o(1/log J) by partial summation in fixed residue classes in each annulus. The untwisted signed S_J has the nonzero coefficient from DS-02. Classical input: fixed-modulus [PNT-AP](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33). These are selected **birth-sector weight cancellations** in the genuine source, not cancellations of e(hp_ij) after radix multiplication. The complete zeta Euler product is an analytic classical carrier, not the finite BBP product or a proof of RH.

### Boundary and next falsification target

We now have the local meromorphic 3-adic Gamma chart, exact singular/near-root prevalence, a coupled 2/3-adic normalized lag reconstruction, and a separately verified actual ternary primary refinement of the ES selected rational reference. The genuine Gaussian–Eisenstein zeta product and its fixed-residue signed birth sectors are exactly identified. The next source-specific bound must couple these finite reports to the actual *real* complementary tracking complexity identified in DS/PA/PC/CV, with signed analytic order history from DLG. Exact complete mixed-label characters, pole/root prevalence, norm zeta and protected sector cancellation do not imply a sign bound on selected DG Q_r. The wrong-residual ES controls remain relevant (adding the ternary rail reduces but does not eliminate the residual fiber). The source's common real A and all unobserved primary coordinates and future carry remain explicit. A 3-adic zero of the Gamma force is not a real zero/vacuum, a physical clock, or evidence for π normality.

Reproduce from root: `python research/2026-12-24/principia_reciprocitatis_adelicae/probe.py`; exact deterministic gzip receipt, tests, CLAIMS and SOURCE_BLOBS.
