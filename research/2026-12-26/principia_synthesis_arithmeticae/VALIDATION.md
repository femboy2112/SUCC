# Evidence and provenance · 2026-12-26 Eastern

Leah supplied the threshold, carrier constraints, proposed virtual
support mechanism and least-counterexample challenge. All four drafts
are research only. Local tree materializations and connector commits
have different commit metadata. The published Git tree IDs were
compared with the validated local trees. No mainline change.

| Dependency | Commit | Role |
|---|---|---|
| #1110 | 17e3127b66417c38235a58d7a53795f82e195307 | direct PCC implementation, signed seams, chronological and cyclotomic receiver |
| #1113 | e223326a6472a3c70cad5e6adff892ac85732fbf | recurring reserve, switches, base pins |
| #1114 | efebe51f9a4cb58ae396e6405cef41bbb9835252 | merger search, affine marks, MC-5 |
| #1116 | 3dd866d8e14b20325f1c55c8331c963f1a07f816 | phase, toll, period control and direct parent |
| #1111 | f14e20d43822cc12229e0cde3978f03a6f786d56 | virtual output rail, phase, anchor |
| #1112 | aefb1139a58307f3e0b460de1f86c6f7c0547137 | uncut history and scaled root residue |
| #1115 | 52b10f0bf7964d80a05f52fc133c9b0c8efe770f | TS signed chart, threshold and actual history |
| #1117 | 8e7eb3b68168b5639725c2c9122b38e9f1a87d57 | DO terminal decoding, same-clock dominance |
| #1118 | d9e0dfbd40cc15b55534b6999fdc33ddaa84b21b | GT ramified phase, carry codec, shifted height |
| #1119 | d57bc0909484901af05f0e380023209ccf3a818b | signed optimizer, fixed-depth exceptions, competing central clocks |

[Packet I](../principia_coercivitatis_regenerativae/sources.json) pins
the #1094–1112 review cut. [Additional Git blobs](source-blobs.txt)
cover the later sisters through #1119. These independent branch
snapshots have shared mathematical ancestry. GT's comparison uses
13K−8A and a shifted height floor 11, distinct from 5D−K=24K−15A
at floor 33 here. The signed and absolute conventions on #1119
agree for positive inputs. A formal image of −1 in SA-3 may be
nonintegral. Its positive witness is verified separately. No signed
crossing through zero is assumed.

## Reproduce

Repository root, Python 3.12.16, assertions enabled, shell pipefail.
The optional native comparisons need the pinned Git objects, with
#1117 and #1118 also containing the #1111 and #1112 dependencies.

~~~sh
set -eo pipefail
d=research/2026-12-26/principia_synthesis_arithmeticae
python "$d/probe.py" | cmp - "$d/receipt.json"
python "$d/probe.py" --jsonl | cmp - "$d/tapes.jsonl"
python "$d/crossing.py" | cmp - "$d/crossings.json"
python "$d/occupation.py" | cmp - "$d/occupation.json"
python "$d/occupation.py" --full | cmp - "$d/occupation_full.json"
python "$d/independent.py"
python "$d/clock.py" | cmp - "$d/clock.json"
python "$d/compare_sisters.py" | cmp - "$d/sisters.json"
PYTHONPATH=.:tests python -m unittest -v \
  test_principia_couplationis_cyclotomicae \
  test_principia_coercivitatis_regenerativae \
  test_principia_mergeris_causalis \
  test_principia_polorum_regenerativorum \
  test_principia_synthesis_arithmeticae \
  test_round2_registry test_eodcs_meta_choice_descent
~~~

The JSONL is the raw full tape as [bank, index, object] per line.
Rationals serialize as [numerator, denominator] in their typed fields.
The equivalent indented probe --full output has SHA256
64d1de669eb5b1702fa7cdad0732f09e9316dd2eef0e47143a5aa3f4d932a9f2.
The occupation receipt includes all 1,520 integer decisions and its
ordered digest. Count comparisons and product inequalities are exact.
Run without optimization. The mathematics uses finite recursions,
while the reference Python implementation is subject to available
memory, recursion depth and integer display limits.

## Observed checks and failed approaches

* [Focused run](focused.log). 88 passed, including 12/8/9/27 in
  packets I/II/III/IV, 15 in #1110, 6 registry and 11 meta-choice
  controls. The four main receipts, both optional pin comparisons,
  clocks and both occupancy forms reproduced. Provenance, foundations
  and ordinal report scripts exited zero. No external CI claim.
* Separate inverse bank compared 1,494 affordable lifts at costs
  2–11 with 42 wins. A disjoint seeded draw at costs 12–15 yielded
  25 affordable cases and zero wins. Rank 991 was an explicit
  positive control. These budgets select cases, not a random-orbit
  statistic. The tests also group all 2,047 trimmed words of cost
  at most 12 by their exact rational images.
* Updated native comparisons passed on 69 seeds, 207 maximal returns,
  418 turns and 242 terminal clock cells. For the latter we compared
  the backward optimizer with #1119's forward min/max carry DP.
  The 320 high comparisons had 49 wins. Iterating the full cost cap
  on a rank-95 witness proved slow and was interrupted. Increasing
  the cap from the minimum instead reproduced that win and the
  fixed-depth 251 countercontrol.
* Packed-polynomial and coefficient-array calculations agree on all
  1,520 rows. A first transcription of the packed verifier counted
  slot capacity in the wrong order and failed the mass assertion.
  Restoring increasing suffix length reproduced both the sum and
  ordered digest. The two algorithms share the same proof obligations.
* Full discovery launched during packet I with the repository command
  ran 16,196 tests, two skipped and one error. The subprocess in
  test_eodcs_meta_choice_descent could not import the package on the
  plain path. The error reproduced on #1110. The 11-test module
  passed with the checkout root on PYTHONPATH. A supplemental run
  of 446 test files from test_principia_ onward in separate processes
  during IV had one error in test_round2_registry from missing pinned
  objects in shallow history. Fetching the historical objects and
  rerunning all six registry tests passed. No inherited test was
  edited. These overlapping runs are not a clean final full-suite
  result. External verification through 2^71 was not rerun.
