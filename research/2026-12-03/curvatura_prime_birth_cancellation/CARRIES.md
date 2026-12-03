# The actual prime-primary carry flux

Notation BC-01–02. K>=2 an integer, g_K(t)=(1-K||t||)_+. We use K=2 or 2b (power of two in the BBP case). For each pair retain the actual nearest-integer carry k in the centered representative t_(n,i)=D_n-D_i-k in (-1/2,1/2]; endpoint convention irrelevant for zero weight. The actual rational denominator is odd, so no half-integer or nonzero 1/K boundary for these K. For t=0 choose sign=0. This prevents replacing centered carries by unwrapped or literal digit carries.

## BC-07. First-birth one-sided count recovery (DISCLOSED)
At n=t_birth-d with eligible ell, alpha_(ell,n)=c!=0 mod ell and earlier V_i, i<n, are ell-integral. For any finite set J of such earlier sample times, let
    N_K^+(n)=#{i in J:0<t_(n,i)<1/K},
    N_K^-(n)=#{i in J:-1/K<t_(n,i)<0},
    A_K^+(n)=sum_(0<t<1/K)(1-K t),
    A_K^-(n)=sum_(-1/K<t<0)(1+K t).
For ell not dividing Kc and |J|<ell,
    ell A_K^+ mod ell = -K c N_K^+ mod ell,
    ell A_K^- mod ell = +K c N_K^- mod ell.
Proof: subtracting any integer carry has no effect on the ell-primary residue, each included point has the same new ell t=c mod ell, and ell times the integer intercept vanishes. Thus each close count is reconstructed by multiplication by the inverse of +/-Kc and taking its unique representative in [0,|J|]. No assumptions about real phases or genericity. If a stratum skips the birth time, replace c by the first sampled nonzero alpha; same proof with previous sampled times. In particular ell-integrality of the unsigned tent arrival sum A_K^++A_K^- is equivalent to N_K^+=N_K^- when |J|<ell. This is an exact local left/right balance test on the genuine arithmetic, not an estimate of its probability. The probes check 440 such (n,K) in the actual p=1 shells; 366 are imbalanced. Thus a strategy asserting cancellation at every birth fails in actual arithmetic, not merely a synthetic countermodel.

The unnormalized signed two-tent scalar has the exact arrival budget
    S_B=N^2 G_B=(b-1)N+2 sum_n [ b A_(2b)(n)-A_2(n) ],
with A the unsigned arrival sum over prior sampled times. For distinct points the bracket equals
    b N_(2b)(n)-N_prev -2b^2 sum_close |t_(n,i)| +2 sum_all |t_(n,i)|.
If coincident points exist, include their weights (each contributes b-1); the original arrival identity remains valid always. It shows why knowing signed orientation imbalance is not yet the signed arrival **mass** budget. The distances and total counts, including the complementary carries, matter. Birth primes make the actual balance test accessible but do not impose its sign.

## BC-08. Full-shell oriented flux congruence (DISCLOSED)
For K=2,2b put
    s_(K,n)=sum_(i in I_B) sign(t_(n,i)) 1_(0<|t_(n,i)|<1/K),
    T_K=sum_(i,j in I_B)g_K(D_i-D_j).
Each pair's contribution modulo ell after multiplication by ell is -K sign(t) (alpha_(ell,n)-alpha_(ell,i)) for interior pairs and 0 otherwise. At t=0 the residue difference is zero; boundary weights zero; thus the formula is exact. Antisymmetry of sign gives
    ell T_K mod ell = -2K sum_n alpha_(ell,n) s_(K,n) mod ell.
Hence
    ell S_B mod ell =
        -4 sum_n alpha_(ell,n)[b^2 s_(2b,n)-s_(2,n)] mod ell.
This extracts an oriented carry **flux** from the signed scalar itself, at every first-birth prime. It is not just a congruence for a bare phase difference. It uses only actual chronology, source coefficients, and actual branch membership; a counterfactual source or random carry changes the hypothesis.

Choose D as in BC-02, and define A_B=D S_B, integer. For all chosen primes ell, multiply the displayed residue by D/ell mod ell to get A_B mod ell. CRT gives unique rho in [0,P) with P=product of chosen primes and
    A_B=rho+P L,   0<=L<=(b-1)N^2 D/P,
    G_B=(rho/P+L)/(N^2 (D/P)).
This is the literal complementary numerator quotient of the *actual signed sum*, after all chosen birth congruences are eliminated. In particular the known residue term <=1/[N^2(D/P)]<=1/N^2 tends to zero unconditionally. The remaining task is to bound the actual nonnegative quotient L=o(N^2 D/P), not merely to show the known rho is small. This pays a separate tiny contribution to the actual arithmetic estimate and exposes the precise carry dependence. The trivial bound is not good enough. Even an exact full residue bank is not a real smallness estimate: the integer quotient remains.

The finite oracle carry_oracle.py checks all these congruences against an independent exact tent-sum calculation and constructs rho,P,L from the actual residues. All 328 checks passed, on B=32,64,128,256 for p=1,4. All tested gap residues nonzero, and even at B=256,p=1, P has bit length 1253 whereas D/P still has bit length 4829. D is the declared odd lcm, not necessarily the reduced denominator of S_B; bit lengths are relative to that coordinate choice and not lower bounds for all representations. The exact congruence supplies no direct upper bound on L beyond the already-paid range. Computing the oriented counts uses actual phases, so this is not a way to compute S_B faster or independent evidence about its size.

## Next actual inequality
Look for a source-anchored carry potential bounding the cumulative selected cross interaction in BC-06 and the normalized quotient in BC-08 simultaneously. A local p-integrality argument cannot alone establish it. Need a signed long-window estimate robust to actual compensation, not the condition that every arrival is balanced. Test with the signed count-and-distance formula, with both chronological and centered carries retained, and no independence assumptions. Freeze any new proposed bound and run a fresh holdout before claiming a saving. Earlier repo research PI_LAG_CARRY_RIGIDITY explicitly warns about centering offsets and local cancellation; SQ-10 is the individual-pair predecessor. No theorem promotion to R0/normality/RH.
