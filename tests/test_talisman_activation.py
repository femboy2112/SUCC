from fractions import Fraction as F
import unittest

from observational_succ.talisman_activation import (
    alias_safe_age,power_age,delta_bracket,gap,finite_pressure,corridor,corridor_distance,
    corridor_bound,tail_intervals,energy_intervals,quantized_intervals,mode_bounds,
    spectral_overlap,native_birth,native_birth_bank,
)
from observational_succ.talisman_realization import newton_tail,completion_seam_control,realize
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_memory import completed_words


class ActivationTests(unittest.TestCase):
    def test_exact_monotone_gaps(self):
        for n in (1,17,101,1027):
            a=delta_bracket(n,4);b=delta_bracket(n+1,4)
            self.assertTrue(0<b[0]<=b[1]<a[0]<=a[1])
            self.assertGreaterEqual(a[0],a[-1])

    def test_safe_radix_age(self):
        for B,K in ((4,3),(47,4),(1027,8),(100003,64)):
            t=alias_safe_age(B,K)
            self.assertTrue(K*16**t<=16*B**3<K*16**(t+1))
            self.assertTrue(K*gap(B,B,t).high<=F(1,2))
            self.assertTrue(F(B,K)<F(16**t,B*B)<=F(16*B,K))
            a=power_age(B)
            self.assertTrue(16**(10*a)<=B**21<16**(10*(a+1)))

    def test_finite_pressure_near_lock_and_unsafe(self):
        p=finite_pressure(257,257,0,4)
        self.assertGreater(p[1],F(399,100));self.assertEqual(p[2],4)
        one=finite_pressure(257,1,4,4)
        self.assertEqual((one[1],one[2]),(4,4))
        p=finite_pressure(257,257,alias_safe_age(257,4),4)
        self.assertTrue(all(r[2] for r in p[3]))
        self.assertLess(p[2],4)  # coarse exact bound, not a fitted finite amplitude
        unsafe=finite_pressure(5,5,10,4)
        self.assertFalse(any(r[2] for r in unsafe[3]))
        with self.assertRaises(ValueError):corridor(unsafe[0],1,2)

    def test_circular_corridor_and_count(self):
        self.assertEqual(corridor_distance(19,F(1),F(4),20),2)
        self.assertEqual(corridor_distance(3,F(1),F(4),20),0)
        g=gap(127,127,alias_safe_age(127,3))
        rows,C,L=corridor_bound(g,3,7)
        self.assertTrue(all(len(r.indices)<=r.count_bound for r in rows))
        self.assertEqual(C,sum(r.count_bound for r in rows))
        self.assertEqual(L,sum(r.leakage_bound for r in rows))

    def test_certified_interval_phase_calibration(self):
        rel=tuple((F(i,4),F(i,4)) for i in range(4))
        lo,hi,_=energy_intervals(rel,4,1024)
        self.assertTrue(lo<=1<=hi)
        rel=((-F(1,10000),F(1,10000)),)*5
        lo,hi,_=energy_intervals(rel,3,1024)
        self.assertTrue(lo<=3<=hi and lo>F(29,10))
        q=quantized_intervals(tuple((F(i,5),F(i,5)) for i in range(5)))
        _,r=mode_bounds(q,1,tuple(range(5)),1024)
        self.assertTrue(r[1][-2]>F(98,100))
        self.assertTrue(sum(x[-2] for x in r)<=1<=sum(x[-1] for x in r))

    def test_birth_energy_analytic_interval(self):
        B=157;K=3;t=alias_safe_age(B,K)
        rel,_=tail_intervals(B,B,t)
        g,low,high,_=finite_pressure(B,B,t,K)
        elo,ehi,_=energy_intervals(rel,K)
        self.assertLessEqual(max(low,elo),min(high,ehi))
        # Check all non-resonant modes with direct rational bounds.
        q=quantized_intervals(rel);R=7;C=corridor(g,2,R)
        inds=tuple(i for i in range(B) if i not in C.indices)
        eps,rows=mode_bounds(q,2,inds,direction=1)
        self.assertLessEqual(sum(r[-2] for r in rows),C.leakage_bound)
        for r in rows:
            d=corridor_distance(r[0],C.low,C.high,B)
            self.assertLessEqual(r[-2],min(F(1),1/d**2))

    def test_literal_birth_cocycle_and_mutation(self):
        o=Overlap.replay(certified_bank(1024));a=source_states(o);n=o.start+1
        A=native_birth(o,n,4,a)
        L=native_birth(o,n,2,a);R=native_birth(o,n+2,2,a)
        self.assertEqual(A.local_bridge,16**2*L.local_bridge+R.local_bridge)
        self.assertEqual(A.raw_end,R.raw_end)
        self.assertEqual(A.scaled_end,(A.winding*o.L+A.complement)*o.Q+A.primary_residue)
        self.assertEqual(len(A.paid_taps),4)
        bad=list(a);bad[n-o.start+1]+=o.Q
        with self.assertRaises(ValueError):native_birth(o,n,4,bad)

    def test_native_origin_controls_and_completed_carry(self):
        o=Overlap.replay(certified_bank(1024));B=o.start;N=B;K=3;t=alias_safe_age(B,K)
        a=source_states(o);lock=literal_force_lock(o,16,N-1+t).scaled
        seam,_=seam_control(o);cs=completion_seam_control(o,2)
        base=native_birth_bank(o,B,N,t,K,a,grid=1024)
        bad=native_birth_bank(o,B,N,t,K,lock,grid=1024)
        self.assertEqual(base["relative_energy"],bad["relative_energy"])
        self.assertEqual(base["dual_average_bound"],bad["dual_average_bound"])
        self.assertTrue(bad["actual_energy"][0]>F(29,10))
        self.assertTrue(base["actual_energy"][1]<F(1,2))
        for tape in (a,lock,seam,cs):
            x=native_birth(o,B,t,tape)
            mt=completed_words(o,2,scaled=tape);rc=realize(o,2,scaled=tape)
            self.assertEqual(mt.integer,rc.completed.integer)
            n=B+t;M=256
            self.assertEqual((mt.completed[n-o.start]-int(M*x.completed[0]//1))%M,0)
            if tape==cs:self.assertEqual(rc.completed.carry[0],1)

    def test_focus_requires_origin_not_just_birth(self):
        B=127;K=3;t=alias_safe_age(B,K);g=gap(B,B,t)
        rel,_=tail_intervals(B,B,t)
        mid=tuple((a+b)/2 for a,b in rel)
        origin=tuple(-v for v in mid)
        full=tuple((a+w,b+w) for (a,b),w in zip(rel,origin))
        lo,hi,_=energy_intervals(full,K)
        self.assertTrue(lo>F(29,10))
        focus,marks=spectral_overlap(g,K,12,rel,origin)
        self.assertTrue(focus>=lo)
        self.assertTrue(all(r[7]>F(4,5) for r in marks))


if __name__=="__main__":unittest.main()
