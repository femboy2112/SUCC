# Validation — TD research packet
2026-12-17; isolated scratch replay on the RS #943 parent
`afc6d68830e9c197a409cfae3fdcc9b74938104d`.

Commands (from a complete checkout, use the corresponding paths):
- `python research/2026-12-17/principia_tenacitatis/probe.py`:
  stdout byte-compared against probe.json, exact match.
- `python -m unittest discover -s tests -p test_principia_tenacitatis.py`: 6 passed.
- Reciprocal parent RS focused suite: 7 passed.
- Action-stress AS focused suite: 9 passed.

The commands were actually run on the corresponding isolated local
staging directories, not a full cloned worktree. 22 focused tests
passed. No root suite or CI result is asserted. The GitHub connector
is used to build and verify the additive remote commit.

Probe coverage:
- 377 cyclic words, 1,759 aperture identities; periodic radix-16
  all-digit cycle reports exact first joint energy 15.
- 8,305 exact direct vector reconstruction coordinates, distinct
  construction from counting energy.
- 15 rational grid Green/energy comparisons via integrated primitive;
  no floats used to certify the inequalities.
- 48 endpoint/contact cases, including all-contact and single-edit
  boundary control; the latter falsifies contact-free hard-cell
  mismatch control, not every possible norm-only inequality.
- Exact literal cofactor replay through n=80, five shells with
  B=4,8,16,24,40. Reported hex is terminal cofactor winding,
  not asserted to be the pi expansion; receipt floors are only
  display values. Finite checks validate arithmetic, not convergence.

SHA-256:
- probe.py: 73d65fdb6ac9cf6f6bc9bb444298d08a1cada79252598e4547ba5edef2a0e76a
- probe.json: d9f44b64f10650a8da7cdd7e3be812f2ee392d047cc8259995ad258da66f4778
- test_principia_tenacitatis.py: ad9ee890e6d0e325dc6a9ac883f19fc96a0b174f5e95b30fc5f882195336559b

Acceptance boundary: the orthogonal reconstruction and conditional
coercivity inequality are proved; the subquadratic selected
aperture action is not. The raw AS tail cost does not imply it.
A full CM identification, unconditional normality, RH and all
related physical interpretations remain open.
