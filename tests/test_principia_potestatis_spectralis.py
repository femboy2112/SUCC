import unittest,sys,itertools
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_potestatis_spectralis"))
import potestas as P
class Potestas(unittest.TestCase):
    def test_graded(self):
        z=P.graded_powerset()
        self.assertEqual(z["ranks"],(1,4,6,4,1))
        self.assertEqual(set(z["shells"][2]),{tuple(s*(i==j)*2 for i in range(3)) for j in range(3) for s in (-1,1)})
        self.assertEqual(P.spectral("1111"),(4,0,0,0));self.assertEqual(P.spectral("0000"),(0,0,0,0))
        with self.assertRaises(ValueError):P.inverse_spectral((1,0,0,0))
    def test_boolean_convolution(self):
        for a,b in itertools.product(P.BITS,repeat=2):P.boolean_product(a,b)
        x=P.boolean_product("1100","1010");self.assertEqual(x["intersection"],"1000")
        self.assertEqual(x["integer_sum"],(2,1,1,0))
    def test_affine_monoid(self):
        self.assertNotEqual(P.star(P.mark("0"),P.mark("1")),P.star(P.mark("1"),P.mark("0")))
        for a,b,c in itertools.product(P.BITS[:4],repeat=3):
            x,y,z=map(P.mark,(a,b,c));self.assertEqual(P.star(P.star(x,y),z),P.star(x,P.star(y,z)))
            self.assertEqual(P.star(P.star(x,y),z),P.mark(a+b+c))
    def test_full_rank_chronological_counts(self):
        from collections import Counter
        for n in range(9):
            c=P.chronological_power(n);self.assertEqual(sum(c.values()),2**n)
            self.assertEqual(c,Counter(P.mark("".join(b)) for b in itertools.product("01",repeat=n)))
            for A,k,C in c:self.assertEqual(P.mark(P.recover_word(A,k,C)["bits"]),(A,k,C))
            nxt=Counter()
            for (A,k,C),v in c.items():
                nxt[A+1,k,C]+=v
                nxt[A+1,k+1,3*C+2**A]+=v
            self.assertEqual(nxt,P.chronological_power(n+1))
    def test_bounds_and_quotient(self):
        for b in P.BITS:
            c=P.chronology([b]);d=P.chronology([b],source=c["source"]+16*5)
            self.assertEqual(d["terminal"],c["terminal"]+5*3**c["k"])
            lo,hi=P.carry_range(c["A"],c["k"]);self.assertTrue(lo<=c["C"]<=hi)
            self.assertEqual(P.recover_carry(c["A"],c["k"],c["C"],P.carry_depth(c["A"],c["k"])),c["C"])
        with self.assertRaises(ValueError):P.recover_carry(4,2,5,2)
    def test_alias_even_and_odd(self):
        a=P.chronology(["0011"],source=28);b=P.chronology(["1001"],source=29)
        self.assertEqual(a["terminal"],b["terminal"]);self.assertNotEqual(a["C"],b["C"])
        a=P.chronology(("1000","1100","1100","1010"),source=112741)
        b=P.chronology(("1100","1010","1001","1000"),source=112755)
        self.assertEqual((a["A"],a["k"],a["terminal"]),(b["A"],b["k"],b["terminal"]))
        self.assertEqual(a["C"]-b["C"],14*3**7)
    def test_native_gamma(self):
        for J,s,q,t in [(0,1,P.Q,False),(9,-4,P.Q,False),(19,F(3,2),F(1,7),False),(51,19,P.Q,True)]:
            P.gamma_probe(J,("0000","1111","1011","0101","0100"),s,q,t)
    def test_gamma_rank_and_gap(self):
        for J in (0,1,100,10000):
            for j in (1,4):
                a=P.responses(j,J);self.assertEqual(len(set(a.values())),16)
                for s in (1,-4):
                    gap=P.noise_gap(J,j,s);pairs=sorted(F(k)+F(s)*P.Q*v for k in range(5) for v in a.values())
                    self.assertTrue(gap>0);self.assertGreaterEqual(min(y-x for x,y in zip(pairs,pairs[1:])),gap)
    def test_gamma_controls(self):
        a=P.gamma_probe(1,("1100","1010"),1);b=P.gamma_probe(1,("1100","1001"),1)
        self.assertEqual(a["transport"]["g"][:-1],b["transport"]["g"][:-1])
        self.assertNotEqual(a["transport"]["g"][-1],b["transport"]["g"][-1])
        with self.assertRaises(ValueError):P.gamma_probe(1,("1100",),0)
        with self.assertRaises(ValueError):P.gamma_probe(1,("1100",),5)
        g=a["transport"]["g"][:];g[0]+=10
        with self.assertRaises(ValueError):P.decode_gamma(a["chart"],g,2,1)
    def test_conjugated_intersection(self):
        a=P.I.source_chart(3,3);s=F(-3,2)
        b=P.encode(a,("1010","0110","1111"));c=P.encode(a,("1111","0011","1001"));d=P.encode(a,("1101","1011","0110"))
        g=lambda x:P.R.raw_gamma(a,x,s)["output"];m=lambda x,y:P.transport_product(a,x,y,s)
        self.assertEqual(m(g(b),g(c)),g(P.point_product(a,b,c)))
        self.assertEqual(m(m(g(b),g(c)),g(d)),m(g(b),m(g(c),g(d))))
        self.assertEqual(m(g(b),g(b)),g(b))
        self.assertNotEqual(P.point_product(a,g(b),g(c)),m(g(b),g(c)))
    def test_mixed_ages(self):
        a=P.I.source_chart(0,2);x=P.encode(a,("1000","0100"))
        r=P.multi_age_grade(a,x,1)[1]["1100"];self.assertGreater(r["total"],0);self.assertEqual(r["common"],0)
    def test_talisman(self):
        for b in P.BITS:
            v=P.talisman_port([b]);self.assertEqual(v["word"]["bits"],b)
            self.assertEqual(v["recovered"],v["chronology"]["C"])
    def test_end_to_end(self):
        r=P.coupled_probe(11,("1000","1000"),F(-3,2))
        self.assertEqual(r["talisman"]["word"]["bits"],"10001000")
        self.assertEqual(r["talisman"]["recovered"],r["gamma"]["chronology"]["C"])
        self.assertIn("anchor",r["gamma"])
if __name__=="__main__":unittest.main()
