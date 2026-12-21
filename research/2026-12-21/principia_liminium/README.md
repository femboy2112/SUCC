# PRINCIPIA LIMINIUM
### The primitive analytic endpoint deck and actual prime-sewn chronology

Additive pi-only research child of #981 (9091b6aa954ce6e4298840d7fedd63324cd1da1e).
See [manuscript](LIMINA.md), [claims](CLAIMS.md), [validation](VALIDATION.md).

- Relative period plane: h_n=16^n h_0-U_n e, with e the exact endpoint
  difference. The actual kernel g_n=x^(8n)R has g_n'(1)-g_n'(0)=-1
  at every n, so its second derivative generates the unit deck, and
  the actual differentiated forcing produces the time/deck commutator.
- Exact chronological endpoint fold: U_n'(1)=0, U_n''(1)=-(16^n-1).
  Zoom x=1-eta/4^n yields a finite displacement -eta²/2; coupling the lower endpoint lambda/16^n adds -lambda/4. But changing
  the analytic endpoint changes the path, and the local binary increment
  of such a same-time fold is possible only at n=3 mod16 (n>=2).
- Absolute loops give only the pi/4 Gaussian period lattice times 16^n;
  no unit relative displacement. Executing the derivative deck in place
  changes the source and tail by a coupled gauge that cancels in the
  completed phase. Actual time reindexing remains necessary.
- For endpoints n,m the exact sewn period B=16^(m-n)T_n-T_m is the
  rational source interval. Odd-lag binary deck and old-phase preservation
  at primes of even 16-order require a full-depth endpoint correction.
  Genuine joint pole births force arbitrarily many such rails.
- Rational polynomial countermodels can match arbitrarily many exact
  endpoint derivatives AND actual force prefix, while their limiting
  phase is rational. Exact four-pole source remains load-bearing.

Run from root:
```sh
PYTHONPATH=. python research/2026-12-21/principia_liminium/probe.py
python -m unittest discover -s tests -p test_principia_liminium.py
```
No pi normality proof, core modification, merge or priority claim.
