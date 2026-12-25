import itertools, unittest, sys, importlib.util
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_defectus_adelici"
sys.path.insert(0,str(P))
import defect as D
spec=importlib.util.spec_from_file_location("defectus_probe",P/"probe.py");_probe=importlib.util.module_from_spec(spec);spec.loader.exec_module(_probe)
sys.path.pop(0)

class Defectus(unittest.TestCase):
    def test_parity_bijection_and_terminal(self):
        for t in range(1,8):
            zs=set()
            for w in itertools.product((0,1),repeat=t):
                z,s,c=D.parity_cylinder(w);zs.add(z)
                for x in (z,z+2**t,z-2**t):
                    a=D.collatz(x,t)
                    self.assertEqual(a["word"],list(w))
                    self.assertEqual(D.terminal_inverse(w,a["y"],3),x%(2**t*27))
                if s:
                    with self.assertRaises(ValueError):D.terminal_inverse(w,a["y"]+1,3)
            self.assertEqual(zs,set(range(2**t)))
    def test_finite_address_size_and_quotient(self):
        for m in range(1,9):
            need=(3**m-1).bit_length()
            self.assertLess(2**(need-1),3**m)
            self.assertGreaterEqual(2**need,3**m)
        self.assertEqual(17%16,1%16)
        self.assertNotEqual(17%27,1%27)
    def test_signed_native_collatz_defect(self):
        for J,r,t,m in ((0,1,7,2),(19,2,7,3),(35,3,16,4),(53,1,17,2)):
            a=D.gamma_collatz(J,r,t,m)
            self.assertEqual(a["Y"],16**r*a["X"]-a["K"])
            self.assertEqual(a["terminal"]["word"],a["control"]["word"])
            self.assertNotEqual(a["terminal"]["y"],a["control"]["y"])
    def test_exact_conditioned_bank(self):
        bank=D.shell(80,0,1,76,1,1)
        self.assertEqual(len(bank["rows"]),10)
        for b in bank["blocks"]:
            a=D.measure(bank,b,1,1,1)
            self.assertEqual(a["status"],"certified")
            self.assertEqual(a["possible"],1)
            self.assertLessEqual(F(a["possible"],a["L"]),a["exact_contact_cap"])
            self.assertLessEqual(a["collision"],a["collision_cap"])
            self.assertEqual(a["Q"],18)
    def test_plateau_and_immature_carry(self):
        # Locate a genuine critical plateau independently, then demand its receipt.
        pair=next(J for J in range(12,130) if D.first_j(J+1,0,1)-D.first_j(J,0,1)>1)
        X=max(8,pair-1)
        b=D.shell(X,0,1,1,1,1)
        self.assertTrue(any(z["reason"]=="lag crosses plateau" for z in b["excluded"]))
        self.assertTrue(any(z["duplicate_rows"] for z in b["rows"]))
        b=D.shell(16,0,1,19,1,1)
        self.assertEqual(len(b["rows"]),0)
        self.assertEqual(len(b["excluded"]),2)
    def test_closed_contact_and_non_native_control(self):
        self.assertTrue(D.possible(1,F(1,4),F(1,4),F(0),F(1,4)))
        self.assertFalse(D.possible(1,F(1,3),F(1,3),F(0),F(1,4)))
        # Individual-port oracle compensation creates constant total phase;
        # no assumption that these separately chosen complements are one CRT source.
        p=31;vals=[pow(16,j,p) for j in range(D.DS.order(p))]
        self.assertEqual(len(set(vals)),len(vals))
        self.assertEqual({(F(u,p)+(-F(u,p))%1)%1 for u in vals},{F(0)})
        self.assertEqual(len({int(p*((-F(u,p))%1)) for u in vals}),len(vals))
    def test_receipt(self):
        actual=_probe.encode(_probe.run())+b"\n"
        self.assertEqual(actual,(P/"receipt.json").read_bytes())

if __name__=="__main__":unittest.main()
