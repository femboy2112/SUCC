import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_horologiorum_geminorum"
sys.path.insert(0,str(P))
import twin as T
class Twin(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births,cls.v,cls.ledger=T.actual_ledger(48)
    def test_counts_and_orders(self):
        self.assertEqual((T.count(T.TAL,5),T.count(T.GOLD,5)),(8,6))
        self.assertEqual((T.count(T.TAL,11),T.count(T.GOLD,11)),(12,12))
        for p,m in ((5,3),(11,2)):
            q=(5%p,11%p);self.assertIsNone(T.multiple(m,q,T.GOLD,p));self.assertIsNotNone(q)
            self.assertEqual(T.val(T.formal_parameter(T.return_point(p)),p),1)
    def test_sheets(self):
        self.assertEqual(T.finite_sheet_counts(5),20);self.assertEqual(T.finite_sheet_counts(11),44)
    def test_native_ode(self):
        for p in (5,11):
            for n in (0,1,7,19,65):
                self.assertEqual(T.differential_series(n,p,12),T.differential_series(n,p,12,True))
    def test_exhaustive_bijections(self):
        for p,e in ((5,3),(11,2)):
            q=p**e
            for g in (T.native_poly(7,p,e),T.golden_poly(p,e)):
                self.assertEqual(len({T.poly_eval(g,a,q) for a in range(q)}),q)
                for a in range(q):self.assertEqual(T.poly_eval(g,T.inv_digit(g,p,e,a),q),a)
    def test_higher_jet_normalization(self):
        for p in (5,11):
            for a in (0,1,5,37,711):
                z=T.encode(63,p,7,a)
                self.assertEqual(T.poly_eval(T.native_poly(63,p,7),z["native_disk"],p**7),a%p**7)
                self.assertEqual(T.poly_eval(T.golden_poly(p,7),z["golden_scaled_t"],p**7),a%p**7)
    def test_exact_rational_multiples(self):
        for p in (5,11):
            g=T.return_point(p)
            for k in range(1,5):
                r=T.multiple(k,g)
                u=T.modfrac(T.formal_parameter(r)/p,p,4)
                self.assertEqual(T.poly_eval(T.golden_poly(p,4),u,p**4),k)
    def test_native_depth_carry(self):
        for row in self.ledger:
            n=row["n"]
            for W in ("P","Q"):
                x=row["complement"][W]+sum(F(row["marks"][p][W]["charge"],p**row["marks"][p]["depth"]) for p in (5,11))
                self.assertEqual(x,self.v[n][W])
                for p in (5,11):
                    z=row["marks"][p][W];self.assertEqual(z["raw"],z["local_integer_carry"]*p**z["depth"]+z["charge"])
    def test_nested_normalizers(self):
        for p in (5,11):
            for fn in (lambda e:T.native_poly(61,p,e),lambda e:T.golden_poly(p,e)):
                for a in (1,7,29):
                    self.assertEqual(T.inv_digit(fn(5),p,5,a)%p**3,T.inv_digit(fn(3),p,3,a))
    def test_two_clock_lattice(self):
        self.assertEqual(T.dlog_two(5,1),(4,3));self.assertEqual(T.dlog_two(11,1),(10,8))
        self.assertEqual(T.dlog_two(5,2),(20,7));self.assertEqual(T.dlog_two(11,2),(110,88))
        self.assertEqual(len({((a-b)%4,(a-2*b)%10) for a in range(40) for b in range(40)}),40)
    def test_mutations(self):
        with self.assertRaises(ValueError):T.modfrac(F(1,5),5,2)
        with self.assertRaises(ValueError):T.primary(F(1,125),5,2)
        with self.assertRaises(ValueError):T.inv_digit((0,5),5,2,1)
        self.assertNotEqual(T.encode(1,5,3,1)["golden_t"],T.encode(1,5,3,26)["golden_t"])
    def test_prime_force_clock(self):
        # same full conductor but wrong signed numerator is not authenticated by lattice normalization
        self.assertNotEqual(T.encode(17,11,2,2)["native_disk"],T.encode(17,11,2,3)["native_disk"])
if __name__=="__main__":unittest.main()
