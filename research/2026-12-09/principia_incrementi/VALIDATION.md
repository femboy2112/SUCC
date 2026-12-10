# Replays and numerical scope

These files implement checks of the [claim ledger](README.md). Only Python's standard library is needed. The signed and mixed probes import arithmetic helpers from the parent packet. No files outside this directory have to change.

## Replay from the repository root

~~~bash
set -eo pipefail
cd research/2026-12-09/principia_incrementi
for name in bit current mixed primes rails rotation signed
do
    python -B "$name"_probe.py | cmp "$name"_receipt.json -
done
~~~

Run the Python blocks in [EN-5](ENTROPY.md) and [B3's control](BOUNDARY.md) with assertions enabled. Their expected outputs are respectively three integers 1701, 24221, 40 and three integers 127430656, 4152791040, 4294901760. Each JSON file is the direct sorted output of the corresponding script. The checks were run with Python 3.12.16.

## Two ways of accessing the selected phases

**Completed orbit.** [mixed_probe.py](mixed_probe.py) and [receipt](mixed_receipt.json). At $B=32,128,512,257,2048$ we use a Machin series to enclose $16^n(15\pi/16)$ for $B<n\le2B$. Each fixed-point arctangent term pays one unit for integer division and the first term flooring to zero pays one unit for the alternating remainder. The two endpoints must agree on the phase floor at $16^{32}$ units per turn. An independent four-pole recurrence check requires the entire enclosure to lie strictly above $R_n$ and within the analytic tail bound. This checks 2,977 clock occurrences including overlaps. The two calculations share the stated normalization and clock convention.

At $M=1,4,16,64$ the script computes the MX table at the lower phase grid points with exact integer weights. For $A$ it uses the conditional row's relative entropy to uniform, for $C$ the table's relative entropy to the product of its margins, and for $\Delta$ the table's relative entropy to the uniform square. Thus agreement of $\Delta$ and $2A+C$ tests separate sums. The bit uses a separate $2M$ rounding, with the two BT-1 row mixtures. These are **ideal chart quantities for the completed orbit**. They do not require any particular prime to satisfy a finite TV threshold.

All logarithms in this calculation use the integer enclosures from [innovation_probe.py](../principia_interferentiae/innovation_probe.py). On reducing to $[1,2]$ the 26-term twice-atanh series has argument at most $1/3$. Its rounding and tail error are bounded there by $160\cdot10^{-22}$, also paid on each copy of $\log 2$. Square roots of integer products are floored after multiplication by $10^{22}$, with one unit of slack before squaring a difference. Displayed interval endpoints in the receipt are integers in units of $10^{-12}$.

**Error budget for completion.** The distance of the ideal fine laws in TV from using the phase floors is at most $\varepsilon=16M/16^{32}<10^{-34}$ by the interpolation hats. This applies to the joint chart by the common conditional kernel. All reported entropies and informations cost at most $4(h_2(\varepsilon)+\varepsilon\log((16M)^2))$. The BT row statistic $R$ costs at most $24\varepsilon$ by the Lipschitz calculation there. For square roots of histograms the $\ell^2$ error is at most $\sqrt{2\varepsilon}$, giving at most $8\sqrt{2\varepsilon}$ on the squared gradient. For MX's $L$, the function $(xz-y^2)^2/(x^2+y^2+z^2)$ has gradient norm at most $6\|(x,y,z)\|_2$ by differentiation, including the continuous extension at zero. Along the segment between square-root vectors the norm of the whole vector is at most one. Cauchy–Schwarz over triples, each coordinate appearing three times, bounds the total error by $18\sqrt{2\varepsilon}$. Thus the script's additional $10^{-14}$ outward padding suffices for every completed entry.

For example, with $B=2048$, $M=16$, the ideal full increment lies in $[0.041750787878,0.041750787879]$ and its two-new-digit part in $[0.039558348657,0.039558348658]$ nats. The shifted bit lies in $[0.000862632370,0.000862632371]$ nats. No universal fraction is inferred from those values. The local flux checks cover all $32^3$ integer triples including zeros. Three geometric tail examples test the failure of the local shortcut. The parity example tests the cost of losing one level. Uniform and locked grids test both extremes.

**Hard chart words.** [signed_probe.py](signed_probe.py) and [receipt](signed_receipt.json). The code enumerates the actual bank by sieve and reduced denominators at $B$ and $2B+1$, with order cutoff $\gamma=1/4$. Each chart is reconstructed with the literal integer winding and then with the winding deleted. All 2,219 terminal words and mutations pass their respective congruences. The optimized top-bit extraction is checked directly at four clocks of every chart. Pair contributions are counted once by the square and again from ordered positive and negative pairs. The controls are a fully independent uniform product and a zero-phase lock. The receipt gives both central order statistics for each metric. $V$ is stored as the integer numerator over $B$, while $G$ and the distinct-clock score are independently floored in $10^{-12}$ units. In particular a difference of two printed medians cannot be treated as a median difference. See [SC-3](SIGNED.md) for the numerical scope.

## Other finite checks

| Probe and output | What it checks | What it cannot decide |
|---|---|---|
| [bit](bit_probe.py) · [receipt](bit_receipt.json) | All 16 coefficient pairs, 99 local weighted estimates, six global tests with direct scatter at $n=16,17$. Reducing 480 to 479 fails this particular column certificate. | Optimal contraction constants |
| [primes](primes_probe.py) · [receipt](primes_receipt.json) | 576 conditional windows, both bit shifts, 272 odd interpolations, signed aliases and the $p=131$ terminal on the $B=128$ shell | The onset of a prime-bank TV bound |
| [current](current_probe.py) · [receipt](current_receipt.json) | Complete residue mask, rational reconstruction, 255 currents, 216 exhaustive label comparisons, constant and mutated controls | Cancellation of diffuse bias |
| [rotation](rotation_probe.py) · [receipt](rotation_receipt.json) | Exact partition into open cells, edges and ties for both crossing signs. Changed winding and inserted rare-clock controls. A true pooled chart at $p=131$. | Necessity of 13 origins for other decoders |
| [rails](rails_probe.py) · [receipt](rails_receipt.json) | Integer log coefficient cancellation in five reverse chains, 20 folds, 15 comparisons each for refinement, endpoint and path bounds, de Bruijn and locked comparisons. Green scores floored in $10^{-12}$ units. | Decay on growing paths |

The two $p=131$ replays reuse the same terminal at $N=257$ with different time windows. They are checks of the readout geometry on a shared source. The current sieve is an exhaustive finite ingredient of C-1. The remaining asymptotic estimates rest on their written proofs and named inputs. Passing scripts or repository checks alone cannot establish normality.
