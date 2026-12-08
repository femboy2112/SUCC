# TO-01–04 — Observer maps, exact source resonance and the point-selection barrier

Direct parent #728 at 1ba2f23dc8e1e98762ced9c3bd5f186fdf18ef11. Authorial direction: represent an observer by the transformation it induces on the space of possible tapes, not merely the state at its selected tape. Read-only donor #709 CC-03/04, #646 BC-0–7, #726 AE-01–07, #727 observer-relative rival summary. The common fixed-space residual transport of #726 is complementary, not silently merged. Preserve the original four-pole program and literal zero seed. No assertion of academic priority for compact-group Fourier theory, shifts, or classical probability estimates.

## TO-01. Pullback of a complete observer transformation

Let b=16, r(n) the literal four-pole source, U_0=0 and U_n=b U_(n-1)+r(n). The observer map is O_n(s)=b^n s+U_n on rational tapes (unwrapped); on the real circle use its residue, and on the solenoid Sigma=(R x Q_2)/diag Z[1/2] use
    O_n(s)=b^n s+[U_n,U_n].
Define K_n f=f composed with O_n. The O_n are affine maps, not in general a semigroup of powers of one autonomous map. The correctly indexed transition from physical clock n to n+m is O_(n+m) composed with O_n^(-1) on Sigma. Pullback reverses the order of composition. The compact solenoid and b-automorphism are as in #725 RO-01; Haar is preserved and K_n is unitary on L2(Sigma). On the real circle K_n is an isometry, not surjective. Use classical compact-group duality: the solenoid has orthonormal character basis chi_a, a in Z[1/2]. For integer h the character reads e(h x) of the real coordinate. Reference: McMullen, Ergodic Theory, compact groups and their characters, https://people.math.harvard.edu/~ctm/home/text/class/harvard/275/20/html/home/course/course.pdf, p. 23. This is a classical harmonic-analysis instrument, not a physical Hilbert-state claim.

The exact spectral law, with e(x)=exp(2 pi i x), is
    K_n chi_a = chi_a([U_n,U_n]) chi_(b^n a).           (TO-1)
The universal shift and the actual source phase are separate. For any distinct finite time set I of cardinality N, and nonzero a, the images K_n chi_a are orthonormal under Haar on SEEDS (not the selected temporal sample). Consequently
    ||N^-1 sum_(n in I) K_n chi_a||_2^2 = 1/N.           (TO-2)
There is no independence claim concerning the actual U_n. This works for arbitrary deterministic translations. On integer modes the blank tape value of the average is precisely the selected real Weyl coefficient. The same argument applies to the return seed map D_n(s)=(b^d-1)b^n s+U_(n+d)-U_n (state differences on the group, with integer mode h*(b^d-1) for the seed). No uniform inference from a seed ensemble to a particular seed.

## TO-02. Exact minimum source-invisible conductor for every finite prefix

For W=P or Q use the original complementary eight-tap vectors P=(4,0,0,-2,-1,-1,0,0), Q=(0,4,2,2,0,0,-1/2,0) and their genuine zero-seeded recurrences. Set
    H_W(N)=lcm_(1<=n<=N) den(U_n^W)
using positive reduced denominators, and L_W(N) the odd-lane envelope of #709. These states and forcings are 2-integral. In fact, for EVERY N>=1,
    H_W(N)=lcm_(1<=n<=N) den(r_W(n))=L_W(N).            (TO-3)
Proof: the state recurrence and its inverse difference give equality of the first two lcms, both dividing the envelope. At the first clock of an active denominator divisible by an odd prime power p^e>=7, there is exactly one such active address in its octave: the diameter of the active lane set is 5 for both charts. Its coefficient is a unit at p; all other taps have smaller denominator depth, as does the previous state. Hence the new depth appears in the reduced forcing and state at that clock. For the small powers 3 and 5, direct first-occurrence checks suffice: U_1^P=47/15; U_1^Q=65/21; the first Q multiple of 5 appears at n=2, with r_Q(2)=118/165. The higher powers of 3,5 fall under the same uniqueness argument. Every prime power in the envelope therefore has an actual state and forcing witness, even if a particular later state's reduced denominator loses it. This strengthens the interpretation of the exact envelope in CC-03, not the older individual state saturation theorem CC-04.

For a dyadic rational a and 2-integral rational u, chi_a([u,u])=e(a u-rho_2(a u)), where rho_2 is the canonical 2-primary fraction. This character equals 1 iff a u belongs to Z[1/2], i.e. the reduced odd denominator of u divides the odd numerator of a. Thus the exact set of frequencies which annihilate EVERY source translation through N is
    H_W(N) Z[1/2].
It is the same for the forcing injections, by (TO-3). For the two-chart bank the common invisible lattice is lcm(H_P,H_Q) Z[1/2], NOT the gcd lattice of compatible state offsets. From CC-03 and the ordinary prime number theorem in progressions,
    log H_P(N)=(6+o(1))N, log H_Q(N)=(6+o(1))N,
    log lcm(H_P,H_Q)=(8+o(1))N.
All logs natural. These are exact minimal annihilator and asymptotic denominator statements; no distribution of selected numerators follows. The common annihilator of all prefixes is only frequency zero. At every finite prefix, however, there are entire nontrivial frequency chains invisible to the source, in both resolution directions.

## TO-03. Strong mixing of fixed test functions, but no uniform operator gap

Fix any finite distinct time set I, |I|=N, and write A_I=N^-1 sum K_n. For a mean-zero trigonometric polynomial f, let w(f) be the largest number of its input frequencies in a single multiplicative chain {a b^j:j in Z}. At each output frequency at most w(f) input summands from the time average coincide, because n is distinct. Cauchy–Schwarz, followed by the isometric Fourier shift, gives
    ||A_I f||_2^2 <= min(1,w(f)/N) ||f||_2^2.            (TO-4)
This applies to arbitrary phases in (TO-1). By approximation by finite Fourier polynomials, A_I f tends strongly to zero for every FIXED mean-zero L2 observable along any sequence of finite distinct time sets with N->infinity. This is a rigorous operator-level result; the norm is over possible seed states.

In contrast, for every finite I with n<=M, the operator norm of A_I on mean-zero L2(Sigma) is exactly 1. Use H=H_P(M) (or the joint annihilator if both paths are included). On the chain of frequencies H b^j, every source phase through M is exactly 1. Take
    f_(M,J)=J^-1/2 sum_(j=0)^(J-1) chi_(H b^j).
The norm is one, the mean is zero, and for 0<=n<=M
    ||K_n f_(M,J)-f_(M,J)||_2^2 = 2 min(n,J)/J.          (TO-5)
This counts the symmetric difference of two intervals of Fourier exponents. Let J tend to infinity at fixed M, and use the triangle inequality for A_I. It follows that ||A_I||=1. Choosing J=M^2 (for M>=1) gives one horizon-adaptive family with weak limit zero and sup_(n<=M) ||K_n f_(M,J)-f_(M,J)||_2 ->0. Weak convergence holds because its frequencies lie in H_P(M) Z[1/2] and no fixed nonzero frequency belongs to all late such lattices. By shifting the entire exponent interval far into negative j, one can make the REAL frequency magnitudes tend to zero while their dyadic denominators grow; they still escape every fixed character bank on the solenoid. This is an exact version of a moving invisible counterexample in the rotated observer. It is not a nonnormal orbit or a physical escape. There is no nonconstant common exact invariant: already K_1 acts as a bilateral shift with unit phases along each nonzero frequency chain, and a fixed vector would have constant coefficient magnitude along an infinite chain, incompatible with square summability.

For N consecutive observation times, the exact flat-chain mean-square is
    ||A_I f_(M,J)||_2^2 =
      J/N - (J^2-1)/(3N^2), J<=N;
      1 - (N^2-1)/(3NJ), J>=N.                         (TO-6)
This follows by squaring the integer overlap counts of the two intervals of lengths N,J and dividing by N^2 J. The endpoints agree when N=J. The formula requires the invisible chain and actual consecutive times; the broader upper bound (TO-4) also covers stratum samples and arbitrary source modulation. The finite probe checks the formula and mutations using exact coefficient counts. These results exclude a uniform operator spectral-gap proof based on the full seed space and these affine operators.

## TO-04. The blank-tape trace has exactly the missing norm factor

For a fixed nonzero integer h and finite I, consider the N-dimensional mode subspace spanned by the distinct characters chi_(b^n h), n in I. Its point evaluation at the zero tape has operator norm exactly sqrt(N): each basis function equals 1 there, and the vector with equal coefficients attains Cauchy–Schwarz. Its Riesz representer (with the usual inner product convention) is their sum, of norm sqrt(N). More generally any L2 readout kernel k which reproduces these evaluations with pointwise error <=epsilon<1 for every basis vector has
    ||k||_2 >= (1-epsilon) sqrt(N)
by Bessel. These are universal evaluation bounds on this specified subspace, NOT lower bounds on an algorithm tailored to the selected source phases.

In (TO-2) the square-root ensemble saving is exactly canceled by that trace norm. One cannot deduce even a strict selected scalar saving from this route alone. Equality for a coherent phase vector is allowed. On the real seed circle all the same statements hold with integer characters, and for return characters replace h by h*(b^d-1) in the seed-mode subspace. The target at zero is the actual signed chronological sum, not the typical response of an arbitrary possible tape.

Status: TO-01–04 exact algebra and paper proofs within the stated scope. The source-specific conductor proof and fixed-space no-gap theorem do not establish selected real cancellation. The prior #726 common-limit untwisting concerns the rank-dependent residual, whereas this packet controls operators on seed variables. Their two Hilbert spaces must not be conflated.

