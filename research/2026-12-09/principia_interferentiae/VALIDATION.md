# Reproduction, controls and numerical boundaries

[Claim ledger](README.md) · [CM parent at 8ff7af64](https://github.com/femboy2112/SUCC/tree/8ff7af641e65c45b4503fa99e7cefb8444503dc2/research/2026-12-09/principia_communionis)

This packet adds research files only. The mathematical claims are paper proofs with explicitly named classical and repository inputs. None is a formal certificate or a claim of publication priority. No seed, earlier record, imported implementation, workflow or canonical frontier file was changed.

## Replay

From the repository root, using Python with the repository test extras and Node for the inherited comparisons, run the following commands. The new scripts write JSON to standard output. They do not modify earlier files.

~~~sh
set -eu
cd research/2026-12-09/principia_interferentiae
out=$(mktemp -d)
for name in prime stride bounded chart innovation
do
    python -B "${name}_probe.py" > "$out/$name.json"
    cmp "$out/$name.json" "${name}_receipt.json"
done
sed -n '/^```python$/,/^```$/p' OBSTRUCTION.md | sed '1d;$d' > "$out/denoms.py"
python "$out/denoms.py"
~~~

Python 3.12.16, NumPy 2.3.5 in this checkout. The FFT diagnostics of stride_probe use floating arithmetic and rounded displays. If a library differs, compare the integer fields separately, especially for tied bins. The bounded, chart, prime and innovation results below use only integer and rational calculations for the reported intervals. The bounded probe imports the terminal function from the stride probe, which imports NumPy. Each receipt specifies its scale.

## Exact arithmetic and the proper interactions

[prime_probe.py](prime_probe.py) · [receipt](prime_receipt.json). Shells 32, 65, 109 and holdout 157. Recomputed the CRT split and the local forbidden charge from the earlier forcing. Checked 294 births, reversed signs and denominator deletions, 5,009,622 pair phases, 48 Bessel bounds, 48 full-coefficient leakage bounds, 12 duplicated-prime controls and 12 exhaustive proper sums on five-prime subbanks. Five resonant prime instances were caught. These are finite tests of AR-1/3 algebra and inequalities on the original bank. AR-2 and the asymptotic enlargement AR-4 are paper deductions.

The root routine encloses $\pi$ using alternating Machin sums, reduces to a quadrant and evaluates integer Taylor polynomials. The omitted terms, angle truncation and final floors give Euclidean error below $3\cdot10^{-12}$ per unit root. The code accounts for products, including the denominator-cleared simultaneous coefficient sums. To check analytic upper bounds the smaller side uses **upper** enclosures of observed magnitudes and the larger side uses **lower** enclosures of the allowed bounds. At $B=157,d=h=1$ the rational CM echo magnitude lies in $[0.115144703526,0.115144703553]$ and the moving lock in $[0.987408859214,0.987408859241]$. Full-coefficient error for the former lies in $[0.001718590121,0.001718590148]$. The coefficient can track either tape.

## Time and frequency

[stride_probe.py](stride_probe.py) · [receipt](stride_receipt.json). Shells 256, 1024, 4096 and a non-dyadic 2039 comparison. The BBP terminal floor and an independent integer Machin calculation agreed on all four. The latter sums terms at an 80-bit guard scale, charging one unit per division and an alternating tail. There were 14,830 exact CRT vertices and 36 integer convolution versus direct overlap identities, with a Cauchy bound on each. At $h=1,H=8$, each entry of the table encloses the range over all ST-2 strides of the **off-diagonal** sum in ST-1 (1). Values rounded outward.

| B | Selected CM proxy | Same primary, changed-seed lock |
|---:|---:|---:|
| 256 | [−0.01952, 0.00408] | [0.72103, 0.82358] |
| 1024 | [−0.00864, 0.00307] | [0.75962, 0.83654] |
| 4096 | [−0.00452, 0.00237] | [0.71925, 0.82693] |
| 2039 | [−0.00231, 0.01054] | [0.71407, 0.84025] |

Each rounded pair costs at most $7\cdot10^{-12}$ and the overlap weights sum to at most one. The ST-1 endpoint estimate adds at most $4\pi(1+\tau_N)/(15B)$ to transport this rational score to the completed orbit. The non-dyadic comparison is a warning against inferring monotone decay. Separately, 252 floating DFT, reflection and Parseval comparisons were made. The deliberately unreflected pairing failed the orientation check on every stride/tape group. The floating clipped and trimmed values in this receipt are diagnostics.

[bounded_probe.py](bounded_probe.py) · [receipt](bounded_receipt.json). An integer Fourier experiment for SP-5 uses $H=\lfloor B^{1/3}\rfloor$, cutoff $R=8$ and the rectangular lag weights. These are raw signed sums on rephased CM tapes. They omit the diagonal and do not claim a finite bound on the entire untruncated band. For $B=1024$ the following are enclosures in **millionths**.

| View | Selected | Lock | Selected after deletion | Lock after deletion |
|---|---:|---:|---:|---:|
| 3 primary | [84,85] | [134060,134062] | [408,409] | [10463,10464] |
| 5 primary | [304,305] | [122859,122860] | [237,239] | [3297,3298] |

Deletion removes $\lfloor B/R\rfloor$ bins with highest computed complementary power per positive harmonic and lag, ties by index. Negative harmonics use reflected deletions. The theorem permits arbitrary choices, so the rule need not determine the exact ranking. In the normalized FFT each stage takes a half-sum or half-difference with one independently bounded rotation. The error grows by at most $6\cdot10^{-12}$ per stage. The program encloses each product and squared magnitude, compares cutoff inequalities by integers, and includes both decisions on ambiguous bins. Across shells 128, 512 and 1024 it checked 640 signed transforms against the direct products. Five cutoff bins were ambiguous. The false reflection, exact cutoff boundary and zero controls were tested. Removing a **fixed** eighth of the bins can change a lock substantially. SP-5 takes $R$ to infinity.

## Additional charts, innovation and hostile seeds

[chart_probe.py](chart_probe.py) · [receipt](chart_receipt.json). The shared comparison phase for this finite check is the original CM rational $Z$, within $(1+\tau_N)b^{-t}$ of the completed phase on the selected tape. The lock subtracts the same integer from $R_N$ before any chart change. For each added prime the integer floor and binary word are recomputed. The code checks 125,056 vertices, phase errors and primary transports, 375,168 complementary bins, and 176 midpoint integrals and floor mutations. The chartwise TV distance is averaged **after** taking the absolute values, with exact fractions saved. At the 271 holdout, 193 primes gave the following means truncated to six decimals.

| M | Selected | Lock |
|---:|---:|---:|
| 2 | 0.038315 | 0.026224 |
| 4 | 0.088679 | 0.043183 |
| 16 | 0.367635 | 0.096202 |

The lock can fit the chart law better. It is an error to equate goodness of that fit with absence of a diagonal signal. Deep sparse samples also have the finite support obstruction in CH-4.

[innovation_probe.py](innovation_probe.py) · [receipt](innovation_receipt.json). Includes 592 direct pair checks of CH-3 (4a), 58 attained midpoint bounds, 54 primitive orthogonal splits, entropy enclosures, TV inequalities, nesting and pushforward checks. The uniform 4096-grid and point mass calibrate both ends. A missing uniform floor is detected. The script encloses logarithms by powers of two and 26 terms of the $2\operatorname{atanh}$ series on $[0,1/3]$. It uses a fixed-point scale $10^{22}$ and charges 160 units per series. An alternative with exact rather than rounded power multipliers produced the same displayed enclosures. Logs are in nats. For the rational leader phase $\{R_N/16^t\}$ at $B=1024$ the receipt gives the following enclosures.

| Future bins M | Primitive energy at 16M | Branch deficit K at M |
|---:|---:|---:|
| 1 | [0.000053077476, 0.000053077477] | [0.003065719362, 0.003065719363] |
| 16 | [0.000066956991, 0.000066956992] | [0.075146059089, 0.075146059090] |
| 256 | [0.000068054820, 0.000068054821] | [1.054136778329, 1.054136778330] |

For completed phases at $m=16M$ the TV cost is at most $v=m\tau_N/(15B)$ by linear interpolation. Hence add $2v/3$ to the energy error and $2h_2(v)+v\log(mM)$ to the branch deficit error when $v\le1/2$. At $M=256,B=1024$ these are below $10^{-8}$ and $8\cdot10^{-7}$ respectively, using $h_2(v)\le v(1-\log v)$. The rapid growth of the measured branch deficit at deep resolution illustrates finite saturation. It does not estimate the limiting entropy rate.

[O5](OBSTRUCTION.md) ran at 512 and 530. The two sets of three targets preserved all 3,138 post-onset denominators and rejected both deliberate forbidden-class mutations. These are altered histories. Every theorem on the true tape keeps $R_0=0$.

## Inherited checks and scope

The parent Node 24.22.3 band replay matched its parsed receipt. The echo replay matched all exact fields and differed in seven floating harmonic fields by at most $5.56\cdot10^{-17}$. The checkout passed the repository provenance check (72 items), observer foundations and ordinal SUCC report. Full Python discovery was launched on the unchanged inherited code, with the new probes run separately. This paragraph records no full-suite or hosted CI verdict. The draft review targets Communionis. The working branch uses the existing aletheia namespace so the main long workflow is requested by the PR without also requesting its research-branch push matrix. No workflow, test policy or historical artifact has been modified.
