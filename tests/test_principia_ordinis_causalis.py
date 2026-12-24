from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_ordinis_causalis/probe.py'
S=importlib.util.spec_from_file_location('ordinis_probe',P);R=importlib.util.module_from_spec(S);S.loader.exec_module(R)

class OrdinisTests(unittest.TestCase):
    def test_strict_clock_warp(self):
        x=(('a','A',F(-2)),('b','B',F(0)),('c','C',F(3)))
        self.assertEqual(R.signature(x),R.signature(R.clock_transform(x,lambda t:t**3+t)))
    def test_tie_preserved_and_distinct(self):
        x=(('a','A',F(1)),('b','B',F(1)))
        self.assertEqual(R.signature(x),R.signature(R.clock_transform(x,lambda t:2*t+5)))
        self.assertNotEqual(R.signature(x),R.signature((('a','A',F(1)),('b','B',F(2)))))
    def test_reordering_not_clock_warp(self):
        x=(('a','A',1),('b','B',2)); self.assertNotEqual(R.signature(x),R.signature((('a','A',2),('b','B',1))))
    def test_duplicate_mark_rejected(self):
        with self.assertRaises(ValueError):R.signature((('a','A',1),('a','B',2)))
    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):R.linear_extensions(('a','b'),(('a','b'),('b','a')))
    def test_independent_extension_oracle(self):
        ids=('a','b','c','d','e');edges=(('a','c'),('b','c'),('c','e'))
        x=R.linear_extensions(ids,edges);self.assertEqual(set(x),set(R.direct_extensions(ids,edges)));self.assertTrue(R.connected(x))
    def test_commuting_but_distinct_marked_histories(self):
        s=R.poset_cases()['commuting'];self.assertEqual(s['distinct_endpoints'],[2]);self.assertEqual(s['distinct_state_histories'],2)
    def test_noncommuting(self):
        self.assertEqual(R.poset_cases()['noncommuting']['distinct_endpoints'],[5,6])
    def test_reset_coalescence_not_commutation(self):
        s=R.poset_cases()['reset_masks_different_prefixes'];self.assertEqual(s['distinct_endpoints'],[0]);self.assertEqual(s['distinct_state_histories'],2)
    def test_partial_domain(self):
        s=R.poset_cases()['partial_legal_domain'];self.assertEqual(len(s['extensions']),2);self.assertEqual(s['legal_count'],1)
    def test_known_mark_fibre_subset(self):
        bank=R.catalogue();r=(('A','B','C'),1)
        a=set(R.fibre(bank,R.unknown_index,R.unknown_index(r)));b=set(R.fibre(bank,R.known_index,R.known_index(r)))
        self.assertTrue(b<a);self.assertEqual(len(b),3)
    def test_realized_joint_endpoint(self):
        bank=R.catalogue();r=(('A','B','C'),1)
        a=set(R.fibre(bank,R.known_index,R.known_index(r)));b=set(R.fibre(bank,R.with_endpoint,R.with_endpoint(r)))
        self.assertTrue(b<a);self.assertEqual(b,{r})
        self.assertEqual(R.fibre(bank,R.with_endpoint,(R.known_index(r),999)),())
    def test_full_joint_projection_residuals(self):
        t=R.tower(R.catalogue()); self.assertEqual(t[-1]['green_residual_exact'],'0');self.assertEqual(t[-1]['scalar_residual_exact'],'0')
        for a,b in zip(t,t[1:]):self.assertGreaterEqual(F(a['green_residual_exact']),F(b['green_residual_exact']))
        self.assertGreater(F(t[0]['green_residual_exact']),F(t[1]['green_residual_exact']))
    def test_deletion_not_orbit(self):
        s=R.receipt()['clock'];self.assertNotEqual(s['original_signature'],s['deletion_signature']);self.assertEqual(s['original_signature'],s['warped_signatures'][0])

if __name__=='__main__':unittest.main()
