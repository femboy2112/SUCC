# Provenance and semantic boundary
Original SUCC parent #1188: 269a0f8aeb59538df96cd18372093324357be8d2.
Use the parent immutable manuscript and program, with RO (#1187) and
CC/CO/TR ancestors intact. The parent EC LANGlands.md is the prior
external audit. The experiment mirror was recovered using the
GitHub connector pinned to that commit; SHA-1 Git blob hashes
checked locally. SOURCE_BLOBS.txt records every recovered source
file used for the partial mirror. No imported archival theorem
or implementation was rewritten.

External donor: https://github.com/constantterm/gln/tree/2e2c0bfdd88e .
Andrew Sutherland's independent verifier report (Dec 30 snapshot,
15:40 UTC): https://math.mit.edu/~drew/gln/ reports six checks
passed, two no-verdict due to checker capacity; none rejected.
The checked challenge uses a large custom definition layer; the
audit does not identify every submitted statement with the
classical conjecture. This packet neither replays the external
proof nor uses a custom theorem as an arithmetic premise.
Relevant donor definition and proof modules were read at the
pinned audited ref. Exact external blob pins: DONOR_BLOBS.txt.

Technical reading:
- GaussianModel/Foundations/ChargedBits/Defs.lean: IsGate, Charges,
  ChargedBitModelsExist; restricted support, pairing, fourth bound.
- GaussianModel/Foundations/Defs/TensorSubobjectAxioms.lean: World,
  degrees, rank, tensor, height; not assumed for our finite model.
- GaussianModel/Foundations/Defs/Code.lean: Primes, Code, CodesGiveWeil.
  In particular the Primes interface includes equidistribution;
  it must not be smuggled into a fixed-point SUCC bound.
- GaussianModel/Foundations/Cube/Main.lean and Categories/Main.lean:
  constructed charged models and rescaled limits.
- GaussianModel/Foundations/Theta/Main.lean and Theta/WeilInequality.lean:
  faithful arithmetic code and local-global quantitative bridge.
- GaussianModel/Foundations/Assembly/RiemannHypothesis.lean and
  RiemannHypothesisAndCodes.lean: dependency from code-related
  machinery to the stated Weil/RH results. No cross-repo theorem
  identification claimed.
- Tate's thesis notes, https://math.berkeley.edu/~avizeff/quals/Tate.pdf :
  classical GL1 adelic framework. RL-01 is elementary character
  algebra; no theorem on normality from Tate.
- Moree & Stevenhagen, Computing higher rank primitive root densities,
  https://arxiv.org/abs/1203.4313 : Kummer splitting/index criterion
  and nonindependence of radical extensions. We use only the
  elementary residue-level statement proved in RL-02.

All code here is original SUCC finite reconstruction; no external
Lean proof code copied. Claim scope is finite exact identities,
explicit mathematical derivations and separately labeled tests.
