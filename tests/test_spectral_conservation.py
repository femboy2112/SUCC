import unittest
from fractions import Fraction as Q
from itertools import product
from observational_succ.spectral_conservation import *
from observational_succ.talisman_entanglement import silent_parameter


class SpectralConservation(unittest.TestCase):
    def test_pulse_and_blind_inverse(self):
        for x,i,extra,d in product(range(1,40,2),range(4),range(3),range(1,5)):
            if i==0 and extra:continue
            K=i+extra
            P=moment_pulse(x,i,K,d);R=decode_pulse(P["value"],d)
            self.assertEqual((R["clock"],R["K"]),(i,K))
            self.assertEqual(R["x"],x if d>1 else None)
            self.assertEqual(P["integer"],P["common"][1]**d-P["common"][0]**d)
        for value in (0,-1,Q(2,9),Q(5,9),Q(49,9),Q(19,81)):
            with self.assertRaises(ValueError):decode_pulse(value)
        # x=3 and x=5 share a first-moment clock, unlike degree two.
        self.assertEqual(moment_pulse(3,0,0,1)["value"],moment_pulse(5,0,0,1)["value"])
        self.assertNotEqual(moment_pulse(3,0,0)["value"],moment_pulse(5,0,0)["value"])

    def test_native_gamma_and_interval_stamps(self):
        for x in (1,3,27,703,10087,2**61+1):
            R=conservation_tape(x,16,(1,2,3,4))
            self.assertEqual(R["endpoint"]["terminal"],actual_word(x,16)[1])
            sq=[v for v in R["lanes"] if v["degree"]==2][0]
            self.assertEqual(R["excess_total"]+sum(t["vacuum_subtraction"] for t in R["rows"]),sq["prefix_sums"][-1])
            for d in (1,2,3,4):
                v=[p["value"] for r in R["rows"] for p in r["pulses"] if p["degree"]==d]
                for l,r in ((0,1),(2,7),(6,16)):
                    I=interval_stamp(v[l:r],d)
                    self.assertEqual(I["valuations"],(d*R["rows"][l]["K"],-d*r))
                with self.assertRaises(ValueError):interval_stamp(v[:1]+v[2:3],d)
        with self.assertRaises(ValueError):endpoint_square(3,Q(7,9))

    def test_odd_hurwitz_aperture_and_ternary_factor(self):
        for depth in range(1,9):
            M=2**depth
            self.assertEqual(len({potential(x)%M for x in range(1,2*M,2)}),M)
        for x,y in product(range(1,40,2),repeat=2):
            R=potential_shells(x,y,5)
            self.assertEqual(R["source_shells"],tuple(2*z for z in R["potential_shells"]))
            self.assertEqual(R["actual_merger"],x==y)
        self.assertEqual(potential_shells(7,13,5)["ternary"],(1,2,1))  # 7+13+1=21

    def test_lag_recharge_run_forecast(self):
        for x in range(3,160,2):
            a,y=actual_step(x)
            if x==y:continue
            F=run_forecast(a,valuation(x-y,2))
            w,_=actual_word(x,F["length"]+1)
            self.assertEqual(w[:F["length"]],(a,)*F["length"])
            self.assertNotEqual(w[-1],a)
            if F["next_exact"] is not None:self.assertEqual(w[-1],F["next_exact"])
            self.assertGreaterEqual(w[-1],F["next_min"])

    def test_vacuum_and_pulse_horizon(self):
        root=conservation_tape(1,12)
        self.assertEqual(root["excess_total"],0)
        self.assertTrue(all(r["pulses"][1]["value"]>0 for r in root["rows"]))
        R=conservation_tape(27,18)
        for p,q in product(R["rows"],repeat=2):
            a,b=p["pulses"][1],q["pulses"][1]
            Z=pulse_horizon(a["value"],b["value"],18)
            expect=19 if p==q else min(2*min(a["K"],b["K"])+1,19)
            self.assertEqual(Z["cut"],expect)

    def test_silent_run_and_relative_cold_heat(self):
        for r in (1,3,5,8):
            L=silent_parameter(r);x=2**(L+1)-1;N=L+2+r
            T=lag_one(x,N);w=T["letters"]
            self.assertEqual(w[:N],(1,)*L+(2,2)+(1,)*r)
            self.assertNotEqual(w[N],1)
            R=run_forecast(1,valuation(T["states"][L+2]-T["states"][L+3],2))
            self.assertEqual(R["length"],r)
            self.assertEqual(T["edges"][L+1][14],r)
            X=Q(2**sum(w[:N])*T["states"][N],3**N)
            rate=Q(2,3)**L;tail=Q(2,3)**r
            self.assertEqual(X-x,1+Q(14,9)*rate-Q(16,9)*rate*tail)
            self.assertLess(X/x,1+Q(4,x))
            self.assertLess((X/x)**2-1,Q(8,x)+Q(16,x*x))

    def test_rational_occupation_cap(self):
        for x in (3,5,27,703,10087,99991):
            w,y=actual_word(x,1)
            for n in (1,3,10,20):
                R=conservation_tape(x,n)
                G=occupation_cap(R)
                if 1 in R["native"]["states"][:-1]:
                    self.assertEqual(G["status"],"outside distinct nonroot domain")
                else:self.assertEqual(G["status"],"certified")
        self.assertEqual(occupation_cap(conservation_tape(1,2))["status"],"outside distinct nonroot domain")
