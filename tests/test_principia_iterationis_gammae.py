import sys, unittest
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_iterationis_gammae'))
import feedback_probe as g
import sheet_probe as s
import circulation_probe as r

class IterationTests(unittest.TestCase):
    def test_feedback(self):
        for x in [1,3,7,15,27,31,53,97,871,2**40-1,(2**80-1)//3]:
            self.assertEqual(g.gamma_step(x),s.direct(x))
        with self.assertRaises(ValueError): g.certify(F(3,2))
        with self.assertRaises(ValueError): g.select(6,1)

    def test_chronological_gamma_trace(self):
        self.assertEqual(g.run(27),(41,3077))
        self.assertEqual(g.run(31),(39,3077))

    def test_dissipation_and_adversary(self):
        for x in [3,7,15,27,53,97,871,6171,2**20-1]:
            steps,cert=s.energy_bound(x)
            self.assertGreater(steps,0)
            self.assertLessEqual(cert,steps)
        x=2**21-1;Q=F(1);X=F(x)
        for i in range(20):
            y,a=s.direct(x);self.assertEqual(a,1);self.assertGreater(y,x)
            Q/=2;Y=Q*y;self.assertLess(Y,X);x,X=y,Y

    def test_marked_complex_sheets(self):
        count,wrong=s.sheet_checks()
        self.assertEqual(count,5461);self.assertEqual(wrong,256)

    def test_polynomial_modes(self):
        cases, modes=s.poly_checks()
        self.assertEqual(cases,55)
        self.assertEqual(modes[2],['4','3','1'])
        self.assertEqual(modes[3],['31/12','9/2','7/2','1'])

    def test_finite_shell(self):
        row=s.shell(12)
        self.assertEqual(row['certified'],968)
        self.assertEqual(row['descended'],704)
        self.assertLess(F(row['exact_finite_bound']),1)

    def test_talisman_aperture(self):
        full,a,_=r.run(837799)
        cap,b,_=r.run(837799,cap=2)
        self.assertEqual([v['y'] for v in a],[v['y'] for v in b])
        self.assertEqual([v['E'] for v in a],[v['E'] for v in b])
        self.assertEqual((full['native_row'],cap['native_row']),(4,5))

if __name__=='__main__': unittest.main()
