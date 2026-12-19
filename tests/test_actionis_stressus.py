"""Focused stdlib regression tests of the AS identities and negative controls."""
import importlib.util
import unittest
from pathlib import Path
from fractions import Fraction as F

P=Path(__file__).resolve().parents[1]/'research/2026-12-17/principia_actionis_stressus/certificate.py'
spec=importlib.util.spec_from_file_location('as_cert',P)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

class HistoricalAction(unittest.TestCase):
    def test_endpoint_sewing_pythagoras(self):
        e={3:F(1,15),5:F(-1,9),7:F(2,39),9:F(3,51)}; d=m.trajectory(12,e)
        self.assertGreater(m.sewn(e,d,0,6,12),0)
        self.assertGreaterEqual(m.sewn(e,d,2,10,12),0)
    def test_real_optimal_path_exact(self):
        a,k,c=1,4,9; D=F(7,9); G=m.gram(a,c)
        e={t:D/G*F(m.b**(c-t),m.g(t)**2) for t in range(a+1,c+1)}
        d=m.trajectory(c,e)
        self.assertEqual(m.sewn(e,d,a,k,c),0)
        self.assertEqual(m.action(e,a,c),D*D/G)
    def test_winding_is_not_optional(self):
        e={4:F(1,7)}; d=m.trajectory(8,e)
        self.assertEqual(m.action(e,4,8),0)
        self.assertNotEqual(m.centered(d[5])-16*m.centered(d[4]),0)
        for n in range(4,8): self.assertEqual(d[n],d[8]/16**(8-n))
    def test_endpoint_conditioned_kernel(self):
        N=8; a=1; G=m.gram(a,N)
        # Independent explicit projection on a signed tangent probe.
        ns=list(range(a,N)); ts=list(range(a+1,N+1)); q=[F((-1)**n,n+1) for n in ns]
        L=[[F(1,16**(t-n)*m.g(t)) if t>n else F(0) for t in ts] for n in ns]
        u=[F(16**(N-t),m.g(t)) for t in ts]
        z=[sum(qi*L[i][j] for i,qi in enumerate(q)) for j in range(len(ts))]
        dot=sum(ui*zi for ui,zi in zip(u,z)); projected=[zi-dot/G*ui for ui,zi in zip(u,z)]
        self.assertEqual(m.sqsum(projected),m.sqsum(z)-dot**2/G)
        self.assertLessEqual(m.sqsum(projected),m.sqsum(z))
        self.assertEqual(m.sqsum(z),sum(q[i]*q[j]*m.K(N,n,k) for i,n in enumerate(ns) for j,k in enumerate(ns)))
    def test_contact_and_reverse_seam(self):
        w=[F(0),F(0),F(1,5),F(9,10)]; f=[F(2,5),F(-2,5),F(1,4),F(-1,3)]
        self.assertGreater(m.work(w,f,4)[2],0)
        x=[m.phase(a+d) for a,d in zip(w,f)]
        self.assertGreaterEqual(m.work(x,[-d for d in f],4)[2],0)
    def test_mixed_and_literal_word_holdouts(self):
        B=23;e={t:F(-1 if t%2 else 2,m.g(t)) for t in range(B,2*B+1)}
        self.assertTrue(m.shell(B,e)['compensated_stress_bound'])
        self.assertTrue(m.literal_word(29)['literal_word_recovered'])
    def test_zero_shell_action_biased_hostile(self):
        _,receipt=m.lock_stage(103,6,{})
        self.assertEqual(receipt['shell_local_action'],0)
        self.assertGreater(receipt['harmonic_lower_bound_display'],0)
    def test_integer_lift_cost_and_full_bank(self):
        x=m.coset_action(11,(7,11,13))
        self.assertEqual(x['endpoint_cosets'],1001)
        self.assertEqual(x['mean_action'],'252')

    def test_fixed_endpoint_loop(self):
        e={5:F(1,3),6:F(-16,3)};d=m.trajectory(10,e)
        self.assertEqual(d[-1],0)
        self.assertGreater(m.action(e,4,10),0)
        for n in range(4,10): self.assertEqual(d[n],m.backward(10,n,e))

if __name__=='__main__': unittest.main()
