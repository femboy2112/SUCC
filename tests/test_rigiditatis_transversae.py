"""Focused regression tests for TR (stdlib only)."""
import importlib.util
import unittest
from pathlib import Path
from fractions import Fraction as F

P=Path(__file__).resolve().parents[1]/'research/2026-12-17/principia_rigiditatis_transversae/certificate.py'
spec=importlib.util.spec_from_file_location('tr_certificate',P)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class Transverse(unittest.TestCase):
    def test_inverse_hamiltonian_filter(self):
        B=13; v=m.phases(m.chronology(2*B))
        for t in m.births(B):
            E,R,S=m.local(v,B,t)
            self.assertEqual(R,m.direct_local(v,B,t))
            self.assertEqual(E,R+S)
    def test_frozen_coordinate_and_flux(self):
        B=17; rows=m.chronology(2*B); v=m.phases(rows)
        ts=m.births(B)
        energies={n:m.energy(v[n:2*B],B) for n in range(B,2*B+1)}
        lhs=sum(energies[t] for t in ts)/len(ts)
        rhs=sum(F(sum(t<=n for t in ts),len(ts))*(energies[n]-energies[n+1]) for n in range(B,2*B))
        self.assertEqual(lhs,rhs)
        for t in ts:
            p=2*t-1; rr=m.chronology(2*B,{t:F(-1,p)})
            for n in range(2*B+1):
                self.assertEqual(rr[n][0]-rr[n][1],rows[n][0]-rows[n][1])
                self.assertEqual(rr[n][3],rows[n][3])
    def test_stiffness_and_early_failure(self):
        g=m.gcd(*m.envelopes(3)); r=m.rp(3)
        self.assertLess((r-F(1,g))**2,r*r)
        for n in range(4,150):
            g=m.gcd(*m.envelopes(n)); r=m.rp(n)
            self.assertLess(2*g*r,F(9,10))
    def test_hostile_local_envelopes(self):
        changes,cert=m.lock_stage(103,4,{})
        self.assertGreater(2*cert['locked_clocks'],cert['B'])
        for t,d in changes.items():
            self.assertEqual((m.gcd(*m.envelopes(t))*d).denominator,1)
        self.assertTrue(any(not (0<=m.rp(t)+d<F(1,m.gcd(*m.envelopes(t)))) for t,d in changes.items()))
    def test_mixed_bernoulli_metric(self):
        for x in [F(0),F(1,9),F(8,9),F(1,2)]:
            for y in [F(0),F(1,7),F(6,7)]:
                d=min((x-y)%1,(y-x)%1)
                self.assertEqual(2*(m.G(0)-m.G(x-y)),2*d*(1-d))

    def test_rank_and_tie_identity(self):
        for cloud in ([F(0),F(1,4),F(1,4),F(3,4)], m.phases(m.chronology(26))[13:26]):
            L=len(cloud); B=L+4; mean=sum(cloud)/L
            counts={x:cloud.count(x) for x in set(cloud)}
            rho=[x-mean+F(1,2)-(sum(y<x for y in cloud)+F(counts[x],2))/L for x in cloud]
            rhs=2*sum(r*r for r in rho)/L+F(sum(c**3 for c in counts.values()),6*L**3)
            self.assertEqual(m.energy(cloud,B),F(L,B)**2*rhs)

if __name__=='__main__': unittest.main()
