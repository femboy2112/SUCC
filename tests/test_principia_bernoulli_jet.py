"""Regression tests for prime-resolved Green jets and signed analytic bounds."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_bernoulli_jet'
S=importlib.util.spec_from_file_location('jet_probe',P/'probe.py')
V=importlib.util.module_from_spec(S);S.loader.exec_module(V)

class BernoulliJet(unittest.TestCase):
    def test_zero_order(self):
        lo,hi=V.analytic_bounds(7,())
        self.assertEqual(hi,V.U.native_remainder_bound(7,7))
        self.assertLess(lo,hi)

    def test_analytic_oracle(self):
        for n,k in [(3,(1,)),(23,(1,2)),(29,(2,1,2))]:
            a,b=V.analytic_oracle(n,k)
            lo,hi=V.analytic_bounds(n,k)
            self.assertLessEqual(lo,a)
            self.assertLessEqual(b,hi)
            self.assertGreater(a,0)

    def test_analytic_jet_limit_bracket(self):
        n=100000
        for k in [(1,),(1,2),(1,2,3)]:
            lo,hi=V.analytic_bounds(n,k)
            from math import factorial,prod
            asym=Q(factorial(len(k)+1)*prod(k),1024)
            scale=n**(len(k)+2)
            self.assertLessEqual(hi*scale,asym)
            self.assertGreater(lo*scale,Q(999,1000)*asym)

    def test_moving_side_cap(self):
        self.assertLessEqual(V.analytic_bounds(10,(100,1000))[1],V.U.native_remainder_bound(10,10))
        with self.assertRaises(ValueError):V.analytic_bounds(0,(0,))

    def test_native_label_congruence(self):
        c=V.V.parameters([],[(3,4),(5,2)],2)
        coords=V.normalize(c,[c['b']+c['M']*t for t in range(c['L'])])
        self.assertEqual(len(coords),135)
        for j in range(4):
            for t in range(c['L']):
                for s in (0,1,2,7):
                    self.assertEqual((coords[t][0]-coords[s][0])%3**j==0,(t-s)%3**j==0)

    def test_exact_euler_telescope(self):
        y=[Q(i*i,37) for i in range(12)]
        for p in (3,5):
            acc=sum((V.primitive([p**a*z for z in y],p)/p**(2*a) for a in range(4)),Q())
            self.assertEqual(acc+V.B.green([p**4*z for z in y])/p**8,V.B.green(y))

    def test_two_axis_folded_remainder(self):
        coords=list(product(range(9),range(5)))
        w=[Q(a,9)+Q(b,5) for a,b in coords]
        r=V.axis_ledger(w,[Q()]*len(w),coords,0,3,2,45,[Q()]*len(w))
        self.assertEqual(Q(r['matched_sum']),0)
        self.assertEqual(Q(r['target']),Q(1,6*81)*(1-Q(1,25)))

    def test_nontrivial_controls(self):
        c=V.jet_controls()
        self.assertGreater(Q(c['lower_depth']['old_cost']),0)
        self.assertEqual(Q(c['lower_depth']['jet_sum']),0)
        self.assertGreater(Q(c['counterrotation']['matched_sum']),0)
        self.assertEqual(Q(c['reinforcement']['matched_sum']),0)
        self.assertGreater(Q(c['reinforcement']['jet_sum']),0)

    def test_moving_residual_counterexample(self):
        for a in (1,2,3):
            m=3**a;x=[(i,0) for i in range(m)]
            w=[Q(i,m) for i in range(m)]
            r=V.axis_ledger([Q()]*m,[-z for z in w],x,0,3,a,m,[Q()]*m)
            self.assertEqual(Q(r['jet_sum']),V.SIXTH*(1-Q(1,m*m)))

    def test_primitive_return(self):
        for p,L in [(3,27),(5,25)]:
            for j in range(V.E.vp(L,p)):
                for u in [1,2,p,p**2,2*p,7]:
                    ds=[abs(x-y) for x in range(L) for y in range(L)
                        if x!=y and V.E.vp(abs(x-y),p)==j]
                    self.assertEqual(V.primitive_return(L,p,j,u),Q(sum(q%u!=0 for q in ds),len(ds)))
        with self.assertRaises(ValueError):V.primitive_return(27,3,3,1)

    def test_native_receipt(self):
        r=json.loads((P/'RESULTS.json').read_text())
        for c in r['native']:
            for row in c['rows']:
                self.assertLess(Q(row['new_upper']),Q(row['old_upper']))
                self.assertLess(Q(row['matched_sum']),Q(row['jet_sum']))
                self.assertTrue(all(j['depth']==row['A']-j['valuation'] for j in row['jets']))
                self.assertTrue(all(j['matched_interval'][0]>0 for j in row['jets']))

    def test_coarse_phase_preserves_selected_green_jet(self):
        # Independent complete grid control: phase offset measurable at level b-1.
        x=[(i,0) for i in range(27)]
        p=3;b=3
        z=[Q((i*i+2*i)%41,41) for i in range(27)]
        coarse=[Q(i%9,7) for i in range(27)]
        def delta(vals):
            return (V.mean_cond(vals,V.label_keys(x,0,p,b),lambda g:V.primitive(g,p))
                  -V.mean_cond(vals,V.label_keys(x,0,p,b-1),lambda g:V.primitive(g,p)))
        self.assertEqual(delta(z),delta([a+b for a,b in zip(z,coarse)]))

if __name__=='__main__':unittest.main()
