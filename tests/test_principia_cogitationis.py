from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import unittest

p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_cogitationis/probe.py'
s=importlib.util.spec_from_file_location('cogitationis_probe',p)
R=importlib.util.module_from_spec(s);s.loader.exec_module(R)

class Cogitationis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s=R.synthetic()
    def test_xor_synergy(self):
        self.assertEqual(self.s['xor']['interaction'],'1/8')
        self.assertEqual(self.s['xor']['risks'],['1/8','1/8','1/8','0'])
    def test_redundancy(self):
        self.assertEqual(self.s['redundancy']['interaction'],'-1/8')
    def test_joint_support(self):
        self.assertEqual(self.s['nonrectangular_holdout']['joint_cells'],3)
    def test_model_mass(self):
        self.assertEqual(self.s['missing_model']['alpha'],'1/4')
        self.assertEqual(self.s['missing_model']['green_model_defect'],'1/72')
    def test_invisible_missing_mass(self):
        self.assertEqual(self.s['invisible_missing_model']['alpha'],'1/2')
        self.assertEqual(self.s['invisible_missing_model']['green_model_defect'],'0')
    def test_all_unknown(self):
        self.assertEqual(R.mass_split([((1,),Q(1))],lambda r:False,lambda r:Q(0))['alpha'],'1')
    def test_empty_rejected(self):
        with self.assertRaises(ValueError):R.mass_split([],lambda r:False,lambda r:Q(0))
    def test_growth(self):
        self.assertEqual([x['alpha'] for x in self.s['model_growth']],['3/4','1/2','1/4','0'])
    def test_temporal_fixed_model(self):
        self.assertEqual(sorted(x['alpha'] for x in self.s['fixed_model_posterior_tower'][1]),['0','1/2'])
    def test_native_horizon(self):
        d=R.native_case(2,7);self.assertEqual(d['marks'],len(d['full_atoms']))
        self.assertGreater(d['unrepresented_marks'],0)
    def test_native_heldout(self):
        d=R.native_case(13,29);self.assertGreater(d['new_forms'],0)
        self.assertNotEqual(d['integer_carry'],'0')
    def test_native_invalid(self):
        with self.assertRaises(ValueError):R.native_case(8,7)
    def test_native_omitted_carry_mutation(self):
        n,J=3,8;b=R.native_bank(J)
        v=sum(R.U.weight(n,j)*v for j,k,v in b if k[1]!='Z')
        self.assertNotEqual(v,R.U.direct_prefix(n,J))
    def test_tail_twins(self):
        h=(0,1,0);self.assertEqual((h+(0,))[:-1],(h+(1,))[:-1])
        self.assertNotEqual((h+(0,))[-1],(h+(1,))[-1])

if __name__=='__main__':unittest.main()
