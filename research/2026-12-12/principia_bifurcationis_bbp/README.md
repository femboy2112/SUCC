# PRINCIPIA BIFURCATIONIS BBP — signed half-clocks, binary carry repayment and polyphase Green action

2026-12-12 (America/New_York). Author cue: pi may have an intrinsic source-dependent response, filtered through the radix-16 coupling. Additive child of TRANSDUCTIONIS #919 at 855162e4abd69ce94cb12f7254c7fe6dd643e243, HB #918, VACUI #917 and FR #916. Main observed at 4f36fefefd779962d8dd1f76a36e103bd8972408. No main/archival/core/canonical ledger/sibling edits or merges.

## Source and claim boundaries

Read AGENTS.md, docs/PI_NORMALITY_FRONTIER.md, PS-01–03 in research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md, CVL-02–04 in research/2026-12-10/principia_circuitus_vacui/THEOREMS.md, research/2026-10-25/BBP_RESONANT_LAG_DESCENT.md, research/2026-10-30/noether_radix_ward/NOETHER_RADIX_WARD.md, research/2026-11-15/bbp_gamma_mellin_phase_bridge/THEOREMS.md, research/2026-11-01/arctan_reciprocity/PROOFS.md and arctan_chiral_solenoid/ARCTAN_RECIPROCITY.md, research/2026-12-06/interferentia_reflected_half_density/MACHIN_COFACTOR.md, and research/2026-12-12/principia_transductionis_bbp/README.md (parent TD-01–07). The original angular/coboundary decomposition and the angular/radial eight-lane coefficients are inherited, NOT rediscovered here. The new local synthesis is an explicit signed half-clock of the genuine four-pole recurrence with exact 2-adic signatures and carry-repayment intervals, quantitative inverse polyphase Green transport, and a stationary quartic masking obstruction, with independent exact source-cell tests.

Classical source: Bailey, Borwein and Plouffe, On the rapid computation of various polylogarithmic constants, Math. Comput. 66 (1997) 903–913, DOI 10.1090/S0025-5718-97-00856-9, NASA report https://ntrs.nasa.gov/citations/19970009337. The angular-only negative-four series is the classical Adamchik–Wagon variant (1997), as recorded by Kaltofen and Vinroot, https://kaltofen.math.ncsu.edu/Pi/pi/pi.html (public page inspected). The ordinary equivalence of normality in bases which are positive integer powers of each other is classical; below derive a finite quantitative Green version, also covering the signed negative-four phase clock. No claim of academic priority for classical partial fractions, digit-law constructions, Fourier/Parseval, or normality equivalence. No physical ER=EPR, heat or autonomous talisman claim; no pi-normality proof or RH/Collatz theorem. All probabilities below are declared finite or explicitly constructed comparison laws, except uniform sampling of marked actual chronological clocks.

## BF-01 — a common return scale and a native two-clock decomposition (PROVED LOCAL)

Keep literal b=16, U_0=0, U_n=16 U_(n-1)+r(n),

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

Use the original kernel (inherited arctan source identity)

    g(t)=(4-2t³-t⁴-t⁵)/(16-t⁸)
        =(1-t)/[(2-t²)(t²-2t+2)].

Its integral α on [0,1] is π/16. In reduced form its simple poles are +/-sqrt(2) and 1+/-i, all genuine. For a representation of THIS SAME rational kernel of the form polynomial/(b'-t^m), each pole ρ must satisfy ρ^m=b'. Comparing +sqrt(2) and 1+i forces m divisible by 8 (their ratio is exp(iπ/4)); comparing the negative real pole is consistent. Thus the minimal positive integer scalar geometric grouping of this specified form has m=8,b'=16. This is not a universal minimal BBP radix theorem: different kernels, integrals, variable changes, or multiple factors can use other radices. In particular the two angular poles alone have ratio i, so their minimal common power m=4 gives -4. The real pair already admits a +2 grouping; use +4 as the common half-octave clock.

Decompose the actual kernel by elementary partial fractions:

    P(t)=-t/[4(2-t²)]=-(2t+t³)/[4(4-t⁴)],
    M(t)=(2-t)/[4(t²-2t+2)]=(4+2t-t³)/[4(4+t⁴)],
    A(t)=1/[4(t²-2t+2)]=(t²+2t+2)/[4(4+t⁴)].

Then g=P+M. Integrals on [0,1] give ∫P=-log(2)/8, ∫M=log(2)/8+α, ∫A=α. Indeed P is the derivative of log(2-t²)/8; M is the derivative of -log(t²-2t+2)/8 plus A, and A integrates to atan(t-1)/4. The radial contribution P+M-A is the inherited exact coboundary of (1/8)log[(2-t²)/(t²-2t+2)] with equal endpoint values zero. Thus π appears as a relative angle, not from statistical averaging. This split does not imply its radix orbit is equidistributed.

Define the three rational zero-seeded raw clocks X_0=Y_0=Z_0=0,

    X_k=4 X_(k-1)+p_k,
    Y_k=-4 Y_(k-1)+m_k,
    Z_k=-4 Z_(k-1)+u_k,
    p_k=-1/[2(4k-2)]-1/(16k),
    m_k=-1/(4k-3)-1/[2(4k-2)]+1/(16k),
    u_k=-1/[2(4k-3)]-1/[2(4k-2)]-1/[4(4k-1)].

These forces are the moments of the rational numerator polynomials for denominators 4-t⁴ and -4-t⁴ (retain the minus in the latter). Geometric expansion on [0,1], absolutely convergent, gives

    X_k+∫ t^(4k)P(t)dt=4^k ∫P,
    Y_k+∫ t^(4k)M(t)dt=(-4)^k ∫M,
    Z_k+∫ t^(4k)A(t)dt=(-4)^k α.

The last endpoint is exactly the classical negative-four π series, at normalization π/16. The full two-sector raw sum is

    V_k=X_k+(-1)^k Y_k,
    V_0=0,   V_k=4 V_(k-1)+a_k,
    a_k=p_k+(-1)^k m_k
        =1/(4k-3)-1/(8k) (odd k),
         -1/(4k-3)-1/(4k-2) (even k).

Direct arithmetic gives 4 a_(2n-1)+a_(2n)=r(n), so V_(2n)=U_n at every actual clock. The reflected version (-1)^k V_k evolves with multiplier -4 and force (-1)^k a_k; its two-step return is the same U_n. The root geometry explains the signs of the component multipliers; the marked odd/even force and zero origin are still necessary. No independent seed can be inserted.

The exact difference to the angular-only raw clock is

    V_k-(-1)^k Z_k=-∫ t^(4k)P(t)dt-(-1)^k∫ t^(4k)(M(t)-A(t))dt.

Since |P|<=1/4 and 0<=M-A=(1-t)/[4(t²-2t+2)]<=(1-t)/4, the absolute difference is <=1/[4(4k+1)]+1/[4(4k+1)(4k+2)]. Thus deleting the compensated radial sector at a finite clock is not an equality; the error is explicitly paid. At the endpoint the radial integral vanishes. The original zero-seeded sum is not replaced in any of the selected-source calculations below.

## BF-02 — binary signature and the two scales of real error (PROVED LOCAL)

For U_n the reduced denominator is odd: the two terms 2/(8n-4) and 1/(8n-2) sum to (3n-1)/[(2n-1)(4n-1)], and the other denominators are odd. Induct on the recurrence. The half-step satisfies

    V_(2n-1)=4U_(n-1)+1/(8n-7)-1/[8(2n-1)].

The first two terms are 2-integral, while the last has 2-adic valuation -3, so v2(V_(2n-1))=-3. Multiplying by 8 gives the stronger exact residue, with reduction of odd denominators by modular inverse,

    8 V_(2n-1) ≡ -(2n-1)^-1 (mod 8).

The even step restores the odd denominator. This statement concerns the actual rational raw lift, not a reduction map of the real circle or the completed irrational angle. Taking the real fractional part subtracts an integer and does not change the negative valuation. The intermediate signature cannot be erased merely because both steps have the same completed angular interpretation.

Let T_n=∫_0^1 t^(8n)g(t)dt be the genuine positive completion, 0<T_n<(8n+1)^-2, U_n+T_n=16^n α. Using U_n=4V_(2n-1)+a_(2n),

    V_(2n-1)-4^(2n-1)α =
        [1/(8n-3)+1/(8n-2)-T_n]/4.

It is positive and bounded above by 1/[2(8n-3)], with leading asymptotic 1/(16n). The even clock undershoots by T_n=O(n^-2). Inherited source endpoint expansion gives T_n~1/(64n²); alternatively g(t)/(1-t)->1 at t=1, and beta integral comparison gives that leading term. Both underlying partial-fraction kernels have order-one nonzero endpoints P(1)=-1/4, M(1)=1/4. Their opposite leading endpoint contributions cancel at the even clock. The opposite-sign half-clock errors are a source-specific finite asymptotic, not a bound on the distribution of selected phases.

**Operational cost.** On I_B=[B,2B), define completed μ=B^-1 Σ δ_{16^n α mod1}, and pooled ν_+=(μ+(T_4)_*μ)/2, ν_-=(μ+(T_-4)_*μ)/2, with T_a(x)=a x mod1. The paired raw windows use V_(2n), V_(2n+1) and their reflected counterparts. Their mean displacement from the corresponding completed pooled measure is at most [(8B+1)^-2+1/(16B)]/2, by the odd formula at n+1. Parent TD-05 thus gives half energy-constrained diamond transport cost at most 2π sqrt(E) times this displacement. For the even window alone the cost is <=2π sqrt(E)/(8B+1)². At fixed E both vanish; at moving E the half-clock estimate requires E=o(B²) for this bound to vanish, whereas the original even-clock tail bound permits E=o(B⁴). This is a quantitative reason the original two-step BBP window may be better calibrated, not a result about its selected normality.

## BF-03 — exact carry repayment intervals (PROVED LOCAL)

For n>=2 let a=a_(2n-1)>0 and c=a_(2n)<0. Then a<1, -1<c<0, 0<r=4a+c<1 by the literal four poles and their positive split. Let x be any starting circle representative in [0,1). For the marked half-steps put j=floor(4x+a), y={4x+a}, l=floor(4y+c). The exact combined carry is

    floor(16x+r)=4j+l.

Here j in {0,1,2,3,4}, l in {-1,0,1,2,3}; no false assertion that each raw carry is a completed base-four digit. The first overflow j=4 occurs iff x>=1-a/4. On that interval 4y+c=16x+r-16, which belongs to [c,r), so l=-1 or 0. The first overflow is repaid (j,l)=(4,-1) exactly on

    [1-a/4, 1-r/16),

and survives as a hexadecimal overflow (j,l)=(4,0) on [1-r/16,1). Their reference lengths are -c/16 and r/16 respectively; the total first-overflow width is a/4. The entire second-step negative-carry event has uniform reference length -c/4 because the affine modulo-one map 4x+a preserves Haar. These exact intervals include the stated endpoint conventions; n=1 is excluded from these restricted carry alphabets.

By expansion a~1/(16n), r~15/(64n²), hence the surviving fraction of the first overflow interval is

    (r/16)/(a/4)=r/(4a)~15/(16n).

This is source-derived leading cancellation of the anomalous half-step carries, NOT the probability of a selected BBP overflow. Uniform reference widths cannot substitute for actual chronological visits. The signed forcing and raw carry marks must remain intact. The exact tests use rational cutpoint sweeps and actual source cells separately.

## BF-04 — the polyphase coherence split (PROVED LOCAL)

For a finite probability cloud μ, use the inherited mass-zero Green Hilbert feature Φ(x) with mean-zero Fourier coordinates e(hx)/(sqrt(2)π|h|), h!=0, and norm squared 1/6. Write ψ(μ)=∫Φ dμ, J(μ)=||ψ(μ)||² (meaning J(μ-Haar)). Its real kernel is the periodic B2. Extend the norm to signed/complex zero-mass measures using the same declared Fourier basis.

For a integer and r>=1 with a^r=b=16 (a=4,-4,r=2; a=2,r=4), put μ_j=(T_a^j)_*μ, ν=r^-1 Σ_(j<r) μ_j. In the common complexified Green Hilbert space form the marked DFT

    A_l=r^-1 Σ_(j=0)^(r-1) exp(-2πi l j/r) ψ(μ_j).

Finite Fourier orthogonality yields the exact identity

    Σ_l ||A_l||² = r^-1 Σ_j J(μ_j),   ||A_0||²=J(ν).

For r=2 it is simply

    [J(μ)+J((T_a)_*μ)]/2 = J(ν)+||(ψ(μ)-ψ((T_a)_*μ))/2||².

The nonzero clock-phase sectors are the exact cost hidden by pooling. This is a common-basis transported contrast, not independence of the phases or evidence of physical interference. Normality is not just the disappearance of one Fourier frequency or the cancellation of one phase sector. The identities are true even off the authentic chronology. The actual orbit constraint in BF-05 is what pays for their connection to normality.

## BF-05 — quantitative inverse polyphase transport on the actual orbit (PROVED LOCAL; decay OPEN)

Let μ=B^-1 Σ_(n=B)^(2B-1) δ_(T_b^n α) be the completed shell, b=16, ν the r-phase pool of BF-04. The forward bound follows from Fourier indices:

    J((T_a^j)_*μ) <= |a|^(2j) J(μ),
    sqrt(J(ν)) <= [r^-1 Σ_(j<r)|a|^j] sqrt(J(μ)).

For inverse transport define C=1/sqrt(6), any positive integer K, and the nonnegative function

    G_K(x)=||K^-1 Σ_(j=0)^(K-1) Φ(T_b^j x)||²
          =K^-2 Σ_(i,j<K) B2({(b^i-b^j)x}).

Haar integration gives ∫G_K dm=1/(6K), since diagonal terms are 1/6 and every off-diagonal integer dilation of B2 has mean zero. The weak derivative norm is bounded by

    L_K=(2/(sqrt(3) K²)) Σ_(0<=i<j<K)(b^j-b^i).

Indeed the norm of d[B2({D x})]/dx is |D|/sqrt(3), by integer periodicity and ∫_0^1 (2x-1)² dx=1/3; sum with the actual signs using triangle inequality. The primitive identity TD-04, ||g_(ν-m)||²_2=J(ν)/2, gives the exact dual bound

    |∫G_K dν-1/(6K)| <= L_K sqrt(J(ν)/2).

G_K is periodic Lipschitz; distributional integration by parts follows by smooth periodic approximation (uniform convergence and L² derivative convergence), or the BV primitive pairing. Because μ<=r ν as positive measures, ∫G_K dμ<=r∫G_K dν. On the actual consecutive b-orbit, each T_b^j#μ differs from μ by shifting j endpoint clocks. In Green norm their difference is <=2C j/B (also bounded by 2C). Thus the mean feature of the K-shift pooled b-shell differs from ψ(μ) by <=C(K-1)/B. Jensen on G_K now proves the quantitative inverse

    sqrt(J(μ)) <= C(K-1)/B +
       sqrt[r/(6K)+r L_K sqrt(J(ν)/2)].

This estimate uses only the genuine same-orbit chronological relation and positivity, not an independent phase assumption. It is valid for every B,K; no fitted rates. For fixed K and J(ν)->0 along all integer B, the limsup of J(μ) is <=r/(6K); take K->infinity. Conversely the forward bound gives J(ν)->0 if J(μ)->0. Thus each pooled phase cloud is a valid equivalent normality target for the original radix-16 completed orbit. For ordinary positive a=4 or 2 this recovers the classical power-base equivalence with explicit finite error. For signed a=-4 the pool uses reflected alternate phases, not a positive base digit definition; the same inequality applies because (-4)²=16. The source half-clock and angular-only clock may be substituted only after paying BF-01/02's transport error at fixed resolution.

There is a weak explicit rate consequence, not a claim of optimality: if J(ν)>0 is small, choose K=max(1,floor(min(sqrt(B),log(1/J(ν))/(4 log b)))). Then L_K=O(b^K), and the second square-root term controls J(μ) by O_r(1/K+J(ν)^(1/4)+K²/B²). Since the finite pool has at most rB atoms, TD-08 gives J(ν)>=1/(6r²B²), so log(1/J(ν))=O_r(log B); along a vanishing sequence the minimum eventually chooses the log scale. Thus this particular inverse gives J(μ)=O_r(1/log(1/J(ν))) along that sequence. The bound can be weak at finite B and is not claimed sharp. A source-specific bound on the pooled law is still missing.

## BF-06 — a stationary countermodel to linear inverse transport (PROVED LOCAL)

Even exact radix-16 invariance does not make the Green energy of the phase pool a uniformly linear proxy for individual phase energy. Here is a hostile *non-BBP* comparison with the right radix structure.

For 0<ε<1/4, let μ_+ and μ_- be distributions of infinite base-four digit streams with independent digits, alternating the digit laws

    p_±=(1/4±ε, 1/4∓ε, 1/4, 1/4),

starting with plus or minus, respectively. Existence is the usual product probability on digits, pushed to [0,1]; both measures are nonatomic because maximal cylinder mass decreases geometrically. T_4#μ_+=μ_-, T_4#μ_-=μ_+, hence both are exactly T_16 invariant. Let ν=(μ_++μ_-)/2.

Write F_± for CDFs on [0,1], G_±(x)=F_±(x)-x. For x=(j+y)/4, j=0,1,2,3, y in [0,1), put c=(1,-1,0,0), B_j(y)=Σ_(i<j)c_i+c_j y, so |B_j|<=1. The exact recursion is

    G_±(x)=±ε B_j(y)+(1/4±ε c_j)G_∓(y).

Let M=max(||G_+||∞,||G_-||∞). Then M<=ε+(1/4+ε)M, so M<=2ε. The pooled CDF discrepancy H=(G_++G_-)/2 obeys

    H(x)=H(y)/4+ε c_j [G_-(y)-G_+(y)]/2.

Consequently ||H||∞<= (4/3)ε M<= (8/3)ε². The mean-zero primitive is H minus its Lebesgue mean, so

    J(ν)=2 Var_[0,1](H)<= (128/9)ε⁴.

Meanwhile the first harmonic of μ_+ factors across the first digit and the remaining tail. Its first-digit factor is ε(1-i) (the uniform four-root sum vanishes), and the tail factor E_(μ_-) e(Y/4) has modulus at least 1/sqrt(2), because its phases lie in the first quarter-circle and their real part after rotation by -π/4 is at least 1/sqrt(2). Hence |hat μ_+(1)|>=ε and

    J(μ_+)>= ε²/π².

Thus no universal constant C can make J(μ)<=C J((μ+T_4#μ)/2) on the T_16-invariant probability class. Pooling can conceal the entire leading second-order Green defect, even with exact chronological invariance at the level of the measure. This does not refute the nonlinear inverse or the classical normality equivalence. The construction is a declared digit-law comparison, not the authentic BBP zero-seeded orbit. The finite-cylinder tests use a uniform tail, not an assertion that the finite truncated models themselves are exactly invariant. This comparison supports retaining the full clock-phase contrast rather than mistaking smaller pooled energy for elimination of the selected obstruction.

## BF-07 — actual source certifications and next probe

Executed local Python independent.py: exact rational replay of 400 half steps from zero, including 200 exact original full-clock matches, 200 intermediate valuation/residue signatures and 200 actual carry identities. Independent signed half-clock and literal four-pole fixed-point enclosures on B=256,1024,4096,16384, ten hexadecimal digits per cell. K=4B+60 is even; L_k=sum_(j<=k) floor(4^(K-j)a_j) is a lower bound for 4^(K-k)V_k with error <k, valid also for negative forcing because floors are directed. Separately replay the original four poles at P=K/2 and the same integer scale. All original raw even cells match those of the refined clock. Intersect the two terminal enclosures including the genuine positive tail <1 in that scale to certify completed even/odd cells. Every cell accepted by equality of shifted interval endpoints. Counts: 43,520 half-clock raw cells, 21,760 original raw cells, 43,520 completed half-clock cells. Total 108,800 accepted cells across the three readouts (not all independent arithmetic data). No external π digits.

Exact sorted B2 energies on those cells are preserved in RECEIPT.json, including raw original, raw half-clock pool, completed even, odd, positive-four pool, reflected negative-four pool. Since each phase lies within one cell width of its representative (reflection changes the endpoint appropriately; α is irrational), the Bernoulli kernel's 1-Lipschitz property on the circle bounds the true individual J error by 2/16^10. All energy decimals are renderings of exact rationals, not interval eigensolves. The two-phase contrast may be recovered by BF-04 with error <=4/16^10. At B=4096 the completed even and odd energies are approximately 3.86090238e-5 and 4.26259532e-5, positive-four pooled energy 9.87097253e-6; the hidden sector is approximately 3.0746516e-5. At B=16384 the corresponding values are 5.44917606e-6, 2.75077053e-6, 1.54827643e-6 and hidden 2.55169687e-6. These are finite observations, not a decay fit. Negative-four pooling does not always improve on positive-four pooling; both are retained. Across the 21,756 certified available raw pre-step clocks within those four separate shells, no first-half overflow or full hexadecimal overflow was seen; zero uncertain classifications. The exact finite-cell test excludes the preceding clock outside each shell. This zero observation is not a universal no-overflow theorem; the uniform reference widths were already very small and are not asserted to govern the actual frequencies.

Exact JS probe.mjs executed in tool isolate: rational polynomial identity; 249 source carry-width configurations n=2..250, 5,229 rational intervals and 5,229 endpoints; 30 alternating-digit finite cylinder cases with 27,300 CDF cell checks and exact piecewise-linear Green integrals; 45 finite rational orbit/polyphase configurations and 180 exact squared Green dual-envelope/Jensen checks. These use independent comparison models, not fresh independent reasoners. The Python source blob 7f211ab9837e036b79946ac5a8609e1ed77522c2 matches the locally executed file. Actual source tests and synthetic masking controls are separate.

**Next verdict-changing probe.** We have two exact source-level filters, one alternating and one compensated, and a sufficient operational bound in either pooled clock, but the selected decay remains OPEN. The necessary new arithmetic estimate is on the marked zero-seeded phase sums (or full Green response) of at least one of the exact half-clock/negative-four angular histories, preserving the radial correction and selected seed. Generic smoothness of the forcing, exact binary repayment, conditional Gamma endpoint law and pooling cannot imply that bound. Use BF-06 as a hostile test of any attempt to infer a linear comparison of phase energies. Retain the original raw, even, odd, pooled and contrast readouts; test arbitrary same-forcing wrong seeds (TD-07) and the inherited rational-moment shadows. A same-forcing anchor c changes V_k by 4^k c, and U_n by 16^n c; all force/carry-width identities remain true, so they cannot select the origin alone. No finite sample resolves the asymptotic conjecture.

Fellowship: Frodo follows the original half-step sequence and literal zero boundary; Sam retains pole, sign, parity, binary valuation, real carries, radial compensation, and the ordered phase-cell receipts; Smeagol proposes a reduced clock; Gandalf verifies exact even return and BF-05's quantitative inverse. Gollum discards the nonzero DFT sectors, inserts a new seed or calls the interval widths actual probabilities. CUCC is the same-source coupled readout. BF-01–06 are scoped paper proofs with classical ingredients credited; BF-07 finite observations and open proof target. Full repository tests, provenance/observer/ordinal scripts, Lean and hosted CI not certified here. Run python independent.py; node probe.mjs.
