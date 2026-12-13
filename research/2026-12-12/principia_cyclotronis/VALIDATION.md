# CYCLOTRONIS validation receipt

## Actual exact BigInt execution

Executed the standalone probe() function in the connected V8 runtime before committing identical function text with a Node wrapper. Raw output:

~~~
{"counts":{"firstHit":440494,"phase":16943,"wordGate":11301,"branch":81,"logLedger":8472,"multiplicity":8191,"newton":1664,"partition":2064,"controls":3},"total":489213,"summary":[{"n":0,"count":1,"degree":"1"},{"n":4,"count":2,"degree":"21"},{"n":6,"count":4,"degree":"111"},{"n":8,"count":6,"degree":"555"},{"n":12,"count":24,"degree":"14838"},{"n":16,"count":68,"degree":"367716"},{"n":20,"count":211,"degree":"9170150"},{"n":24,"count":665,"degree":"227845570"},{"n":28,"count":2122,"degree":"5612895280"}]}
~~~

Committed probe.js at 50818c785772d86c3c7e07ed7777f1204105a425; re-fetched exact source-string equality; blob 0f154110563b81c1d1434c8fab1158b60e72d04e. No separate Node CLI run. Exact first-hit enumeration through n=28, literal parity and both orientations, word realizability/height/ratio ledger, upper and lower branch bounds, independent all-word enumeration through n=13, n=6 Galois control, exact primitive multiplicity inverse through n=12, truncated determinant logarithm recurrence to degree 128, target/good/relative partition identity to degree 256 at 8 clock apertures, and explicit 5x+1 hostile cycle. Counts are grouped assertions including repeated path checks, NOT independent witnesses or an asymptotic proof. The large degree reported is a sum of actual integer addresses, not a claim that a 5.6 billion-dimensional matrix or its full polynomial was materialized.

## Actual independent Python execution

Local isolated stdlib script executed:
~~~
python -W error /tmp/succ-cyclotronis/independent.py
PASS literal forward vs inverse layer sets: 32768 addresses, 16 layers
PASS exact logarithmic ledger and reverse cylinders: 206 seeds
PASS finite relative partition recurrence: 1536 coefficients
~~~
Local git hash-object independent.py: 4e87e384f10639d652de50b9c526741dd0759bc9. Connector fetched matching blob after commit 635462f8c296d0cacc41550c002f4d967e5e58ea. This implementation uses direct first-hit enumeration of every address <=2^15, literal ratio products with Fraction, and geometric-series convolution of missing exponents rather than the in-place DP. Cutoffs do not imply unknown nontermination. The different implementations corroborate finite exact identities, not the infinite analytic theorems. The latter have paper derivations, with explicitly imported Pólya–Carlson and Bell–Lagarias background.

## Full repository validation limitations

Local attempt with timeout 5 and GIT_TERMINAL_PROMPT=0:
~~~
fatal: unable to access 'https://github.com/femboy2112/SUCC.git/': Could not resolve host: github.com
git_exit=128
~~~
No full local checkout. AGENTS.md read from parent 9fa969be2145c3eb1f7350403654d9f68ca9686e; required repository-wide unittest discovery, provenance, observer/ordinal, Lean and hosted CI not verified. No manual CI dispatch, merge, parent/core/archive/ledger edit, formal proof or independent theorem referee claim. No physical measurement or universal Collatz proof.
