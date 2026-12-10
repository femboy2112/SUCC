# CP-04–07 — A complete CRT frequency sieve on the actual carrier

Use original P and genuine complementary Q forcing and states of LC-01 (#747), both zero-seeded. Denote their unwrapped states by U^P_n and U^Q_n. Let b=16, I_B=[B,2B), v_n=k_n/H_n the original P cofactor. No comparison seed is changed anywhere in the following projection. We randomize or integrate an OBSERVATION FREQUENCY on the actual states, not the selected source. This differs from #747 LC-09 and #752 OLD_CARRY_OCCUPATION, which vary an old carry or fresh source coordinates. Do not identify the quantifiers.

## CP-04. Genuine fresh prime ports on the complementary pair

Let D be the lcm of all odd integers <=16B (a common envelope for both paths), and let P_B be the product of all primes p in (8B,8(2B-1)], a subset of the simple factors of D for large B. Write Q_B=D/P_B; coprime P_B,Q_B. Define the integer primary tape
    A_n=D(U^P_n+U^Q_n), with residues modulo P_B.
Both paths are 2-integral; Q here as a path name is distinct from the complementary modulus Q_B. At a selected fresh prime p, there is exactly one active address p among both charts through the end of the shell, since 2p>16B. Its coefficient in the sum is 4,2,-1,-1/2 at p=1,3,5,7 mod8 respectively, all p-units for large B. It enters at t_p=ceil(p/8). The exact primary identity is
    A_n=0 mod p (n<t_p);
    A_n=(D/p) w_p b^(n-t_p) mod p (n>=t_p),
so this primary is a unit after birth. For any two clocks in different birth blocks their A difference is nonzero mod a fresh prime born between them. Define blocks by distinct t_p, with prefix starting at B. Several primes at a clock form one group. PNT gives log P_B~8B and log D~16B, and BHP gives max block length M=O(B^21/40), including endpoint blocks (all primes, no progression-short-interval assumption). A larger envelope may introduce p^2; the unit residue statement requires v_p(D)=1. The finite probe explicitly catches this condition.

## CP-05. Actual signed distant-pair annihilation under complete frequency projection

For arbitrary deterministic complex or Hilbert-space vectors f_n on the actual clocks, norm<=C, set
    Z(j)=B^-1 sum_n f_n e(j A_n/P_B), j in Z/P_B Z.
Here e(t)=exp(2pi i t). Orthogonality on this one finite cyclic group gives the exact identity
    (1/P_B) sum_j ||Z(j)||²
       = B^-2 sum_(n,l: A_n=A_l mod P_B) <f_n,f_l>
       <= C² sum_i L_i²/B² <= C² M/B.                 (CP-3)
Take the inner product linear in the first entry, conjugate in the second. Only pairs in the same block survive. The average is a nonnegative real number, although individual pair contributions need not be positive.

For the original primitive kernel K(t)=16(1-16||t||)_+-1 from PS, let f_n be the square-root Fourier feature vector with coordinates sqrt(Khat(h))e(hv_n) at 16-nondivisible h. The summable nonnegative spectrum has total 15. The actual signed kernel admits the additional mixed-frequency readout
    E_j=B^-2 sum_(n,l) K(v_n-v_l)e(j(A_n-A_l)/P_B)>=0.
In particular E_0 is EXACTLY the original unmasked primitive PS energy. By CP-3,
    mean_j E_j <= 15 M/B = O(B^-19/40).
For ANY fixed ordered symmetric mask S of pairs in different new birth blocks,
    mean_j B^-2 sum_S K(v_n-v_l)e(j(A_n-A_l)/P_B)=0    (CP-4)
EXACTLY, regardless of the values of the tent. This is genuine cancellation of actual selected signed pair data in an auxiliary observation coordinate. With the new near mask |i-l|<=floor(B^1/5), its omitted contribution is at most 15(2 floor(B^1/5)+1)M/B=O(B^-11/40). The old canonical H-birth mask and the new complementary-path mask may differ, but both omit o(B^2) pairs and have the same asymptotic fixed-width verdict. Do not substitute one at finite scale without charging these masks. The result also applies with any actual corrected real phases in f, since the sieve does not change them.

Further, view the uniform frequency j as independent residues mod all fresh primes. For a nonprefix block, its scalar sum at a fixed Fourier mode is a martingale difference in the filtration revealing new residues by birth clocks: the latest prime factor is a nontrivial character at every clock in that block, and future residues have not entered. A block of length L_i has absolute value <=L_i. Conditional Hoeffding for real and imaginary parts and sum L_i²<=BM give, for fixed t>0 and large B with L_0/B<=t/2,
    Pr_j(|Z_h(j)|>=t) <=4 exp(-c1 t² B/M),
where Z_h uses f_n=e(hv_n), and c1>0 absolute. For fixed eta>0 truncate the summable Khat tail below eta/2 by a finite frequency cutoff depending only on eta, and note the total coefficients <=15. E_j>=eta forces at least one retained mode to have |Z_h(j)|>=sqrt(eta/30). Union bound yields
    Pr_j(E_j>=eta) <= C_eta exp(-c_eta B/M).            (CP-5)
No assumption of independent actual clocks, prime numerators or real digits. This controls a frequency experiment, not the original selection j=0. Constant amplitudes f_n=1 have Z(0)=1 despite CP-3/5; this is a hostile calibration of the quantifier. In particular the actual diagonal frequency cannot be treated as a typical independent residue.

## CP-06. Fresh prime triangularity: genuine high moments without changing seeds

Choose one actual clock n_i from each of m distinct nonprefix birth blocks and one prime p_i born in its block, ordered by increasing clock. For the P-only raw register choose only P-active p_i=1 mod4 and its own P-only partition; for the sum path all primes work. Each prime is absent at earlier selected clocks and is a unit in its own row. With A as above, consider X_i(j)=e(j A_(n_i)/P_B) under uniform j. For integers a_i, |a_i|<min_i p_i, not all zero, the last nonzero coefficient's prime cannot be canceled by earlier rows. Hence
    mean_j prod_i X_i(j)^a_i=0.
This is exact bounded-character independence. In particular for every integer 1<=k<min_i p_i and arbitrary deterministic complex c_i,
    mean_j |sum_i c_i X_i(j)|^(2k)
      = sum_(alpha_i>=0,sum alpha_i=k) (k!/prod alpha_i!)² prod |c_i|^(2alpha_i)
      <= k! (sum |c_i|²)^k.                            (CP-6)
This is an exact moment identity for actual source rows and frequency draws; no approximate Haar model is needed. At a prime birth a causal corrected row from CP-01 with F=0 retains the new prime as well: its latest state has coefficient b^A/prod(b^s_i-1); if the prime divides none of these fixed factors, this is a unit and all earlier states in the stencil are integral at that prime. This last statement holds at the birth clock; for later clocks partial overlapping stencils can cancel that component, so no untested all-block assertion for the corrected register. The unconditional all-block CP-3 uses the actual raw primary tape instead.

## CP-07. The spectral transfer bill is larger than the causal precision budget

The auxiliary modulation e(j A/P_B) is a real character of U^P+U^Q at frequency j D/P_B. Its first nonzero frequency scale is
    D/P_B=exp((8+o(1))B).
The proof is PNT on the fixed intervals. For CP-01's P correction to use these frequencies by the ordinary uniform Lipschitz error bound, one needs the UNWRAPPED approximation error o(exp(-8B)), already just for j=1. CP-2 says this is impossible with no lookahead and requires
    (log b+c) F >=8B-cn-o(B)
at n in [B,2B), whenever F=O(B). In particular even at n=2B the required lookahead exceeds B for this family; at n=B it is about 2.137B. The estimate is a necessary cost for that particular sufficient transfer strategy, NOT a claim that the actual phase error modulo one at these frequencies is always large. Nor does it assert that adding Q's separate correction cannot cancel an error. The fresh prime separation was a *causal* statement; a future stencil of this span cannot simply inherit the original triangular birth proof.

This is an explicit obstruction to completing a small selected-frequency estimate by large-frequency CRT averaging and a naive phase-continuity argument. At the original fixed physical Fourier frequencies the CP-01 approximant error is easily paid, but the exceptional zero modulator remains. The arithmetic task is a localized/incomplete frequency transfer or a direct bound for Z_h(0) exploiting the actual relationship of real phases to the complementary residues. The complete-frequency bound alone is not a proof of TARGET PS. All classical Hoeffding and finite Fourier inputs are explicit; no new prime-gap or physical-energy claim.

