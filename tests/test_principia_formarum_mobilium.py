"""Higher-order native moving-frame differential rail regression."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import comb
import unittest

P=Path(__file__).resolve().parents[1]/'research/2026-12-23/principia_formarum_mobilium'
S=importlib.util.spec_from_file_location('mobile_probe',P/'probe.py')
M=importlib.util.module_from_spec(S);S.loader.exec_module(M)

class MobileForms(unittest.TestCase):
    def test_alias_moments(self):
        for p,d in product([3,5,7],range(1,15)):
            self.assertEqual(M.moment(p,d),M.moment_oracle(p,d))
            if d<p:self.assertEqual(M.moment(p,d),comb(2*d,d))
        self.assertEqual(M.moment(3,3),18)
        self.assertEqual(M.moment(5,5),250)
        self.assertEqual(M.moment(1,4),0)

    def test_tomography(self):
        for p in (3,5):
            r=M.tomography(p,2)
            self.assertEqual(len(r['layers']),3)
            self.assertGreater(Q(r['layers'][0]),0)

    def test_invariant_blindness(self):
        for d in (1,2,3,8):
            self.assertEqual(M.real_moment([Q(3)]*9,d),0)
            y=[Q(i%3,3) for i in range(9)]
            self.assertEqual(M.real_moment(y,d),M.real_moment([q+1 for q in y],d))

    def test_higher_order_gram(self):
        p=3;z=[Q((a*a+2*b*a+b)%17,17) for a,b in product(range(9),range(2))]
        coords=list(product(range(9),range(2)))
        for j in (1,2):
            G=M.group_gram(z,coords,p,0,0,j)
            diff=M.band_energy(z,coords,p,0,0,j)-M.band_energy(z,coords,p,0,0,j-1)
            for d in (1,2,3,5):
                self.assertEqual(M.differential_gram(G,p,d)/M.moment(p,d),diff)

    def test_controls(self):
        r=M.controls()
        self.assertGreater(Q(r['co-rotation']['selected_jet']),0)
        self.assertEqual(Q(r['co-rotation']['first_descent']),0)
        self.assertGreater(Q(r['counterrotation']['matched']),0)
        self.assertEqual(Q(r['counterrotation']['matched']),Q(r['counterrotation']['first_descent']))
        self.assertGreater(Q(r['descends_one']['first_descent']),Q(r['descends_one']['matched']))

    def test_folded_other_axis_cap(self):
        p=3;coords=list(product(range(9),range(5)));w=[Q(a,9)+Q(b,5) for a,b in coords]
        r=M.ledger(w,[Q()]*len(w),coords,0,p,2,45,[Q()]*len(w),[1,3])
        cap=Q(1,6*81)-Q(1,6*45**2)
        self.assertEqual(Q(r['other_axis_cap']),cap)
        self.assertEqual(Q(r['axis_target']),cap)
        self.assertEqual(Q(r['first_bound']),cap)

    def test_fully_selected_cap(self):
        p=3;coords=[(i,0) for i in range(9)];w=[Q(i,9) for i in range(9)]
        r=M.ledger(w,[Q()]*len(w),coords,0,p,2,9,[Q()]*len(w),[1,3])
        self.assertEqual(Q(r['other_axis_cap']),0)
        self.assertEqual(Q(r['first_bound']),0)

    def test_coarse_phase_rotation(self):
        p=3;coords=list(product(range(9),range(2)));z=[Q((i*i+2*j)%13,13) for i,j in coords]
        rot=[y+Q(i%3+j,7) for y,(i,j) in zip(z,coords)]
        self.assertEqual(M.band_energy(z,coords,p,0,0,1),M.band_energy(rot,coords,p,0,0,1))

    def test_native_receipt(self):
        r=json.loads((P/'RESULTS.json').read_text())
        for c in r['native']:
            for row in c['rows']:
                self.assertLessEqual(Q(row['first_bound']),Q(row['selected_bound']))
                self.assertGreater(Q(row['matched']),0)
                self.assertEqual(Q(row['other_axis_cap']),0)
                for b in row['bands']:
                    es=list(map(Q,b['energies']))
                    self.assertTrue(all(y>=x for x,y in zip(es,es[1:])))
                    for a in b['actions']:
                        self.assertTrue(all(Q(z['normalized'])==es[a['j']]-es[a['j']-1] for z in a['readings']))

    def test_mutation_wrong_alias(self):
        p,d=3,3
        self.assertNotEqual(M.moment(p,d),comb(2*d,d))  # central binomial alone wrong
        with self.assertRaises(ValueError):M.moment(3,0)
        with self.assertRaises(ValueError):M.real_layers([Q(1)]*10,3)

    def test_native_chronological_label_sides(self):
        c=M.V.parameters([],[(3,3),(5,2)],2);L=c['L'];n0=c['b'];stride=c['M']
        ticks=[n0+stride*t for t in range(L)];labels=M.J.normalize(c,ticks)
        by={x:t for t,x in enumerate(labels)}
        for t,x in enumerate(labels):
            y=((x[0]+3)%c['atoms'][0]['L'],x[1])
            s=by[y]
            self.assertEqual((s-t)%(3*c['atoms'][1]['L']),0)

    def test_tomography_zero_mode_requires_total(self):
        y=[Q((i*i)%7,7) for i in range(9)]
        a=M.real_layers(y,3);b=M.real_layers([q+1 for q in y],3)
        self.assertNotEqual(a[0],b[0])
        self.assertEqual(a[1:],b[1:])

if __name__=='__main__':unittest.main()
