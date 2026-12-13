# Validation receipt — PRINCIPIA SORTITIONIS

Executed locally on the isolated, unmodified standalone file:
```
python -W error probe.py
PASS exact finite checks: {'forcing': 512, 'prefix': 69900, 'boundary': 140, 'moments': 50, 'shadow': 47, 'controls': 7} total= 70656
rational shadow target: 94422586433342040067313333049795828053/30055642740776242439962477321833676800
five corrections absolute uniform bound <= 1/4; last target error < 1.2400426085344975e-26
finite checks only; infinite construction follows from the proof
```

The total includes 69,900 nonzero prefix cylinders examined exhaustively at depths 1–4; it is a mixed count of cases and grouped arithmetic checks, NOT 70,656 statistically independent assertions. Other exact controls: positive vs signed formula through k=255; modular phase vs unwrapped recurrence through n=64; certified tails; rational polynomial Gram directions with exact orthogonality; five correction stages with finite uniform budget, 24 moments and explicit constant mutation. Independent Machin alternating series bounds (100 terms) corroborate target error at each finite stage; all decision arithmetic uses Fraction. Last printed tolerance is a floating display of a rational bound, not the certificate itself. A finite five-correction density is NOT the exact rational-completion shadow; that assertion follows only from the infinite proof.

Local git blob: c2ab179ce1025661f89af2e5694146fbc6d929c1. Remote fetch at ca392e2b6b46d0b8305ee58e9b2ce76dbfde1809 returned the same blob SHA. README blob a296e289605dad7e7bc7b073c5fe5572889f6e18.

Checkout attempt: git ls-remote https://github.com/femboy2112/SUCC.git refs/heads/main returned "Could not resolve host: github.com"; no full local checkout. Therefore required AGENTS.md provenance, full unittest discovery, observer/ordinal probes, Lean and hosted CI remain UNVERIFIED; no manual CI dispatch. Connector confirmed pinned main, push permissions and new branch; no existing source modified. Draft PR only. Independent proof referee still owed; no universal normality or physical claims.
