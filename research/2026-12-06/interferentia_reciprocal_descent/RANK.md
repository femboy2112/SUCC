# Two independent periods per ternary level

Fix the original eight taps, the radius $\rho=2^{-1/2}$ and the literal zero seed. Write $C_q(W)$ for the completed order-one sum restricted to addresses divisible by $q$, as in [D1](DESCENT.md). A new period here means linear independence relative to specified earlier periods. The claim concerns this construction and carries no priority assertion.

## Every finite depth has full linear rank

**Theorem R1.** For each integer $E\ge1$, the following $2E+2$ real numbers are linearly independent over the algebraic numbers:

$$1,\quad \pi,\quad C_{3^e}(P),\quad C_{3^e}(Q)\qquad(1\le e\le E).$$

Read the last two entries as a pair for each $e$. The common level-zero endpoint contributes just $\pi$. Finite rational BBP prefixes have a different rank from their limiting constants. Linear independence is the precise claim here.

**Proof.** At level $e$ set $q=3^e$, $r=q/3$, $d=2^{(q-1)/2}$, $\epsilon=(-1)^e$, and write

$$M_e=2^q-1,\quad D_e=2^q+1-2\epsilon d,\quad a_e=2d-\epsilon,\quad R_e=M_e/D_e,\quad z_e=(a_e+i)/(a_e-i).$$

Here $a_e^2+1=2D_e$. For $\theta_e=\arctan(1/a_e)$ take the real log of $R_e$ and the branch $\log z_e=2i\theta_e$. By D1,

$$C_q(P)=(4\theta_e+2\log R_e)/q,\qquad C_q(Q)=(4\theta_e-2\log R_e)/q.$$

1. **A new prime in the real logarithm.** Put $X=2^r$. The factor $M_e/(X-1)=X^2+X+1>1$ is coprime to $X-1$, since their gcd divides $3$ and $X\equiv2\pmod3$. Each prime divisor of that factor has exact multiplicative order $q$ for 2. It divides no earlier $M_j$. Each $D_j$ divides $4^{3^j}+1$ because its product with $2^{3^j}+1+2(-1)^j2^{(3^j-1)/2}$ is $4^{3^j}+1$. Every odd prime divisor of this product has order divisible by 4. The chosen prime therefore occurs in the numerator of $R_e$ and in no denominator at any level.
2. **A new Gaussian valuation in the angle.** Write $Y=4^r$. The factors $Y+1$ and $Y^2-Y+1$ of $4^q+1$ are coprime since their gcd divides 3 and $Y+1\equiv2\pmod3$. We have $D_e>Y+1$. For $e=1$ this reads $13>5$. For $r\ge3$, $2^{3r}-2^{(3r+1)/2}\ge2^{3r-1}>2^{2r}$. Since $D_e$ divides the full product, it has a prime divisor $p$ in the second factor and outside the first. The order of 2 modulo $p$ divides $4q$ and does not divide $2q$. It must be $4\cdot3^j$ with $j\le e$, and $j<e$ would give $4^r=-1\pmod p$. Thus the order is exactly $4q$. This excludes $p$ from every earlier $D_j$. Because $a_e^2\equiv-1\pmod p$, the prime of $\mathbb Z[i]$ specified by $i\mapsto-a_e\pmod p$ divides $a_e+i$ and leaves $a_e-i$ a unit locally. The corresponding valuation of $z_e$ is positive and all earlier $z_j$ have valuation zero there.
3. **Use the two primes in their proper spaces.** In a rational relation amongst $i\pi,\log z_e,\log R_e$, the real and imaginary terms separate. Clear denominators and exponentiate the real relation. The new numerator prime at the highest occupied level forces its coefficient to vanish. Descend. In the imaginary relation the Gaussian valuation gives the same descending argument, with $-1=\exp(i\pi)$ a unit. Returning to the original additive relation forces the remaining coefficient of $i\pi$ to vanish. These logarithms are rationally linearly independent. Baker's linear-independence theorem adjoins $1$ and upgrades the coefficient field to $\overline{\mathbb Q}$. The displayed two-by-two change of coordinates is invertible over that field at every level. This proves R1. The same rank is retained by taking consecutive valuation differences *and retaining the last divisible endpoint* (an invertible triangular change).

At $q=3$ the two prime witnesses are $7,13$. At $q=9$ they are $73,37$ even though the denominator $481=13\cdot37$ reuses the previous $13$. Searching for completely coprime periods would incorrectly discard that second layer. See §4, theorem (4.1) of [David Masser, Alan Baker, FRS](https://doi.org/10.1112/blms.12553) for the classical logarithm theorem and its hypotheses. The new ingredient relative to the fixed eight-tap rank calculation in [PF-02](../interferentia_path_first/PATHS.md) is the pair of primitive-order divisors at **every** ternary level.

## A bound on quiet intervals of the selected clock

**Theorem R2.** Write $V_E=(\pi,C_3(P),C_3(Q),\ldots,C_{3^E}(P),C_{3^E}(Q))$ and $\|x\|$ for distance to the nearest integer. For fixed $E$ there are constants $c_E>0$, $K_E>0$ such that, for every nonzero integer vector $h$,

$$ \|h\cdot V_E\|\ \ge\ c_E(1+\|h\|_\infty)^{-K_E}. $$

Indeed Fel'dman's inhomogeneous linear-form bound applies to the rationally independent logarithms just exhibited. For fixed logarithms and bounded field degree, Theorem 1 gives $\exp[-C(1+\log H_0)]$, where $H_0$ is the maximum coefficient length (sum of absolute primitive minimal-polynomial coefficients). Take the constant coefficient to be minus the nearest integer to $h\cdot V_E$. All remaining coefficients lie in $\mathbb Q(i)$ with denominators bounded for fixed $E$ and absolute values $O_E(1+\|h\|_\infty)$. Their lengths are $O_E((1+\|h\|_\infty)^2)$ by multiplying by the conjugate in degree two. The field and logarithms stay fixed, as required. No effective numerical exponent has been evaluated here. [N. I. Fel'dman, Math. USSR-Sb. 6 (1968), Theorem 1, pp. 393–394](https://doi.org/10.1070/SM1968v006n03ABEH001067).

**Selected-clock consequence.** Let $U_N$ be the vector of *literal finite filtered states* in this same order, with the unfiltered original $P$ for the first component. For fixed integers $d\ge1$, $p\ge1$, a residue class modulo $p$, and $h\ne0$, put $b=16^p$. There is $L>1$ such that every sufficiently large interval $[B,LB]$ contains a sampled $N$ in that residue class with

$$ \left\|h\cdot (U_{N+d}-U_N)\right\|\ \ge\ \frac{1}{b+2}. $$

Proof: [D3](DESCENT.md) gives $U_N=16^{N-1}V_E+O_E(1/N)$ componentwise. The scalar endpoint return at the first sampled $N_0\ge B$ has distance at least $c_{E,h,d}16^{-K_E N_0}$ from an integer by R2. At successive sampled times let $y_j\in[-1/2,1/2)$ denote the centered endpoint return, so $by_j-y_{j+1}$ is integral. On a run with $|y_j|<1/(b+1)$ this integer is zero between neighboring terms. After $k$ steps of a quiet run, $|y_k|=b^k|y_0|$. Choosing $kp>K_E N_0+O_{E,h,d,p}(1)$ contradicts continued quietness. Since $N_0<B+p$ a constant $L$ suffices. At one endpoint time the distance is at least $1/(b+1)$, and the $O_{E,h,d}(1/N)$ perturbation from the actual finite lifts gives the stated bound for large $B$. Disjoint geometric windows give at least a constant times $\log X$ such excursions through time $X$. The first coordinate transfers to the common-cofactor returns of [CC-05](../interferentia_complementary_conductor/CONDUCTOR.md) as well, because its phase displacement tends to zero (use any slightly smaller threshold there).

The constants depend on the fixed level. No uniform estimate as $E$ increases, no positive fraction of a shell, and no estimate at the shrinking mesh of TARGET HA is asserted.

## A hostile clock with the same qualitative obstruction

Full rank on a finite torus and even the polynomial lower bound in R2 allow the radix-16 orbit to spend density one near zero. For dimension $m$, set $v_j=\sum_{k\ge1,\ k\equiv j\pmod m}16^{-4^k}$, using residues $0,\ldots,m-1$. Here is a self-contained check of the polynomial bound. For integer $h\ne0$ put $H=\|h\|_\infty$. Take the smallest $k\ge2$ with $16^{4^k/2}>4H$. Among $k,\ldots,k+m-1$ choose $j$ whose corresponding coefficient is nonzero. The prefix through position $4^j$ has denominator $16^{4^j}$ and numerator congruent to this nonzero coefficient modulo $16^{4^j-4^{j-1}}>H$. Thus its distance to an integer is at least $16^{-4^j}$. The remaining tail has magnitude at most $2H16^{-4^{j+1}}<16^{-4^j}/2$. Minimality gives $4^j=O_m(1+\log H)$, proving a power lower bound uniform in $h$. On the other hand, for each fixed digit-window width $w$, only $O_w(1+\log X)$ of the first $X$ positions lie within $w$ places before a nonzero digit in any coordinate. At every other position the radix iterate is within $2\cdot16^{-w}$ of zero coordinatewise. Its empirical measures therefore converge to the point mass at zero. For a single coordinate, only $O(\log X)$ times give excursions of any fixed positive size. This shows why a geometric-window escape theorem alone cannot be upgraded to a prevalence bound.

The next discriminator is a bound for the *chronologically coupled* sector sum on the original HARMONICA shrinking mesh. A proof using only rank and polynomial Diophantine separation would pass the displayed hostile clock too.
