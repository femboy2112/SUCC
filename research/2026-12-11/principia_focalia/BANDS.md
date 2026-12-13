# Bias forces many separate primitive frequency bands

**IB-1 to IB-3 · PROVED LOCAL, paper deductions.** The premise is a fixed bias on a shell. No such bias or its absence is asserted for π. We use ordinary probability polynomials as test functions on the selected path. There is no randomization of the seed, digits, clocks or phase.

## IB-1 · A finite inverse inequality

Work with $b=16$, $e(t)=e^{2\pi i t}$, $I_B=[B,2B)\cap\mathbb Z$, $z_{n+1}=bz_n\bmod1$. Let $\nu_B$ put mass $1/B$ on each reading $y_n$ with $\|y_n-z_n\|_{\mathbb T}\le\delta_B$. Write $W_B(h)=B^{-1}\sum_{n\in I_B}e(hz_n)$. Fix an integer $h\ge1$ with $b\nmid h$. For integer $d\ge1$ define a bank with **both end digits present**,

$$
\mathcal K_d=\left\{h(1+\epsilon_1 b+\cdots+\epsilon_d b^d):
\epsilon_d=\pm1,\quad\epsilon_i\in\{-1,0,1\}\ (1\le i<d)\right\},
\qquad E_d=\sum_{k\in\mathcal K_d}|\widehat\nu_B(k)|^2 .
$$

There are $2\cdot3^{d-1}$ frequencies, all $h\bmod b$, with absolute values between $(14/15)hb^d$ and $(16/15)hb^d$. Leading digits dominate the sum of smaller digits, even for a difference of two expansions. Different spans are disjoint and no two frequencies in the union are negatives of each other (the constant digit of the sum would be 2).

For $L\ge2$, $0<a<1$, put

$$
\begin{aligned}
R={}&\left(|W_B(h)|-(L-1)/B-a\right)_+^2-(L+1)e^{-a^2L/2}\\
&-\sum_{d=1}^{L-1}(L-d)\frac{2}{L^2}
\left[\frac{2L}{B}+2\pi h\delta_B\frac{b^{d+1}-1}{b-1}\right],\\
\lambda_d={}&\frac{2(aL-2)_+^2}{2L+d-5}\quad(L\ge3).
\end{aligned}
$$

For $L=2$ set $\lambda_1=0$. Then

$$
R\ \le\ \sum_{d=1}^{L-1}\frac{L-d}{L^2}
\min\left(2,\ \sqrt{2 E_d}\ e^{-\lambda_d/2}\right). \tag{1}
$$

The minimum matters. An isolated large band cannot pay for a fixed bias.

### Proof by a bounded test with two marked endpoints

Choose $|\zeta|=1$ with $\Re(\zeta W_B(h))=|W_B(h)|$, using any phase at zero. Write $f(x)=\Re(\zeta e(hx))$. Conditional on $x$, give independent auxiliary signs $X_i\in\{\pm1\}$ means $m_i=f(b^i x)$ for $0\le i<L$. Define
$\phi(s)=(s/L-a)_+^2$ and $F(m)=\mathbb E\phi(\sum X_i)$. This is a multilinear polynomial on the cube. At $x=z_n$, averaging over the actual shell and using Jensen gives the first term of $R$ as a lower bound for the average of $F$. Indeed clock shift $i$ costs at most $2i/B$.

Expand each sign law against the fair sign law as $1+m_i X_i$. The constant and singleton terms together have absolute value at most $(L+1)e^{-a^2L/2}$ since each fair coefficient is bounded by $\Pr(\sum X_i\ge aL)$, using $0\le\phi\le1$ on the support and $\cosh t\le e^{t^2/2}$. Group remaining monomials by the first and last included indices $i,i+d$. This is an identity, with the group equal to

$$
m_i m_{i+d}\, \mathbb E\,q(S),\qquad
q(s)=\frac{\phi(s+2)-2\phi(s)+\phi(s-2)}{4}.
$$

Here $S$ sums the remaining $L-2$ signs. Only the $d-1$ strictly interior signs have the indicated means, all exterior signs are fair. Averaging the two fair endpoints against their product proves the formula. Convexity and the $2/L^2$ Lipschitz constant of $\phi'$ give $0\le q\le2/L^2$, with $q(s)=0$ for $s\le aL-2$.

Let $G_d(x)= f(x)f(b^d x)\mathbb E q(S)$ with the interior means $f(b^r x)$ for $1\le r<d$. The group equals $G_d(z_{n+i})$. Moving its shell back to $n$ costs at most $(2/L^2)2i/B$. The expression on the cube is multilinear and bounded by $2/L^2$, so each single-coordinate slope has absolute value at most $2/L^2$ by comparing endpoints. Replacing $z_n$ by $y_n$ costs at most $(2/L^2)2\pi h\delta_B\sum_{r=0}^d b^r$. This pays the entire error in $R$, even across the circle seam. It avoids transporting exponentially many Fourier coefficients separately.

Use the complex polynomial $P_d(x)=\zeta e(hx) f(b^d x)\mathbb E q(S)$, with $\Re P_d=G_d$. Its spectrum is supported in $\mathcal K_d$. Thus $|\int G_d\,d\nu_B|\le\sqrt{E_d}\,\|P_d\|_{L^2(dx)}$, and the direct bound is $2/L^2$.

For the squared norm, take two independent copies of the signs conditional on the same $x$, then integrate over **Haar for this norm only**. At each interior position the joint sign probabilities are polynomials of degree at most two in $f(b^r x)$. The last factor $f(b^d x)^2$ also has degree two. No nontrivial sum $\sum c_r b^r=0$ with $|c_r|\le2$ is possible. Constant coefficients therefore multiply exactly. The last factor gives $1/2$ and the paired interior signs become independent **across** positions, fair in each copy with cross moment $1/2$ at one position. The exterior signs are independent fair pairs. Consequently

$$
\|P_d\|_2^2=\tfrac12\mathbb E[q(S)q(S')]
\le (2/L^4)\Pr(S+S'\ge2(aL-2)).
$$

A correlated pair has sum moment generating function $1/4+(3/4)\cosh(2t)\le e^{3t^2/2}$. Compare coefficients from order two, equal there, and use the successive ratios $4/[(2n+2)(2n+1)]\le 3/[2(n+1)]$ for $n\ge1$. A fair independent pair contributes at most $e^{t^2}$. The aggregate bound is $\exp((2L+d-5)t^2/2)$, since there are $d-1$ correlated and $L-d-1$ independent pairs. Optimizing the positive exponential bound gives $e^{-\lambda_d}$. Summing over $L-d$ placements finishes (1). The proof uses the same shared $x$ in both copies. Treating their signs as fully independent after integration would overstate the exponent.

## IB-2 · Consequence for the actual four poles

Use the [proof spine](../../../docs/principia/PROOF_SPINE.md) convention $z_n=\{16^n\pi/16\}$, $U_0=0$. For $y_n=\{U_n\}$ take $\delta_B=(8B+1)^{-2}$. For $y_n=v_n$ add $H_B^{-1}$, $H_B=\mathrm{lcm}(3,1,3,5,\ldots,2B-1)$ over odd integers. The spine gives $\log H_B\sim2B$. Assume $|W_B(h)|\ge\eta>0$ along arbitrarily large shells and $L\to\infty$ with $b^L\le B^2$. Fix any $0<a<\eta$. Eventually $R\ge r=(\eta-a)^2/2$, since the transport error is $O_h(L/B+\delta_B b^L/L^2)$ by $\sum_{d=1}^{L-1}(L-d)b^d\le b^L b/(b-1)^2$. Spans with $\sqrt{2 E_d}e^{-\lambda_d/2}<r$ pay at most $r/2$ in total in (1). Each remaining span pays at most $2/L$. Thus on **each** such late shell at least $rL/4$ separate spans obey

$$
E_d\ \ge\ \tfrac12 r^2 \exp(\lambda_d)
\ \ge\ \tfrac12 r^2\exp\big((2/3)a^2 L-O_a(1)\big). \tag{2}
$$

This also holds for an invariant probability with a biased primitive mode, replacing the average by that law and both clock and transport errors by zero. For fixed $\eta$, $a$ can approach $\eta$ after the limits, at a cost in the density constant. At $L=\lfloor2\log_{16}B\rfloor$ the lower power in $B$ can approach $4\eta^2/(3\log16)$. There are fewer than $3^L\le B^{2\log_{16}3}$ frequencies in the whole bank. The diagonal is bounded by $3^L/B=o(1)$ for the selected equal-weight shell. This is a constraint on actual off-diagonal interference, even at this deeper scale.

[The earlier signed-digit argument](../../2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md) forced a combined lower bound with exponent $13\eta^2/24$ per digit for $b^L\le B$. The present bound is per band on a positive proportion of spans, improves the limiting exponent per digit to $2\eta^2/3$, and admits twice the digit depth. [FW-01/02](../../2026-12-07/interferentia_firewall/PRIMITIVE_RESONANCE.md) supplies earlier lag proliferation. Neither argument gives the needed upper bound.

### Two refinements

One can sharpen (1) by replacing $\lambda_d$ with the maximum of itself and $u(aL-2)-(L-2)\log[(1+3\cosh u)/4]$ for any $u>0$. Indeed the independent-pair moment generating function at $u/2$ is $(1+\cosh u)/2\le (1+3\cosh u)/4$. Use the exponential bound before the quadratic relaxation. Thus the same density of spans can be taken with exponent $L I(a)-O_a(1)$ in (2), where

$$
I(a)=\sup_{u>0}\{au-\log[(1+3\cosh u)/4]\},
\qquad e^{u_*}=\frac{a+\sqrt{9-8a^2}}{3(1-a)} .
$$

Differentiate to get $3\sinh u_*=a(1+3\cosh u_*)$. The quadratic bound is strict for $u>0$, giving $I(a)>2a^2/3$ by testing $u=4a/3$. The endpoint limit is $I(1)=\log(8/3)$ by sending $u$ to infinity.

Further, the large energies cannot come solely from characters involving a bounded number of digit positions. Pick $0<\xi<1/2$ so that $H_2(\xi)+\xi\log2<I(a)$, where $H_2$ is binary entropy in nats. The number of choices with at most $\xi L$ nonzero digits beside the constant is at most $\exp[L(H_2(\xi)+\xi\log2)]$ by the binomial bound (weight each subset by its Bernoulli-$\xi$ probability). Each character power is at most one. Removing all of them leaves the exponential lower rate on the same good spans. This is a precise sense in which a bias forces structure through growing orders in a **specified character expansion**. It does not require those orders to be independent physical interactions.

## IB-3 · A sparse test and a failure mode

A sufficient open target on the original raw **or** cofactor orbit is that for each fixed primitive $h>0$, every $\epsilon>0$ and the displayed maximal depth, the fraction of $1\le d<L$ with $E_d>\exp(\epsilon L)$ tends to zero on all dyadic shells. Indeed (2) precludes a surviving fixed primitive mode. A nonprimitive fixed harmonic reduces to one by shifting finitely many completed clocks. Dyadic shell convergence gives normality by [domination and invariance](../../2026-12-07/persistent_mode_boundaries/ARC_DISCREPANCY.md). No upper bound is needed on an exceptional $o(L)$ set of spans. No independence of arithmetic residues is assumed.

The converse at this prescribed growing depth fails for general normal inputs. For example, on sparse disjoint dyadic shells replace the first $\lfloor B/\log B\rfloor$ digits by zeros in a normal stream as in the [earlier obstruction](../../2026-12-07/persistent_mode_boundaries/PRIMITIVE_ENERGY.md). Here is a direct check for these sparse banks. Start with independent uniform digits, use $B_j=2^{2^j}$ for large $j$, and keep the deterministic zero patches. Truncate each phase to $m=\lceil 5\log_b B\rceil$ digits. The resulting phasor error is $O_h(B^{-3})$ throughout the bank. At most $2m$ records cross patch boundaries. Fully patched records contribute one. Fully unpatched records have mean zero since $0<|k|<b^m$ and second moment of the **sum** at most $2mB$ by disjoint-word independence beyond distance $m$. For a deviation $B/(4\log B)$, the union bound costs $O(m\log^2 B\,3^L/B)$, summable over $j$. Hence a realization exists with every bank modulus at least $1/(2\log B)$ eventually along those shells, for $h=1$. The initial independent digits are almost surely normal by the strong law on each disjoint word alignment. Changing a zero density of digits preserves this. Thus a positive fraction of bands can be large on exceptional shells even for a normal stream. At fixed $d$ all the tested coefficients still vanish. This is a comparison input, with no prescription for π.

**Next probe.** Price the actual sum
$\sum_{n,m} e(h(y_n-y_m))\,2\cos(2\pi h b^d(y_n-y_m))\prod_{i=1}^{d-1}(1+2\cos(2\pi h b^i(y_n-y_m))) / B^2$,
which equals $E_d$ by expansion. Enforce the same selected clock pair in every factor. Absolute values, separate phase averaging and removal of the two marked endpoints lose the test. See [the survival law](INTERIOR.md) for an alternative using the same free Hamiltonian as the Green state.
