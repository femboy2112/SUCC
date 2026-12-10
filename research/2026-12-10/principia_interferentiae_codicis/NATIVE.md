# IC-05–06 — Source-specific BBP tests and a structural limit on clock interference

## IC-05. Source-built coherent polygons (DISCLOSED finite construction)

Use literal unscaled BBP r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_n=16U_(n-1)+r(n), D_n=lcm of forcing denominators through n. Let r(n+1)=a/b in lowest terms. If p|b prime, put v=b/p. A family of p paths has insertions (k-16jv,jv) at clocks n,n+1 for j=0,...,p-1. The known forcing arrow pulls all paths to the same current charge k mod D_n. Their coefficients are e(jva/b)=e(ja/p), which traverse all p-th roots because gcd(a,p)=1. Therefore the coherent common-port output is identically zero on the entire current register, not just at the selected state. No externally invented compensating phases. These are **constructed query families** using the known source denominator and chosen charges, not evidence that natural BBP clock sums spontaneously form such polygons. A single path deletion leaves a nonzero root coefficient; separate marked ports each require the original charge. With k=1 and an extra surviving path of charge 3, D_n divisible by 3, the minimum translated amplitude quotient decreases from D_n to D_n/3. Exact native compile is checked against forward evaluation for the actual residue and multiple alternative residues; marks, reference and clock interval retained. Run checks n=1..64 for a prime p<=31 dividing next forcing denominator, with unavailable clocks explicitly logged. This is observer-side algebra, not a sensor or physical branching claim.

## IC-06A. Exact depth-resolved trace decomposition for the actual terminal winding (DISCLOSED)

Use Communionis CM-05 (see Codicis CD-06): at shell B, N=2B+1, scaled R_N=15 U_N=A/q; Q full 3/5 factor, E=q/Q, c=[A E^-1]_Q, u=[A Q^-1]_E, z=(A-cE-uQ)/q, w=[z+c Q^-1]_(16^B). Joint phase at depth t is Z(t)=[(zQ+c)/(Q16^t)] mod 1. Fix nonzero integer ell (for native echo ell=h(16^d-1)). For each t=1..B let s_t=e(ell Z(t)). If w !=0 let v=v_2(w); if w=0 use v=+infinity. The 2-adic exponent of the reduced denominator of ell Z(t) is

    a_t=max(0,4t-v-v_2(ell)),

with all zero when w=0. Proof: Q odd and zQ+c congruent Qw mod 16^B. Thus its valuation below 4B equals that of w; if w=0, valuation at least 4B. Multiplication by ell and reduction yield the formula. The positive a_t are distinct, increasing by four. Set H={t:a_t>=2}, L=other depths. For t in H and any s≠t with a_s<a_t, the phase difference has 2-adic denominator exponent a_t (subtract a fraction of smaller 2-adic denominator order). Therefore its reduced denominator is divisible by four; its normalized Ramanujan trace is exactly zero. Likewise for two distinct members of H, and between H and L.

For **any real rational weights b_t**,

    T(sum_t b_t s_t) = sum_(t in H) b_t^2 + T(sum_(t in L) b_t s_t).

This is an exact orthogonal decomposition in the normalized Galois-trace metric over a common conductor. In particular if any high-depth weight is nonzero the sum cannot be exactly zero. An even stronger version: high-depth terms are linearly independent over the odd cyclotomic coefficient field of the packet, and independent from the low-depth span. Proof: choose the highest nonzero depth a>=2; its primitive 2^a root is negated by the automorphism fixing all 2^(a-1) roots and all odd roots, so applying the automorphism and subtracting isolates that term. Induct down. Low depths with a=0,1 are not distinguished by this argument. Coefficients depending on the binary roots can defeat it; real rational weights are the trace formula's declared class. This does NOT bound the ordinary selected complex amplitude away from a small value, nor apply to completed irrational BBP phases without a separate limit. The inherited CM-05 tail and boundary errors have not been silently discarded to assert a Weyl theorem. The theorem also applies to the deleted-integer winding control with z=0 and identical primary charge. It cannot by itself distinguish normality from that control.

For uniform b_t=1/B, all but O(1+v_2(w)+v_2(ell)) high-depth terms contribute 1/B^2 to trace energy when w!=0; exact count via a_t. The trace may be approximately 1/B even for a near-coherent **selected** deleted winding. This is a particularly sharp warning: uniformity over algebraic embeddings is not equidistribution along the selected arithmetic time orbit.

## IC-06B. No additional cancellation for a natural finite echo bank (DISCLOSED)

At terminal packet depth B, take M=Q16^B, charges k=h(16^d-1) for h=1,3,5,16 and 1<=d<B. Different h have distinct residues -h mod16, including h=16 giving zero; for fixed h and d<d', the 2-adic valuation of the difference is v_2(h)+4d<4B (d<=B-2). Therefore all charges distinct modulo 16^B, hence modulo M. Each nonzero root coefficient survives; no coherent cancellation across these distinct charges. With d=1,h=1, gcd of bank and M is exactly gcd(Q,15); extra lags do not improve the CD-06 quotient. The conclusion holds for any nonzero constant scalar coefficient per charge, including compiled phases from admissible future diagrams; it may fail after extra paths collide on a charge, or under an evidence coset that aliases charges. This is a genuine negative result for an overly optimistic claim that merely adding lots of distinct lag diagrams must make the carrier register smaller.

## Replay scope

Shells B=8,16,32,64,128,256, terminal clocks up to 513; primary and complement derived from the original recurrence, no completed pi values. For selected and deleted winding, h=1,3,5,16 and d=1,2,4,8, compute every reduced denominator and compare exact trace energy against the high/low decomposition. All checks are rational; the full pair trace calculation does not use the high/low formula. Echo-bank tests enumerate all distinct charges (up to 1020 at B=256), certify no extra compression. These are retrospective terminal packets; chronological known-source compiler from CD-08 is separate. No asymptotic source distribution claim. See raw receipt for both winding valuations and energies; do not read trace as the signed Green residual.

## IC-06C. A quantitative false friend: trace-small but selected lock-coherent (DISCLOSED)

The deleted winding is Z_lock(t)=c/(Q16^t) mod 1, 0<=c<Q. With A_lock(B;ell)=B^-1 sum_(t=1)^B e(ell Z_lock(t)), triangle inequality gives

    |A_lock(B;ell)-1| <= (1/B) sum_t min(2,2pi |ell|16^-t).

For ell=h(16^d-1), let J=d+ceil(log_16(max(1,|h|))). The first min(J,B) terms cost at most 2J/B; t>J contributes <=2pi/(15B). Thus A_lock -> 1 uniformly whenever d+log(1+|h|)=o(B), including fixed d,h. For d=h=1 the direct bound is 2pi/B < 7/B, so |A_lock|>=1-7/B. No empirical phase approximation is needed.

At the same time Q<= (8N)^2 since each maximal 3- or 5-power in the reduced denominator of R_N divides the lcm of literal forcing denominators, each at most 8N. The inherited CM-05/TC-01 depth bounds give Q>1 for sufficiently large B; A/q reduced then implies c is a nonzero unit modulo Q. In any such shell 0<c<Q, v_2(c)<=log_2 Q=O(log B). For polynomial |h|, v_2(ell)=v_2(h)=O(log B), since 16^d-1 is odd. By IC-06A there are r=O(log B) low depths and B-r high depths. For B large, w_lock cannot be zero since c<16^B. The trace energy of the normalized sum satisfies

    (B-r)/B^2 <= T(A_lock) <= (B-r+r^2)/B^2 = 1/B + O(log^2 B/B^2),

because each low term has trace norm one and triangle inequality bounds their squared norm by r^2/B^2. Thus T(A_lock)~1/B while the **selected** echo approaches 1. This is an asymptotic no-go for using the normalized trace as the selected cancellation certificate, not merely an empirical warning. It uses the native primary packet and its authenticated deleted-winding comparator; not a claim about the unmodified selected source. For h=d=1, all six replay shells gave exact T(A_lock)=T(A_selected)=1/B, and the bound |A_lock|>=1-7/B (e.g. at B=256, >=249/256) already holds. The equal trace values cannot discriminate the known coherent control from the selected winding. The missing mathematical lamp is an estimate in the actual embedding that uses signed primary/complement coupling. No inference of normality from trace decay.
