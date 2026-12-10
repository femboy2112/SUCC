# TC-01–05: the selected ternary chirp

Use #765 VT-03/05, the genuine U_N=16U_(N-1)+r(N), U_0=0, r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2). N=2B+1, S=16^B, R_N=15U_N=a/q reduced, q odd, w=[floor(R_N)]_S. Write q=3^e m, gcd(m,3)=1. Each odd prime power Q_p exactly dividing q has actual primary charge c_p=[a*(q/Q_p)^(-1)]_(Q_p); c=c_3 is a unit modulo 3^e. Here all reductions use the least nonnegative representative; c is not sampled. The reduced decomposition is equivalent to VT-05's common-denominator lift: dividing a local residue and its prime power by their common p-power leaves the rational charge and its binary image unchanged.

## TC-01. Source-authenticated separation of the deepest ternary port

Let b_N=[a q^(-1)]_S, v=[b_N-sum_p c_p Q_p^(-1)]_S, ell=floor(sum_p c_p/Q_p). Exact CRT gives w=[v+ell]_S, 0<=ell<omega(q). Define the complementary word
    w^(3)=[b_N-sum_(p!=3) c_p Q_p^(-1)]_S.
No CRT floor required to compute this word. For D=16^t, 1<=t<=B, elementary inverse reciprocity
    Q^(-1) mod D / D + D^(-1) mod Q / Q = 1/(DQ) mod 1
gives the exact identity on the circle
    w/D = w^(3)/D + c*(16^t)^(-1) mod 3^e / 3^e
           - c/(3^e D) + ell/D  (mod 1).
The inverse term means [c (16^t)^(-1)]_(3^e)/3^e. All source-selected primary ports and recent binary forces are retained in w^(3), except the single extracted ternary port. Mean angular error from the last two real terms is O((1+log(1+ell))/B)=O(log B/B). This is explicit transport, not treating primes as independent. The actual completed shell x_k from #765 is coupled to suffixes of w at mean O(B^-1/4+1/B) for the moment readout, or O(1/B) for the completed 15-times orbit. This uses the literal BBP tail and #758 drift, not an arbitrary seed.

The sign c mod3 can be read from the leading addresses, strengthening #759 TERNARY_LEADING_DIGITS. Put A=floor(log_3(8N)), K=floor(8N/3^(A-1)) when A odd and 8N<2*3^A. For sufficiently large N the pair (e,c mod3) is exactly
    (A-1,2) if A even or 8N>=2*3^A;
    (A-2,2) if A odd, K=3;
    (A-2,1) if A odd, K=4;
    (A-3,1) if A odd, K=5.
Proof: e=D_N-1 by the donor denominator theorem. c=3^e R_N mod 3^e, so c mod3=5*3^(e+1)U_N mod3. The unique deepest address in the first row has normalized unit 1. For K=3,4 the level A-1 normalized sums in the donor are 1 and 2; for K=5 its next-level normalized sum is 2. Multiplication by 5 changes 1 to 2 and 2 to 1. The powers of 16 are 1 modulo 3. This proves the orientation using the actual signed four lanes, including the exceptional cancellation in the donor. In particular 3^e is Theta(B).

## TC-02. Exact flat signed clock spectrum (not a prime-independence hypothesis)

Write e(t)=exp(2 pi i t) in the following character formula (use a different symbol a0 for the reduced exponent). Fix any integer h!=0, s=v_3(h), a0=e-s>=2, Q=3^a0, T=Q/3, L=T/3, c_h=(h/3^s)c a unit modulo 3. Define on the cyclic clock Z/T
    A_t=e(c_h 16^(-t)/Q),   hat A(m)=T^-1 sum_t A_t e(-mt/T).
The exponent uses modular inverse. LTE or direct binomial induction shows ord_(3^a0)(16)=3^(a0-1)=T: 16=1+15, and v_3(16^j-1)=1+v_3(j). Its inverse orbit enumerates all residues 1 mod3. Binomial expansion gives 16^(-L)=1+3^(a0-1) mod Q (because -5 equiv 1 mod3). Thus A_(t+L)=omega^(c_h) A_t, omega=e(1/3). Autocorrelation is
    C(d)=T^-1 sum_t A_(t+d) conjugate(A_t)
        =T^-1 sum_(u equiv 1 mod3) e(c_h u(16^(-d)-1)/Q).
The sum over u=1+3j is zero unless T divides 16^(-d)-1; equivalently L divides d. At d=vL, v=0,1,2, C(d)=omega^(v c_h). Fourier transforming the autocorrelation therefore gives the exact identity
    |hat A(m)|^2 = 3/T if m equiv c_h mod3, and 0 otherwise.
No evaluation of a selected Gauss sum by float is required. The sign flips with h or orientation; do not replace the signed spectrum by a symmetric unlabeled bank. This is an exact clock-frequency law of the actual primary residue, distinct from the innovation I_k mixing theorem.

## TC-03. The missing selected contrast, with a paid finite bound

Define F_t=e(h w^(3)/16^t) on 1<=t<=B, and fold the actual clock window into Z/T:
    g_r=(T/B) sum_(1<=t<=B,t equiv r mod T) F_t.
Then the ordinary selected character W_B(h) (of the actual x_k shell) equals
    W_B(h) = T^-1 sum_r g_r A_r + O_h(B^-1/4+log B/B)
           = T^-1 sum_(0<=r<L) A_r
                [g_r+omega^(c_h)g_(r+L)+omega^(2 c_h)g_(r+2L)]
                + O_h(B^-1/4+log B/B).
The identity is TC-01 followed by folding and the exact chirp relation. For completed 15-times digit orbit the B^-1/4 term is unnecessary. Denote bracket C_r. Cauchy-Schwarz gives
    |W_B(h)| <= [sum_(r<L)|C_r|^2/(3T)]^(1/2)+paid error.
Alternatively use discrete Fourier Parseval and TC-02:
    |W_B(h)| <= sqrt(3/T) sum_(m equiv c_h mod3)|hat g(-m)| + paid error.
The folded norm satisfies ||g||_2^2<= (T/B) ceil(B/T)<=1+T/B by Cauchy-Schwarz on each residue class. For fixed h, T=Theta_h(B). Hence sparse resonant clock spectrum of the complement would suffice: if its indicated l1 sum is o(sqrt T) for every fixed h, the literal shell is Haar by Weyl and the existing target M_B follows via CS-05/VT-04. More generally only the actual SIGNED pairing need vanish; an upper bound on the norm of the entire contrast is not necessary.

A persistent bias of modulus >=a forces resonant l1 mass >=(a-o(1))*sqrt(T/3). Any set of o(T) frequencies contributes o(1) to the pairing, by the flat spectrum and ||g||_2=O_h(1). Thus a persistent selected mode must use extensive coherent clock support after removing the explicit ternary port. This is a necessary complexity obstruction, not a proof of cancellation. It is the complementary arithmetic, including the selected binary suffix and other prime charges, that must be controlled.

Hostile finite word: keep c and 3^e unchanged but choose w^(3)=[c*(3^e)^(-1)]_S so the no-floor full word is zero. Then F_t A_t=e(h c/(3^e 16^t)) by reciprocity, so the paired average tends to 1. The ternary spectrum is unchanged. This is a changed complement, not the literal four-pole recurrence; it refutes an inference from the flat port alone. VT-06 supplies stronger compatibility aliases when the omitted conductor is large enough. The finite genuine measurements also show the projection bound is substantially larger than the selected amplitude; do not claim the whole contrast norm decays from those examples.

## TC-04. Exact full-cycle cancellation on actual source-clock bands

Consider the complete modular orbit of the SAME rational terminal value a/q, i.e. t over ord_q(16), with character e(h a (16^t)^(-1)/q). This is not the integer carry word's observed B suffixes. Its prime-primary factors are exactly the reciprocal clock phases c_p(16^t)^(-1)/Q_p. If
    no p!=3 dividing q satisfies p equiv 1 mod T,
then the complete character mean is exactly zero. Indeed the non-3 common period R has v_3(R)<=a0-2: for each p^j, ord_(p^j)(16) divides (p-1)p^(j-1). The shift M=lcm(R,T/3) fixes the complementary phases and multiplies A_t by a nontrivial cube root. It permutes the complete cycle; the sum equals itself times that root and is zero. Thus the only other primary ports capable of matching the deepest ternary resonance in the complete cycle are primes p=1+kT. Since every prime divisor of q is <=8N, the number of candidates is bounded by a constant depending only on fixed h, uniformly in B.

There are infinitely many entire exponent bands of the genuine terminal clock on which this resonance obstruction is absent simultaneously for any finite bank of fixed nonzero h. Let s_max=max v_3(h) in the bank; select A even so e=A-1, and set t=A-s_max-2. Then T_min=3^t. Every candidate p<=8N<3^(A+1) has p=1+k3^t with 1<=k<=K=3^(s_max+3). Choose a fixed t0>=1 of parity s_max (e.g. 1 for odd, 2 for even), and for each k<=K choose one prime divisor l_k of 1+k3^t0 (automatically l_k!=3). Let P be the lcm of 2 and ord_(l_k)(3) over this finite bank. For every t=t0+jP, j>=1, each 1+k3^t is divisible by l_k and larger than it; hence composite. A=t+s_max+2 is even. For all sufficiently large B with floor(log_3(8(2B+1)))=A, no such prime exists. These intervals contain integers B and grow. Since the T of each bank member is a multiple of T_min, all corresponding full-cycle means vanish exactly. For s_max=0 an explicit witness progression from the probe is t=2+j*124740 with 27 divisors. The proof does not require any conjecture on primes of the form 1+k3^t.

This is genuine arithmetic cancellation, but ONLY on full modular cycles of actual terminal rationals, not on the selected B-clock suffix sample. The full period may be enormous. The binary suffix and all other primary port phases in TC-03 are not automatically periodic with T, and the shift M may be far outside the shell. Do not transport a full-cycle zero to a short selected interval without an actual bound. The complete result provides a useful negative resonance filter and an exact hostile test of any claimed incomplete-to-complete transport.

## TC-05. Next selected-source attack

1. For each fixed h isolate the signed TC-03 contrast from the actual primary readout. Prove the selected pairing is o(1), e.g. use cancellation of its signed Fourier overlap; a vanishing norm of the entire contrast is unnecessarily strong. Work on all integer shells, including the ternary-depth loss regimes.
2. Use TC-04 to separate true high-3 clock resonances of the complementary prime bank from boundary leakage of the incomplete binary suffix. Bound the latter on actual source chronology. The constructed full-cycle-zero bands are a diagnostic, not a sufficient subsequence for normality.
3. Keep all genuine local numerators and the literal zero seed; a flat spectrum, long period, typical word, or random numerator cannot replace the selected complement. Require the locked rival to fail any proposed bound.
4. Once a fixed-h bound is obtained, sum the Green tail and use VT-04/CS-05 to turn it into the actual many-delay count. The new affine field then reports purity convergence, but does not cause it.

TC-01 exact CRT and source-depth deductions; TC-02 elementary exact Fourier identity; TC-03 conditional selected criterion/necessary support and hostile control; TC-04 exact complete-period result. The TC-03 selected incomplete pairing remains OPEN; no all-shell arithmetic cancellation claimed.
