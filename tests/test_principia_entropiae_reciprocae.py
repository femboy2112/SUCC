import unittest
from fractions import Fraction as F
from pathlib import Path
from dataclasses import replace
import sys
P=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_entropiae_reciprocae"
sys.path.insert(0,str(P))
import reciproca_entropy as e
import er_probe
sys.path.pop(0)

class Entropiae(unittest.TestCase):
    def test_full_receipt(self):
        r=er_probe.run()["counts"]
        self.assertEqual(r["certified_entropy_depths"],8)
        self.assertEqual(r["literal_binary_sources"],1024)
        self.assertEqual(r["literal_signed_posterior_histories"],40)
        self.assertEqual(r["tilted_stopped_barrier_probes"],12)
    def test_known_bias_and_exact_base(self):
        l=e.laws(2);self.assertEqual(l[1].counts,(0,1,2))
        self.assertEqual(e.oscillation(l[0],l[1]),F(2,3))
        self.assertEqual(l[2],e.direct_next(l[1]))
    def test_log_bounds_powers(self):
        for k in range(-8,9):
            q=F(2)**k;self.assertEqual(e.log2_enclosure(q.numerator,q.denominator),(F(k),F(k)))
        lo,hi=e.log2_enclosure(3);self.assertTrue(F(15849,10000)<lo<hi<F(15851,10000))
    def test_rank_fiber_and_mutation(self):
        l=e.laws(2)[2]
        a=e.D.event((1,7),-2);b=e.D.event((7,1),-2)
        self.assertEqual(e.projected(a),e.projected(b))
        self.assertNotEqual(a.C,b.C)
        z=e.posterior(a,l);self.assertEqual(z["rank_posterior"],F(1,2))
        with self.assertRaises(ValueError):e.posterior(replace(a,C=b.C),l)
        with self.assertRaises(ValueError):e.posterior(a,e.laws(1)[1])
    def test_reciprocal_gamma(self):
        a=e.reciprocal_gamma((1,2,4),F(1,2),F(3,4))
        self.assertEqual(a["raw"][-1],e.recent_series((4,2,1)))
        self.assertTrue(all(e.vp(t,3)>=j for j,t in enumerate(a["coefficients"])))
        b=e.reciprocal_gamma((1,2,4),1,F(1,3))
        self.assertEqual(e.vp(b["coefficients"][-1],3),-3)
    def test_finite_tilt(self):
        z=e.stopped_products(1,F(3,2))
        self.assertEqual(z["P"],F(1,2));self.assertEqual(z["tilted"],F(3,4))
    def test_haar_covariance_firewall(self):
        z=e.haar_cost_moments()
        self.assertEqual(z["E_u"],0)
        self.assertGreater(z["E_B"],F(207,100))
        self.assertEqual(e.expected_gamma_cost(1)["expected_energy"],50)
    def test_entropy_gamma_parameters(self):
        with self.assertRaises(ValueError):e.entropy_gamma(e.laws(1),0,1)

if __name__=="__main__":unittest.main()
