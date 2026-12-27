import sys
from pathlib import Path
import unittest
from dataclasses import replace
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_compensationis_virasorianae"
sys.path.insert(0,str(P))
import compensatio as c
import probe as cv_probe
sys.path.pop(0)

class Compensation(unittest.TestCase):
    def test_reproducible_probe(self):
        z=cv_probe.run()
        self.assertEqual(z["counts"]["Q_square_holdouts"],96)
        self.assertEqual(z["counts"]["quartet_holdouts"],48)
        self.assertEqual(z["counts"]["seam_contractions"],48)
        self.assertEqual(z["counts"]["fresh_literal_replay"],32)
    def test_alias_mutation(self):
        e=c.D.event((8,16),-1);f=c.D.event((16,8),-1)
        with self.assertRaises(ValueError):c.validate(replace(e,C=f.C))
        with self.assertRaises(ValueError):c.seam_total(e,f,(0,0,0,0),(c.word_vacuum(e.word),0))
    def test_local_not_net(self):
        self.assertEqual(c.D.word_anomaly((1,3))["c"],0)
        self.assertEqual([c.rank(a,False).c-26 for a in (1,3)],[-10,10])
        self.assertEqual([c.rank(a).added+c.rank(a).surplus for a in (1,3)],[5,5])
        self.assertIsNone(c.D.loop((1,3)))
    def test_zero_modes_not_erased(self):
        r=c.rank(3);s=((),((("c",0),),)+((),)*(r.surplus-1),())
        self.assertEqual(c.occupation(r,s),0)
        self.assertFalse(c.K(r,s));self.assertFalse(c.H(r,s))
        self.assertTrue(c.fibonacci_block(3,s))
    def test_seam_degree_zero(self):
        src=c.C.native_source();e=c.D.event((1,3),0);f=c.D.event((2,2),0)
        self.assertEqual(c.same_world(e,f,src),(0,0,-2,0))
        self.assertEqual(c.seam_delta((0,0,-2,0),0),{4:-2})
        self.assertEqual(c.seam_delta((0,0,0,0),0),{})
    def test_root_unchanged(self):
        r=c.rank(2);self.assertEqual((r.native,r.added,r.surplus),(13,0,0))
        s=((),(),(("b",-2),))
        self.assertEqual(c.full_Q(r,s),c.retained_Q(r,s))
        self.assertEqual(c.exp_R(r,c.ket(s)),c.ket(s))
if __name__=="__main__":unittest.main()
