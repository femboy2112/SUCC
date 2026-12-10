"""Replay ST and SP on selected and adversarial tapes. Run from this directory.

Integer enclosures in units of 1/S. FFT quantities are diagnostics only.
"""
from fractions import Fraction
from math import gcd, isqrt
import json
import numpy as np
from prime_probe import root, S, calibrate, check, checks


def machin(N):
    """Enclose 16**N * (15*pi/16) on a common 80-guard-bit grid."""
    scale = 1 << (4*N+80)

    def atan(q):
        # Each division costs <1 unit, the final alternating tail <1.
        a, tot, j = scale // q, 0, 0
        while a:
            tot += (-1)**j * (a // (2*j+1))
            j += 1
            a //= q*q
        return tot, j+1

    a, ea = atan(5)
    b, eb = atan(239)
    num, err = 15*(4*a-b), 15*(4*ea+eb)
    den = 4 << 80
    check((num-err)//den == (num+err)//den, 'independent Machin digits')
    return (num-err)//den


def terminal(B):
    N = 2*B+1
    x = Fraction()
    for n in range(1, N+1):
        k = 8*n
        x = 16*x + (Fraction(60, k-7)-Fraction(30, k-4)
                    - Fraction(15, k-3)-Fraction(15, k-2))
    f = machin(N)
    tail = Fraction(15, (8*N+1)*(8*N+2))
    check(x//1 == (x+tail)//1 == f, 'BBP and Machin floor')
    E = x.denominator
    powers = []
    for p in (3, 5):
        q = 1
        while E % p == 0:
            E //= p
            q *= p
        powers.append(q)
    Q = powers[0]*powers[1]
    c = x.numerator*pow(E, -1, Q) % Q
    z = (x-Fraction(c, Q))//1
    check(0 <= f-z <= 1, 'integer carry')
    return powers, Q, c, z, f


def phase_tape(B, Q, c, v):
    w = (v+c*pow(Q, -1, 16**B)) % 16**B
    A, G, X = [], [], []
    a, r, D = c, pow(16, -1, Q), 1
    for _ in range(B):
        a, D = a*r % Q, 16*D
        g = w % D
        x = (v*Q+c) % (D*Q)
        check((a*D+Q*g-x) % (D*Q) == 0, 'exact CRT vertex')
        A.append(complex(*root(a, Q))/S)
        G.append(complex(*root(g, D))/S)
        X.append(root(x, D*Q))
    A, G = np.asarray(A), np.asarray(G)
    y = np.asarray([complex(*u)/S for u in X])
    check(max(abs(y-A*G)) < 2e-11, 'complex CRT diagnostic')
    return A, G, X, y


def energy(X, H, s):
    """Exact integer squared convolution checked against direct overlaps."""
    B = len(X)
    out = [[0, 0] for _ in range(B+(H-1)*s)]
    for t, (x, y) in enumerate(X):
        for j in range(H):
            row = out[t+j*s]
            row[0] += x
            row[1] += y
    num = sum(x*x+y*y for x, y in out)
    diag = sum(x*x+y*y for x, y in X)
    overlaps = []
    for j in range(1, H):
        d = j*s
        overlaps.append(sum(x*u+y*v for (x,y),(u,v) in zip(X[d:], X[:-d], strict=True)))
    off = sum(2*(H-j)*v for j, v in enumerate(overlaps, 1))
    check(num == H*diag+off, 'integer lag expansion')
    check(H*H*sum(sum(v)**2 for v in zip(*X)) <= len(out)*num, 'finite CS')
    # Each product of rounded complex unit roots costs <7/S.
    lo = off//(B*H*H*S)
    return [lo-7, lo+8]


def strides(B, H):
    a, result = 1, []
    while 2*a*H <= B:
        s = a
        while 2*s*H <= B:
            if 10*s*H > B:
                result.append(s)
            s *= 5
        a *= 3
    return sorted(result)


def dft_test(A, G, y, d, H):
    m, B = len(y)-d, len(y)
    a = np.fft.fft(A[:-d]*A[d:].conj())/np.sqrt(m)
    g = np.fft.ifft(G[:-d]*G[d:].conj())*np.sqrt(m)
    z = np.sum(y[:-d]*y[d:].conj())/B
    check(abs(z-a@g/B) < 2e-10, 'oriented Fourier identity diagnostic')
    check(abs(np.mean(abs(a)**2)-1) < 2e-10, 'Parseval diagnostic')
    keep = ((abs(a) >= 1/H) & (abs(a) <= H*H)
            & (abs(g) >= 1/H) & (abs(g) <= H*H))
    term = (a*g).real
    cut = np.argsort(-abs(g), kind='stable')[:isqrt(m)]
    wrong = a@g[(-np.arange(m)) % m]/B
    return np.array([z.real, sum(term[keep])/B, z.real-sum(term[cut])/B,
                     abs(z-wrong), np.mean(abs(a)**4)])


def shell(B, H):
    powers, Q, c, z, f = terminal(B)
    data = {'B': B, 'H': H, 'powers': powers, 'integer_carry': f-z, 'tapes': {}}
    for name, v in [('selected', z), ('lock', 0)]:
        A, G, X, y = phase_tape(B, Q, c, v)
        xsum, ysum = map(sum, zip(*X))
        m0 = isqrt(xsum*xsum+ysum*ysum)//B
        rows = []
        for s in strides(B, H):
            interval = energy(X, H, s)
            q, scores = [], []
            for j in range(1, H):
                d = j*s
                q.append(Q//gcd(Q, pow(16, d, Q)-1))
                check(gcd(Q, pow(16,d,Q)-1) == gcd(Q, 15*d), 'exact LTE')
                scores.append(2*(H-j)/H**2*dft_test(A, G, y, d, H))
            raw, clipped, trim, wrong, fourth = np.sum(scores, axis=0)
            check(abs(raw-interval[0]/S) < 2e-10, 'FFT versus integer diagnostic')
            check(wrong > 1e-5, 'unreflected transform rejected')
            rows.append({'s':s, 'q_range':[min(q),max(q)], 'off':interval,
                         'fft_diagnostics': [round(float(x),8) for x in
                                             [clipped, trim, wrong, fourth]]})
        check(len(rows) > 0, 'nonempty menu')
        data['tapes'][name] = {'W_proxy':[m0-3,m0+4], 'rows':rows}
    return data


if __name__ == '__main__':
    calibrate()
    # Predeclared contrasts. Fail the separation test if ST's selected maximum
    # reaches 0.1, or the lock minimum drops below 0.6. No rate is fitted.
    cases = [(256,8), (1024,8), (4096,8), (2039,8)]
    results = [shell(*args) for args in cases]
    for row in results:
        obs = row['tapes']
        check(max(x['off'][1] for x in obs['selected']['rows']) < S//10,
              'finite selected contrast')
        check(min(x['off'][0] for x in obs['lock']['rows']) > 6*S//10,
              'finite lock contrast')
    print(json.dumps({'checks':checks, 'scale':S, 'h':1, 'results':results,
                      'fft_diagnostics':'clipped, remove top floor(sqrt(m)) G bins, '
                      'unreflected error, weighted fourth moment. Floating only.'},
                     indent=2, sort_keys=True))
