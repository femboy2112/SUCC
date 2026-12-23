from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import unittest

p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_ptolemaica/probe.py'
s=importlib.util.spec_from_file_location('ptol_probe',p)
R=importlib.util.module_from_spec(s);s.loader.exec_module(R)

class Ptolemaica(unittest.TestCase):
    def test_equal_marginals(self):
        a,b=R.graph(9,-1),R.graph(9,1)
        self.assertEqual(R.marginal(a,0),R.marginal(b,0))
        self.assertEqual(R.marginal(a,1),R.marginal(b,1))
    def test_transverse(self):
        self.assertEqual(R.graph_pair(3)['transverse'],'8/3')
    def test_holdout_graph(self):
        self.assertEqual(R.graph_pair(81)['transverse'],'320/81')
    def test_cancel_vs_reinforce(self):
        d=R.graph_pair(9)
        self.assertEqual(d['cancel_sum'],{'0':'1'})
        self.assertEqual(len(d['reinforce_sum']),9)
    def test_unresolved_mark(self):
        d=R.hidden_mark()
        self.assertEqual(d['transverse'],'0')
        self.assertEqual(d['unresolved'],'4')
    def test_equal_models(self):
        a=R.graph(3,1)
        self.assertEqual(R.transverse(a,a,lambda x:x[0],lambda x:x[1])['full'],'0')
    def test_invalid_measure(self):
        with self.assertRaises(ValueError): R.signed_law({(0,):Q(2)},{(0,):Q(1)})
    def test_invalid_graph(self):
        with self.assertRaises(ValueError):R.graph_pair(4)
    def test_nonzero_coarse_retained(self):
        a={(0,0):Q(1)};b={(1,0):Q(1)}
        t=R.transverse(a,b,lambda x:x[0],lambda x:x[1])
        self.assertEqual(t['coarse'],'4');self.assertEqual(t['transverse'],'0')
    def test_inherited_calibration(self):
        R.C.calibrate()
    def test_native_first(self):
        d=R.cohort(81,[(3,1)],0)
        self.assertEqual(d['L'],3);self.assertTrue(d['mixed_diagonal']['1']['separates_product'])
    def test_folded_mode_not_compared(self):
        self.assertNotIn('3',R.cohort(81,[(3,1)],3)['mixed_diagonal'])
    def test_native_distinct_start(self):
        a=R.cohort(81,[(3,1)],0);b=R.cohort(81,[(3,1)],3)
        self.assertGreater(b['first'],a['last'])
        self.assertNotEqual(a['mixed_diagonal'],b['mixed_diagonal'])
    def test_heldout_offset(self):
        d=R.cohort(81,[(3,1)],6)
        self.assertEqual(d['L'],3)
        self.assertTrue(d['mixed_diagonal']['1']['separates_unit_graph'])
    def test_moment_discovery_bound(self):
        a=R.moment_rival(3,2,1)
        self.assertGreater(a['first_different_pulse'],3)
        self.assertLessEqual(a['first_different_pulse'],a['discovery_by'])
    def test_moment_heldout(self):
        a=R.moment_rival(4,2,4)
        self.assertLessEqual(a['first_different_pulse'],a['discovery_by'])
    def test_close_moment_twin(self):
        a=R.moment_rival(2,2,2,True)
        self.assertLessEqual(Q(a['certified_close_bound']),Q(1,32))
        self.assertLessEqual(a['first_different_pulse'],a['discovery_by'])
    def test_native_exact_prefix_oracle(self):
        for n in (4,9,17):
            a,e=R.C.floor_phase(n)
            self.assertLessEqual((R.U.direct_prefix(n,n)-Q(a,R.C.SCALE))%1,e)

if __name__=='__main__':unittest.main()
