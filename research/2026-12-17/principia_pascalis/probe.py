"""Exact arithmetic controls for Principia Pascalis. Python stdlib."""
from fractions import Fraction as F
from math import comb, lcm
from itertools import product
import json
import unittest


def source(N):
    # Direct P recurrence (including the integer offset), no CRT sampling.
    U = C = F()
    H = 1
    for n in range(1, N+1):
        old = C
        U = (16*U + F(4,8*n-7) - F(2,8*n-4)
             - F(1,8*n-3) - F(1,8*n-2))
        H = lcm(H, 3, 2*n-1)
        C = F(int(H*U), H)
        q = C-16*old
        k, c = int(H*(C%1)), int(q*H)
        w = ((c-k)*pow(H,-1,16)) % 16
        z = (w+C%1)/16
        assert (z-old-q/16)%1 == 0
        yield old%1, z, q


def pascal(j, i):
    return comb(j,1 << i) % 2


def current(z):
    # Sparse signed jumps. The sign uses Pascal, rank uses remaining bits.
    w = int(16*z)
    y = 16*z-w
    return [(((w % (1 << i))+y)/(1 << i), 1-2*pascal(w,i))
            for i in range(4)]


def norm(events):
    s = -F(sum(a for _,a in events),2)
    val = prev = F()
    for t,a in sorted(events):
        val += (t-prev)*s*s
        s += a
        prev = t
    return val+(1-prev)*s*s


def green(xs):
    # Sorted pair formula for Bernoulli energy
    n = len(xs)
    return (F(1,6)+2*(n*sum(x*x for x in xs)-sum(xs)**2
            -sum((2*i+1-n)*x for i,x in enumerate(sorted(xs))))/n**2)


def energy(zs):
    events = [e for z in zs for e in current(z)]
    nu = [(b*z)%1 for b in (1,2,4,8) for z in zs]
    val = norm(events)/(2*len(events)**2)
    assert val == green(nu)-green([(2*x)%1 for x in nu])/4
    return val


def inner(a,b):
    return sum(s*t*(F(1,4)-abs(x-y)/2) for x,s in a for y,t in b)


def history(zs):
    rows = list(map(current,zs))
    events = []
    A = F()
    for row in rows:
        events.extend(row)
        A += norm(events)
    N = len(rows)
    assert A == sum((N-max(i,j))*inner(a,b)
                    for i,a in enumerate(rows) for j,b in enumerate(rows))
    return A


class Checks(unittest.TestCase):
    def test_pascal(self):
        for a,c,k in product(range(1,16,2),range(16),range(16)):
            w = a*(c-k)%16
            for i in range(4):
                self.assertEqual(pascal(w,i), (w>>i)&1)

    def test_affine_flag(self):
        for a,c,p in product(range(1,16,2),range(16),range(16)):
            for j in range(p+1):
                x = sum(comb(p,i)*comb((a*i+c)%16,j) for i in range(p+1))
                self.assertEqual(x%2, int(j==p))

    def test_lock(self):
        self.assertEqual(energy([F(0)]), F(1,8))
        self.assertEqual(history([F(0)]*4), 120)

    def test_seams(self):
        for p in product(range(8),repeat=3):
            energy([F(j,8) for j in p])
        self.assertEqual(energy([F(j,16) for j in range(16)]), 0)

    def test_mutation(self):
        # Same child, opposite low bit. Last-bit test alone is blind.
        self.assertEqual(norm([(F(),1),(F(),-1)]),0)
        self.assertGreater(energy([F(),F(1,16)]),0)

    def test_history(self):
        history([z for _,z,_ in list(source(32))[16:]])

    def test_native(self):
        receipt()


def receipt():
    rows = list(source(1024))
    out = []
    for B in (8,16,32,64,128,256,512):
        x,z,q = zip(*rows[B:2*B])
        K = energy(z)
        beta = green(x)-green([(16*t)%1 for t in x])/256
        shifted = green(z)-green([(16*t)%1 for t in z])/256
        assert abs(beta-shifted) <= F(17,128)*max(map(abs,q))
        out.append(dict(B=B, beta_ppb=int(beta*10**9), folded_ppb=int(K*10**9)))
    return out


if __name__ == '__main__':
    print(json.dumps(receipt(),indent=2))
