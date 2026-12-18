# CHM validation and claim boundaries

Parent MA #958, 610216afb4136d1d37b2c1ced1a9220084527fc7.
All changes additive; no imported files modified. No observed
atom data or critical zeros are construction inputs.

## Proofs and checks

- Native theta density and Mellin split with exact pole
  term, positivity, evenness and tail: analytical CHM-01,
  independent symbolic differentiation of the actual
  Gaussian contribution. Ground-state transform directly
  checked by symbolic differential operators (CHM-02).
  Compact-resolvent proof, variable-weight gapless hostile
  control and Coulomb continuum obstruction are analytical,
  not extrapolations from finite diagonalization.
- Literal BBP force simplified by odd-denominator identity;
  exact Fraction controls to N=256 and multiple integral
  h. Independently decode actual DU transcript for 32
  depths; compare the four-pole and simplified force, full
  unwrapped recurrence, carry sign, rotor mark and exact
  finite order for four h per depth (128 cases). Even h,
  nonzero parity, mismatched consecutive cut and inadmissible
  half-integer/order-four control. Universal obstruction
  is analytical, not inferred from computed prefixes.
- Single-seam open-chain unitary conjugation in an exact
  finite matrix; independent finite weighted closed rings
  with rational masses/conductances: zero nullity for
  antiperiodic, one-dimensional nullspace for periodic,
  all principal minors for lower-gap inequality. These
  are algebraic controls; continuum weighted integral
  bound, Volterra transfer and decompactification bound
  are proved independently in CHM-06. Constant-weight
  transfer and variable-weight first variation checked
  symbolically. No assumption that a BBP local carry
  is an actual noncontractible physical loop.
- Determinant sign/phase and independent additive closed
  shell energy controls. Matched central signs cancel;
  mismatched cuts need not. Pair locking is not proved.
- Optional numerical diagnostic: mpmath finite positive
  theta sum (12 terms), truncated Mellin integral, wrapped
  sum (11 shifts), quadrature at 40/60 decimal precision.
  Reproduces displayed xi mass, three Mellin points and
  two period lengths to 15 significant displayed digits.
  These are NOT rigorous interval enclosures or independent
  evidence for a physical spectrum. Analytical identities
  and inequalities carry the claim; no numeric
  eigenvalue or ionization prediction asserted.

## Executed validation

Parent/registry focused regression 130 tests plus 10 new
tests = **140 selected tests passed**. Required provenance,
observer foundations and ordinal report probes completed.
Full root discovery attempted with 120s cap; timed out
(exit 124), no complete root or remote CI verdict.
Receipt replay byte-identical.

Replay within this packet:
    python -m unittest -v test_chemiae
    python probe.py >/tmp/chm-replay.json
    cmp receipt.json /tmp/chm-replay.json

## Remaining boundary

An actual completed-zeta ground amplitude and native BBP
winding sign are proved. A flat log kinetic gauge and
compact-period sewing are declared models; their
Hamiltonians have compact resolvent, not Coulomb escape
continuum. The same theta density with another positive
kinetic metric can have no positive isolation gap.
No nuclear charge, reduced mass, Coulomb force, particle
identity, spin-statistics theorem, alpha, or periodic
table is derived. Hydrogen/deuterium/helium are physical
discrimination targets only. A pair's determinant
neutrality is distinct from binding energy.
