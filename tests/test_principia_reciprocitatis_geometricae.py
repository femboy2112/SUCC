import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import unittest
p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_reciprocitatis_geometricae/probe.py'
s=importlib.util.spec_from_file_location('reciprocity',p)
M=importlib.util.module_from_spec(s);s.loader.exec_module(M)

class Reciprocity(unittest.TestCase):
    def test_source_polynomial_moment(self):
        self.assertEqual(sum(w*d*d for d,w in M.lanes),59)
        self.assertEqual(sum(w*d for d,w in M.lanes),15)
        self.assertEqual(M.mean_rate(1,1),Q(179,30))
    def test_rectangle(self):
        for n,k,g in ((0,1,1),(18,16,4),(701,48,5)):
            r=M.rectangle(n,k,g)
            self.assertGreater(r['mass'],0)
    def test_rate_moments(self):
        for k,g in ((1,1),(5,4),(16,7)):
            self.assertEqual(M.moments(k,g,1),M.mean_rate(k,g))
            self.assertGreater(M.moments(k,g,2),M.mean_rate(k,g)**2)
    def test_jet_exact_power(self):
        for power in (1,2,3):
            e1=M.integer_mellin(1023,16,3,power)[1]
            e2=M.integer_mellin(8191,16,3,power)[1]
            self.assertLess(e2,e1)
    def test_unfold_inverse(self):
        for d in (-5,0,7):
            for t in (Q(-9,7),Q(1),Q(17,9)):
                self.assertEqual(M.unfolding(*M.unfolding(d,Q(3,7),t),-t),(d,Q(3,7)))
    def test_unfold_group(self):
        self.assertEqual(M.unfolding(*M.unfolding(-1,Q(2,7),Q(13,11)),Q(-9,5)),
                         M.unfolding(-1,Q(2,7),Q(13,11)-Q(9,5)))
    def test_primitive_phase_channels(self):
        v={(1,0,0):Q(-1,7),(1,0,1):Q(3,5),(-3,2,0):Q(1,9)}
        self.assertEqual(M.shift(M.shift(v,3),-3),v)
        self.assertEqual(M.pairdot(v,v),M.pairdot(M.shift(v,3),M.shift(v,3)))
    def test_memory_coherent_mean(self):
        a={(1,0,0):Q(1)};b={(1,0,0):Q(-1)}
        self.assertEqual(M.pairdot(M.mean_ports([a,b]),M.mean_ports([a,b])),0)
        self.assertEqual(M.pairdot(a,a),1)
    def test_gamma_composition(self):
        for n,k in ((0,1),(11,16),(31,48)):
            self.assertEqual(M.I.gamma_pair_ratio(n,k,2)*M.I.gamma_pair_ratio(n+2,k,3),M.I.gamma_pair_ratio(n,k,5))
    def test_one_form_and_mutation(self):
        c=M.control()
        self.assertNotEqual(c['missing_source_reaction'],0)
        self.assertNotEqual(c['missing_memory_reaction'],0)
    def test_fold_wall(self):
        lo,hi,a=M.grad([Q(0),Q(1,5)],[Q(),Q()],5,1)
        self.assertGreater(a,0);self.assertNotEqual(lo,hi)
    def test_common_mode(self):
        z=[Q(1,7),Q(2,11),Q(5,17)]
        self.assertEqual(M.work(z,3,2),M.work([x+Q(3,5) for x in z],3,2))
        lo,hi,a=M.grad(z,[Q()]*3,3,2)
        self.assertFalse(a);self.assertEqual(sum(lo),0)
        self.assertEqual(lo,hi)
    def test_actual_parent_charts(self):
        r=M.native_receipts()
        self.assertEqual([x['rows'] for x in r],[45,75,225])
        self.assertEqual(sum(len(x['checks']) for x in r),18)
        self.assertTrue(all(not y['ambiguous_pair_evaluations'] for x in r for y in x['checks']))
if __name__=='__main__':unittest.main()
