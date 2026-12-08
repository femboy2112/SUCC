# What the two conductors let an observer recover

Use the angular channel $A=P+Q$ from [SL-02 and SL-06](../interferentia_sparse_lane_gamma/THEOREMS.md). The radial weight is $z$ and $s$ is the exponent in $m^{-s}$. The three variables used here are $s$, $u=-\log z$, and the Cayley coordinate $x$. Substitutions relating two of them will be explicit.

## Reflected angular data separate the two primitive characters

**Paper theorem.** Write $L_d(s)=L(s,\chi_d)$ for the primitive real odd characters of discriminants $d=-8,-4$, and put
$$
 \Lambda_d(s)=(|d|/\pi)^{(s+1)/2}\Gamma((s+1)/2)L_d(s).
$$
Both functions are entire and satisfy $\Lambda_d(1-s)=\Lambda_d(s)$. These are the classical primitive functional equations with root numbers $+1$. On the boundary $z=1$, SL-06 gives $F_A(s,1)=4\sqrt2L_{-8}(s)+8\,2^{-s}L_{-4}(s)$. Putting its two terms over the same Gamma factor yields
$$
 H(s)=\frac{(8/\pi)^{(s+1)/2}\Gamma((s+1)/2)}{4\sqrt2} F_A(s,1)
     =\Lambda_{-8}(s)+c(s)\Lambda_{-4}(s),\qquad c(s)=2^{1-s/2}.
$$
Define the continuation of the left side at apparent poles by the entire right side. For $D(s)=c(s)-c(1-s)$, reflection and subtraction now give the two identities
$$
 H(s)-H(1-s)=D(s)\Lambda_{-4}(s),\qquad
 c(s)H(1-s)-c(1-s)H(s)=D(s)\Lambda_{-8}(s).
$$
Thus two values of the *same angular observable* determine both components whenever $D(s)\ne0$. The exceptional points are precisely $s_k=1/2+2\pi i k/\log 2$, $k\in\mathbb Z$. There the two value equations coincide. Since $D'(s_k)=-(\log 2)c(s_k)\ne0$, the first derivative of their difference gives the missing component.
$$
 \Lambda_{-4}(s_k)= -\frac{H'(s_k)+H'(1-s_k)}{(\log 2)c(s_k)},\qquad
 \Lambda_{-8}(s_k)=H(s_k)-c(s_k)\Lambda_{-4}(s_k).
$$
At $s_0=1/2$ only one value and its first derivative are required. A mutation replacing both conductors by 8 sets the relative conductor factor incorrectly and changes the reflected readout. Declaring the two coefficients equal for all $s$ would erase the determinant.

**Oriented quarter turn.** On $s=1/2+i\tau$, the completed components are real by reflection and conjugation. With $c_0=2^{3/4}$, $\theta=\tau\log 2/2$, one obtains
$$
 H(1/2+i\tau)=\Lambda_{-8}(s)+c_0 e^{-i\theta}\Lambda_{-4}(s).
$$
Away from the exceptional grid, $H(s)=0$ holds on this line exactly when both completed components vanish. This equivalence requires no information about the existence of common zeros. At $\tau=\pi/\log 2$, the real and imaginary parts read out the two components directly as $\Lambda_{-8}$ and $-c_0\Lambda_{-4}$. After absorbing $c_0$ into the second unknown, the two reflected rows are $(1,e^{-i\theta})$ and $(1,e^{i\theta})$. The squared singular values of the observation matrix are $2\pm2|\cos\theta|$, so each odd quarter turn has condition number one.

This relative conductor phase is the rational Cayley chart $C(x)=(1+ix)/(1-ix)$ at $x=-\tan(\theta/2)$, with the continuous projective value at infinity. At zero both orientations have value 1. Their first derivatives in $x$ are $+2i$ and $-2i$. This realizes the oriented zero germ of SL-07 in the coefficient of the actual reflected angular field. The Gamma factor is common to the two odd characters. The relative rotation above comes from their conductors and the dyadic coefficient. If an order $w=s+2$ is explicitly chosen, the same line reads $\Re w=5/2$. In the original Dirichlet exponent, $D(5/2)=2^{-1/4}-2^{7/4}\ne0$.

## The parity values reconstruct the genuine weighted endpoint

**Paper theorem.** Let $f(u)=F_A(1,e^{-u})$ for real $u>0$. Set $u_*=\log\sqrt2$, the source radius $z=1/\sqrt2$. Direct differentiation of the absolutely convergent series and summation over the eight original addresses give
$$
 K(u)=-f'(u)=4\sqrt2\frac{\cosh u}{\cosh 2u}+\frac{4}{\cosh 2u}
       =\frac4{\sqrt2\cosh u-1}.
$$
Indeed the odd coefficients have generating function $4\sqrt2\,z(1+z^2)/(1+z^4)$, and the even ones contribute $8z^2/(1+z^4)$. The apparent poles where $\sqrt2\cosh u=-1$ cancel. The surviving nearest poles are at $u=\pm i\pi/4$, both simple. On the real line put $v=(\sqrt2+1)\tanh(u/2)$. Elementary integration yields
$$
 \int_0^u K(y)\,dy=8\arctan v.
$$
At $+\infty$, $f(u)\to0$, and $\arctan(\sqrt2+1)=3\pi/8$, so $f(0)=3\pi$ in its continuation. At $u_*$, $v=\sqrt2-1=\tan(\pi/8)$, giving $f(u_*)=2\pi=F_P(1,1/\sqrt2)+F_Q(1,1/\sqrt2)$. Thus $C(v)^2=i$ at the actual BBP radius. Evenness of $K$ gives the local continuation $f(u)+f(-u)=6\pi$. At negative real $u$, this equation uses continuation of the germ.

The Taylor coefficient of $u^n$ in $K$ is $(-1)^nF_A(-n,1)/n!$. To check the continuation rigorously, sum the eight terms $v_A(j)e^{-ju}/(1-e^{-8u})$, expand by the Bernoulli-polynomial generating function, and use
$$
 F_A(-n,1)=-\frac{8^n}{n+1}\sum_{j=1}^8 v_A(j)B_{n+1}(j/8).
$$
The residue term vanishes since $\sum v_A(j)=0$. Equivalently this is the classical Hurwitz special value applied to the periodic sequence. The odd derivatives vanish by evenness. As $0<u_*<\pi/4$, integration of the convergent even Taylor series gives a source-specific equality
$$
 \boxed{\displaystyle \pi=\sum_{k=0}^{\infty}
 F_A(-2k,1)\frac{(\log\sqrt2)^{2k+1}}{(2k+1)!}.}
$$
The first coefficient is $4(\sqrt2+1)$. This identity transports the angular negative-order data from the character boundary to the BBP radial point at order one. It also shows which variable controls convergence. For $u_*<R<\pi/4$, let $M_R=4/(\sqrt2\cos R-1)$. On $|u|=R$, $\Re\cosh u\ge\cos R$, so $|K(u)|\le M_R$. Cauchy's coefficient bound and a geometric series give the explicit error after terms $k=0,\ldots,N$.
$$
 \left|\pi-\sum_{k=0}^N F_A(-2k,1)\frac{u_*^{2k+1}}{(2k+1)!}\right|
 \le \frac{M_Ru_*}{2N+3}
       \frac{(u_*/R)^{2N+2}}{1-(u_*/R)^2}.
$$

## Resolution cost at the zero-seeded clock

Put $a=\pi/4$, $r=u_*/a<1$, and write $S_K$ for the partial sum through index $K$. The nearest poles of the kernel have residues $-4i$ at $ia$ and $4i$ at $-ia$. Subtracting $8a/(a^2+u^2)$ removes both. The remainder is analytic for $|u|<7a$, so its integrated Taylor tail is $O_R((u_*/R)^{2K+2})$ for any fixed $a<R<7a$. The explicit pole pair integrates to $8\arctan r$. Its signed Taylor remainder is $8(-1)^{K+1}\int_0^r t^{2K+2}/(1+t^2)\,dt$. Rescale $t=rv$ and use $(2K+3)v^{2K+2}dv\Rightarrow\delta_1$ to get

$$\pi-S_K\sim\frac{8(-1)^{K+1}r^{2K+3}}{(2K+3)(1+r^2)}.$$

For $K=K(N)\to\infty$, the raw endpoint error $16^{N-1}|\pi-S_K|$ tends to zero precisely when $2K\log(1/r)+\log K-N\log16\to+\infty$. The leading linear cost is about $1.69454N$ in the truncation index. For resolution $1/H_N$, put an additional $-\log H_N$ on the left of that criterion to obtain little-oh of the resolution. This is the cost of this particular angular Taylor reconstruction in the real lift. The actual selected state additionally has the finite correction calculated in D3 of [DESCENT.md](DESCENT.md). Reduction modulo one could make individual errors small by accident.

**Boundary and falsification.** Substituting the wrong orientation conjugates the quarter-turn readout. A different real radius generally changes the period increment $8\arctan v$. The angular endpoint and its source coefficients are independent of the initial state chosen for the forced digit recurrence. A chronological, seed-sensitive estimate would have to distinguish that state in addition to satisfying the identities here. No conclusion about nontrivial zero locations or base-16 normality follows. Run `python gamma_probe.py` from this directory with Python and mpmath installed. The probe builds the coefficients from rational Bernoulli polynomials and the hyperbolic kernel, then compares the reflected experiment against the original eight-address Hurwitz sum. The coefficient checks use exact arithmetic. The complex-value and truncation checks use 65 decimal digits and serve as numerical regression checks.

Classical references include the [primitive Dirichlet functional equation, NIST DLMF §25.15](https://dlmf.nist.gov/25.15#E5), [Hurwitz negative-integer values, §25.11](https://dlmf.nist.gov/25.11#E14), [Bernoulli generating function, §24.2](https://dlmf.nist.gov/24.2#E3). The original oriented Cayley chart and signed Gamma mixed derivative are in SL-07 of the linked parent.
