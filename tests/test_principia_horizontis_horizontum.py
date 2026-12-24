"""Fresh arithmetic and rational horizon holdouts."""
from fractions import Fraction as Q
from pathlib import Path
import importlib.util,json,unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-23/principia_horizontis_horizontum"
S=importlib.util.spec_from_file_location("hh",P/"probe.py")
H=importlib.util.module_from_spec(S);S.loader.exec_module(H)

class Horizons(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.m=H.CO.labels(750)
        cls.logs=H.CO.prefix_logs(cls.m)
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(H.receipt())),json.loads((P/"RESULTS.json").read_text()))
    def test_holdout_window(self):
        for B,d in ((121,23),(169,27),(289,35),(Q(101,3),Q(17,7)),(Q(77,2),Q(17,2))):
            H.window_receipt(self.m,self.logs,B,d)
    def test_zero_width(self):
        r=H.window_receipt(self.m,self.logs,64,0)
        for k in ("cross","full_energy","vector_error","tail_energy"):
            self.assertEqual(tuple(r[k]),(0,0))
    def test_sign_not_universal(self):
        a=H.window_receipt(self.m,self.logs,4,2)
        b=H.window_receipt(self.m,self.logs,16,9)
        self.assertGreater(a["cross"][0],0)
        self.assertLess(b["cross"][1],0)
    def test_cutoff_inside_moving_aperture(self):
        B,d=Q(25),Q(11)
        whole,_=H.direct(self.logs,B,d)
        for X in (25,36,50,72,100,144):
            z,_=H.direct(self.logs,B,d,X)
            if X<=50:self.assertEqual(z,H.I(0))
        A,E=H.mass(self.logs,B,B+d),H.mass(self.logs,2*B,2*(B+d))
        z,_=H.direct(self.logs,B,d,144)
        H.overlap(whole,H.add(z,H.scale(H.mul(A,E),Q(1,144))))
    def test_priced_work_holdout(self):
        H.priced_work(self.logs,9,12)
    def test_qv_binary(self):
        r=H.qv(self.m,127,140)
        self.assertEqual(r["simultaneous_binary"],["128"])
        H.qv(self.m,Q(301,2),330)
    def test_fake_prime(self):
        actual=H.window_receipt(self.m,self.logs,4,2)
        fake=H.window_receipt(self.m,H.CO.prefix_logs(self.m,fake_at=6),4,2,mutation=True)
        self.assertNotEqual(actual["cross"],fake["cross"])
    def test_pascal_binomial_capacity(self):
        for B,d in ((83,12),(169,27),(Q(107,3),Q(13,7)),(257,33)):
            H.binomial_cap(self.m,Q(B),Q(B+d))
    def test_triangular_orientation_mutation(self):
        B,u,v=Q(9),Q(3),Q(1)
        p=(B+u,2*(B+u),Q(2));q=(2*(B+v),4*(B+v),Q(2))
        self.assertEqual(H.TR.step_kernel(p,q),(u-v)/((B+u)*(B+v)))
        self.assertNotEqual(H.TR.step_kernel(p,q),max(Q(0),v-u)/((B+u)*(B+v)))
if __name__=="__main__":unittest.main()
