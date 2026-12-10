# Principia Transversalis — the authenticated complementary cross-spectrum

**Research draft over #818, frozen parent
`8ff7af641e65c45b4503fa99e7cefb8444503dc2`.** This packet adds exact
source arithmetic, a registration scarcity theorem, a sharp finite spectral
certificate, and executed discriminating probes. **The selected asymptotic
decay estimate and pi normality remain OPEN.** No external-referee or formal
verification claim is made.

## The result that changes the next attack

The complementary words at different observer scales are not free choices.
After removing the retained 3/5 primary register, they obey an exact common
source recurrence:

\[
 v_{B+1}=[256v_B+D_B]_{16^{B+1}}.
\]

The current `D_B` is an explicitly defined integer from the **actual**
zero-seed CRT fields. It lies in `[-1,512]` for `B>=4`. This gives a finite
source-consistency test that the independently reset reciprocal lock fails.
The source current is not eventually periodic. These are arithmetic
restrictions, not conclusions inferred from an apparent noisy plot.

Two different initial screens driven by the same current agree exactly
after a finite number of scale steps. Nevertheless the normalized real
screen obeys an expanding map. The observer can lose old register ambiguity
without having established the distribution of the continuing input.

The strongest useful local readout is

\[
 X_k=\sum_{r\ge0}\frac{D_{k+r}}{256^{r+1}}
     =a_{2k+1}+e_{2k+1}+T_{2k+1},\qquad
 \{X_k\}=\{16^{2k+1}\beta\},\quad \beta=15\pi/16.
\]

Its length-`L` truncation has the **positive**, explicitly bounded error

\[
 0<X_k-\sum_{r<L}\frac{D_{k+r}}{256^{r+1}}
   =256^{-L}X_{k+L}
   <(2+\tau_{2k+2L+1})256^{-L}.
\]

Thus a finite block of authenticated currents gives a certified delayed
phase measurement. The next proof should control the statistics of these
specific current blocks, or the equivalent selected cross-spectrum. It
need not prove that the signed current symbols themselves are iid or
uniform, which is a different and unjustified demand.

The [finite communication theorem](COMMUNICATION.md) makes the observer
schedule concrete: a leader `2L` source steps ahead certifies a length-L
current decoding. K overlapping reports share just `K+L-1` bounded
integers. Choosing `L=O(log K)` pays the error of a shrinking temporal
band while keeping this simple shared payload linear in K.

## What was proved and what was rejected

| Result | Scope | Proof / evidence |
|---|---|---|
| Exact aperture gluing, bounded current, sharp finite forgetting, error transport | Original rational four-pole source | [GLUING.md](GLUING.md), exact primary/complement source retained |
| Source current cannot be eventually periodic; moving reciprocal lock injects wrong currents | Original source, with irrationality of pi | [GLUING.md](GLUING.md) |
| Short local decoder and exponentially accurate real-phase transport | Original source | [GLUING.md](GLUING.md) |
| Logarithmic leader gap and shared current-packet spectral certificate | Original source, declared finite resolution | [COMMUNICATION.md](COMMUNICATION.md) |
| Only a sparse fraction of relative registrations can maintain a strong interaction | Every complementary tape, with the inherited primary Fourier estimate | [REGISTRATION.md](REGISTRATION.md) |
| Entire observer-bank census without an independence assumption or union factor | Nonnegative summable channel weights; one common registration | [REGISTRATION.md](REGISTRATION.md) |
| Optimal-order finite near-zero-band error `O(1/(B delta))` | Every bounded Hilbert-valued tape | [LOCALIZATION.md](LOCALIZATION.md) |
| Authentic completed-orbit spectral intervals | Finite shells 64 through 1024; exact arithmetic with rigorous tails | [CERTIFICATES.md](CERTIFICATES.md), [dc_receipt.json](dc_receipt.json) |
| Broad marginal spectra do not imply small selected interaction | Exact flat-spectrum chirp and literal matched-primary lock | [REGISTRATION.md](REGISTRATION.md) |
| Bounded aperiodic current and finite forgetting do not imply normality | Explicit changed-current Thue–Morse construction | [GLUING.md](GLUING.md), [AUDIT.md](AUDIT.md) |
| No finite attractor, full support, and positive entropy still permit a trapped statistical mode | Explicit biased diffuse invariant law | [COUNTERMODELS.md](COUNTERMODELS.md) |
| Two simple complementary digit predictors fail on fresh shells | Only the declared predictor grammars and finite bank | [PROBE_PLAN.md](PROBE_PLAN.md), [registration_receipt.json](registration_receipt.json) |
| Actual selected current-block cancellation | **OPEN** | Exact target below; no status promotion |

## The cross-spectrum, with the registration retained

For one primary/complement echo, write

\[
 r_s=B^{-1}\sum_t A_tF_{t+s},\qquad
 \widehat A_k=B^{-1}\sum_t A_t e(-kt/B).
\]

Finite Fourier orthogonality gives the exact identity

\[
 \frac1B\sum_s|r_s|^2
 =\sum_k|\widehat A_{-k}|^2|\widehat F_k|^2
 \le\max_k|\widehat A_k|^2.
\]

The audited CM-TILT estimate makes the right-hand side
`O(B^(-1/3) log^2 B)` in its stated polynomial echo aperture. For every
fixed threshold, coherent registrations therefore occupy a vanishing
fraction of the delay circle. The same bound survives a common weighted
bank of observer lags and harmonics.

The authentic vertex is the distinguished registration `s=0`. The census
does not prove that it avoids the exceptional set. The chirp control has
perfectly flat marginal Fourier powers and exactly one perfect trap at
`s=0`; the bound is sharp. A common clock translation preserves the
interaction, whereas shifting just the complement changes it. Correct
timestamp transport at the E-Tower preserves this distinction.

This is why randomizing delivery delays, multiplying the number of reports,
or displaying broad marginal spectra does not prove the missing estimate.
The observer fleet can relay and authenticate the actual statistic. It
cannot replace that statistic by a more favorable ensemble average.

## A sharper finite screen certificate

Let `v_n=Phi(y_n)`, with the complete Green feature and
`<Phi(x),Phi(y)>=B_2({x-y})`, so `C^2=1/6`. Define

\[
 J_B=\left\|B^{-1}\sum_{n\in S_B}v_n\right\|^2,\qquad
 d\sigma_B(\theta)=B^{-1}\left\|\sum_{n\in S_B}v_ne(-n\theta)\right\|^2d\theta.
\]

The new analytic aperture theorem is

\[
 \boxed{J_B\le \sigma_B(\|\theta\|\le\delta)
                    +\frac{2}{3B\delta}.}
\]

The numerical constant can be sharpened; the displayed form is rational
and convenient for certificates. The order `1/(B delta)` cannot be
improved for general bounded tapes, as the constant-tape example proves.
This improves #818 CM-04's `O((B delta)^(-2/3))` remainder.

The proof uses a symmetric positive analysis kernel. It is a certificate
computed from a finite completed tape, not a proposal to transmit messages
backwards in time. A finite causal cascade of running averages achieves
`O(log(B delta)/(B delta))` with its delay explicitly paid.

## A concrete arithmetic target, expressed in local current blocks

Put

\[
 X_{k,L}=\sum_{r=0}^{L-1}D_{k+r}256^{-r-1},\qquad
 A_{K,L}(h)=\frac1K\sum_{k=K}^{2K-1}e(hX_{k,L}).
\]

The source-positive tail gives

\[
 \left|A_{K,L}(h)-\frac1K\sum_{k=K}^{2K-1}e(hy_{2k+1})\right|
 \le 2\pi|h|(2+\tau_3)256^{-L}.
\]

Consequently the following is an exact equivalent formulation of the
remaining source theorem:

\[
 \forall h\ne0:\qquad
 \lim_{L\to\infty}\limsup_{K\to\infty}|A_{K,L}(h)|=0.
\tag{T-CURRENT}
\]

Indeed the displayed uniform error proves equivalence to Weyl cancellation
of the base-256 subsequence; base-16 and base-256 normality are equivalent,
and the fixed rational scaling between beta and pi is the inherited
normality-preserving map. A proof may restrict to `256` not dividing `h`:
the relation `y_(2k+3)=256y_(2k+1) mod1` changes a shell sum at frequency
`h` to the one at `256h` with at most two endpoint terms. Fix the harmonic
before the shell limit. The statement is an equivalent **target**, not a
bound established by this packet.

A concrete sufficient lemma would bound `|A_(K,L)(h)|` by
`epsilon_h(L)+o_(K->infinity)(1)`, where `epsilon_h(L)->0`, from the literal
CRT fractions defining `D`. The fractions `e_n=u_n/E_n` must remain in the
argument. Removing them would discard the selected complementary source.

## Research decision and failure products

The live object is the signed product at the authenticated vertex; the
observable is its Green/DC power. The proved primary estimate controls
every relative registration on average. The residual is a possible
exceptional selected registration. More marginal mixing estimates cannot
alone remove it: the exact chirp and matched-primary lock survive them.

| Candidate | Verdict for the next phase |
|---|---|
| Extend a small temporal Fourier predictor | Two fixed dictionaries fail the holdouts; no universal impossibility claimed |
| Force mixing from bounded carry state / initial-state forgetting | Refuted as a general mechanism by the aperiodic changed-current control |
| Average observer delays as if they were independent registrations | Changes the observable unless a source-preserving transport identity is proved |
| Derive selected finite-block estimates for the authenticated current | **Chosen arithmetic attack**; preserves the full numerator, new exact local decoder, can fail against explicit countercurrents |
| Improve finite near-DC certificates | Completed to optimal general order; useful calibration, does not replace the arithmetic estimate |

The first probe for a proposed current estimate is the actual-vs-lock
gluing test, followed by the Thue–Morse and diffuse biased controls. The
first theorem target is a nontrivial source-specific bound on `A_(K,L)(h)`
at one paid growing resolution. The profound target is T-CURRENT for every
fixed nonzero harmonic. A useful failure is an explicit family obeying
every proposed weaker current restriction while retaining a nonzero mode;
such a family identifies the information still missing from the estimate.

## Repository and review

Read [CLAIMS.md](CLAIMS.md) for status/quantifier boundaries,
[PROVENANCE.md](PROVENANCE.md) for exact dependencies and primary
literature, and [VALIDATION.md](VALIDATION.md) for executed checks and CI
scope. The autonomous agents used the same model; their derivations and
implementations differ, but their agreement is not an independent external
witness. Corrections and negative outcomes are retained.

Changes are additive research material, one ledger navigation entry, and
a regenerated discovery catalog. The original source implementation,
archives, and workflows are
unchanged. This is a draft continuation, not a merge or release.
