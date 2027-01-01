"""Exact finite controls; not numerical or arithmetic independence proofs."""
from fractions import Fraction as Q
import random
import unittest


def rref(matrix, n):
    a = [list(map(Q, row)) for row in matrix]
    pivots = []
    for j in range(n):
        i = len(pivots)
        k = next((k for k in range(i, len(a)) if a[k][j]), None)
        if k is None:
            continue
        a[i], a[k] = a[k], a[i]
        p = a[i][j]
        a[i] = [x / p for x in a[i]]
        for k in range(len(a)):
            if k != i:
                m = a[k][j]
                a[k] = [x - m*y for x, y in zip(a[k], a[i])]
        pivots.append(j)
    return a, pivots


def rank(a, n):
    return len(rref(a, n)[1])


def nullspace(a, n):
    r, p = rref(a, n)
    out = []
    for j in range(n):
        if j in p:
            continue
        v = [Q(0)]*n
        v[j] = Q(1)
        for i, k in enumerate(p):
            v[k] = -r[i][j]
        out.append(v)
    return out


def dot(a, b):
    return sum((x*y for x, y in zip(a,b)), Q(0))


def block_receipt(e, s, d, n, k):
    b = [list(row) + [0]*k for row in e]
    b += [list(r) + list(t) for r,t in zip(s,d)]
    ns = nullspace(e, n)
    sd = [list(r) + [dot(t,v) for v in ns] for r,t in zip(d,s)]
    re, rd, rb = rank(e,n), rank(d,k), rank(b,n+k)
    defect = rank(sd,k+len(ns)) - rd
    return rb, re, rd, defect


class FidelitatisControls(unittest.TestCase):
    def test_block_rank_300_exact_cases(self):
        rng = random.Random(20270101)
        for _ in range(300):
            n,m,p,k = (rng.randrange(1,6) for _ in range(4))
            mat = lambda a,b: [[rng.randrange(-2,3) for _ in range(b)] for _ in range(a)]
            e,s,d = mat(m,n),mat(p,n),mat(p,k)
            rb,re,rd,defect = block_receipt(e,s,d,n,k)
            self.assertEqual(rb,re+rd+defect)
    
    def test_boundary_quotient_mutation_detects_loss(self):
        e = [[1,0]]
        d = [[1],[0]]
        s = [[0,3],[0,0]]
        self.assertEqual(block_receipt(e,s,d,2,1), (2,1,1,0))
        s[1][1] = 1
        self.assertEqual(block_receipt(e,s,d,2,1), (3,1,1,1))
    
    def test_euler_log_derivative_resolvent_300_cases(self):
        rng = random.Random(491)
        checked = 0
        for _ in range(300):
            a,b,c,d = (Q(rng.randrange(-3,4)) for _ in range(4))
            u = Q(1,rng.choice([2,3,5,7,11]))
            tr, det = a+d, a*d-b*c
            D = 1-u*tr+u*u*det
            if not D:
                continue
            derivative = -tr+2*u*det
            # Direct inverse diagonal from adjugate, independent of D'.
            inverse_trace = ((1-u*d)+(1-u*a))/((1-u*a)*(1-u*d)-u*u*b*c)
            self.assertEqual(-u*derivative/D, inverse_trace-2)
            checked += 1
        self.assertGreaterEqual(checked,250)
    
    def test_trace_does_not_reconstruct_extension(self):
        # A0 and A1 are equal in characteristic polynomial, unequal as
        # operators. Inverse off-diagonal for I-u A1 is u/(1-u)^2.
        u = Q(1,3)
        def observation(a):
            x,y = a[0]
            z,w = a[1]
            D = (1-u*x)*(1-u*w)-u*u*y*z
            return D, ((1-u*w)/D,(1-u*x)/D), u*y/D
        det0,diag0,extension0 = observation([[1,0],[0,1]])
        det1,diag1,extension1 = observation([[1,1],[0,1]])
        self.assertEqual((det0,diag0),(det1,diag1))
        self.assertEqual(extension0,0)
        self.assertEqual(extension1,u/(1-u)**2)
        self.assertNotEqual(extension0,extension1)
    
    def test_reflection_augmented_rank_not_numerical_independence(self):
        rows = [[1,Q(1,2)],[-1,Q(1,2)]]
        self.assertEqual(rank(rows,2),2)
        h,xi = Q(1),Q(2)
        values = [dot(row,[h,xi]) for row in rows]
        self.assertEqual(values,[2,0])  # Nonzero polynomial Y vanishes.
    
    def test_gamma_coordinate_transform(self):
        # Only the linear part over the declared base field M.
        # From (gamma, log(2*pi)) to the two historical BBP coordinates.
        m = [[Q(15,64),Q(0)],[Q(1),Q(-1,2)]]
        self.assertEqual(m[0][0]*m[1][1]-m[0][1]*m[1][0],Q(-15,128))
        self.assertEqual(rank(m,2),2)
        self.assertEqual(rank([[1,0],[2,0]],2),1)
    
    def test_finite_jet_and_odd_projection_kernel(self):
        # Formal log(u)=t^2; odd coordinates forget it.
        jets = [0,0,1,0,0]
        self.assertTrue(any(jets))
        self.assertFalse(any(jets[1::2]))
        for n in range(1,12):
            log_u = [0]*(n+1)+[1]
            self.assertEqual(log_u[:n+1],[0]*(n+1))
            self.assertNotEqual(log_u,[0]*(n+2))


if __name__ == '__main__':
    unittest.main()
