# Opposite completed spectra with exactly identical raw characters

The [selected-frequency theorem](REAL_FREQUENCIES.md) leaves a specific question: do its common raw characters determine how the *completed* BBP orbit behaves at the same frequency? The following construction answers this on the literal source. It changes the observation frequency, with the path, initial condition and times fixed.

Fix a lag $d\ge1$; use $V_n=U_{n+d}-U_n$ and $z_n=16^n x$, where $x=(16^d-1)\pi/16$. Let $E_B$ clear every raw return in $B\le n<2B$ and $H_B$ be the scalar constructed above. Every positive integer $L=H_B+m E_B$ induces **exactly the same raw characters**, point by point:
$$ e(j L V_n)=e(j H_B V_n)\quad(j\in\mathbb Z). $$
There are lifts $L_0,L_1$ in this one residue class with opposite completed outcomes on these very clocks. Both have $\log L_i=O_d(B)$ and may be found using certified finite evaluations of the four BBP taps.

## Construction and height

Set $\delta_B=16^{-2B}B^{-3}$. Given any real target $y\bmod1$, find $0\le m$ so $\|(H_B+m E_B)x-y\|<\delta_B$. Irrationality gives density. An exponential bound on the multiplier uses the [irrationality exponent bound for π](https://doi.org/10.2140/moscow.2020.9.407) already imported by [AT-03](../../2026-12-06/interferentia_additive_tacks/ADDITIVE_TACKS.md). Since this bound is strictly less than 8 and $x$ is a fixed nonzero rational multiple of $\pi$, $\|s x\|\ge c_d s^{-7}$ for all positive integers $s$ after reducing the constant for small denominators. Take the first convergent $a/q$ of $E_Bx$ whose denominator exceeds $4/\delta_B$. If its predecessor has denominator $q_-$, then $q_-\le 4/\delta_B$ and
$$
 c_d(E_Bq_-)^{-7}\le\|q_- E_Bx\|<1/q.
$$
Thus $q=O_d((E_B/\delta_B)^7)$. The rational grid $ma/q\bmod1$, $0\le m<q$, is equally spaced and $mE_Bx$ lies within $1/q$ of the corresponding point by the convergent bound. One such $m$ puts $H_Bx+mE_Bx$ within $3/(2q)<\delta_B/2$ of $y$. Because $\log E_B=O(B)$ and $\log(1/\delta_B)=O(B)$, the stated height follows.

For the rational targets used below this is a finite source algorithm. Refine a rational BBP partial sum and its positive geometric error until the needed continued-fraction prefix is stable, use the inverse of $a\bmod q$ to find the nearest grid point, and certify the displayed target inequality with the original endpoint enclosure. Rational endpoints arbitrarily close to the irrational rotation eventually share its finite convergent prefix; the strict margin ensures termination. Generating these offsets explicitly spends real information about $\pi$.

## Two responses of the same physical path

For $y=0$, the resulting $L_0$ satisfies
$$ |e(jL_0 z_n)-1|\le 2\pi |j|B^{-3} $$
at every shell clock. For the second target take $y=1/5^k$ with $k=\lfloor(2/3)\log_5 B\rfloor$. Then $e(jL_1 z_n)$ differs from $e(j16^n/5^k)$ by at most the same amount. The powers of 16 modulo $5^k$ run through all units congruent to 1 modulo 5, in a cycle of length $P=5^{k-1}\asymp B^{2/3}$: this follows from the binomial valuation of $(1+15)^{5^r}-1$. Each cycle is one translated additive grid for these characters. Consequently, for $0<|j|<P$,
$$
 \left| B^{-1}\sum_{n=B}^{2B-1} e(jL_1 z_n)\right|\le P/B + 2\pi|j| B^{-3}.
$$
On fixed arithmetic address classes the same estimate holds with the appropriate fixed period and sample-count constants. At $\theta=2/11$, every $1\le |j|\le c B^{6/11}$ for sufficiently small fixed $c$ simultaneously has raw mean $O(B^{-3/11})$ at **both** lifts. The completed mean is $O(B^{-1/3})$ at the second lift and $1+O(|j| B^{-3})$ at the first, as a complex number.

This exhibits a failure of an inference on the authentic four-tap source, with all raw observations identical at each physical clock. The two constructed responses witness failure of identification inside one specified frequency fiber. Other targets, including rational periodic responses with different empirical laws, are also available. Nothing selects a desired fixed nonzero integer Fourier mode as the shell grows. The dense-rotation part works for any irrational endpoint, and the stated height uses the Diophantine input about $\pi$.

[Exact finite lift and opposed-response checks](frequency_lift_probe.py)
