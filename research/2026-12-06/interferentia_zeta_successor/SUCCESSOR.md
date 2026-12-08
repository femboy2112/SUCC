# INTERFERENTIA ZETA — successor primitives and additive convolution

Authorial hypothesis (2026-12-06): the negative spectral evaluation of zeta and the harmonic successor differential may represent two ways of accumulating the same discrete successor geometry, with the natural-number sum interpreted as a "pancake convolution." Parent #704 at 70fe8ff904d95a7ab2b4fbf7d0986c813450bcac; preserve all actual BBP and zero-seed contracts. Develop a precise classical realization, not an assertion that a divergent series is an ordinary finite sum.

## ZS-01 — The common discrete antiderivative (classical, DISCLOSED)

For a>0 and complex s, the Hurwitz recurrence is

    zeta(s,a)-zeta(s,a+1)=a^(-s).

It follows first for Re s>1 by subtracting the convergent series and then by continuation. Both poles at s=1 cancel; the difference is entire in s. More generally, with integer c>=0,

    Z(s;a,c)=sum_(j=0)^(c-1) (a+j)^(-s)
             =zeta(s,a)-zeta(s,a+c).

This is an exact finite successor primitive. At s=-1 it is ac+c(c-1)/2; s=0 gives c; s=1 gives psi(a+c)-psi(a); s=2 gives the reciprocal-square sum. The negative and positive spectral exponents are different weights on the same declared successor coordinate, NOT identical differentials. The continuum derivative (log x)'=1/x is replaced by the right-endpoint unit weight on integers, not by an equality log(x+1)-log x=1/(x+1).

The harmonic normalization h_N-log N->gamma is the standard origin convention. Specifically, summing the signed error log((n+1)/n)-1/(n+1) for n=1,...,N-1 gives log N-h_N+1->1-gamma; do not silently ignore the initial h_1. The Euler constant also equals the finite part at the pole zeta(s)=1/(s-1)+gamma+O(s-1). Classical references: NIST DLMF https://dlmf.nist.gov/25.11.E3, https://dlmf.nist.gov/25.11.E4, https://dlmf.nist.gov/25.2.E4, https://dlmf.nist.gov/5.4.E14.

## ZS-02 — What the pancake convolution counts (classical, DISCLOSED)

On nonnegative integer indices let u_n=1. Under ADDITIVE Cauchy convolution, (u*u)_n=n+1; a third factor gives binomial(n+2,2). Equivalently sum_(k=1)^N k=N(N+1)/2 counts positive ordered pairs (i,j) with i+j<=N+1. This is cumulative multiplicity of successive additions. It is not Dirichlet convolution: the latter gives divisor counts (1*1)(n)=d(n), not n.

The associated heat trace is

    sum_(n>=1) n exp(-nt)
       = -d/dt [1/(exp(t)-1)]
       = exp(-t)/(1-exp(-t))^2
       = t^(-2)-1/12+t^2/240+O(t^4), t down to 0.

Mellin transformation gives Gamma(s) zeta(s-1) for Re s>2; integrate term by term there. Thus the weighted trace comes from a unit counting trace by a derivative in its declared heat coordinate. Its finite part after subtracting t^(-2) is zeta(-1)=-1/12, also obtained from the Bernoulli special value. This is a regulated finite residual, not the ordinary sum of positive integers. In fact a sharp partial-sum cutoff N(N+1)/2 has constant term zero after subtracting the whole polynomial; the normalization matters. Do not confuse regularization with a finite measurement or infer a zeta-zero statement from it.

Classical sources: DLMF https://dlmf.nist.gov/25.5.E1 and https://dlmf.nist.gov/25.11.E14 (Bernoulli evaluation). The displayed Taylor coefficients follow by differentiation of the elementary expansion of 1/(exp(t)-1); verified independently with symbolic series in the local runtime. The source-specific consequences and the HARMONICA boundary instrument are separate in BBP.md and RESOLVENT.md.
