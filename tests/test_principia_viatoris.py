import importlib.util, unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_viatoris"
sp=importlib.util.spec_from_file_location("viator_bridge",P/"bridge.py")
V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)

class TestViatoris(unittest.TestCase):
    def test_native_euler_fixed_bank(self):
        for H,p,s in ((10,3,F(1,2)),(13,5,F(-2,3)),(16,11,F(3,2))):
            z=V.euler_jet(H,p,s)
            self.assertEqual(z["raw"][-1],V.SRC.lifted_orbit(H))
            self.assertEqual(z["primary"][-1],V.G.DG.project_primary(z["raw"][-1],p))
    def test_divisor_activation_and_sewing(self):
        for d in (1,4,9,12,21,45,60,78):
            z=V.divisor_operator(d)
            self.assertEqual(z["restored"],[1]+[0]*(len(z["divisors"])-1))
        z=V.all_prime_sew(17)
        self.assertEqual(z["prefix"][-1]["raw"],V.SRC.lifted_orbit(17))
    def test_native_prime_switch_and_susceptibility(self):
        for args in ((16,11,3,1),(16,3,4,3),(16,5,3,1,"local")):
            z=V.switch_bridge(*args)
            self.assertTrue(any(z["comm"]))
            self.assertEqual(z["response"],sum(z["threshold_terms"]))
    def test_dual_frame_and_same_marginal_controls(self):
        z=V.bridge_controls()
        self.assertEqual(z["centered"]["l1"],1)
        self.assertEqual(z["partial_frame"]["l1"],F(1,4))
        self.assertEqual(z["demodulated"],F(1,6))
        for H in (18,23):
            a=V.native_frame(H)
            self.assertEqual(a["partial"]["l1"],a["partition"]["debt"])
    def test_crew_common_age_mixture(self):
        for M in (4,8,16,32):
            z=V.crew_prior(M)
            self.assertEqual(sum(z["weights"])+z["tail"],1)
            self.assertLessEqual(z["l2"],z["max_cap"])
            self.assertLessEqual(z["tail"],z["tail_cap"])
    def test_native_heterodyne(self):
        for params in ((64,4,3,4,1),(192,4,5,6,-3),(512,4,7,8,16)):
            z=V.heterodyne(*params)
            self.assertTrue(z["crew"])
            for row in z["rows"]:
                self.assertEqual(len(row["heads"]),2)
                self.assertGreater(row["heads"][0]["Z"][0],0)
                self.assertGreater(row["heads"][1]["Z"][0],0)
    def test_wrong_origin_control(self):
        z=V.origin_mutation(48,5,3,4,1)
        self.assertLess(z["selected_turn_cap"],F(1,1000))
        self.assertNotEqual(z["native"]["means"]["target"],z["mutant"]["means"]["target"])

if __name__=="__main__":unittest.main()
