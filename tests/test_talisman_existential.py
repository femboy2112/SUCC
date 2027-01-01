from fractions import Fraction as F
from itertools import product
from collections import Counter
from types import SimpleNamespace
import unittest

from observational_succ.talisman_overlap import Overlap, certified_bank
from observational_succ.talisman_history import history, seam_control, atom, refine
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import (
    fold, convolution, zero_current, difference, bernoulli, green_pair,
    current_energy, capacity, dipole, conditional_pressure, level_ward,
    transported_pressure, arrow, origin_ledger,
)


class ExistentialPressureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o=Overlap.replay(certified_bank(1472))

    def test_neutral_current_with_ordered_collision(self):
        A=((1,4),(4,-2),(5,-1),(6,-1))
        self.assertEqual(convolution(A,((0,1),))[0],fold(A))
        folded,journal=convolution(A,A)
        self.assertEqual(len(journal),16)
        self.assertEqual(dict(folded)[10],5)
        self.assertEqual(sum(a+b==10 for a,b,c,d in journal),3)
        self.assertEqual(sum(w for x,w in zero_current(A)),0)
        self.assertTrue(zero_current(A))
        for p,q in product(range(-8,9),repeat=2):
            self.assertEqual(not zero_current(difference(((p,1),),((q,1),))),p==q)
        self.assertFalse(zero_current(()))

    def test_green_current_against_dense_bernoulli(self):
        for m in (2,3,4,5,7,16):
            for a,b in product(range(m),repeat=2):
                s=tuple(F(int(j==a)-int(j==b)) for j in range(m))
                d=F(a-b,m)%1
                self.assertEqual(current_energy(s),2*d*(1-d))
                self.assertEqual(current_energy(s),green_pair(s,s))
            s=tuple(F(int(j==0))-F(1,m) for j in range(m))
            self.assertEqual(current_energy(s),capacity(m))
        for h in product(range(3),repeat=4):
            if not sum(h):
                continue
            s=tuple(F(x,sum(h))-F(1,4) for x in h)
            self.assertEqual(current_energy(s),green_pair(s,s))
        with self.assertRaises(ValueError):
            current_energy((1,1))

    def test_conditioning_not_marginals(self):
        y=tuple(range(16))*3
        self.assertEqual(conditional_pressure((0,)*48,y),0)
        self.assertEqual(conditional_pressure(y,y),capacity())
        # Same pooled uniform source, all conditional outputs deterministic.
        bits=(0,)*8+(1,)*8
        half=conditional_pressure(bits,tuple(range(16)))
        self.assertGreater(half,0)
        self.assertLess(half,capacity())

    def test_positive_conditional_primary_variance(self):
        # Real exact mixed-radix rows, not a claimed BBP overlap.
        rows=tuple(atom(13*17+b,19,17) for b in (0,16))
        child=tuple(refine(a,19,17) for a in rows)
        H=SimpleNamespace(words=((0,0),tuple(r.digit for r in child)),
            readouts=(tuple(r.readout for r in child),),
            seams=(tuple(r.seam for r in child),),
            complements=(tuple(r.complement for r in rows),),
            primary=(tuple(r.primary for r in rows),))
        r=level_ward(H,0)
        self.assertEqual(H.seams,((0,1),))
        self.assertEqual(r.primary,dipole()/4)
        self.assertEqual(r.readout_pressure-r.pressure,r.primary)

    def test_actual_and_lock_and_transport(self):
        o=self.o;actual=source_states(o)
        lock=literal_force_lock(o,16**2,1472//8)
        for tape in (actual,lock.scaled):
            H=history(o,2,scaled=tape)
            V=tuple(o.ports[0].label(n) for n in range(o.start,o.end+1))
            rows=tuple(level_ward(H,j,V) for j in range(2))
            self.assertLessEqual(sum(r.primary for r in rows),
                                 dipole()*F(len(H.contact_starts),o.N))
            self.assertLessEqual(sum(abs(r.pressure-r.readout_pressure) for r in rows),
                                 F(len(H.contact_starts),8*o.N))
            for j,r in enumerate(rows):
                self.assertEqual(r.pressure+r.accessible+r.complementary+r.primary,capacity())
                T=transported_pressure(o,H,j,scaled=tape)
                self.assertEqual(T.paid+T.boundary,o.N)
                eps=F(j,o.N)
                self.assertEqual(r.pressure,(1-eps)*T.pressure+eps*T.boundary_pressure-T.boundary_release)
            for h in (1,2,5):
                for sub in ((),None,(o.ports[0].p,)):
                    z=arrow(o,o.start,o.start+h,scaled=tape,subset=sub)
                    self.assertFalse(z.raw_current)
                    self.assertEqual(z.end,z.predicted)
                    self.assertEqual(tuple(k for x,k,c,d in z.translation_tape),z.signed_lanes)
        _,a,n=origin_ledger(o,lock.scaled)
        self.assertNotEqual(a[0],0)
        self.assertEqual(set(a[1:]),{0})
        self.assertEqual(len(set(n)),1)

    def test_positive_seam_and_adversarial_mutations(self):
        o=self.o;seam,n=seam_control(o);H=history(o,2,scaled=seam)
        self.assertIn(n,H.seam_starts)
        for j in range(2):
            level_ward(H,j)
        base=source_states(o)
        for change in (o.Q,o.D):
            bad=list(base);bad[1]+=change
            z=arrow(o,o.start,o.start+1,scaled=bad)
            self.assertEqual(z.residual,F(change,o.D))
            self.assertTrue(z.raw_current)
            self.assertEqual(arrow(o,o.start+1,o.start+2,scaled=bad).residual,-16*z.residual)
            if change==o.D:
                self.assertEqual(z.end%1,z.predicted%1)
            Hbad=history(o,2,scaled=bad)
            with self.assertRaises(ValueError): transported_pressure(o,Hbad,1,scaled=bad)
        bad=list(base);bad[1]+=1
        with self.assertRaises(ValueError): arrow(o,o.start,o.start+1,scaled=bad)


if __name__=="__main__": unittest.main()
