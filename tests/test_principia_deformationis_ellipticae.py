"""Exact compact elliptic deformation and native source regressions."""
import importlib.util
import unittest
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_deformationis_ellipticae'
S=importlib.util.spec_from_file_location('deformation_probe',P/'probe.py')
D=importlib.util.module_from_spec(S);S.loader.exec_module(D)

class Deformation(unittest.TestCase):
    def test_jet_inverse_and_chirality(self):
        for z,t in product([Q(1,4),Q(1),Q(2),Q(-3)],[Q(2),Q(4),Q(1,2),Q(-3)]):
            x=z*z*(t*(t+1)-z);y=z*t
            if x in (0,Q(-1,432)):continue
            a,b=D.jets(x,z,y)
            self.assertEqual(D.reconstruct(a,b),(x,z,y))
            self.assertEqual(D.jets(x,z,-z-y),(a,-b))

    def test_two_jets_not_one(self):
        # Same residual epsilon=1, but different t and x.
        a=D.jets(27,3,6);b=D.jets(216,6,18)
        self.assertEqual(a[0],b[0]);self.assertNotEqual(a[1],b[1])

    def test_chart_boundary_is_not_a_zero_rail(self):
        for a,b in [(1,0),(-2,0)]:
            with self.assertRaises(ValueError):D.reconstruct(a,b)
        with self.assertRaises(ValueError):D.jets(0,2,2)
        self.assertEqual(D.jets(32,4,8),(0,10))
        self.assertEqual(D.jets(32,4,-12),(0,-10))

    def test_fold_branches_and_nonreal(self):
        for x,t,pred in [(15,2,3),(32,2,2),(35,2,1),(77,4,3),(77,0,1)]:
            r=D.lift(x,t)
            self.assertEqual(len(r['real']),pred)
            self.assertEqual(sum(r['multiplicity'].values())+2*r['nonreal_pair'],3)
            for a,b in r['real'].values():
                self.assertLessEqual(D.cubic(x,Q(t),a)*D.cubic(x,Q(t),b),0)

    def test_same_projection_and_order(self):
        r=D.lift(35,4)
        self.assertLess(r['real']['negative'][1],0)
        self.assertLess(r['real']['small'][1],r['real']['large'][0])
        self.assertLess(D.epsilon_interval(r,'large')[1],Q(1,2))
        self.assertGreater(D.epsilon_interval(r,'small')[0],Q(1,2))

    def test_positive_native_excess_and_fold_cut(self):
        for x,m in [(35,4),(77,5),(143,8)]:
            a,b=D.edge(x,m);self.assertGreater(a,0);self.assertLessEqual(a,b)
            c,e=D.edge(x,m+1);self.assertLess(e,b)
            A=m*(m+1)
            if A**3>=Q(27,2)*x:
                self.assertLessEqual(b,Q(81)*x/(4*A**4))
        with self.assertRaises(ValueError):D.edge(32,2)

    def test_p_adic_depth_with_three_extra(self):
        for z,t,p in [(2,4,3),(1,7,5),(3,7,7),(Q(1,4),Q(1,2),2)]:
            x=Q(z)**2*(Q(t)*(t+1)-z);y=Q(z)*t
            e=x/Q(z)**3
            if D.vp(e,p)>0:
                a,b=D.jets(x,z,y)
                self.assertEqual(D.vp(1-a,p),D.vp(e,p)+D.vp(3,p))
                self.assertEqual(D.vp(b,p),D.vp(e,p)+2*D.vp(3,p)+D.vp(2*t+1,p))
        self.assertEqual(D.vp(1-D.jets(72,2,8)[0],3),3)

    def test_exact_gauss_manin_polynomial_certificates(self):
        self.assertEqual(D.gm_polynomial_receipts(),[{},{}])

    def test_independent_rational_coboundary(self):
        # Point-evaluation oracle independent of sparse polynomial constructor.
        for x,z in product([Q(1,7),Q(-1,1000),Q(35)],[Q(-3,5),Q(1,3),Q(7)]):
            d=1+432*x;f=4*z**3+z*z+4*x;fp=12*z*z+2*z
            M=D.gm(x)
            p0=(-24*x-(288*x+1)*z-4*z*z)/(2*x*d)
            dp0=(-(288*x+1)-8*z)/(2*x*d)
            p1=(2-12*z-144*z*z)/d;dp1=(-12-288*z)/d
            for k,p,dp in ((0,p0,dp0),(1,p1,dp1)):
                a,b=M[k]
                self.assertEqual((a+b*z)*f+dp*f-p*fp/2,-2*z**k)

    def test_period_equation(self):
        for x in [Q(1,20),Q(-1,1000),Q(35),Q(100)]:
            a,b=D.pf_check(x)
            self.assertEqual(x*(1+432*x)*a,-(1+864*x))
            self.assertEqual(x*(1+432*x)*b,-60)
        for x in (0,Q(-1,432)):
            with self.assertRaises(ValueError):D.gm(x)

    def test_three_independent_period_coefficient_routes(self):
        c=D.period_controls(25)
        self.assertEqual(c[:4],[1,-60,13860,-4084080])
        self.assertTrue(all(v.denominator==1 for v in c))

    def test_exact_nilpotent_gauss_manin_residues(self):
        r0=((Q(0),Q(1)),(Q(0),Q(0)))
        r1=((Q(-1,6),Q(-1)),(Q(1,36),Q(1,6)))
        for x in (Q(1,7),Q(-1,1000),Q(35)):
            g=D.gm(x)
            for i,j in product(range(2),repeat=2):
                self.assertEqual(g[i][j],r0[i][j]/x+r1[i][j]/(x+Q(1,432)))
        for r in (r0,r1):
            for i,j in product(range(2),repeat=2):
                self.assertEqual(sum(r[i][k]*r[k][j] for k in range(2)),0)

    def test_x_adic_period_clock_common_prefix(self):
        for x,pqs in ((6,[(2,1),(3,1)]),(45,[(3,2),(5,1)]),(77,[(7,1),(11,1)])):
            for k in range(1,8):
                a,b=D.finite_period_clock(x,k),D.finite_period_clock(x,k+3)
                self.assertEqual(a['total'],a['modulus']*a['carry']+a['residue'])
                self.assertEqual(b['residue']%a['modulus'],a['residue'])
                for p,e in pqs:
                    self.assertEqual((b['total']-a['total'])%p**(k*e),0)
        self.assertNotEqual(D.finite_period_clock(35,6)['carry'],0)

    def test_native_shadow_and_source_sheet(self):
        r=D.source_receipt(55,list(range(2,7)),9)
        for row in r['branches']:
            n=row['n'];self.assertEqual(row['chronological']['t'],n)
            self.assertEqual(row['forward_readout']['t'],1+Q(row['X']))
            self.assertEqual(sum(row['chronological']['multiplicity'].values())+2*row['chronological']['nonreal_pair'],3)
        for raw in r['native']['raw']:
            if any(p=='Z' and Q(v)!=0 for _,p,_,v in raw['atoms']):
                full=sum(Q(v) for _,_,_,v in raw['atoms'])
                cut=sum(Q(v) for _,p,_,v in raw['atoms'] if p!='Z')
                self.assertNotEqual(full,cut)

    def test_receipt_replay(self):
        self.assertEqual(D.run(),json.loads((P/'RESULTS.json').read_text()))
