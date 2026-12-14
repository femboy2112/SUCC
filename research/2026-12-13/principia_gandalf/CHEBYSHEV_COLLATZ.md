# PRINCIPIA GANDALF VI — Chebyshev, the binary square and the ternary CUCC gap

2026-12-13. Additive continuation of [GA-25–30](TRIGONOMETRIC_CUCC.md), parent 76d2c42b4e2cd9d9d489378409e36b56e2dcad2f, main 4f36fefefd779962d8dd1f76a36e103bd8972408; draft PR #921. Author: Chebyshev is analytically doing what SUCC × FUCC ~ CUCC recently found arithmetically with 2<3<2^2. Read [CONVOLUTIONIS CN-01–05](../../2026-12-11/principia_convolutionis/README.md) and [main Collatz frontier](../../../docs/COLLATZ_FRONTIER.md) on pinned main. This packet makes the exact curvature/degree identity and marked circle fiber explicit. AGENTS.md governs; no main, core, archived donor or canonical claim-ledger edits. Classical Chebyshev identities and affine Collatz composition are not new priority claims.

## GA-31 — the matched-observer variance is binary Chebyshev curvature [PROVED LOCAL]

Let T_m(cos theta)=cos(m theta), and U_(m-1)(cos theta)=sin(m theta)/sin theta with removable endpoints. Then T_m(1)=1, T_m'(1)=m^2 (expand at theta=0). For n>=0 define the normalized polynomial

    F_n(x)=prod_(j=0..n-1) T_(2^j)(x)=U_(2^n-1)(x)/2^n.

Proof: repeated sin(2 theta)=2 sin(theta) cos(theta). Both sides are polynomials so the identity extends through the seam. F_n(1)=1, and

    F_n'(1) = -d²/dtheta² log F_n(cos theta)|_(theta=0)
             = sum_(j<n)4^j = (4^n-1)/3 = V_n.

The log is real and well-defined in a neighborhood of theta=0; no global logarithm through zeros is asserted. This is exactly CN-02/03's matched-clock variance, inverse Collatz-to-1 rail (3 V_n+1=4^n, n>=1), and binary parity journal P_(10)^n(1). The second moment doubles the radial exponent. Also F_(n+1)(x)=x F_n(T_2(x)), so F_(n+1)'(1)=1+4F_n'(1), with V_0=0. This is the same recurrence as CN-03. Under the declared independent fair signed-bit reference, F_n(cos theta) is the characteristic function of sum_(j<n) 2^j epsilon_j. Its curvature is the variance. This reference is not an independent sample from a selected Collatz or BBP orbit.

## GA-32 — one ternary-weighted polynomial contains the two gaps [PROVED LOCAL]

For n>=0 set

    G_n(x)=prod_(j=0..n-1) T_(2^j)(x)^(3^(n-1-j)).
    G_0=1, G_(n+1)=G_n^3 T_(2^n).

All factors equal 1 at x=1 and their leading coefficients are nonzero. Therefore

    deg G_n = sum_(j<n) 2^j 3^(n-1-j) = 3^n-2^n,
    G_n'(1) = sum_(j<n) 4^j 3^(n-1-j) = 4^n-3^n.

Here T_(2^n) has degree 2^n and derivative 4^n at 1. Hence the exact two-sided equality

    deg T_(2^n) + deg G_n = 3^n
      = T_(2^n)'(1) - G_n'(1).

Equivalently, 4^(-n) G_n'(1)=1-(3/4)^n and the remaining derivative gap after normalization is (3/4)^n. The same arithmetic coefficient occurs in the actual shortened Collatz parity cylinder w=(10)^n:

    x=1+4^n t, y=T^(2n)(x)=1+3^n t, t integer >=0,
    4^n y=3^n x+(4^n-3^n).

Here T is the shortened arithmetic map, not the Chebyshev polynomial. This is an exact matching of scalar coefficients, not a conjugacy of the global functions G_n and Collatz. The endpoint of the shortened word need not be odd; do not substitute n accelerated odd steps without its additional valuation condition.

Another reading: G_n(cos theta) is the characteristic function of the sum of 3^(n-1-j) independent fair signed copies of each integer harmonic 2^j. Its maximal frequency is 3^n-2^n and its variance is 4^n-3^n. The ternary multiplicities are **constructed from** the marked arithmetic signal, not derived as a law of selected trajectory sampling. The degree gap is an exact feature of that construction; no necessity of physical energy or intrinsic stochastic independence is asserted.

## GA-33 — a Chebyshev jet compiler for every finite parity word [PROVED LOCAL]

For a chronological shortened Collatz word w=b_0...b_(m-1) in {0,1}^m, let s_j=sum_(l>j)b_l and s=sum b_j. CN-01 defines P_w(z)=sum_(j<m) b_j 2^j z^s_j, so Q(w)=P_w(1) and c(w)=P_w(3). For any positive integer a define

    G_(w,a)(x) = prod_(j:b_j=1)
       T_(2^floor(j/2))(x)^(2^(j mod 2) a^s_j).

Every exponent is a nonnegative integer, including odd j for which a naive square-root frequency 2^(j/2) would not be an integer circle harmonic. Then

    G_(w,a)(1)=1,
    G_(w,a)'(1)=P_w(a).

Proof: product differentiation at 1 yields a sum of the exponents times T_(2^floor(j/2))'(1)=4^floor(j/2). Multiplying by 2^(j mod 2) gives exactly 2^j. This is a circle-native compiler of the *marked polynomial evaluations* without fractional harmonics. For (10)^n it reproduces F_n at a=1 and G_n at a=3. Equivalently the negative second angular derivative of log G_(w,a)(cos theta) at zero is P_w(a).

This is a finite analytic representation; the jet by itself need not distinguish words, and it does not supply the word of an arbitrary integer without replay/other authentic source information. In particular P_w(3) is one number, not a universal certificate of convergence. A full arbitrary-word energy law or proof of Collatz would still need the joint distribution of the *selected legal* parity words and their real height.

## GA-34 — exact circle fiber of a marked arithmetic affine word [PROVED LOCAL]

Let A=2^m, B=3^s, c=P_w(3). On the actual parity cylinder the arithmetic relation is Ay=Bx+c. Since gcd(A,B)=1, the affine relation has a rational fixed point x_*=c/(A-B) for any nonempty word. The denominator is nonzero: A is a positive power of 2, B a power of 3 (including 1). Center both reports there. For any real scale M>0 define

    u=exp(2 pi i (x-x_*)/M), v=exp(2 pi i (y-x_*)/M).

Then exactly v^A=u^B. Conversely on the circle this equation has the unique common parameter lambda with u=lambda^A and v=lambda^B. Indeed choose integers a,b with Aa+Bb=1, set lambda=u^a v^b, and use the equation for both powers; uniqueness follows from Bezout. Thus the source-transport circle relation is the image of one common parameter, not a Cartesian product of independent reports. On finite m0-th roots of unity it remains exact: the same Bezout construction stays in the finite group, including when m0 shares factors with A or B. For the trivial cycle word x_*=1, A=4^n, B=3^n, and the common parameter is exp(2 pi i t/M) for the marked actual arithmetic lift t.

In real cosine coordinates U=Re u, V=Re v, the circle relation implies

    T_A(V)=T_B(U).

For one gap-2 pair (10) this is T_4(V)=T_3(U). The binary quadratic map T_2 generates T_4 by composition. On a continuously chosen local angular lift around the seam the angle transport has ratio B/A=3^n/4^n for the trivial word. The derivative in the cosine deficit coordinate 1-cos(theta) at the seam instead has ratio (B/A)^2, since that coordinate is quadratic in the angle. These scales must not be identified.

The cosine equation alone allows conjugate phases (cos equality has a sign ambiguity), and the circle equation alone loses integer winding. To reconstruct the exact arithmetic source retain the parity word, source label, orientation, integer lift, and positivity. For w=(10)^n, x<1+4^n forces t=0 on the positive cylinder (CN-03); arbitrary t>=1 is a countercontrol to capture from circle agreement. More generally an equality of circular reports can hold for different integer lifts. No universal descent theorem follows.

## Crucible and next proof target

The author's 2<3<4 correspondence SURVIVES as the exact double gap of GA-32 and the common circle fiber of GA-34, with the normalized additive signal recovered by a Chebyshev derivative. The general marked word extends the construction beyond the trivial cycle. No claim that the weighted polynomial was forced by the geometry without the declared ternary multiplicities. Arbitrarily long alternating words with t>=1 retain a positive height defect even though the normalized slope tends to zero, so interpreting the derivative gap as proof of capture FAILS. Likewise these identities do not identify the BBP selected Weyl sum with a random-bit characteristic function.

Potential next attack: construct a source-bound norm estimate on the actual marked sequence of Chebyshev jets and its circle/line lifts (including height and 2/3-adic valuation), rather than only its curvature or reference expectation. On the pi side use the exact source-conditioned trig return and orientation criteria in GA-26/28; no theorem says this Collatz jet compilation supplies their required upper estimate. Test actual nontrivial parity words and t>=1 cylinder lifts against the trivial word, and use orientation/winding mutations. The open proofs are still Collatz termination, BBP selected resonance cancellation and pi normality.

## Validation

[verify_chebyshev_bridge.js](verify_chebyshev_bridge.js) was executed in the tool's JavaScript runtime using exact BigInt, before writing the same function to the repository as a standalone Node script. Output:
- 6 full integer-coefficient polynomial cases n=0..5 (normalization, degrees, derivative and gap).
- 129 rail levels n=0..128 (recurrences and inverse-to-1 arithmetic).
- 2047 marked parity-word cases through length 10 (derivative jets versus chronological affine recurrence and binary journal).
- 204 actual shortened-Collatz cylinders, n=1..12 and t=0..16 (all parity bits, endpoints and affine signal).
- 80 finite circle fiber cases: 16 moduli including shared binary/ternary factors, n=1..5; exhaustive ordered-pair membership against the image of the common parameter.

These are finite exact checks, not independent proofs of the universal identities. No full local repository checkout, full required provenance/unittest/foundations/ordinal validation or hosted CI run in this session. No mainline merge. GA-31–34 PROVED LOCAL / DISCLOSED under the stated constructions; global selected-source bounds OPEN.
