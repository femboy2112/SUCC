# The affine delay tail remembers the clock at second order

## NS-06 · Sharp tail of the limiting law — DISCLOSED assuming NS-04–05

The limiting return packet has a power tail multiplied by a logarithm. For every **fixed finite** aperture parameter $c$, even $c=0$, its unnormalized leading coefficient is the same. The constant beside the logarithm records the centering of the marked cells. This is a statement about the limit in [NS-04–05](NATIVE_RETURN_SPECTRUM.md), taken **before** the large-cut limit. A small error in the original energy norm need not control far tails at each finite regulator.

Keep all NS notation, especially the physical source measure $\mathcal M$, wall constant $B$, $s=s(z)$, $J=ds/dz$ and momentum multiplier $P=P(s)$. Set

$$
\lambda=\tfrac B2 u^{1/(2\kappa_H)},\qquad
a(z)=J e^{s/2},\qquad
D(c)=c\frac{e^{-c}(1-e^{-c})}{1+e^{-c}} .
$$

For $u\to\infty$ the limiting affine coordinate $U=e^{\kappa_H(2\log(2|\xi|/B)-s)}$ satisfies

$$
\boxed{
\mathcal M\{U>u\}=
\frac{2W_E}{\pi\lambda}
\int_{1/2}^1 P^2 e^{-s/2}
\left[\log(\lambda a(z))+\gamma+1-D(c)\right] dz
+o_c(\lambda^{-1}).
}
$$

For the delayed Hawking-weighted flux multiply by $\beta_H/4$. For a probability distribution divide the displayed tail by $\mathcal M(1)$ when positive. **The probability normalization depends on $c$.** At $c=\infty$ the limiting measure vanishes and the expansion does not apply.

### Proof

Use the unitary Fourier convention of NS-04. For the full unit interval define

$$
W_0(R)=\int_{|\eta|>R}|\widehat{1_{[0,1]}}(\eta)|^2d\eta
=\frac2\pi\int_R^\infty \frac{1-\cos x}{x^2}dx .
$$

At $c=0$ the clock-averaged conditional tail at fixed $z$ is exactly

$$
F(L)=\int_0^\infty e^{-t}W_0(Le^{-t})dt
=\frac{1}{L}\int_0^L W_0(R)dR,\qquad L=\lambda a(z),
$$

since $U>u$ iff $|\xi|>\lambda e^{s/2}$. Interchanging positive integrals gives

$$
F(L)=\frac{2}{\pi L}\left[
\int_0^L\frac{1-\cos x}{x}dx+
L\int_L^\infty\frac{1-\cos x}{x^2}dx\right]
=\frac{2}{\pi L}(\log L+\gamma+1+O(L^{-1})).
$$

Use [DLMF 6.2.11–13](https://dlmf.nist.gov/6.2#E13) for the cosine integral identity and integrate by parts for the two oscillatory remainders. The Euler constant here comes from the rectangular clock cell.

For $0<c<\infty$ write $q=e^{-c}$, $l_j=(1-q)q^j$ and $I_j=[1-q^j,1-q^{j+1}]$. Before subtracting the cell mean, the orthogonal components $1_{I_j}$ have total tail $\sum_j l_j W_0(l_jR)$. Their average at the physical threshold $R=Le^{-t}/(1-q)$ is **exactly the same function** $F(L)$ for every $L>0$. Indeed

$$
\int_0^c\frac{e^{-t}}{1-q}\sum_{j\ge0} l_j W_0(Le^{-(t+cj)})dt
=\sum_{j\ge0}\int_{cj}^{c(j+1)} e^{-v} W_0(Le^{-v})dv .
$$

This step depends on the matched geometric widths and clock. It is a single partition of a common integral.

Now center each component by subtracting $l_j1_{[0,1]}$ as in NS-04. The tail correction at threshold $R$ is

$$
\left(\sum_j l_j^2\right) W_0(R)
-2\sum_j l_j \operatorname{Re}\int_{|\eta|>R}\widehat{1_{I_j}}\overline{\widehat{1_{[0,1]}}}\,d\eta .
$$

For a fixed interval $I_j$, the integral times $R$ tends to the signed count of shared endpoints divided by $\pi$. Expand each interval transform as the difference of endpoint exponentials divided by $i\eta\sqrt{2\pi}$. Equal endpoints give $1/(\pi R)$ with their orientation product. Distinct endpoints give $O_j(R^{-2})$ by integration by parts. Only $I_0$ touches the left edge and no fixed $I_j$ touches the right. The scaled cross integral is bounded uniformly by $4/\pi$ from the same transform, so dominated convergence with the weights $l_j$ is valid even at the accumulating right edge. The net correction is therefore

$$
\frac{2}{\pi R}\left[\frac{1-q}{1+q}-(1-q)+o_c(1)\right].
$$

Averaging $1/R$ with the physical clock yields $c/L$ exactly. This gives $-2D(c)/(\pi L)+o_c(L^{-1})$. On the right collar $a(z)$ has positive infimum. Near $X=0$ it grows as a positive constant times $X^{-1+1/(2\kappa_H)}$, and $P^2J$ vanishes linearly. Hence the remainder estimate is uniform once $L\ge\lambda\inf a$ and $P^2J(1+|\log a|)/a$ is integrable. Multiply by $W_E P^2J$ and integrate to conclude.

### Consequences and controls

Under positive loading, the positive $p$-moment of the limiting affine law is finite exactly for $p<1/(2\kappa_H)$, by the layer-cake integral. Thus the shape for [FW-06](GRAVITATIONAL_FLYWHEEL.md) is tight in the translated log clock even though the affine first moment fails. In the variable $x=\log U$, the upper tail is asymptotic to a positive multiple of $x e^{-x/(2\kappa_H)}$.

Dropping centering preserves the leading tail and fails the constant term for every $0<c<\infty$. Swapping the first two physical intervals while retaining each width and weight also preserves the uncentered identity, but replaces the shared left endpoint weight $l_0$ by $l_1$. Thus testing the exponent alone cannot authenticate the spatial order. Conversely the constant term alone cannot recover the full arrangement, since exchanges wholly in the interior preserve all shared outer endpoints. The next quantitative question is a uniform joint regulator and aperture estimate. No such double-limit exchange or nonzero escape mass is inferred.

[Finite checks](probes/return_tail.py) and [receipt](receipts/return_tail.json) exercise the exact clock substitution, centering and permutation controls. They do not certify the continuum asymptotics.

## NS-07 · A uniform change of tail coefficient — DISCLOSED for the family of limiting profiles

The fixed-$c$ constant in NS-06 cannot be used without checking the order of limits. In fact define $h_c(r)=\min(r,2(r-c)_+)$ for $r>0$. Uniformly over **all** $c\ge0$ as $\lambda\to\infty$,

$$
\mathcal M_c\{U>u\}
=\frac{2W_E}{\pi\lambda}\,h_c(\log\lambda)
\int_{1/2}^1 P^2e^{-s/2} dz + O(\lambda^{-1}).
$$

Here the subscript only makes explicit the NS-04 profile parameter. If $c/\log\lambda\to a$, the leading coefficient relative to the fixed-aperture leading term under positive loading is one up to $a=1/2$, then $2(1-a)$ for $1/2<a<1$, then zero. A zero leading coefficient does not resolve smaller tail scales. This is uniformity **within the family of limiting laws**. No estimate here identifies the corresponding joint scaling of the original finite profiles.

**Proof.** Work first at fixed $z$ and $L=\lambda a(z)>2$. Let

$$
K(y)=\int_1^\infty \cos(yv)v^{-2}dv,\qquad
|K(y)|\le\min(1,2/y),\qquad 1-K(y)=O(y)\quad(y\downarrow0).
$$

Integrate by parts for the large argument bound and split at $1/y$ for the small argument one. Each endpoint pair at distance $d$ contributes $K(dR)/(\pi R)$ with its orientation. Thus the centering correction above equals $2/(\pi R)$ times

$$
D_R= \left(\sum l_j^2\right)(1-K(R))-
\sum_{j\ge0} b_j\left[K((1-q^j)R)-K(q^jR)\right],
$$

where $b_0=1-q$, $b_j=l_j-l_{j-1}=-(1-q)^2q^{j-1}$ for $j\ge1$. This follows by grouping adjacent endpoints. Absolute summability permits the grouping. In particular $D_R=O(1)$ uniformly. For $c\le\log 2$ its clock average after multiplying by $2/(\pi R)$ is $O(1/L)$, as needed. The zero case is NS-06's $F$.

Suppose $q\le1/2$. For $R\ge1$ retain the first interior endpoint, whose distance to the right edge is $q$. The total absolute weight from $j\ge2$ is at most $q$, the nonzero left distances are at least $1/2$, and $\sum l_j^2-b_0=O(q)$. Hence

$$
D_R=-K(qR)+O(q+1/R)
$$

with an absolute implied constant. Restrict the clock integral to $0<t<m=\min(c,\log L)$. Any omitted clock tail contributes $O(1/L)$ because both Fourier energies are bounded by one by Plancherel. On this interval $R\ge1$ and $d\nu_c/R=dt/L$. Both $qm$ and $\int_0^m dt/R$ are bounded. Thus the correction to $F(L)$ is

$$
-\frac{2}{\pi L}\int_0^m K\left(\frac{qL}{1-q}e^{-t}\right)dt+O(L^{-1}).
$$

The displayed bounds on $K$ make its difference from $1_{y<1}$ integrable in $dy/y$. Replacing it by that step costs $O(1)$ inside the integral. Replacing $\log(qL/(1-q))$ by $\log L-c$ shifts the step by at most $\log 2$. The resulting interval length is $[m-(\log L-c)_+]_+$. Subtracting it from $\log L$ gives $h_c(\log L)$ in all three regimes. Finally $h_c$ is uniformly 2-Lipschitz, so replacing $\log L$ by $\log\lambda$ costs at most $2|\log a(z)|$ inside the bracket. Integrability from NS-06 proves the uniform result.

This transition comes from an interior endpoint unresolved from the right edge on part of the clock. Discarding centering would leave $F(L)$ for every $c$ and miss the transition entirely. The next discriminator is a regulator-uniform Jost and cell approximation with error asymptotically smaller than the tested tail itself.
