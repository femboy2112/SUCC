"""Exact rational-function checks for the two reflections and the selected filter."""

import json
import sympy as sp


t = sp.Symbol('t')
p = (4 - 2*t**3 - t**4 - t**5) / (16-t**8)
q = (4*t + 2*t**2 + 2*t**3 - t**6/2) / (16-t**8)
exterior = 2/t
interior = 2*(1-t)/(2-t)
antipode = (t-2)/(t-1)
s = t*(2-t)/(2*(1-t))
cayley = (1+sp.I*(t-1))/(1-sp.I*(t-1))


def pull(form, path):
    return sp.cancel(form.subs(t, path) * sp.diff(path, t))


if __name__ == '__main__':
    differences = [exterior.subs(t, interior)-antipode, interior.subs(t, exterior)-antipode,
                   cayley.subs(t, antipode)+cayley, s.subs(t, antipode)-s,
                   s.subs(t, exterior)-1/s, s.subs(t, interior)-1/s,
                   p-sp.diff(s, t)/(4*(1+s)*(1+s**2)), q-s*p,
                   pull(p, exterior)+q, pull(q, exterior)+p,
                   pull(p, interior)+q, pull(q, interior)+p]
    for difference in differences:
        assert sp.cancel(difference) == 0
    ninth = t**9/16
    p9, q9 = pull(p, ninth)/9, pull(q, ninth)/9
    assert sp.cancel(pull(p9, exterior)+q9) == 0
    residuals = [sp.cancel(pull(p9, interior)+q9).subs(t, 0),
                 sp.cancel(pull(p9, antipode)-p9).subs(t, 0)]
    p1 = sp.cancel((1-t**8/16)*p)
    residuals.append(sp.cancel(pull(p1, antipode)-p1).subs(t, 0))
    assert residuals == [sp.Rational(-1920, 245791), sp.Rational(124, 245791), -4]
    print(json.dumps({'exact_form_identities':len(differences)+1,
                      'nonzero_source_residuals':list(map(str,residuals))}, indent=2))
