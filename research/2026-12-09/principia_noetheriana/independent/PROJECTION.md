# Independent audit of the charged digit projector

## Object, provenance and status

This note audits the proposed finite signed interaction target against the
literal `R_0=0` source, not against an arbitrary mixing model. The source is

$$
R_n=16R_{n-1}+g(n),\qquad
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}
     -\frac{15}{8n-3}-\frac{15}{8n-2}.
$$

The base is commit `64c01df4be0608e41989d6b3e8d4a0913256282a`. The source
recurrence is shared with the parent work; its Python implementation is
independent of the three inherited JavaScript probes. The exact split and
binary boundary control are derived in `REVIEW.md`. No numerical value of
pi or zeta zero is a construction input.

For a shell `B`, let `N=2B+1` and write the reduced terminal value as

$$
R_N=\frac aq=z+\frac cQ+\frac uE,\quad
q=QE,\quad Q=3^{v_3(q)}5^{v_5(q)},\quad \gcd(Q,E)=1.
$$

The canonical residues are `c=[a E^{-1}]_Q` and `u=[a Q^{-1}]_E`. With
`S=16^B`, set

$$
w=[z+cQ^{-1}]_S,\qquad
P_t=\frac{[c16^{-t}]_Q}{Q},\qquad
F_t=\frac{[w]_{16^t}}{16^t},\qquad
Z_t=\{P_t+F_t\}.
$$

The inverse of `Q` in the definition of `w` is taken modulo `S`; the inverse
of `16^t` in `P_t` is taken modulo `Q`. Define

$$
d_t=\left[\left\lfloor\frac w{16^{t-1}}\right\rfloor\right]_{16}
\quad(t\ge1),\qquad d_t=0\quad(t\le0).
$$

Thus `F_0=0` and `F_t=(F_{t-1}+d_t)/16`. This note uses the newest digit
index `d_t`; `REVIEW.md` indexes the same recurrence one step earlier.

The algebraic propositions below are **Disclosed** within these definitions.
All table values are **Observed** floating diagnostics. The assertion that
the actual source satisfies the resulting asymptotic criterion remains
**UNVERIFIED**.

## 1. The character projector and its sign

Fix an integer harmonic `h` and a memory length `L>=1`. Write
`e(x)=exp(2 pi i x)`. On `G_L=(Z/16Z)^L`, define the complex measure

$$
\mu_{B,h,L}(v)
=\frac1B\sum_{\substack{1\le t\le B\\
 (d_t,d_{t-1},\ldots,d_{t-L+1})=v}}e(hP_t).
$$

Zero padding retains all clocks, including `t<L`. The normalization gives
`||mu||_TV<=1`; this is a complex measure, not a probability distribution.

Declare the translation to be the push-forward

$$
(T_a\mu)(v_0,\mathrm{old})=\mu(v_0-a,\mathrm{old}).
$$

Use the **plus-sign** Fourier transform
`hat mu(nu)=sum_v e((nu dot v)/16) mu(v)`. Then

$$
\Pi_h\mu=\frac1{16}\sum_{a=0}^{15}e(-ha/16)T_a\mu
$$

selects precisely `nu_0=h mod 16`. Indeed its Fourier multiplier is
`16^{-1} sum_a e((nu_0-h)a/16)`, which equals one for that residue and zero
otherwise. The sign would reverse under the opposite Fourier convention.

For each older context `o=(v_1,...,v_{L-1})`, define

$$
S_h(o)=\sum_{d=0}^{15}e(hd/16)\mu(d,o)
=\frac1B\sum_{t:\,(d_{t-1},\ldots,d_{t-L+1})=o}
 e(hP_t)e(hd_t/16).
$$

Reindexing `d=v_0-a` gives the exact coordinate identity

$$
(\Pi_h\mu)(v_0,o)=\frac{e(-hv_0/16)}{16}S_h(o).
$$

Consequently the proposed quantity is exactly a projected total variation
norm:

$$
\boxed{K_{B,h,L}=\|\Pi_h\mu_{B,h,L}\|_{TV}
                    =\sum_o|S_h(o)|\le1.}
$$

This keeps the cancellation of the newest digit inside each older context.
It takes absolute values only after summing over clocks in that context.
It is sensitive to the selected joint prime phase and carry word; a digit
frequency histogram alone does not determine it.

Marginalizing the oldest digit of `mu_(L+1)` produces `mu_L`, and this
marginalization commutes with `Pi_h`. Total variation cannot increase under
marginalization. Hence, for every finite source word,

$$
K_{B,h,L}\le K_{B,h,L+1}.
$$

The refinement costs information: larger `L` reduces phase truncation error
but can leave too few observations in each context for cancellation.

## 2. The quantitative bound for the actual grouped phase

Define

$$
F_t^{(L)}=\sum_{r=0}^{L-1}\frac{d_{t-r}}{16^{r+1}},
\qquad D_{B,h,L}=\frac1B\sum_{t=1}^B e(hP_t)e(hF_t^{(L)}).
$$

For `t>=L`, the omitted tail is exactly

$$
F_t-F_t^{(L)}=\frac{F_{t-L}}{16^L};
$$

for `t<L` it is zero. It always lies in `[0,16^{-L})`. Grouping the truncated
sum by older context yields

$$
D_{B,h,L}
=\sum_o e\!\left(h\sum_{r=1}^{L-1}\frac{o_r}{16^{r+1}}\right)S_h(o),
$$

where `o_r=d_(t-r)` is the digit at lag `r`. All coefficients have modulus
one, so `|D|<=K`. The elementary phase estimate
`|e(x)-e(y)|<=2 pi |x-y|` now gives

$$
\boxed{\left|\frac1B\sum_{t=1}^B e(hZ_t)\right|
 \le K_{B,h,L}+2\pi|h|16^{-L}.}
$$

This is a finite source-dependent inequality. It needs no exponential
interaction penalty and no asserted stochastic mixing. What remains is an
upper bound on `K` for the actual selected source.

### A sign-flipping translation avoids a small denominator

Suppose `16` does not divide `h`. Let `g=gcd(h,16)` and `a=8/g`. Since `h/g`
is odd, `ha=8 mod 16`, so `e(ha/16)=-1`. The translation and projector
identities imply

$$
\Pi_h(T_a\mu)=-\Pi_h\mu,\qquad
2\Pi_h\mu=\Pi_h(\mu-T_a\mu).
$$

The projector is a total variation contraction, by its averaged definition.
Therefore the stronger bound is

$$
\boxed{|D_{B,h,L}|\le K_{B,h,L}
 \le\tfrac12\|\mu_{B,h,L}-T_a\mu_{B,h,L}\|_{TV}.}
$$

These translations are diagnostic comparisons of the finite complex
measure. The algebra does **not** establish that translation is a symmetry
of the native zero-seed source or an admissible operation on its trajectory.
That source-dependent invariance estimate is precisely unpaid work.

## 3. Sufficient asymptotic criterion, with limit order

Assume that, for every fixed integer `h` not divisible by `16` and every
fixed finite `L`, the actual zero-seed source satisfies

$$
\lim_{B\to\infty}K_{B,h,L}=0.
$$

First take `B` to infinity with `L` fixed in the finite bound. This gives
`limsup_B |W_(B,h)^grp| <= 2 pi |h|16^{-L}`. Then take `L` to infinity.
The grouped Weyl means vanish for these harmonics. A diagonal criterion
`L(B)->infinity` together with `K_(B,h,L(B))->0` would also suffice, but it
is a different estimate and has not been observed or proved here.

For the remaining fixed harmonics, the exact reverse recurrence gives
`16 Z_t=Z_(t-1) mod 1`. Thus the means at harmonics `16h` and `h` differ
by at most `2/B`, because their sums differ only at the endpoints. Repeatedly
peeling powers of `16` covers every fixed nonzero harmonic. Converting this
grouped conclusion into a statement about the original observer still
requires the established terminal-to-source transport with its stated
error and domains; this note does not replace that step or identify the
grouped bound with a Weil positivity theorem.

No finite table proves the assumption. The assumption is the new concrete
arithmetic target.

## 4. The criterion is not a universal necessity

Taking absolute values separately in older contexts can discard real
signed cancellation. The script includes a finite control at `h=1,L=2`:

$$
\mu(0,0)=\tfrac12,\qquad
\mu(0,1)=-\tfrac12 e(-1/16^2).
$$

It has `D=0` but `K=1`. This is a complex measure control, not a BBP path.

A stronger counterexample respects the reverse-radix dynamics. Let
`(D_t)_(t in Z)` be independent uniform hexadecimal digits and let

$$
Z_t=0.D_tD_{t-1}D_{t-2}\ldots\quad\hbox{in base }16.
$$

For an almost surely generic realization, every nonzero total Weyl mean
of `Z_t` vanishes: `Z_t` is uniform and the digit shift is ergodic. Define

$$
F_t=Z_{t+1},\qquad P_t=\{Z_t-Z_{t+1}\}.
$$

Both coordinates satisfy the reverse-radix relation, their sum is `Z_t`
modulo one, and the newest `F` digit is `d_t=D_(t+1)`. Because
`F_t=(Z_t+d_t)/16`,

$$
e(hP_t)e(hd_t/16)=e(15hZ_t/16).
$$

At `L=1` there is only one older context, so almost surely

$$
\lim_{B\to\infty}K_{B,h,1}
=\left|\int_0^1 e(15hx/16)\,dx\right|
=\left|\frac{\sin(15\pi h/16)}{15\pi h/16}\right|>0
$$

whenever `16` does not divide `h`. The all-harmonic cancellation of the
total phase therefore does not imply vanishing of this projected norm.

If a zero initial carry `F_0=0` is desired, replace
`F_t` by `F_t-F_0/16^t` and `P_t` by `{P_t+F_0/16^t}` for `t>=0`.
This preserves the total phase and reverse recurrences. The resulting
change to the `L=1` empirical average is bounded by
`2 pi |h| F_0/(15B)`, so its positive limit persists. This is a generic
radix-compatible joining, **not** the actual finite odd-`Q` primary orbit
and **not** a counterexample to the native source conjecture. It refutes
universal equivalence under the recurrence alone.

## 5. Finite replay and adversarial comparison

`charged_projector.py` constructs the literal source with Python `Fraction`
through `N=2049`. For each of five shells it independently constructs the
terminal split and two words:

1. the actual zero-seed word `w`;
2. the binary boundary lock `w*=[c Q^{-1}]_(16^B)` from `REVIEW.md`.

The second word is realized by changing the seed to `k/16^N`, where
`k=[w*-w]_(16^B)`. All odd-prime charge histories and the forcing remain
unchanged. It lies outside the native prepared domain `G_0={0}` and serves
as a hostile finite boundary control, not a competing zero-seed solution.

The exact checks and floating checks are reported separately:

| Check | Count | Arithmetic |
| --- | ---: | --- |
| Source recurrence steps | 2,049 | Exact rational |
| Character-selection coefficients | 256 | Exact in `Q[x]/(x^8+1)` |
| Truncation and padding identities | 23,808 | Exact rational |
| Coordinate reindexing and sign | 8,192 | Exact rational modulo integers |
| Norm factorization and signed bounds | 420 | Floating diagnostic |
| Direct projector versus factored projector | 8 | Floating diagnostic |
| Context-refinement monotonicity | 20 | Floating diagnostic |

The exact character tests cover every `h,nu` modulo `16`. For each tested
nontrivial harmonic, the oriented positive control `mu(d)=e(-hd/16)/16`
has selected component one, the sign-reversed component is zero, and a
uniform null measure has component zero. The explicit sixteen-translation
projector is compared with the factored implementation on `B=64,L=1,2`.

### Actual selected word

The following values are rounded from `charged_receipt.json`.

| B | h | K at L=1 | K at L=2 | K at L=3 | Grouped absolute mean |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 1 | 0.08326461 | 0.49927957 | 0.97182020 | 0.09070202 |
| 128 | 1 | 0.04855308 | 0.41489843 | 0.84974196 | 0.04082625 |
| 256 | 1 | 0.03046289 | 0.22224418 | 0.75075018 | 0.03198270 |
| 512 | 1 | 0.02448008 | 0.14458186 | 0.58862478 | 0.03014490 |
| 1024 | 1 | 0.01762696 | 0.13110303 | 0.42760436 | 0.01407050 |
| 64 | 7 | 0.12933959 | 0.39118010 | 0.97145647 | 0.14869433 |
| 128 | 7 | 0.03428382 | 0.30756741 | 0.78998084 | 0.06310458 |
| 256 | 7 | 0.03710138 | 0.22147417 | 0.75619675 | 0.05071168 |
| 512 | 7 | 0.04123251 | 0.15989464 | 0.58432426 | 0.03854156 |
| 1024 | 7 | 0.06593036 | 0.12333260 | 0.42206678 | 0.00851434 |

### Same-odd-charge binary boundary lock

| B | h | K at L=1 | K at L=2 | K at L=3 | Grouped absolute mean |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 64 | 1 | 0.99325878 | 0.99987265 | 0.99999999 | 0.99988837 |
| 128 | 1 | 0.99337483 | 0.99971393 | 0.99999937 | 0.99972679 |
| 256 | 1 | 0.99340352 | 0.99979929 | 0.99987788 | 0.99981867 |
| 512 | 1 | 0.99303633 | 0.99994439 | 0.99997728 | 0.99997323 |
| 1024 | 1 | 0.99359289 | 0.99995737 | 0.99998920 | 0.99998408 |
| 64 | 7 | 0.71099778 | 0.99392737 | 0.99999952 | 0.99482550 |
| 128 | 7 | 0.72474714 | 0.98864832 | 0.99996900 | 0.98993361 |
| 256 | 7 | 0.71929169 | 0.99271534 | 0.99484298 | 0.99395530 |
| 512 | 7 | 0.69250045 | 0.99743964 | 0.99895952 | 0.99882497 |
| 1024 | 7 | 0.71478237 | 0.99802945 | 0.99949431 | 0.99931589 |

At the displayed scales the diagnostic distinguishes the actual word from
the deliberately locked boundary control. It does not establish a decay
rate. In particular, the actual `h=7,L=1` norm rises from about `0.0343` at
`B=128` to `0.0659` at `B=1024` while the total mean falls. This is consistent
with the logical distinction between the sufficient norm and the signed
quantity it bounds. The receipt also retains older-context and singleton
counts, because a near-unit norm at larger memory can simply reflect sparse
occupation.

## Verdict and next discriminating target

The exact charged projector is valid with the declared translation and
Fourier signs. It sharpens the proposed finite target to a norm at most
one and gives an exact sign-flipping defect bound without a small
denominator. The finite source/control comparison survives the recorded
orientation, null and boundary controls.

The unresolved target is a source-specific estimate on the joint sums
`S_h(o)`, or on the corresponding anti-shift defect, at fixed memory.
Pure local recurrence, odd-prime charge preservation, uniform boundary
averaging and total-phase normality alone do not supply that estimate.
A next verdict-changing probe would derive an inequality from the literal
zero-seed source that constrains these joint sums and fails on the locked
boundary control. Repeating the finite table at larger clocks would remain
a diagnostic, not that derivation.
