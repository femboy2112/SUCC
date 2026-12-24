import importlib.util
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_horologii_polorum/probe.py"
spec=importlib.util.spec_from_file_location("horologia",path)
h=importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


class PoleClockTests(unittest.TestCase):
    def test_lane_split(self):
        for n in range(1,101):
            self.assertEqual(sum((a/(k*n-b) for a,k,b in h.LANES),Q()),h.front.force(n))

    def test_torsion_unit_and_input_period(self):
        for p,s in ((3,1),(3,2),(5,2),(7,1),(11,1),(13,1)):
            q=p**s
            for n in range(q*q):
                for lane in h.LANES:
                    a,k,b=lane
                    lower,u=h.torsion_read(p,s,n,lane)
                    self.assertEqual(lower,(k*n-b)%q)
                    want=0 if u is None else h.front.mod(a/(16*u),q)
                    self.assertEqual(h.lane_pulse(p,s,n,lane),want)
                    self.assertEqual(h.lane_pulse(p,s,n+q*q,lane),want)

    def test_lane_minimal_period(self):
        for p,s in ((3,1),(3,2),(5,1),(7,1),(13,1)):
            q=p**s
            for lane in h.LANES:
                a=[h.lane_pulse(p,s,n,lane) for n in range(q*q)]
                t=q*q//p
                self.assertNotEqual(a,a[t:]+a[:t])

    def test_total_minimal_input_period(self):
        for p,s in ((7,1),(7,2),(11,1),(13,1),(17,1)):
            q=p**s
            a=[h.pulse(p,s,n) for n in range(q*q)]
            t=q*q//p
            self.assertNotEqual(a,a[t:]+a[:t])

    def test_monodromy_arbitrary_seed(self):
        for p,s in ((3,1),(3,3),(5,2),(7,2),(11,1),(13,1),(17,1)):
            q=p**s
            d=h.front.order16(p)
            for n in (0,1,13):
                A,C=h.monodromy(p,s,n)
                self.assertEqual(pow(A,d,q),1)
                if d==1:
                    self.assertEqual(C,0)
                else:
                    self.assertEqual(gcd(A-1,q),1)
                for seed in (0,1,q-1):
                    x=seed
                    for j in range(d):
                        x=(A*x+C)%q
                    self.assertEqual(x,seed)
            T=h.table(p,s)
            for n,x in enumerate(T):
                self.assertEqual((16*x+h.pulse(p,s,n+1))%q,T[(n+1)%len(T)])

    def test_minimal_state_period(self):
        for p,s in ((7,1),(7,2),(11,1),(13,1),(17,1),(19,1)):
            q=p**s
            d=h.front.order16(p)
            _,C=h.monodromy(p,s)
            T=h.table(p,s)
            for k in range(1,d+1):
                t=k*q*q
                self.assertEqual(all(T[n]==T[(n+t)%len(T)] for n in range(len(T))),
                                 not C or k==d)

    def test_exact_native_reconstruction(self):
        U,_=h.front.native(240)
        for n,xs in enumerate(h.shell_stream(240)):
            self.assertEqual(h.phase(xs),((U[n]-h.front.z(n))/16)%1)
            for (p,s),x in xs.items():
                # Compare periodic table for inexpensive shells; independently
                # compute larger clocks only up to the current native tick.
                if h.return_period(p,s)<=5000:
                    self.assertEqual(x,h.state(p,s,n))

    def test_complex_relative_cocycle_labels(self):
        for p,s in ((3,2),(5,2),(7,1),(13,1)):
            q=p**s
            for n,m in ((0,1),(2,33),(79,125),(100,9)):
                D=(h.state(p,s,m)-h.state(p,s,n))%q
                E=(h.state(p,s,m+1)-h.state(p,s,n+1))%q
                self.assertEqual(E,(16*D+h.pulse(p,s,m+1)-h.pulse(p,s,n+1))%q)

    def test_compensate_every_parity_fibre(self):
        for bank,depth in ((((3,1),),4),(((3,1),),6),(((5,1),),2)):
            (K,N),mesh,edges=h.compensate(bank,depth)
            self.assertEqual({n for n,m,e in edges},set(range(K,N,2)))
            self.assertEqual({m for n,m,e in edges},set(range(K+1,N,2)))
            self.assertEqual(len(edges),(N-K)//2)
            q=3**depth
            for n,m,e in edges:
                self.assertEqual((h.front.z(m)-h.front.z(n))%16,1)
                delta=h.old_phase(bank,m)-h.old_phase(bank,n)
                self.assertEqual(e,(delta+h.front.birth_wave(m,q)-h.front.birth_wave(n,q))%1)
                self.assertLessEqual(h.front.dist(e),mesh/2)

    def test_native_residual_exact_not_assumed_zero(self):
        bank=((3,1),)
        (K,N),mesh,edges=h.compensate(bank,4)
        U,_=h.front.native(N)
        c=[((x-h.front.z(n))/16)%1 for n,x in enumerate(U)]
        R=[(x-h.old_phase(bank,n)-h.front.birth_wave(n,81))%1
           for n,x in enumerate(c) if n>=K]
        nonzero=0
        for n,m,e in edges:
            self.assertEqual((c[m]-c[n])%1,(e+R[m-K]-R[n-K])%1)
            nonzero+=h.front.dist(R[m-K]-R[n-K])!=0
        self.assertGreater(nonzero,0)

    def test_no_double_counting(self):
        with self.assertRaises(ValueError):
            h.compensate(((3,4),),4)
        with self.assertRaises(ValueError):
            h.compensate((),3)


if __name__ == "__main__":
    unittest.main()
