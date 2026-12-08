# The BBP mirror, ternary descent and the selected clock

Start with the genuine BBP numerator $P(t)=4-2t^3-t^4-t^5$. Leah asked whether its two missing low lanes, the ternary path exchange and the oriented Cayley endpoint could be seen in a single calculation, and whether the proposed center $2+1/2$ survives a change of coordinates. This packet follows those operations through the literal partial sums. Its parent is [draft #710 at 0100f32](https://github.com/femboy2112/SUCC/pull/710). The original series is due to [Bailey, Borwein and Plouffe](https://ntrs.nasa.gov/citations/19970009337).

## Where 2 and 3 went

In $x=t/\sqrt2$ the denominator becomes proportional to $1-x^8$. Let $p(x)=P(\sqrt2 x)$ and let $q(x)$ be the genuine complementary numerator in the same coordinate. Then

$$\boxed{q(x)=-x\,[x^5p(1/x)]}. $$

The degree-five reversal exchanges the missing degrees 1 and 2 with present degrees 4 and 3. Those degrees are lanes 2 and 3 because the lane integrand is $t^{j-1}/(16-t^8)$. The reversal is exactly centered at **degree $5/2$**. The additional factor $-x$ changes the actual lane map to $j\mapsto8-j$, centered at lane 4. On the normalized taps this same reversal reads $v_Q(m)=-v_P(-m)$. Tripling the address of the original chart gives $v_P(3m)=(-1)^m v_P(-m)$. At a finite clock $N$, the reversed divisibility mask is $r\equiv8N\pmod3$. Dropping that offset changes 56 of the 96 tested two-chart/divisor/cutoff computations.

| Question | Result and proof |
|---|---|
| Where does the half-center survive? | Degree-five reciprocal completion gives a Mellin reflection $s\mapsto1-s$. In the strip $-1<\Re s<2$, its odd observable has exactly one zero, a simple real zero at $1/2$. Its even observable factors into two shifted order-three cyclotomic factors after the substitution $z=e^{i\pi s/4}$. Both full meromorphic zero sets are determined. [RECIPROCITY.md](RECIPROCITY.md) |
| What cancels on repeated descent? | The full radial difference is zero, but its 3-divisible part equals $(4/3)\log(7/13)$. Every level has a closed angle and log, with the original path's first active address alternating between $3^e$ and $2\cdot3^e$. The first finite-cutoff correction at $q=3$ has cycle $(-5,11,-6)/91$. Its complete residue refinements have exact conditional averages. [DESCENT.md](DESCENT.md) |
| Can the surviving periods all be eliminated? | Each level adds two linearly independent constants over the algebraic numbers, witnessed by new primes of orders $3^e$ and $4\cdot3^e$. Fel'dman's theorem then bounds the lengths of quiet intervals on the actual radix clock, for every fixed finite combination and lag. A sparse control shows exactly what this bound allows. [RANK.md](RANK.md) |
| What does the oriented zero measure? | At the neutral point the Cayley germ has derivative $2i$; reversing orientation gives $-2i$. In the angular Dirichlet observable a relative conductor phase makes a quarter turn at $\Im s=\pi/\log2$. Reading the two reflected values there separates the two primitive characters with condition number one in the stated normalization. Negative even spectral values also reconstruct $\pi$ at the actual radius. The proof gives the sharp truncation cost to retain raw radix-clock resolution. [GAMMA.md](GAMMA.md) |

## Research status

The preceding identities and the fixed-depth quiet-interval bound are paper theorems with their domains and classical inputs in the linked notes. The inherited work establishes the unique accelerated path in the rational eight-tap fiber (#707), transport of moving rewrites (#708), the common cofactor and its exact zero-seeded recurrence (#709), and the signed finite decimation, incomplete octave and oriented Gamma germ (#710). The first two missing jets at the lane curve's origin $t=0$ and the neutral Cayley germ at $t=1$ have different base points.

For ordinary clock steps, every sufficiently large interval $[B,LB]$ contains a time where the selected return of each *fixed* nonzero integer combination has distance at least $1/18$ from an integer. Here $L$ may depend on the chosen combination, depth and lag; the witness time can differ between combinations. A model satisfying the same power-law separation can have only $O(\log X)$ excursions through $X$. The unresolved task is to bound the fraction of chronological arrivals that concentrate at the original shrinking mesh across all sufficiently large shells. The rank theorem supplies information for fixed depth and fixed tests. Letting the tower grow with the shell requires quantitative control of those constants and of the coupled sum across grades. Base-16 normality of $\pi$ and RH remain open in this work.

## Verification

The four independent entrypoints use Python. The algebraic geometry and spectral cross-checks also use SymPy and mpmath from the repository's test extras. From this directory run

```sh
python reciprocity_probe.py
python descent_probe.py
python rank_probe.py
python gamma_probe.py
```

[receipt.json](receipt.json) records their outputs. The local run used Python 3.12.16, mpmath 1.3.0 and SymPy 1.14.0. Exact polynomial, rational interval, residue, prime-order and finite-clock checks are identified separately from floating-point quadrature and numerical Gamma regressions. The formal independence and all-depth Diophantine statements use the cited paper proofs. A finite rank-probe receipt tests the factor mechanism and clock logic. It cannot certify a transcendence theorem or prevalence. The three parent Node entrypoints on the pinned commit also reproduced their stored JSON receipts. Root provenance, observer foundations and the ordinal report ran successfully. The full integration workflow has its own status on the PR.
