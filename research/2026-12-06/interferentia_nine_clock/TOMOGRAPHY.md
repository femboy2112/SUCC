# Why 37 can read the same nine chronological classes as 73

Start with the seed-response instrument of [PR #432, ESM-04/05](../../2026-10-31/edge_seed_tomography/PROOFS.md). Its nine power residues modulo 73 form a classical $(73,9,1)$ cyclic difference set. This packet determines the corresponding instrument at 37 and gives a reconstruction with physical seed shifts, including windows longer than nine terms.

## The differences seen by the four period-nine primes

For a prime $p$ of exact radix-16 order nine, write $H_p=\langle16\rangle$ in the units modulo $p$. If two chronological classes have cyclic separation $k\in\{1,\ldots,8\}$, all nine corresponding directed differences lie in $(16^k-1)H_p$, once each. Computing these eight cosets gives the complete table. Braces group lags whose nine-residue cosets are equal.

| $p$ | Groups of lags | Counts over the nonzero difference bins |
|---|---|---|
| 19 | 1235, 4678 | 18 bins with four pairs each |
| 37 | 15, 26, 37, 48 | 36 bins with two pairs each |
| 73 | eight singletons | 72 bins with one pair each |
| 109 | 1, 26, 37, 4, 5, 8 | 36 singles, 18 doubles, 54 empty |

Here, for example, `37` in the middle column denotes lags 3 and 7. The table follows by repeated multiplication modulo the indicated prime, a finite exact proof reproduced in `tomography_probe.py`. It exhausts the prime possibilities because $\Phi_9(16)=16^6+16^3+1=3\cdot19\cdot37\cdot73\cdot109$; the prime 3 has radix order one. Thus 19, 37 and 73 are exactly the primes of this order with uniform nonzero difference multiplicity. The sets at 19 and 37 are respectively the quadratic and quartic residues. Their difference-set parameters are classical. The union of the two *unshifted intensity scans* at 19 and 37 has complex linear rank 53 on 72 unrestricted ordered off-diagonal coefficients: form the bipartite graph with 18 and 36 vertices for the two bin maps and one edge per ordered pair. It is connected by the exact enumeration in the probe. After a row sign change, the stacked matrix is an oriented incidence matrix of rank $18+36-1$. This rank statement concerns linear recovery with unconstrained coefficients. Relevant background on cyclotomic difference sets appears in [Xia, Mathematics of Computation](https://arxiv.org/abs/1501.03275).

## Two 37-point seed scans and a ternary shift

Let $I$ be any finite collection of nonnegative clocks (in particular a partial window), $z_n$ complex, and $e(x)=\exp(2\pi i x)$. Put

$$F(s)=\sum_{n\in I}z_n e(16^n s),\qquad Z_j=\sum_{n\in I,\,n\equiv j\bmod9}z_n,\quad 0\le j<9.$$

For the physical zero-seeded source take $z_n=e(hU_n^P)$, $h\ne0$ an integer. The instrument argument $s$ then corresponds to a physical counterfactual seed $s/h$, because changing the seed by $s/h$ increments $hU_n$ by $16^ns$. This convention works even if $h$ is divisible by 3 or 37.

Use the two scans $I_l(t)=|F(t/37+l/9)|^2$ for $t=0,\ldots,36$ and $l=0,1$. Both frequencies depend only on $n\bmod9$. Take the normalized DFT in $t$ with negative exponent. At each nonzero bin $r$, the two ordered pairs $(i,j)$ satisfying $16^i-16^j\equiv r\pmod{37}$ have lags $k$ and $k+4$ for $1\le k\le4$. Denote their complex correlations by $A=Z_i\overline{Z_j}$ and $B$ for the partner. Since $16^n\equiv1+6n\pmod9$, their readouts satisfy

$$X=A+B,\qquad Y=\alpha A+\beta B,\qquad \alpha=e(2k/3),\quad \beta=e(2(k+4)/3).$$

Thus $A=(Y-\beta X)/(\alpha-\beta)$ and $B=(\alpha X-Y)/(\alpha-\beta)$. The determinant magnitude is $\sqrt3$ at every bin. The column Gram matrix has diagonal 2 and off-diagonal magnitude $|1+\overline\alpha\beta|=1$, so the spectral condition number of each two-by-two solve is $\sqrt3$. At zero frequency both scans return the same $\sum_j|Z_j|^2$. A shift by $1/3$ leaves every off-diagonal tag equal to one. Among powers of three, the denominator nine is the first one that resolves the two contributions.

**Scope.** On a nine-consecutive-term window this recovers all 72 individual ordered phase ratios using two grids of modulus 37. With a longer window it recovers all 72 cross-correlations of the *nine chronological class sums*; multiple terms in one class remain aggregated. The 73-point unshifted grid in #432 gives the very same class correlations by its singleton bins. Either instrument also recovers the trace. A charge interpretation requiring inequalities must retain the complex signs.

On the pair of full grids there is one redundant real intensity, because both grids have the same sum. The 36 unshifted values away from zero and all 37 shifted values recover the missing selected intensity exactly:

$$ |F(0)|^2=\sum_{t=0}^{36} I_1(t)-\sum_{t=1}^{36} I_0(t). $$

All 73 measured seed arguments here are distinct modulo one and nonzero. For nine unit-modulus inputs the trace is already known, so one value on *each* grid may be omitted. The trace becomes source-dependent for grouped longer windows. The selected-intensity identity subtracts two extensive quantities. Bounding their difference at large horizons still requires source-specific signed control. An all-aligned input $z_n=1$ achieves maximal selected intensity and satisfies every reconstruction identity.
