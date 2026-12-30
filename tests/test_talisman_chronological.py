import unittest
from fractions import Fraction as F
from math import lcm
from observational_succ.talisman_chronological import *
from observational_succ.talisman_overlap import certified_bank, Overlap

class ChronologicalTests(unittest.TestCase):
    def test_origin_full_carry_and_dual_failure(self):
        a=Origin(2,15,F(7,15))
        b=a.advance(3,45);c=b.advance(5,315)
        self.assertEqual(c,a.advance(5,315))
        self.assertEqual(a.raw_origin,c.raw_origin)
        self.assertEqual(a.odd_origin,c.odd_origin)
        self.assertEqual(a.defect(c),0)
        winding=Origin(5,315,c.offset+1)
        self.assertEqual(c.odd_origin,winding.odd_origin)
        self.assertNotEqual(c.raw_origin,winding.raw_origin)
        self.assertEqual(a.defect(winding),1)
        # Matching dual residues is not forward origin agreement.
        a,b=Origin(2,3,F(1,3)),Origin(3,15,F(1,15))
        self.assertEqual(a.numerator%3,b.numerator%3)
        self.assertNotEqual(a.odd_origin,b.odd_origin)
        with self.assertRaises(ValueError):Origin(1,3,F(1,5))
        with self.assertRaises(ValueError):a.advance(1,15)

    def test_projection_all_labels(self):
        for D,C in ((1,15),(3,15),(5,45),(9,315),(15,315),(15,75)):
            for E in (e for e in range(1,D+1) if D%e==0):
                for R in (e for e in range(1,C+1) if C%e==0):
                    masks=[projection_square(D,C,E,R,m,3) for m in range(C)]
                    self.assertEqual(all(a==b for a,b,_ in masks),R==coherent_cut(D,C,E))
                    # Independent subgroup image and character-triviality check.
                    for m,(a,b,lab) in enumerate(masks):
                        self.assertEqual(a, all(m*x%C==0 for x in range(0,C,R)))
                        self.assertEqual(b, all(lab*x%D==0 for x in range(0,D,E)))

    def test_crops_and_mutations(self):
        for a in range(1,65):
            for b in range(a+1,80):
                rows=crop_atlas(a,b)
                pts=[i for r in rows for i in range(r[3],r[4])]
                self.assertEqual(pts,list(range(a,b)))
                self.assertLessEqual(sum(not r[5] for r in rows),2)
                K=min(r[-1] for r in rows)
                ub=crop_bound(a,b,K,{r[0]:F(1) for r in rows})
                self.assertEqual(ub["error"],F(K*sum(r[4]-r[3] for r in ub["edges"]),b-a))
        with self.assertRaises(ValueError):crop_bound(1,2,3,{0:1})

    def test_global_crop_energy_exact(self):
        # Hostile deterministic signs, full cells and fragments across epochs.
        for seq in ([1]*128, [(-1)**i for i in range(128)],
                    [1 if i%11<7 else -1 for i in range(128)]):
            es={}
            for m in range(7):
                B,L,_=epoch(m)
                es[m]=sum((F(sum(seq[i:i+L]),L)**2*F(L,B)
                           for i in range(B,2*B,L)),F(0))
            for a in range(1,64,3):
                for b in range(a+1,128,7):
                    v=F(sum(seq[a:b]),b-a)**2
                    self.assertLessEqual(v,crop_bound(a,b,1,es)["upper"])

    def test_variance_exact(self):
        for a in range(1,6):
            for b in range(1,6):
                M=merge_variance_coeff(a,b);n=a+b
                for v in (list(range(n)),[(-1)**j for j in range(n)],[1]*n):
                    x=sum(F(v[i]*v[j])*M[i][j] for i in range(n) for j in range(n))
                    y=F(a*b,n*n)*(F(sum(v[:a]),a)-F(sum(v[a:]),b))**2
                    self.assertEqual(x,y)
                    self.assertGreaterEqual(x,0)
        # Child/parent difference on opposite signs in length two gives 1;
        # its off-diagonal shell coefficient is negative.
        self.assertEqual(merge_variance_coeff(1,1)[0][1],F(-1,4))

    def test_lock_cap(self):
        self.assertEqual(lock_run_cap((F(1,512),F(1,512))),2)
        self.assertEqual(lock_run_cap((F(-1,512),F(-1,512))),2)
        self.assertEqual(lock_run_cap((F(1,2),F(1,2))),0)
        self.assertIsNone(lock_run_cap((F(-1,512),F(1,512))))
        self.assertEqual(fixed_grid_cap((F(1,512),F(1,512)),3),2)
        self.assertIsNone(fixed_grid_cap((F(1,3),F(1,3)),3))
        with self.assertRaises(ValueError):lock_run_cap((0,0),F(1,17))

    def test_native_small_epoch_and_coherent_carry(self):
        T=conductor_tower(32)
        from dataclasses import replace
        self.assertTrue(verify_tower(T))
        for r in (replace(T[3],force=T[3].force+1),
                  replace(T[3],scaled=T[3].scaled+T[3].D),
                  replace(T[3],taps=T[3].taps[::-1])):
            with self.assertRaises(ValueError):verify_tower(T[:3]+(r,)+T[4:])
        report=atlas_energy(T,4,grid=256)
        self.assertEqual(report["origin"].raw_origin,0)
        self.assertEqual(len(report["intervals"]),16)
        self.assertEqual(sum(len(x[3]) for x in report["signed"]["lags"]),
                         report["K"]*16*(report["L"]-1)//2)
        for i,iv in enumerate(report["intervals"]):
            t=T[16+i];lo,hi=tail_interval(t.n,8);u=F(t.scaled,t.D)
            self.assertLessEqual(max(iv[0],u+lo),min(iv[1],u+hi))
