"""Controls for II-1..3. Python 3.10+, NumPy. No pi digits as input."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import lcm, pi, log1p

import numpy as np


def source(B, snapped):
    # An integer denominator shared through clock 2B-1. Each combined tap
    # has the quadratic numerator below over four odd factors.
    Q = lcm(*range(1, 16*B, 2))
    H, x, out = 3, 0, []
    for n in range(1, 2*B):
        r = F(120*n*n-89*n+16, (2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
        assert r == F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)
        assert Q % r.denominator == 0
        x = (16*x + r.numerator*(Q//r.denominator)) % Q
        H = lcm(H, 2*n-1)
        if n >= B:
            out.append(F(x*H//Q, H) if snapped else F(x, Q))
    return out


def collision(y):
    return F(sum(v*v for v in Counter(y).values()), len(y)**2)


def alpha(y):
    return collision(y)-collision([(16*v) % 1 for v in y])/16


def primitive(v):
    # Exact form on one segment, independent of the Fourier cutoff.
    r = v % 1
    j = int(16*r)
    return F(85, 512) - F(15-2*j, 16)*r - F(j*(j+1), 256)


def bern(v):
    x = v % 1
    return x*x-x+F(1, 6)


def translation_check(y):
    Q = lcm(*(x.denominator for x in y))
    a = alpha(y)
    if Q % 2:
        assert a == F(15, 16)*collision(y)
    diffs = Counter((v-w) % 1 for v in y for w in y)
    z = sum(n*primitive(v) for v, n in diffs.items())/len(y)**2
    for j in (-1, 0, 1):
        u = F(j, 16*Q)
        shifted = sum(n*(bern(v+u)-bern(16*(v+u))/256)
                      for v, n in diffs.items())/len(y)**2
        assert z-shifted == a*abs(u)
    return dict(B=len(y), Q_bits=Q.bit_length(), slope=str(a), Z_display=float(z))


def exact_checks():
    for j in range(-321, 322):
        x = F(j, 257)
        assert primitive(x) == bern(x)-bern(16*x)/256
    controls = [[F(0)], [F(0), F(0), F(1, 5)], [F(0), F(1, 16)],
                [F(j, 16) for j in range(16)], [F(j, 17) for j in range(17)]]
    assert alpha(controls[2]) == F(7, 16) != F(15, 16)*collision(controls[2])
    assert alpha(controls[3]) == 0
    assert primitive(F(1, 8)) != primitive(0)-F(15, 16*8)
    return {'controls': [translation_check(y) for y in controls],
            'selected': {str((B, chart)): translation_check(source(B, chart == 'v'))
                         for B in (5, 11, 23, 47) for chart in ['x', 'v']}}


def survival(a, N):
    k = np.arange(1, len(a)+1, dtype=float)
    p = a/(pi*k)**2
    v = k*k/N
    real_loss = np.sum(2*p*np.sin(v/2)**2)
    imag = np.sum(p*np.sin(v))
    loss = float(2*real_loss-real_loss**2-imag**2)
    assert 2*(1-p.sum())*real_loss-1e-15 <= loss <= 2*real_loss+1e-15
    assert 0 <= loss < 1
    return -N*log1p(-loss)


def crossover():
    # Test at fixed exterior. Uniform odd grid power equals 1 on multiples
    # of its size. The null control is uniform on the sixteen-grid.
    rows = []
    for q in (1, 3, 17):
        slope = 15/(16*q)
        target = slope/(3*pi*pi)
        for m in (128, 1024, 8192):
            N = m**3
            k = np.arange(1, 4*m+1)
            a = ((k % 16 != 0) & (k % q == 0)).astype(float)
            vals = [survival(a[:L], N) for L in (m//4, m, 4*m)]
            assert vals[0] < vals[1] < vals[2]
            if m == 8192:
                assert abs(vals[1]/target-1) < .008
            rows.append(dict(q=q, m=m, minus_log_S=vals, critical_target=target))
    assert survival(np.zeros(33), 64) == 0
    return rows


def ladder(y, name, depth):
    # Direct mode powers vs the two-endpoint signed bank. Conversion to
    # binary64 and evaluation of the phases here are numerical diagnostics.
    max_j = 4*depth
    top = 2**(max_j+1)
    k = np.arange(1, top+1)
    a = np.zeros(top)
    vals = np.array(list(map(float, y)))
    for offset in range(0, top, 256):
        sl = slice(offset, offset+256)
        co = np.exp((-2j*pi)*np.outer(k[sl], vals)).mean(axis=1)
        a[sl] = np.abs(co)**2
    a[k % 16 == 0] = 0
    rates = [survival(a[:2**(j+1)], 4**j) for j in range(1, max_j+1)]
    banks = []
    for d in range(1, depth+1):
        bank = [abs(1+sum(e*16**i for i,e in enumerate(mids,1))+s*16**d)
                for mids in product((-1,0,1),repeat=d-1) for s in (-1,1)]
        assert len(set(bank)) == 2*3**(d-1)
        power = float(sum(a[v-1] for v in bank))
        # A simple smaller constant from 1-cos z >= 2z^2/pi^2 on [0,pi].
        floor = 5/(3*pi*pi)*2/(pi*pi)*(7/15)**2 * power
        assert rates[4*d-1] >= floor-1e-12
        banks.append(dict(d=d, E=power, floor=floor))
    return dict(name=name, B=len(y), minus_log_S=rates, bands=banks)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    result = {'exact':exact_checks(),
              'floating_crossover':crossover(),
              'floating_ladders':[ladder(source(B, True),'zero cofactor',3)
                                  for B in (32, 67, 131, 259)] +
                                 [ladder([F(0)],'point lock',3),
                                  ladder([F(r,16) for r in range(16)],'null',3)]}
    print(json.dumps(result,indent=2,sort_keys=True,allow_nan=False))


if __name__ == "__main__":
    main()
