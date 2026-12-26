# PRINCIPIA GEMINITATIS PRIMARIAE

**Research only — native adjacent-lane twin-prime admissibility, conjugate birth-boundary transport, and Bernoulli sieve geometry.** Exact parent `4672e5e87b54f4575de2b9e2e2b2d9f7aa292aed` on Claude's `research/principia-scalae-2026-12-25`, draft PR #1061. Inherit [APHEXI](APHEXI.md), [AUREAE](AUREAE.md), [GENESIS](GENESIS.md), [CONICAE](CONICAE.md), and the read-only CYCLOTOMIAE GEMINAE sister manuscript `8160be0829ba214040c338416913b964e364a118:research/2026-12-25/principia_cyclotomiae_geminae/README.md` (blob `10ca584b5c762962f481324294addee117569d82`, CG-01–08). All terms, time, signs, actual denominators, source poles, Gamma history, complementary CRT and analytic debt remain in the state. No proof of twin-prime infinitude or π normality.

The author's intuition is strong at the level of an exact source rail: the 2/3 coupling determines when two consecutive native signed-lane denominators could each be a single new odd prime, and the cyclic seam determines which two cyclotomic automorphisms the endpoints carry. The remaining primality constraints are **literal higher-primary births**, not more binary/ternary digits. We derive the exact finite mask, its inverse limit and its sole integral globally factor-free origin, a Bernoulli spectral estimate, a carried upper-bound sieve and a selected-primary cancellation result on growing twin-admissible chronology. The full-cofactor and lower-bound gates remain open.

## GP-01. The native seam is a consecutive BBP lane, not an imported prime sequence [PROVED LOCAL]

For n≥1 use the original rational force

    r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2),
    U_n=16 U_(n−1)+r(n), U_0=0.

The (-2) lane is already in the native source. Its denominator is 4(2n−1). At two consecutive clocks n,n+1 the odd parts are 2n−1,2n+1. Except for the exceptional pair (3,5) at n=2, if both are prime, divisibility by 3 forces n≡0 mod3. Put n=3k, k≥1. Then exactly

    m_−=6k−1, m_+=6k+1,
    d_−=8(3k)−4=4m_−,
    d_+=8(3k+1)−4=4m_+,
    L_−=−1/(2m_−), L_+=−1/(2m_+).                  (GP-1)

Thus the two candidates are consecutive signed deliveries of the **same authentic BBP lane** with fixed 2-adic denominator envelope v₂(d_±)=2 and v₃(d_±)=0. Each odd part is coprime to 6. In the base-6 address clock the seam is (k−1,5)→(k,1) with legal integer carry; 6k+1 and 6k+5 are in the same block and differ by FOUR, not two. They are not the twin pair. The two allowed residues are the group of units mod6, but crossing the seam matters.

The exact two-tick transport of the two signed lane deliveries is 16L_−+L_+; the ordinary difference is L_+−L_−=1/(36k²−1), and the sum is −6k/(36k²−1). These are distinct observables. The true recurrence adds the other lanes and unwrapped prior history. No averaging or replacement of the transport by a difference is authorized.

For every odd p≥5 dividing m_±, with exponent e≥1, v_p(d_±)=e. None of the other three denominators at that same clock is divisible by p: the differences from offset 4 are 3,1,2. Since the coefficient −2 is a p-unit, the instantaneous *full* r(n) has exactly that denominator valuation. The literal signed primary lane lift is

    −2 inv((4m_±)/p^e mod p^e) / p^e.               (GP-2)

Retain it with its original numerator/winding convention; it cannot be canceled by a different same-clock lane. Moreover gcd(m_−,m_+)=1, since they are odd with difference two. Their full marked odd-primary factorizations have disjoint support. A twin birth is **exactly** one odd primary on each lane, with exponent one on each. This is a statement about the literal lane factorizations, not about the unrestricted total accumulated U_n denominator, which contains other primes and can carry cancellations.

The partner whose odd part is congruent to 1 mod4 is m_ε with ε=(-1)^k; it occurs independently as a literal odd denominator at offset 7 if ≡1 mod8, or offset 3 if ≡5 mod8. The other endpoint is ≡3 mod4, so twice it occurs in the offset-2 lane. These are exact chronological embeddings but at different clocks; do not identify their accumulated states. The original adjacent offset-4 lane remains the canonical seam witnessed here.

**First-birth chronology versus adjacent recognition.** For an actual prime p≥5, the smallest literal denominator containing p anywhere in the four-lane BBP source is p itself if p≡1 mod4 (offset 7 if p≡1 mod8, offset 3 if p≡5 mod8). Otherwise p is not a legal odd denominator, and the first possible multiple is 2p≡6 mod8 (offset 2). Since all denominator bands are chronologically ordered, its first source incidence is uniquely at (p+i)/8 or (p+1)/4 respectively. These first incidences cannot cancel against a same-clock pole: the exceptional offset difference 5 cannot occur for these first p=5 or p≥7 incidences. The offset-4 twin-recognition seam is later than both first incidences. In particular **13 arrives in the actual BBP prime-jet history before 11**, even though 13 is the next prime in ordinary numerical order: 13 is denominator 13 at n=2, whereas 11 first appears as 22 at n=3. Their offset-4 pair is at n=6,7. A formal rail cannot exchange these clocks. For k=4j+r the prime endpoint congruent to 1 mod4 has first clock and its partner first clock as follows (conditional on both endpoints being prime):

| r | 1-mod-4 endpoint first n | 3-mod-4 endpoint first n | relative age |
|---:|---:|---:|---:|
| 0 | 3j+1 | 6j | 3j−1 |
| 1 | 3j+1 | 6j+2 | 3j+1 |
| 2 | 3j+2 | 6j+3 | 3j+1 |
| 3 | 3j+3 | 6j+5 | 3j+2 |

For r=0 use j≥1. These formulae follow from the exact endpoint residues mod8 above, with the other endpoint doubled. Retain the age difference and complete intermediate Gamma history; this is recognition of already activated primes, not a claim of simultaneous first births. The distinction is a source-level discriminator against treating numerical prime order as chronological prime order.

## GP-02. Conjugate boundary transport in 12/24 geometry [PROVED LOCAL]

On the 12-address frame, k even has endpoints (11,1), k odd (5,7). On both,

    m_+ == −m_− (mod 12),   m_−m_+ == −1 (mod12).     (GP-3)

CG-01 proves that the unit classes {1,5,7,11} act by Galois automorphisms on Q(i,ω), ω³=1: 5 flips Eisenstein, 7 flips Gaussian, 11 flips both, 1 is identity. The two endpoint automorphisms compose to complex conjugation; if the endpoints actually are primes, they are precisely their cyclotomic Frobenius actions. For composite endpoints these are still unit-class automorphisms, **not** prime Frobenius elements. Neither condition detects primality. The actual adjacent-source time marks are (3k,3k+1) mod12, four ordered pairs according to k mod4; we do not confuse these with endpoint prime values mod12. The 24-grid simultaneously represents the original eighth-poles and the twelfth clock. Signed origins, chronological winding and original sheet labels are attached to the observation.

At base six the seam returns two allowed residues 5→1; the two conjugation types are the next binary carry (k mod2). This is an exact arithmetic version of the primal-rail proposal, not a law of twin-prime arrivals. 6k−1 and 6k+1 sample both possible automorphism pairs at every allowed time even when both numbers are composite.

## GP-03. Native Bernoulli budget and source-specific factorization [PROVED LOCAL]

Let B₂(x)={x}²−{x}+1/6, the mean-zero circle Green kernel of H=−(1/2)∂². Its diagonal and antipode are −2ζ(−1) and ζ(−1), respectively. CG-05's discrete kernel is centered by subtracting 1/(6N²); at N=12 its antipode is −73/864, agreeing numerically with CNC-03's independently derived source variance 73/768 by a factor −9/8. The Talisman E_T has quadratic discriminant 110²−4·73²=−(8·12)² (GA-05). None of these numerical identities alone is an operator intertwiner.

For the literal pole measure M=4δ_(7/8)−2δ_(1/2)−δ_(3/8)−δ_(1/4), the primitive twelfth projected continuous Green kernel is

    K(x)=B₂(x)−B₂(2x)/4−B₂(3x)/9+B₂(6x)/36.         (GP-4)

This is CG-03/06's P12=I−A2−A3+A6, transported through the original continuous Green operator (not merely the constant-deleted finite grid). Its values at j/8, j=0..7, are exactly

    (1/9, 5/72, 0, −5/72, −1/9, −5/72, 0, 5/72).

Split the double source pairing by parity of the eighth difference. Diagonal sum of weights squared is 22; antipodal opposite-sign pair contributes another 8 units of 1/9; all other even-difference off-diagonal terms are zero. Thus even energy =30/9=40/12. The signed odd-difference off-diagonal weights after orientation total 2(8+4+2+1)=30 units of 5/72, so odd energy=25/12. Hence

    <M,P12 H^(-1)M>=40/12+25/12
       =5(8+5)/12=−5·13·ζ(−1).                    (GP-5)

This is an exact source-specific decomposition into difference sectors; an independent 24-grid centered calculation gives the same energy since M has zero mass. 13=8+5 in this decomposition, and 11,13 straddle the twelve boundary. However the factorization is not a predicate for primality, and 13's occurrence in one rational coefficient is not a derivation of the next prime. The source is fixed; an arbitrary mutation of weights need not preserve the decomposition. Even the exact CG primitive energy 65/12 and Gamma relaxation modes are static/reference observables, not the moving selected BBP floor response.

## GP-04. Exact primary-root sieve, carry and absolute origin [PROVED LOCAL]

For each prime p≥5 let a_p be inverse(6,p), or its compatible lifts modulo p^e. The two forbidden first residues are k=±a_p. They are distinct since p∤12. At every depth e, k=+6^(-1) mod p^e encodes p^e |m_− and the negative root encodes p^e|m_+. These are compatible single root towers, and the first level where a root lift fails gives the exact valuation. p=2,3 are already removed by the native seam; they have no such unit-normalized root. For a finite set S of primes ≥5 set Q=product S and

    A_Q(k)=product_{p∈S} (1−1_{k=a_p mod p}−1_{k=−a_p mod p}),
    R(Q)=product_{p∈S}(p−2),  d_Q=R(Q)/Q.            (GP-6)

CRT gives exactly R(Q) legal residues modulo Q, and each class k mod4 has exactly R(Q) legal lifts in one period 4Q, since Q is odd. Thus the two conjugate boundary types (and the four adjacent clock marks) have identical complete-period local-sieve count. On an interval of L consecutive k the count in a fixed class is L d_Q/4+O(Q), by full periods and a clipped period. The full legal states carry k=bar k+Q w, not just the residue; larger powers may be included to track all valuation witnesses and original marks. A new prime q∉S lifts every legal residue to exactly q−2 legal children among q; a root exception is explicit. This map is surjective on finite legal residues, retains winding, and induces compatible uniform counting measures.

If one blindly completes over **all** primes ≥5, the legal inverse limit is the nonempty product of local complements of the two root cylinders in product Z_p (and any compatible retained 2/3 markings). It has infinitely/uncountably many compatible reports, and Haar measure zero: for z≥5,

    d_Q=prod_(5≤p≤z)(1−2/p)
       ≤ prod_(5≤p≤z)(1−1/p)^2 ≤9/(H_floor(z))².    (GP-7)

Indeed the reciprocal Euler finite product over primes≤z includes every positive integer≤z in its Dirichlet expansion, hence is ≥ harmonic sum H_floor(z); removing 2,3 contributes exactly factor 3 to the product. The integer realization of this global no-factor constraint is **only k=0** on the signed integer lattice! For any nonzero signed k, |6k±1|≥5, coprime to6, with a prime divisor p≥5; it is excluded at that prime. At k=0 the two signed units are −1,+1. These are not a twin-prime pair. The full inverse limit never models an actual positive integer surviving an unconditional infinite sieve, including actual twin primes (their own primes eventually exclude them). This is the inherited marked-versus-completed address distinction in a native arithmetic form.

**Birth-relative primality theorem.** For k≥1 put z(k)=floor sqrt(6k+1) and S={p≥5:p≤z(k)}. Then A_Q(k)=1 iff both m_± are prime. If composite, a prime factor ≤sqrt(m_±) lies in this set because the candidates are coprime to6. If prime, the prime itself is >sqrt(6k+1), including k=1. This variable cutoff is essential. It maps the marked state to its exact primality predicate (and on failure a witness divisor), while keeping p-power exponent, actual lane label and signed lift. It imposes no infinitely-many-survivor theorem.

## GP-05. Fourier/Bernoulli geometry of the actual admissibility quotient [PROVED LOCAL]

Use normalized counting measure on residues mod p. The Fourier transform of the mask is

    Ahat_p(h)=1_{h=0 mod p}−(2/p) cos(2π h a_p/p).

The two holes are conjugates; their first-moment sine component cancels exactly. The higher-power root towers and actual signed lane numerator are retained separately. This transform concerns a deterministic divisor mask; it is not the selected BBP phase.

For any squarefree Q as in GP-6, let μ_Q be the uniform probability on legal k/Q on the unit circle. CRT with u_p=(Q/p)^(-1) mod p gives the exact normalized character product

    μhat_Q(h)=prod_(p|Q) Ahat_p(h u_p)/(1−2/p).       (GP-8)

In particular for any fixed p|Q and h not divisible by p, |μhat_Q(h)|≤2/(p−2); all other factors have modulus≤1. The same bound holds for the uniform normalized measure of legal residues in a fixed k mod4 clock class, embedded in the circle by k/(4Q), since that additional CRT factor is a unit phase and 4 is coprime to p. For the inherited circle Green norm,

    <μ_Q−Haar,H^(-1)(μ_Q−Haar)>
     =sum_(h≠0) |μhat_Q(h)|²/(2π² h²)
     ≤ (1/6)[4/(p−2)²+1/p²].                        (GP-9)

Proof: separate h divisible by p and its complement; the full Green trace is ζ(2)/π²=1/6=−2ζ(−1), and the multiples of p have 1/p² of that trace. Thus for growing primary support with largest p→∞ the normalized **reference sieve addresses** converge to Haar, with explicit Green energy decay. This does not give the density or distribution of actual twins among k in a short chronology: μ_Q is a uniform distribution across the entire CRT return period, which may far exceed the observation horizon. The inverse-limit product law is a different object from the normalized real circle embeddings.

The local mean-zero two-hole measure δ_(a_p/p)+δ_(−a_p/p)−2u_p^grid on the p-grid (u_p^grid uniform) has exact centered Green energy 2B₂(0)+2B₂({2a_p/p})−2/(3p²); this is positive, and the original physical amplitude of a centered indicator weighted by 1/p is scaled by 1/p². The conjugation symmetry does not erase the local obstruction.

## GP-06. Quantitative upper bound and singular-series boundary [PROVED LOCAL]

The finite density in GP-7 goes to zero; a sharp cutoff-independent upper bound follows from the elementary Selberg quadratic-form sieve below (derive it here, not assume twin-prime asymptotics).

For X≥2, k=1,...,floor X, define F_k=36k²−1. On squarefree d coprime to 6, CRT gives ρ(d)=2^ω(d) residue classes with d|F_k, and

    #{k≤X:d|F_k}=Xg(d)+O(ρ(d)),  g(d)=ρ(d)/d.        (GP-10)

Take real λ_d supported on squarefree d≤R, (d,6)=1, λ_1=1. The indicator of no prime 5≤p≤R dividing F_k is ≤ (sum_{d|F_k} λ_d)^2, because on a survivor only d=1 contributes. Summing and expanding gives XQ(λ)+O(sum_{d,e≤R}|λ_d λ_e|ρ([d,e])) with Q(λ)=sum λ_d λ_e g([d,e]).

Define h(r)=prod_{p|r}(1/g(p)−1)=prod(p−2)/2 for squarefree r coprime to6. For such d,e, g([d,e])=g(d)g(e)/g((d,e)) and 1/g((d,e))=sum_{r|(d,e)}h(r). Hence

    Q(λ)=sum_{r≤R} h(r)y_r²,
    y_r=sum_{d≤R:r|d} λ_d g(d),
    λ_1=sum_r μ(r)y_r.

All sums over the same squarefree support. The least value subject to λ_1=1 is 1/G(R), where

    G(R)=sum_{r≤R} μ²(r)/h(r),   y_r=μ(r)/(h(r)G(R)).
    λ_d=g(d)^(-1) sum_{m≤R:d|m} μ(m/d)y_m.

Proof: Cauchy–Schwarz gives 1 ≤ G(R) Q, and the explicit y attains equality; finite Möbius inversion on multiples gives λ exactly, including boundary r≤R. Since |λ_d|≤g(d)^(-1)≤d, and ρ([d,e])≤de, the total remainder is O(R^6). This crude but sufficient bound is not an optimized Selberg sieve.

For completeness G(R)≫(log R)^2. Since 1/h(r)≥2^ω(r)/r, restrict the ordered factorizations r=ab to a,b≤L=floor sqrt R with (ab,6)=1, ab squarefree. Put H_6(L)=sum_{a≤L:(a,6)=1}1/a≫log L. Under the product of the normalized harmonic measures on these a,b, the probability of p²|a, p²|b, or p|a and p|b is each at most 1/p² for p≥5 (drop the remaining upper bound after dividing by p or p²). The union of bad events is at most 3 sum_{n≥5}1/n²≤3/4, by the integral test. So the retained harmonic pair mass is ≥H_6(L)^2/4, and every retained pair is counted by 2^ω(r)/r with r≤R. This proves the lower bound. No assumed prime number theorem or unproved lower-bound sieve is needed.

Choose R=floor X^(1/12) (small X can be absorbed by a constant). Then R^6≤X^(1/2) and G≫log²X. Each twin pair with m_−>R is a survivor, while m_−≤R costs O(R). Therefore

    #{1≤k≤X: both 6k±1 prime} ≪ X/(log X)^2.         (GP-11)

This is the familiar upper-bound twin sieve, here on the actual adjacent-lane centers with all exact divisor and source witnesses. It proves vanishing prevalence, not infinitely many twins nor a Hardy–Littlewood asymptotic.

There is a positive singular-series ratio: for p≥5, the local factor relative to two independent single-divisibility masks equals (1−2/p)/(1−1/p)^2=1−1/(p−1)^2. Its infinite product is positive by convergence of sum (p−1)^(-2). If measured against all integer starting addresses m, the p=2 condition has ratio 2 and p=3 ratio 3/4; hence the total ratio is (3/2) product_{p≥5}(1−1/(p−1)^2) =2 prod_{p>2}(1−1/(p−1)^2). This is just the regularized ratio of exact finite CRT densities, not an estimate of the count on the short real interval after a moving square-root cutoff.

## GP-07. Selected chronological BBP cancellation on growing twin-admissible reports [PROVED LOCAL / inherited AU-07 and AP-08]

Return to AU-05/07's true B-row shell, Z=e(X5+X11) with both nonzero fixed harmonics, λ=log(2+B), and its original good-epoch/exceptional mass ε_B. For each declared chronological clock n let the tested mask be zero unless n≡0 mod3. Otherwise put k=n/3 and retain A_Q(k) and the class k mod4. This is an exactly periodic observable of the *actual* chronological row, with period 12Q. It queries the adjacent offset-4 deliveries GP-1, but does not replace the original shell or its tested phases.

AP-08/AU-13 permits adjoining this mask and clock to any original allowed finite report by replacing J by J'=lcm(J,12Q). For both harmonics nonzero,

    ||E_B[Z|R']||² ≪ λ²J'/B+B^(−1/6)λ³+ε_B
                       +(k₂+1)λ²/B.                (GP-12)

Here k₂ is the binary principal-report depth; axes use the existing extra J'/Q_min term and original range. Via Cauchy–Schwarz, for any one legal mask/class cell C (including the true time n≡0 mod3), with empirical mass p_B(C)>0,

    |E_B[Z|C]|² ≤ ||E_B[Z|R']||²/p_B(C).            (GP-13)

This also controls any bounded R'-measurable weights after paying their L² norm and normalization as appropriate. The original estimate is for selected born-primary characters; no derivative of the mask is injected into the force. The next chronological row is still kept; the condition is a deterministic report available at each n including intended adjacent address, not an assertion that all future primary data have been observed.

Example with growing sieve: z=floor log log(3+B), Q=prod_(5≤p≤z)p, so Q≤z^z=B^o(1). Each class of k mod4 has mass d_Q/12+O(Q/B) in a B-row chronological interval, where d_Q≥prod_(j=5..floor z)(1−2/j)=12/[z(z−1)] for z≥5; since primes are a subset, the lower bound follows by telescoping. Choose AP-08 depths with J=O(B^(1/4)), k₂=O(log B), so J'≤12QJ=B^(1/4+o(1)). AU-07's ε_B=O(λ^(−η)+λ^(−1/4)), η>0. Multiplying the RHS of GP-12 by O(z²) still tends to zero, including axes because Q_min≫B/λ^(1+.01). Thus the authentic selected-primary phases cancel even on each increasing finite twin-wheel class, after renormalizing by its diminishing mass. This is a genuine extension of the existing selected estimate into the native twin-candidate observer. It is not statistical independence of prime births, cannot put z=sqrt(6k+1) in the bound (the period budget and mass cost fail), and does not imply cancellation on actual twin primes or on the full cofactor. The uniform complete-period GP-09 does not bridge that resolution gap.

## GP-08. Hostile controls and next lamp [OPEN / SHORTCUTS REFUTED]

For any finite legal sieve observation, take its residue k_0 modulo Q and any compatible chronological class modulo a finite period C. Select distinct new primes a,b≥5 not dividing lcm(Q,C), and impose k≡6^(-1) mod a, k≡−6^(-1) mod b. CRT leaves infinitely many positive k with the original finite report and with m_− a proper multiple of a, m_+ a proper multiple of b. These are simultaneous composite controls at every fixed finite depth; choose the new primes above every reported cutoff. This construction does not assert that any particular legal residue contains infinitely many twin primes. Absolute integer winding and the actual growing prime support distinguish the controls; they have not been discarded from the state. It is a counterexample to a finite-clock-only primality certificate, not to a full marked observer with exact factorization.

GP-07 controls only report-measurable weights on actual born-primary phases. As in AU-08, changing the absolute origin or complement can preserve the reported sieve masks, transported clocks and born marks while locking an altered completed phase. The authentic zero origin, actual paired numerators and Gamma complement are the required further constraints. None of GP-05's finite spectral vacuum convergence, GP-06's counting upper bound, GP-07's selected phase estimate, or GP-03's static source energy is a lower bound for actual twin arrivals or a full-BBP cofactor estimate. Proving twin-prime infinitude would require new information excluding persistent composite obstruction at the moving square-root sieve and controlling a genuine lower-bound detector (including the parity problem); proving π normality requires the distinct paired complementary phase cancellation. These are different open problems.

**Next discriminator:** on literal adjacent births at n=3k, n+1, compute the signed Gamma-transported paired complementary current conditioned on the prime-resolved root tower and its *actual* absolute origin. Compare the true source to the CRT composite controls, not to a resampled root or an invented prime arrival. To make a twin lower-bound claim, supply an independent sensitive probe for the missing prime parity information at growing cutoff; to make a BBP claim, bound the genuine residual against its instantaneous selected phase.

## Reproduction

Run `python geminitatis_probe.py > GEMINITATIS_RESULTS.json` plus the dedicated unittest. Exact checks: literal rational deliveries, first-incidence prime-clock scan, instantaneous p-denominator valuation and lane exclusivity, full birth-relative factor oracle against square-root sieve, Bernoulli 8-grid pairing and independent 24-grid projection, carried CRT class counts, simultaneous hidden-factor hostile controls, exact finite Selberg quadratic form and majorant. Inherited native BBP modular phases provide finite selected-mask diagnostics at two shell sizes, explicitly not an asymptotic or lower-bound proof. See [ledger](GEMINITATIS_CLAIMS.md) and [receipts](GEMINITATIS_RESULTS.json).
