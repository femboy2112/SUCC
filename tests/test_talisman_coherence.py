from fractions import Fraction as F
from itertools import product
from random import Random
import unittest

from observational_succ.talisman_coherence import (
    Family, below, floor_sum, recognize, refine_recognition, split, affine_balance,
    native_families, native_predictions, exact_origin, cyclic_words, debruijn,
)
from observational_succ.talisman_tensor import Report, source_states
from observational_succ.talisman_overlap import Overlap, certified_bank
from observational_succ.talisman_history import history, seam_control
from observational_succ.talisman_memory import chronology_key, chronology_labels, completed_words
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_logarithm import log_ward, normalized_kernel


class CoherenceTests(unittest.TestCase):
    def test_euclidean_sum_signed(self):
        for n,m,a,b in product(range(6),range(1,7),range(-5,6),range(-5,6)):
            self.assertEqual(floor_sum(n,m,a,b),sum((a*i+b)//m for i in range(n)))
            for t in (0,m//2,m):
                self.assertEqual(below(n,m,a,b,t),sum((a*i+b)%m<t for i in range(n)))

    def test_recognition_independent_enumeration(self):
        rng=Random(901278)
        for _ in range(200):
            D=rng.randrange(1,70); d=rng.randrange(5); B=rng.randrange(2,18)
            f=Family(rng.randrange(-200,201),rng.randrange(1,45),rng.randrange(1,50))
            r=recognize(f,D,d,B)
            y=[(x*B**(d+1)//D)%B for x in range(f.first,f.last+1,f.step)]
            self.assertEqual(r.counts,tuple(y.count(i) for i in range(B)))
            self.assertEqual(r.recognized,y[0] if len(set(y))==1 else None)

    def test_absorption_and_invalidity(self):
        f=Family(-1023,1024,10**20)
        r=recognize(f,1024,0)
        self.assertEqual(r.recognized,0)
        # Infinite-looking winding family but exact observable on this chart.
        r2=refine_recognition(r,Report(-1023,f.last,1,2048))
        self.assertEqual(r2.recognized,0)
        self.assertEqual(r2.family.count,5*10**19)
        with self.assertRaises(ValueError):
            refine_recognition(r, Report(f.first,f.last,2,1024))
        # Same anchors, different query: no claim a change of context preserves digit.
        self.assertEqual(recognize(f,1024,2).recognized,4)
        # A true refinement can resolve ambiguous family.
        a=recognize(Family(0,1,256),256,0)
        self.assertIsNone(a.recognized)
        self.assertEqual(refine_recognition(a,Report(16,31,0,1)).recognized,1)

    def test_exact_lattice_balance_and_leftovers(self):
        rng=Random(414911)
        for _ in range(80):
            f=Family(rng.randrange(-100,101),rng.randrange(1,60),rng.randrange(1,500))
            b=affine_balance(f,rng.randrange(2,100),rng.randrange(4),rng.randrange(2,12))
            self.assertLessEqual(b.family_pressure,b.pressure_bound)
        b=affine_balance(Family(3,5,512),256,0)
        self.assertEqual((b.period,b.remainder,b.family_pressure),(256,0,0))
        # The same complete known rule with concentrated input is not balanced.
        c=affine_balance(Family(3,256,512),256,0)
        self.assertEqual(c.family_pressure,normalized_kernel()[0])
        self.assertEqual(c.period,1)

    def test_statistical_structural_residual_endpoints(self):
        W=(0,)*16; Y=tuple(range(16)); S=Y  # exact phase labels in this control
        a=split(W,Y,S)
        b=split(W,Y,W)
        c=split(W,W,W)
        self.assertEqual((a.statistical,a.structural,a.unresolved),(0,a.capacity,0))
        self.assertEqual((b.statistical,b.structural,b.unresolved),(0,0,b.capacity))
        self.assertEqual((c.statistical,c.structural,c.unresolved),(c.capacity,0,0))

    def test_partial_structure_and_carry(self):
        rng=Random(123459)
        for _ in range(25):
            W=tuple(rng.randrange(4) for i in range(32))
            S=tuple(rng.randrange(3) for i in W)
            Y=tuple(rng.randrange(8) for i in W)
            p=split(W,Y,S,8)
            self.assertEqual(p.statistical+p.structural+p.unresolved,p.capacity)
            finer=split(W,Y,tuple(zip(S,range(len(Y)))),8)
            self.assertEqual(finer.unresolved,0)
            self.assertGreaterEqual(finer.structural,p.structural)

    def test_periodic_normal_looking_control(self):
        for B,r in ((2,5),(3,3),(16,2)):
            seq=debruijn(B,r)
            words=cyclic_words(seq,r+2,B)
            self.assertEqual(len(set(x[:r] for x in words)),B**r)
            for j in (0,r-1,r,r+1):
                p=split((w[:j] for w in words),(w[j] for w in words),
                        range(len(words)),B)
                self.assertEqual(p.unresolved,0)
                self.assertEqual(p.statistical,0 if j<r else p.capacity)
                self.assertEqual(p.structural,p.capacity-p.statistical)

    def test_native_origin_and_structural_recognition(self):
        o=Overlap.replay(certified_bank(1024))
        z=exact_origin(o); actual=source_states(o)
        self.assertEqual(z,actual[0])
        rows,arrows=native_families(o,Family(z,o.Q,1))
        self.assertEqual(tuple(f.first for f in rows),actual)
        self.assertEqual(len(arrows),o.N-1)
        for a in arrows:
            self.assertEqual(a.after.first,16*a.before.first+sum(a.signed_scaled))
        d=2; hist=history(o,d)
        pred=native_predictions(o,rows,d)
        ports=chronology_key(o)
        S=tuple(chronology_labels(ports,n) for n in range(o.start,o.end+1))
        self.assertEqual(len(set(S)),o.N)
        for j in range(d):
            W=hist.words[j]; E=tuple(b-16*a for a,b in zip(W,hist.words[j+1]))
            self.assertEqual(tuple(r[0][j].recognized for r in pred),E)
            p=split(W,E,S)
            self.assertEqual(p.unresolved,0)
            self.assertEqual(p.statistical,log_ward(hist,j).pressure)

    def test_same_forces_wrong_origin(self):
        o=Overlap.replay(certified_bank(1024)); d=2
        z=exact_origin(o)
        lock=literal_force_lock(o,16**d,128)
        seam,_=seam_control(o)
        for vals in (lock.scaled,seam):
            self.assertNotEqual(vals[0],z)
            rows,_=native_families(o,Family(vals[0],o.Q,1))
            self.assertEqual(tuple(f.first for f in rows),vals)
            self.assertTrue(all(r[0][0].recognized is not None for r in native_predictions(o,rows,d)))
            e,imp,trace=origin_ledger(o,vals)
            self.assertNotEqual(imp[0],0)
            self.assertFalse(any(imp[1:]))
        # Correct raw model is not a claim the completion threshold vanished.
        done=completed_words(o,d)
        self.assertEqual(len(done.carry),o.N)


if __name__=="__main__":
    unittest.main()
