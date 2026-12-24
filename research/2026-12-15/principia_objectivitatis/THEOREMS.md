# Objective arithmetic heat: proofs, controls and the selected-frame gate

## OB-01 — reciprocal heat ledger [PROVED LOCAL; criterion, decay OPEN]

Let b=16, e(t)=exp(2 pi i t), T(x)=bx mod 1 on the circle and R the equal-weight inverse-branch lift R mu = b^-1 sum_{a=0}^{b-1} (s_a)_*mu, s_a(y)=(y+a)/b for y in [0,1). The full marked two-sided history is NOT obtained by applying this reference lift to the actual selected history. The completed carrier of NU-01 is Q/Z with profinite Fourier dual; the circle readout below is a different declared observable, not an identification of their measures.

For a finite signed measure eta put ||eta||_-1^2=sum_{h !=0}|hat eta(h)|^2/(4 pi^2 h^2), using hat eta(h)=int e(hx)d eta(x). On zero-mass real measures this is a norm. For a probability mu write E(mu)=||mu-Haar||_-1^2. This normalization is one half the repo's J in TD-04. Absolute convergence follows from bounded total variation. The Fourier action of R is zero at b-nondivisible h, and hat mu(h/b) at h divisible by b. Hence E(R mu)=b^-2 E(mu), and RT_* preserves exactly the b-divisible modes of mu. For D=mu-RT_*mu,

    E(mu) = ||D||_-1^2 + b^-2 E(T_*mu).

This is orthogonality in the Green completion, not a physical energy balance. It also follows from the exact pair kernel B_2({x-y})/2 with B_2(t)=t^2-t+1/6. More generally for k>=1,

    E(mu) = sum_{j=0}^{k-1} b^(-2j) ||T_*^j mu - R T_*^(j+1) mu||_-1^2
            + b^(-2k) E(T_*^k mu).

Each summand is the next primitive band (v_b here means largest integer j with b^j|h, not a prime valuation). E(mu)<=1/12, so the tail is bounded by b^(-2k)/12. This identity is the recursive Chebyshev-shaped accounting: T_b(cos theta)=cos(b theta); both sine and cosine are necessary to retain phase. It is closely related to GA-14/15 and the proof spine's primitive frequency projection; no priority claim.

For the completed literal orbit x_n={b^n pi/16}, let mu_B=B^-1 sum_{n=B}^{2B-1}delta_{x_n}. T_*mu_B-mu_B=(delta_{x_2B}-delta_{x_B})/B. Its Green norm is <=2/(sqrt(12) B); hence |E(T_*mu_B)-E(mu_B)|<=1/(3B), by polarization and both norms <=1/sqrt(12). Therefore

    (1-b^-2) E(mu_B) = ||mu_B-RT_*mu_B||_-1^2 + O(B^-1).

For the raw rational orbit U_0=0, U_n=b U_(n-1)+r(n), r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), the proof spine gives |U_n+T_n-b^n pi/16|=0, 0<T_n<(8n+1)^-2. B_2({t})/2 is globally 1/2-Lipschitz in circular distance. Thus raw and completed E differ by at most (8B+1)^-2. The same holds for the primitive difference with a constant depending on b. By Weyl, vanishing E on every large integer shell is equivalent to base-16 normality. The implication to prefixes follows by successive integer halves as in the proof spine. Accordingly vanishing D is equivalent too. No such vanishing is proved.

For any invariant probability mu, D=0 iff the conditional predecessor law given y=T x is uniform: RT_*mu is precisely the measure with uniform conditional branch. For finite digit cylinders of the future, the entropy deficit log b-H(A|V) equals the expected KL divergence of the actual predecessor digit conditional distribution from uniform. Entropy uses nats; maximum is log 16 (4 bits). At infinite future depth this is interpreted via conditional expectation. In a stationary symbolic shift the conditional entropy H(A_0|A_1,A_2,...) equals the entropy rate by the chain rule and stationarity. Thus a uniform conditional branch law implies the uniform Bernoulli stationary law. This is not a claim that entropy conditioned on the full *finite clock index* is positive; the latter may be zero. The equal-branch lift is a reference operation, not the actual chronological inverse of a selected deterministic history.

Crucible: a periodic orbit and the same-forcing locked seed satisfy all geometry identities; they fail the branch balance. Next lamp: bound selected D by a source-specific estimate, not by repeated applications of R to a different measure.

## OB-02 — actual arithmetic character field [PROVED LOCAL, using UK-1 bank]

For B large take I=[B,2B) intersect integers and P_B={p prime:4B<p<=8B-7, p=1 mod 4, ord_p(b)^3>=p}. UK-1 gives A_p(n)=[4 b^(n-1)]_p/p as the genuine p-primary component of U_n for n in I. Its prime count is (2+o(1))B/log B by the fixed-progression PNT and the elementary small-order exclusion: all primes of order <=(8B)^(1/3) divide the product of b^j-1 over those j, whose log is O(B^(2/3)); in this bank log p is comparable to log B. Consequently log M=(2+o(1))B for M=prod_{p in P_B}p.

Write U_n=C_n+sum_p A_p(n) mod 1. On K_B=prod_p Z/pZ with uniform Haar define F_h(k)=B^-1 sum_{n in I}e(h C_n+h sum_p k_p A_p(n)). The actual zero-seeded selected observer is k=(1,...,1). The ensemble varies *characters reading the same retained records*, not independent actual arithmetic histories or necessarily lawful BBP formula changes. For fixed nonzero h and large B no p divides 4h.

For distinct n,l, if every A_p(n)=A_p(l), then every p divides b^|n-l|-1. More quantitatively, a nondistinguishing p has order d dividing |n-l| with d>=(4B)^(1/3), and p=1 mod d. At most O(B^(2/3)) candidates per d, giving O(B^(2/3) tau(|n-l|))=B^(2/3+o(1)), uniformly in the lag. The elementary divisor bound tau(m)=m^o(1) suffices. This is o(|P_B|). Thus the clock addresses are distinct and almost every rail distinguishes each pair, uniformly.

Character orthogonality now gives E_K |F_h|^2=1/B exactly for all sufficiently large B, with arbitrary complement C_n. Same conclusion with any subset of free rails that still distinguishes each pair, and other coordinates fixed arbitrarily. A coherent preparation Xi=B^-1/2 sum_n e(h C_n)|n>|a_n> with a_n the tensor of genuine residues has reduced clock I/B and entropy log B on its B-dimensional support. This is a constructed mathematical state, not an inference that the physical vacuum produces it. The exact all-rail cancellation seed in OB-05 has a constant bank on this shell and hence a pure reduced clock state. The dyadic control below instead retains the full entropy log B while locking the real readout.

## OB-03 — higher-moment objective heat bound [PROVED LOCAL]

This is the new concentration instrument. It uses log M, not just the number of rails. Let J be any consecutive interval of L<=B clocks within I. Use a unit-modulus coefficient c_n (any fixed complement or fixed pinned character coordinates). For any free prime subset with product M' satisfying log M'>=(log(b)/2+delta) B for a fixed delta>0, define

    F(t)=L^-1 sum_{n in J} c_n e(4h b^(n-1)t/M'),    t uniform mod M'.

CRT identifies the uniform free coordinates with t/M'=sum k_p/p mod1; the multiplicative coefficient 4h is a unit for fixed h at large B. The full bank meets this hypothesis since log(b)/2=log 4<2. Fixed pinned rail phases can be absorbed into c_n. All constants below apply for large B and L comparable to B (the formula itself holds for any nonempty L<=B).

For every integer 1<=k<=B, put d=max(1,ceil(log_b(k+1))). Split J into two consecutive halves, then split each half by residue modulo d. There are at most 2d nonempty groups G, each containing L_G positions in a progression of stride d and diameter <=ceil(B/2)-1. For a single group, after removing the common exponent (a unit modulo M'), expand the 2k-th moment of its unnormalized sum. Orthogonality selects precisely tuples with

    sum_{i=1}^k b^(n_i-min G) = sum_{i=1}^k b^(m_i-min G) (mod M').

Both nonnegative integers are at most k b^(ceil(B/2)-1)<M' for all sufficiently large B, uniformly k<=B. Therefore equality is ordinary integer equality. Each exponent is a multiple of d, and b^d>k prevents carries. Uniqueness of base-b^d digits forces equality of the two multisets. The surviving coefficient products equal 1 since the same c_n occur on both sides. For each ordered k-tuple there are at most k! reorderings, giving the exact upper bound k! L_G^k. At k=2 the numerator is exactly 2 L_G^2-L_G. No independence of the physical clock or of the selected complement is assumed.

Minkowski in L^{2k}, followed by Cauchy across groups, proves

    E |F|^(2k) <= k! (2d/L)^k.

For any fixed 0<epsilon<=1, choose D_B=max(1,ceil(log_b(B+1))), k=floor(epsilon^2 L/(8 D_B)). For large L comparable to B this satisfies 1<=k<=B and d<=D_B. Markov and k!<=k^k yield

    Pr(|F|>=epsilon) <= (2 D_B k/(L epsilon^2))^k
                        <= 4^-k
                        <= exp(-c_b epsilon^2 L/log B)

for sufficiently large B depending on epsilon, delta. In particular large objective responses have stretched-in-B exponential rarity, stronger than the second-moment bound. This is a lacunary moment calculation on an exact finite arithmetic character field, not a BBP selected-orbit estimate. The constant c_b can be reduced to absorb rounding; no unverified asymptotic for the genuine selected sum is used.

Why this is not a proof of normality: the selected character is a point of mass 1/M=exp(-(2+o(1))B), much smaller than this exceptional-set bound. And the theorem is uniform over arbitrary complements, including those engineered to cancel the canonical phase. Even a concentration result with much better rate must address this point or the source-specific regularity that rules it out. Merely adding more observer coordinates cannot generate selected randomness.

Next test: exploit the actual recurrence to constrain the Fourier restriction at k=1 vector, perhaps through a source-sensitive comparison operator with a quantitative evaluation bound. A full support reference prior, equidistribution of a random character, or positivity of the carrier metric does not pay this debt.

## OB-04 — R1 heat readout [PROVED LOCAL criterion and ensemble bound; selected OPEN]

Define Y_n=(U_(n+2)-U_n)/b for n in J=[B,2B-3] intersect integers, L=B-2. Omitting two endpoints keeps both inputs in the UK-1 bank. For p in P_B the p-primary character of Y_n is

    (b^2-1) b^-1 A_p(n) (mod 1),

where b^-1 is the inverse modulo p, NOT ordinary real division of a fractional representative. For sufficiently large B the multiplier is nonzero modulo p. This follows from the two authentic residues and the rational p-primary projection, since p does not divide b. Thus OB-03 applies unchanged to the return field at h=1,2, with 4h replaced by 4h(b^2-1) and exponent n-2. The p-primary decomposition includes all other denominator lanes in the complement; no new forcing law is claimed.

Here is a concrete signed readout with the right orientation. Put f(y)=(cos^2(2 pi y)-cos(2 pi y))/2. For y in the middle half [1/4,3/4], f is between 0 and 1; elsewhere f<=0. Therefore for ANY empirical return law,

    middle-half fraction >= 1/4 - (1/2) Re W_Y(1) + (1/4) Re W_Y(2).

In particular, if both harmonic magnitudes <=1/8 then the fraction is >=5/32. By OB-03 and a union bound, the objective character ensemble has fraction >=5/32 except on a set of measure <=2 exp(-c B/log B) for some c>0. This is a lower bound on a coarse observable, not just a nonnegative energy.

For the selected point it suffices to prove on all sufficiently large integer shells the weaker signed estimate

    2 Re W_Y(1) - Re W_Y(2) <= 1 - eta

for any constant eta>0. Then the middle-half fraction is at least eta/4 on J, and deletion of two endpoints costs O(1/B). By the inherited NIBBLE/PROOF_SPINE middle-half criterion this gives R1 and R0. It is not asserted that this sufficient signed estimate is strictly weaker than R1 itself. It *is* weaker than demanding all fixed harmonics vanish: e.g. a periodic return law uniform on {1/3,2/3} satisfies it but is non-Haar. A theorem that proves only this selected inequality would already be a meaningful lower rung. The estimate remains OPEN for literal BBP.

The probe independently extracts the p-primary return phases and counts middle-half events at B=32,64,128,256,512 using exact rational comparisons. These are finite observations, not a density theorem.

## OB-05 — same-forcing, same-prime-rail, almost perfectly coherent control [PROVED LOCAL]

This is the crucial crucible. The exact finite terminal lock s=-b^-N U_N, N=2B-1, yields U_n(s)=U_n+b^n s=-sum_{j=n+1}^N b^(n-j) r(j), with absolute value <=(8B+1)^-2 on I by the positive tail bound. Its bank components vanish by homogeneous transport of the UK-1 residues. That distinction alone is too weak.

Instead set J=N+L0, L0>=1 and s_d=b^-J floor(b^J s). For each n in I,

    |U_n(s_d)-U_n(s)| <= b^(n-J) <= b^-L0,
    ||U_n(s_d)||_circle <= (8B+1)^-2+b^-L0.

For *every odd prime* p, the difference b^n s_d has denominator a power of 2, hence its p-primary component is zero. In particular the exact UK-1 rails, their pair orthogonality, entire clock/prime entanglement entropy, and all OB-03 moments remain present. Yet the selected sum satisfies |W_h(s_d)-1| <= 2 pi |h|[(8B+1)^-2+b^-L0]. Choose L0 growing with B to make the response approach 1. This is the same forcing and the same odd-prime field; only the dyadic origin is altered. It is a shell-dependent control, not a fixed dyadic seed producing a globally nonnormal orbit. Any fixed dyadic seed is eventually an integer shift, so its normality verdict equals that of the genuine seed. The infinite real lock -pi/16 is a separate nonnormal control.

For Y_n on the interior J, the raw return of the exact lock has magnitude at most 2(8B+1)^-2/b, and the dyadic approximation contributes at most 2 b^-L0/b. For large B and fixed L0>=1 all returns lie outside the middle half. Thus the same-prime control falsifies even the R1 inference from objective entropy and recursion alone. The particular exact probes use L0=4.

GA-24, HB-06 and TD-07 already give related wrong-origin obstructions; the novelty claimed here is only the combination of explicit dyadic rail invariance with the higher-moment field and R1 signed witness. No claim of first discovery of wrong-origin locks.

## OB-06 — proposed objective CUCC restriction principle [OPEN]

Define the candidate complete arithmetic presentation as a tuple of the NU-01 nested groups and marked chronological injections, the full lawful observation family of UC-01, actual zero-origin boundary, and the signed prime/real/winding interfaces. The Gamma preparation and divisor-incidence geometry of AC-01/02 supply a compatible reference, not the uniform chronological law. AC-08 proves phase blindness of its stiffness; the Gamma history filter has a severe late-clock cost. Uniform clock sampling here is independently declared and explicitly normalized. The negative-zeta tower is a response kernel on the circle: for epsilon>0, R_epsilon=epsilon(epsilon^2+P^2)^-1 on nonconstant modes, P=-i d/dx. Its trace is 1/2 coth(epsilon/2)-1/epsilon, and for |epsilon|<2pi equals -sum_{j>=1}zeta(1-2j)epsilon^(2j-1)/(2j-1)!. It supplies a positive spectral ruler, not a seed law. Positive mode weights imply its selected-state energy vanishes iff fixed harmonics vanish. No identification with the profinite field without a typed intertwiner.

The immediate theorem target is OB-04's signed restriction for the literal zero-seeded complement. A longer route is a selected evaluation estimate |F_h(1)| <= a_B ||F_h||_{2k}+e_B with a_B sqrt(k d/B)->0, e_B->0, for a suitable k(B) and each fixed h. The coefficient must be independently bounded by the actual source law and must fail on OB-05. Simply setting a_B to the measured ratio is circular. More generally seek a transported branch imbalance operator with a coercivity estimate controlling the primitive energy by a source-derived nonnegative quantity known to vanish. Every such proposed bound must separate the source from fixed-seed and shell-adaptive controls without assuming equidistribution, invoking an artificial random origin, or declaring the equal-weight reference lift actual dynamics.

A useful restricted test of a candidate source lemma: freeze the authentic prime bank; substitute (i) dyadic wrong origin; (ii) arbitrary complement compensation on a grid coprime to M; (iii) same forcing real lock; (iv) normal and periodic synthetic controls. Require exact zero-seed authentication separately from the quantitative inequality; no implication from source uniqueness alone. Next examine the joint binary origin and odd-prime complement constraint as an arithmetic restriction problem, starting with two harmonics rather than the full normality target. Both the zero seed and literal four-pole injections are load-bearing. The selected-frame claim remains unpaid.
