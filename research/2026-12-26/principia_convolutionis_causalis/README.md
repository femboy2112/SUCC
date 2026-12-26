# PRINCIPIA CONVOLUTIONIS CAUSALIS
## Native Collatz carry convolution, twisted Leibniz sewing, computational Gamma and the Talisman descent margin

Research-only additive continuation of ORIGAMATIS ARITHMETICI (#1093, exact parent d77140867124215020bc0b893c7ba89464b6d976). Read-only GC #1057, DGm #1058, RT #1051, TL #821 (SOURCE_BLOBS). All words are positive-integer valuation words in the fully accelerated odd map T(x)=(3x+1)/2^a, a=v_2(3x+1), on positive odd integers; the empty word is allowed unless expressly excluded. The algebra also extends to rational/adelic affine arrows, which need not be legal Collatz itineraries there. No physical claim, selected independence, normality, or universal termination.

**Steelman / hole contract.** Carry is the chronological convolution itself. The twisted product rule should explain what happens to integer fibers, and a common-history Gamma treatment should respect chronological composition. The Talisman should report the resulting signed descent margin without losing winding, including the actual BBP source rather than a replacement forcing. Target a well-founded smaller representative; do not substitute average descent for selected descent. Pass: exact identities under independent constructions, all marks preserved, and an explicit integer sufficient descent condition. Fail: dropping a carry/endpoint, multiplying independent temporal averages, or substituting a finite modulus for order. Unknown: uniform eventual positive margin on the selected integer orbit.

## CCa-01. The carry is a faithful convolution and a twisted Leibniz derivative [PROVED LOCAL]

For w=(a_1,...,a_n) let A_j=sum_(i<=j)a_i, P_j=2^A_j, C_0=0, C_(j+1)=3 C_j+P_j. Direct iteration of 2^a x'=3x+1 yields

    F_w(x)=(3^n x+C_w)/2^A_n,
    C_w=sum_(j=0)^(n-1) 3^(n-1-j) P_j = (G*P)_(n-1), G_j=3^j.

In formal generating series, C(z)=z P(z)/(1-3z) (C_0=0). For concatenation uv (first u, then v), write sigma(w)=3^|w|, tau(w)=2^A_w. They are characters of the free word monoid; splitting the sum gives

    C_uv=C_u sigma(v)+tau(u) C_v,
    M_w=[[sigma(w),C_w],[0,tau(w)]], M_uv=M_v M_u.

The upper right entry of M_a is 1 for each letter. In the word algebra extended linearly, C is the unique (tau,sigma)-derivation with C(a)=1, C(1)=0: define on a product by the displayed twisted Leibniz formula; iterating gives the sum, associative since sigma,tau are multiplicative. This is a bimodule-valued derivation, not the real derivative of the scalar function F_w. The usual Leibniz rule arises when the two module actions are the ordinary common multiplication. The matrix acts on projective lift [x:1], so the left-right convention matters.

Lossless: C_w=3^(n-1)+2^a_1 C_tail for n>=2 with C_tail odd. Thus a_1=v_2(C_w-3^(n-1)); peel, repeat; for n=1 C=1 and a_n=A_n-sum of preceding exponents. Empty identity (0,0,0) is unique. Mark (n,A,C) is a faithful word encoding, not just a moment: n and A are recoverable from the two diagonal entries. Without A the last letter is lost; without n decoding is not asserted. The word mark does NOT recover the seed without the lattice coordinate below.

The actual source is x=2^A_n x_n/3^n-C_n/3^n. Along a positive odd itinerary the terminal term tends to zero in Z_2, since A_n>=n and x_n odd. Hence x=-sum_(j>=0)2^A_j/3^(j+1) in Z_2. Any infinite positive-valuation word defines such an odd 2-adic integer; positivity/integrality in R is NOT automatic. In the other orientation x_n mod3^n is C_n/2^A_n=sum 3^(n-1-j)/2^(A_n-A_j) mod3^n. Longer backwards suffixes refine a 3-adic terminal chart; a forward moving terminal need not converge. Both orientations have explicit finite endpoint terms; no deletion of a real boundary.

## CCa-02. The product rule sews integer lattices, not seed multiplication [PROVED LOCAL]

OA-06 gives the exact odd-source class

    x_u=(2^A_u-C_u)3^(-|u|) mod2^(A_u+1).

Take the least positive odd representative x_u and y_u=F_u(x_u). All positive legal pairs are

    (x,y)=(x_u+2^(A_u+1)k, y_u+2*3^|u| k), k>=0.

For v define x_v similarly. The join at y requires

    3^|u| k=(x_v-y_u)/2 mod2^A_v.

Since 3 is a unit mod2^A_v, this has one class k_0. Take 0<=k_0<2^A_v; all complete uv sources are x_u+2^(A_u+1)k_0+2^(A_u+A_v+1)t, t>=0; endpoints translate by 2*3^(|u|+|v|)t. This parameterizes the fiber product of the two exact positive integer graphs; congruence implies actual intermediate equality with a translated representative of the v graph, since y>0. Empty word is the identity. Pair of arbitrary independent seed choices is usually NOT composable. The forward graph encodes identity, composition, positivity, and full carry, with no source re-sampling.

Example u=(1,1), v=(2): u:7+8k ->17+18k; v:1+8j ->1+6j. Match at 17+18k iff k=0 mod4, then uv:7+32t ->13+54t. For t=0 the second word's representative is translated from 1 to17. 7→11→17→13 and C_uv=3*5+4*1=19. The correlation is a binary/ternary lattice fiber product, not multiplication of 7 and 1.

At fixed n,A, exchanging adjacent letters a,b changes only the intermediate prefix P_j. If a is at index j (1-based), C_(...a,b...)-C_(...b,a...)=3^(n-1-j) 2^A_(j-1)(2^a-2^b), for 1<=j<n. In particular the difference is signed; swapping alters the legal source cylinder too, so this is not a rearrangement of an actual orbit at fixed x.

## CCa-03. Native reciprocal computational Gamma on the entire carry [PROVED LOCAL]

GC-01's finite operator T_s(b,R)=(I-bR)^(-s)=sum (s)_j b^j R^j/j! is exact for nilpotent shifts R. Here the Collatz recurrence selects b=3, q=1/3, NOT GC's BBP b=16. No claim of equality between carriers. For X=(C_0,...,C_n) take R_- past shift zero at first entry, R_+ future shift zero at last. Its actual anchored inputs are

    F_-=(0,P_0,...,P_(n-1)),
    F_+=(-P_0/3,...,-P_(n-1)/3,C_n).
    X=T_1(3,R_-)F_-=T_1(1/3,R_+)F_+.

The backwards formula C_j=(C_(j+1)-P_j)/3 fixes the sign; resetting terminal C_n by delta changes every reconstructed C_j by delta/3^(n-j). Either transform has inverse order -s; T_s T_t=T_(s+t) by finite polynomial binomial identity. Reversal with diagonal weights 3^(-2j) conjugates the two operators as in GC-01, not the two authentic input histories. The unnormalized past kernel is not a real probability kernel (3^j grows); it contracts at the 3-adic place, not at 2. The real normalized future age law for q=1/3 is GC-02's k_s^q(j)=(1-q)^s(s)_j q^j/j!, with the usual Gamma-subordination integral for contractions. It is an auxiliary age kernel on marked history, not a probability law on chosen Collatz orbits. A finite truncated law must renormalize or retain its missing tail; fractional shape on a finite nilpotent module has exact rational coefficients for rational s. Source lifts/endpoint/valuation journal not discarded.

## CCa-04. Common-history Gamma has an exact positive independent-cut defect [PROVED LOCAL]

Fix a nonempty actual word w. On cuts j=0,...,n set

    S_j=3^(n-j), U_j=C_prefix(j), P_j=2^A_j, V_j=C_suffix(j).
    S_j U_j+P_j V_j=C_w  (every cut, CCa-01).

Choose ANY probability weights p_j on these cuts, e.g. the GC-02 kernel conditioned on age<=n with q=1/16 (native BBP age clock), q=1/3 (Collatz reverse carry), or q=1/2 (binary cylinder law below). Conditioning separately at each n is NOT asserted a semigroup; untruncated kernel has that property. Common-history average (same j in both factors, GC-04) gives C_w exactly. Independently applying the same average to each factor gives E[S]E[U]+E[P]E[V]. Its excess over actual C_w is

    Delta = sum_(i<j) p_i p_j [
      (S_i-S_j)(U_j-U_i)+(P_j-P_i)(V_i-V_j)].

Proof: expand covariance using independent pair indices; S decreases, U increases (positive recurrence), P increases, V decreases (C_(a tail)=3^(L-1)+2^a C_tail>C_tail). Hence Delta>=0, strictly positive when two distinct cuts have positive mass. This is an exact signed defect, not a probabilistic model of a trajectory. On an endpoint-only law with p_0=p_n=1/2, excess is C_w(3^n+2^A-2)/4. For all Gamma shapes s>0 and q in (0,1), conditioned cut law on any nonempty word has strict excess. This is a native example of DGm-01's polarized difference, with the monotone split guaranteeing a sign; unlike DGm's actual BBP complex residual, neither phase nor general source is asserted positive. The shared-age diagonal is rigid; smoothing alone cannot reduce C_w. Independently averaged carry would bias the descent margin downward. Preserve the entire cut journal (the average by itself is not invertible).

## CCa-05. A genuinely source-selected Talisman affine pullback [PROVED LOCAL]

Use TL-01/02's full compact additive solenoid S=(R x Zhat)/Delta Z, with iota(r)=[r,(r at 2,0 at odds)] for r in Z_(2). Multiplication by any integer k>0 is an automorphism. Thus iota extends uniquely additively to rational x by iota(x)=2^(-b)iota(2^b x) with 2^b x in Z_(2). This extension is injective; for x in Q equality after multiplying by 2^b reduces to TL-02. Exact TL port p_d([r,z])=(r-[z]_d)/d mod1, chi_h for h=a/d; evaluate by CRT for odd-denominator lift, or divide h by 2^b and multiply x by 2^b for other rationals.

Define on the whole solenoid the prescribed affine arrow

    L_w(X)=sigma(w) tau(w)^(-1) X+tau(w)^(-1)iota(C_w).
    chi_h(L_w X)=chi_(h sigma/tau)(X) chi_(h/tau)(iota(C_w)).

Adjoint character evaluation is the TL-05 pullback generalized from integer multipliers by unique divisibility. L_uv=L_v L_u, and L_w iota(x)=iota(F_w(x)); legal trajectories are a specifically marked subdomain of rational source. For cut j, phase contributions from the two halves after pullback are h*3^(n-j)*C_prefix/2^A and h*C_suffix/2^A_suffix in the iota character, not separately chosen phases. Their product is the same total character for every cut. Thus common-age Gamma cut averaging is exactly phase-preserving, including the signed carry; it cannot break this coherent sector.

Use actual Talisman source R_0=0, R_j=16R_(j-1)+g_j with the four signed lanes g_j=15(4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2)), D_N=lcm den(g_j), K_N=16^N D_N as in TL-01. These are not arbitrary chosen values and the probe independently compares g_j with 15*observational_succ.duck_bbp.forcing(j). Evaluate L_w on the actual iota(R_N) by the displayed law, retaining R_N, all lanes, all denominator marks and the independently witnessed Collatz word/seed. This is a prescribed action of the Collatz word on the authentic source as a probe; we do NOT claim that BBP's chronological map equals Collatz or that nature provides synchronization of their selected clocks. No causal assertion from matching compatible character responses.

For a target conductor d with h=1/d, the needed pullback denominator divides d*2^A; if cofinal K_M includes that divisor the native address is available. The prime birth ladder supplies cofinality, not a rate of selected descent. Torus-only phase loses unwrapped integer C (all integers vanish at d=1), while odd-cofinal ports separate integer carries. The complete binary aperture for unknown general solenoid states still requires TL-05's repair; no claim of odd-port full faithfulness.

## CCa-06. Exact signed descent margin and extremal envelope [PROVED LOCAL]

Fix a positive odd seed x. Its exact margin after w is

    D_w(x)=(2^A-3^n)x-C_w=2^A(x-x_n).
    D_(w,a)=3D_w+2^A[(2^a-3)x-1].
    D_w=sum_(j=0)^(n-1)3^(n-1-j)2^A_j[(2^a_(j+1)-3)x-1].

So selected descent iff D_w>0. Individual valuation-one forcing is -(x+1); at a>=2 it is positive for x>1. This is the native signed Green convolution, with the seed x fixed in every force. It is not monotone in chronological n (negative force remains). The exact condition is A>n log_2 3 AND x>C_w/(2^A-3^n). The slope-only claim at arbitrary finite words is REFUTED: seed165, word (4,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3) ends at167 and 2^A>3^17. (It already descended earlier, so this does NOT refute first coefficient-crossing conjectures.) For any strict slope-crossing word, all members of its legal source progression above the threshold descend. It suffices to test the least member >1 to certify the entire progression for this word.

Sharp envelopes at fixed length n>=1 and total A>=n:

    C_min=3^n-2^n,
    C_max=3^(n-1)+2^(A-n+1)(3^(n-1)-2^(n-1)).

Proof: each intermediate A_j>=j, <=A-(n-j); j=0 fixed. Allocate all A-n excess to last, respectively first, achieving all prefix bounds simultaneously. These estimates are over words, not independently adjustable exponents of a fixed seed. If (2^A-3^n)x>C_max descent is forced for every legal word with those marks; if <=C_min descent at that endpoint is impossible. The interval between is the actual signed chronological debt.

**Quantized first-crossing lamp.** Actual x and x_n are odd, so D_w/2^(A+1) is an integer. For a strict coefficient crossing word let d=2^A-3^n>0, x_0 the least legal source above 1, and t>=0. The normalized margins form the exact arithmetic progression

    D_w(x_0+2^(A+1)t)/2^(A+1)=D_w(x_0)/2^(A+1)+d*t.

The non-descending member count (including equality) is exactly max(0,1+floor(-D_w(x_0)/(2^(A+1)d))). This reduces any proposed wordwise certification to the minimal representative and an integer threshold, not a numerical slope. A certificate can even use an upper envelope U>=C_w: if U<d*x+2^(A+1), strict growth is impossible, by margin quantization; if in addition d does not divide C_w, equality is impossible, so descent follows. A modular witness of d not dividing C_w may be supplied by a prime-power divisor of d, via CCa-08's odd ports. At the first coefficient crossing r_j=2^A_j/3^j<=1 for j<n, so C_w/3^n=(1/3)sum_(j<n) r_j<=n/3; take U=min(C_max,n*3^(n-1)). The remaining possible zero margin is precisely a legal finite return; integrality of C_w/d alone is only a necessary test for such a return.

First strict coefficient crossing is a useful sufficient candidate but equality with real first descent is not inferred. Relevant classical context: J. C. Lagarias, The 3x+1 Problem and Its Generalizations, Amer. Math. Monthly 92 (1985), 3–23, section 2.3 (Terras/Garner coefficient stopping time conjecture for the half-accelerated convention). Our count is odd-to-odd, not the same step count. Source: https://web.williams.edu/Mathematics/sjmiller/public_html/355Sp24/addcomments/Lagarias_3x%2B1AndItsGeneralizations.pdf . No novelty claim for classical stopping-time density or affine word identities.

## CCa-07. Exact binary Gamma shape law, density escape and selected obstruction [PROVED LOCAL]

On Haar probability over odd Z_2, the word cylinder modulo2^(A+1) has mass 2^-A. Therefore finite valuations have product law (geometric on positive a, P(a)=2^-a), and total excess A_n-n has exact GC-02 Gamma shape n at q=1/2:

    P(A_n=A)=binom(A-1,n-1) 2^-A.
    E[t^A_n]=(t/(2-t))^n, 0<=t<2.

This law is also natural density over positive odd seeds by finite cylinder counting and controlling the countable tail with finite valuation truncations. Conditional on a fixed legal prefix and any compatible extra odd-modulus reports on the source, the future finite valuation words retain the same cylinder mass 2^-A_v by the lattice gluing CRT. Finite odd precision does not select a future valuation word. If exact real x is retained that x of course determines every later valuation. The q=1/2 ensemble count, q=1/3 reverse carry age, and q=1/16 BBP age are DISTINCT clocks. Warning: E[2^A_n] diverges under the ensemble for n>=1 and E[C_n] diverges for n>=2 (contains 2^a_1 with positive multiplier). A probability-normalized log/exponent law does not justify averaging the raw real carry.

If x>=3 survives n steps without strict descent, x_j>=x for j<=n. Multiplying actual ratios,

    2^A_n / 3^n = (x/x_n) product_(j<n)(1+1/(3x_j))
                <=(1+1/(3x))^n,
    2^A_n <=(3+1/x)^n <=(10/3)^n < 2^(7n/4).

Thus no descent in n steps implies a LOW Gamma total, a necessary not sufficient condition. Under Haar/natural density the event A_n<=7n/4 is bounded by Chernoff at t=6/7:

    P(A_n<=7n/4) <= (t^(1-7/4)/(2-t))^n
                   = (823543/884736)^(n/4).

Proof: on this event t^A_n>=t^(7n/4), then apply the generating function. Hence upper natural density of seeds with no strict descent tends exponentially to zero, an elementary density-one finite-stopping conclusion (not density-one proof of reaching 1). The exact aperture is stronger than treating all paths as independent draws once a seed is fixed. Adversary: for every n, x=2^(n+1)-1 has n consecutive valuation-one steps, x_j+1=(3/2)^j(x+1); no descent through that window. Prefix plus finite odd reports can be held fixed while arbitrary longer words are admitted by gluing. There is no fixed uniform time-to-descent bound. Almost-sure/finite-density bounds do not certify the selected positive integer exceptional set is empty.

## CCa-08. Talisman signed aperture and adaptive prime admission [PROVED LOCAL]

Report actual integer margin D=D_w(x) against an authentic row R_N using the paired same-source character:

    chi_(1/m)(iota(R_N+D))/chi_(1/m)(iota(R_N))
      = exp(2 pi i D/m),  m odd.

Here iota of any integer has zero odd profinite components, so TL-02 port at odd m has exactly D/m mod1. Both source phases, harmonics, full chronological words and unwrapped lifts retained. The difference is an intentional signed diagnostic, NOT an added forcing or a competing authentic BBP trajectory. The full prime powers in D_N support CRT recovery of D mod D_N. If a justified magnitude budget |D|<=H is known, D_N>2H suffices for exact signed decoding; sharp as a worst-case bound for odd moduli (if m<=2H, choose opposite signs with difference m, e.g. -floor(m/2), ceil(m/2) for m>=3; m=1 use +/-1). Degenerate H=0 is trivial, no sign ambiguity. Use H=abs((2^A-3^n)x)+C_max for example, or a proven sharper budget. All prime powers can be admitted as needed until the product exceeds 2H, using the actual source ladder cofinality TL-01, not guessed independent registers; no prime birth speed implying Collatz escape. The residue data recover a margin already determined by the word and seed; computing it via these ports is an exact report, not independent evidence of arithmetic descent. Finite phase/Gamma data alone cannot supply the real sign outside an authenticated budget.

## Verdict and next lamp

SURVIVES: faithful convolution and twisted Leibniz composition, integer graph sewing, reciprocal Gamma endpoints, positive independent-cut defect, actual-source Talisman affine transport, exact signed margin and sharp carry extrema, native binary Gamma aperture and signed prime admission. PRODUCTIVE FAILURE: average relaxation and finite prime reports do not imply descent; the diagonal is precisely preserved. To prove Collatz via this approach one must prove for every selected x>1 some n with D_n(x)>0, or a well-founded ancestor fold giving a smaller seed with a common terminal. The next nontrivial probe is a carry-adjusted first coefficient crossing, including higher exit a>=3 and OA-03 fold equivalences. Need to exploit correlations of selected residue trajectory with signed prefix forcing, not assume Haar for a fixed integer. The finite probes retain a falsifier of slope-only descent and positive/negative/mutation controls.
