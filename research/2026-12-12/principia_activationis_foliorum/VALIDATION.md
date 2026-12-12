# Validation — ACTIVATIONIS FOLIORUM

## Executed exact V8/BigInt probes

The actual first probe function was executed in the connected V8 runtime; the identical function source plus a standalone Node wrapper was committed. Output:

~~~
{"counts":{"square":8230,"word":204810,"rescue":11626,"clock":2016,"graph":32766,"leaves":10922,"hostile":2},"total":270372,"rootSnapshot":[{"H":63,"components":7,"exits":6,"cycles":1,"root":21,"odd":32},{"H":255,"components":23,"exits":22,"cycles":1,"root":63,"odd":128},{"H":1023,"components":87,"exits":86,"cycles":1,"root":202,"odd":512},{"H":4095,"components":343,"exits":342,"cycles":1,"root":1282,"odd":2048},{"H":16383,"components":1367,"exits":1366,"cycles":1,"root":4927,"odd":8192}],"ex":[{"m":4,"t":"203","seedBits":403},{"m":6,"t":"1823","seedBits":3641},{"m":8,"t":"16403","seedBits":32800},{"m":10,"t":"147623","seedBits":295239}]}
~~~

The remote probe.js was fetched again at commit 6370a5e5ebfc28fa68efb3b3b97d63befd2bf4e9, verified exact source-string equality. Blob af33c29166f11582d748ca3e50d681e8293f0676. Coverage: square identities and normalized quadratic aperture sums; all binary words of lengths 1..12, literal forward checks on two representatives; all words through length 6 with ternary marks of depths 0..2; larger direct rescue examples; all odd height activations through 16383, root component and exit/cycle ledger; both unit child choices and single-lane leaf lift at odd ternary units below 16384; explicit accelerated 5x+1 distinct-cycle control. The plotted/reported root counts at a moving height are not an estimate of the infinite basin. The large rescue seeds are CERTIFIED terminating constructions, not proposed counterexamples.

Supplementary AF-07 probe function was executed in V8 before commit. Actual output:

~~~
{"counts":{"literal":33158,"affine":65804,"disjoint":33161,"certified":24,"gamma":50},"total":132197}
~~~

successor_probe.js committed b9cf008852c5058ab6cca52405603947252c2658, re-fetch byte-identical to committed string, blob 24d1e1d19f901c4f8ab30b645bd450604380855c. Literal and affine paths for the explicit adjacent-leaf family L=1..256; disjoint prefix sets; independent explicit terminating predecessor formula for L=1..3; exact finite Gamma tail bounds for odd b<=99. No assumption of termination of the successor by 12.

Total 402569 grouped exact V8 checks across both scripts. Counts are grouped assertions, not independent witnesses, and are not formal proof certificates for the infinite quantifiers. Supplied Node wrappers have not been run in a separate Node CLI here.

## Independently executed Python

Local standard-library Python, using a different brute reverse / BFS / leaf-search implementation, actually executed with python -W error independent.py:

~~~
PASS independent brute reverse / BFS / leaf search {'inverse': 558, 'aperture': 1023, 'leaf': 1365} total 2946
~~~

Local file Git hash dbec7575699e7ceb5cbbc0f9b9f5d9b831e99366 matches remote file at 0816ba243b4b3c18154bcb6f02bf4f9d1c3765a6. This tests nine exact ternary marks for each binary word of lengths 1..5 by direct enumeration of the variance rail and literal forward verification, finite BFS components at heights 1..1023, and two-step leaf lifts for units below 4096.

Second independent Python replay (literal odd steps via bit length, no affine formulas), python -W error independent_splice.py:

~~~
PASS independent splice prefixes 259
~~~

Local file Git hash fe577a16f4b37b9479bba861ca71afb7f4ec8a86 matches remote file at 8da8111cdb3d3a2bd83e5e5cb5dcc15d9bec30. Thus 3205 independent Python cases across both implementations. Distinct implementations provide finite corroboration, not a blind referee of the paper proofs.

## Checkout and native suite

Attempted local git ls-remote with prompts disabled and six-second timeout; actual output:

~~~
fatal: unable to access 'https://github.com/femboy2112/SUCC.git/': Could not resolve host: github.com
git_exit=128
~~~

No full local checkout; AGENTS.md repository-wide unittest, provenance, observer/ordinal and Lean suites remain unverified. No hosted CI verification or manual dispatch. No independent formal/theorem review claimed. Parent #903 pinned 333559e827626c8d87b9fb0702b656fd4b4658d6; additive research only. All new proofs have explicit scope. The classical parity and earlier finite-word rescue results are credited, not relabeled as new. No universal Collatz proof, no inference of a new least counterexample bound.
