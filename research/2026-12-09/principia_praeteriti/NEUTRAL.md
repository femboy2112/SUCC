# PT-03/04 — two chiral rails, a common neutral solution, and the quadratic zero

## Definitions and inherited real pulse law

Use the original g_+(n)=g(n) from RAIL.md and define the rational companion
    g_-(n)=-60/(8n-6)-30/(8n-5)-30/(8n-4)+15/[2(8n-1)].
This is NOT a replacement source for pi. It is the second actual prime-pulse coefficient family recovered in read-only #808 NO-02 at b035aa621c39b68854cebb95d3ddadc4c7febda5 from #804 PO-02. Define both zero-root rational recurrences R_n^eta=bR_(n-1)^eta+g_eta(n) for integer n with R_0^eta=0, eta in {+,-}, and alpha_n^eta=b^-n R_n^eta. Positive n and eta=+ is the literal source; negative n or eta=- is a declared extension/companion. All expressions below are exact in their specified field.

The prior positive complete-block law gives alpha_K^eta as the pulse sum for 8K multiples at primes in the corresponding mod-four class. For clarity recover the opposite real limits directly:
    f_+(t)=15(4-2t^3-t^4-t^5)/(16-t^8),
    f_-(t)=15(-8t-4t^2-4t^3+t^6)/[2(16-t^8)].
Integrating the finite geometric series on [0,1] gives
    alpha_K^eta=int_0^1 [1-(t^8/b)^K] f_eta(t) dt.
The rational identities, by direct multiplication, are
    f_++f_-=Lambda'(t), Lambda(t)=(15/4)log((2-t^2)/(t^2-2t+2)),
    f_+-f_-=15/[2((t-1)^2+1)].
The endpoints Lambda(0)=Lambda(1)=0, and Lambda>0 inside. The integrals therefore give beta_+=beta=15pi/16, beta_-=-beta. Moreover
    alpha_K^++alpha_K^-=8K b^-K int_0^1 t^(8K-1)Lambda(t)dt>0.
These real identities are inherited from #808, not claimed as new. Below is the new bilateral 2-adic companion and neutral result.

## PT-03. Companion reverse zero and the two-place neutral bridge (paper proof)

The canceled companion rational form is
    g_-(x)=-15(480x^3-628x^2+229x-16)/
             [(2x-1)(4x-3)(8x-5)(8x-1)].
Both g_+ and g_- lie in the restricted power series algebra Z_2<x> (coefficients tending to zero 2-adically): each denominator factor is odd constant plus even slope, and has geometric inverse with integral coefficients. Each function reduces to x mod 2 in this algebra. The maps are isometries: a restricted integral series congruent to x mod 2 has divided difference 1 mod 2, since divided differences of monomials have integral coefficients and convergent limits. Consequently
    F_eta(x)=sum_(j>=0)b^j g_eta(x-j)
converges in Z_2<x>, satisfies the shifted recurrence, and is an isometry by its reduction modulo 2. Translation by an integer preserves the restricted integral algebra and convergence. Historical F_+(0)=0 is known; prove companion F_-(0)=0 by the full signed pole identity.

Let A(t)=1-2t+2t^2, B(t)=1-2t^2, and define the reversed numerators for -g_eta(-j) by the exact denominator expansion
    P_+(t)=60t^6-30t^3-15t^2-15t,
    P_-(t)=15/2-30t^4-30t^3-60t^5.
Their termwise power-series antiderivatives satisfy
    int_0^1 P_eta(t)/(1-bt^8) dt = -F_eta(0).
Here integration means evaluation of the unique analytic power-series primitive vanishing at zero (not Haar/Volkenborn integration); these series have radius sqrt(2)>1 in |2|_2=1/2 even after dividing coefficients by integer powers. Direct polynomial multiplication gives
    P_+/(1-bt^8)=-(15/2)[t/A+t/B],
    P_-/(1-bt^8)=-(15/2)[(t-1)/A+t/B].                  (PT-REV)
In the finite extension Q_2(i,sqrt(2)), A=(1-(1+i)t)(1-(1-i)t), B=(1-sqrt(2)t)(1+sqrt(2)t). All these slopes have absolute value <1. Thus primitives of A'/A and B'/B are convergent logarithms; at t=1 their values are log(-i)+log(i)=0 and log(-1)=0, respectively. The convergent primitive of 1/A is [log(1-(1-i)t)-log(1-(1+i)t)]/(2i), also zero at 1 because the arguments are i and -i. Since t/A=A'/(4A)+1/(2A), (t-1)/A=A'/(4A)-1/(2A), and t/B=-B'/(4B), both integrals PT-REV vanish exactly. The familiar log of a root of unity is zero here by multiplicativity of the convergent log on the open unit ball about 1 (or the formal product identity evaluated on that ball). Hence F_-(0)=F_+(0)=0. Uniqueness of recurrence in Q_2, including inverse steps, gives F_eta(n)=R_n^eta for every integer n. In particular
    v2(R_n^eta)=v2(n),   v2(alpha_n^eta)=v2(n)-4n (n!=0).

On the real integer line both g_eta are bounded: g_+(n)>0 for all integer n; g_-(n)>0 for n<=0 and <0 for n>=1 (its numerator polynomial after the shift n=1+x has positive coefficients 480,812,413,65). The denominator factors have fixed common sign on each of these integer regions, with their product positive. Therefore both backward zero-root rails are negative at n<0, while the forward plus rail is positive and forward minus rail negative. The real signed-neutral rail
    D_n=R_n^++R_n^-
has zero seed, is bounded in Q_2 at all clocks, and is also the bounded REAL advanced solution of L_b D=g_++g_-: its scaled real forward limit is zero, so its real mismatch vanishes. Uniqueness of either bounded inverse from PT-02 proves the assertion on the full bilateral line, including negative n.

More generally for fixed rational coefficients a,c the unique bounded-2-adic bilateral solution for a g_++c g_- has zero root and real forward mismatch b^n(a-c)beta. It is bounded in both places iff a=c. The neutral direction is thus the exact one-dimensional common bounded direction in this two-family span, not a general claim of a physical vacuum. There is a real tail law: g_+(n)=O(n^-2), g_-(n)=-225/(16n)+O(n^-2) at both ends. From
    D_n=-sum_(j>=1)b^-j (g_+(n+j)+g_-(n+j))
one obtains lim_(n->+/-infinity) n D_n=15/16. Split the sum at |n|/2: on the near part |n(g_++g_-)(n+j)| is uniformly bounded and for fixed j tends to -225/16; on the remaining part the bounded source makes the total O(|n|b^(-|n|/2)). Then sum b^-j=1/15. Thus the neutral rail is rational, bounded in the real and 2-adic places, sign-oriented at both ends, and has a specified nonzero real first tail coefficient. This compares mathematical evaluations, not physical negative energy.

## PT-04. The exact quadratic neutral zero (paper proof)

Let F_D=F_++F_-. We already proved F_D(0)=0. The derivative of this particular source combination vanishes EXACTLY as well, not only to finite accuracy.

Let J(t) be the primitive of (P_++P_-)/(1-bt^8) with J(0)=0. Adding PT-REV gives
    J(t)=(15/4)[log B(t)-log A(t)].
The differentiated rational forcing inserts the factor -8/(8j+a) relative to the negative-rail coefficients -g_eta(-j) for a positive offset a. Termwise differentiation in the restricted series algebra, followed by termwise integration of J(t)/t, gives
    F_D'(0)=-8 int_0^1 J(t)/t dt
           =-30[-Li_2(sqrt(2))-Li_2(-sqrt(2))
                  +Li_2(1+i)+Li_2(1-i)].               (PT-DILOG)
The derivative and both primitives converge on a disk of radius >1 in the t variable. Define Li_2(z)=sum_(m>=1)z^m/m^2 for |z|_2<1 in the specified finite extension. No analytic continuation outside that disk or archimedean branch convention is needed. The formal identities
    Li_2(z)+Li_2(-z)=Li_2(z^2)/2,
    Li_2(z)+Li_2(z/(z-1))=-(1/2)log^2(1-z)
hold on that disk: the first by even terms, the second by differentiating both sides using Li_2'(z)=-log(1-z)/z and evaluating at zero. This is a single analytic power-series identity, not an inference that a locally constant p-adic function is globally constant. Since 2/(2-1)=2, log(1-2)=log(-1)=0, Li_2(2)=0. Since (1+i)/i=1-i and log(-i)=0, Li_2(1+i)+Li_2(1-i)=0. The first identity at sqrt(2) then kills the remaining pair. Therefore PT-DILOG is zero.

To establish the EXACT order and all-depth valuation, not merely a first-derivative zero, combine the two rational sources:
    g_++g_-=-60 P(x)/D(x),
    P(x)=30720x^6-93952x^5+111840x^4-65764x^3+19857x^2-2848x+144,
    D(x)=(2x-1)(4x-3)(4x-1)(8x-7)(8x-5)(8x-3)(8x-1).
Direct polynomial multiplication verifies this identity. The polynomial P reduces to x^2 mod 2 and D to 1. Thus (g_++g_-)/4 is an element of Z_2<x> reducing to x^2; the j>=1 terms in F_D/4 are divisible by 16 in the same algebra. The constant and linear coefficients of F_D/4 vanish by PT-03 and PT-DILOG. Consequently
    F_D(x)=4 x^2 U(x), U in Z_2<x>, U=1 mod 2.
The analytic unit U is invertible in the restricted algebra and is an odd 2-adic unit at every x in Z_2. Therefore for every x!=0,
    v2(F_+(x)+F_-(x))=2+2v2(x),
    v2(F_+(x)-F_-(x))=1+v2(x).
The second statement follows by writing 2F_+-F_D and comparing unequal valuations, using the isometry and F_+(0)=0. At x=0 both sums vanish (v2(0)=infinity). In particular F_-'(0)=-F_+'(0), with the latter a unit, so the antisymmetric first-order coefficient survives even when the common neutral value and its first derivative are zero. This is a precise analogue of a retained oriented germ, not an identification with physical spin or a proof that information is universally conserved.

Crucible: zero boundary alone does not yield PT-04. Add the forcing mutation 4[x-b(x-1)] to the neutral source, whose stationary correction is 4x and whose root remains zero. At any x with v2(x)>0 the new valuation is 2+v2(x), not 2+2v2(x). This mutant is outside the fixed four-pole family and is a logical counterexample to deducing the quadratic law just from zero-root regularity. The native signed combination, not generic causality or a statistical prior, supplies the derivative identity. The exact probe verifies 96 derivative congruences and 102 signed valuation cases each, including v2(x)=128, plus zero-preserving mutations. The paper identity establishes the all-depth claim; finite replays only corroborate it.

A useful research direction is to transport this actual two-place neutral/antisymmetric splitting into the late-clock complementary winding. PRIMES.md proves an exact prime-folding result and an early-frame signed bound. Neither the quadratic zero nor the bounded neutral rail alone estimates real-circle normality.
