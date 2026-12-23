"""Exact CRT shadows, periodic endpoints, and hostile controls."""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import unittest

P = Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_umbrae/probe.py"
spec=importlib.util.spec_from_file_location("umbrae_probe",P)
u=importlib.util.module_from_spec(spec)
spec.loader.exec_module(u)


class TestUmbrae(unittest.TestCase):
    def test_signed_crt(self):
        for a,d in [(4,16),(-2,64),(-1,80),(4,16*225),(-1,16*101)]:
            atoms=u.lane_atoms(a,d)
            self.assertEqual(sum(atoms.values()),Q(a,d))
            self.assertEqual(atoms["Z",0].denominator,1)

    def test_mark_not_reduced(self):
        a=u.lane_atoms(4,16)
        self.assertIn((2,4),a)
        self.assertEqual(a[2,4],Q(1,4))
        self.assertNotIn((2,2),a)

    def test_integer_lift_mutation(self):
        original=u.lane_atoms(-1,80)
        self.assertNotEqual(sum(original.values()),sum(v for k,v in original.items() if k[0]!="Z"))
        self.assertEqual(u.weight(6,7),Q(1,16))
        self.assertEqual(u.weight(7,7)%1,0)
        self.assertEqual(u.weight(10,7)%1,0)

    def test_all_source(self):
        for n,J in [(0,1),(3,3),(3,29),(19,67)]:
            self.assertEqual(sum(u.completed_prefix(n,J).values()),u.direct_prefix(n,J))

    def test_chronological_order(self):
        a,b=Q(1,3),Q(1,5)
        self.assertEqual((16*a+b)-(16*b+a),15*(a-b))
        self.assertNotEqual(16*a+b,16*b+a)

    def test_green_recurrence(self):
        n,J=7,33
        past=u.direct_prefix(n,n)
        tail=u.direct_prefix(n,J)-past
        nextpast=u.direct_prefix(n+1,n+1)
        nexttail=u.direct_prefix(n+1,J)-nextpast
        self.assertEqual(nextpast,16*past+u.native_force(n+1))
        self.assertEqual(nexttail,16*tail-u.native_force(n+1))
        self.assertEqual(nextpast+nexttail,16*(past+tail))

    def test_absolute_bound(self):
        for n,J in [(0,0),(1,1),(8,9),(26,53),(99,101)]:
            actual=sum(abs(v)*u.weight(n,j) for j in range(J+1,J+22) for _,v in u.tick_atoms(j))
            self.assertLess(actual,u.absolute_remainder_bound(n,J))

    def test_signed_bound(self):
        for n,J in [(0,0),(1,1),(8,16),(26,50)]:
            gap=u.direct_prefix(n,J+22)-u.direct_prefix(n,J)
            self.assertGreater(gap,0)
            self.assertLess(gap,u.native_remainder_bound(n,J))

    def test_periodic_forcing(self):
        for p,s in [(3,2),(5,1),(7,1),(17,1)]:
            q=p**s
            for n in range(1,24):
                self.assertEqual(u.shell_force(n,p,s),u.shell_force(n+q*q,p,s))

    def test_periodic_shadow(self):
        f=lambda j:u.shell_force(j,7,1)
        T=3*49
        t=u.periodic_shadow(f,T)
        self.assertEqual(((16**T-1)*t).denominator,1)
        self.assertEqual(u.periodic_shadow(f,T,1),16*t-f(1))

    def test_birth(self):
        q=81
        j=(q+7)//8
        self.assertEqual(u.birth(j,q)%1,Q((4*pow(16,-1,q))%q,q))
        self.assertEqual(u.birth(j-1,q)*16,u.birth(j,q))
        self.assertEqual(u.birth(j+1,q),16*u.birth(j,q))
        with self.assertRaises(ValueError):u.birth(1,17)

    def test_coset_and_controls(self):
        for q in (81,729,6561):
            M=u.cohort_bank([(3,1)])
            g,L,v=u.vacuum_labels(q,M,(q+7)//8+M)
            self.assertEqual(sorted(v),list(range(v[0]%g,q,g)))
            self.assertEqual(u.harmonic_histogram([a-a for a in v],q),{0:L})
            self.assertEqual(len(u.harmonic_histogram([2*a for a in v],q)),L)
            self.assertTrue(all(v[(i+1)%L]==pow(16,M,q)*v[i]%q for i in range(L)))

    def test_invalid(self):
        for f in [u.native_force,u.tick_atoms]:
            with self.assertRaises(ValueError):list(f(0)) if f is u.tick_atoms else f(0)
        for f in [u.absolute_remainder_bound,u.native_remainder_bound]:
            with self.assertRaises(ValueError):f(2,1)
        with self.assertRaises(ValueError):u.vacuum_labels(81,144,1)

    def test_receipt(self):
        r=u.run()
        self.assertEqual(r["native_atom_ticks"],257)
        self.assertEqual(r["nonzero_integer_lane_carries"],1027)
        self.assertEqual(r["swap_counterexample"],"2")


if __name__=="__main__":
    unittest.main()
