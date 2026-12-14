# Reading the native grade in the subleading reflection delay

**NS-08–10 · DISCLOSED for the fixed massive radial operator of [NS-01](NATIVE_RETURN_SPECTRUM.md).** The leading return clock can be shared by distinct grades. One more coefficient separates them. This inverse problem uses the high-frequency spectral response to calibrated radial probes. It does not require positive nonrepeating source mass. It requires finer phase information than the limiting energy distribution of NS-05.

Put $T=\log(k/B)$, $L=T+\log 2$, $V_0=B^2 e^{2s}$, $W=V-V_0$, and
$$
A_W=\int_{\mathbb R}(W(s)-1_{s>0})\,ds .
$$
By NS-01 the integrand has exponential tails, as do the first two ordinary derivatives of $W$. Take the phase branch from the exponential comparison, with the Stirling branch for the comparison solution. The result is
$$
\boxed{\begin{aligned}
\delta(k)&=2k(L-1)-\pi/2-\frac{L+A_W+1/6+o(1)}k,\\
\delta'(k)&=2L+\frac{L+A_W-5/6+o(1)}{k^2}.
\end{aligned}}
$$
A small phase residual alone would not justify the second formula. The proof uses a multiplier smooth through the actual turning region.

## NS-08 · Two spatial limits and the phase constant

Use the same normalized real $y=y_\lambda$ for $V_0+\lambda W$ as in NS-02. The estimates below are uniform for $0\le\lambda\le1$. Write $a=1-(V_0+\lambda W)/k^2$, $E=y'^2/k^2+ay^2$ and $J=yy'/k^2$ with primes on spatial functions denoting $s$ derivatives. NS-02–03 apply throughout this interpolation, since the bounds on the differentiated remainder and the positive tail slope are uniform. In particular
$$
\int_0^\infty y^2\,ds=2L+o(1),\qquad
\int g(s)y^2\,ds\to2\int g(s)\,ds
$$
for piecewise continuous exponentially decreasing $g$. For the second assertion use the left Jost expansion on fixed intervals, then bounded $y^2$ up to $T-1$ and bounded total mass beyond. For $g=W'$ the error is $O(1/k)$. Indeed on $s\le T-1$ one has $a\ge 1/2$, $E=4+O(e^{2(s-T)}+k^{-2})$ by integrating $E'=a'y^2$, and $|J|=O(1/k)$. Use $y^2=(E-J')/(2a)$ and integrate the $J'$ term by parts. The $W''$ and $a'$ integrals are bounded. The nonoscillatory error is $O((1+T)/k^2)$ since $W'=O(e^{-2s})$ on the right. The remaining tail is $O(k^{-2})$.

A different limit holds for continuous weights $b(z)$ decaying exponentially up to a polynomial on the left and bounded on the right:
$$
\int b(s-T)y^2\,ds\ \longrightarrow\
2\int_{-\infty}^0\frac{b(z)}{\sqrt{1-e^{2z}}}\,dz .
$$
On compact intervals strictly below zero, apply the NS-03 identities to a smooth test and then approximate continuously. The far left is uniformly small by bounded amplitude. Everything from $T-\epsilon$ to infinity costs $O(\sqrt\epsilon)+o(1)$ by the same turning estimate. Multiplication by $W(s)$ leaves this translated limit unchanged by convergence to one on bounded $z$ intervals.

It follows that $\int W y_\lambda^2=2L+2A_W+o(1)$. Integrating the exact NS-02 interpolation identity gives $\delta-\delta_0=-(L+A_W+o(1))/k$. The $1/(12ik)$ term in [Stirling's series](https://dlmf.nist.gov/5.11) gives $-1/(6k)$ for the phase of the Gamma ratio in $\delta_0$. This proves the first expansion.

## NS-09 · A regular multiplier determines the derivative

Define $a_0=1-e^{2z}$ and
$$
 f(z)=-\frac12\int_0^1\frac{du}{1-a_0(z)u^2}.
$$
It equals $-\operatorname{arctanh}\sqrt{a_0}/(2\sqrt{a_0})$ on the left and its arctangent continuation on the right. It is smooth at $z=0$, with value $-1/2$. Differentiation gives $2a_0 f'+a_0'f=1$. On the left $f=(z-\log 2)/2+O((1+|z|)e^{2z})$, with the error estimate through three derivatives. On the right $f$ and those derivatives are $O(e^{-z})$.

Use $\lambda=1$ and evaluate $f$ at $s-T$. Then
$$
(fE)'=y^2-k^{-2}(2W f'+W'f)y^2+f'J'.
$$
Integrate from $-M$ to infinity and use $J=(y^2)'/(2k^2)$ twice in the last term. At the right endpoint the form norm and decay remove all boundary terms along a common sequence. At the left, $-fE=2M+2L+o(1)$, $f'J=-\sin(-2kM-\delta)/k+o(1)$ and $f''y^2\to0$. Comparing with the NS-03 frequency Wronskian gives the **exact** identity
$$
k^2(\delta'-2L)=I(k)
=\int_{\mathbb R} (2W f'+W' f-f'''/2)y^2\,ds.
$$

We need only prove that $I(k)-L$ has a finite limit. In the first term split $2W f'=W+W(2f'-1)$. The first integral is $2L+2A_W+o(1)$, and the second has a finite translated limit by NS-08. The same argument applies to $f'''$. In $W'f$ replace $f$ by $(s-L)/2$ with $o(1)$ integral error. Up to $T-1$ use dominated convergence against $|W'|$ with bounded amplitude. Beyond it use the bounded tail mass and exponential decay of $W'$. Now $\int s W' y^2$ has a finite limit, and $\int W'y^2=2+O(1/k)$ since $W(+\infty)-W(-\infty)=1$. The contribution is $-L$ plus a convergent term, proving the assertion.

Write $I=L+c+o(1)$. Integrate the derivative of $\delta-2k(L-1)+\pi/2$ **from infinity**, where the difference vanishes by NS-08. This yields $-(L+1+c+o(1))/k$. Matching the proved first expansion forces $c=A_W-5/6$. No differentiation of an asymptotic error was used.

## NS-10 · Exact native inverse and an invisible scale

Let $r=\sqrt{h^2-1/4}$ and $\alpha=\arctan(2r)$. In the notation of NS-01,
$$
\boxed{A_W=1+\mu^2(h-1/2-r\alpha)
 +\frac12\left[\log\frac{2a_+}{h+1/2}-\frac h r\alpha\right].}
$$
Indeed $V=\mu^2 F+m'+m^2$ with $m=R_s/R=(Y-h)/\sqrt D$. Integrate from the horizon to $s=S$ and subtract $B^2 e^{2S}/2+S$. The derivative contributes one in the limit. The two other primitives in $Y$, before subtraction and evaluated from $h$, are
$$
\mu^2\left(\sqrt D-r\arctan(\sqrt D/r)\right),\quad
\tfrac12\left(\operatorname{arcosh}(Y/r)-(h/r)\arctan(\sqrt D/r)\right).
$$
Use $\sqrt{D(h)}=1/2$, $Y-h=a_+e^{2S}+o(1)$ and take the limit.

The leading delay determines $B$ in the chosen frame. The next invariant is
$$
\lim_{k\to\infty}\left[k^2(\delta'-2L)-\log(2k/\mu)+5/6\right]
=1+\mu^2(h-1/2-r\alpha)-\tfrac12\log(h+1/2)-\tfrac h{2r}\alpha .
$$
A shift $s\mapsto s+b$ adds $b$ to $L$ and subtracts $b$ from $A_W$. This invariant survives. It is **strictly decreasing in $h\ge3/2$** for each known $\mu>0$. In fact $(h\alpha/r)'=(2r-\alpha)/(4r^3)>0$ and $(h-1/2-r\alpha)'=1-h\alpha/r-1/(2h)<0$ since $\alpha>1$. Thus calibrated radial reflection alone identifies the native grade. The absolute area scale $\beta$ drops out of the reduced monopole potential at fixed tortoise normalization. The dipole in [UT-03](ENTROPY_TOMOGRAPHY.md) supplies a way to identify it. An unknown frequency calibration or an unconstrained different action is outside this inverse.

**Probe.** [Exact identities and diagnostic](probes/phase_coefficient.py) with [receipt](receipts/phase_coefficient.json). The formula for $A_W$ was derived by integration, with no fitted coefficients. The $k=128$ values of the existing two shooting series approach the same grade-specific constants by phase and by delay. These diagnostics reuse [the same ten shoots](receipts/native_delay.json) and were examined during development. A separate grade tests the prediction on new inputs. They provide finite checks only. A constant mirror fails at leading order. The pure exponential has the correct leading delay but lacks the logarithmic correction. The next operational issue is resolution of a delay effect of order $k^{-2}$ after subtracting the leading clock.
