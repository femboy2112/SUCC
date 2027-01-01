"""Finite controls for GO-02--05. Run: python3 test_native_transport.py -v."""
from fractions import Fraction as F
from math import gcd, log
import cmath
import random
import unittest

def up(n, p, N):
    return p*n if 1 <= n <= N and p*n <= N else None

def down(n, p, N):
    return n//p if n is not None and 1 <= n <= N and n % p == 0 else None

def route(n, p, q, N):
    # Independently compose the partial shifts, then subtract output vectors.
    left = down(up(n, q, N), p, N)
    r = down(n, p, N)
    right = up(r, q, N) if r is not None else None
    v = {}
    for k, sign in ((left, 1), (right, -1)):
        if k is not None:
            v[k] = v.get(k, 0) + sign
    return {k: c for k, c in v.items() if c}

def closed(n, p, q, N):
    if n % p:
        return {}
    m = n//p
    return {q*m: -1} if N//(p*q) < m <= N//max(p,q) else {}

def group_defect(n, p):
    return F(1,n) - sum((F(1,p*n+j) for j in range(p)), F(0))

def rational_defect(n, p):
    return sum((F(j,p*n*(p*n+j)) for j in range(p)), F(0))

def log_interval(x, terms=24):
    """Exact enclosure: reduce into [1,2), use positive atanh series."""
    x = F(x)
    if x < 1:
        lo, hi = log_interval(1/x, terms)
        return -hi, -lo
    def small(y):
        z = (y-1)/(y+1)
        lo = 2*sum((z**(2*j+1)/(2*j+1) for j in range(terms)), F(0))
        rem = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
        return lo, lo+rem
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    a,b = small(x)
    c,d = small(F(2))
    return a+k*c, b+k*d

def harmonic(lo, hi):
    return sum((F(1,m) for m in range(lo+1,hi+1)), F(0))

class NativeTransport(unittest.TestCase):
    def test_exact_clock_refinement(self):
        for n in range(1,65):
            for p in (1,2,3,5,7,11):
                product = F(1)
                for j in range(p):
                    product *= F(p*n+j+1,p*n+j)
                self.assertEqual(product, F(n+1,n))
                self.assertEqual(group_defect(n,p), rational_defect(n,p))
                self.assertEqual(group_defect(n,p)>0, p>1)
                self.assertLessEqual(group_defect(n,p), F(1,2*n*n))

    def test_cocycle_and_order_full_marks(self):
        for n in range(1,32):
            for p,q in ((2,3),(3,2),(4,5),(7,3),(11,13),(1,5)):
                a = group_defect(n,p) + sum((group_defect(p*n+j,q) for j in range(p)), F(0))
                b = group_defect(n,q) + sum((group_defect(q*n+j,p) for j in range(q)), F(0))
                self.assertEqual(a,b)
                self.assertEqual(a,group_defect(n,p*q))
                self.assertEqual([q*(p*n+j)+i for j in range(p) for i in range(q)],list(range(p*q*n,p*q*(n+1))))

    def test_gamma_shells_positive_exact_enclosures(self):
        # Remainder and shell positivity via rational harmonic and log enclosures.
        for history in ((2,2,2,2,2,2),(2,3,5,7),(3,2,7,5),(11,13)):
            P = 1
            for p in history:
                Q=P*p
                shell = harmonic(P-1,Q-1)
                lo,hi=log_interval(p)
                self.assertGreater(shell-hi,0)
                self.assertLessEqual(shell-lo, F(Q-P,2*P*P))
                P=Q
        self.assertEqual(log_interval(1),(0,0))

    def check_matrix(self,p,q,N):
        observed = {n: route(n,p,q,N) for n in range(1,N+1)}
        expected = {n: closed(n,p,q,N) for n in range(1,N+1)}
        self.assertEqual(observed,expected)
        support = {n:next(iter(v)) for n,v in observed.items() if v}
        self.assertEqual(len(support),N//max(p,q)-N//(p*q))
        self.assertEqual(len(set(support.values())),len(support))
        for n,k in support.items():
            self.assertEqual(route(k,q,p,N),{n:-1})
            self.assertEqual(q*n,p*k) # recover the excluded marked endpoint
            self.assertGreater(q*n,N)
        x=sum((F(1,n) for n in support),F(0))
        y=sum((F(1,k) for k in support.values()),F(0))
        self.assertEqual(p*x,q*y)
        self.assertEqual(p*x, harmonic(N//(p*q), N//max(p,q)))

    def test_matrix_small_exhaustive(self):
        for p,q in ((2,3),(3,2),(2,5),(3,5),(5,7)):
            for N in range(1,151):
                self.check_matrix(p,q,N)

    def test_matrix_seeded_held_out_primes(self):
        rng=random.Random(20270101)
        for _ in range(40):
            p,q=rng.sample([7,11,13,17,19,23,29],2)
            self.check_matrix(p,q,rng.randint(1,2048))

    def test_harmonic_critical_limit_rational_bound(self):
        for p,q in ((2,3),(3,5),(7,11),(13,19)):
            lo,hi=log_interval(min(p,q))
            for N in (2*p*q, 2*p*q+1, 5*p*q+7, 31*p*q+1):
                h=harmonic(N//(p*q),N//max(p,q))
                # Integral sandwich: lower floor error <= pq/N, upper <= 2pq/N.
                self.assertGreaterEqual(h,hi-F(2*p*q,N))
                self.assertLessEqual(h,lo+F(2*p*q,N))

    def test_phase_jet_numerical_secondary(self):
        # Floating point here is a secondary diagnostic, not exact evidence.
        for p,q in ((2,3),(3,5),(7,11)):
            N=40000
            a,b=1/(p*q),1/max(p,q)
            marks=range(N//(p*q)+1,N//max(p,q)+1)
            for t in (-2.5,0.0,1.3):
                measured=sum(cmath.exp(-1j*t*log(m/N))/m for m in marks)
                target=log(b/a) if t==0 else (b**(-1j*t)-a**(-1j*t))/(-1j*t)
                self.assertLess(abs(measured-target),0.015)
            for k in range(4):
                measured=sum(log(m/N)**k/m for m in marks)
                target=(log(b)**(k+1)-log(a)**(k+1))/(k+1)
                self.assertLess(abs(measured-target),0.35)

    def test_negative_controls(self):
        # Equal primes are NOT in GO-04; a missing exterior endpoint is detectable.
        self.assertNotEqual(route(1,2,2,6),closed(1,2,2,6))
        self.assertEqual(route(2,2,3,5),{3:-1})
        self.assertNotEqual(route(2,2,3,5),{}) # erroneous zero boundary
        self.assertNotEqual(route(2,2,3,5),{3:1}) # erroneous orientation
        self.assertNotEqual(group_defect(1,3),F(1)-F(1,3)-F(1,4)) # omitted child

if __name__ == "__main__":
    unittest.main()
