# PRINCIPIA DISINTEGRATIONIS

## Authentic current records, hidden history, and the protected signed diagonal

**Research draft, 2026-12-09.** This packet connects the observer–talisman
causal-rail proposal to the recent source-specific interference, full-carrier
observation, and complementary-current results. It adds a quantitative theorem
for the **actual** source: almost every admissible prime chart has individually
uninformative rails but nearly maximal conditional dependence once the observer
is given a short authenticated record reconstructing their sum.

It also gives an exact reversible history register, a Green-power information
balance, and a spectral-birth decomposition. These identify what an arithmetic
mixing proof must control. **The selected chronological cancellation estimate
and pi normality remain OPEN.** No physical quantum evolution, Lorentzian metric,
or geodesic selection theorem is inferred from the arithmetic representation.

The strongest faithful version of the proposal is:

> The natural source path carries a reversible history into hidden coordinates.
> A finite observer learns through coupled source rails. Normality would mean
> that the decoded information has the uniform temporal law along that actual
> path, even though sufficiently informed observers can reconstruct its digits.

That version has exact mathematical content. The extra assertion that an
infinite number of hidden rails automatically produces that temporal law is
refuted by explicit fixed-output channels and locked histories below.

## 1. Connection to the newest work

| Existing packet | What is retained | What this packet adds |
|---|---|---|
| [#807 NOETHERIS](https://github.com/femboy2112/SUCC/pull/807) | A source-native Fourier/path compiler with the zero anchor and every source phase | Exact distinction between alternative Fourier representations and independently sampled histories; source-selector cost |
| [#819 DILATATIONIS](https://github.com/femboy2112/SUCC/pull/819) | Causal lead, scale transport, and the contractive backward communication band | A separate forward-screen expansion calculation, with the operator direction declared |
| [#820 INTERFERENTIAE](https://github.com/femboy2112/SUCC/pull/820) | Almost-all genuine prime chart law, suppressed off-diagonal sector, paid information aperture | Conditioning on the actual current record, with a source-specific total-variation estimate and explicit alphabet/lead costs |
| [#821 TALISMANIS](https://github.com/femboy2112/SUCC/pull/821) | Full additive solenoid, native hidden binary fiber, cofinal observation repair | Exact hidden-history register, source-corrected transfer, and observation/transport commutator |
| [#822 TRANSVERSALIS](https://github.com/femboy2112/SUCC/pull/822) | Bounded integer current, cross-scale gluing, local decoder, finite forgetting | Conditional Green-power balance and unique birth sector for every instantaneous screen character |

The exact donor commits and theorem dependencies are recorded in
[PROVENANCE.md](PROVENANCE.md). Donor packets #819–821 were read at those
commits; they are not silently merged into this branch. This packet is stacked
on #822 and does not rewrite the preserved source or prior theorem statuses.

## 2. Keep the selected arithmetic object fixed

The literal source is

\[
R_0=0,\qquad R_{n+1}=16R_n+g(n+1),
\]

\[
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}
     -\frac{15}{8n-3}-\frac{15}{8n-2}.
\]

Its completed phase is \(y_n=\{16^n\beta\}\), with
\(\beta=15\pi/16\). The inherited completed-orbit criterion identifies its
equidistribution with the base-16 normality target. The original zero seed,
selected numerators, signed CRT sectors and chronological sample are retained.

From #822, split \(R_n=z_n+a_n+e_n\), where \(a_n\) is the complete
3/5-primary fraction, \(e_n\) its complementary fraction, and \(z_n\) the
actual integer sector. The signed current and decharged screen are

\[
D_j=z_{2j+3}-256z_{2j+1}\in\{-1,0,\ldots,517\},\qquad
v_j=[z_{2j+1}]_{16^j}.
\]

They obey exactly

\[
v_{j+1}=[256v_j+D_j]_{16^{j+1}}.
\]

The actual current block

\[
T_{k,L}=(D_k,\ldots,D_{k+L-1}),\qquad
s(T_{k,L})=\sum_{r=0}^{L-1}\frac{D_{k+r}}{256^{r+1}}
\]

reconstructs \(y_{2k+1}\) in circle distance within
\(\epsilon_L=C_0 256^{-L}\), \(C_0=2+\tau_3\). Its observation cost is a
leader \(2L\) source steps ahead. These are authentic finite records; they
are not independent random innovations. Finite probabilities in this packet
mean uniform sampling of a declared finite set of actual clock values.

## 3. New arithmetic theorem: a decoded sum binds its two rails

[CURRENT_CHART.md](CURRENT_CHART.md), RC-1–5, combines the actual current
decoder with the old-prime bank and the Bourgain–Chang input of #820.

Sample \(k=K,\ldots,2K-1\), using terminal source clock \(4K+1\). In every
genuine one-prime chart let \(U_p,V_p\) be the two rail bins at resolution
\(M\). They include the actual prime charge and authenticated binary
complement. Fix \(0<\varepsilon<1\). There exist positive constants
\(a,\lambda,\xi\), with

\[
L=\left\lfloor\frac{a\log K}{\log519}\right\rfloor,
\qquad 2\le M\le K^\lambda,
\]

such that, outside at most \(\lceil K^\varepsilon\rceil\) primes in a bank
of size \((10+o(1))K/\log K\), simultaneously for all paid \(M\),

\[
\boxed{
\operatorname{TV}\!\left(
\mathcal L(T,U_p,V_p),
\mathcal L(T,U_*,S_*-1-U_*)
\right)=O(K^{-\xi}).}
\]

Here \(U_*\) is uniform modulo \(M\) independently of the actual \(T\),
and \(S_*=\operatorname{Round}_M(s(T))\). Rounding is a comparison-law
construction with at most two possible outputs for each record. It does not
randomize the source. The source record, output and selected numerator are
untouched.

Writing the total-variation error as \(\delta_K\), the information bounds are

\[
I(U_p;T),I(V_p;T)
\le\delta_K\log M+h_2(\delta_K)=o(1),
\]

\[
\boxed{I(U_p;V_p\mid T)
\ge\log M-\log2-4\delta_K\log M-3h_2(\delta_K).}
\]

The same record tells the observer almost nothing about either individual rail,
yet forces the pair to compensate nearly maximally once their sum is known.
This holds **whether or not pi is normal**. Under normality, unconditional
dependence can tend to zero at fixed \(M\), while the displayed conditional
dependence remains large.

More precisely,

\[
I(U_p;V_p\mid T)-I(U_p;V_p)
=I(T;S_*)+O(\delta_K\log M+h_2(\delta_K)).
\]

This is an arithmetic version of information available only from the paired
rails. It also changes the proposed proof target: after a reliable output
record is disclosed, conditional rail independence is not the desired property.
The missing estimate concerns the distribution of the decoded sums **across
actual record values**.

The proof pays the stride \(16^{2k+1}\), the full \(519^L\) transcript
dimension, Fejer smoothing, bin boundaries, terminal tails, and the leader's
access. The exceptional set may change with \(K\); a specified prime is not
individually certified. No numerical onset or effective exponent is claimed.

## 4. The observer's bookkeeping has an exact Green-power law

Let \(\Phi\) be the complete Bernoulli Green feature,

\[
\langle\Phi(x),\Phi(y)\rangle=B_2(\{x-y\}),\qquad
\|\Phi(x)\|^2=\frac16.
\]

On an actual finite clock sample define
\(m_L(T)=\mathbb E[\Phi(y)\mid T_{k,L}]\), and separate three quantities:

\[
R_{K,L}=\mathbb E\|\Phi(y)-m_L(T)\|^2,
\]

\[
V_{K,L}=\mathbb E\|m_L(T)-\mathbb E\Phi(y)\|^2,
\qquad J_K=\|\mathbb E\Phi(y)\|^2.
\]

[HISTORY.md](HISTORY.md), H5–H7, proves

\[
\boxed{\frac16=R_{K,L}+V_{K,L}+J_K,
\qquad 0\le R_{K,L}\le C_0 256^{-L}.}
\]

These are, respectively, unresolved variation within records, variation between
resolved records, and the statistical mean energy. The proof uses conditional
projection and the exact metric
\(\|\Phi(x)-\Phi(y)\|^2=2d(1-d)\). It is uniform in the finite sample.

At a fixed sample, extending the observer's record gives the exact increment
law

\[
\boxed{R_{K,L}-R_{K,L+1}
=\mathbb E\|m_{L+1}-m_L\|^2
=V_{K,L+1}-V_{K,L}.}
\]

The empirical \(J_K\) does not change. Better knowledge moves power from
unresolved uncertainty into resolved distinctions. It cannot change the
frequencies of the already selected trajectory.

On the authenticated shells, for any accessible schedule \(L(K)\to\infty\),

\[
J_K\to0\quad\Longleftrightarrow\quad V_{K,L(K)}\to\frac16.
\]

This is a valid Green-variance criterion even when the record depth grows.
It is **not** a moving-depth maximum-Shannon-entropy assertion. At \(N\)
observed hexadecimal digit windows of length \(m\), entropy is at most
\(\min(m\log16,\log N)\); no sequence can evade that sample budget.
The reconstruction residual \(R\) is also distinct from the earlier signed
primary/complement residual: reducing one does not establish decay of the other.

## 5. Hidden rails can literally store the realized past

On the dyadic solenoid, the canonical coordinates \(0\le x<1\),
\(z\in\mathbb Z_2\) give the exact reversible step

\[
d=\lfloor16x\rfloor,\qquad
(x,z)\longmapsto(16x-d,16z-d).
\]

Its inverse reads \(d=[-z']_{16}\), then divides \(x'+d\) and \(z'+d\)
by 16. For every initial hidden state and every \(L\le n\),

\[
[-z_n]_{16^L}=[\lfloor16^n x_0\rfloor]_{16^L}.
\]

The latest \(L\) digits removed from the real tail are recorded in the hidden
coordinate. Four bits of branch capacity cross into this register each step.
Normality requires uniform **temporal use** of every fixed register aperture.
The zero orbit has the same capacity and writes only zeros.

This is a declared natural-extension lift of the completed real orbit.
[TRANSFER.md](TRANSFER.md), RT-2, calibrates it against #821's actual rational
source lift: real tail completion leaves an exact binary forcing term. The
two hidden coordinates are not silently identified. The native hidden fiber
is invisible to all forward real readings under the same forcing, but its
low bits distinguish backward branches. Cofinal full-carrier observation and
uniform real-output statistics remain different obligations.

## 6. Why repeated rail scrambling preserves the critical modes

Adding a genuine prime chart, after the explicitly paid completion, acts as

\[
(X,F^\sharp)\longmapsto(X+\eta,F^\sharp-\eta).
\]

For a balanced averaging channel, the joint character \(e(uX+vF)\) receives
the multiplier \(\widehat\nu(u-v)\). Every target diagonal \(u=v=h\)
has multiplier **one**. Haar averaging can suppress every off-diagonal
character and make both marginals uniform while preserving every output
statistic exactly. Repeating these channels cannot alter that fact.

The finite controls include the actual CRT source and a matched-primary lock.
Balanced translations preserve both output histograms and exact Green energies.
Independent translations uniformize both sources because they change the sum;
they are not a source-preserving normality argument.

[PATHS.md](PATHS.md) makes the parallel path-integral point. The inherited
Fourier path sum is indeed an exact representation of a BBP-related computation.
Its permitted dual labels retain the selected source phase; their multiplicity
is canceled by normalization. Orthogonality of characters under Haar does not
make their values orthogonal at the selected source point. A simple quantum
comparison also shows that complete dephasing preserves possibly unequal
populations. No physical quantum realization of BBP is assumed.

## 7. Small spectral births can grow into fixed observable modes

Let \(\lambda_j\) be the uniform \(16^j\)-screen and
\(\nu_j=(K_j)_*\lambda_j-\lambda_{j+1}\), where
\(K_j(v)=[256v+D_j]_{16^{j+1}}\). Then

\[
\widehat\nu_j(h)
=e(hD_j/16^{j+1})\mathbf1_{16^{j-1}\mid h}
-\mathbf1_{16^{j+1}\mid h},
\]

\[
J(\nu_j)=\frac{1-16^{-4}}{6\,16^{2j-2}}.
\]

Despite this small birth energy, after transport to screen \(C\), every
non-grid-invisible character \(h\) receives its entire instantaneous phase
from exactly one birth:

\[
\boxed{j=\left\lfloor\frac{C+v_{16}(h)}2\right\rfloor.}
\]

The transported valuation sectors are Green-orthogonal and sum exactly to
the full instantaneous discrepancy. Forward circle pushforward can amplify
the Green norm by 16 per step. This differs from both unitary full-solenoid
transport and the previously contractive backward communication operator.
The spaces and directions are different.

[SPECTRAL_BIRTHS.md](SPECTRAL_BIRTHS.md) supplies the complete proof. It blocks
the inference that exponentially small untransported defects force decay.
Instantaneous screen energy remains large even for a normal orbit; the target
is the energy of the **chronological average**, where signed phases can cancel.

## 8. The remaining arithmetic theorem, now more sharply specified

For each nonzero fixed integer \(h\), the outstanding estimate can be written
using the actual bounded-current records:

\[
\lim_{L\to\infty}\limsup_{K\to\infty}
\left|\frac1K\sum_{k=K}^{2K-1}e\!\left(
h\sum_{r=0}^{L-1}\frac{D_{k+r}}{256^{r+1}}
\right)\right|=0.
\]

The positive decoder tail and the inherited odd-clock/shell criterion make
this a source-faithful normality target. It must preserve the original
numerator, zero anchor, current signs and time order. The new current-chart
theorem controls rails **within** each paid record; this estimate controls
how the decoded record phases balance **across** the chronological sample.

[INFORMATION.md](INFORMATION.md) also gives the exact carry-vertex law

\[
\log M-H(Z)=\log M-H(A\mid T)
 +I(A;F,C\mid T)-I(Z;F,C\mid T)-I(Z;T).
\]

Thus the relevant cost is a net information change, with the observer's
already-acquired output information subtracted. Extensive total coupling alone
does not certify bias. A balanced hidden-rail reference and a small actual
conditional relative-entropy cost would be a valid sufficient route, but
those source-specific estimates remain unpaid. Infinite rail count and complete
history reconstruction do not substitute for them.

The next verdict-changing proof would bound the actual signed current-block
averages above, or derive a source-specific upper bound on the net information
cost that survives the exact transport. A successful bound must fail on the
locked comparison tapes rather than destroying their output by averaging.

## 9. Proofs, controls, and validation

The [claim ledger](CLAIMS.md) distinguishes local derivations, imported
classical inputs, finite observations, refuted implications, and the remaining
open estimate. [VALIDATION.md](VALIDATION.md) records executed gates and replay
commands. The probes use exact integers, rational arithmetic, cyclotomic
coefficient identities, and rational prime-log entropy vectors; displayed
decimals are diagnostics only.

The root and three same-model collaborators used separate arithmetic,
information, Fourier, and finite-measure derivations. Their agreement is not
external refereeing or formal proof-assistant verification. All raw receipts,
mutation controls and source hashes are retained. No finite run certifies the
asymptotic exponent in RC-2 or the missing normality theorem.
