import sys,unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_reactionis_absolutae"
sys.path.insert(0,str(P))
import reaction as A
class Reaction(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=A.E.recover(262)
        cls.bank=A.IM.cover(2,2,F(3,5))
    def test_full_cell_and_boundary(self):
        q=256
        a=A.branches(F(),F(1),F(),0,q)
        self.assertEqual(len(a),16);self.assertTrue(all(z["p"]==F(1,16) for z in a.values()))
        b=A.branches(F(),F(1),F(1,3),255,q)
        self.assertEqual(len(b),17);self.assertEqual(sum(z["p"] for z in b.values()),1)
        self.assertEqual(b[240]["p"],F(1,24))
        self.assertEqual(b[0]["p"],F(1,48))
    def test_literal_two_signed_holdouts(self):
        for s,h in ((64,1),(192,-3)):
            x=A.source_path(self.rows,s,48,h,256)
            self.assertEqual(x["path_probability"],x["terminal_length"]/F(256*16**47))
            self.assertGreater(x["path_probability"],0)
    def test_boundary_initial_and_exact_path(self):
        x=A.native_path([F(),F(),F()], [F(),F()],256)
        self.assertEqual(x["path_probability"],F(1,256*16**2))
        self.assertEqual(x["terminal_length"],1)
        self.assertEqual(x["records"][-1]["xi"],0)
    def test_predecessor_exact_against_enumeration(self):
        for t in (F(1,3),F(-19,7),F(0),F(256)):
            q=256;T=[0,1,17,255]
            direct=[a for a in range(q) if set(A.branches(F(),F(1),t,a,q))&set(T)]
            self.assertEqual(A.predecessor_cells(T,q,t),direct)
    def test_parent_score_and_reaction(self):
        rep=A.IM.shell(self.rows,64,48,1,self.bank)
        c=A.actual_case(self.rows,self.null,rep,self.bank)
        self.assertEqual(c["repeat"]["hits"],rep["repeat"])
        self.assertEqual(c["work"]["native"]+c["work"]["reaction"],c["work"]["RC_selected"])
    def test_lock_preserves_forces_and_native_budget(self):
        x=A.lock_case(self.rows,self.null,64,64,1,256,cut_power=2)
        self.assertEqual(x["repeat"]["hits"],62)
        self.assertLessEqual(x["repeat"]["native_capital"]*x["path"]["path_probability"],1)
        self.assertGreater(x["repeat"]["CRT_capital"],1)
        self.assertLess(x["repeat"]["rare_hits"],x["repeat"]["hits"])
    def test_rare_terminal_clip_positive_control(self):
        q=256;t=F(1,4096);xi=1-t/32;x0=xi/q;f=t/q
        path=A.native_path([x0,16*x0+f],[f],q)
        self.assertEqual(path["records"][-1]["cell"],16)
        self.assertEqual(path["terminal_length"],t)
        self.assertEqual(path["records"][-1]["probability"],t/16)
        r=A.repeat_reaction(path,[[],[16]],[F(),F(1,q)],F(256),3)
        self.assertEqual(r["rare_hits"],1)
        self.assertEqual(r["hit_probability_product"],t/16)
        self.assertLess(path["path_probability"],F(1,q*16))
    def test_mutations(self):
        with self.assertRaises(AssertionError):
            A.native_path([F(0),F(1,19)],[F(0)],256)
        with self.assertRaises(ValueError):
            A.native_path([F(0)],[],16)
        # Independent-cell mutation gives the wrong probability for two raw labels.
        x=A.native_path([F(0),F(0)],[F(0)],256)
        self.assertNotEqual(x["path_probability"],F(1,256**2))
    def test_lock_tube_lower(self):
        x=A.tube_bound(64,32,1,256)
        self.assertGreater(x["measure_lower"],0);self.assertLess(x["measure_lower"],x["measure_upper_for_declared_tube"])
    def test_small_posterior_mass_no_wrap_mutation(self):
        a=A.branches(F(1,80),F(1,40),F(0),0,256)
        self.assertEqual(len(a),1);self.assertEqual(a[0]["p"],1)
        self.assertEqual((a[0]["lo"],a[0]["hi"]),(F(1,5),F(2,5)))
if __name__=="__main__":unittest.main()
