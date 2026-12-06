# Two reflections of the BBP forms and the obstruction at nine

Take $\omega_W=W(t)\,dt/(16-t^8)$ with the actual polynomials $P=4-2t^3-t^4-t^5$ and $Q=4t+2t^2+2t^3-t^6/2$. The exterior reciprocal $I(t)=2/t$ and the interior reflection $R(t)=2(1-t)/(2-t)$ each exchange $\omega_P$ and $\omega_Q$ with a minus sign. The former maps the physical interval outside, and the latter reverses it internally. Their proofs are in [the reciprocal calculation](../interferentia_reciprocal_descent/RECIPROCITY.md) and [RHF-01 in the pinned sister draft](https://github.com/femboy2112/SUCC/blob/809785dd3c1e233861363f582f05b6529670bf47/research/2026-12-06/interferentia_reflected_half_density/REFLECTION.md).

**Q1. The fixed coordinate (paper proof).** Direct composition gives the commuting involutions' product $K=I R=R I=(t-2)/(t-1)$. In $x=t-1$ this is $x\mapsto-1/x$, so the Cayley phase $(1+ix)/(1-ix)$ changes sign. Both one-forms survive this antipodal identification. The quotient coordinate is their source ratio

$$
 s=\frac{x-1/x}{2}=\frac{t(2-t)}{2(1-t)}=\frac{Q(t)}{P(t)}.
$$

Indeed $P=(1-t)(t^2+2)(t^2+2t+2)$ and $Q=t(2-t)(t^2+2)(t^2+2t+2)/2$. The two roots of $x^2-2sx-1=0$ are precisely $x,-1/x$. Thus $\mathbb Q(s)$ is the fixed rational function field of $K$; each of $I,R$ induces $s\mapsto1/s$. The physical interval $0<t<1$ maps increasingly onto $0<s<\infty$. Substitution and differentiation give

$$
 \omega_P=\frac{ds}{4(1+s)(1+s^2)},\qquad \omega_Q=s\omega_P.
$$

In particular reflection interchanges these two oriented forms with a minus sign. Their sum is $ds/[4(1+s^2)]$. Their difference is $\tfrac18 d\log((1+s)^2/(1+s^2))$. The logarithm takes the same value at both endpoints, and the sum integrates to $\pi/8$. This recovers the two genuine periods, each $\pi/16$, from the quotient. This $s$ is an algebraic path coordinate, distinct from a complex Mellin exponent.

**Q2. The nine-filter obstruction equals a measured boundary coefficient (paper proof).** Let $\omega_{W,9}$ retain only the Taylor terms of $\omega_W$ at zero whose denominator address $m$ is divisible by 9 (the monomial is $t^{m-1}dt$). By SL-03, nine restores the chart and sends $z$ to $z^9$ with multiplier $1/9$ at order one. In the physical $t$ coordinate $z=t/\sqrt2$, differentiation gives

$$
 b(t)=t^9/16,\qquad \omega_{W,9}=\tfrac19 b^*\omega_W .
$$

The exterior map commutes with $b$, hence $I^*\omega_{P,9}=-\omega_{Q,9}$. The internal reflection fails the corresponding identity. Write $[\omega]_u$ for the coefficient of $dt$ at $t=u$. Both filtered forms vanish at zero. Their values at $1$ are exactly $B_9^W(0)$ from [the finite boundary calculation](BOUNDARY.md): the differentiated, filtered Taylor terms are $16^{-\lceil m/8\rceil}W_{j(m)}$ there. Since $R(0)=1$ and $R'(0)=-1/2$, one obtains two nonzero rational obstructions,

$$
 [R^*\omega_{P,9}+\omega_{Q,9}]_0=-\tfrac12 B_9^P(0)=-\frac{1920}{245791},\qquad
 [K^*\omega_{P,9}-\omega_{P,9}]_0=\tfrac12 B_9^Q(0)=\frac{124}{245791}.
$$

For the second identity use $K^*=R^* I^*$. These are exact native coefficients: $245791=511\cdot481$, $B_9^P(0)=3840/245791$ and $B_9^Q(0)=248/245791$. Consequently the nine-filtered differential cannot descend to the same $K$ quotient. Its failure even remembers the common arithmetic denominator.

A literal cutoff also changes the geometry. At one octave the form is $(1-t^8/16)\omega_P$. At zero its $K$-pullback minus itself has coefficient $-4$, since $K(0)=2$, $K'(0)=1$ and $[\omega_P]_0=[\omega_P]_2=1/4$. The full pair quotient and the original cutoff computations are therefore distinct observations. The three finite residuals can be verified by direct rational substitution.
