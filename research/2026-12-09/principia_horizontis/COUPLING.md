# HO-08–12. Grouped winding vertex, growing-resolution primary aperture, and the birth-free inverse obstruction

This is the direct normality offensive. Parent #780 CA-01–04 (fdc7f652c4d60dbba12591d37e44595e3620fa6d), #778 RV-04–06 (5f02a4eb69fbef51e788fdaea178c21b1dc80593), #779 CJ-01 and #781 TA-04/05 are read-only donors; #758/759 information and #776 entropy controls are prior context. Preserve the literal four signed lanes, zero seed, chronological shell and exact terminal numerator. No upper estimate on the full selected signed complement is obtained here. This packet pays a growing-resolution *primary digit* law and proves a concrete necessary condition on the hidden coupling if normality fails.

## HO-08. Two-factor CRT vertex: uniform O(1/B) terminal transport

Fix N=2B+1, R_N=a/q reduced odd denominator, b=16, S=b^B. Let Q be ANY unitary divisor of q (product of complete extracted prime powers), E=q/Q. Define
    c=[a E^-1]_Q, u=[a Q^-1]_E, z=(a-c E-u Q)/q in Z.
The modulus-one case uses residue zero. Thus R_N=z+c/Q+u/E exactly, with both fractions in [0,1). The retained actual binary register is v=[a q^-1]_S. Define the grouped complementary word
    w=[v-u E^-1]_S=[z+c Q^-1]_S.
Grouping is deliberate: the entire omitted primary bank is represented by its single exact fractional CRT charge u/E. Its integer lift is already accounted for in z. It is not substitution of a random omitted charge, and z depends on ALL actual primary information and the original winding.

On t=1,...,B put
    P(t)=[c b^-t]_Q/Q,
    F(t)=[w]_(b^t)/b^t,
    Z(t)={P(t)+F(t)}.
The reciprocal inverse identity (Q^-1 mod d)/d+(d^-1 mod Q)/Q=1/(Qd) mod 1 (d=b^t) proves EXACTLY
    Z(t)={(z+c/Q)/b^t},
    R_N/b^t = Z(t)+(u/E)/b^t mod 1.                    (HO-VERTEX)
P(t) is the sum mod one of the actual extracted primary phases. Every one of P,F,Z obeys b X(t)=X(t-1) mod1; extend this relation to t<=0 by forward radix iterates. The completed 15-times orbit at n=N-t has phase (R_N+15T_N)/b^t. Thus the error in its character from Z(t) has total mean O_h(1/B), uniformly in Q, by the geometric sum of b^-t. This is a sharper grouped variant of MP-01's per-prime no-floor O(log B/B) transport. No sum of individual integer lifts has been dropped. The direct Fourier pairing is mean e(hP)e(hF). Normality of the completed 15-times orbit is equivalent to base-16 pi normality by the inherited invariant-law argument.

At digit depth L, M=b^L, write A_L=floor(M P), F_L=floor(M F), Z_L=floor(M Z). Then EXACTLY
    Z_L=(A_L+F_L+C_L) mod M, C_L=floor({MP}+{MF}) in {0,1}.
For t>=L, Z_L=[floor(z/b^(t-L))]_M (the small c/Q cannot carry across the integer grid). Thus the observable block of the grouped completed proxy is literally the actual integer winding z; its relation to the two local phase readouts has one carry bit at this depth. No claim of a discontinuous digit comparison to pi without boundary payment; use the continuous Weyl transport above.

## HO-09. Uniform large harmonics on a growing actual primary bank

Include both genuine 3 and 5 deepest ports in Q; write Q_p=p^a_p. Inherit Q3,Q5=Theta(B), p-power source denominator <=C0 B. For 1<=|h|<=B^(1-delta), fixed 0<delta<1, let q_p=Q_p/gcd(Q_p,h). At every positive gap d<B, their lag-reduced conductors q_(p,d)=p^max(0,log_p q_p-1-v_p(d)) satisfy
    q3,d q5,d >= Q3 Q5/(15 |h| d) >= c B^delta.
Indeed gcd(Q3,h)gcd(Q5,h) divides |h| and 3^v3(d)5^v5(d) divides d. Thus a driver in {3,5} always retains depth >= c' B^(delta/2), uniformly in ALL these harmonics and lags. In particular for the two-port bank at least one lag port is nonconstant for large B. RV-05's completion/differencing lemma and same-label pair expansion imply the improvement of CJ-01:
    ||Pi_J e(hP)||_2^2 <= 2J/B + O(B^-1/6 log B), 1<=|h|<=B^(1-delta).       (HO-TWO)
Here Pi_J is conditional expectation under uniform sampling of t on its original B-clock interval, given t mod J. Constant independent of h in the stated range (onset may depend on delta). J<=B/2; otherwise use trivial 1. The larger range replaces sqrt B in CJ-01, without claiming a better two-port exponent.

For a growing bank with m>=2 ports, m<=kappa log_2(log B), kappa<1 fixed, max p<=(log B)^A for fixed A, use CA-02's protected-driver schedule with the smaller shift count H=floor(B^(delta/(8m))). For clarity: choose the lag driver p0 above, D0=lcm(ord_p(b): active nuisance ports), stride
    L0=D0 prod_(p!=p0) p^max(0,ceil(log_p q_p,d /m)-v_p(b^D0-1)).
There are at most m-1 nuisance primes, so log L0 <= ((m-1)/m)log(C0 B)+O(m log(max p+1)). Thus mHL0=o(B) uniformly. The driver does not divide the added nuisance prime factors, so p0^v_p0(L0)<=max p (or 1 for empty D0). After m differences with nonzero gaps jL0, 1<=j<H, its surviving conductor is at least
    c' B^(delta/2)/[(p0 max p)^m H^m]
      >= c' B^(3delta/8) exp(-O(m log(max p+1))) > p0^2
eventually, uniformly. Nuisance conductors disappear exactly by LTE. A global polynomial phase of degree <=m+1 can be included: the initial lag reduces its degree by one and m further differences make it constant. Apply CA-CERT to each incomplete lag interval, with ambient <=(1+o(1))B and sole remaining nonconstant driver whose complete DFT bound is sqrt(q)<=sqrt(C0 B). This gives
    |sum_I lag chirp|/B <= eps:=2 exp(-delta log B/(16m 2^m))
uniformly for sufficiently large B. In detail the bracket before the 2^-m root is m/H+O(B^-1/2 log B), bounded by exp(-delta log B/(16m)) at the stated m growth; the ambient factor tends to one. The same-label pair bound gives
    ||Pi_J e(hP)||_2^2 <= 2J/B+4eps.                    (HO-BANK)
The range is the SAME h on all extracted actual ports; unrestricted independent large driver harmonics are not asserted. No generic model averaging. The zero-seed complement F is still present.

## HO-10. Finite growing-resolution digit aperture

Let d_B be either bound in HO-TWO or HO-BANK (cap by 1), Hmax=floor(B^(1-delta)). For any integer M, let tau_M be the average conditional TV distance of floor(MP) from uniform on M cells, given Lambda=t mod J. Then when Md_B->0 and M/Hmax->0,
    tau_M << (M d_B)^(1/4)+sqrt(M/Hmax) ->0.           (HO-DIGITS)
Proof: convolve each conditional circular law with normalized positive Fejer kernel of order H<=Hmax, Fourier support |h|<H. By Parseval and Jensen the average TV of the smoothed continuous law from Haar is <=sqrt(2H d_B)/2. Couple P with the smoothed variable P+Y, independent Fejer displacement conditional on the cell. The M-bin reading differs only when ||Y||>s or the smoothed point lies within s of a bin boundary. Fejer tail is <=C/(Hs) for 0<s<=1/2, by kernel bound 1/(H sin^2(pi x)); Haar boundary mass <=2Ms, and the smoothed TV pays the difference. By data processing for the smoothed bin law and triangle inequality,
    tau_M <= sqrt(2H d_B)+2Ms+C/(Hs).
Choose s=(MH)^-1/2 when H>=4M; otherwise use trivial 1. Optimize H as min(Hmax, floor(sqrt(M/d_B))) (use Hmax if d_B=0), giving the stated estimate in the nontrivial limit. This explicitly pays digit-bin discontinuity; no angular closeness is silently upgraded to growing digit equality.

For M=b^L, entropy continuity via maximal coupling gives
    H(A_L|Lambda) >= L log b-tau_M log(M-1)-h2(tau_M).
Thus H(A_L|Lambda)/L->log b when L->infinity in this aperture. For a fixed pair and J<=B^theta, theta<1, take L growing up to gamma log_b B for any gamma<min(1-theta,1/6,1-delta). For a growing bank the admissible L may grow more slowly, e.g. with log M smaller than the saving exponent log B/(m2^m) and with M J/B->0. For arbitrary J=o(B), choose a sufficiently slowly increasing L. These statements concern actual extracted primary digits, NOT the full digit tape. In the finite replay deep histograms are sample-saturated; mutual information at overresolved depth is not evidence of physical coupling or a proof of bias.

## HO-11. Persistent selected bias forces an extensive conditional coupling

All probabilities below mean empirical sampling of the actual clock; no randomness assigned to pi. Let L_B->infinity, L_B=o(B), satisfying HO-DIGITS. The exact carry vertex HO-08 gives
    I(A_L;F_L|Lambda) >= H(A_L|Lambda)-H(Z_L|Lambda)-log 2.           (HO-INFO)
Indeed A_L is determined by F_L,Z_L,C_L, and the single carry costs <=log 2 nats. This is a general finite entropy statement; it does not require independence or a random digit law.

Suppose for some fixed h!=0, eta>0, infinitely many shells satisfy |W_B(h)|>=eta for the actual completed orbit. By HO-VERTEX, for large such B the mean of e(hZ) has magnitude >=eta/2. Choose fixed m0 with b^m0>=8pi |h|/eta and b^m0>|h|. Quantization to the left endpoints costs <=eta/4; uniform grid character mean is zero. Thus the fixed m0-digit law has TV>=eta/8 from uniform, and Pinsker gives entropy deficit at least eta^2/32 nats. Because b Z(t)=Z(t-1) exactly mod1, each consecutive m0-subword in the length-L block has the same law as the m0 reading on a clock shifted by at most L. Its TV difference from the original empirical law is <=L/B, including boundary clocks (extend the exact orbit). Entropy continuity on the fixed alphabet and subadditivity across subblocks then give
    H(Z_L)/L <= log b - eta^2/(32 m0) + o(1).
Conditional entropy can only decrease. Combining with HO-DIGITS and HO-INFO proves
    I(A_L;F_L|Lambda)/L >= eta^2/(32 m0)-o(1).           (HO-RATE)
This is a new quantified inverse restriction at simultaneously growing finite resolution on the actual CRT split. Unlike the limiting-pair information results of #758/759, the primary readout and complement here are the literal terminal charge bank and integer word. A sublinear conditional information estimate on all dyadic shells in an admissible growing aperture therefore suffices for normality. It is NOT asserted necessary at every prescribed growing depth: exceptional moving blocks and finite sample saturation can produce dependencies even in normal comparisons. No claim that the unknown information upper bound has been paid.

## HO-12. Birth-free interaction theorem, and the remaining mediator

Define actual conductor birth indicator b_n=1[D_n>D_(n-1)] (here b_n is not the radix). Every birth can be charged to a distinct prime power p^a newly entering the lcm of reduced forcing denominators; the original addresses are <=8n. By prime-power counting # births up to 3B=O(B/log B). With t sampled on the B-clock window, n=N-t, take the next L birth indicators as the actual local transcript C^birth. Each has empirical density O(1/log B) for L<=B; entropy subadditivity gives H(C^birth)<=L h2(O(1/log B))=o(L). For L=o(log B), the event G of t>=L and NO births in n+1,...,n+L has complement mass
    f <= L/B + O(L/log B)=o(1).
This is an asymptotic bound; births remain dense in the small tested shells, which are not claimed to show this limit.

If HO-RATE has a persistent witnessing subsequence, it holds also after conditioning on G. Indeed empirical conditioning on G changes total variation by f; its joint primary/label law remains within tau_M+2f of uniform digit law times the new label marginal. Entropy continuity on the M-word alphabet gives the visible entropy upper estimate with additional o(L). The carry identity holds on every clock. Consequently
    I(A_L;F_L|Lambda,G)/L >= eta^2/(32m0)-o(1)            (HO-BIRTHFREE)
where conditioning on G means the retained event G=true. Choose L->infinity slowly with L=o(log B) and satisfying HO-DIGITS; this is possible for every sublinear J in the stated bank regime.

More generally any proposed mediator T obeys
    I(A_L;F_L|Lambda) <= H(T|Lambda)+I(A_L;F_L|Lambda,T)
by the chain rule, and likewise on G. Thus any explanation based ONLY on the recent birth MASK has sublinear information capacity; it cannot explain the required extensive rate with sublinear residual. Even a full transcript of recent birth identities and charges is empty on G, where the obstruction persists. This does NOT rule out older birth phases, conserved odd charges, binary carry histories, or continuous same-conductor interactions. It specifies the required missing coupling: any persistent bias has to be sustained through those channels, not merely by the occurrence of new prime vertices. A full finite transcript may be arbitrarily expensive; conditioning on the entire clock would destroy the aperture and is not allowed for free.

Crucible: same-envelope lock (inherited seed alias mechanism) preserves c, Q, binary v and all forcing. If E>b^N B^2, set s=ceil(-a/(Q b^N))/E, change R_n to R_n+b^n s, then R'_N in [0,B^-2) and the retained bank and binary register are unchanged. Both the primary histogram and birth mask agree exactly, yet its birth-free visible word can lock. Such controls refute a claim of independent local channels merely from authenticated birth dynamics. Fourteen actual finite aliases replayed, see VALIDATION. The actual selected signed upper bound remains OPEN. Next attack should constrain the old-charge/binary-winding joint histories on G, not add a new seed-blind metric or another criterion. HO-BIRTHFREE is the test any proposed interacting field must pass.
