# External comparison: constantterm/gln (30 December 2026)

## What actually landed

The relevant recent submission is the anonymous number-field
Langlands reciprocity GL_n Lean library, not the 2024 geometric
Langlands proof. Source:
* https://github.com/constantterm/gln/tree/2e2c0bfdd88e
* Challenge at the audited snapshot:
  https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Challenge.lean#L37621-L37779
  (connector blob SHA 5fce885445240d6c0f0cdb621c71ea8cbc56a400;
  inspected lines 37615–37779, not the entire 18M-line proof).
* Andrew V. Sutherland's independent verifier report,
  https://math.mit.edu/~drew/gln/ (snapshot updated
  2026-12-30 15:40 UTC), records six of eight checks passing,
  two no-verdict due to the size limit of con-ron, none rejected.
  It verifies the submitted statements at commit 2e2c0bfdd88e,
  with the reported standard axioms, as specified in the comparator
  challenge; it does not identify the custom definitions with
  the established mathematical conjectures.
* Martin Raum, “Langlands reciprocity and related conjectures
  in the Lean repository constantterm/gln” (statement interpretation,
  not proof audit), https://hexagonmath.org/pdf/2612.12112v1 ,
  especially §§1.3, 2.4, 4.1, 5.3 and Appendix B.1.

The primary Challenge lines show Results.words includes local
correspondence existence, dictionary/period and local-global
comparisons, multiplicity one and Flath decomposition. The
galois_to_automorphic and automorphic_to_galois declarations
have explicit local-correspondence hypotheses. Results.
riemann_hypothesis_standard_and_pairs includes the standard
Mathlib RiemannHypothesis as a conjunct, unlike a name-only
analogy. The statements use custom definitions; the comparator
challenge itself marks results with sorry by design, while
the separate library is what Sutherland checked. Do not confuse
a challenge placeholder with evidence that the submitted proof
is missing. Conversely, no independent SUCC audit of the
whole proof or of the foundational definitions was performed.

The direct external-source inquiry is therefore **CORROBORATED
as to audit status and the statement text**, not a declaration that
every classical Langlands conjecture or even every intended
interpretation has now been independently verified.

## Genuine overlap, not an imported theorem

1. **Local-to-global correspondence and precise provenance.**
   Classical Langlands relates appropriate Galois/Weil–Deligne
   parameters and automorphic representations (and their local factors).
   The submitted dictionary explicitly asks for compatible
   local/global structures and comparison results. In SUCC,
   historical odd conductors, signed Gamma transports, local prime
   units and the real-clock readout have an explicit finite dictionary.
   EC-01/02 prove actual readout product/diagonal-pullback and
   CRT-fiber realization identities. Both architectures care about
   preserving the data under transport, rather than treating matching
   low-dimensional summaries as equality of objects. They are NOT the
   same categories, nor do we have an automorphic representation
   attached to the BBP tape.

2. **Multiplicities and selected witnesses.**
   The submitted Results.words includes a multiplicity-one
   assertion conditional on a valid correspondence; the actual
   condition and local representations must be realized by the
   same witnesses. Our rank formula counts readout constraints,
   while EC-04 demonstrates rare but large obstructions in the
   same congruence fiber. An analogue of an adequate
   distinguished/faithful coefficient functor could distinguish
   the fixed section, but mere uniqueness of the original zero
   history is not enough to give small congestion. Need a norm
   bound on the actual evaluation, not just an injective functor.

3. **Keep the ramified/carry data.** Raum's introduction notes
   cofinite Frobenius agreement need not determine inertia
   invariant dimensions at a ramified place; the custom tensor
   comparison also has further classical comparison debt (§1.3).
   This is analogous in *logical architecture*, not a mathematical
   correspondence, to CC's dual equality vs witnessed chronology,
   and EC's prime-unit agreement vs full signed raw quotient.
   Preserve both local primary/complement and unwrapped winding.
   A categorical bridge must be natural on actual arrows and
   retain exceptional and boundary data, not only generic factors.

4. **Spectral identification is load-bearing.** Raum §5.3 describes
   an isometric Hilbert realization whose spectral multiplicities
   are identified with analytic orders of a completed zeta function
   on a common witness. This echoes SUCC's long-standing wish to
   construct a causal arithmetic Hilbert realization and then
   establish the genuine spectral/source identification. Isometry by
   itself does not prove that an arbitrary physical covariance or
   finite observable realizes the required orders. The challenge's
   other RH statement actually contains Mathlib RH; check its own
   proof provenance, not only the spectral analogy. For our BBP
   target, RO already supplies the exact Fourier/collision bridge;
   the missing estimate is the SELECTED zero-origin excess, not
   another generic spectral dictionary.

5. **A transferable proof-engineering discipline.** Split verification
   into (i) construction, (ii) exact naturality, (iii) realization/
   comparison with the authentic classical inputs, (iv) quantitative
   rigidity at the selected object, and (v) final target bridge.
   Source-pin and explicitly type the comparison. This is compatible
   with SUCC's categorical-first orientation; EC-01–05 implement
   (i)–(iii) for the finite readout and pay a distributional estimate,
   but leave the pointwise part of (iv) open. A future Lean challenge
   should state the authentic U_0=0, the four exact poles, all
   quantifiers and RO-R explicitly rather than just give theorems
   suggestive names. Include countermodel negative tests.

## Distinct earlier result

Gaitsgory–Raskin and collaborators' geometric Langlands proof over
characteristic-zero curves is a separate body of work:
https://arxiv.org/abs/2405.03599 (construction of the geometric
Langlands functor), https://arxiv.org/abs/2409.09856 (multiplicity
one for irreducible local systems completing the proof).
The candidate SUCC lessons are functor construction, compatibility,
and the final rigidity of a distinguished object, not a direct
transfer of their conclusions to BBP or Collatz.

## Verdict and next lamp

No claimed Langlands theorem is used in the EC proof. None of the
reviewed source implies RO-R or pi normality. Even an accepted
reciprocity/GRH theorem would require a NEW, precise identification
of the BBP congruence statistics with a controlled automorphic
quantity and a bound in the moving aperture regime K~B^.4.
No such map, local factor identity, analytic test space or
uniform bound is supplied by the present SUCC derivations.
The promising relation is methodological and structural: build
a faithful realization on witnessed objects, glue the local data
with their full exceptional marks, then prove quantitative
rigidity at that single object. Next seek an exact source-aware
coefficient/transversality functor that detects high-rank return
cylinders for the actual zero-origin Gamma tape. It must
discriminate same-force shifted locks AND the RO flat-source
control. Do not cite mere conceptual overlap as evidence of
equivalence or an imported proof.
