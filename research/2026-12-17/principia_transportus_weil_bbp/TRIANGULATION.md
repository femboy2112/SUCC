# Recent RH proof triangulation — 2026-12-17

This is a dated source review, not an independent formal replay of the
external theorems. Do not treat different expositions of one codebase
as independent mathematical proofs. We distinguish proof checking, source
authentication and explanation of the mechanism.

## 1. Primary status and verified scope

- Levent Alpöge, [announcement, November 20](https://alpo.ge/remark.pdf):
  reports the AI-assisted discovery and finite-field/Stepanov ancestry,
  extending to Dirichlet L-functions. Not a full human-readable argument.
- [Lean FRO / Mathlib Initiative joint statement, November 21](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/):
  certifies the classical formal theorem against Mathlib's statement
  with comparison, rebuild and independent kernels. This is materially
  stronger than a typical announced proof. Their proof object is the
  reference, not SUCC's.
- [Andrew Sutherland MIT verification log](https://math.mit.edu/~drew/grh/),
  November 27: 175,187 modules, statement comparisons, core-only axiom
  dependencies, sandboxed rebuild, independent checkers. Michael
  Rubinstein's [Waterloo verification and expository index](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)
  reports additional checks, including the Sernau compact proof.
  Independent checkers of one proof supply verification diversity,
  not multiple independent mathematical inventions.
- [Clay Mathematics Institute, December 4](https://www.claymath.org/news/millennium-prize-problems-update/):
  recognizes the formal proof announcement and distinguishes the
  ensuing mathematical understanding and prize-evaluation process.
  No claim here that a Millennium prize was awarded. SUCC's own RH
  flag measures its own proof, not the world's external theorem status.

## 2. What actually seems load-bearing

Michael Rubinstein, [61-page exposition v1.5.15, revised Dec 11](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf),
§§1–14, especially introduction and Sections 8–10. The explanatory
article reduces RH to one-sided weighted prime error and derives
that bound from three substantial imported theorems A/B/C.
The arithmetic proof uses theta derivatives with complex multiplication:
their finite-place divisibility provides a saving, while the Gaussian
norm and period normalize their archimedean size. Independent vectors
and a product-formula volume lower bound force the saving to be
small after iterated lifts. The useful comparison for us:

| External mechanism | Native SUCC candidate | Mismatch / actual obligation |
|---|---|---|
| Landau positivity for smoothed inert-prime remainder | WBT-01 exact Riesz window on genuine prime powers | Need unconditional one-sided upper bound; not implied by loop unitary symmetry. |
| CM derivative divisibility with Frobenius matching | Literal fresh pole primes in WBT-02 and mixed P/Q WBT-03b | BBP primes give CRT character factors, not CM derivative divisibility or an integral automorphic lift. |
| Gaussian norm and common main-term normalization | GCF heat carrier, exact 4D radial mixture, and AR signed completion | No identification of BF radial density with automorphic periods or signed Weil measure. |
| Many independent lifts | TEX finite marked fusion; WBT-03 martingale | Need an actual rank/spanning certificate for lift family; cloning an address is not independence. |
| Product formula and lower volume constraint | WBT-04 explicit cyclotomic norm; WBT-07 abstract accounting | Need a bound at the distinguished embedding, or uniform upper and global lower bounds for actual RH witnesses. |
| Square-root iteration balance | WBT-07 quantitative hypothetical budget | Need to derive costs; m≈sqrt(x) is not itself a proof. |

The 61-page article states rather than proves A, B, C in full;
the principal reliance is the checked Lean corpus. We read the
exposition/overview, not the whole 17-million-line archive, and ran
no external Lean proof. We do not import A/B/C into SUCC's claims
or claim to have replicated them. The repeated-lift power budget
in WBT-07 is our elementary abstraction of the accounting pattern,
not a transcription of the precise external estimates.

## 3. Independent rival: spectral approach

Alessandro Maria Masullo, *The Music of the Primes*. See
[community formalization README, Dec 14 status](https://github.com/mccorvie/riemann-masullo/blob/main/README.md).
The December 7 revision remains dependent on the unresolved
`positiveWidthIdentity_awaited`, with Chapters 12–13 under revision.
Do not use its main result as a theorem. Earlier draft audit
([exact counterexamples, November version](https://github.com/dvgyl/masullo-grh-proof-audit))
raises trace/projection/normalization problems; it must not be applied
without version distinction to a revised manuscript. This provides a
genuinely distinct spectral mechanism and useful falsification lesson:
an authentic completed trace, at all needed widths, is load-bearing.
Our analogue is the identity of the entire completed signed Weil form
with a native positive form, not merely identification of spectra
or positive heat kernels.

## 4. Established comparators and boundaries

- Weil's criterion, see M. Suzuki,
  [Aspects of the screw function corresponding to the Riemann zeta-function](https://doi.org/10.1112/jlms.12785),
  §3.2: positive-definite completed Weil distribution is equivalent
  to RH. AR-06 retains the correct signed terms and test convention.
- Classical prime number theorem and its progression variant, with
  RH/GRH error bounds: [IAS lecture III](https://publications.ias.edu/sites/default/files/lecYW_0.pdf).
  Use classical RH for all prime births and fixed-modulus Dirichlet
  GRH for the sharper bound on the P-only progression.
- David Bailey and Richard Crandall,
  [On the Random Character of Fundamental Constant Expansions](https://doi.org/10.1080/10586458.2001.10504441),
  Experimental Mathematics 10 (2001), 175–190. Their dynamical
  normality route is conditional on a distribution hypothesis;
  neither this nor the recent formal RH verification automatically
  settles the selected normality hypothesis.
- The distinction between averaging over CRT/Galois initial phases
  and the actual source already appears in SUCC's [CSS](../../../docs/CLAIM_SUPPLEMENT_CYCLOTOMIC_SELECTED_SOURCE.md)
  and [XB](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md).
  The present martingale differs by revealing actual source fresh-prime
  coordinate births on the selected rational tape, uniformly conditional
  on the complement, and applies to an explicitly phase-sewn determinant.

All outside status reports were read December 17 via web retrieval;
article and tool scope as specified above. No use of nontrivial zero
positions, digit fits, or claimed numerical zero verification.
