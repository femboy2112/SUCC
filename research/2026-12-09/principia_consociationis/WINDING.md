# CS-06–08. Boundary-sensitive winding code, and the exact short-aperture lock

All definitions and source transport are as in TRANSPORT.md. The native recurrence is never changed in the theorem about the selected R_n. Moving comparison seeds are separately labelled and do not satisfy the prescribed zero-boundary contract.

## CS-06. What the complete odd-prime principal parts cannot see

For a rational X and a fixed odd prime p, its p-adic principal part means X modulo Z_p inside Q_p/Z_p. If v_p(X)>=-k then the same information is the residue [p^k X]_(p^k). When k=0 this is trivial. Equality of all odd-prime principal parts for two rationals is exactly that their difference belongs to Z[1/2]: a reduced rational with no odd prime in its denominator is dyadic, and conversely. If both rationals are 2-integral as well, the difference is an integer. This is why the admissible source domain and boundary are load-bearing.

Write the actual terminal state as
    R_N=z_N+f_N, z_N=floor(R_N), 0<=f_N<1.
All the odd principal parts together determine f_N among rationals with odd denominator and 0<=f_N<1 (a congruence modulo integers in that domain), but they contain no integer winding z_N. They therefore do not, without additional retained data, determine the previous real phases from the terminal state's inverse radix branches.

For a finite terminal N=2B+1 choose the moving comparison seed
    s_N=-z_N/b^N, R_n(s_N)=R_n+b^n s_N.
For every n<=N and every odd prime p, the difference -b^(n-N)z_N is p-integral. Thus ALL the forward odd-prime principal parts agree at every clock, including the fresh-birth data and the entire CS-04 leading residue history, even if one retains l_p=k_p. At N the two reduced denominators agree; earlier the dyadic seed may introduce powers of 2, so equality of the full denominators or of the initial 2-integral contract is NOT claimed.

The completed comparison orbit has
    b^n(beta+s_N)=b^(n-N)(f_N+T_N).
Consequently for fixed h!=0 its half-shell mean differs from 1 by O_h(1/B), by |e(x)-1|<=min(2,2pi |x|) and the geometric series. The raw comparison costs O_h(B^-2) in addition. This is a coherent lock for the very same forcing, and retains all the odd principal parts, including all the new synchronization and protected-charge data. It changes the seed in a shell-dependent way; it is NOT a fixed admissible rival to the actual pi orbit. The exactly specified zero seed, 2-adic information or further regular-part readouts can discriminate it.

## CS-07. One extra regular digit per admitted prime is an error-correcting winding code (PROVED LOCAL)

For N sufficiently large, use the actual admitted depth-one bank
    P_N={primes p: N<p<=4N}.
Every p is >=7, tau_p(1)<=N (BW-03) and p^2>8N, so v_p(D_N)=1; the actual reduced denominator may have depth zero or one, both allowed. Thus p R_n and p f_N are p-integral at the relevant clocks. The single extra regular digit, conditional on the known fractional terminal state, is the observable
    w_p(z_N)=([p R_N]_(p^2)-[p f_N]_(p^2))/p mod p = z_N mod p.
Use the difference in Z/p^2 and then divide the divisible residue by p. The first principal digit alone, [pR_N]_p, cannot distinguish any integer lift. The new port is a precision increment beyond the principal part, NOT a new prime independent of the old one. It can be compared with an independently supplied fractional state, or with another state's regular port if both have identical principal parts and differ by an integer at N. We do not assume independent measurements are actually available.

The selected winding obeys 0<=z_N<3b^N: R_1=47 and the positive tail estimate gives
    0<R_N/b^N<=47/16+(225/81) sum_(n>=2)b^-n<3.
No imported pi digits used. Set the integer interval cap L_N=3b^N. The code maps every integer z in [0,L_N] into the vector (z mod p)_(p in P_N). Let M_N=prod_(p in P_N)p. PNT (DLMF 27.2.3, https://dlmf.nist.gov/27.2.E3) gives
    |P_N|=(3+o(1))N/log N,
    log M_N=(3+o(1))N.
The second formula follows from the first since log p=log N+O(1) throughout the bank. Because log16<3, for all sufficiently large N the CRT modulus M_N>L_N, so the map is injective on this interval. Given all these regular digits and the stipulated fractional part, the integer winding is recovered uniquely and exactly. If the modulus is <=L_N there is no universal guarantee (0 and M_N coincide on the ports). The finite probe deliberately includes an insufficient bank.

The guarantee is robust. For any distinct z,z' in [0,L_N], each agreeing prime divides the nonzero difference Delta, |Delta|<=L_N. Thus the number of agreeing primes is at most log L_N/log N. The code's minimum Hamming distance obeys
    d_min >= |P_N| - log L_N/log N
          >= (3-log16+o(1)) N/log N.
This is a lower bound, not claimed sharp as an asymptotic constant. It gives unique nearest-codeword recovery under fewer than d_min/2 erroneous prime-symbol readouts (triangle inequality). It does not supply an efficient error correction algorithm or a local physical implementation. A finite exact alternative is to multiply the smallest primes of the bank until the product exceeds L_N; the number of factors before that crossing bounds the maximum agreeing ports. The probe uses this integer version without floating logarithms.

Apply the bound to z=z_N,z'=0, the full matched winding deletion from CS-06 (z_N>0 for N>=1). Even before terminal arrival the regular port [pR_n]_(p^2) differs under the two states by -p b^(n-N) z_N mod p^2. For every p not dividing z_N it is nonzero at EVERY n<=N, since b is a p-unit. Hence at least (3-log16+o(1))N/log N extra ports distinguish the lock, despite the complete blindness of the principal parts. In particular the guaranteed asymptotic fraction of detected symbols has lower limit >=1-log16/3, about 7.58%. The actual finite test detects much more, but we infer no asymptotic detection rate from that.

For an arbitrary subset of this depth-one bank, product modulus Q gives the exact injectivity criterion Q>L_N on the universal integer interval. Since log p<=log(4N), at least log L_N/log(4N) distinct ports are required for that guarantee. This is a residue-alphabet capacity statement, not an entropy lower bound for every way of authenticating a deterministic computation.

## CS-08. Sharp type of countercontrol for a sublinear extra aperture (PROVED LOCAL)

The code also explains why an increasing but too-small auxiliary aperture cannot by itself exclude coherent shellwise locks. Allow an arbitrary finite set of odd primes and r_p>=0 additional digits beyond their full principal parts, with k_p=v_p(D_N) (including p=3,5 and k_p=0 if desired). At each clock n<=N assume the comparison uses the entire principal part [p^k_p R_n]_(p^k_p) for EVERY odd prime, and also the extra digit records [p^k_p R_n]_(p^(k_p+r_p)) for the prescribed finite bank. The moduli are fixed for that shell; earlier lower-depth values are naturally embedded. Put
    Q_B=prod_p p^r_p >=1,
    J_B=Q_B floor(z_N/Q_B),
    s_B=-J_B/b^N.
Then the altered trajectory R_n(s_B) differs by -b^(n-N)J_B, p-integral for all odd p and divisible by p^r_p for the selected regular readouts. Consequently EVERY specified principal and regular digit agrees EXACTLY at every clock in the entire prefix up to N. This includes arbitrary correlations computed from these observations and injection time labels. The extra dyadic information/zero seed can of course reject the comparison; it is not assumed absent in actual SUCC.

Yet at terminal,
    0<=R_N-J_B<Q_B,
and the completed comparison orbit is b^(n-N)(R_N-J_B+T_N). Therefore its Weyl mean satisfies the uniform finite estimate
    |W_B^comparison(h)-1| <= C_h (1+log_b(Q_B+1))/B.
Proof: bound each difference by min(2,2pi |h|(Q_B+1)b^-t), t=N-n, split at ceil(log_b(2pi |h|(Q_B+1))) and sum the remaining geometric series. If the split is longer than the shell the trivial bound suffices. Transfer raw phases with the same tail. In particular log Q_B=o(B) leaves a shellwise coherent lock tending to 1, even with all odd principal parts and the specified additional regular digits exact. This proof is independent of any distribution of actual z_N. When Q_B is large enough the selected comparison can become the original seed; this is not a claim that the same lock survives extensive observation. For Q_B=exp(o(B)), the source envelope and R_N>=47 b^(N-1) show that J_B>0 eventually.

This is a quantitative obstruction to deducing selected cancellation solely from these finite-shell observations WITHOUT paying the authenticated zero/2-adic boundary. It permits a moving dyadic seed, not a single fixed odd-denominator seed or a second admissible pi source. It does not prove that a linear amount of extra data is necessary for all mathematical proofs, and does not establish a lower bound on the computational complexity of pi. log Q_B is the logarithm of the product alphabet capacity, NOT the entropy of the deterministic history.

Together CS-05 and CS-08 explain the difficulty of the surviving overlap: the low-forward prime sector can be controlled on every shell at the inherited echo aperture, and an enormous collection of principal-part observations still fails to constrain the integer winding. CS-07 gives a concrete, extensive regular-digit witness which DOES separate the coherent deletion. Its existence does not show the signed interference of that extensive bank cancels; attempting to apply CS-PROJ to all these ports would exceed its period/partition budget. The next target is a signed estimate using the actual source/zero-seed recurrence of the regular digits, not just their injectivity or the magnitude of their code distance. The selected T-CURRENT remains OPEN.
