"""Exact reciprocal Gram and square-index carry holdouts."""
import importlib.util,unittest,json
from pathlib import Path
from fractions import Fraction as Q

P=Path(__file__).resolve().parents[1]/"research/2026-12-23/principia_cohaerentiae_transversae"
S=importlib.util.spec_from_file_location("transversae",P/"probe.py")
D=importlib.util.module_from_spec(S);S.loader.exec_module(D)

class Transversae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.marks=D.CO.labels(399);cls.logs=D.CO.prefix_logs(cls.marks)
    def test_far_cancellation_holdout(self):
        for n,m in ((39,78),(49,105),(91,182),(127,300)):
            p,q=D.rounded(n),D.rounded(m)
            self.assertEqual(D.step_kernel(p,q),0)
            self.assertEqual(D.brute_gram(p,q),0)
            self.assertLessEqual(D.step_kernel(p,q,Q(3,2)),0)
    def test_fractional_rounded_addresses(self):
        for n,m in ((Q(11,2),Q(31,2)),(Q(41,3),Q(62,3)),(Q(111,5),Q(325,5))):
            p,q=D.rounded(n),D.rounded(m)
            for a in (Q(1),Q(3,2)):
                self.assertEqual(D.step_kernel(p,q,a),D.gram_closed(p,q,a))
                self.assertEqual(D.step_kernel(p,q,a),D.brute_gram(p,q,a))
    def test_cutoff_rank_one_or_active_endpoint(self):
        p,q=D.rounded(11),D.rounded(24)
        for X in (16,36,49,100):
            for a in (Q(1),Q(3,2)):
                self.assertEqual(D.step_kernel(p,q,a,X),D.brute_gram(p,q,a,X))
        X=100;a=Q(3,2)
        self.assertEqual(D.step_kernel(p,q,a,X),D.step_kernel(p,q,a)-(1-p[2])*(1-q[2])*D.power_inv(X,a)/a)
    def test_early_degenerate_pulse(self):
        p=D.rounded(2)
        self.assertEqual(p,(4,4,Q(1)))
        self.assertEqual(D.step_kernel(p,p),0)
    def test_actual_centered_source_and_gram_holdout(self):
        r=D.finite_source_receipt(self.logs,91)
        self.assertTrue(D.AC.intersects(r["gram"],r["independent"]))
        self.assertEqual(r["cells"][0][-1],(-D.CO.SCALE,-D.CO.SCALE))
    def test_local_block_holdouts(self):
        for B in (Q(37,2),53,Q(201,2),187):
            r=D.block_energy(self.logs,B)
            self.assertTrue(D.AC.intersects(r["direct"],r["complete_square"]))
    def test_native_square_envelope_holdout(self):
        r=D.envelope_receipt(16)
        self.assertEqual(r[-1]["j"],16)
        for v in r:
            self.assertEqual(Q(v["full_ratio"]),Q(v["ratio"])*Q(2)**v["binary_exponent"])
    def test_fake_six_changes_source_not_far_geometry(self):
        f=D.CO.prefix_logs(self.marks,fake_at=6)
        a=D.finite_source_receipt(self.logs,15);b=D.finite_source_receipt(f,15)
        self.assertNotEqual(a["cells"],b["cells"])
        self.assertEqual(D.step_kernel(D.rounded(6),D.rounded(12)),0)
    def test_receipt_replay(self):
        self.assertEqual(json.loads(json.dumps(D.receipt())),json.loads((P/"RESULTS.json").read_text()))
if __name__=="__main__":unittest.main()
