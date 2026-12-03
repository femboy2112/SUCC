# Quantitative recovery from a return observer

2026-12-03. Source analysis pinned to PR #697 at
`0ba55f26145d92fcfae17cb6d9d9470210a1b11e`. Paper proofs and exact
finite probes have separate authority. See VALIDATION.md for executed checks.

## Verdict

Two results survive the present derivation:

1. **A quantitative finite return-collision to original-Weyl bound.** It pays
   only `log M` for the degree `M=16^d-1` of the return map and depends on
   `log E`, rather than `E`. It gives an explicit analytic bridge for the
   existing subexponential return-collision criterion. It does not establish
   the required selected-source bound.
2. **A substantially tighter exact return-pair instrument.** Applying the
   repository's already-proved positive mixed-tail enclosure to a *shared
   rational tail correction* replaces independent `O(B^-2)` tail padding
   with a signed common-history spread of order `O(d B^-3 16^-H)` across a
   shell, and `O(d |i-j| i^-4 16^-H)` for nearby pairs. This is an application
   of inherited RLD-04, not a new tail theorem or an arithmetic cancellation.

The fixed-sector source estimate remains **OPEN**. No Pi normality, R0,
physical curvature, or novelty/priority claim is made.

## Exact source and domains

Retain

`r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)`,
`U_0=0`, `U_n=16 U_(n-1)+r(n)`, `x=pi/16`,
`T_n=sum_(j>=1)16^-j r(n+j)`, and `z_n={U_n+T_n}={16^n x}`.

For a fixed positive lag d, `M=16^d-1`,
`R_n={M z_n}`, and `V_n={U_(n+d)-U_n}`.
Then the **signed** unwrapped relation is

`U_(n+d)-U_n = M 16^n x + tau_n`, `tau_n=T_n-T_(n+d)>0`.

Therefore raw minus completed return is **positive tau**, modulo one. In a
pair with i<j, raw difference minus completed difference is `tau_i-tau_j>0`.
Do not reverse this sign while implementing the correction.

Fix a clock stride p>=1 and a residue a; sample the N consecutive points of
this stratum in a shell `[B,2B)`. Write their indices `n0,n0+p,...,n0+(N-1)p`.
The completed phases satisfy the exact `q=16^p` dynamics.

## A. Source-shared correction and a tight collision enclosure

### A1. Inherited positive-moment representation

The original four-pole source has a positive measure mu supported on (0,1)
such that

`r(n)=integral u^(n-1) dmu(u)`.

Explicitly substitute u=t^8 into
`integral_0^1 t^(8(n-1))(1-t)(4+4t+4t^2+2t^3+t^4) dt`.
Consequently

`T_n=integral u^n/(16-u) dmu(u)`.

Put `A_n=r(n+1)-r(n+d+1)>0`. Then

`tau_n=integral u^n(1-u^d)/(16-u) dmu(u)`,
`A_n=integral u^n(1-u^d) dmu(u)`.

Both A_n and tau_n are strictly decreasing. For i<j,

`(A_i-A_j)/16 < tau_i-tau_j < (A_i-A_j)/15`.                 (A.1)

This is the s=2 positive mixed-difference case of inherited RLD-04 in
`research/2026-10-25/BBP_RESONANT_LAG_DESCENT.md`, with lags d and j-i.
That dossier already supplies arbitrary truncation enclosures, uniform
mixed-tail derivative bounds, and the state-frequency firewall.

### A2. A common rational quadrature preserves the pair cancellation

Let `kappa=31/480=(1/16+1/15)/2`. For any H>=0 define the exact rational
correction

`c_n^(H)=sum_(s=0)^(H-1)16^(-s-1) A_(n+s)
          + kappa 16^-H A_(n+H)`.

Empty sums for H=0 are zero. Define `y_n={V_n-c_n^(H)}` and the real
residual `epsilon_n=tau_n-c_n^(H)`. The exact geometric-series identity
for `(16-u)^-1` gives

`epsilon_n=16^-H integral u^(n+H)(1-u^d)
            [(16-u)^-1-kappa] dmu(u)`.

On (0,1), `|(16-u)^-1-kappa|<1/480`. Since the difference of the two
u-powers has one sign when i<j,

`|epsilon_i-epsilon_j|
  < [A_(i+H)-A_(j+H)]/(480*16^H)`.                         (A.2)

This is stronger than adding independent absolute tail errors. The
correction is performed on each time point, so a **single common padding**
still admits a sorted circular pair counter.

For n_- and n_+ the minimum/maximum sampled indices set

`Gamma=[A_(n_-+H)-A_(n_++H)]/(480*16^H)`;
if N=1 set Gamma=0. For every pair, the completed-return circular difference
is within Gamma of the corrected rational difference. Therefore the exact
integer/rational count

`Ctilde_(B,L,H)=#{(i,j): ||y_i-y_j||<=16^-L+Gamma}`,
`Etilde=16^L Ctilde/N^2`

dominates the length-L hard collision energy of the completed returns. All
ordered pairs and diagonals remain included. `Etilde>=16^L/N` still holds;
a tighter tail does not evade the finite-sample resolution ceiling.

The equivalent fixed-depth double-limit criterion of UD-09 holds with
Etilde in place of E. The reverse direction uses the same hard-collision
domination. Forward, corrected returns approach completed returns and
Gamma tends to zero; Haar product gives Etilde->2 at each fixed L.

For H=0 this correction gains a factor 32 over the uncorrected common
spread `(A_(n_-)-A_(n_+))/15`. The latter already gains factors about 6.65,
20.25, 75.08, 294.50, and 1172.22 over the older padding `2r(B+1)/15` at
B=64,256,1024,4096,16384, respectively, for d=16,p=4,a=0. These are
descriptions of exact rational ratios, not statistical evidence. H further
adds the explicit `16^-H` reduction.

## B. Finite collision-to-Weyl lift with logarithmic capacity cost

This theorem holds for **every** radix orbit, not only Pi. It is useful
because all dependence on the source estimate is exposed in one E.

Let integers N,L,M be positive, and let a nonnegative E satisfy

`#{(i,j): ||M z_i-M z_j||<=16^-L} <= N^2 E/16^L`.          (B.0)

Either the inherited raw E or the new corrected Etilde supplies this.
Put `delta=16^-L/M`, `q=16^p`, `A=log(M E)`. For any nonzero integer h,
`1<=K<=N`, and `0<t<=1`,

`|W_sector^z(h)| <= (K-1)/N + A/(t K) + t
  + pi^2 h^2 delta^2 (q^(2K)-1)/(6 K (q^2-1))`.           (B.1)

Here `W_sector^z(h)=N^-1 sum_(n in sector)e(h z_n)` and `e(v)=exp(2pi i v)`.
One may replace `t` by the tighter `log(exp(t)-t)/t` in (B.1).
When `0<A<=K`, choose `t=sqrt(A/K)` to obtain

`|W_sector^z(h)| <= (K-1)/N + 2 sqrt(log(M E)/K)
  + pi^2 h^2 delta^2 (q^(2K)-1)/(6 K (q^2-1))`.           (B.2)

If A=0 take t down to zero. If A>K the elementary bound |W|<=1 is
usually preferable. A finite-data theorem may be numerically vacuous;
it must not be reported as a finite cancellation certificate unless its
right side actually beats 1.

### Proof, step 1: transport pair capacity through the return map

Let rho be the empirical law of the sampled z_n. Smooth it by the uniform
density on the centered interval of length delta, obtaining g. The exact
overlap of two such intervals on the circle, for delta<=1/2, gives

`integral g^2 <= [N^-2 #{(i,j): ||z_i-z_j||<=delta}]/delta`.

Pairs close by delta map to pairs close by `M delta=16^-L`. Thus (B.0)
implies

`integral g^2 <= M E`.

Jensen under the probability measure `g dx` gives

`D(g||1)=integral g log g <= log integral g^2 <= log(M E)=A`. (B.3)

The degree M cannot be dropped: taking M=15, N=16, and original points
`j/(15*16)`, j=0,...,15, with delta=1/(15*16), yields `integral g^2=15`
while the return small-ball energy at radius 1/16 is only 3.

### Proof, step 2: dissociated lacunary frequencies give entropy concentration

Set `F_K(x)=K^-1 sum_(j=0)^(K-1)e(h q^j x)`. For every angle theta and
`0<t<=1`,

`integral exp(t K Re(e^(-i theta) F_K(x))) dx <= exp(K t^2)`. (B.4)

Here is a direct proof; no independence of dynamical times is assumed.
For `-1<=v<=1`, the exponential series gives

`exp(t v)<=1+t v+(exp(t)-1-t)<=1+t v+t^2`.

The last inequality follows from `sum_(k>=2)1/k!=e-2<1` and t<=1.
Each factor `1+t cos(2pi hq^j x-theta)+t^2` is positive. Expand their
product in characters. A signed sum `sum epsilon_j q^j=0` with
`epsilon_j in {-1,0,1}` is possible only when all epsilon_j are zero:
the largest nonzero term exceeds the sum of all smaller ones. Hence only
the product of the constant terms contributes to the integral, which is
`(1+t^2)^K<=exp(Kt^2)`. Retaining the exact exponential remainder instead
gives `(exp(t)-t)^K` and the stated improvement.

The entropy inequality follows directly from Jensen or nonnegative
relative entropy to the tilted density:

`t K integral Re(e^(-i theta)F_K)g <= D(g||1)+log integral exp(t K Re(...))`.

Choose theta to align with the complex integral. By (B.3)-(B.4),

`|integral F_K g| <= A/(tK)+t`.                           (B.5)

### Proof, step 3: pay chronology and finite smoothing

Moving j places along the stride-p orbit changes only j endpoints at each
end of the empirical average. Consequently

`|W_sector^z(h)-integral F_K drho| <= (K-1)/N`.

The centered interval smoothing multiplies the frequency hq^j by
`sinc(pi hq^j delta)`. Since
`0<=1-sinc(u)=integral_0^1(1-cos(us)) ds<=u^2/6`,

`|integral F_K drho-integral F_K g|
 <= pi^2 h^2 delta^2/(6K) sum_(j=0)^(K-1)q^(2j)`.

This is exactly the final term of (B.1). Combining the three estimates
proves the theorem. To bound original *raw* U_n Weyl means, add
`2pi |h| T_B < (44/7)|h|r(B+1)/15`.

### Corollary and quantifier order

If for unbounded L (e.g. L=p ell)

`log(limsup_(B->infty)E_(B,L))/L -> 0`

along a subsequence, use `K=max(1,floor(L/(2p)))`, take B->infinity first,
then take those L->infinity. The chronology term disappears, smoothing
is `O_h(16^-L/K)`, and the entropy term disappears since log M is fixed.
Every fixed h in the chosen stratum has zero Weyl limit.

For completeness, one stratum recovers the full shell explicitly:

`|W_full,B(h)| <= (N/B) sum_(j=0)^(p-1)|W_sector^z(16^j h)|
                 + 2(p-1)/B`.

This compares the original shell to the contiguous interval formed by
the p translates of the stratum; at most 2(p-1) endpoints differ.
Thus the old equivalence now has a direct finite analytic certificate.
It still has **no known asymptotic input for the original source**.

## C. Entropy route to the observer-defect composition

Let Z_L be the original L-digit word at a sampled z and R_L the L-digit
word at `{M z}`. Each original cylinder maps onto at most
`min(M,16^L)` return cylinders: endpoints align with the `16^-L` grid.
Therefore

`H(R_L|Z_L)<=log M`,
`D(Z_L||uniform)<=D(R_L||uniform)+log M<=log(M E)`.

This is a direct alternative to the analytic lift when the downstream
target is a conditional block/observer defect. Stride-p samples require
p-digit grouped dynamics and all endpoint/context costs to be paid; do
not substitute a stratum law directly into the full-stream UD-01 bound.

## D. Provenance, novelty tax, and failure products

* UD-08/09 in `curvatura_unavoidable_defects/ARITHMETIC_WELD.md` already
  establishes qualitative one-return/one-sector normality equivalence.
* RCL-01 in `research/2026-10-25/BBP_RESONANCE_COLLISION_AUDIT.md` already
  proves a finite original-phase collision-to-Weyl Bessel ladder with
  `sqrt((E-1)/J)` and exact source/cell errors. The current lift adds the
  finite-to-one return recovery and logarithmic collision cost. It must
  not be called the first collision-to-Weyl theorem.
* RLD-04 in `research/2026-10-25/BBP_RESONANT_LAG_DESCENT.md` already
  proves the mixed positive tail and its exact rational truncation.
  The new correction is a source-shared application to the current
  return-pair instrument.
* LH-04 in `research/2026-11-15/bbp_loop_holonomy/THEOREMS.md` already
  derives an irrationality-measure detection horizon. It does not give
  positive pulse density. No repeated claim of that as new progress.
* The concentration argument is classical dissociated-frequency / Riesz
  product mathematics plus the entropy variational inequality. Primary
  literature context: Walter Rudin, *Trigonometric Series with Gaps*,
  Journal of Mathematics and Mechanics 9 (1960), 203–227,
  DOI https://doi.org/10.1512/iumj.1960.9.59013 ; publisher metadata
  https://iumj.org/article/1263/ verified in web search. The present short
  special case is proved directly above; no specific theorem number of
  Rudin is being imported without checking its full text.
* Polyanskiy/Wu, *Information Theory*, author-hosted draft,
  https://people.lids.mit.edu/yp/homepage/data/itbook-export.pdf , sections
  4.3–4.4, supplies standard entropy variational context. No copyrighted
  text or proof was copied into this derivation.

**Novelty classification:** genuine finite instrument/proof bridge within
this program, not an arithmetic asymptotic proof step. Generic examples
can have small E and yield a useful certificate independently of Pi.
Every source-independent bound remains valid on other radix orbits; the
locked same-forcing irrational counterseed has maximal collision E and
does not pass the needed hypothesis. Nothing here shows actual Pi E is
subexponential in the required order of limits.

## E. Executed exact checks

A scratch standard-library Python check ran successfully:

* 29,520 signed-digit dissociation checks, q in {2,3,16}, K=1,...,8;
* 300 fixed-seed rational empirical smoothing models with varied M,N,L;
* 112 exact original four-pole positive mixed-tail interval checks,
  using 12 source terms and an exact inherited remainder;
* 448 exact common-correction interval checks over H=0,1,2,4;
* the missing-degree mutation fails as stated: L2 squared 15 versus
  uncorrected E 3;
* common-spread padding ratios were computed as exact Fractions and
  converted to the explanatory decimals recorded above.

These checks exercise identities/inequalities and calibrate a mutation.
They are not a formal proof checker, independent referee, full root gate,
new selected-source holdout, or asymptotic validation. The integrated replay and final artifact hashes are recorded in VALIDATION.md.

## F. Next exact lamp

Predeclare d=16,p=4,a=0, a small fixed H, and untouched future shell
horizons. Measure **corrected** Etilde with all diagonals and exact common
pair padding; retain inherited raw counts as the control. Inspect whether
the correction changes any classification at the predeclared resolutions.
That separates tail uncertainty from actual collision structure.

The mathematical missing edge remains: a source-selected upper bound on
these corrected pair counts at unbounded fixed resolutions and all
sufficiently late shells. The new lifter gives its consequence and its
cost. No-control, complete positivity of the source moment, fixed 2-adic
return jet, and source curvature do not supply the estimate.
