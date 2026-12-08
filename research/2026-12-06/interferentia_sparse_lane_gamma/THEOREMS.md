# Sparse successor lanes, odd-prime decimation and oriented Gamma zero germs

Parent: #709 at fb14cbfab8d83c2069d1bf9f1abb9588cf427035. Authorial direction: the missing 2/3 lanes suggest compressed successor and different 2/3 dynamics; the Cayley boundary suggests a J*0 object and a Gamma twist. This note makes those claims precise without identifying the ordinary scalar product J0 with a nonzero object. Original source P, literal zero seed, main, historical contracts and formal code remain unchanged. Historical antecedents: #499 prime-Frobenius tap action, #504 angular/radial null, #705 signed Hurwitz family, #707 path quotient, #708 moving path budget, #709 common cofactor and normalized geometry. New synthesis: exact weighted finite decimation (including composite odd multipliers), parity-rigid primitive character split and mixed-zero Gamma source jet. Classical analytic ingredients are credited; no scholarly-priority claim.

## SL-01. Two different sparse clocks

The denominator support of P is {1,4,5,6} modulo 8, with positive representatives. Its k-th retained denominator, k>=0, is m(k)=8 floor(k/4)+j_(k mod4), j=(1,4,5,6). Successive physical integer gaps are (3,1,1,3), so m(k+4)=m(k)+8. The first step 1->4 has v_2 change 0->2 and equal residue modulo 3. It does not imply reversed 3-adic successor dynamics. Multiplication by 2 or 3 does not preserve this support individually. Separately, the unintegrated lanes, divided by lane 1, form (1,t^3,t^4,t^5). #709 CC-01 proves A=Q[t^3,t^4,t^5]=Q+t^3 Q[t], normalization Q[t], conductor t^3 Q[t]. The missing first two jets at t=0 are not the Cayley neutral point t=1. Recovering t=t^4/t^3 off zero requires the normalized coordinate. These are different operations: compression of integer addresses, integral closure of a coordinate ring, and multiplication of denominator addresses.

## SL-02. Native radix normalization and the exact 2/3 split

Write the eight rational taps
    P=(4,0,0,-2,-1,-1,0,0),
    Q=(0,4,2,2,0,0,-1/2,0),
    Z=2(P-Q), A=P+Q, Y=P-Q=Z/2.
Both P,Q compute I(P)=I(Q)=pi/16, and I(Y)=0 by #707. Let rho=1/sqrt(2), j(m)=1+((m-1) mod 8), and v_W(m)=2^(j(m)/2) W_(j(m)), periodic mod 8. The normalized P,Q vectors are
    v_P=(4 sqrt2,0,0,-8,-4 sqrt2,-8,0,0),
    v_Q=(0,8,4 sqrt2,8,0,0,-4 sqrt2,0).
For odd a, put chi_2(a)=(2/a), chi_-4(a)=(-1)^((a-1)/2), chi_-8=chi_2 chi_-4, chi_8=chi_2; use their Kronecker-character conventions (zero at even inputs when viewed as Dirichlet characters). All evaluations in the odd action below are at odd a. With positive residue j(al), define inherited S_a on rational taps by
    (S_a W)_l = chi_2(a)^l 2^((j(al)-l)/2) W_(j(al)).
Here exponents are integers. Composition is S_a S_b=S_(ab), since the intermediate indices have the same parity, the powers of 2 telescope, and chi_2 is multiplicative. For a=1,5 mod 8 it fixes P,Q; for a=3,7 it exchanges them with minus sign. Thus
    v_P(am)=chi_2(a)^m chi_-4(a) v_(sigma_a P)(m),
where sigma_a fixes the chart when chi_-4(a)=1 and exchanges P,Q otherwise; similarly for Q. In particular v_P(3m)=(-1)^(m+1)v_Q(m), v_Q(3m)=(-1)^(m+1)v_P(m), v_P(9m)=v_P(m). These are exact coefficient transport laws; they do not assert U_(3n)=U_n or invariance of a real phase sample under tripling.

For odd m, the complete normalized valuation-grade decomposition is
    v_A(m)=4 sqrt2 chi_-8(m), v_Y(m)=4 sqrt2 chi_8(m);
    v_A(2m)=8 chi_-4(m),       v_Y(2m)=-8;
    v_A(4m)=0,                v_Y(4m)=-16;
    v_A(2^e m)=v_Y(2^e m)=0 for e>=3.
This is exactly the table above written in multiplicative coordinates. It makes the source's dyadic grades explicit: the angular and radial channels require different combinations of characters and powers of 2. Odd units act invertibly on the eight-lane coefficient algebra; 2 increases valuation and is eventually annihilated on these tap fields. Filtering a full time series by odd divisibility is itself not invertible.

## SL-03. The exact real, finite decimation theorem

For complex s and |z|<1 define
    F_W(s,z)=sum_(m>=1) v_W(m) z^m / m^s.
The series is locally uniformly convergent there. At the actual BBP radial point, rho^8=1/16 and rho^m v_W(m)=16^(-(ceil(m/8)-1)) W_(j(m)), so F_W(1,rho)=16 I(W); in particular F_P=F_Q=pi at this point. For odd q>=1 let D_q retain only terms with q|m (this filter composes by lcm, not product). Reindexing m=qk and using SL-02 yields
    D_q F_W(s,z)=q^(-s) F_(S_q W)(s,chi_2(q) z^q).
For q=3 this gives D_3 F_P=-3^(-s)F_Q(s,-z^3). The q=9 action restores the lane chart but changes the radial coordinate to z^9. Retain that change.

The literal finite source has
    alpha_N^W = 16^(-N) U_N^W = sum_(n=1)^N 16^(-n) r_W(n).
Let alpha_(N;q)^W be its portion with denominator address m divisible by q, i.e. sum_(m<=8N,q|m) 16^(-ceil(m/8))W_(j(m))/m. Then
    alpha_(N;q)^W = (1/(16q)) sum_(k=1)^floor(8N/q)
         (16^q)^(-(ceil(k/8)-1)) W^[q]_(j(k))/k,
    W^[q]_l=chi_2(q)^l 2^(-(q-1)l/2) (S_q W)_l.
This follows from the same termwise substitution at rho; all coefficients and both finite sums are rational. The last, possibly incomplete octave is load-bearing. The original radix 16 becomes 16^q, not 16, and for q=3 the signed weights are -(-1)^l 2^(-l) Q_l. The exact valuation-q partition for powers of 3 is alpha_(N;3^e)-alpha_(N;3^(e+1)), with finite telescoping, not a claim of statistical independence.

As a source-specific check, for odd prime p>5 with p^2>8N, p U_N^W reduces modulo p using only the p-divisible denominator addresses. The rescaled weights obey W^[p]_l=(S_p W)_l modulo p by Euler's criterion and (16^p) mod p=16. Thus
    p U_N^W = 16^N sum_(k<=8N/p) 16^(-ceil(k/8))(S_p W)_(j(k))/k mod p.
This recovers #709 CC-04 (and #499) as a reduction of the actual real computational decimation, rather than an assumed action at the selected phase. The exact decimation is valid also at 3 and powers of 3; this last simple-prime residue argument has its own hypotheses.

## SL-04. A prime-divisor inclusion-exclusion path with a finite boundary

Mobius inversion on the odd divisor of an integer gives
    sum_(q odd) mu(q) D_q F_W(s,z)
       = sum_(e=0)^2 v_W(2^e) z^(2^e) / (2^e)^s.
For |z|<1 interchange is justified by absolute convergence (each m has at most m divisors); for the finite cutoff 8N the identical relation follows from finite sum exchange. Combining with SL-03 gives an exact signed divisor expansion in the two genuine pi charts. At s=1,z=rho the right sides are 7/2 for P and 5/2 for Q. For the finite alpha_(N;q) this gives sum_(q odd<=8N) mu(q)alpha_(N;q)^P=7/32 and the corresponding Q constant 5/32 for EVERY N>=1. The retained 2-primary polynomial accounts for all pure powers of 2 because v_W(8m)=0.

For an infinite divisor cutoff q<=D, the absolute discarded F_W(1,rho) contribution is <= V rho^(D+1)/[(D+1)(1-rho^(D+1))(1-rho)], V=max |v_W|, by bounding each extracted series by V rho^q/[q(1-rho^q)] and summing a geometric tail. In a selected phase U_N one must multiply the alpha error by 16^N. The elementary bound pays O(1/N) at D>=8N (or faster with additional logarithmic slack), not generally at a sublinear D. This is a precise warning against dropping divisor sectors merely because their endpoint effects are small. The full inclusion-exclusion is a computational identity, not an Euler product for pi, a random-prime model or a selected cancellation estimate.

## SL-05. The actual signed Hurwitz field exposes the dyadic factor

For primitive chi of conductors 4,8 write L_delta(s) for L(s,chi_delta), delta=-4,8,-8. Set a=2^(-s), L_0(s)=(1-a)zeta(s), the odd-principal Dirichlet series. Distinguish the UNWEIGHTED original forcing field R_W(s)=sum_(m>=1) W_(j(m))/m^s from F_W(s,z). The former is initially absolutely convergent for Re s>1 and has the Hurwitz continuation. Expanding the original odd taps in the four characters of (Z/8Z)^* and the even taps by valuation gives exactly
    R_P(s)=(3/4-a/2-2a^2)L_0+(3/4+a/2)L_-4+(5/4)(L_8+L_-8),
    R_Q(s)=(3/8+2a+2a^2)L_0+(-3/8+2a)L_-4+(5/8)(-L_8+L_-8).
For example P's odd coefficients are (3+3chi_-4+5chi_8+5chi_-8)/4 on odd m, its valuation-one coefficient is (-1+chi_-4)/2 and its valuation-two coefficient is -2; higher valuations vanish. Q has corresponding coefficients (3-3chi_-4-5chi_8+5chi_-8)/8, 2+2chi_-4, 2. These pointwise formulas prove the identities without a numerical spectral fit.
The principal part of the exact original P field factors:
    (3/4-a/2-2a^2)L_0=(1-a)(a+3/4)(1-2a)zeta(s)
                         =(1-a)(a+3/4) eta(s).
Thus the original cancellation of the pole at s=1 is exactly a dyadic eta-factor cancellation, with limit (5/8)log2; the other three terms are entire. The Q field has an unweighted pole (residue 15/16); this does not contradict its identical weighted endpoint pi/16. The four original signed weights sum to zero. Bernoulli values recover R_P(0)=15/8 and R_P(-1)=-31/16 as in #705. This field alone remains seed-blind.

## SL-06. Gamma parity of the normalized angular/radial channels

Write script L_delta(s,z)=sum chi_delta(m)z^m/m^s, including the odd-principal character for delta=0. SL-02 proves
    F_A(s,z)=4 sqrt2 script L_-8(s,z)+8a script L_-4(s,z^2),
    F_Y(s,z)=4 sqrt2 script L_8(s,z)-8a script L_0(s,z^2)-16a^2 script L_0(s,z^4).
At the separate boundary z=1 these formulas define meromorphic continuations from Re s>1:
    F_A(s,1)=4 sqrt2 L_-8(s)+8a L_-4(s),
    F_Y(s,1)=4 sqrt2 L_8(s)-(8a+16a^2)(1-a)zeta(s).
The angular channel consists of primitive ODD characters (-4,-8); the radial channel uses the primitive EVEN chi_8 and the even zeta function with explicit dyadic factors. Their native completions use Gamma((s+1)/2) versus Gamma(s/2) and the correct individual conductors. Do not apply a single scalar functional equation to the whole BBP sum.

There is an exact parity theorem at this z=1 boundary:
    F_A(-k,1)=0 iff k is odd,
    F_Y(-k,1)=0 iff k is even,     k>=0,
and each of these vanishing values is a simple zero of its corresponding function in s. For the proof use the classical primitive completed real quadratic L-functions
    Lambda_delta(s)=(|delta|/pi)^((s+epsilon)/2) Gamma((s+epsilon)/2)L_delta(s),
    epsilon=(1-chi_delta(-1))/2.
Their functional equation has sign +1 (Gauss sums tau_-4=2i, tau_8=sqrt8, tau_-8=i sqrt8). For zeta use the ordinary meromorphic completion. On real s>1 all L values and positive completion factors are positive by Euler products; the nonprincipal L values at 1 are positive by nonvanishing and the limit from the right. At negative orders the reciprocal Gamma factors supply the trivial zeros, and the nonzero values have the common sign of the relevant reciprocal Gamma. At s=-2m, m>=0, the two odd L components of A have sign (-1)^m, and positive coefficients, hence no cancellation. At s=-2m-1 the two odd components have simple zeros and derivatives of sign (-1)^m (the residue of Gamma((s+1)/2) at this point has sign (-1)^m). At s=-2m-1 the two even terms of Y, after multiplying zeta by the positive coefficient -(8a+16a^2)(1-a), have sign (-1)^(m+1). At s=-2m, m>=1, their simple zeros have derivative sign (-1)^m; the dyadic coefficient is strictly positive there. At s=0, L_8 has a simple zero with positive derivative by completion at s=1, whereas [(1-a)zeta(s)]' at zero is -(log 2)/2, so F_Y'(0,1)>0. These are simple trivial-zero statements, not statements about nontrivial zeros.
Consequently F_Q(-k,1)=(-1)^k F_P(-k,1), and both are nonzero for k>=0. This is a genuine Gamma-order sign alternation of the two original coefficient paths at a distinct analytic boundary. The actual weighted point is z=rho, NOT z=1, and F_Y(1,rho)=0 by the geometric zero-period identity; the z=1 parity theorem cannot substitute for it or imply normality.

## SL-07. A typed J*0 realization through an actual Gamma successor

Let J be the declared complex structure J^2=-I (on C, J=i), not an identification with every prior SUCC object called J. In the normalized geometric coordinate x=t-1, put
    C_J(x)=(I+xJ)(I-xJ)^(-1).
It has C_J(0)=I, C_J(-1)=-J, C_J(1)=J and derivative C_J'(0)=2J. Its product law is C_J(x)C_J(y)=C_J((x+y)/(1-xy)) away from 1-xy=0, with the value -I at that seam. In particular the projective point at infinity is not a missing circle state. The input xJ vanishes at x=0 for BOTH J and -J, but the first derivative of the Cayley germ separates them. The proposed J*0 interpretation is the zero-valued, oriented germ (C_J-I)|_0 together with its differential, not literal arithmetic J times zero being nonzero. Note x=0 is t=1, not the singular missing-jet origin t=0 of SL-01.

For scalar i, C(x)=(1+ix)/(1-ix)=exp(2i arctan x). On |x|<1 use the continuous principal logarithm and c=C(x)^(-1), Re c>0. The classical complex Laplace-Gamma integral yields
    G(s,x)=int_0^infty u^(s-1)exp(-c u)du=Gamma(s) C(x)^s, Re s>0.
The Gamma shift ratio G(s+1,x)/(sG(s,x))=C(x) exactly where defined. Endpoint quarter-turns at x=+-1 use radial/Abel limits (do not claim naive unregulated integrals converge at the imaginary axis). The elementary Gamma recurrence also yields
    Gamma(2+ix)Gamma(1-ix)/[Gamma(1+ix)Gamma(2-ix)]=C(x).
These are two exact realizations of the same Cayley chart, not a general equality between Gamma functional equations and digit dynamics.

Normalize by Gamma(s): M(s,x)=C(x)^s. Then M(0,x)=M(s,0)=1, while
    partial_x partial_s (M-1) at (0,0)=2i.
The mixed derivative survives both zero-value axes. More generally d/dx log C=2i/(1+x^2). This gives a calibrated mixed-germ version of the user's J*0 intuition.

The connection is source-specific as well: for K_P(u)=(4e^(-u)-2e^(-4u)-e^(-5u)-e^(-6u))/(1-e^(-8u)), the normalized twisted signed Mellin integral
    R_tilt(s,x)=Gamma(s)^(-1) int_0^infty u^(s-1) K_P(cu)du
equals C(x)^s R_P(s), first for Re s>1 by absolute termwise integration, and subsequently by analytic continuation in s. All powers use the same branch. R_tilt(0,x)=R_P(0)=15/8 is constant. Its difference from the untwisted source vanishes on both axes and
    partial_x partial_s [R_tilt(s,x)-R_P(s)] at (0,0)=15i/4.
Opposite orientation gives the negative value while preserving both axis-value observations. This is an actual signed BBP source derivative, not a measurement of the selected seed.

Finally let F(t)=(2-t^2)/(t^2-2t+2), x=t-1. The exact geometric differential of #707/#709 becomes
    P(t)/(16-t^8) = (1/(8i)) d/dt log C(x)+(1/8) d/dt log F(t).
The log C path runs from -i pi/2 to 0, and F(0)=F(1)=1. This reconstructs I(P)=pi/16 from the same normalized four lanes and Gamma successor ratio with the radial boundary paid. The Cauchy coordinate, the complex orientation and the integration path are essential. The formula does not equate R_P(s) to the completed zeta function or infer digit mixing from the known period.

## Research boundary and next selected probe

The common conductor from #709 has residual integer k_n/G_n, with exact affine successor and exponentially small real displacement. SL-03 supplies exact selected denominator-sector injections in that recurrence; SL-04 gives an inclusion-exclusion with an explicit endpoint-to-state error budget. The most useful next arithmetic step is to control the actual common-cofactor chronological numerator using the signed odd-divisor rescaled histories, not independent prime trials. The dyadic grade, parity flip, changed radix and cutoff must all survive transport. Compare candidate identities with the genuine null path Y and the moving-null control of #708; any argument using only the unweighted spectral family remains blind to changed seed. No all-shell upper bound on HARMONICA's actual heavy-arrival prevalence has been proved. TARGET HA, G_B=o(1), R0, pi normality and RH remain open.

References (classical inputs): NIST DLMF 25.15.1–6 (Dirichlet series, Euler product, primitive functional equation and Gauss sum), https://dlmf.nist.gov/25.15 ; 25.11 (Hurwitz special values and gamma integral), https://dlmf.nist.gov/25.11 ; 5.5.1 (Gamma recurrence), https://dlmf.nist.gov/5.5 ; 5.9 (Gamma integral), https://dlmf.nist.gov/5.9 . The source-specific assembly is a paper derivation, not a priority or independently refereed claim.
