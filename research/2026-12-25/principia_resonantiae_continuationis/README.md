# PRINCIPIA RESONANTIAE CONTINUATIONIS

Research-only extension of [CONTINUATIONIS CAUSALIS](../principia_continuationis_causalis/README.md) #1062, exact remote parent f7ed8039. Native selected cut, signed lane response and chronological Mellin/Dirichlet resonance refined with primary incidence, paired clock/cut character selection and a moving all-prime aperture.

- [Manuscript](MANUSCRIPT.md) (RC-01–09).
- [Claim ledger](CLAIMS.md).
- [Results](RESULTS.json), [reproducible full receipt](receipt.json.gz), [validation](VALIDATION.md).
- [Standalone exact probe](probe.py), [focused test suite](../../../tests/test_principia_resonantiae_continuationis.py).

Highlights: pole positions do not determine signs; common lane residue labels do. Signed fixed odd-primary work is uniformly bounded along the actual chronology. Mixed clock/cut responses have exact satellite positions and residue amplitudes. The full odd-primary log channel has leading coefficient +5 log 2, cancelled by the dyadic -5 log 2; macroscopic signed work necessarily escapes every sublinear fixed-depth prime aperture and is carried by primes comparable to the chronological scale. This is a proved noncancellation in **log incidence**, not proof of cancellation of absolute native phases. RC-09 goes further: exact rotating charge tables from the literal full primary contact history, two sign-dominant mod-four families, and asymptotic large-primary denominator persistence under an explicit cofactor height threshold. Finite zero-mod-p controls are retained. No physical geometry, π normality, Collatz or RH closure.

Run from repository root:
~~~sh
python research/2026-12-25/principia_resonantiae_continuationis/probe.py
python -m unittest discover -s tests -p 'test_principia_resonantiae_continuationis.py'
~~~
