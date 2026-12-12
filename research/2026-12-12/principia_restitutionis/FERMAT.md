# RS-03–04 — Three new native rotors and five-place conditional whiting out

## RS-03. All-clock leading valuation certificate (PROVED LOCAL, finite exact computer-assisted sublemma)

Use the literal original BBP force, U_0=0 and U_n=16 U_(n-1)+r(n),

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

The lane denominator classes 1,4,5,6 mod8 have (offset, coefficient) (7,4),(4,-2),(3,-1),(2,-1). For p in {17,257,65537}, set d=2,4,8 respectively. These are primes (finite trial division to sqrt(p)), ord_p(16)=d, v_p(16^d-1)=1, and p=1 mod 8d. The stated order and valuation also follow from 16^2=256, 16^4=65536, 16^8=4294967296 and the Fermat factors; exact modular checks are recorded.

Let P=p^m, m>=1, and t_m=(P+7)/8. Since P=1 mod8, the first denominator divisible by P appears in the first lane at t_m. Before t_m all denominators <P; before t_(m+1) all denominators <pP. All P-divisible denominators in [t_m,t_(m+1)) are exactly lP for 1<=l<p and l mod8 in {1,4,5,6}, with t_l=(lP+offset_l)/8. They arrive in increasing l (denominator differences dominate the bounded offset changes). Multiply the exact recurrence by P and reduce modulo p, in the ring of p-integral rationals. All lower-valuation terms vanish. Thus at every n in the interval,

    P U_n mod p = 16^n S(n),
    S(n) = sum_(l:t_l<=n) c_l l^(-1) 16^(-t_l) mod p.

Because P=1 mod8d, t_l=(l+offset_l)/8 mod d, so the list of possible S(n) is **independent of m**. This is the key to certifying every prime-power birth using one finite calculation. Explicit loop:
    s=0
    for l=1,...,p-1 in increasing order:
        if l mod8 is a lane:
            t=(l+offset_l)/8
            s=(s+c_l*inv(l,p)*pow(16,-t,p)) mod p
            assert s != 0
No sampling or empirical extrapolation: every possible prefix is enumerated exactly, and the independence of m is proved above. For 17 the sequence is 13,5,12,15,6,3,16,5. For 257 and 65537 the executed full tables have 128 and 32768 entries, all nonzero, final residues 236 and 940; canonical JSON table SHA256s in receipt.json. Independent V8 cross-check uses direct recurrence in arrival-clock order (multiply previous scaled state by 16^clock_gap and add c/l, then recover rotating frame), checks every nonzero entry and matches endpoints.

It follows that for these three primes and every n>=t_1,
    -v_p(U_n)=m on [t_m,t_(m+1)).
This holds for the literal actual source, not a stationary ensemble or assumed denominator saturation. Combined with DE-01/02, each of the five exponents e_p(n) is log_p(n)+O_p(1), with only boundedly many exponent regimes on [B,2B). Leading residue at the new primes rotates with n mod d between leading impulses. Do not split at each parity change; account for it using n mod8.

For any j>=1, ord_(p^j)(16^8)=p^(j-1) for all five primes. For 3 and 5 this is DE-02 and gcd(8,p)=1. For the new primes, v_p(16^8-1)=1 since 8/d is prime to p. The binomial expansion/LTE gives v_p((16^8)^k-1)=1+v_p(k); the generated subgroup is all units congruent to 1 modp.

## RS-04. Five-place conditional whitening and native Green bound (PROVED LOCAL)

On I_B=[B,2B), p in Pset={3,5,17,257,65537}, choose j_p between 1 and min_I e_p(n) and put Q_p=p^j_p, R_p=p^(j_p-1), R=product R_p, T=8R. Define
    a_p(n)=p^e_p(n) U_n mod Q_p,  y_p(n)=a_p(n)/Q_p.
The normalized residue is a moving local observation of the actual source, not its original real primary fraction. Split shell at exponent changes and at every possible nonzero local impulse for these precisions. On a regime with exponent e, a pole contributes only if its denominator has valuation >=e-j_p+1. Each lane has a single progression modulo p^(e-j_p+1), as 8 is a unit. Interior transitions at the 3-cancellation interval have no higher denominator exponent than e (DE-01); the other regimes have this property by their birth classification. Hence the number K of nonempty common clean blocks is O(1+sum_p R_p), since p^e is comparable to B and each bank has boundedly many exponent regimes (constants depend on the fixed primes). Between possible impulses the residues all multiply by 16.

Partition each clean block into consecutive full T-cycles plus a remainder of length <T. Within a full T-cycle condition on n mod8. Each of its eight subcycles has R clocks spaced by8, each p-coordinate then remains in a nonzero leading coset c_p modp. By RS-03, its stride-eight period is R_p; these periods are pairwise coprime. Hence in each subcycle the tuple of
    D_p=(a_p-c_p)/p in {0,...,R_p-1}
visits the entire product grid once. Its offsets c_p may differ between the eight subcycles; exact uniformity holds in each. This follows by CRT on the five multiplicative log offsets. The tuple and subcycle label C reconstruct the original clock exactly. Retain every remainder clock in a flagged record. No true random input, new arithmetic source or independence between whole prime banks assumed. G is the union of the full T-cycles, and epsilon=1-|G|/B <= K(T-1)/B.

For N uniform on G, each C (including n mod8) has the same R clocks. The normalized digit tuple is conditionally product uniform and independent of C; H(N)=H(C)+sum log R_p. Recompute source with its version mark, not arbitrary unrecorded random inputs. This is exact conditional whiting out with global clock information preserved. It does not say the real complement is independent; RS-05 gives a sharp full-information obstruction.

The actual empirical joint measure mu over all B clocks differs in TV by at most K(T-1)/B from the mixture of the product coset grids weighted by actual full subcycles and any allocated uniform grid law for the remainder. Each product uniform offset grid has rectangle discrepancy <=sum 1/R_p. Therefore
    D*_(five)(mu)<=epsilon+sum_p 1/R_p.
With R_p=p^floor((log_p B)/7), j_p=1+that exponent, all R_p comparable to B^(1/7), R=O(B^(5/7)), K=O(B^(1/7)); hence D*=O(B^-1/7) on every sufficiently large integer shell. Fixed continuous joint tests, including mixed bounded moments, converge to product Haar. No base-16 real-place normality conclusion follows.

For fixed nonzero integers l_p (one per bank), define S_n={sum_p l_p y_p(n)}. On a complete subcycle the pushforward is a translated uniform grid of size
    R'=product_p [R_p/gcd(R_p,|l_p|)].
This is the additive CRT identity: images of each coset grid have these relatively prime subgroup orders, and addition is a bijection onto the subgroup of order R'. For the actual law of S_n on the whole shell, the ideal mixture has every nonmultiple-of-R' Fourier coefficient zero. Thus D*<=epsilon+1/R', and
    E(mu_S)=(4 pi^2)^(-1) sum_(h!=0) |mu_hat_S(h)|²/h²
           <=(4 epsilon²+1/(R')²)/12.
The bound follows by |mu_hat-ideal_hat|<=2 TV, and summing the divisible frequencies separately. At the scalar schedule R_p=p^floor((log_p B)/11), R' asymp B^(5/11), epsilon=O(B^-5/11). This proves
    D*=O(B^-5/11), E=O(B^-10/11).
The primitive projection energy is no larger. This improves the previous two-bank O(B^-4/5) exponent for its respective native mixed observable. Constants depend on the fixed large primes and l_p, and the growing-resolution asymptotic is NOT inferred from small finite grids. In the j_p=2 local algebra the product grid already has 4,294,967,295 points, but the tests only enumerate individual local periods and recover selected offsets by CRT; no full product or enormous chronological shell enumeration is claimed. Large actual clock values are checked by exact sparse source sums, not by full rational replay to those horizons.

Hostile control: RT-06's rational-completion shadow with omitted prime q=7 preserves every primary fraction at p!=7, hence all five adaptive projected digit histories and their leading/impulse-compatible partitions. It retains these native whitening bounds while its completed real tape is nonnormal. Literal all-clock four-pole law is therefore essential. This is a corollary of the existing shadow construction, not a new full shadow simulation.
