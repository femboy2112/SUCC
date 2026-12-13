# PRINCIPIA CONVOLUTIONIS — Collatz signal unwrapping, matched-clock variance, and the ternary odometer

Author cues (Dec 11 conversation): recognize (B²-1)/3 as the inverse Collatz rail when B=2^n; remove the powers of 3 from the convolutional Collatz formula; observe the (x+1)/2 pure-signal unwrap; investigate the 3-adic minimal scrambling rail. Base Main XXVIII 129234acb83f00ba3f25647b67b89bcedcc143a2. Read-only predecessor [PARALLAXEOS #878 at e09fc2fb](https://github.com/femboy2112/SUCC/blob/e09fc2fb0ff8afeaa13107ba023ae895b5cbb733/research/2026-12-11/principia_parallaxeos/README.md), PX-02 matched clock state; [VINCULORUM #877](https://github.com/femboy2112/SUCC/pull/877) supplies the actual prime clock labels, not the Collatz parity of the real pi digit stream. Prior main results: [MACHINAE MC-01](../../2026-12-09/principia_machinae/COLLATZ_APERTURE.md), [CAVITATIS CB-01](../../2026-12-09/principia_cavitatis/COLLATZ.md), [DCP-01/03/05](../../2026-11-20/collatz_parity_dual_category/THEOREMS.md), [DRCS-03–07](../../2026-11-20/dual_radix_collatz_seam/THEOREMS.md), [local 2–3 transport](../../2026-11-18/two_three_causal_transport/COLLATZ_INTERFACE.md). In particular the hexadecimal inverse rail, parity conjugacy and non-Haar ternary reference were already present. This packet connects these to the newly derived observer covariance, formal convolution evaluation, and a precise periodic-word comparison. No academic priority claim; no source substitution.

Classical primary sources: Bernstein and Lagarias, The 3x+1 conjugacy map, Canadian Journal of Mathematics 48 (1996), 1154–1169, https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/3x-1-conjugacy-map/6975BB4A8C46CF6842217043AAF9EC13 ; Tao, Almost all orbits of the Collatz map attain almost bounded values, Forum Math. Pi 10 (2022), e12, https://doi.org/10.1017/fmp.2022.8 . Classical binary parity bijection and affine composition are inherited. Tao's selected almost-all result uses nontrivial ternary mixing estimates and is not universal termination.

## CN-01 — Typed signal and realization; literal unwrapping (PROVED LOCAL)

Use the shortened Collatz T(x)=(3^b x+b)/2, b=x mod2 in {0,1}. For chronological word w=b_0...b_(m-1), put s(w)=sum b and formal polynomial

    P_w(z)=sum_(j<m) b_j 2^j z^(sum_(l>j) b_l).
    Q(w)=P_w(1); c(w)=P_w(3).
    T^m(x)=(3^s x+c(w))/2^m   on the specified parity cylinder.

For word concatenation uv, P_uv(z)=z^s(v) P_u(z)+2^|u| P_v(z). First-bit removal gives P_w(z)=b_0 z^s(tail)+2 P_tail(z), hence Q(tail)=(Q(w)-b_0)/2. This is evaluation of the FORMAL polynomial, not a justified procedure to erase factors from an arbitrary bare integer expression. The original state term 3^s x is not part of this pure additive signal.

Use the centered oriented pure signal D(w)=2^m-1-2Q(w)=sum 2^j(1-2b_j). Then

    D(w)=2D(tail)+(1-2b_0).
    D(tail)=(D(w)+1)/2 for odd branch b_0=1;
    D(tail)=(D(w)-1)/2 for even branch b_0=0.

The sign convention is the negative of the prior centered clock coordinate and leaves variance unchanged. This proves the author's exact (D+1)/2 intuition for odd steps in this chart; a bit or equivalent orientation record is required. A bare centered odd integer alone at unspecified depth does not determine the whole chronology. The finite parity-word map is a permutation mod2^m (MC-01), and its infinite 2-adic extension conjugates T to the binary shift (classical Bernstein–Lagarias). No claim of a real-positive-integer conjugacy to an invariably terminating shift.

For an initial odd x=(2a+1)2^m-1 with a>=0, m>=1, all first m inputs to T are odd. Induction in x+1 gives T^k(x)=(2a+1)3^k2^(m-k)-1 for 0<=k<=m, and at k=m-1 the expression (4a+2)3^(m-1)-1 in the conversation. The final result k=m is even. This is a finite odd run, not the subsequent full orbit.

## CN-02 — Matched and imperfect clock pairs: a covariance conservation rail (PROVED LOCAL)

Take B=2^n consecutive matched clocks as in PX-02, with the normalized coherent sum over their matched prime basis labels, or any joint state of the two clocks with uniform marginal measurement distributions on B consecutive clocks. The covariance identities apply to the commuting self-adjoint decoded clock observables N_S,N_F:

    V_+=Var(N_S+N_F), V_-=Var(N_S-N_F).
    V_++V_-=2 Var(N_S)+2 Var(N_F)=(B²-1)/3.

No assumption of independence, pure state, or maximally entangled pair is needed for the last equality beyond uniform marginals. A matched pair has V_-=0 and V_+=(4^n-1)/3; a fully reflected pair reverses the allocation. Thus the total covariance in these fixed unnormalized sum/difference coordinates is preserved under arbitrary correlations that preserve the marginal laws. In particular for any such sequence of joint states indexed by n,

    V_total(n+1)=4 V_total(n)+1, V_total(0)=0.

This is not a time-evolution law for a fixed physical observer. Correlations transfer weight between common and differential directions, and the QGT for commuting phase generators on a pure joint state has covariance as its real part and zero Berry curvature. The variance trace in this convention is not a coordinate-free spacetime invariant.

On the exact matched code the finite Collatz parity permutation can be implemented as a basis relabeling on each clock register. Decoding into binary labels gives tensor products of n Bell pairs; D=sum 2^j sigma_j where sigma_j=1-2b_j and fair bits are independent under the uniform clock ensemble. Adding a new least-significant signed bit gives D_(n+1)=2D_n+sigma_new; Var D_(n+1)=4 Var D_n+1. More generally, for an independent new binary pair with uniform fair marginals and cross-correlation rho=E[sigma_S sigma_F] in [-1,1], the respective increment variances are (1+rho)/2 and (1-rho)/2, so V_±(n+1)=4 V_±(n)+(1±rho)/2. Without independence from the previous pair, cross terms must be retained; only the marginal-based total identity is unconditional.

For general B this is (B²-1)/3 and for B=16^n it is (256^n-1)/3, four applications of v->4v+1 per nibble. The actual old-prime bank clock representation is used only on the injective sufficiently large shells of PX-01. Relabeling the recovered CLOCK by Collatz parity is not Collatz iteration of BBP real phases, nor evidence of the pi normality gate.

## CN-03 — Three-way identity: variance, inverse rail, and trivial-cycle parity journal (PROVED LOCAL)

Let V_n=(4^n-1)/3. At n>=1, V_n is an odd positive integer, 3V_n+1=4^n, and the accelerated odd Collatz image is exactly 1. V_(n+1)=4V_n+1. For any positive odd y coprime to 3, its odd predecessors under the accelerated map are (2^k y-1)/3 with k>=1 chosen by 2^k y=1 mod3; allowed k form one parity class and increasing k by 2 is x->4x+1. A y divisible by 3 has no such predecessors. These are inverse-fiber descriptions, not general orbit bounds.

The literal parity journal of x=1 under T is w_n=(10)^n of length 2n. Consequently

    P_w(z)=sum_(j<n)4^j z^(n-1-j)=(4^n-z^n)/(4-z)
    P_w(1)=V_n,
    P_w(3)=4^n-3^n,
    P_w(4)=n4^(n-1)   (removable singularity for n>=1).

Thus the observer variance at binary aperture 2^n is exactly the integer that encodes n periods of the cycle parity journal (2n bits) and also an odd inverse image of the same cycle. Do not identify an aperture of n bits with a parity journal of n bits; the second moment doubles the radix exponent.

On this parity cylinder, T^(2n)(x)=1+(3/4)^n(x-1). More exactly by MC-01 the cylinder is x=1+4^n t, t integer, so T^(2n)(x)=1+3^n t. Positive input requires t>=0. The normalized additive offset is P_w(3)/4^n=1-(3/4)^n, tending to 1 both in R and Z_3, with exact ternary error valuation n. The finite inverse parity realization (zero tail) is -P_w(3)/3^n=1-(4/3)^n, tending to 1 in Z_2, but diverging in R and Q_3. This is an exact two-place contraction and a separate divergence, not one pointwise common limit. The real finite residual coefficient t is retained. An arbitrary long alternating parity word is possible for positive integers not yet on the trivial cycle (t>=1); modular closeness to 1 is not Archimedean closeness.

A sharp conditional capture criterion: if an actual positive trajectory has 2n consecutive bits (10)^n beginning at x and x<1+4^n, then x=1, by the cylinder. Equivalently if its terminal y<1+3^n, then y=1. A long alternating suffix alone does not meet the size premise. This is the missing simultaneous real/place bound for this special capture mechanism. It is not an assertion that all trajectories reach that word.

## CN-04 — Ternary minimal causal rail; Haar in clock time but not mixing (PROVED LOCAL)

The variance/journal sequence V_n in Z_3 is distinct from the normalized realized additive offset in CN-03. For m>n,

    V_m-V_n=4^n(4^(m-n)-1)/3.
    v_3(V_m-V_n)=v_3(m-n).

The second equality follows from LTE, v_3(4^h-1)=1+v_3(h) for integer h>0. For completeness, if 3∤h then (4^h-1)/3=sum_(j<h)4^j=h mod3 is a unit; raising 1+3^k u with u unit to power 3 increases the valuation of its difference from 1 exactly by 1, by the binomial expansion. This proves the stated LTE identity. The map f:n->V_n therefore induces a bijective isometry at every mod3^k and extends to an isometric homeomorphism Z_3->Z_3. It conjugates translation n->n+1 to A(v)=4v+1 by continuity. In particular A is a single cycle of length 3^k on each finite ternary quotient. It is minimal and uniquely ergodic, with invariant Haar probability: at each level any invariant probability is uniform by transitivity, and finite cylinders determine the measure. Thus every forward orbit is equidistributed for Haar; an incomplete final cycle has counting error at most 3^k/N in total variation for N uniform time samples. No stochastic sampling of Collatz seeds is used.

This is the precise positive realization of the proposed minimal causal rail. It is NOT mixing and has zero metric entropy (finite-cylinder partitions are permuted and generate; their joined entropy stays bounded under time evolution). For example the nonconstant character e(v/3) evolves by a fixed scalar e(1/3), so its autocorrelation never decays. The time code stays fully reconstructible at every finite ternary precision. Haar equidistribution of a deterministic odometer is not IID randomness or maximal dynamical entropy. In Z_2, V_n tends to -1/3, while in R it diverges; the accelerated Collatz seam at -1/3 is singular (DRCS-06). In the ternary place the actual realized additive offset instead converges to 1. These are different observers of the same finite journal. Neither alone implies universal positive integer Collatz convergence.

## CN-05 — General periodic signals and the exact obstruction (PROVED LOCAL)

For a nonempty chronological word w of length l with s ones, let a=2^l, g=3^s, q=P_w(1), c=P_w(3). For r repeated periods, concatenation yields

    Q(w^r)=q(a^r-1)/(a-1)
    P_(w^r)(3)=c(a^r-g^r)/(a-g).

a-g is nonzero since a>=2 is a power of 2 and g an odd power of 3 (possibly 1). The candidate periodic realization is x_*=c/(a-g). The infinite 2-adic parity conjugacy sends the repeated journal -q/(a-1) to x_* (finite inverse realizes -P_(w^r)(3)/g^r -> x_* in Z_2); equivalently the affine word fixed point is unique and the finite cylinder identity verifies its legal word. For the latter, x_* in Z_2 since a-g odd, and (a-g)x_*=c implies g x_*+c=0 mod a; the word's residue is the unique solution by MC-01. Then T^l(x_*)=x_*. It is a positive integer cycle exactly if x_* is a positive integer. This reformulates but does not settle the general cycle problem; c=0 gives zero and g>a gives a negative fixed point when c>0. The all-odd word gives -1; word 110 gives -5, a genuine negative cycle countercontrol. For s>0 the normalized additive offset equals x_*(1-(g/a)^r) and converges to x_* in Q_3 even if the real offset diverges (g>a). In R convergence requires g<a (or the zero-offset special case). Therefore ternary contraction itself cannot determine the sign or real integrality of a periodic realization. Nonperiodic divergent positive trajectories are a separate open obstruction.

## CN-06 — Random reference convolution is not the pure ternary odometer (PROVED LOCAL)

Reuse the declared fair parity reference of CB-01, not an assumption about a selected integer trajectory. R_m=P_w(3)/2^m, R_0=0. Appending a new independent fair b gives R'=(3^b R+b)/2, so E R_m=m/4, and E R_(m+1)^2=(5/4) E R_m²+(3/4) E R_m+1/8. Solving the scalar recurrence,

    E R_m²=(7/2)[(5/4)^m-1]-3m/4.
    Var R_m=(7/2)[(5/4)^m-1]-3m/4-m²/16.

These moments concern the realized affine offset rather than the signed binary variance. The iid random reference on R has negative typical log multiplier E log(3^b/2)=log3/2-log2<0, but mean multiplier exactly 1. Reversing independent bits in law, R_m has the distribution of the partial sum sum_(j=1..m) (b_j/2) prod_(i<j)(3^b_i/2), whose terms decay exponentially almost surely by the strong law. This couples its limiting distribution to a finite positive real random variable R. The same series converges almost surely in Z_3 since the valuation of the product counts preceding ones, tending to infinity. Both marginals satisfy the stationary distribution identity by independence of the first bit and the tail. The real limit has infinite mean: if finite, stationarity would give E R=E R+1/4. Finite-cutoff moments do not supply uniform real energy bounds. This is an ensemble example of typical contraction coexisting with unbounded expectation, not a proof about every integer.

At ternary resolution k the same-word coupling from CB-01 kills input memory after k odd branches, TV error bounded by Pr(Bin(m,1/2)<k). The stationary mod3 probabilities are exactly (0,1/3,2/3), NOT Haar. From zero the counts for 2^m words are p0=1, p1=(2^m-1)/3 if m even or (2^m-2)/3 if m odd, p2=2^m-p0-p1. This directly follows by the even branch exchanging 1 and 2 and the odd branch sending all states to 2. Do not confuse random reference convergence with the deterministic Haar odometer of CN-04, or with the periodic offset contraction of CN-03. The exact 3-adic mixing law and its BBP-clock conditional use are already established in CAVITATIS; no new priority claim.

## CN-07 — Research verdict, receipt, and next probes

CN-01/02/03 are scoped exact identities and observer covariance extensions. CN-04 is an elementary LTE/odometer theorem refining the previously known hexadecimal seam to the binary variance rail; CN-05 is classical affine periodic-word algebra in this signal chart; CN-06 is a declared reference moment result with inherited ternary coupling. The user's conjecture about a 3-adic minimal rail is supported in the exact odometer sense, but pure scrambling as mixing/maximal entropy is refuted by the character control. The literal Collatz signal is separate from that odometer. Any universal proof must constrain the actual selected positive-integer itinerary and real size; the formal signal, existence of all finite words, or uniform clock marginals cannot do so. Neither pi normality nor general Collatz is claimed.

Next probes: (1) compare selected orbit alternating-word captures against the exact size threshold x<1+4^n, with a t>=1 countercontrol; (2) separate moment bounds on the actual realization from uniform parity-word reference moments, paying real/2/3-adic pinning of the same orbit; (3) identify a genuine source-dependent link between BBP prime-bank phase marks and the parity convolution, rather than arbitrary clock relabeling. For SUCC information geometry, test partial matching/phase marks using the covariance partition V_++V_-=V_n and an independently noncommuting generator; no physical mass, hbar, gravity, or ER=EPR identification follows.

Focused exact standalone JS replay: node probe.js. Enumerate every seed residue at depths 0..12, exact polynomial evaluations at 0,1,3,4, affine composition and first-bit unwrap; variance rail and literal cycle to depth 128; every residue in ternary quotient through 3^8; all periodic words through length 7 and four repeat counts, integer periodic realizers including negative controls; matched/reflected/cyclic/shuffled uniform clock pairs through 2^10; random mod3 reference counts through depth 24. Raw receipt.json included. Two focused runs each returned 93618 exact passing assertions. No repository root suite, provenance verification, Lean or hosted CI verified, connector-only additive draft. No changes to main/core or prior packets; no manual CI dispatch.
