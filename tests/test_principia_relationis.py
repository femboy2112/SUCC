import importlib.util
from fractions import Fraction as F
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-22/principia_relationis/probe.py'
SPEC=importlib.util.spec_from_file_location('relationis_probe',P)
R=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(R)

class RelationisTests(unittest.TestCase):
    def test_kernel_diagonal_and_periodic(self):
        self.assertEqual(R.b2(F(0)),F(1,6))
        self.assertEqual(R.b2(F(1,3)),R.b2(F(4,3)))
    def test_diameter_and_atoms(self):
        self.assertEqual(R.atomic_controls()['antipodal_energy'],'1/2')
    def test_bad_probability(self):
        with self.assertRaises(ValueError): R.green({F(0):F(2)},{F(0):F(1)})
    def test_sharpness(self):
        vals=[row['KL_over_J_nats'] for row in R.sharpness()]
        self.assertTrue(all(a>b>=4 for a,b in zip(vals,vals[1:])))
        self.assertLess(vals[-1]-4,.0001)
    def test_null(self):
        z=R.study(6,R.MODELS['null'])
        self.assertEqual(z['green_exact'],['0']*5)
        self.assertEqual(z['information_nats'],[0.]*5)
    def test_iid_sufficiency(self):
        z=R.study(6,R.MODELS['iid'])
        self.assertGreater(z['green'][1],0)
        self.assertEqual(z['green_exact'][1:], [z['green_exact'][1]]*4)
    def test_first_order_sufficiency(self):
        z=R.study(8,R.MODELS['first_order'])
        self.assertEqual(z['green_exact'][2:], [z['green_exact'][2]]*3)
        self.assertGreater(z['increments'][1]['green'],0)
    def test_second_order_sufficiency_and_loss(self):
        z=R.study(8,R.MODELS['second_order'])
        self.assertGreater(z['increments'][2]['green'],0)
        self.assertEqual(z['increments'][3]['green_exact'],'0')
    def test_nested_pythagoras(self):
        for model in R.MODELS.values():
            z=R.study(6,model)
            self.assertEqual(sum(F(i['green_exact']) for i in z['increments']),F(z['green_exact'][-1]))
    def test_conditional_shannon_bound(self):
        z=R.study(8,R.MODELS['second_order'])
        for i in z['increments']:
            self.assertGreaterEqual(i['information_nats']+1e-11,4*i['green'])
    def test_holdout_longer_window(self):
        z=R.study(10,R.MODELS['second_order'])
        self.assertGreater(z['increments'][2]['green'],0)
        self.assertEqual(z['increments'][3]['green_exact'],'0')

if __name__=='__main__': unittest.main()
