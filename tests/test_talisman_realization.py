from fractions import Fraction as F
from random import Random
import unittest

from observational_succ.talisman_realization import (
    LANES,lanes,partial_functional,beta_unit,newton_moment,newton_tail,mixed_tail,
    gamma_tail_sew,phase_pair_budget,spectral_budget,forcing_gram,recover_lanes,
    determinant,realize,rational_control,seam_continuations,completion_seam_control,
)
from observational_succ.duck_bbp import forcing,lifted_orbit,tail_interval,pi_interval
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_factorization import child_lag


class RealizationTests(unittest.TestCase):
    def test_native_functional_and_gamma_index(self):
        for N in (0,1,2,7,21):
            S,rows=partial_functional(N)
            self.assertEqual(S,pi_interval(N)[0])
            if N:self.assertEqual(16**(N-1)*S,lifted_orbit(N))
            self.assertEqual(len(rows),N)
        self.assertEqual(lanes(0),(F(4),F(-1,2),F(-1,5),F(-1,6)))

    def test_newton_signed_moments_and_nested_tail(self):
        for n in (0,1,7,29,101,1001):
            last=None
            for k in range(6):
                t=newton_tail(n,k);m=newton_moment(n,k)
                self.assertEqual(t.high-t.low,m.total/15**(k+1))
                old=tail_interval(n,k)
                self.assertLessEqual(max(t.low,old[0]),min(t.high,old[1]))
                if last:self.assertTrue(last.low<=t.low<=t.high<=last.high)
                last=t
            if n>=101:self.assertLess(newton_tail(n,2).high-newton_tail(n,2).low,
                                      tail_interval(n,2)[1]-tail_interval(n,2)[0])

    def test_mixed_tail_positive_and_paid_phase(self):
        for n in (1,23,194):
            for hs in ((),(1,),(3,8),(1,5,13)):
                lo,hi,lower,upper,rows=mixed_tail(n,hs,3)
                self.assertTrue(0<lower<=lo<=hi<=upper)
                self.assertEqual(len(rows),2**len(hs))
            for h in (1,5,30):
                lo,hi,_,upper,_=mixed_tail(n,(h,),3)
                b,u=phase_pair_budget(n,h,7)
                self.assertEqual(u,upper)
                self.assertLessEqual(b,2)
        self.assertEqual(spectral_budget(50,0),0)

    def test_gamma_tail_cut_sew(self):
        for n,h,k in ((0,1,2),(12,5,3),(99,13,5)):
            a,b,x,sewn,intersection=gamma_tail_sew(n,h,k)
            self.assertEqual(len(x),h)
            self.assertEqual(sewn[1]-sewn[0],(b.high-b.low)/16**h)
            self.assertLessEqual(intersection[0],intersection[1])

    def test_hankel_infinite_rank_controls(self):
        for n in (0,5,100):
            H,D=forcing_gram(n,7)
            self.assertTrue(all(x>0 for x in D))
            # Strongly different rational functional also has positive Gram.
            control=tuple(tuple(rational_control(n+i+j)[0] for j in range(6)) for i in range(6))
            self.assertGreater(determinant(control),0)

    def test_four_rail_identifiability(self):
        clocks=(0,3,13,58)
        base=tuple(sum(lanes(n)) for n in clocks)
        c,mat,det=recover_lanes(clocks,base)
        self.assertEqual(c,tuple(F(w) for a,w in LANES))
        altered=(base[0]+F(1,13),)+base[1:]
        mutated,_,_=recover_lanes(clocks,altered)
        self.assertNotEqual(c,mutated)
        with self.assertRaises(ValueError):recover_lanes((1,1,2,3),base)

    def test_rational_functional_control(self):
        U=F(0)
        for n in range(12):
            r,t=rational_control(n)
            # n=0 gives complete source 1/32; original series =1/2.
            self.assertEqual(U+t,F(16**n,32))
            U=16*U+r

    def test_positive_completion_seam(self):
        o=Overlap.replay(certified_bank(1024));d=2
        tape=completion_seam_control(o,d)
        a,b,rows=seam_continuations(o,d,2,scaled=tape)
        self.assertEqual(a.completed.carry[0],1)
        self.assertEqual((a.completed.raw[0],a.completed.completed[0]),(255,0))
        self.assertTrue(rows[0][3]);self.assertEqual(rows[0][4],0)
        self.assertTrue(a.origin[1][0]);self.assertFalse(any(a.origin[1][1:]))
        self.assertEqual(a.completed.integer,completed_words(o,d,scaled=tape).integer)

    def test_positive_endpoint_refinement(self):
        o=Overlap.replay(certified_bank(1024));d=2
        end=o.end+d;h=end-o.start
        U=F(o.scaled[o.end],o.D)
        for n in range(o.end+1,end+1):U=16*U+forcing(n)
        t=newton_tail(end,1);target=U.__floor__()+1
        shift=F((o.L*(target-t.low/2-U)/16**h).__floor__(),o.L)
        changed=U+16**h*shift
        self.assertTrue(0<target-changed<t.low)
        tape=tuple(o.scaled[n]+int(o.D*shift)*16**(n-o.start)
                   for n in range(o.start,o.end+1))
        with self.assertRaises(ArithmeticError):realize(o,d,scaled=tape,max_order=0)
        R=realize(o,d,scaled=tape)
        self.assertGreater(R.completed.tail_depth,0)
        self.assertEqual(R.completed.integer,target)
        self.assertEqual(R.completed.integer,completed_words(o,d,scaled=tape).integer)

    def test_native_independent_completion(self):
        o=Overlap.replay(certified_bank(1024));d=2
        actual=source_states(o);lock=literal_force_lock(o,256,128);seam,_=seam_control(o)
        for vals in (actual,lock.scaled,seam):
            r=realize(o,d,scaled=vals);mt=completed_words(o,d,scaled=vals)
            self.assertEqual((r.completed.integer,r.completed.completed,r.completed.raw,r.completed.carry),
                             (mt.integer,mt.completed,mt.raw,mt.carry))
            self.assertEqual(bool(r.origin[1][0]),vals!=actual)
            self.assertFalse(any(r.origin[1][1:]))
            w=r.completed.completed
            W=tuple(x//16 for x in w);Y=tuple(x%16 for x in w)
            a=child_lag(W,Y)
            self.assertEqual(a.diagonal+sum(a.signed),r.completed_growth[1].mass_excess)
        mutated=list(actual);mutated[1]+=o.D
        with self.assertRaises(ValueError):realize(o,d,scaled=mutated)


if __name__=="__main__":unittest.main()
