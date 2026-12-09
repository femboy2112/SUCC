# REPARATIONIS I — prime-only holes, recovery, and authenticated source mutation

Research-only child of #774 at b6227d682bdbd454057a9c9c057495c6aa151228. Inherit #773 SELECTOR S1/S4, #767 TC-01/02, #768 CV-01/03, #774 DA, and #763 OP-05–08. Do not confuse deletion of prime addresses with deletion of multiples or with the older rough-integer sieve CS-01. The author proposes a localized prime-slit event retaining all composite vertices and the multiplication laws, followed by a history-dependent succession of observation plates. All dynamics below are declared mathematical maps, not physical quantum mechanisms.

## RP-01. Prime-only masks and multiplicative coherence

On l2(N_positive), let P=sum_(p prime)|p><p| and Q=I-P. For multiplication isometry V_m|n>=|mn>, m>=2,
    P V_m = |m><1| if m is prime, and 0 otherwise.
In particular V_m P takes the deleted vertices to retained composite vertices. The exact Pythagorean removed squared norm is ||P f||^2. The state Qf need not be normalized; retain its mass and sign. This operation is not the Euler deletion of every number divisible by a specified prime.

For s>1/2 fix the normalized coherent reference f_s(n)=n^(-s)/sqrt(zeta(2s)). It satisfies V_p^* f_s=p^(-s) f_s for every prime. A state satisfying these relations is uniquely determined by its value at 1 by factorization. In this declared coherence class, the missing prime coordinate can also be read from ANY composite descendant: f(p)=m^s f(mp), m>=2. For an arbitrary damaged field the descendant answers may disagree; that disagreement is a discriminating residual, not permission to assume a recovery.

A specific relaxation realizing the user's hypothesis is
    D_p=V_p^*-p^(-s) I,
    H=sum_p w_p D_p^* D_p,
where w_p>0 and sum w_p<infinity. The bounded positive operator H has kernel exactly span(f_s). The spectral theorem gives strong limit exp(-tH) -> |f_s><f_s| as t->infinity. For the actual prime-cut reference Qf_s the limit is (1-||P f_s||^2) f_s, a nonzero multiple; normalization restores f_s. This is dissipative relaxation, not unitary dynamics, not conservation of the observer's norm, and not forced by arithmetic alone. There is no uniform positive spectral gap for H: use the factorization into independent prime-exponent Hilbert factors; a unit vector orthogonal to the local geometric vector at p and coherent at all other factors has Rayleigh quotient at most w_p(1+p^(-s))^2 ->0 as p->infinity.

The corresponding exact discrete repair uses the commuting orthogonal projections E_p onto ker D_p. Every integer is uniquely n=m prod_(p in F) p^k, with m coprime to F. For finite F, E_F=prod E_p keeps the geometric reference in the observed prime factors and leaves the remaining core m. Let x_F=prod_(p in F)(1-p^(-2s)); reference exponent probabilities are independent geometric variables, by the convergent Euler product. On Qf_s, E_F yields f_s(n) times the multiplier
    1-x_F sum_(p in F) p^(-2s), if m=1;
    1-x_F, if m is a prime outside F;
    1, if m is composite.
Proof: E_F is conditional averaging of the slit indicator in the exponent coordinates with those geometric probabilities. The first line removes exactly the one-prime vectors inside F, the second removes the single vector m, and the third removes none. When F exhausts the primes, the probability that the unresolved core is not 1 is at most sum_(p notin F)p^(-2s)->0. Thus E_F Qf_s -> (1-||P f_s||^2) f_s, also by decreasing orthogonal projections. This is a true recursive repair, but its reference coherence is an explicit hypothesis.

At s=1 and F={2,3}, x_F=2/3. The three multipliers are 41/54, 1/3, 1, respectively. In the 2-by-3 exponent factor, conditional on core 1, removing only |2> and |3> has retained probability 41/54. The local exponent categories 0,1,>=2 have probabilities (3/4,3/16,1/16) and (8/9,8/81,1/81). The cut mask on their product is
    [[1,0,1],[0,1,1],[1,1,1]].
The square-root probability ket restricted to the mask, normalized, has reduced purity 18815/20172 and determinant 3/137842, so rank three; before the cut the ket is a product. Grouping tail exponents is exact here because their geometric vectors factor. The prime-only cut introduces genuine nonseparable amplitude structure on the declared exponent factor; two-prime repair does not remove the rest of the arithmetic defect.

## RP-02. One-step repair for the actual radix Green field

Use the SIGNED spatial harmonic Hilbert space of VF-01, psi_h=hat(sigma)(h)/(sqrt(2) pi |h|), h nonzero. A_b=b V_b^* transports the signed Green amplitude under x->b x mod1, b=16. Define Q by deleting ONLY harmonics whose absolute values are prime. Because every b h is composite,
    A_b Q = A_b.
For every invariant statistical amplitude A_b psi=psi this gives A_b Q psi=psi EXACTLY. No prime eigenrelation from RP-01 is assumed. A_b is not an isometric time evolution; the factor b is the Green transport normalization. The post-cut amplitude need not be a probability-law amplitude.

For an arbitrary coordinate slit set S, let Q_S keep its complement. Then A_b^r Q_S=A_b^r iff S is disjoint from b^r(Z\\{0}); necessity follows by evaluating a missing basis ket. For any sequence of coordinate slits take their union S. If S removes all 1<=Omega(|h|)<=k (Omega counts prime factors with multiplicity), r=floor(k/4)+1 suffices because Omega(16^r |h|)>=4r. More generally choose r from the authenticated mask. Writing e=(A_b-I)psi,
    ||A_b^r Q_S psi-psi|| <= ((b^r-1)/(b-1)) ||e||,
    ||psi|| <= b^r ||Q_S psi|| + ((b^r-1)/(b-1)) ||e||.       (RP-RETURN)
This telescopes A_b^r-I and uses ||A_b||=b. The source shell of R_n=15U_n has ||e||=O(B^-1): the completed orbit changes its empirical law by just two endpoints and the raw angular tail is O(B^-2), whose Green norm cost is O(B^-1). Thus a fixed prime-only spatial cut leaves an equivalent selected normality gate, and growing adaptive masks are valid with paid return depth r, requiring b^r=o(B) and b^r||Q_S psi_B||->0. For fixed r no new selected bound is asserted. For a locked comparison the unscaled retained energy can vanish under the variant that removes all harmonics with 0<=Omega(|h|)<=k, including h=+/-1, as k->infinity: only a high-frequency tail remains, while the repaired field is nonzero. The mask retaining h=+/-1 does not have this particular vanishing property. A cut is not a proof of cancellation just because the remaining observed norm is small.

## RP-03. Prime-address cuts on the literal four-lane forcing

This is a third, different instrument, on lane ADDRESSES rather than harmonic labels or clock digits. Let g(n)=15[4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)], R_0=0, R_n=bR_(n-1)+g(n). Remove from g only the terms whose individual denominator address is an ordinary prime, retaining all composite addresses (and address 1). Call their signed sum g_P(n), the cut recurrence R^c_n=b R^c_(n-1)+g(n)-g_P(n), R^c_0=0, and deficit Delta_n=R_n-R^c_n. The removed prime pulses are exactly the odd active lanes 1,5 mod8, hence only primes p=1 mod4. No 2 or 3 prime-address pulse is present. The coefficient at 5 has its p-denominator canceled by the factor 15. All p>5, p=1 mod4, enter exactly once at n_p=(p+7)/8 or (p+3)/8; their deficit charges satisfy
    p Delta_N = 60 b^(N-1) mod p.
This follows directly from the lane coefficient and Euler folding #773 S1; other prime pulses are p-integral. In particular den Delta_N is exactly the product of those p>5 with n_p<=N. The fixed-modulus prime number theorem gives log den Delta_N=(4+o(1))N.

The surviving composite pulses have a separate exact asymptotic:
    log den R_N=(6+o(1))N, inherited;
    log den R^c_N=(3+o(1))N;
    log gcd(den R^c_N,den Delta_N)=(1+o(1))N.              (RP-CONDUCTOR)
Proof of the two new assertions. Fix eps>0 and consider p>eps N. Eventually p^2>8N, so only exponent one occurs, and active addresses kp<=8N have multipliers k bounded by 8/eps. Use #773 S1/S4 folded pulse weights at k0=1,4,5,6 for p=1 mod4: (60,-15/2,-3,-5/2); for p=3 mod4 at k0=2,3,4,7: (-30,-10,-15/2,15/14). At k=k0+8r multiply the displayed weight by k0/(k b^r); this is the actual source congruence obtained by Euler's criterion. In the first class omit k=1. The first surviving weight at k=4 is -15/2. Total positive later weight is bounded by sum_(r>=1)60/(8r+1)16^-r<=4/9, so every nonempty chronological surviving prefix has strictly negative rational folded sum. In the second class retain every pulse; the first weight is -30 and total positive weight <=(15/14)/(1-1/16)=8/7. Again no nonempty prefix sum is zero. At fixed eps only finitely many rational sums occur, so eventually no such nonzero sum vanishes mod p. The first possible surviving addresses are 4p and 2p, respectively. Thus among p>eps N the cut denominator contains precisely the primes p=1 mod4 up to 2N+O(1), and p=3 mod4 up to 4N+O(1), with exact endpoint determined by the lane. Their logarithmic masses are N+2N+O(eps N)+o(N) by fixed-modulus PNT. Primes below eps N cost O(eps N)+o(N) by PNT and higher powers through 8N cost O(sqrt(N)log N). Send N->infinity first then eps->0. The overlap with the explicit deficit product consists of the first class up to 2N in this same range. This proves the stated limits. In particular the intervention removes half the leading log conductor of the source state, while its composite couplings still encode extensive information. The cut seed is zero but the forcing is CHANGED; none of these denominator identities bounds its real phase or the original selected cancellation.

## RP-04. Binary suffix slits versus ternary conductor collapse

Use the authentic TC-01 complement word w^(3), t=1,...,B, theta_t={w^(3)/16^t}, digits d_t at coefficient 16^(t-1); theta_t=(d_t+theta_(t-1))/16, theta_0=0. This is a reverse digit clock; its physical chronological indexing is N-t. Removing only the digit amplitudes at a set S of indices (replace d_t by zero, retaining all other digits) gives exact unwrapped difference
    delta_t=sum_(j<=t,j in S) d_j 16^(-(t-j+1)).
Therefore sum_t delta_t<=|S|, and the signed selected chirp pairing changes by at most 2 pi |h| |S|/B for fixed h. The same upper bound holds for replacing digits by any values in [0,15] on S, by absolute values. Any adaptive succession of zeroing cuts can be paid by the cardinality of the union; more general edits use the set of positions changed in the final word. In particular prime-position cuts cost O_h(1/log B) by PNT. These are edits of the complement, NOT deletion of prime divisors and NOT the address intervention RP-03. They are a controlled probe of the selected pairing, not a proof that the resulting digit tape is noise.

The actual complementary lag obeys
    theta_(t+d)-theta_t=(1-16^d)theta_(t+d) mod1.
Since 1-16^d is odd, the reduced binary denominator of the right side is identical to that of theta_(t+d) (and at frequency h multiply by h with its fixed binary valuation). In contrast the ternary chirp lag has conductor 3^max(0,e-v_3(h)-1-v_3(d)) by DA-02. For every genuine odd-primary phase with conductor Q_p the lag conductor is Q_p/gcd(Q_p,h(1-16^d)), because its charge is a unit. Thus the product of the reduced nonternary odd conductors is exactly (q/3^e)/gcd(q/3^e,h(1-16^d)), for q=den R_N. This proves why simply copying the ternary collapse argument does not settle the full complement: the binary suffix retains its denominator under the lag, and the other odd periods require their own arithmetic factors. The next attack is to exploit the actual coupled digits and prime residues in that remaining signed phase, not assume uniformity from its denominator.

Sources: #773 SELECTOR and CRUCIBLE, #774 DA, #765 VF, #764 CS-01, #763 OP-07, all frozen source inherited. Classical input for RP-CONDUCTOR and prime density is the fixed-modulus PNT already used in SE-01/S1; all finite identities above have explicit derivations. The observed probe is finite. No physical quantum measurement, normality or RH proof.
