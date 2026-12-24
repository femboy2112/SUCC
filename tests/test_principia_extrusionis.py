"""Exact native source-extrusion regression and adversarial controls."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_extrusionis'
S=importlib.util.spec_from_file_location('ext_probe',P/'probe.py')
V=importlib.util.module_from_spec(S);S.loader.exec_module(V)

class Extrusio(unittest.TestCase):
    def test_signed_path_transport(self):
        for n,l in ((0,0),(3,1),(7,13),(19,32)):
            self.assertEqual(V.X(n+l),16**l*V.X(n)+V.signed_force_path(n,l))

    def test_real_marked_cell(self):
        c=V.cell(11,16,32)
        self.assertGreater(c['marked_lanes'],len(c['active_shells']))
        self.assertIn(['Z',0],c['removed_shells'])
        self.assertTrue(all(p!=2 for p,s,x in c['active_shells']))
        self.assertTrue(all(not V.killed(p,s,16,32) for p,s,x in c['active_shells']))

    def test_old_forward_return(self):
        c=V.cell(7,144,16)
        self.assertIn([3,1],c['removed_shells'])
        self.assertTrue(V.killed(3,1,16,144))
        self.assertFalse(V.killed(3,2,16,144))

    def test_zero_cell(self):
        c=V.cell(5,16,0)
        self.assertEqual(c['forward_cell_mod1'],'0')
        self.assertEqual(c['active_shells'],[])

    def test_dyadic_period(self):
        # Independent per-lane dyadic period, including raw unreduced denominators.
        for j in range(1,17):
            for (a,d),(aa,dd) in zip(V.U.lanes(j),V.U.lanes(j+16)):
                x={k:v for k,v in V.U.lane_atoms(a,d).items() if k[0]==2}
                y={k:v for k,v in V.U.lane_atoms(aa,dd).items() if k[0]==2}
                self.assertEqual(x,y)

    def test_survival_counts(self):
        for L,u in product([1,8,21],range(1,25)):
            brute=Q(sum((i-j)%u!=0 for i in range(L) for j in range(L)),L*L)
            self.assertEqual(V.survival(L,u),brute)

    def test_controls(self):
        r=V.controls()
        self.assertEqual(Q(r['uniform_grid']['transverse']),0)
        self.assertGreater(Q(r['uniform_grid']['mixed']),0)
        self.assertEqual(Q(r['coherent_counterrotation']['transverse']),V.cap(15))
        self.assertEqual(Q(r['coherent_counterrotation']['A35']),0)

    def test_ledger_arbitrary_coupled_phase(self):
        x=list(product(range(3),range(5)))
        y=[Q((a*a+3*a*b+b)%19,19) for a,b in x]
        r=V.ledger(y,x,3)
        self.assertEqual(r['transverse'],V.cap(3)-r['A3']-r['A5']+r['mixed'])
        self.assertLessEqual(r['transverse'],r['upper_after3'])
        self.assertLessEqual(r['transverse'],r['upper_after5'])
        self.assertEqual(r['transverse'],V.B.green(y)-V.B.green([3*z for z in y])/9)

    def test_ledger_mutation(self):
        x=list(product(range(3),range(5)))
        y=[Q(a,3)+Q(b,5) for a,b in x]
        r=V.ledger(y,x,15)
        self.assertNotEqual(r['transverse'],V.cap(15)-r['A3']-r['A5'])
        with self.assertRaises(ValueError):V.path_action(y[:-1],x[:-1],{0},15)
        with self.assertRaises(ValueError):V.path_action(y,x,{2},15)

    def test_pinned_native_intervals(self):
        data=json.loads((P/'RESULTS.json').read_text())
        for c in data['native']:
            for row in c['pairs']:
                I=row['intervals'];m=row['m']
                if m==1:self.assertTrue(all(v==[0,0] for v in I.values()))
                else:
                    self.assertGreater(I['transverse'][0],0)
                    self.assertGreater(I['mixed'][0],I['transverse'][1])

    def test_bern_kernel_path_bound(self):
        for m,x,y in product([1,3,15],[Q(1,7),Q(6,7),Q(0)],[Q(1,100),Q(1,3)]):
            self.assertLessEqual(abs(V.kernel(x+y,m)-V.kernel(x,m)),(1+Q(1,m))*y)

    def test_invalid_chronology(self):
        with self.assertRaises(ValueError):V.cell(1,16,16)
        with self.assertRaises(ValueError):V.cell(2,15,16)
        with self.assertRaises(ValueError):V.signed_force_path(1,-1)

if __name__=='__main__': unittest.main()
