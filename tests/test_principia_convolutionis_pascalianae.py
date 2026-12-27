import unittest,sys,itertools
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_convolutionis_pascalianae"))
import pascal as P
class Pascal(unittest.TestCase):
    def test_recursive_hierarchy(self):
        for n in range(10):
            h=P.hierarchy(n)
            self.assertEqual(P.full_marks(n,h),Counter(P.P.mark("".join(b)) for b in itertools.product("01",repeat=n)))
            for m in range(n+1):self.assertEqual(P.grade_conv(P.hierarchy(m),P.hierarchy(n-m),m),h)
    def test_cut_law(self):
        for k in range(9):
            l=P.cut_law(4,4,k);self.assertEqual(sum(l.values()),1)
        self.assertEqual(P.cut_law(2,2,2),{0:F(1,6),1:F(4,6),2:F(1,6)})
    def test_tree_replay(self):
        for b in ("","0","1","1111","01010100","110010101001"):
            a=P.tree(b);c=P.tree(b,split=lambda n:n-1)
            self.assertEqual(a["path"],c["path"])
            for m in range(len(b)+1):self.assertEqual(P.split_mark(*a["mark"],m)["total"],a["mark"])
    def test_seam_quotient(self):
        a=P.seam(P.P.mark("0"),P.P.mark("001"));b=P.seam(P.P.mark("0"),P.P.mark("100"))
        self.assertEqual(a["combined_low"],b["combined_low"]);self.assertNotEqual(a["combined_high"],b["combined_high"])
        x=P.tree("11001010")["seam"]
        self.assertEqual((x["overlap_carry"],x["combined_low"],x["combined_high"]),(1,13,1))
    def test_gamma_shape_sew(self):
        for s,t in [(1,2),(F(1,2),F(3,2)),(-3,3),(-2,F(1,3))]:
            for n in (0,3,6):P.gamma_sew(n,s,t)
        z=P.gamma_sew(5,-2,2)
        self.assertEqual(z["coefficient"],0);self.assertTrue(any(z["weights"]))
    def test_multi_cut(self):
        a=P.multi_cut_weights(7,(F(1,2),F(3,2),2));b=Counter()
        for (m,n,k),w in a.items():b[m+n,k]+=w
        self.assertEqual(dict(b),P.multi_cut_weights(7,(2,2)))
    def test_native_gamma(self):
        a=P.I.source_chart(17,6);x=[F((-1)**i,i+1) for i in range(len(a["denominators"]))]
        for s in (1,3,-2,F(3,2),F(-1,3),0):
            v=P.gamma_cut(a,x,s,m=3)
            self.assertEqual(P.R.raw_gamma(a,v["raw"]["output"],-F(s))["output"],x)
            if s:self.assertTrue(any(z for row in v["seam"] for z in row))
    def test_gamma_state(self):
        a=P.I.source_chart(3,4);x=[F(i+1,3) for i in range(len(a["denominators"]))]
        for s in (1,2,-1,-3,0):
            z=P.gamma_integer_tree(s,P.Q,P.raw_rows(x))
            w=P.gamma_integer_tree(s,P.Q,P.raw_rows(x),split=lambda n:1)
            self.assertEqual(z["output"],w["output"]);self.assertEqual(z["state"],w["state"])
            self.assertEqual([v for row in z["output"] for v in row],P.R.raw_gamma(a,x,s)["output"])
        with self.assertRaises(ValueError):P.gamma_integer(F(1,2),P.Q,P.raw_rows(x))
    def test_hankel(self):
        for s in (1,2,3,-1,-2,-3,F(1,2),F(-1,2)):
            for n in range(1,7):
                self.assertEqual(P.I.rank(P.hankel(s,P.Q,n)),min(n,abs(s)) if type(s) is int else n)
    def test_mixed_port(self):
        a=P.mixed_port("11001010",4)
        self.assertEqual((a["ternary_depth"],a["ternary_only_depth"]),(4,7))
        self.assertEqual(a["recovered_word"],"11001010")
        for bits,e in [("1111",0),("0000",0),("10001000",5),("101110001010",8)]:P.mixed_port(bits,e)
        with self.assertRaises(ValueError):P.crt_carry(8,4,4,3,1,1)
    def test_mixed_residue_all_words(self):
        for n in range(9):
            for bits in map("".join,itertools.product("01",repeat=n)):
                A,k,C=P.P.mark(bits)
                for e in range(A+1):
                    d=P.minimum_depth(A,k,e)
                    self.assertEqual(P.crt_carry(A,k,e,d,C%2**e,C%3**d),C)
    def test_reference_moments(self):
        for n in range(11):
            z=P.reference(n);self.assertEqual(z["mean_multiplier"],1);self.assertEqual(z["mean_intercept"],F(n,4))
    def test_end_to_end(self):
        x=P.end_to_end(19,("1100","1010"),F(3,2),4)
        self.assertEqual(x["port"]["recovered_carry"],157)
        self.assertEqual(x["port"]["recovered_word"],"11001010")
        self.assertEqual(x["port"]["ternary_depth"],4)
if __name__=="__main__":unittest.main()
