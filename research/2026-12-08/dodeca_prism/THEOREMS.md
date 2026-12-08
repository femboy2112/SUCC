# DODECA III — PRISM: embedded gauges, moving prime spectra and the selected information seam

Research-only, 2026-12-08. Exact parent DODECA II at 3779a4b3b29270e3311ff42b5e4bdc13b346fe0e (#760), Main XXVII ancestor a050f794e65363fd52d619068240e853390bd98a. Author's intuition: a tiny observer embedded in a vastly larger spectral carrier may read coherent local gauge intervals and seams rather than the global spectrum; real continuum gluing and finite/analytic arithmetic places are complementary readings. The optics analogy motivates scale separation, not literal photon physics. Keep actual original four-pole rational forcing and zero seed.

Read-only prior context: #659 (computational continuum and fractional-time lock), #725/#726 (solenoid and observation escape), #718 (mantissa/cofactor seam), #700 (selected prime-birth and complementary quotient), #759 (actual ternary observer, reflected Basel test and locked denominator twins), #758 (Bernoulli energy), DS-04/05 of parent. Classical solenoids, CRT, the prime number theorem in arithmetic progressions, Bourgain–Glibichuk–Konyagin (BGK), Erdős–Turán, finite entropy and Pinsker are inputs; no priority claim. The new result below is a selected, unaveraged moving-prime marginal theorem and a necessary information-rate debt for a persistent signed macrolag defect. No selected global cancellation, normality, R0/R1 or RH proof.

## PR-01. Finite clocks glued by real intervals (DISCLOSED / classical)

Let Zhat=lim_m Z/mZ over divisibility. The suspension
    Sigma=(Zhat × [0,1])/((a,1)~(a+1,0))
is canonically homeomorphic to lim_m R/mZ by (a,t)↦(a mod m+t mod m)_m. Each coordinate respects the seam and all divisibility maps. Conversely a compatible tuple has a common fractional coordinate t mod 1; choose t in [0,1) and subtract it to obtain compatible integer residues. The map is a continuous bijection from a compact space to a Hausdorff space. This is a concrete unit-interval gluing of finite arithmetic clocks, not a continuous path within Q_p (which is totally disconnected). The earlier #659/725 constructions must not be conflated with an arbitrary continuous interpolation of the BBP map.

For integers k and m>0 the character chi_(k/m)(a,t)=exp(2πi k(a_m+t)/m) is well defined. Within a continuous interval of length ell along the lifted real path its variation is at most 2π|k|ell/m. Along such a path the normalized average of chi_(1/m) over length ell has magnitude |sin(πell/m)/(πell/m)|, with the continuous value 1 at ell=0. If ell/m→0 it approaches 1, whereas at ell=m the average is exactly zero. Thus local apparent coherence and global cancellation are compatible; they require different observation horizons. The small-observer/coarse-projection analogy concerns this ratio, not physical light propagation. A local chart change is not intrinsic curvature. The locked discrete endpoints of #659 still refute inference from continuous phase attenuation to pi normality.

## PR-02. The arithmetic prism is an exact product of signed characters (DISCLOSED / classical)

For rational X, let its p-primary fractional coordinate u_p(X) be the unique element of Q/Z of p-power order such that X−u_p(X) has a p-integral representative. If X=A/Q in lowest terms and p^e||Q, then u_p(X)=[A*(Q/p^e)^(-1)]_(p^e)/p^e. If p does not divide Q, u_p=0. CRT gives X=Σ_p u_p(X) mod1 (finite sum). For e(t)=exp(2πit),
    e(hX)=prod_p e(h u_p(X)), h∈Z.
No average over prime characters occurs. There is an exact integer seam in reconstructing a real lift: X−Σ_p u_p(X) is an integer for the chosen representatives, not a missing arbitrary phase.

This is the prism rather than an incoherent spectral intensity sum. At finite resolution q, if x={u+c}, the half-open cell indices U=floor(q{u}), C=floor(q{c}), G=floor(qx) obey
    G=(U+C+κ) mod q, κ∈{0,1}.
The one-bit carry κ is the finite-cell seam, not a claim of physical energy or a proof of independence. The omitted cofactor c is a genuine circle coordinate, not a stochastic replacement for the selected numerator.

## PR-03. A selected moving prime sweeps its real circle (DISCLOSED, using BGK and PNT-AP)

Keep r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2), U_0=0, U_n=16U_(n−1)+r(n). For integer B→∞ let L=floor(sqrt(B)) and fixed s∈{3,4}; use all lags h=sd, 1<=d<L. Split [B,2B) into the integer intervals J1=[B,floor(3B/2)) and J2=[floor(3B/2),2B). Select a single prime p=p_(B,J)≡1 mod8 for each interval, in (7B,15B/2) and (9B,11B) respectively, with t=ord_p(16)>B^(1/3). The choice can be the least qualifying prime; it need not average over the primes. Such primes exist for every sufficiently large integer B: the product of 16^k−1 for k<=B^(1/3) has log O(B^(2/3)), so only O(B^(2/3)/log B) primes of size comparable to B can have order <=B^(1/3). The fixed-progression prime number theorem supplies Θ(B/log B) candidates in each interval. In particular t>=p^(1/4) eventually. This is an existence theorem, not an efficient primality/order algorithm claim.

For every n∈J and h<=4sqrt(B), p>4(n+h), and p has already appeared at b_p=(p+7)/8<=n. The only active address divisible by p through clock n+h is p itself in lane 1; its weight is 4. Thus for the actual rational chronological gap D_(n,h)=U_(n+h)−U_n,
    u_(p,n,h)=u_p(D_(n,h))
      =[4(16^h−1)16^(n−b_p)]_p/p,
    c_(p,n,h)={D_(n,h)−u_(p,n,h)}.
This equality is exact in Q/Z and the complementary rational has denominator coprime to p. It uses the original numerator, not a Galois-conjugated or random local character.

**Uniform incomplete local character estimate.** Use the BGK theorem: for any fixed gamma>0 there exist nu>0 and C such that every multiplicative subgroup H⊂F_p^× with |H|>=p^gamma satisfies |Σ_(x∈H)e(Ax/p)|<=C |H|p^(−nu) uniformly in A∉pZ. Take gamma=1/4. Reference: Bourgain, Glibichuk and Konyagin (2006), J. London Math. Soc. 73, 380–398, DOI https://doi.org/10.1112/S0024610706022721; explicit statement in Emmanuel Kowalski, Exponential sums over small subgroups, revisited, Theorem 1.1, https://people.math.ethz.ch/~kowalski/small-subgroups.pdf.

For z_n=e(A16^n/p), A∉pZ, write K=floor(p^(1/8))<t. For any interval I of length <=C_0 p, replacing Σ_I z_n by Σ_I K^(-1)Σ_(j=0)^(K-1)z_(n+j) costs O(K) in endpoints. The mean square of the latter local averages over the full period t is <=1/K+C p^(−nu): expand the square; the diagonal is 1/K and each off-diagonal uses BGK with A(16^i−16^j) nonzero modulo p. Nonnegativity extends the sum of these squares on I to at most (|I|/t+1) full periods. Cauchy–Schwarz gives
    |Σ_I z_n| <= O(K)+sqrt(|I|(|I|+t)(1/K+C p^(−nu)))
              <= C' p^(1−delta)
for delta=min(1/16,nu/2)>0. Constants independent of A and I within the indicated length. This bound covers incomplete intervals rather than silently assuming whole periods.

Apply it to A=k*4*(16^h−1)*16^(−b_p) mod p. For every k not divisible by p and every nonexceptional h (t not dividing h), the actual selected local character has the above bound on every subinterval of J. For t|h the coordinate is zero. With weights
    w_d=2(L−d)/(L(L−1)), Σ_d w_d=1,
the mass of exceptional d in each block is <=2 gcd(s,t)/t<=2s/t. Thus under the true empirical law sampling n uniformly in [B,2B) and d with w_d, the selected primary coordinate u_(p,n,sd) tends weakly to Haar. No character averaging, numerator randomization or independence assumption was used. One may use both signs of (u,c) with equal weights without changing this conclusion or the Bernoulli reading.

More quantitatively, by the classical Erdős–Turán interval discrepancy bound using frequencies 1..floor(B^(1/2)), the u-marginal interval discrepancy is O(B^(−delta)log B+B^(−1/3)+B^(−1/2)). Hence its q-cell histogram approaches uniform in total variation for q<=B^(delta/2). The asymptotic constant/exponent comes from the imported BGK theorem, not a measured fit. This is a source-specific marginal theorem only. It does not give the real gap character of u+c.

## PR-04. A gauge-chart transport inequality (DISCLOSED; selected chart estimate OPEN)

For a nonexceptional block/lag as above and k not divisible by p, write v_n=e(k c_(p,n,h)). By summation by parts and PR-03,
    | |J|^(-1)Σ_(n∈J) e(kD_(n,h)) |
       <= min(1,C B^(−delta)(1+Σ_(n,n+1∈J)|v_(n+1)−v_n|)).
More generally if the cofactor character can be approximated by a piecewise constant complex unit-modulus gauge on K_J contiguous subintervals of J, with mean absolute error eta_J, then
    | |J|^(-1)Σ e(kD_(n,h)) | <= C K_J B^(−delta)+eta_J.
Use the exact same partial-sum estimate separately on each chart. No uniform bound on K_J or eta_J for the authentic cofactor is proved here. The prism intuition only becomes a signed cancellation theorem if this or another bound on complementary gauge coupling is paid. A fixed spectral cutoff H in b(x)=Σ_(k>=1)cos(2πkx)/(π²k²) leaves an unconditional tail <=1/(π²H). Averaging the displayed bounds with the actual w_d and the block proportions would suffice for DS-05 if weighted chart errors and K_J B^(−delta) tend to zero for every fixed k. Bad lags cost O(B^(-1/3)). This condition is sufficient, not necessary; the true cofactor may itself oscillate rapidly even if pi is normal.

## PR-05. Positive information-rate debt for a surviving selected macrolag defect (DISCLOSED conditional theorem)

Define rho_B as the exact weighted empirical joint law of (u_(p,n,h),c_(p,n,h)) on T² with the choices above, n uniform and d weighted by w_d. Let nu_B be the law of u+c mod1. These are selected gap observations, not abstract ensemble averages over alternative numerators. All subsequential limits rho are invariant under T_16×T_16, and their u marginal is Haar. Proof of invariance: inside each block for fixed h, u_(n+1)=16u_n mod1, and
    D_(n+1,h)=16D_(n,h)+r(n+h+1)−r(n+1).
The original positive Laplace kernel bounds |r(n+h+1)−r(n+1)|<=240h/(8n+1)^3=O(B^(-5/2)) in this regime. Therefore the same recurrence with this vanishing correction holds for c. For a Lipschitz test on T², the average shift discrepancy is bounded by O(B^(-5/2)) plus O(1/B) from block endpoints, uniformly in h; sum with w_d and then use density of Lipschitz functions in continuous tests. PR-03 supplies the Haar marginal. The sum law nu of every limit is consequently T_16-invariant too.

Let C_B be the Bernoulli energy of the genuine raw phase shell as in DS-05 / #758, C_B=||B^(-1)Σ Phi(U_n)||² with ||Phi||²=1/6 and <Phi(x),Phi(y)>=b(x−y). For clarity the relevant Hilbert argument can be repeated without tail amplification: A_B is the average squared norm of length-L stride-s windows beginning in the shell. The difference between the shell mean and the mean of the window means is O(sL/B) in Hilbert norm by endpoint replacement. Jensen gives sqrt(C_B)<=O(sL/B)+sqrt(A_B). Expansion of A_B and shifting each starting shell by si give
    A_B=1/(6L)+(L−1)/L ∫ b(x)d nu_B(x)+O(sL/B),
because b is bounded and the diagonal contributes 1/(6L). All errors vanish for L=floor(sqrt B). The true raw and completed BBP shell energies differ by O(B^(-2)); by the Weyl criterion and the equivalence of all doubling-shell and prefix equidistribution, base-16 nonnormality implies C_B>=epsilon>0 along a subsequence. Compactness allows a subsubsequence with rho_B→rho. The preceding inequality forces
    ∫ b(x)d nu(x)>=epsilon.
In particular nu is non-Haar. The result applies for either stride s=3 or s=4 with any admissible choices of the two moving primes. One does not first choose a favorable frequency or average away the selected numerator.

**Information seam.** For q=16^k, let U_k,C_k,G_k be the half-open cell indices of u,c,u+c under rho. Because U_k is uniform, H(U_k)=k log16. All logs in this section are natural. The finite carry identity in PR-02 implies
    I(U_k;C_k) >= H(U_k)−H(G_k)−log2
                = k log16−H(G_k)−log2.
Indeed S=(U_k+C_k) mod q has H(S|C_k)=H(U_k|C_k), while H(S)<=H(G_k)+log2. No independence between u and c assumed. Also H(C_k)>=H(U_k)−H(G_k)−log2, by reconstructing U_k from C_k,G_k and the carry. The cofactor must retain at least this much information even when its own marginal is not Haar.

Since nu is T_16-invariant, its digit process is stationary under the half-open convention, including points on cell boundaries. For any block length m, entropy subadditivity yields H(G_k)<=floor(k/m) H(G_m)+(k mod m)log16. If ∫b dnu>=epsilon, choose q0=16^m with 2/q0<=epsilon/2. Approximate b by its values at cell left endpoints, error <=1/q0; the uniform discrete average is 1/(6q0²). Thus the difference of b's discrete expectations under nu and uniform is at least epsilon−2/q0>=epsilon/2. Since the range of b has width 1/4, TV of their cell laws is >=2epsilon. Pinsker with natural logs gives
    m log16−H(G_m)=D_KL(G_m||uniform)>=8epsilon².
Therefore the exact necessary asymptotic information debt is
    liminf_(k→∞) I(U_k;C_k)/k >= 8epsilon²/m >0.
Equivalently, every surviving selected nonnormality defect forces a positive rate of cross-gauge information in at least one limiting joint law; the rate is measured in nats per hex digit of observation resolution, not physical time. No probabilistic statement about pi's digit generator is assumed; randomness here means sampling the selected finite shell. Changing the origins of equal-arc cell partitions changes each entropy by at most log2 per coordinate (each cell overlaps at most two cells in a shifted partition), hence I by at most 4log2. The rate is stable under these chart changes. For convergence from finite empirical laws to a limit with atoms on grid boundaries, use shifted partitions avoiding the countably many atom boundaries and the same O(1) entropy comparison; do not claim raw histogram continuity at an atom.

**Sufficient next gate.** If every joint weak limit for one of s=3,4 has sublinear I(U_k;C_k)=o(k), then pi is normal in base 16. A sufficient, stronger finite-shell criterion is
    limsup_(k→∞) limsup_(B→∞) I_(rho_B)(U_k;C_k)/k=0.
The order of limits is part of the theorem. To prove it, take the nonnormal weak limit above; at fixed k choose shifted partitions whose boundaries have rho-marginal measure zero, pass their histograms to the limit, then compare standard partitions in each law at O(1) entropy cost. The lower rate contradicts the stated bound. This is not a necessary condition for normality: a diagonal u=c with u Haar has sum 2u Haar but I(U_k;C_k)=k log16. It is a more concrete necessary cost of persistent nonnormality, not a proof of a source-specific upper bound. In a perfectly locked comparison with sum zero, the lower rate is the maximal log16. The relation cannot be inferred from separate Haar marginals, even at growing precision.

## PR-06. Hostile controls, claim ledger and next theorem

- A local character may be almost constant over a tiny continuous observation window even though its full conductor cycle cancels (PR-01); a locked sampled endpoint from #659 blocks continuum smoothing shortcuts.
- The synthetic pair c=−u has uniform u and c in the ideal Haar limit but sum identically zero. At the pair level one can even preserve the rational p-primary coordinate with a p-integral cofactor: for u=a/p choose c=−floor(2^K u)/2^K, denominator prime to odd p. Then 0<=u+c<2^(−K). This is an artificial cofactor, not an authentic chronological recurrence. It shows that p-integrality alone cannot rule out compensation.
- #759 provides stronger chronological denominator-matched locked source mutants, and same-forcing changed seeds supply independent scope controls; neither is the authentic zero-seed rational history. Do not treat the irrational locked seed as a rational p-primary register.
- Local BGK cancellation has not been shown to persist after multiplication by the actual cofactor phase. The target is now explicit: bound selected cross-gauge information or selected phase coupling on the genuine shell at arbitrary fixed resolution, then pay the cofinal refinement limit. Candidate tools include conditional mutual information across multiple moving prime ports, chronological chart compression, and comparing the full cofactor to its high/low mantissa seam from #718. A joint local law with uniform marginal is insufficient; every new test must preserve the distinguished numerator and calibrate artificial compensation and locked source mutants. A new proof must upper-bound the rate or directly the signed Bernoulli statistic. None of the current observations does so.

| Item | Status |
|---|---|
| Unit-interval gluing / exact primary character product / finite carry | DISCLOSED (classical, explicit scope) |
| Moving-prime marginal cancellation on actual source gaps | DISCLOSED conditional on established BGK/PNT-AP theorems |
| Invariance of every limiting joint gap law | DISCLOSED |
| Nonnormality implies a positive cross-gauge information rate | DISCLOSED conditional reduction, not a proof of nonnormality |
| Upper bound on the actual complementary coupling | OPEN |
| Base-16 pi normality, TARGET PS, R0/R1, RH | OPEN |

Validation: native Python Fraction/integer replay (prism_check.py), three finite shells B=257,509,1021, s=3 and 4, q=64; 90,348 exact selected primary reconstructions and 90,348 exact cell-carry identities. The script also computes finite weighted marginal TV exactly as numerator/denominator and reports plug-in Shannon information in floating point (diagnostic, not rigorous entropy enclosure). The synthetic locked histogram uses c=−u and is not p-integral in general; separately the p-integral approximation counterexample above has a paper proof. Shell sizes were chosen for focused checks, not independent holdout/blind validation. No full root/provenance/Lean/hosted CI suite or independent referee. One additive commit to the existing draft with [skip ci] to avoid unnecessarily restarting the long push/PR checks; no workflow changes. Exact-head CI required before integration. The local probe and receipt Git blob hashes are 86016aab6855daf1a75326f6f46b5aebed980b36 and 2fab28543478478ee6837bc4faac620611fd64b3.
