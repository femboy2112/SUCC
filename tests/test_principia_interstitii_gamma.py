import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import unittest

p=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_interstitii_gamma/probe.py'
s=importlib.util.spec_from_file_location('interstitii_gamma',p)
M=importlib.util.module_from_spec(s);s.loader.exec_module(M)

class GammaInterstitium(unittest.TestCase):
    def test_original_poles(self):
        def f(j):return (Q(4,8*j-7)-Q(2,8*j-4)-Q(1,8*j-3)-Q(1,8*j-2))/16
        for n,k,g in [(0,1,1),(12,16,3),(53,48,9),(701,16,4)]:
            a=M.block(n,k,g)
            self.assertEqual(a['signed'],sum(16**(g-j)*(f(n+k+j)-f(n+j)) for j in range(1,g+1)))
            self.assertLessEqual(a['abs_lower'],-a['signed'])
            self.assertLessEqual(-a['signed'],a['abs_upper'])
    def test_composition(self):
        for n in (0,3,26):
            for g,j in ((1,3),(3,2),(4,4)):
                self.assertEqual(M.block(n,16,g+j)['signed'],16**j*M.block(n,16,g)['signed']+M.block(n+g,16,j)['signed'])
    def test_q_integer(self):
        for g in range(1,9):
            for t in (Q(0),Q(1,16),Q(5,7),Q(1)):
                self.assertEqual(M.blocking_polynomial(g,t),M.q_integer(g,t))
    def test_gamma_ratios(self):
        for n in (0,5,77):
            a=M.gamma_pair_ratio(n,16,3)
            self.assertEqual(a*M.gamma_pair_ratio(n+3,16,7),M.gamma_pair_ratio(n,16,10))
            self.assertNotEqual(a,M.gamma_pair_ratio(0 if n else 1,16,3))
    def test_marked_phase_and_mutations(self):
        prefix,_,_=M.N.source_journal(70)
        nonzero=False
        for n in (5,12,31):
            for h in (Q(1),Q(-5),Q(1,16)):
                r=M.mirror_edge(n,16,3,h,prefix)
                x,y=r['signed_X_twist'],r['signed_H_twist']
                self.assertEqual(x+y,0)
                self.assertNotEqual(x-y,0)
                self.assertEqual(r['reciprocal_modulus'],1)
                self.assertEqual(r['signed_future_bounds'][1],16**3*r['signed_future_bounds'][0])
                nonzero|=bool(r['raw_integer_phase'])
        self.assertTrue(nonzero)
    def test_primitive(self):
        for h in (-128,-16,-3,1,16,48,256,33):
            u,d=M.primitive(h)
            self.assertNotEqual(u%16,0);self.assertEqual(h,u*16**d)
    def test_inverse_ports(self):
        s={(1,0):(Q(1,7),Q(-1,2)),(-5,2):(Q(-1,3),Q(1,9))}
        for n in range(-4,5):
            v=M.shift_ports(s,n)
            self.assertEqual(M.shift_ports(v,-n),s)
            self.assertEqual(M.norm2(v),M.norm2(s))
        self.assertNotEqual(M.shift_ports(M.positive(M.shift_ports(s,1)),-1),s)
    def test_suspension_group(self):
        s={(1,0):(Q(2,7),Q(1,9))};age=Q(3,7)
        for t in (Q(-5,3),Q(1),Q(11,8)):
            for r in (Q(-3),Q(2,9),Q(6,5)):
                self.assertEqual(M.suspension(*M.suspension(age,s,t),r),M.suspension(age,s,t+r))
            self.assertEqual(M.suspension(*M.suspension(age,s,t),-t),(age,s))
    def test_strobe(self):
        s={(1,0):(Q(1),Q(0)),(3,4):(Q(0),Q(1))}
        self.assertEqual(M.suspension(Q(2,3),s,3),(Q(2,3),M.shift_ports(s,3)))
    def test_gini_independent(self):
        v=[Q(1,7),Q(-2,3),Q(9,11),Q(0),Q(1,7)]
        self.assertEqual(M.gini(v),sum(abs(x-y) for x in v for y in v)/len(v)**2)
        self.assertEqual(M.gini([x+5 for x in v]),M.gini(v))
        self.assertEqual(M.gini([-16*x for x in v]),16*M.gini(v))
        self.assertLessEqual(M.gini([x+y for x,y in zip(v,v[::-1])]),2*M.gini(v))
    def test_chord_exact_orders(self):
        v=[Q(0),Q(1,7),Q(-1,5)]
        for m in (3,5,15):
            t=Q(1,2*m)
            a=M.chord(v,m,t);b=M.chord(v,m,-t/2)
            self.assertEqual(a['linear_speed'],b['linear_speed'])
            self.assertEqual(b['quadratic_quotient'],2*a['quadratic_quotient'])
            self.assertEqual(M.chord([Q(5)]*3,m,t)['chord'],0)
    def test_outside_fold_rejected(self):
        with self.assertRaises(ValueError):M.chord([Q(0),Q(1)],3,Q(1))
    def test_observed_interval(self):
        v=M.native([(3,3),(5,2)],13,steps=1)
        e=v['edges'][0]
        self.assertGreater(e['kinetic']['native_speed_interval'][0],0)
        self.assertLessEqual(e['primitive_remaining'][0],e['primitive_remaining'][1])
        self.assertLessEqual(max(e['total_reservoir_box'][0],v['rows'][0]['box'][0]),min(e['total_reservoir_box'][1],v['rows'][0]['box'][1]))
    def test_coherent_countermodel(self):
        c=M.controls()
        self.assertEqual(c['coherent_constant_energy'],M.N.cap(3))
        self.assertEqual(c['coherent_memory']+c['coherent_constant_energy']/16**10,c['coherent_constant_energy'])

if __name__=='__main__':unittest.main()
