# MV-01–04 — multi-place knowledge volume, integer seam and rational tack mantissas

Direct parent #717 at d37a403f8e688403728c4e6f0b1a29b26bf98cc4 (includes #716 at fd1a0309173c29bdccf2658e099014c9dea86162 and #715). Authorial direction: compose the existing source, multi-place observer, null-information and retained-zero machinery, rather than conflate different evaluations of one number. The floating-point analogy below is an exact integer exponent/mantissa decomposition; no IEEE floating-point, stochastic rounding, or physical-energy identification is assumed.

Keep the literal zero seed, original P and complementary Q:
    P=(4,0,0,-2,-1,-1,0,0),
    Q=(0,4,2,2,0,0,-1/2,0),
    r_W(n)=sum_(j=1)^8 W_j/(8(n-1)+j),
    U^W_0=0, U^W_n=16 U^W_(n-1)+r_W(n).
Both compute the period pi/16 after scaling. The original real target remains frac(U^P_n) or the actual fixed-d return phase frac(U^P_(n+d)-U^P_n), with the inherited positive completion tail. No changed seed or independent prime-clock randomness.

## MV-01. Typed object and observer maps

At each finite clock the proposed SUCC knowledge volume has:
1. Source passport, physical n, original forcing and selected state; the compatible U^P mod 2^a, J_n mod 3^b, D_5(n) mod 5^c time labels. Here J_n=(16^n-1)/15 is #716's odd clock and D_5(n)=(5S(5n)-S(n))/25, S(n)=16^(1-n)U_n, is the actual five-adic source clock of #717. They encode time, not independent real phases.
2. Rational denominator envelopes L_n^W, actual primary depths and numerators, and the genuine chart differences. For each fixed finite bank of the #712 hybrid charts use its nested common odd G_n and canonical alpha_n in [0,1/G_n).
3. The exclusive/common split of each available P primary numerator, the retained anchor sum beta_n, its integer normalization w_n and the remaining common index k_n. Define these in MV-03.
4. The real integer winding, local multiplication carries and cross-primary seam. These are distinct from the arithmetic digits in Z_2 or Z_5.
5. The source-derived auxiliary radial field and normalization, when that is the chosen way of reconstructing the chart difference (#714 TA-01–04). Its value at the center is zero but its oriented differential is retained. Do not treat that differential germ as an extra independent measurement of the original orbit.

All coordinates are exact functions of the source history or specified compatible observations. This is a mathematical state/transition specification for the knowledge volume, not a claim to have implemented the entire E-tower or knowledge-sphere runtime. Projections can discard information. The exact full volume is not an ensemble of possible pi values. The fiber of a declared projection must be distinguished from a change of seed or source.

## MV-02. Local carry and the integer composition cocycle

For a rational x, rho_p(x) is its canonical primary part in [0,1) with p-power denominator, characterized by x-rho_p(x) being p-integral. It is additive modulo one. Only finitely many parts are nonzero. By the elementary primary decomposition of Q/Z (as in #716 MP-03; see also Keith Conrad, The Character Group of Q, https://math.stanford.edu/~conrad/676Page/handouts/character.pdf), define
    S(x)=sum_p rho_p(x),
    Z(x)=x-S(x) in Z,
    C(x)=floor S(x),
    W(x)=floor x=Z(x)+C(x).
For the literal transition U'=16U+r set
    l_p=floor(16 rho_p(U)+rho_p(r)),
    rho_p(U')=16 rho_p(U)+rho_p(r)-l_p.
Subtract the finite primary sum from the exact rational recurrence:
    Z(U')=16 Z(U)+Z(r)+sum_p l_p.
The original real integer carry consequently obeys
    W(U')-16 W(U)=Z(r)+sum_p l_p+C(U')-16 C(U).            (MV-1)

No normalization operation was discarded. This is an exact signed integer cocycle. It holds even at half-open bin boundaries, including the initial source step. At n=1, U_1=47/15 has rho_3=1/3,rho_5=4/5, S=17/15, C=1, Z=2 and W=3. Omitting the final cross-primary correction reports 2 instead of 3. The new exact probe finds an omitted-seam discrepancy on all 128 tested transitions. The local carry identity is compatible with other integer radices: replace 16 by b and retain the actual forcing of the specified computation.

For two rational values, exact full primary equality implies equality modulo one. A nontrivial fiber arises only by discarding components or precision, or by retaining an unwrapped integer coordinate. Thus no nonzero primary vector with disjoint prime-power components can secretly sum to zero modulo one when all components are fully observed. A zero of a coarser observer can hide nonzero parts. This distinction is essential for the SUCC null-information language.

## MV-03. A tack is an exact quantizer of the exclusive primary sum

At clock n write L=L^P_n, G=G_n, with G|L. For each p|L put e_p=v_p(L), g_p=v_p(G), and take
    a_p=[p^e_p U^P_n]_(p^e_p), 0<=a_p<p^e_p,
    b_p=a_p mod p^(e_p-g_p),
    c_p=floor(a_p/p^(e_p-g_p)).
These use the available envelope, not necessarily the reduced denominator. The original P envelopes are odd. The same CRT argument works for any finite integer envelope. Then
    rho_p(U^P_n)=b_p/p^e_p+c_p/p^g_p.
The observation recording the b_p has exact kernel (1/G)Z/Z in the L-lattice: translating by this subgroup changes a_p only by a multiple of p^(e_p-g_p); conversely equal b_p leaves all primary differences of order dividing p^g_p. Thus the observed coset is precisely the common CRT coset. In particular b_p can be computed from the anchor alone:
    b_p=[p^e_p alpha_n]_(p^(e_p-g_p)).
Define beta_n=sum b_p/p^e_p and w_n=floor(G beta_n). Then the unique canonical representative of the coset and the actual selected common numerator are
    alpha_n=beta_n-w_n/G,
    k_n=[w_n+sum_p c_p G/p^g_p]_G.                       (MV-2)
Indeed frac U^P_n=frac(beta_n+sum c_p/p^g_p), and normalization of beta_n into [0,1/G) introduces exactly w_n common grid steps. This derives the tack's real normalization from its exclusive mantissas. beta_n need not be small even when alpha_n is small.

At n=1 for the genuine P,Q pair, L=15, G=3, alpha=2/15, b_5=4, c_3=1. beta=4/5 and w=floor(3*4/5)=2, so k=(2+1) mod3=0. Omitting w yields k=1. This is a genuine zero-valued quotient with nonzero constituent common-coordinate and normalization information. It is a precise discrete retained-zero example related to, but not identical with, the oriented differential-germ J*0 of #710/#714. No identification of scalar J times zero with a nonzero value is made.

## MV-04. Exact variable-depth mantissa successor and old affine injection

Both L and G grow by divisibility for a fixed finite chart bank in #709/#712. Use primes introduced at the new step as e=g=0, b=c=0 at the previous step. Denote the new exponents by e',g', write ell'=e'-g', and define the actual normalized source injection
    j_p=[p^e' r_P(n+1)]_(p^e').
It is integral in the local ring. The full primary numerator at the new scale is
    a'_p=[16 p^(e'-e) a_p+j_p]_(p^e').
Split it at the new exclusive depth:
    A_p=16 p^(e'-e)b_p+j_p,
    b'_p=[A_p]_(p^ell'),
    h_p=floor(A_p/p^ell'),
    c'_p=[16 p^(g'-g)c_p+h_p]_(p^g').                   (MV-3)
In particular h_p includes the carry from the old exclusive part and the lower injection bits. This is the actual mantissa successor with moving exponent, not an arbitrary digit-conversion rule.

Let G'=G_(n+1), w'=w_(n+1), and use all new P-envelope primes in the sum. Multiplying the last congruence by G'/p^g' and summing gives the original global affine update
    k_(n+1) = [16(G'/G) k_n + i_n]_(G'),
    i_n = w'-16(G'/G)w + sum_p h_p G'/p^g' mod G'.      (MV-4)
The integer on the right is congruent to the inherited CC-05/RHF-08 injection G'(16 alpha_n+r_P(n+1)-alpha_(n+1)). It need not equal its unwrapped integer representative. This is an exact primary-resolved implementation of that old affine map. All b and w are recoverable from the compatible anchors. The actual high quotients c remain selected by the literal initial state and history, not by Haar sampling on their possible grid.

Equivalently for each fixed integer h and e(x)=exp(2 pi i x),
    e(h U^P_n)=e(h beta_n) prod_(p|G_n) e(h c_(p,n)/p^g_p).
Retaining alpha rather than beta requires the exact w correction. The same identity at n+d divided by its value at n gives the selected return character. These are source-native signed interactions between all primary coordinates, not independently sampled observations. This is the place at which the old HARMONICA prevalence target may be attacked using the actual carry recurrence.

All four results are paper deductions with finite exact probes. The last signed product average and the all-shell normality estimate remain open.
