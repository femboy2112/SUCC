import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
SPEC=importlib.util.spec_from_file_location("hnr",ROOT/"research/2026-12-17/principia_fibri_nullius/certificate.py")
H=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(H)

class NullRigidityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t=H.tape(199);cls.ps=H.primes(8*199-1)
    def test_all_shell_cases(self):
        for b in range(1,100):
            self.assertGreater(H.shell(b,self.t,self.ps)["bits"],0)
    def test_prefix_and_instantaneous_mutant(self):
        _,_,D,_,E=self.t
        births,q=H.prefix(199,self.t,self.ps)
        self.assertGreater(q,len(births))
        self.assertEqual(E[20]//D[20].denominator,13)
    def test_quantized_decoding_holdout(self):
        for b in (1,2,3,47,99):
            H.decode_shell(b,self.t,2**117+301)
        H.decode_sparse(191,self.t,self.ps,2**121+19)
    def test_erasures_and_gap(self):
        self.assertEqual(H.erasures(47,self.t,self.ps),5)
        self.assertEqual(H.gap_check(47,self.t,10**12+17),1)
    def test_projective_tower(self):
        r=H.tower(self.t)
        self.assertEqual(r["ranks"][-1],1)
        self.assertEqual(r["ranks"][0]//r["ranks"][1],48)
        self.assertEqual(H.algebra_check()[-1]["blocks"],1)

if __name__=="__main__":
    unittest.main()
