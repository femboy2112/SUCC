import unittest,sys,itertools
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_reactivationis_spectralis"))
import reactivation as R
class Reactivation(unittest.TestCase):
    def test_words(self):
        expected=[((1,1,1,1),65,31,161),((1,3),5,19,11),((2,2),7,1,1),((3,1),11,29,17)]
        for b,e in zip(R.WORDS,expected):
            a=R.block(b);self.assertEqual(tuple(a[k] for k in ("word","C","x","y")),e)
            self.assertEqual(R.actual_blocks(a["x"],1)[0]["word"],b)
            R.skeleton_tape([b],a["x"])
    def test_rank_and_full_carry(self):
        seen=set()
        for n in range(1,5):
            for b in itertools.product(R.WORDS,repeat=n):
                m=R.mark_blocks(b);key=(m["K"],m["residue"])
                self.assertNotIn(key,seen);seen.add(key)
                self.assertEqual(R.decode_ternary(*key)["labels"],b)
                self.assertEqual(R.decode_terminal(m["K"],m["y"]+5*m["dy"])["source"],m["x"]+5*m["dx"])
    def test_ambiguous_without_rank(self):
        self.assertEqual(R.decode_terminal(4,161)["source"],31)
        self.assertEqual(R.decode_terminal(2,161)["source"],285)
        with self.assertRaises(ValueError):R.decode_ternary(4,26)
        with self.assertRaises(ValueError):R.decode_ternary(1,1)
    def test_flags(self):
        for b in itertools.product("01",repeat=4):
            w="".join(b);self.assertEqual(R.unflags(*R.general_flags(w)),w)
        self.assertFalse(R.actual_blocks(2,1)[0]["hit"])
    def test_residue_ports(self):
        self.assertEqual([len(v) for v in R.unit_images().values()],[2,18,18,18])
        for k,n in [(2,3),(4,10),(6,33),(8,109)]:
            found=0
            for r in range(3**k):
                try:R.decode_ternary(k,r)
                except ValueError:continue
                found+=1
            self.assertEqual(found,n)
    def test_gamma_full_carry(self):
        for J,s,q in [(0,2,R.Q),(9,-1,R.Q),(31,F(3,2),F(2,11)),(5,0,R.Q)]:
            a=R.I.source_chart(J,5);x=[F((-1)**i,i+1) for i in range(len(a["denominators"]))]
            r=R.order_raised(a,x,s,q)
            self.assertEqual(R.R.raw_gamma(a,r["output"],-s,q)["output"],x)
    def test_aggregate_origin(self):
        a=R.I.source_chart(9,5);x=R.R.join(a,R.R.zeros(5),1,[R.R.zeros(3) for _ in range(6)])
        r=R.order_raised(a,x,2);self.assertTrue(any(r["boundary"]));self.assertTrue(any(r["leakage"]))
    def test_hidden_impulse(self):
        for J,t,s in [(0,2,1),(11,7,2),(89,13,1),(11,7,-2)]:
            h=R.hidden_impulse(J,t,s)
            self.assertNotEqual(h["anchor"]["anchor"],0)
    def test_signal(self):
        for J,s,q in [(0,1,R.Q),(11,-2,R.Q),(23,F(1,2),F(1,9))]:
            R.signal_probe(J,R.WORDS,s,q)
        with self.assertRaises(ValueError):
            R.signal_probe(1,R.WORDS,0)
    def test_missing_terminal(self):
        a=R.signal_probe(13,("1100","1010"),1)["transport"]["g"]
        b=R.signal_probe(13,("1100","1001"),1)["transport"]["g"]
        self.assertEqual(a[:-1],b[:-1]);self.assertNotEqual(a[-1],b[-1])
    def test_mutation_rejection(self):
        r=R.signal_probe(7,R.WORDS,2);g=r["transport"]["g"][:];g[0]+=10
        with self.assertRaises(ValueError):R.decode_signal(r["chart"],g,1,2)
    def test_native_source_mask(self):
        for b,n in [(("1100",),11),(("1111",),92),(("1111","1001"),821)]:
            p=R.port_decode(b);self.assertEqual(p["source"]["clock"],n)
            self.assertEqual(p["decode"]["labels"],b)
if __name__=="__main__":unittest.main()
