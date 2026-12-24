import importlib.util
from fractions import Fraction as Q
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_campi_latentis/probe.py"
spec=importlib.util.spec_from_file_location("latentfield",path)
v=importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


class LatentFieldTests(unittest.TestCase):
    def test_Bernoulli_energy_independent_pair_sum(self):
        for mu in (v.point(Q(1,7)),v.uniform_deck(5),
                   v.law([(Q(1,5),Q(3,7)),(Q(3,8),Q(4,7))])):
            self.assertEqual(v.green(mu),v.cross(mu,mu))
            self.assertLessEqual(v.green(mu),Q(1,6))
        self.assertEqual(v.green(v.point(0)),Q(1,6))

    def test_clock_conditioning_uncovers_hidden_correlation(self):
        mus=v.clock_graph(4)
        self.assertTrue(v.invariant(mus))
        J=[v.mean_green(v.coarsen(mus,M)) for M in (1,2,4)]
        self.assertTrue(0<J[0]<J[1]<J[2]==Q(1,6))
        self.assertEqual(v.coarsen(mus,1),v.coarsen([v.coarsen(mus,1)[0]]*4,1))
        self.assertTrue(v.invariant([v.coarsen(mus,1)[0]]*4))

    def test_clock_Pythagoras(self):
        mus=v.clock_graph(4)
        for fine,coarse in ((2,1),(4,2),(4,1)):
            hi,lo=v.coarsen(mus,fine),v.coarsen(mus,coarse)
            bill=sum((v.distance(mu,lo[i%coarse]) for i,mu in enumerate(hi)),Q())/fine
            self.assertEqual(bill,v.mean_green(hi)-v.mean_green(lo))

    def test_full_deck_exact_scaling_and_reset(self):
        for period in (2,3,4):
            mus=v.clock_graph(period)
            for M in (1,period):
                a=v.coarsen(mus,M)
                self.assertTrue(v.invariant(a))
                for q in (16,256):
                    b=v.smooth(a,q)
                    self.assertEqual(v.mean_green(b),v.mean_green(a)/q**2)
                    for i,mu in enumerate(b):
                        self.assertEqual(v.push(mu,q),a[(i+(1 if q==16 else 2))%M])

    def test_double_ladder_exact(self):
        mus=v.clock_graph(4)
        for fine,coarse in ((2,1),(4,2)):
            j=v.mean_green(v.coarsen(mus,fine))-v.mean_green(v.coarsen(mus,coarse))
            for q in (1,16):
                def block(M):
                    a=v.coarsen(mus,M)
                    return v.mean_green(v.smooth(a,q))-v.mean_green(v.smooth(a,16*q))
                self.assertEqual(block(fine)-block(coarse),Q(255,256)*j/q**2)

    def test_reset_with_integer_kick_mixture(self):
        a=v.clock_graph(3)
        rho=v.law([(0,Q(2,3)),(Q(1,16),Q(1,3))])
        for i,mu in enumerate(a):
            after=v.convolution(mu,rho)
            self.assertEqual(v.push(after),a[(i+1)%len(a)])
            x,y=v.response(mu,rho)
            self.assertEqual(x,y)
            self.assertGreater(x,0)

    def test_deterministic_phase_changes_but_energy_same(self):
        mu=v.point(Q(1,5))
        t=Q(1,16)
        self.assertEqual(v.green(mu),v.green(v.shift(mu,t)))
        self.assertGreater(v.distance(mu,v.shift(mu,t)),0)
        self.assertEqual(v.response(mu,v.point(t)),(0,0))

    def test_subdeck_countermodels_prefix(self):
        for r in range(4):
            q=2**r
            mu=v.cantor_prefix(r,3)
            self.assertEqual(v.shift(mu,Q(1,q)),mu)
            self.assertEqual(v.convolution(mu,v.uniform_deck(q)),mu)
            self.assertEqual(v.push(mu),v.cantor_prefix(r,2))
            self.assertGreater(v.green(mu),0)
            self.assertEqual(v.response(mu,v.uniform_deck(q)),(0,0))

    def test_kick_support_classification(self):
        for a in range(16):
            for b in range(16):
                self.assertEqual(v.finite_deck_class((a,b))==16,(a-b)%2==1)
        self.assertEqual(v.finite_deck_class((0,8)),2)
        self.assertEqual(v.finite_deck_class((1,1)),1)

    def test_exact_source_pulses_odd_carry_unchanged(self):
        rows=v.native_impulses(190,{1:1,8:5,9:-1,12:16,100:-33,190:8})
        self.assertTrue(all(r["carry_equal"] for r in rows))
        self.assertTrue(all((r["zp"]-r["z"])%16==r["j"]%16 for r in rows))
        self.assertTrue(all(r["zp"]==r["z"] for r in rows if not r["j"]))

    def test_odd_denominator_future_invisible(self):
        for d in (1,3,5,7,9,15):
            for a in range(-20,21):
                x=Q(a,d)
                for k in (1,2,3):
                    self.assertEqual((16**(k-1)*x).denominator==1,x.denominator==1)

    def test_deck_averaging_scale_wrong_noninvariant(self):
        mu=v.point(Q(1,5))
        mixed=v.law([(0,Q(1,2)),(Q(1,16),Q(1,2))])
        self.assertNotEqual(v.green(v.convolution(mixed,v.uniform_deck(16))),v.green(mixed)/256)
        self.assertEqual(v.green(v.convolution(mu,v.uniform_deck(16))),v.green(mu)/256)


if __name__=="__main__":
    unittest.main()
