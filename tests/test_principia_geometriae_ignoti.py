import importlib.util
from pathlib import Path
import unittest
from fractions import Fraction as F

path=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_geometriae_ignoti/probe.py"
spec=importlib.util.spec_from_file_location("gi_probe",path)
gi=importlib.util.module_from_spec(spec)
spec.loader.exec_module(gi)


class GeometryOfUnknown(unittest.TestCase):
    def test_green_response_and_blind_mode(self):
        result=gi.response_probe()
        self.assertEqual(result['ranks']['1/2'],14)
        self.assertEqual(result['slope_rank'],15)

    def test_nonuniform_rank_two_null(self):
        self.assertGreater(gi.response_probe()['nonuniform_chi2'],0)

    def test_native_critical_rails(self):
        result=gi.native_probe(15,1)
        self.assertEqual(result['pairs'],105)
        self.assertGreater(result['sibling_checks'],0)
        self.assertGreater(result['vertical_checks'],0)
        self.assertNotEqual(result['mutation']['delta_kernel'],0)

    def test_native_larger_multipliers(self):
        for N,k in ((20,2),(23,3),(27,4)):
            with self.subTest(N=N,k=k):
                result=gi.native_probe(N,k)
                self.assertEqual(result['pairs'],N*(N-1)//2)
                self.assertTrue(result['retained'])
                self.assertGreater(result['vertical_checks'],0)

    def test_exact_phase_bins(self):
        data=[]
        for a in range(gi.B):
            x=(a+F(1,3))/gi.B
            data.append((*gi.branch(x),x))
        result=gi.conditional(data,2)
        self.assertEqual(result['mean_kernel'],0)
        self.assertEqual(result['M'],0)
        self.assertEqual(result['chi2_remaining'],0)
        locked=gi.conditional([data[0]]*10,2)
        self.assertGreater(locked['M'],0)
        self.assertNotEqual(locked['mean_kernel'],0)

    def test_deck_erasure_and_energy_cross_term(self):
        x=F(2,43); gamma=F(4,7)
        next_value=gi.frac(16*x-gamma)
        raw=[16*(x+F(l,16))-gamma for l in range(16)]
        self.assertEqual({gi.frac(z) for z in raw},{next_value})
        self.assertEqual(len({z//1 for z in raw}),16)
        q=lambda x,y: 2*x*x+2*x*y+2*y*y
        self.assertEqual(q(1,1)-q(1,0)-q(0,1),2)

    def test_rational_cut_staircase_longer(self):
        m,r,U,V,delta,G,D=gi.rows(64,1)
        self.assertTrue(all(b-a in (0,1) for a,b in zip(D,D[1:])))
        self.assertGreater(D[-1],50)


if __name__ == "__main__":
    unittest.main()
