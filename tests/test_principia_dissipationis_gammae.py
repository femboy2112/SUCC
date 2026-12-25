import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_dissipationis_gammae"
sys.path.insert(0,str(P))
import dissipation as D
sys.path.pop(0)
class SignedDissipation(unittest.TestCase):
    def test_positive_negative_null_and_mutation(self):
        a=D.controls();self.assertGreater(a["aligned"]["residual"][0],D.S//2)
        u=[F(j,4) for j in range(4)]
        k=D.G.cyclic_kernel(4,1,1)
        negative=D.split(u,[F(1,2)-x for x in u],k)
        self.assertLess(negative["residual"][1],-D.S//2)
        null=D.split([F(0)]*4,u,k)
        self.assertTrue(null["residual"][0]<=0<=null["residual"][1])
    def test_three_exact_enclosures(self):
        for n in (1,2,5,8):
            u=[F(j*j,17) for j in range(n)];v=[F(3*j,11) for j in range(n)]
            a=D.split(u,v,D.G.cyclic_kernel(n,18,2))
            self.assertTrue(D.I.overlaps(a["spectral"],a["edge"]))
            self.assertTrue(D.I.overlaps(a["spectral"],a["row"]))
            self.assertLessEqual(a["port_error_lower"],a["retention"][1])
    def test_triangular_gram(self):
        for params in ((0,24,1,1,1),(2,37,2,-2,2)):
            a=D.triangle(*params)
            self.assertGreater(a["covered"],0)
            self.assertEqual(a["covered"]+len(a["excluded"]),a["N"]*(a["N"]-1)//2)
    def test_gamma_age_exact_mass(self):
        for M in (8,16,32):
            a=D.gamma_age_weights(M)
            self.assertEqual(sum(a["weights"])+a["tail"],1)
            self.assertGreater(a["tail"],0)
            self.assertLess(a["l2"],F(1,2))
    def test_native_common_origin_mutation(self):
        a=D.measure((320,0,1,150,1,1))["blocks"][0]
        self.assertGreater(a["mutant_mean"][0],D.S*9//10)
        self.assertGreater(a["mutant_residual"][0],a["residual"][1])
        self.assertLess(a["mutation"]["selected_turn_cap"],F(1,100))
        self.assertTrue(any(c["lift"]["winding"] for c in a["cells"]))
if __name__=="__main__":unittest.main()
