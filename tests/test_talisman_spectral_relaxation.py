import unittest
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_spectral_relaxation import *

class Relaxation(unittest.TestCase):
    def test_vacuum_run_and_centered_carry(self):
        for x in range(1,4096,2):
            V=vacuum_run(x);R=centered_edge(x)
            if x==1:self.assertTrue(V["steady"]);continue
            y=x
            for _ in range(V["run"]):
                a,y=odd_arrow(y);self.assertEqual(a,2)
            self.assertEqual(y,V["exit"])
            self.assertEqual(odd_arrow(y),(V["exit_letter"],V["after_exit"]))
            self.assertNotEqual(V["exit_letter"],2)
            if R["status"]=="live":
                self.assertGreaterEqual(R["recharge"],0)
                self.assertEqual(R["recharge"]==0,R["letter"]==2)
        for b,u in product(range(1,20),(1,3,5,11)):
            V=vacuum_run(1+2**b*u)
            self.assertEqual(V["run"],(b-1)//2)
        for n in (1,16,64):vacuum_reference(n)

    def test_actual_recurrence_recharge_and_spectral_power(self):
        for x,n in product((1,3,5,7,27,703,10087,6171,12345),(4,12,24)):
            T=native_relaxation(x,n);e=T["e"];f=T["f"];delta=T["delta"];g=T["g"]
            self.assertEqual(T["centered_recharge"],T["pp_recharge"]+T["skew"])
            for i,z in enumerate(f):
                self.assertEqual(e[i+1],Q*e[i]+z)
                if e[i]>0:self.assertGreaterEqual(abs(delta[i]),F(e[i],4))
            self.assertEqual(T["state_energy"]["signed_sum"],F(sum(e[:-1]),4)+e[-1]-e[0])
            for v,w in ((e,f),(delta,g)):
                P=spectral_power(v,w);self.assertEqual(P["min_gain"],F(16,49))
                self.assertEqual(P["max_gain"],16)
            live=[r for r in T["centered"] if r["status"]=="live"]
            if live:self.assertGreaterEqual(T["centered_recharge"],len(live)+1-live[0]["before_depth"][0])
            valuation_bound(T)
        with self.assertRaises(ValueError):defect_energy((2,4),(0,))
        # Actual signed excitation can be positive, zero, negative.
        self.assertEqual(centered_edge(3)["vacuum_drive"],F(5,2))
        self.assertEqual(centered_edge(9)["vacuum_drive"],0)
        self.assertLess(centered_edge(5)["vacuum_drive"],0)

    def test_lag_spectral_identity_and_native_rz(self):
        for x,n in product((1,3,27,703,6171,10087),(6,12)):
            T=native_relaxation(x,n)
            for s in (0,1,2):lag_relaxation(T["e"],T["f"],s)
            for d,c in ((1,1),(3,2),(4,3)):
                R=vacuum_rz(T["e"],T["f"],d,c)
                self.assertEqual(len(R["pairs"]),n*(n-1))
                self.assertEqual(time_dirichlet(R["motion"]),R["motion"]["signed_current"])
                self.assertEqual(time_dirichlet(R["motion"],remaining=True),R["motion"]["remaining_current"])
        # Zero pair current need not be exact vacuum.
        for n,d,c in product((2,5,10),(1,4),(1,3)):
            T=silent_alias(n,d,c)
            self.assertGreater(T["terminal"],1)
            self.assertEqual(T["rz"]["motion"]["mergers"]+T["rz"]["motion"]["splits"],0)
            self.assertEqual(T["history"]["centered_recharge"],0)

    def test_certified_basin_and_hitting(self):
        B=certify_basin(4095,256);self.assertTrue(B["certified"])
        self.assertEqual(len(B["rows"]),2048)
        for x in (1,3,27,703,10087,6171,12345):
            T=native_relaxation(x,64);H=hitting_certificate(T["e"],T["f"],B)
            self.assertEqual(H["certificate"],sum(T["e"][:-1])<4096*64)
        self.assertEqual(survivor_floors(4095)["transverse_energy"],65536)
        self.assertFalse(certify_basin(15,0)["certified"])
        M=dict(B);M["rows"]=B["rows"][:-1]
        with self.assertRaises(ValueError):hitting_certificate((0,0),(0,),M)
        with self.assertRaises(ValueError):hitting_certificate((2,0),(F(-3,2),),B)
if __name__=="__main__":unittest.main()
