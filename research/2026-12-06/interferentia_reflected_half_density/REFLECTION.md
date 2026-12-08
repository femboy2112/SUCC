# RHF-01–05: reflected source, half-density, and logarithmic derivative

Authorial direction (2026-12-06): repeatedly equate and cancel the genuine BBP computational forms; test the suspected 1/2 and 2+1/2 centers, and the recognition of a logarithmic derivative. Pinned parent #710 at 0100f326f081a580890dac1f583115f59f086078. Inherit #707 PF-01, #709 CC-01/02 and #710 SL-02/03/07. This is a NEW reflected-source Mellin field, not the Riemann zeta function, the prior arrival-energy resolvent, or a claim about any nontrivial zeta zeros.

## RHF-01 — solve the source equality

Set P=4-2t^3-t^4-t^5, Q=4t+2t^2+2t^3-t^6/2, A=P+Q, Y=P-Q, D=16-t^8 and omega_W=W(t)dt/D. From PF-01,
    omega_P=(1/4)d theta+(1/8)d log G,
    omega_Q=(1/4)d theta-(1/8)d log G,
    theta=atan(t-1), G=(2-t^2)/(t^2-2t+2).
Clearing denominators in G(t)=G(u) gives 2(t-u)(tu-2t-2u+2)=0. The nonidentity branch is R(t)=2-2/(2-t). It is an involution exchanging 0 and 1, with fixed point 2-sqrt2 in [0,1]. Its representing matrix squares to 2I and has determinant -2. Set w=2-t, x=w/sqrt2, y=log x, L=log(2)/2. Then R acts by w->2/w, x->1/x, y->-y. The endpoints in y are L,-L.
The angle satisfies theta(R(t))+theta(t)=-pi/4 (differentiate or use arctan addition and the endpoints). G is invariant. Thus R*omega_P=-omega_Q and R*omega_Q=-omega_P as oriented one-forms. The positive measures exchange after accounting for the reversed direction. The entire source forms, not merely the completed periods, are related. This is not an involution of chronological integer clocks. It does not commute with the q=3 radial decimation t->-t^3/2: at t=1 the two compositions give 6/5 and 0.

## RHF-02 — why the half-coordinate appears

Let p_W be the ordinary density of the pushforward measure on x in [1/sqrt2,sqrt2]. Then p_Q(x)=x^-2 p_P(1/x). Define f_W(x)=sqrt(x)p_W(x) and
    M_W(s)=int_0^1 x(t)^(s-1/2) omega_W(t)=int x^(s-1) f_W(x)dx.
These functions are entire by compact support away from zero. On L2(dx) the unitary inversion is U f(x)=x^-1 f(1/x), U^2=I; change variables to verify, and a pure real power x^a multiplier is isometric on all test functions iff a=-1. Thus f_Q=U f_P and the usual Mellin transform (DLMF 1.14.32) gives M_P(s)=M_Q(1-s). Both equal pi/16 at s=1/2. D_c(s)=M_P(s)-M_Q(s) is odd about 1/2. The half-center is natural in this declared representation, not independent of spectral coordinate conventions.
The actual absolute Jacobian J(t)=|R'(t)|=2/(2-t)^2=x^-2 supplies a further explicitly weighted observer M_W^J(s)=int x^(s-1/2) J omega_W=M_W(s-2). Therefore M_P^J(s)=M_Q^J(5-s), with common value pi/16 at 5/2. This is a paid change of observation weight, not a claim that the original time source has spectral center 5/2. The pullback already accounts for its own Jacobian.

## RHF-03 — zero exclusion by the actual radial logarithm

Set lambda=s-1/2, c=sqrt2 cosh y, h=sqrt2 sinh y and
    ell(y)=log G(t(y))=log[(2-c)/(c-1)].
It is even, positive in the interior and zero at both endpoints. Put g=-ell'. On [0,L],
    g=h[(2-c)^-1+(c-1)^-1],
    g'=(2c-2)/(2-c)^2+(2-c)/(c-1)^2>0,
    g(0)=0, g(L)=2.
Here sqrt2<=c<=3/2. The formula follows using c'=h,h'=c,c^2-h^2=2. Because omega_Y=(1/4)d log G and the original y path runs backwards,
    D_c(1/2+lambda)=(1/2)int_0^L g(y)sinh(lambda y)dy
                   =(lambda/4)int_-L^L ell(y)e^(lambda y)dy.
The second formula follows by integration by parts; the center is a simple zero with derivative int ell/4>0.
Write B(lambda)=2 D_c(1/2+lambda). Integration by parts gives
    lambda B(lambda)=g(L)cosh(lambda L)-int_0^L g'(y)cosh(lambda y)dy.
For Re lambda=sigma!=0 use the elliptical norm
    ||z||^2=(Re z/cosh(|sigma|L))^2+(Im z/sinh(|sigma|L))^2.
The endpoint cosh(lambda L) has norm 1; cosh(lambda y) has norm <1 for every y<L because both amplitude ratios are strictly less than 1. The nonnegative continuous measure g'(y)dy has mass g(L) and no endpoint atom. Its integral has norm strictly <g(L), excluding equality. All zeros of D_c therefore lie on Re s=1/2, and those of D_c(s-2) on Re s=5/2.
For the zero count define E_v(lambda)=g(L)cosh(lambda L)-v int_0^L g'(y)cosh(lambda y)dy for v in [0,1]. The same ellipse proof excludes off-axis zeros for every v. At lambda=i k pi/L, k>=1, the sign of E_v is (-1)^k, since the integral of cos against g' is strictly smaller in absolute value than g(L). For each k>=1 take the rectangle with Im lambda=k pi/L,(k+1)pi/L and Re lambda=+-epsilon for any epsilon>0. No boundary zero throughout the homotopy. At v=0 there is exactly one zero inside, simple; the argument principle preserves the count with multiplicity through v=1. For 0<tau<=pi/L the sine integrand g(y)sin(tau y) is positive in the interior, so B(i tau)!=0. Oddness supplies the negative ordinates. Thus all zeros are simple, with exactly one positive ordinate tau_k in (k pi/L,(k+1)pi/L) for k>=1, plus the center.
This is a direct increasing-kernel sine-transform proof (related to classical Polya theorems); no sampled zero positions are inputs. The monotonicity is load-bearing: the positive atomic kernel sinh(lambda L/2)+(1/4)sinh(lambda L) has off-axis zeros, since cosh(lambda L/2)=-2. Symmetry and positive measure alone do not suffice. No claim about the zeros of zeta or pi normality.

## RHF-04 — the exact logarithmic differential and the finite spectral shift laws

The author's latest correction is literally realized. Since dt=-w dy, omega_A=(1/2)d theta and d theta/dy=-1/[2(c-1)], we have
    -4(c-1) omega_A=dy=dx/x.
Its integral on the original oriented path is -log 2. This is not the assertion that the unmodified omega_P equals dx/x: a particular source-derived rational multiplier and sum of charts are necessary.
Use centered notation Ahat(lambda)=M_P(1/2+lambda)+M_Q(1/2+lambda), Yhat(lambda)=D_c(1/2+lambda), J0(lambda)=int_-L^L e^(lambda y)dy=2 sinh(lambda L)/lambda (removable at 0). The positive-orientation densities in increasing y are
    a(y)=1/[4(c-1)], d(y)=g(y)/4.
Multiplying by c-1 and by (2-c)(c-1), respectively, clears their exact denominators. For the shift operator E f(lambda)=f(lambda+1), define C=(E+E^-1)/sqrt2. Then
    (C-I) Ahat=J0/4,
    (2I-C)(C-I) Yhat=(sqrt2/8)(J0(lambda+1)-J0(lambda-1)).
The second follows from h=(e^y-e^-y)/sqrt2. Equivalently the operator there is -(E^2+E^-2)/2+3(E+E^-1)/sqrt2-3I. Every shift retains its boundary forcing; setting J0 to zero is false. These are exact inhomogeneous spectral difference equations, not proof of a solution's original digit statistics. Since c lies in [sqrt2,3/2], multiplying the kernels by these denominators is invertible on the actual interval. The common source geometry reduces to the elementary dyadic logarithmic unit J0. This is the precise 'scenic route' to the logarithmic derivative.

## RHF-05 — logarithmic derivative in the spectral field itself

Let F(lambda)=Yhat(lambda), and C0=F'(0)>0. The compact integral gives an entire function of exponential type at most L; the zero count above implies order one, with sum tau_k^-2 finite. Classical Hadamard factorization (paired canonical factors, see https://mathworld.wolfram.com/HadamardFactorizationTheorem.html) and oddness yield
    F(lambda)=C0 lambda prod_(k>=1)(1+lambda^2/tau_k^2).
Indeed the residual exponential polynomial has degree at most 1; parity removes its linear coefficient, and the derivative at zero fixes the constant. Products and logarithmic derivatives converge locally uniformly away from the zeros, by tau_k~k pi/L. Hence
    F'/F=1/lambda+sum_(k>=1)[1/(lambda-i tau_k)+1/(lambda+i tau_k)].
In Re lambda>0 every real part in this expression is strictly positive. The real part is negative in Re lambda<0, by reflection. The first spectral sum rule is sum tau_k^-2 = F'''(0)/(6F'(0)) = int y^2 ell(y)dy/[2 int ell(y)dy]. More generally [F'/F-1/lambda]/(2lambda)=sum 1/(lambda^2+tau_k^2), a Stieltjes transform in lambda^2 with positive atomic measure. This is a source-derived all-zero and logarithmic-derivative certificate for the AUXILIARY radial field only. It is not a source-first Weil positivity certificate or an equality to xi'/xi. The causal linkage to the selected orbit remains unproved.
