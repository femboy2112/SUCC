# TACK — logarithmic derivative, rational normalization and source-anchor transport

Parent #712, exact 809785dd3c1e233861363f582f05b6529670bf47. Authorial direction: a tack placed in a stretching band should fix and quantize the retained geometry. Make the tack an exact rational successor observation rather than a physical claim. Inherit RHF-01–05 (reflected forms, auxiliary zero theorem and log derivative), RHF-07/08 (fixed-q hybrid), #709 CC-03/05 (cofactor), #710 SL-03 (decimation). No changes to authentic four-pole P, literal zero seed, prior files or canonical implementation. Classical log derivative and polynomial operator algebra used below; no scholarly priority assertion.

## TA-01 — One rational event fixes the lost scale

Notation: P,Q,A=P+Q,Y=P-Q as in #712; both period integrals I(P)=I(Q)=pi/16; I(Y)=0. Put w=2-t, x=w/sqrt2, y=log x, L=log2/2, c=sqrt2 cosh y, h=sqrt2 sinh y. In increasing y orientation the densities of A and Y are
    a(y)=1/[4(c-1)],
    d(y)=h/[4(2-c)(c-1)].
Use centered Mellin fields Ahat(lambda)=int_-L^L exp(lambda y)a(y)dy, F(lambda)=int exp(lambda y)d(y)dy. F is odd and F'(0)>0 by the positive odd-kernel formula in RHF-03. The normalized field f=F/F'(0) has f'(0)=1. The exact meromorphic logarithmic derivative L_F=F'/F determines f uniquely: for real lambda>0,
    f(lambda)=lambda exp(int_0^lambda [L_F(u)-1/u]du).
The integrand extends at zero, and F is positive on the positive real axis. This suffices to identify the entire normalized field by analytic continuation. Alternatively the inherited RHF-05 canonical product gives the same f. This is full exact spectral information, not a finite table of approximations or a claim of stable continuation from noisy values.

Let E act by unit shift of lambda and T=2I-sqrt2 E. Multiplication by t=2-sqrt2 exp(y) is represented by T. For each W=P,Q,Y put What(lambda)=int_0^1 x(t)^lambda omega_W(t). The original zero-seeded recurrence gives the exact Green identity
    U_n^W=16^n What(0)-(T^(8n) What)(0).
In particular Delta_n=U_n^P-U_n^Q=U_n^Y=-(T^(8n)F)(0). The first actual source event is
    U_1^P=47/15, U_1^Q=65/21, Delta_1=4/105.
Define b_n=-(T^(8n)f)(0). Then b_1=Delta_1/F'(0)>0, and
    F'(0)=(4/105)/b_1,
    Delta_n=(4/105)b_n/b_1.                             (TA-1)
This is an exact spectral-to-arithmetic normalization. It does not identify the ordinary scalar zero with a nonzero object: the retained radial germ and its first successor event are essential. No nontrivial Riemann-zeta zeros are used. The auxiliary spectral zeros in RHF-05 are consequences of the source, not external input to the proof of that theorem.

## TA-02 — Quantization by the actual complementary lattice

Let Lp,Lq be the odd lane envelopes at clock n from #709, G=gcd(Lp,Lq), Aex=Lp/G, Bex=Lq/G, Lunion=G Aex Bex. Keep the literal exact Delta_n from TA-1. Its denominator divides Lunion, so R_n=Lunion Delta_n is an integer. The actual coset anchor is
    alpha_n = [R_n Bex^(-1)]_(Aex) / Lp,                (TA-2)
where [ ] denotes least nonnegative residue; use zero when Aex=1. Inverse exists since gcd(Aex,Bex)=1. This is precisely CC-05, not a new stochastic selection: all admissible x in the P lattice compatible with the Q lattice and Delta_n are alpha_n+k/G mod 1. Proof: write x=a/Lp, x-Delta_n=b/Lq modulo one; Bex a-Aex b=R_n mod Lunion, hence a=[R_n Bex^-1] mod Aex. There are exactly G options. The spacing 1/G is determined by the retained boundary constraints; the selected k must still obey the actual source history. Equation TA-1 determines the anchor via TA-2 without giving the actual selected k by a new estimate.

If a real approximation Delta_tilde has |Delta_tilde-Delta_n|<1/(2 Lunion), nearest-integer rounding of Lunion Delta_tilde recovers R_n exactly, and hence the anchor. A real tolerance that is merely small on the scale 1/G need not suffice. The integer rounding condition is a sufficient finite certificate; the unknown error must actually be bounded. No proof of uniform distribution follows from the lattice spacing.

## TA-03 — Recover the angular field from the radial field, with paid boundary

In addition to C=(E+E^-1)/sqrt2, introduce H=(E-E^-1)/sqrt2. These commute and C^2-H^2=2I. J0(lambda)=int_-L^L exp(lambda y)dy as in RHF-04. The literal two densities obey the pointwise identities
    (c-1)a=1/4,
    h a=(2-c)d.
Thus
    (C-I) Ahat=J0/4,
    H Ahat=(2I-C)F.                                     (TA-3)
Use (C+I)(C-I)-H^2=I to eliminate Ahat from the right sides. The full angular field is
    Ahat=(C+I)J0/4-H(2I-C)F.                            (TA-4)
In particular, from J0(0)=log2 and J0(1)=1/sqrt2,
    pi/8=Ahat(0)=(1+log2)/4-2sqrt2 F(1)+F(2).           (TA-5)
This normalization uses no pi value as an input beyond the source identity of P,Q; the dyadic interval width and the actual relation between the two densities are used explicitly. Equation TA-4 recovers What for P,Q as (Ahat+-F)/2. TA-1 therefore reconstructs all exact source states from the full radial log derivative, one rational calibration, the true mixed-kernel relation and the elementary J0. Given a fixed q from RHF-07, the angular divisor prefix and rational arctangent correction are computed using the authentic forcing or recovered coefficient path, and the exact three-chart difference and anchor of RHF-08 follow. No complexity or asymptotic saving is asserted.

The mixed relation is indispensable, not a general identity of arbitrary reflected carriers. HOSTILE.md exhibits normal/nonnormal pairs with the same entire radial log derivative and every desired finite original history if that relation is dropped. Even when the exact source has been identified, the asymptotic normality target is a separate question.

## TA-04 — The actual shift algebra annihilates homogeneous stretch

The radial shift law in RHF-04 is
    K F=(H/4)J0, K=(2I-C)(C-I).
Define f1(t)=2-t^2, f2(t)=2+t^2, f3(t)=t^2-2t+2, f4(t)=t^2+2t+2. Their product is 16-t^8. Direct substitution of T=2I-sqrt2 E gives
    f1(T)=2sqrt2 E(2I-C),
    f3(T)=2sqrt2 E(C-I),
    16I-T^8=8 E^2 f2(T) f4(T) K.                        (TA-6)
The factor is the original denominator, not a postulated annihilator. Therefore the spectral shift forcing reduces to elementary dyadic moments:
    (16I-T^8) What_P
        =E^2 f2(T) f4(T)(2I-C+H)J0,
    (16I-T^8) What_Q
        =E^2 f2(T) f4(T)(2I-C-H)J0.                   (TA-7)
For example, (16I-T^8)Ahat=2 E^2 f2(T)f4(T)(2I-C)J0 by TA-3 and (16I-T^8)F=2 E^2 f2(T)f4(T)H J0, giving TA-7 by addition/subtraction.

In w coordinates, define J(k)=int_1^2 w^(k-1)dw, which equals (2^k-1)/k for integer k!=0 and log2 at zero. T multiplies by 2-w. The multipliers on the dyadic density dw/w in TA-7 are the rational polynomials
    Bp(w)=w(w-1) f2(2-w) f4(2-w),
    Bq(w)=(w^2/2)(2-w) f2(2-w) f4(2-w).
Then, for every n>=1,
    r_P(n)=int_1^2 (2-w)^(8(n-1)) Bp(w) dw/w,
    r_Q(n)=int_1^2 (2-w)^(8(n-1)) Bq(w) dw/w.
Both polynomials have zero constant coefficient; every moment needed is rational and the log2 contribution cancels exactly. Change variables t=2-w to recover the original P and Q tap polynomials (for Q use Q=(2-t)t f2(t)f4(t)/2). No spectral zero positions or normalization constant needed in this route.

More precisely, any homogeneous difference R of two solutions to K F=(H/4)J0 satisfies (16I-T^8)R=0. Therefore T^(8n)R=16^n R, and the finite zero-seeded state functional 16^n R(0)-(T^(8n)R)(0) annihilates it. If R(0)=0 as for two odd radial fields, even the raw null-tail extraction annihilates it. The reconstructed angular difference -H(2I-C)R is also annihilated, since all these operators commute. At integer samples, the four characteristic roots of K (after multiplying by a shift to clear Laurent denominators) are exp(+-i pi/4), sqrt2+-1. For each r, (2-sqrt2 r)^8=16. This explains the exact cancellation of all four discrete homogeneous modes. Full entire solutions may include further periodic dependence; the operator identity still holds, and the integer-root statement is explicitly about sampled sequences. A missing boundary J0 does not describe the actual source.

This is a sharp epistemic distinction: TA-1 gives a full log-derivative reconstruction, but TA-6/7 show why the finite state functional also factors through the inhomogeneous source boundary alone. The spectral proof of the auxiliary field's zero line does not by itself produce a new bound on the selected numerator; the forcing recurrence already fixes the finite states. Do not mistake a faithful diagram for additional independent arithmetic evidence.

## TA-05 — Explicit rational sample recursion (exact checkable form)

Use B(k)=2^(k/2) F(k), i.e. the w-moments of d, and similarly for Ahat and J0. Then C maps a sample sequence at k to B(k+1)/2+B(k-1), H to B(k+1)/2-B(k-1). Odd reflection gives B(0)=0, B(-k)=-2^-k B(k). Clearing w^2 in the radial equation yields for integer k
    B(k+4)=6 B(k+3)-12 B(k+2)+12 B(k+1)-4 B(k)
                  +J(k+1)-J(k+3)/2.
In particular B(3)=6 B(2)-10 B(1)+log2-3/4.
Keep B(1), B(2), log2 as formal independent symbols. TA-4 gives the full A sample sequence, then P,Q. For any n the binomial moment functional in w is
    (T^(8n) What)(0)=sum_(k=0)^(8n) binom(8n,k) 2^(8n-k)(-1)^k What_w(k).
TA-6/7 prove algebraically that the two unknown B values and log2 cancel from the selected rational state formula. The exact finite probe verifies this separately at n<=24 and checks the dyadic boundary forcing directly at n<=48.

Status TA-01–05: paper deductions under the exact stated path grammar, inherited #712 source identities and zero-seed recurrence; finite exact calibration in receipt.json. The normality-sufficient all-shell HARMONICA gate remains OPEN. Precision and countermodels are in HOSTILE.md.
