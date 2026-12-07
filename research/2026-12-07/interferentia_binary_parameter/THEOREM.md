# BP-01–04 — Binary clock continuity selects the rational pi parameter ray

Parent #730 ba54013e28621c8d300361a256d7f9eb04edfa83. Authorial direction: the normalized graph may be a generic computational family whose scalar differences select the distinguished period. Read #730 NW-04/05, #646 BC-0 at a991aa8ada68f5fa9d18bbc6fb6aaf2da842b281, #707 PF-01/02 at d8b3f9bd036325ec9e2edf96a689ebe3a798ff14. New paper deduction from classical Baker–Brumer and these source identities. No claim of scholarly priority, independent referee, or normality proof.

## BP-01. Parameterize the actual support

Set b=16 and W(t)=sum_(i=0)^6 w_i t^i with w_i rational. Define the zero-seeded carrier
    r_W(n)=sum_(i=0)^6 w_i/(8n-7+i),
    U^W_0=0, U^W_n=16 U^W_(n-1)+r_W(n).
We intentionally exclude the eighth lane 1/(8n), which has a singularity at the binary origin. All seven retained rational denominators have constant finite 2-valuation on Z_2. Real endpoint and backward binary reference are
    I(W)=int_0^1 W(t)/(16-t^8) dt,
    F_W(t)=sum_(j>=0)16^j r_W(t-j), t in Z_2.
The first is the convergent real endpoint sum, as in PF-01; the second converges uniformly since r_W is a bounded continuous function on Z_2. It obeys the exact recurrence F_W(t+1)=16 F_W(t)+r_W(t+1), hence
    U^W_n=F_W(n)-16^n F_W(0).
Consequently the zero-seeded rational sequence U^W_n admits a continuous extension from N to Z_2 if and only if F_W(0)=0. Necessity already follows from n=2^k: n tends to zero in Z_2, F_W(n) tends to F_W(0), and 16^n F_W(0) tends to zero. Since U^W_0=0, continuity forces the anchor. Sufficiency follows directly from the displayed identity. This is not a claim of isometry for all weights. It is a classification of which weights support an exact continuous zero-anchored history, rather than merely an asymptotically accurate finite binary register.

## BP-02. Complete binary-anchor kernel via Baker–Brumer

Let alpha range over all eight roots of alpha^8=16 in K=Q_2(sqrt(2),i). The root filter of #646 extends linearly to every W of degree <=6:
    128 F_W(0)=sum_(alpha^8=16) alpha W(alpha) log_2(1-alpha).
Indeed all alpha have positive 2-valuation, and expansion of log(1-alpha) leaves only degrees i+1+m=8(j+1), m>=1, giving -16^j w_i/(8j+7-i) after dividing by 128. This is exactly r_W(-j). No singular eighth-lane term is introduced.

Write d(alpha)=alpha W(alpha). The two roots 1+-i have log(1-alpha)=0, since the arguments are roots of unity. The remaining six roots are paired. Define five algebraic units at the chosen 2-adic embedding:
    3, 5, u=1+sqrt(2), v=(1+i sqrt(2))/(1-i sqrt(2)),
    w=(2+i)/(2-i).
With L_a=log_2 a, the paired terms give
    128 F_W(0) =
      [d(-sqrt(2))-d(sqrt(2))] L_u
      +[d(i sqrt(2))+d(-i sqrt(2))] L_3/2
      +[d(-i sqrt(2))-d(i sqrt(2))] L_v/2
      +[d(-1+i)+d(-1-i)] L_5/2
      +[d(-1-i)-d(-1+i)] L_w/2.
For the real pair use (1-sqrt(2))(1+sqrt(2))=-1 and log_2(-1)=0. For the other two pairs use their products 3 and 5 and the displayed ratios. Every coefficient is algebraic.

Proof of independence: the p-adic logarithm on units of a finite extension has precisely torsion kernel (raise a unit to a suitable power into a sufficiently small exponential neighborhood). A rational relation among the five logs would therefore, on clearing denominators, yield a multiplicative relation modulo roots of unity. In the global field Q(sqrt(2),i), absolute field norms force the exponents of 3 and 5 to vanish, because u,v,w all have norm of absolute value one. Complex absolute values in the embedding sqrt(2)>0 then force the exponent of u to vanish. The automorphism fixing i and negating sqrt(2) sends v to its inverse, fixes w, and sends roots of unity to roots of unity. Thus a remaining relation would force a power of v^2 to be torsion. But v+v^-1=-2/3, not an algebraic integer, so v is not a root of unity. The same argument w+w^-1=6/5 excludes a nonzero exponent of w. Hence the logs are Q-linearly independent. The classical Baker–Brumer theorem promotes independence to the algebraic coefficients in the display. Reference: Brumer, On the units of algebraic number fields, Mathematika 14 (1967), 121–124; theorem 2.1.1 and unit-log kernel argument in https://ems.press/content/serial-article-files/31139 . The p-adic theorem is imported, not reproved here.

Therefore F_W(0)=0 is equivalent to the five rational root constraints:
    d(sqrt(2))=d(-sqrt(2));
    d(i sqrt(2))=d(-i sqrt(2))=0;
    d(-1+i)=d(-1-i)=0.
The last four equalities force divisibility of W by f2 f4, where f2=t^2+2, f4=t^2+2t+2. With degree <=6, write W=f2 f4 (a+b_1 t+c t^2). The first equality now reduces to a+b_1+2c=0 (substitute t=+-sqrt(2)). Hence the kernel is exactly two-dimensional over Q. The original P=(1-t)f2 f4=4-2t^3-t^4-t^5 and the known null numerator Z=(t^2-4t+2)f2 f4=8-8t-4t^2-8t^3-2t^4-2t^5+t^6 are independent and satisfy the equation. Thus
    ker F_(.) (0) = span_Q(P,Z).                       (BP-1)
The exact rational root-equation matrix is also in receipt.json, with a nonzero five-column minor 16384. This finite matrix is a certificate of the algebra AFTER the transcendence theorem, not a computational proof of p-adic logarithm independence. The argument applies only to the declared regular seven-lane rational grammar.

## BP-03. The scalar parameters select pi's direction, not a typical seed

By #707 PF-01, I(P)=pi/16 and I(Z)=0. Therefore every W in BP-1 has
    W=lambda P+mu Z, I(W)=lambda pi/16.
Conversely #707 PF-02 already established that rational eight-lane weights yielding a rational multiple of pi must lie in span(P,Z); those weights are in the regular seven-lane bank. Together with BP-01/02 this gives the exact equivalence
    continuous zero-seeded binary clock history
      iff backward binary zero anchor
      iff W in span_Q(P,Z)
      iff I(W) in Q*(pi/16)
within the regular seven-lane grammar. The pi period identification comes from the independently known real BBP identity; pi was not inserted into the binary anchor constraint.

On the original four active lanes {1,4,5,6} (indices of denominators, not zero-based polynomial powers), the t^6 coefficient must vanish. Since Z has coefficient 1 there, mu=0. Thus the continuous zero-seeded binary clock selects precisely W=lambda P. Fix the scalar normalization w_0=4 (or mu_1=15 in the offset-power frame of #730) to recover exactly P. Equivalently on the regular seven lanes one may require sum_n |r_W(n)|<infinity: since r_W(n)=W(1)/(8n)+O_W(n^-2), P(1)=0 and Z(1)=-15, this selects mu=0; fix scale again. These are noncircular parameter-rigidity statements for the finite rational grammar, not a proof of normality. For lambda !=0 rational, all endpoints in the selected ray have exactly the SAME base16 normality truth, by rational multiplication invariance. For lambda=0 they are zero and nonnormal.

If weights are allowed arbitrary real values, I(W) is a nonzero real linear functional, so almost all real weight vectors (Lebesgue) yield a normal endpoint by Borel's theorem and Fubini. But the rational weights and the binary-selected line are null sets in that ambient measure, and the binary anchor is not defined for arbitrary real weights. This cannot select pi from an almost-everywhere result. A rational zero seed is not an independently typical seed. In the selected ray, the normality question has not changed.

## BP-04. Why the divergent normalization is not a normality detector

The nonzero Z path is an exact rational zero-seeded BBP-shaped null-period carrier in the common regular seven-lane grammar. Its endpoint is zero (not normal) and its entire binary zero anchor vanishes by BP-1. Its real state equals -T^Z_n and tends to zero, by the genuine Green identity and bounded integrand. In the common-center Taylor expansion around 8n its moments are
    m_k=sum_(i=0)^6 Z_i (7-i)^k.
All m_k are odd for k>=0, because the only odd coefficient of Z is the last, whose offset is 1. The finite Taylor sum k=0..K has unique smallest valuation in the last term, -(K+1)(3+v2(n)), so it diverges in Q_2 as K grows, exactly as the original common-center P jet does. Both the nonnormal null source and the original pi path admit the same kind of divergence certificate. The null source has seven active lanes, not the original four, and we do NOT claim it shares the original isometric clock. It is a valid control against attributing normality to generic normalized-jet divergence plus zero anchoring. For exact original four support, the anchor selects the pi ray rather than providing an example of known opposite normality; its nonzero ray still has open normality truth.

A finite binary observation cannot prove the exact anchor. For any finite precision K, adding a multiple 2^(K+2) of any coefficient-basis mutation preserves F_W(0) mod 2^K, since 4 r_W(t) is integral for integer weights, even when the new weight row is outside the kernel. The finite probe retains these nonkernel aliases. This is distinct from the all-depth rational parameter rigidity above.

**Frontier.** The original scalar differences do encode the selected real period, and the complete binary zero-anchor contract constrains their rational direction. This does not establish that the normalized graph has normal real dynamics at the binary-selected parameters. The missing theorem must use the exact original weights and seed to bound a real selected Weyl average or the existing highest-order residual projection. Refuting an invalid change of representation, proving uniqueness of parameters, proving irrationality, and proving normality are separate verdicts. No source modification, no selected-source cancellation, no base16 normality or RH proof.

