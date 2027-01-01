"""Finite positive/negative controls for the exact overlap packet."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, prod
import unittest

from observational_succ.duck_bbp import forcing
from observational_succ.talisman_overlap import (
    Overlap, Port, aperture, certified_bank, charge, signed_taps,
)


class TalismanOverlapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = Overlap.replay((97, 113))
        cls.large = Overlap.replay(certified_bank(1024))

    def test_literal_unwrapped_four_tap_replay(self):
        o = self.o
        U = F(0)
        D = 1
        for n in range(1, o.end+1):
            r = sum(signed_taps(n), F(0))
            self.assertEqual(r, forcing(n))
            D = lcm(D, r.denominator)
            U = 16*U+r
            self.assertEqual(U, F(o.scaled[n], o.D))
        self.assertEqual(D, o.D)
        self.assertEqual(o.Q, prod(p.p for p in o.ports))
        self.assertEqual(gcd(o.Q, o.L), 1)
        self.assertEqual(o.scaled[0], 0)

    def test_frames_switch_on_the_same_source_and_decode(self):
        o = self.o
        primes = tuple(p.p for p in o.ports)
        subsets = ((), (primes[0],), (primes[1],), primes)
        for n in range(o.start, o.end+1):
            row = o.row(n)
            self.assertEqual(row.scaled, o.Q*(o.L*row.winding+row.cell_quotient)+row.residue)
            self.assertNotEqual(F(row.scaled, o.D), row.phase(o.D))  # unwrapped alias
            for S, T, R in product(subsets, repeat=3):
                a, c = o.frame(n, S)
                b, d = o.frame(n, T)
                e, f = o.frame(n, R)
                self.assertEqual(c+a-b, d)
                self.assertEqual((c+a-b)+b-e, f)
                self.assertEqual(a+c, F(row.scaled, o.D))
                self.assertTrue(all(c.denominator % p != 0 for p in S))
            a, c = o.frame(n, primes)
            A, E = o.Q*a, o.L*c
            self.assertEqual(A.denominator, 1)
            self.assertEqual(E.denominator, 1)
            z, b = divmod(int(o.L*A), o.Q)
            self.assertEqual(b, row.residue)
            self.assertEqual(int(E)+z, row.quotient)

    def test_exact_chronology_overflow_carry_and_mutation(self):
        o = self.large
        seen_nonzero = False
        for n in range(o.start, o.end):
            a,b = o.row(n),o.row(n+1)
            k,f = o.overflow(n),o.complement_force(n)
            self.assertEqual(b.residue, 16*a.residue-o.Q*k)
            self.assertEqual(b.quotient, 16*a.quotient+f+k)
            self.assertEqual(b.cell_quotient, (16*a.cell_quotient+f+k)%o.L)
            if k:
                seen_nonzero = True
                self.assertNotEqual(b.cell_quotient, (16*a.cell_quotient+f)%o.L)
        self.assertTrue(seen_nonzero)

    def test_pair_carry_and_denominator_exact_for_every_pair(self):
        o = self.o
        for n,m in combinations(range(o.start,o.end+1),2):
            R,s,b = o.pair(n,m)
            self.assertEqual((R,s,b),o.pair_from_carry(n,m))
            diff = F(o.scaled[m]-o.scaled[n],o.D)
            for p in o.ports:
                active = (m-n)%p.order != 0
                self.assertEqual(diff.denominator % p.p == 0,active)
                self.assertEqual(b % p.p != 0,active)
            self.assertEqual(F(R,o.D),diff%1)

    def test_charge_independent_exact_pair_count(self):
        o=self.o
        weights=(3,7); M=16
        C=charge(o,M,weights=weights)
        for i,n in enumerate(C.clocks):
            missing=0
            for j,m in enumerate(C.clocks):
                if C.bins[i]!=C.bins[j]: continue
                d=F(o.scaled[m]-o.scaled[n],o.D)
                missing+=sum(w for p,w in zip(o.ports,weights)
                             if d.denominator%p.p)
            self.assertEqual(missing,C.missing[i])
            bound=M*F((o.N+min(p.order for p in o.ports)-1)//min(p.order for p in o.ports),o.N)
            self.assertTrue(0<=C.degree(i)-C.charged(i)<=bound)
        self.assertEqual(sum(C.degree(i) for i in range(o.N))/o.N,C.collision())
        J=set(j for j,_ in Counter(C.bins).most_common(3))
        hot=[i for i,j in enumerate(C.bins) if j in J]
        K=len(J);H=len(hot)
        E=sum(C.multiplicity[i] for i in hot)
        self.assertGreaterEqual(K*E,H**2)
        # Exact per-port charge lower bound over hot same-cell ordered pairs.
        W=sum(weights)
        active=sum(W*C.multiplicity[i]-C.missing[i] for i in hot)
        Lmin=min(p.order for p in o.ports)
        self.assertGreaterEqual(active,W*(E-H*((o.N+Lmin-1)//Lmin)))

    def test_log_charge_bridge_by_exact_products(self):
        # Test the Jensen upper and Lipschitz lower ingredients without
        # floating log comparisons: exponentiate the finite sum.
        o=self.o
        C=charge(o,16,weights=(3,7))
        delta=F(C.M*((o.N+min(p.order for p in o.ports)-1)//min(p.order for p in o.ports)),o.N)
        actual_to_degree=prod((1+C.charged(i))/C.degree(i) for i in range(o.N))
        loss=prod((1+C.degree(i))/(1+C.charged(i)) for i in range(o.N))
        self.assertLessEqual(actual_to_degree,2**o.N)
        self.assertLessEqual(loss,(1+delta)**o.N)
        # A nontrivial omitted-port report does not certify zero charge.
        self.assertGreater(sum(C.charged(i) for i in range(o.N)),0)

    def test_positive_tiny_force_lock_preserves_bank_but_not_bbP(self):
        o=self.large; M=16
        states,forces=o.locked_control()
        for i,n in enumerate(range(o.start,o.end+1)):
            self.assertEqual(states[i]%o.Q,o.scaled[n]%o.Q)
            self.assertEqual((states[i]//o.Q)%o.L,o.L-2)
            self.assertEqual(M*(states[i]%o.D)//o.D,M-1)
        for i,n in enumerate(range(o.start,o.end)):
            self.assertEqual(F(states[i+1],o.D),16*F(states[i],o.D)+forces[i])
            self.assertTrue(0<forces[i]<=F(30,o.L)<o.force(n+1))
        C=charge(o,M,scaled=states)
        self.assertEqual(C.collision(),M)
        self.assertNotEqual(charge(o,M).collision(),M)
        corrupt=list(states);corrupt[0]+=1
        with self.assertRaises(ValueError):
            charge(o,M,scaled=tuple(corrupt))

    def test_engineered_exact_quotient_contact_repels_under_literal_future(self):
        o=self.large; h=1
        horizon=o.quotient_return_horizon(h)
        self.assertGreater(horizon,0)
        # Solve 15*c + f + overflow == 0 mod L on an earlier clock.
        for n in range(o.start,o.end-h-horizon):
            f=o.complement_force(n)+o.overflow(n)
            g=gcd(15,o.L)
            if f%g==0:
                c=(-(f//g)*pow(15//g,-1,o.L//g))%(o.L//g)
                break
        else:
            self.fail("no engineered contact")
        out=o.shifted_quotient(n,c)
        self.assertEqual(out[0],out[h])
        for s in range(1,horizon+1):
            self.assertNotEqual(out[s],out[s+h])

    def test_aperture_and_invalid_domains(self):
        for X in (1,16,256,1024,1025,4096,8192,1048576):
            M=aperture(X)
            self.assertLessEqual(M**5,X**2)
            self.assertGreater((16*M)**5,X**2)
        with self.assertRaises(ValueError):
            Port.make(65)
        with self.assertRaises(ValueError):
            Overlap.replay((17,97))
        with self.assertRaises(ValueError):
            self.o.complement_force(self.o.end)
        with self.assertRaises(ValueError):
            self.o.frame(self.o.start,(97,97))


if __name__=="__main__":
    unittest.main()
