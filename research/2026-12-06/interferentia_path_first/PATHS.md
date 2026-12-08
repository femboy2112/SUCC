# INTERFERENTIA — path-first construction and the exact BBP period quotient

Authorial correction (2026-12-06): the four poles are not an external source fingerprint to be inferred from observations; they encode a particular construction of pi. Expand the actual computation and preserve its lawful path relations. Parent #706 at e4ab55d5d85accaf35fdb86212c702f4fc7ae9db. The complete canonical source and literal zero seed remain untouched.

Prior work: #504 at f3327bdce023fe3f68d4c5431b5a7c2b53dac2ed, #499 at 4ff640637d18b8161599402f7c6ba23388a63652, #500 at bf103c4a25bbd83b6cfbad1dd77895928300ddd9, #637 at 55bcde3d0c5ceb47d50cb499bd39f4a97c96bfc5. Historical angular/radial family, source acceleration and prime-Frobenius projections are inherited; the contribution here is completeness of the finite rational eight-tap period quotient and critical-window path descent, not discovery of BBP or its classical null relation.

## PF-01. Derive the four-pole program from the declared angular path

For a rational polynomial Q(t) of degree at most 7 define

    I(Q)=integral_0^1 Q(t)/(16-t^8) dt,
    r_Q(n)=integral_0^1 t^(8(n-1))Q(t)dt
          =sum_(j=1)^8 Q_(j-1)/(8(n-1)+j),
    U^Q_0=0, U^Q_n=16 U^Q_(n-1)+r_Q(n).

The geometric series converges uniformly on [0,1], so

    I(Q)=sum_(n>=1)16^-n r_Q(n),
    U^Q_n=16^n I(Q)-T^Q_n,
    T^Q_n=integral_0^1 t^(8n)Q(t)/(16-t^8)dt.

The original P=4-2t^3-t^4-t^5 factors as (1-t)(t^2+2)(t^2+2t+2). Put f_1=2-t^2, f_2=2+t^2, f_3=t^2-2t+2, f_4=t^2+2t+2, D=16-t^8=prod f_j. The exact angular/radial decomposition is

    P/D = 1/(4 f_3) + (1/8)(f'_1/f_1-f'_3/f_3).

The angular primitive is (1/4) atan(t-1); the log-ratio endpoint at 0 and 1 is zero. Hence I(P)=pi/16. Conversely clearing denominators of that angular path plus its particular closed radial path gives exactly P and the four computational denominator lanes. If one requires support {0,3,4,5}, cancellation of f_2 f_4, and the specified period, Q=(a+bt) f_2 f_4 forces b=-a (coefficient of t), then a=1 by I(P). This is rigidity inside a declared path grammar, not uniqueness among all possible algorithms computing pi.

Define the classical null numerator

    Z=8-8t-4t^2-8t^3-2t^4-2t^5+t^6,
    Z/D=(1/2)(f'_1/f_1-f'_3/f_3),  I(Z)=0.

Credit the known BBP null relation (the opposite sign in Bailey's compendium), and the angular formula in the classical literature; see references below.

## PF-02. Complete rational eight-lane period quotient (paper proof using Baker)

The four quadratics above are pairwise coprime over Q. Every Q/D in this grammar has a UNIQUE rational partial fraction

    Q/D = sum_(j=1)^4 [A_j f'_j/f_j + B_j/f_j],

A_j,B_j rational, because the numerator for each quadratic is linear and f'_j has nonzero leading coefficient. The exact rational eight-column polynomial basis has determinant -2^25 in ascending monomial order with columns f'_j D/f_j, D/f_j in j order (verified by exact elimination). Evaluating the real primitive with all branches fixed on [0,1] gives

    I(Q)=-(A_1+A_2+A_3+A_4)log 2 + A_2 log 3 + A_4 log 5
       +(B_1/sqrt(2)) log(1+sqrt(2))
       +(B_2/sqrt(2)) atan(1/sqrt(2))
       +B_3 pi/4 + B_4 atan(1/3).

For f_1 use the real atanh integral, f_2 the arctan integral, f_3 the shift t-1, f_4 the shift t+1, with atan2-atan1=atan(1/3).

Prove independence of these seven real periods over the algebraic numbers by applying Baker's classical linear-independence theorem to the following chosen logarithms of algebraic numbers:

    log 2, log 3, log 5, log(1+sqrt(2)),
    i pi, 2i atan(1/sqrt(2)), 2i atan(1/3).

First establish rational linear independence. Clear denominators of a rational relation. Real and imaginary parts separate. Exponentiate the real relation and take absolute norms in Q(sqrt(2)): the unit 1+sqrt(2) has norm -1, so unique prime factorization forces the exponents of 2,3,5 to vanish, then the remaining unit exponent vanishes. For the imaginary relation exponentiate to (-1)^a z^b w^c=1 with

    z=(1+2i sqrt(2))/3,    w=(4+3i)/5.

The automorphism of Q(i,sqrt(2)) fixing i and negating sqrt(2) sends z to z^(-1) and fixes w and -1. Thus z^(2b)=1. The rational value z+z^(-1)=2/3 is not an algebraic integer, so z is not a root of unity; b=0. Then w^(2c)=1, impossible for nonzero c since w+w^(-1)=8/5 is not an algebraic integer. Hence c=0, and the original (not exponentiated) relation forces a=0. Baker's theorem now gives linear independence of 1 and all seven logarithms over the algebraic numbers. Multiplication by the nonzero algebraic factors in the display for I(Q) preserves independence.

Consequences, all in this exact degree-one, base-16, eight-lane RATIONAL grammar:

1. ker I=Q Z: all B_j=0, A_2=A_4=0, A_1=-A_3. Rank of I as a Q-linear map is 7. The classical null relation is complete in this grammar.
2. I(Q)=I(P) iff Q=P+lambda Z for lambda in Q. More generally all pi-multiple paths are in span_Q(P,Z); even if an algebraic multiplier of pi is admitted in the equation, the multiplier must be rational. This follows by independence of the six non-pi periods from pi and 1.
3. If I(Q) is algebraic then I(Q)=0. Thus a nonzero rational endpoint cannot be a nonnormal rival inside this grammar. This is not a normality theorem: irrational transcendental numbers can be nonnormal.
4. Since P(1)=0 and Z(1)=-15, r_(P+lambda Z)(n)=-15 lambda/(8n)+O_lambda(n^-2). The sum of absolute forcing values is finite precisely at lambda=0. The original four-pole program is the UNIQUE summably forced pi/16 path in the entire declared rational eight-lane grammar. The uniqueness along the known family was already in #504; the completeness step is the new synthesis using Baker. The acceleration condition is not a proof of digit statistics.

The complete period quotient does not have the mixed-truth fiber of #706's enlarged moment class at I=pi/16. Every member computes the very same number. There can be no source-exact opposite normality truth inside that fiber.

References: D. H. Bailey, A Compendium of BBP-Type Formulas for Mathematical Constants (2023), https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf (degree-one pi and zero formulas). D. H. Bailey, The BBP Algorithm for Pi (2006), https://davidhbailey.com/dhbpapers/bbp-alg.pdf. D. Barsky, V. Muñoz and R. Pérez-Marco, On the Genesis of BBP Formulas, Acta Arithmetica 198 (2021), https://webusers.imj-prg.fr/~ricardo.perez-marco/publications/articles/BBP28.pdf (classical null relation). Baker 1975 theorem 2.1; statement and historical attribution in https://doi.org/10.1112/blms.12553 (section 4). No world-priority assertion. The qualitative Baker theorem is imported, not independently reproved.
