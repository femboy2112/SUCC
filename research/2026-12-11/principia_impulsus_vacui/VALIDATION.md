# Validation receipt — IMPULSUS VACUI

Executed local isolated stdlib probe with Python Fraction, using python -W error. Output:
~~~
depth | K(t) | D_trunc(t)/t | certified tail / t
4 2 61.35337408 7.26e-05
8 5 154.35546531 0.000466
12 8 268.86612698 0.004
16 12 373.25961238 0.00217
24 20 604.90540589 0.00093
32 28 842.53283953 0.000514
48 43 1307.36566734 0.00375
64 59 1779.27400163 0.00207
96 91 2733.91846946 0.000902
128 123 3692.15011993 0.000502
192 186 5595.08009953 0.00358
256 250 7508.35736977 0.002
PASS exact grouped checks {'source': 192, 'response': 84, 'determinant': 1344, 'smooth': 1445, 'controls': 3} total 3068
No floating value participates in an assertion.
~~~

The response values are exact rational calculations displayed rounded for readability. The tail column is a rounded display of 2*tail(K+3)/t, not a certificate to use in place of the exact rational expression. Displacement t=16^(-depth); the computed response uses the first K+3 shells, not the infinite event. The exact omitted-mass inequality gives rigorous error bars. The probe verifies the interval count, minimum lengths and gaps, finite response identity, explicit tail bound, phase-character arguments modulo one at n<=64 and seven signed frequencies, positive BBP source through k=127, polynomial kernel normalization and Fisher integral, exact Boole integration on each piece of three finite regularizations, pointwise sampled Fisher inequality, a full-circle null control, single interval and mutated source. Counts are grouped checks and not independent assertions; no finite test proves asymptotic cancellation.

The pulse, optimal approximation rate, Fredholm product and coherent discrimination inequality are analytic derivations; no physical measurement performed. The smoothing tests are finite-shell calibrations, not a numerical solution of the infinite physical dynamics. No stochastic simulation is claimed.

Local probe.py Git blob 7acfa2b9ff223d533340ae2267014bf8db04e042; connector fetch at commit 454de0384ee2954f1163120b8b9999bad34f0c52 returned exactly that SHA. README blob ad6cebda9475642e1f753bd385020eba184dd332. Parent #893 head f6cc4a2ed7eede857131338a15d3e6c5e1655678 pinned.

Local git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main returned "Could not resolve host: github.com". No full local checkout; no native full suite, provenance check, observer/ordinal probes, Lean or hosted CI claim. No manual workflow dispatch. Independent referee still owed. Draft stacked child of #893, no changes to parent, main, existing source or canonical claim ledger.
