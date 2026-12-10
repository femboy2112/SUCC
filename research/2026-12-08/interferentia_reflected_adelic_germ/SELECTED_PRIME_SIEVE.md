# RG-09–12 — The integer-collapse values recover a cheaper actual prime sieve

Use canonical Main XXVII TARGET PS, the genuine zero-seeded P recurrence U_n and complementary Q path V_n from LC-01. Source addresses, original weights and exact clock retained. #753 CP-04–06 averaged over an exponentially large fresh-prime observation group, leaving the zero modulation open. #755 gives genuine 17/37/73 winding-word observers and source-selection guards. Here we use old single-address primes from both authentic charts, not arbitrary alternate seeds, and the NEGATIVE integer special values as exact modular port decoders. This yields a new quantitative reduction of the observation budget. It does not control the selected zero frequency.

## RG-09. One negative integer evaluation gives a fresh primary port

Let M^P_m(n)=U_n(-m) in the declared comparison exponent family of EG-02. It is an integer for m>=0. On any finite literal P history write M^P_m(n)=sum_a C_a a^m with C_a=w_i16^(n-t). By Fermat, for an odd prime p,
    M^P_0(n)-M^P_(p-1)(n) = sum_(p|a) C_a mod p.
Here M^P_0=0. If there is exactly one p-divisible address, namely p itself, its coefficient C_p is recovered directly by
    p U_n(1) = -M^P_(p-1)(n) mod p.                 (RG-8)
The left side is p-integral under the singleton assumption. This is a direct modular measurement of an INTEGER-LOCKED form, requiring neither logarithmic derivative factorization nor enormous exact real evaluation. The port equals p U_n mod p, whose canonical primary is its least residue divided by p.

For Q, its weight at address 7 is -1/2, so use doubled moment tape 2V_n(-m) with integral weights. Then the corresponding residue is [2V_n(0)-2V_n(-(p-1))]/2 mod p. The division by 2 is legal at odd p. Q's total signed mass is not zero; do not silently reuse P's minus sign alone. The Q comparison endpoints are not asserted to be integer locks. The tapes can be evaluated at the required modulus by the exact power recurrence, or directly from the unique source address in the stated regime.

## RG-10. The global integer endpoint has a sharp character congruence

For every prime p>5,
    X(1-p) = (1-chi_4(p))/4 mod p,                 (RG-9)
so it is zero mod p for p=1 mod4 and 1/2 mod p for p=3 mod4. Here X is the original weighted endpoint, and modular reduction is legitimate because X(1-p) is an integer. Proof: use the common bounded p-local measure and a^(p-1)=1 on units, zero on nonunits modulo p. Since total mass is zero,
    X(1-p) = -m_(p,0)(0) mod p.
In RG-5 the one t_i in [1,p] with 8t_i-c_i=J_i p has J_i the representative of -c_i p^-1 mod8 in {1,...,7}. The denominator is 16^p-1=15 mod p, a unit. The residue of m_(p,0)(0) is
    (16/15) sum_i w_i 2^[-(J_i+c_i)/2] chi_2(p)^J_i.
Here 16^-t_i=2^[-(J_i p+c_i)/2] and Euler's criterion give the stated equality modulo p. The four residue classes p mod8 give:
    p mod8      J=(J_i)        sum before 16/15
       1        (1,4,5,6)     0
       3        (3,4,7,2)    -15/32
       5        (5,4,1,6)     0
       7        (7,4,3,2)    -15/32.
This proves RG-9. The exceptional primes 2,3,5 are outside the calculation. There is a legitimate role for the original chi4 arithmetic in the special-value family; no zeta-zero locations enter this proof.

At arbitrary n, T_n(1-p)=-m_(p,n)(0) mod p by the same unit test. The exact exponent-family state identity gives
    -U_n(1-p) = T_n(1-p)-16^n X(1-p).
Since the folded mass is translated by 8n, T_n(1-p) mod p is p-periodic in n. Thus for p=1 mod4 the integer special-value tape U_n(1-p) itself is p-periodic mod p, and for p=3 mod4 the homogeneous term 16^n/2 must be retained. This is not an assertion of periodicity of the real selected state at exponent one. RG-8 gives the precise joint real/finite-place map, restricted to the stated prime ports.

## RG-11. An unconditional single-prime projection with polynomial cost

For B sufficiently large choose any prime p in (4B,8B] with p=1 mod4. Its address p is active in the P chart, enters at t_p=ceil(p/8)<=B, and is the ONLY p-divisible active address throughout n in [B,2B): 2p is residue 2 mod8, inactive; 3p is 3 mod4, inactive among the odd P lanes; 4p>16B. Larger multiples are outside the shell history. Thus its valuation is exactly -1 in the state and the decoded residue obeys
    A_(p,n)=[-M^P_(p-1)(n)]_p = [w_p 16^(n-t_p)]_p,
    w_p=4 or -1, and
    A_(p,n)=A_(p,l) iff d_p | (n-l), d_p=ord_p(16).  (RG-10)
All values are from the actual original zero-seeded history. This old port does not require future addresses, and there is no prebirth prefix on the shell.

PNT in fixed residue classes mod4 ensures the sum of log p for eligible P primes is (2+o(1))B. For any L>=1 the sum of log p of primes with order <=L is bounded by
    log prod_(j=1)^L (16^j-1) <= (log16)L(L+1)/2.
Indeed each such prime divides at least one factor. Therefore for large B there exists an eligible prime with d_p>=floor(sqrt(B)/4) (indeed a positive fraction in log-prime mass). No conjecture on primitive roots or uniform prime residue distribution is used.

For any fixed authentic phase cloud v_n (canonical H-cofactor or raw) define the actual primitive energy with auxiliary frequency j in Z/pZ:
    E_(p,j)=B^-2 sum_(n,l) K(v_n-v_l) e(j(A_(p,n)-A_(p,l))/p),
    K(t)=16(1-16||t||)_+-1.
K has the nonnegative primitive Fourier spectrum of PS-01, hence E_(p,j)>=0. Exact finite orthogonality and RG-10 imply
    (1/p) sum_j E_(p,j) = B^-2 sum_(n,l: d_p | n-l) K(v_n-v_l)
          <= 15/B * (1+2 floor((B-1)/d_p)) = O(B^-1/2). (RG-11)
The same average kills EVERY individual offdiagonal pair with lag nondivisible by d_p; in particular all lags 0<|n-l|<d_p. This is a genuine unconditional saving for the actual source in an auxiliary observation-frequency direction with only p=O(B) choices, not the exp(O(B)) group of CP-05. The integer special-value decoder avoids the expensive real Lipschitz transfer of CP-07 because it directly reads the local port. No physical real character of low frequency is asserted to implement that port.

## RG-12. Logarithmic prime bank: exact diagonal projection of all actual pairs

Now allow all primes in (4B,8B], choosing the P chart for p=1 mod4 and the Q chart for p=3 mod4. For Q, 2p is residue 6 mod8 (inactive), 3p is 1 mod4 (inactive odd Q lane), and 4p>16B. The sole address p has genuine unit weight 2 or -1/2. The doubled moment decoder RG-09 and rotation law RG-10 therefore hold for the chosen chart, with its actual weight. This is not a sum-path port: at 2p the other chart can have a different active injection, so the chart tag is indispensable.

For every h in {1,...,B-1}, the log-prime mass of all candidates whose orders divide h is at most log(16^h-1)<=h log16, since their distinct primes divide that integer. Total candidate mass is (4+o(1))B by PNT. As log16<3, for all sufficiently large B the ratio is at most some fixed theta<1, e.g. theta=0.75 after allowing a sufficiently small PNT error. Averaging over primes with probabilities proportional to log p, there is a prime killing at least (1-theta) of any current set of surviving lags. Greedily choose one such prime, retain only lags divisible by its order and repeat. After at most ceil(log B/(-log theta))+1 steps no nonzero shell lag survives. Thus a deterministically chosen bank S_B of O(log B) primes suffices. Its modulus product is exp(O((log B)^2)), not exponential in B. The proof uses only ordinary PNT and order divisibility. The exact finite greedy probe uses counts instead of log weights and reports the actual selected bank; it does not assume the asymptotic bound for tiny B.

Let A_n be the tuple of decoded genuine primary residues at the chosen ports. Then n->A_n is injective on the shell. For observation frequencies j=(j_p) uniformly drawn from the product of the corresponding finite cyclic groups, define E_j with additional pair modulation prod_p e(j_p(A_(p,n)-A_(p,l))/p). These are Fourier probes on one actual source, not randomized prime injections. Exact orthogonality yields
    mean_j E_j = 15/B
and the frequency mean of the signed pair sum on ANY mask of offdiagonal pairs is exactly zero. No prime-birth block remainder is needed, and the canonical distant mask can be retained unchanged. More generally for arbitrary deterministic Hilbert-space amplitudes f_n the mean squared norm of B^-1 sum_n f_n modulation is exactly B^-2 sum_n ||f_n||². Markov gives proportion <=15/(eta B) of frequencies with primitive energy >=eta. All arithmetic data are computable from O(log B) genuine local registers; computing their negative integer residues modularly or by RG-10 avoids constructing the huge integer values.

But j=0 is still the actual selected primitive energy; even exact diagonalization in a cheap auxiliary group does not remove that exceptional slice. Hostile constant amplitudes f_n=1 give norm one at j=0 while satisfying the exact diagonal identity. The coherent real wrong-seed lock still preserves all forcing-level reflection/germ laws. The O(log B) group is small relative to CP but still contains a single zero observation whose measure can be far smaller than 1/B. No averaging argument selects that point without an additional source-sensitive bound.

**Next proof obligation.** Work on the original unmodulated signed correlations using the explicitly decoded old prime registers and the true winding/negative-moment relations; seek an incomplete-frequency estimate that holds at j=0 or an independent bound on its coupling to the other prime slices. RG-9/10 and RG-08 expose a concrete parity-sensitive chart selection and a real transverse norm barrier. Treating all finite places as a single uniformly bounded or independently random field is not justified. #755's prime winding all-length information-rate approach and PS-04's actual signed far occupation remain viable selected targets. The new sieve reduces measurement/transport cost and pays all nonzero lag collisions in its auxiliary average, not the actual fixed-width shoulders. No source-selected upper bound is claimed. TARGET PS, R0/R1, normality and RH remain OPEN.

References: classical PNT and fixed progression form, Euler/Fermat and finite character orthogonality; https://dlmf.nist.gov/27.12. The exact source arithmetic, special-value and projection proofs above derive the particular SUCC instruments. No prime-order distribution conjecture used.

