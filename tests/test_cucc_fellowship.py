"""Exact finite controls; not a proof of asymptotic selected cancellation."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm
import unittest

from observational_succ.cucc_fellowship import (
    ResidueGuard, gate_skeleton, protected_gates, pullback_residue,
    swap_gates, visible_gates, window_entropy_cap,
)


def force(n):
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)


def deficient(m, w=(), K=0):
    if len(w)==m:
        yield w
        return
    for a in range(1,(3**(len(w)+1)).bit_length()-K):
        yield from deficient(m,w+(a,),K+a)


def direct(w):
    m, K = len(w), sum(w)
    C = sum(3**(m-1-j)*2**sum(w[:j]) for j in range(m))
    x = (2**K-C)*pow(3**m,-1,2**(K+1)) % 2**(K+1)
    y = (3**m*x+C)//2**K
    assert y%2 and x%2 and 2**K*y==3**m*x+C
    return x,y%3**m


class FellowshipTests(unittest.TestCase):
    def test_distance(self):
        for ms in ((3,5,7),(7,3,11,5),(5,7,11,13,17)):
            for W in range(2,65):
                g = ResidueGuard(-4,W,ms)
                d = min(sum(a!=b for a,b in zip(g.code(-4),g.code(x))) for x in range(-3,-4+W))
                self.assertEqual(g.distance(),d)
                for t in range(len(ms)+1):
                    for e in range(len(ms)+1):
                        self.assertEqual(g.guaranteed(t,e),d>2*t+e)

    def test_received_transcripts(self):
        for W in range(2,9):
            g = ResidueGuard(0,W,(3,5,7))
            for t,e in ((0,0),(0,1),(0,2),(1,0),(1,1)):
                observed = defaultdict(set)
                for x in range(W):
                    a = g.code(x)
                    for r in product(*[tuple(range(m))+(None,) for m in g.moduli]):
                        if sum(y is None for y in r)==e and g.energy(x,r)<=t:
                            observed[r].add(x)
                self.assertEqual(all(len(xs)==1 for xs in observed.values()),g.guaranteed(t,e))
                if g.guaranteed(t,e):
                    for r,xs in observed.items():
                        z = g.repair(r,t)
                        self.assertEqual({z.coordinate},xs)
                        for other in set(range(W))-xs:
                            self.assertGreaterEqual(g.energy(other,r)-g.energy(z.coordinate,r),z.gap_lower)
                else:
                    with self.assertRaises(ValueError):
                        g.repair(next(iter(observed)),t)

    def test_large_interval_and_ring(self):
        g = ResidueGuard(10**50,10**6,(1009,1013,1019,1021,1031))
        x = g.lower+234567
        r = list(g.code(x)); r[2] = (r[2]+1)%g.moduli[2]; r[4] = None
        self.assertEqual(g.repair(r,1).coordinate,x)
        self.assertEqual(g.repair(r,1).mismatches,(2,))
        h = ResidueGuard(0,106,(3,5,7))
        self.assertEqual(h.code(0),h.code(105))
        self.assertEqual(h.distance(),0)
        with self.assertRaises(ValueError):
            h.repair(h.code(0),0)

    def test_actual_bbp_different_clock_banks(self):
        N = 32
        f = tuple(force(n) for n in range(1,N+1))
        M = lcm(*(z.denominator for z in f))
        self.assertEqual(M%2,1)
        k = [0]
        c = tuple(int(M*z) for z in f)
        for z in c:
            k.append((16*k[-1]+z)%M)
        ms = (3,5,7,11,13)
        self.assertTrue(all(M%p==0 for p in ms))
        for n in range(1,N-4):
            g = ResidueGuard(k[n]-5,12,ms)
            raw = []
            for i,p in enumerate(ms,1):
                v = sum(16**(i-j)*c[n+j-1] for j in range(1,i+1))
                raw.append((k[n+i]%p,16**i,v))
            for bad,missing in product(range(5),repeat=2):
                if bad==missing:
                    continue
                got = []
                for j,(p,(z,a,b)) in enumerate(zip(ms,raw)):
                    y = None if j==missing else (z+(j==bad))%p
                    got.append(pullback_residue(y,p,a,b))
                receipt = g.repair(got,1)
                self.assertEqual(receipt.coordinate,k[n])
                self.assertEqual(receipt.mismatches,(bad,))
                self.assertEqual(receipt.erasures,(missing,))

    def test_opposite_gate_apertures(self):
        for m in range(1,11):
            groups = defaultdict(list)
            for w in deficient(m):
                groups[gate_skeleton(w)].append(w)
            for words in groups.values():
                w = words[0]
                gs = protected_gates(w)
                variants = {swap_gates(w,subset) for r in range(len(gs)+1) for subset in combinations([g.index for g in gs],r)}
                self.assertEqual(variants,set(words))
                data = [(u,*direct(u)) for u in words]
                for r in range(sum(w)+2):
                    for q in range(m+1):
                        a,b = visible_gates(w,r,q)
                        pairs = defaultdict(set)
                        for u,x,y in data:
                            pairs[x%2**r,y%3**q].add(u)
                        self.assertEqual(len(pairs),2**len(a|b))
                        self.assertTrue(all(len(v)==2**(len(gs)-len(a|b)) for v in pairs.values()))
                for W in (1,3,5,16,33,129):
                    for _,x,_ in data:
                        lifts = [(u,z+l*2**(sum(w)+1)) for u,z,_ in data for l in range(2)]
                        candidates = {u for u,z in lifts if x<=z<x+W}
                        self.assertLessEqual(len(candidates),2**window_entropy_cap(w,W))

    def test_mutants(self):
        with self.assertRaises(ValueError): ResidueGuard(0,4,(3,9))
        with self.assertRaises(ValueError): pullback_residue(1,6,2,0)
        with self.assertRaises(ValueError): protected_gates((2,1))
        with self.assertRaises(ValueError): swap_gates((1,1,1,2),(0,))
        g = ResidueGuard(0,1,(3,5))
        self.assertEqual(g.repair((None,None),0).coordinate,0)
        with self.assertRaises(ValueError): g.repair((1,0),0)


if __name__ == '__main__':
    unittest.main()
