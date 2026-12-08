# RG-01–03 — Reflection of the common Green germ and the actual boundary spectrum

Parent #756 at 526481f8aa46a13bb89b4f6f3c9de09849ea6ea0; inherited literal four-pole source, zero seed, #756 EG-05–07, #754 DA, #710 SL-05–07. #755 at d89c0444f2d666686fe64390ad4eba1dde02486e is a parallel read-only donor. The author proposes that T_n and -U_n represent opposed sides of a single analytic/causal seam, and that integer phase collapse is RH-shaped. This note gives exact reflection and completion laws while testing the stronger analogy. No claim of RH or of normality.

## RG-01. The literal Laurent boundary and the sign of the exterior history

Let b=16, d=(1,4,5,6), c=8-d, w=(4,-2,-1,-1), P(y)=4-2y^3-y^4-y^5,
    G(y)=yP(y)/(16-y^8)=y(1-y)/[(2-y²)(y²-2y+2)].
Let G_n(y)=y^(8n)G(y). The two real/complex Laurent expansions are
    G_n(y)=sum_(t>=1) b^-t sum_i w_i y^[8(n+t)-c_i],   |y|<sqrt(2),
    G_n(y)=-sum_(j>=0) b^j sum_i w_i y^[8(n-j)-c_i],   |y|>sqrt(2).
Both follow from the very same resolvent denominator, expanded in opposite directions. The exterior minus sign is indispensable. The second converges as an ordinary complex Laurent series in its exterior annulus; at the binary place its separate expansion near y=1 is the coefficientwise EG-06 expansion. Do not identify those two topologies or pretend that a real divergent series at y=1 converges there.

For n>=0 the entire positive-power polynomial part of the exterior Laurent series is
    [G_n]_(>0, exterior) = -sum_(t=1)^n b^(n-t) sum_i w_i y^(8t-c_i).
There is no constant coefficient, since none of the active addresses equals zero. Integrating this finite polynomial against dy/y on (0,1) gives exactly -U_n. The interior expansion's integral on the same real interval is T_n. Indeed
    G_n(y) = b^n G(y) - sum_(t=1)^n b^(n-t) sum_i w_i y^(8t-c_i).
Thus the causal past and future are complementary projections of the one rational resolvent, and their signed integral difference is b^n pi/16. The negative-power exterior part is b^n times the exterior expansion of G. At the binary place its reciprocal evaluation at n=0 vanishes by the inherited source anchor #646, so the full exterior binary reciprocal is -U_n, as in EG-07. This gives a direct algebraic past/future split without an unproved functional equation in the Dirichlet exponent.

## RG-02. Four spectral atoms on a vertical pole line

Write rho=sqrt(2), y=rho z, and H(z)=G(rho z). Put v_d=w_d rho^d/16, zero at the other residues modulo 8. Then
    H(z)=sum_d v_d z^d/(1-z^8).
For |z|<1 the expansion has the nonnegative octave tower; for |z|>1 the opposed tower has its negative sign. As radial Abel boundary distributions on the unit circle, the interior minus exterior boundary equals
    sum_(k in Z) sum_d v_d exp(i(8k+d)theta).
Here the Fourier coefficients are bounded periodic, so these define distributions on smooth circle tests; radial Abel limits follow by dominated summation against rapidly decreasing test Fourier coefficients. For n>0 the same normalized jump for b^-n G_n is multiplied by exp(i8n theta), which is one at every supported atom. Thus the jump is independent of the observation clock n.

Let theta_r=2pi r/8, and normalize delta masses to have total mass one under their measure interpretation (Fourier coefficient of delta_theta is exp(-i k theta)). The jump's Fourier coefficients are v_(k mod8). By finite DFT its signed complex measure is
    J = -(delta_0+delta_pi)/8
        +(1+i)delta_(pi/4)/8+(1-i)delta_(-pi/4)/8.    (RG-1)
Indeed the weights are (1/8)sum_d v_d exp(i d theta_r). The remaining four eighth-root candidates cancel EXACTLY. This is a spectral statement about the original source coefficients, not a Fourier statistic of the selected digit orbit. Its total mass is zero and its weights are not nonnegative probabilities.

Equivalently, with the logarithmic generating coordinate t and H_log(t)=G(exp(t)), the actual poles are precisely
    t=(log 2)/2 + i(theta+2pi k),
    theta in {0,pi,pi/4,-pi/4}, k in Z.
All are simple, because the four distinct denominator roots are ±sqrt(2), 1±i and the numerator vanishes only at 0 and 1. This is a genuine vertical spectral POLE line, with its center fixed by the native ratio 16^(1/8). It is not the Riemann zero line, and t is not the Dirichlet exponent z. The source's rational reflection is
    G(y)+G(2/y)=y/[2(y²-2y+2)].
It follows by direct common-denominator algebra, or partial fractions
    G(y)=1/[2(y²-2)]+1/[2(y²-2y+2)].
Thus t -> log 2 - t reflects across the centered logarithmic coordinate. The sum isolates the symmetric channel; the difference gives the antisymmetric channel. It is an actual involution but not an equation G(y)=G(2/y), nor an RH functional equation in z. The negative Laurent sign, four missing spectral atoms and reflection all come from the original resolvent, not chosen zero positions.

## RG-03. What completion removes, and a hostile result for the naive RH analogy

Use EG-02's entire weighted exponent endpoint X(z)=sum b^-n r_z(n), with X(1)=pi/16. For real z>0 each r_z(n)>0 since the smallest address has weight 4 and the other larger addresses have negative weights totaling -4. For real z<0 all r_z(n)<0. Hence X has precisely one REAL zero, at z=0; the integer evaluations at negative integers are not its zeros. For all real z<=0, a^(-z) log a strictly increases on a>=1, which gives X'(z)>0 by the same signed comparison and locally uniform derivative convergence.

Let D(z)=exp(2pi i X(z))-1. All nonpositive integer values are zeros of D by EG-05. They are simple because D'(-m)=2pi i X'(-m). Thus Gamma(z)D(z) extends to an entire function, with values
    (Gamma D)(-m) = (-1)^m (2pi i/m!) X'(-m).
The poles and residues of Gamma are classical (https://dlmf.nist.gov/5.2). This is an actual pole-zero germ completion, not an inference of a scalar functional equation. It is precisely the differential data lost in the evaluated phase.

Hostile test: the completed function has additional negative-real zeros. For m>=1 the difference X(-m)-X(-m-1) is at least the positive first-octave contribution, greater than one, since a^(m+1)-a^m increases on the positive integer addresses and the subsequent octave differences are positive. In fact the first octave lower bound grows exponentially in m. Strict monotonicity of X on the negative axis therefore gives at least |X(-m-1)-X(-m)|-1 distinct simple phase zeros in each open interval (-m-1,-m). Gamma has no zeros or poles there. No analogue claiming all remaining zeros lie on one vertical line can hold for this naive completion. The typed reflection is in the logarithmic generating coordinate, not in the exponent variable. This rules out an attractive but false transfer from the genuine RH-shaped germ arithmetic.

The actual normality proof still concerns the exponent-one phase; all these analytic identities and the pole line are forcing-level structures. They cannot replace an estimate on selected orbit occupation. No RH claim.

