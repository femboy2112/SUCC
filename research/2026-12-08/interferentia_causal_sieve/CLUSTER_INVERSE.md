# CP-08–10 — Quantitative inverse theorem for the missing shrinking-tube occupation

Use #751 HG-09 and #752 SIGNED_OCCUPATION for the prior selected tube consequences. This packet adds a fresh-prime additive counting/entropy constraint on a hypothesized periodic cluster. It does not assume the cluster exists. All statements here use raw P phases, not rounded H-cofactors at the exponential scale.

## CP-08. Deterministic additive separation on the actual source

Let B be large, D=lcm(odd integers <=16B), and choose clocks n_i in distinct nonprefix P-active fresh-prime blocks (p=1 mod4 in (8B,8(2B-1)]), with one actual prime p_i in each block. Write x_i=frac U^P_(n_i)=a_i/D, and P=prod_i p_i, Q=D/P. Let r/q be a fixed rational periodic alias with q positive, gcd(q,P)=1. Suppose each x_i is within circle radius rho<1/2 of r/q. Pick signed real lifts d_i=q(x_i-r/q-m_i) in [-q rho,q rho], m_i integer. Thus d_i mod1=q x_i mod1, and D d_i is an integer.

Take finite independent coefficient choices J_i uniform in {0,...,p_i-1}. This does not change any source state, and defines an additive probe, not a probability distribution on pi. Define
    Y=sum_i J_i d_i, A=D Y in Z,
    X=A mod P, Z=A mod Q.
The map from coefficient tuples to X is bijective: solve the congruences at the p_i in reverse chronological order. Each prime sees zero from all earlier rows, a unit in its own row, and already determined later coefficients. Multiplication by q preserves the unit. Hence X is uniform, Z is a deterministic function of X, and all P real sums have distinct residues mod D. Their variance is exactly
    sigma²=Var Y=sum_i (p_i²-1) d_i²/12
             <= (q rho)² sum_i(p_i²-1)/12.             (CP-8)
If sigma=0 and m>=1, this would contradict distinctness; hence sigma>0. By Chebyshev at least 3P/4 of these distinct real rational points lie within 2sigma of their mean. They are separated by 1/D on the real line. Thus
    3P/4 <= 1+4D sigma,
and in particular
    rho >= sqrt(12)(3P/4-1)/(4q D sqrt(sum_i(p_i²-1))). (CP-9)
This is a genuine selected source occupation constraint, stronger than pairwise lattice separation when many fresh primes participate. At rho=B^a/D with fixed a>=0, using p_i~B and m<=B, it implies m<=a+3/2+O(1/log B). Thus only O_a(1) selected birth blocks can contribute to such an ultrafine raw cluster around any fixed rational alias. PNT supplies M=o(B) for this P-active partition (PNT in fixed progression mod4 is enough; no BHP-in-progression assumption). The initial prefix costs M. This yields an o(B) occupation upper bound at that ultrafine radius. It does NOT transfer to cofactor or completed phases at exponentially fine radius without paying their much larger projection/tail errors.

## CP-09. The complementary CRT coupling that a polynomial tube would require

At resolution P define T=floor(P{Y}). Conditional on Z, X gives P distinct evenly spaced phases of the circle. Each half-open P-bin contains exactly one such phase. Consequently T is a bijection of X given Z. Under the ACTUAL additive-probe joint distribution,
    H(X|Z)=H(T|Z)<=H(T)<=H(floor(PY)).
The last inequality uses reduction mod P. All logs are natural. The variance of floor(PY) is <=(P sigma+1/2)^2 by L2 triangle inequality for the centered error, which has range length at most one. For an integer variable V, H(V)<=1/2 log(2pi e(Var V+1/12)): add independent uniform noise on [-1/2,1/2), use disjoint cells and the Gaussian maximum entropy inequality. Therefore
    I(X;Z) >= log(1/(sigma+1/P)) - (1/2)log(2pi e).   (CP-10)
This inequality is meaningful when sigma+1/P is small. It is entropy in the finite ADDITIVE experiment, not KL of actual chronological digits. The capacity H(Z)<=log Q can be huge.

There is also a strong TV inverse statement. Let Y0=E Y. Under the true joint law the event dist({Y},Y0 mod1)<=d has probability >=1-sigma²/d², by Chebyshev. Under the product reference Uniform_P x Law(Z), conditional grid uniformity makes its probability <=2d+2/P for 0<d<1/2. Hence
    TV(Law(X,Z),Uniform_P x Law(Z))
       >= 1-sigma²/d²-2d-2/P.                         (CP-11)
For sigma->0 and P->infinity, take d=sigma^(2/3) eventually to get TV>=1-O(sigma^(2/3)+1/P). This proves a near-maximal coupling requirement, using the actual arithmetic ports.

If HG-09's positive-density shrinking-tube scenario occurs on a subsequence, it provides a fixed bounded-period alias with at least epsilon B visits to radius O(log B/B²) in completed phases. Transfer to RAW x_n by O(B^-2) (cofactor irrelevant), and take one hit from each P-active birth block after the prefix. M=o(B) implies the number of selected blocks tends to infinity. PNT in mod4 also gives m<=O(B/log B). All p_i~B, q fixed, and (CP-8) gives sigma=O_q(sqrt(log B/B)). It follows that such a cluster forces
    I(X;Z) >= (1/2)log B - O_q(log log B),
    TV >= 1-O_q((log B/B)^(1/3)+1/P).
This is a quantitative source-coupling cost, not a contradiction: the complementary coordinate is itself a deterministic function of the independent coefficient bank. It may encode the whole bank, even absent any concentration. The finite cluster control has maximal coupling, while a constant complement grid has zero coupling. The inverse is one-way. In particular it would be unjustified to posit I=o(log B) for the full Q as a general source property; unused fresh primes can already retain coefficient information. A useful next step must identify a *restricted* complementary predictor (e.g. a declared local low-height projection) with a genuinely paid capacity bound and prove that it suffices for this specific test, not assume it.

## CP-10. Debt ledger for the selected estimate

The new real/adic causality bound, complete CRT frequency sieve, high-moment identity and cluster inverse quantify different costs. They do not settle the full tent. The normality proof still needs the actual selected unmodulated signed upper bound or a rigorously sufficient arithmetic estimate. A route modeled on Tao's shift-averaging is worth testing:
    fix the witness frequency h, use Cauchy–Schwarz and shifts by an even integer step in the clock (so MH-01 applies); localize to short lags with explicit boundary O(shift_span/B); retain the complete integer winding, real correction error and actual fresh-prime primary labels; seek a uniform bound on the *incomplete/localized* correlations in those true coordinates.
For clarity, the elementary finite consequence is: write f_n=e(h z_n), W=mean f_n, take H successive shifts by a>=1 with a(H-1)<=B. Put G_n=H^-1 sum_(i=0)^(H-1) f_(n+ai). By exact shift and endpoint cost |mean G-W|<=a(H-1)/B, so
    (|W|-a(H-1)/B)_+²
       <= 1/H+(2/H²) sum_(r=1)^(H-1)(H-r) Re mean_(n in I_B) e(h(z_(n+ar)-z_n))
                    +2a(H-1)/B.
The last error follows by reindexing each lag product with start ai; its absolute error <=2ai/B. All z's are the actual completed sequence, also defined outside the shell. Choosing a even supplies exact mixed even signatures for HG-05, or use shifted causal corrections with the paid CP-01 errors. For a growing a,H with aH=o(B), fixed h, H->infinity, failure of normality forces a positive density of strong correlations even in this restricted lag bank. Higher-order differencing is possible, but no claim that real equidistribution follows merely from high binary valuations. This calculation is a standard van der Corput reduction, not a new saving or an independent proof of #740's related lag amplification. The advantage is the ability to prescribe an even arithmetic clock and explicitly match it to the chosen correction. At fixed-width PS, the direct selected far sum still dominates the proof obligation; avoid proliferating equivalent gates.

The steelman is source-specific: exact causal precision, fresh arithmetic pivots and strong inverse coupling. The crucible is the complementary capacity and zero-frequency exception. The verdict is genuine partial arithmetic constraints and explicit transport barriers; the required localization/correlation estimate is UNVERIFIED. No R0, R1, normality or RH proof.

