import unittest
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import random,sys

p=Path(__file__).resolve().parents[1]/"research/2026-12-27/principia_occupationis_singularis/occupation.py"
s=spec_from_file_location("occ_singular",p)
o=module_from_spec(s);sys.modules[s.name]=o;s.loader.exec_module(o)


def literal(h,n):
    x=h;g=F(1);rows=[];ends=[];blocks=[]
    for _ in range(n):
        ell=0
        while True:
            y=3*x+1;k=0
            while y%2==0:y//=2;k+=1
            rows.append((x,k,g));ell+=1
            g*=F(2**k,3);x=y
            if k>1:break
        ends.append(x);blocks.append((ell,k-1))
    return rows,ends,blocks,g


class OccupationTests(unittest.TestCase):
    def test_exact_reserve_measure_and_poles_against_literal(self):
        for h in range(1,700,2):
            if (h+1)%3==0:continue
            hist=o.DC.actual_history(h,9)
            rows,ends,blocks,g=literal(h,9)
            for b,c in ((1,0),(3,2),(7,4)):
                z=o.reserve_occupation(hist,b,c)
                weights=sum(w for x,k,w in rows)
                deep=[(x,w) for x,k,w in rows if (x+1)%2**b==0 and (x+1)%3**c==0]
                pole=[(k-1,w) for x,k,w in rows if k>1 and (3*x+1)%2**b==0]
                self.assertEqual(z["weight"],weights)
                self.assertEqual(z["deep_raw"],len(deep))
                self.assertEqual(z["deep_weight"],sum(w for _,w in deep))
                self.assertEqual(z["discharge_impulse_raw"],sum(r for r,w in pole))
                self.assertEqual(z["charge_impulse"],sum(r*w for r,w in pole)/weights)
                self.assertEqual(z["next_weight"],g)
                self.assertEqual(z["max_x"],max(x for x,k,w in rows))

    def test_mixed_radix_reserve_and_exact_gamma_numerator(self):
        for h in (1,3,7,27,45,16*3**7-3,4*(6*8**16-1)-1,2**100-1):
            if (h+1)%3==0:continue
            z=o.source_reserve(h,20,verify=h<10**6)
            self.assertLessEqual(z["funded"],z["initial_bits"])
            self.assertLessEqual(z["executed_funded"],z["initial_bits"]+z["L0"])
            self.assertEqual(z["executed_funded"]+z["executed_carry"],z["history"]["J"])
            for row in z["rows"]:
                if row["q_before"]==0:
                    self.assertEqual((row["q_after"],row["funded_a"],row["funded_r"]),(0,0,0))
                self.assertEqual(o.R.valuation(row["source_numerator"],2),row["V"])
            ref=literal(h,20)
            self.assertEqual(z["history"]["end"],ref[1][-1])
        z=o.source_reserve(27,8)
        self.assertGreater(z["executed_carry"],z["initial_bits"]+z["L0"])

    def test_zero_quotient_arbitrary_carry_recharge(self):
        for a in (2,3,4,5,7,10,12):
            z=o.zero_quotient_recharge(a)
            self.assertEqual(z["initial_q"],0)
            h=z["h"]
            self.assertGreater(z["next"],h)
            self.assertEqual(o.R.valuation(z["next"]+1,2),a)
            if a<=7:
                r=o.source_reserve(h,2)
                self.assertEqual(r["rows"][0]["funded_a"],0)
                self.assertEqual(r["rows"][1]["executed_carry"],a)
                states,_,_,_=literal(h,1)
                self.assertTrue(all(x>=h for x,k,w in states))

    def test_rc_exact_constants_and_decay(self):
        self.assertTrue(o.rc_constants())
        self.assertLessEqual(o.rc_carry_ceiling(2**400),o.rc_carry_ceiling(1))
        self.assertEqual(o.rc_carry_ceiling(2**400),2)
        for D in (2,3,6,2**8*3**6,2**100):
            self.assertGreater(o.deep_reciprocal_bound(D),0)
        self.assertLess(o.deep_reciprocal_bound(2**80),F(1,10**10))
        self.assertLess(o.discharge_reciprocal_bound(100),F(1,10**10))
        z=o.DC.actual_history(27,12)
        v=o.charge_bounds(z,50,20)
        self.assertLess(v["joint"],F(1,1000))
        self.assertLessEqual(v["joint"],v["joint_source_uniform"])

    def test_equal_time_separated_finite_calibration(self):
        # Initial points whose equal-time images at the chosen test horizon
        # are distinct. This checks the finite origin count, not infinite separation.
        N=12;X=2**N
        def step(x):return x//2 if x%2==0 else (3*x+1)//2
        images={}
        for x in range(1,X+1):
            y=x
            for _ in range(N):y=step(y)
            images.setdefault(y,x)
        xs=list(images.values())
        self.assertEqual(len(xs),len(set(images)))
        for D in (8,24,64):
            mass=sum((F(1,x) for x in xs if (x+1)%D==0),F(0))
            self.assertLessEqual(mass,o.deep_reciprocal_bound(D))
        # Root repetition has no uniform distinctness hypothesis; exact mass
        # nevertheless supported only at the root, not at -1.
        z=o.DC.actual_history(1,24);m=o.reserve_occupation(z,5,0)
        self.assertEqual(m["charge_mass"],0)

    def test_adaptive_gate_and_height_peak(self):
        for h in range(3,801,2):
            if (h+1)%3==0:continue
            hist=o.DC.actual_history(h,11)
            z=o.adaptive_gate(hist)
            xs,_,_,_=literal(h,11)
            self.assertEqual(z["peak"],max(x for x,k,w in xs))
            if z["adaptive_descent"]:
                self.assertLess(hist["end"],h)
        # Known long non-descent has no near-reference discharge hypothesis.
        h=4*(6*8**140-1)-1
        hist=o.DC.actual_history(h,140)
        z=o.adaptive_gate(hist)
        self.assertTrue(z["endpoint_non_descent"])
        self.assertFalse(z["precondition"])
        self.assertFalse(z["adaptive_descent"])
        passes=0
        for seed in (99001,99002,99003):
            h,_=o.DC.reference_lift(3,1,160,random.Random(seed))
            hist=o.DC.actual_history(h,160)
            z=o.adaptive_gate(hist)
            if z["adaptive_descent"]:
                passes+=1
                self.assertLess(hist["end"],h)
        self.assertGreater(passes,0)

    def test_flux_exact_real_carry_and_dual_tail(self):
        for h in (1,27,45,4*(6*8**24-1)-1):
            hist=o.DC.actual_history(h,24)
            z=o.flux(hist)
            self.assertEqual(z["beta_proxy"]-z["eta_proxy"],1-z["actual_rate"])
            self.assertEqual(z["growth_ratio"],F(3,2)**z["J"]*F(1,2**hist["R"])*z["carry"])
            for b in range(2,9):
                a=o.reserve_occupation(hist,b,0)
                bounded=sum(e["r"] for e in hist["rows"] if e["r"]<=b-2)
                self.assertEqual(a["discharge_mass"],F(hist["R"]-bounded,hist["J"]))

    def test_raw_and_charge_not_same_measure(self):
        # Large actual initial rail: chronological and Gamma charge positions differ.
        h=2**128-1;hist=o.DC.actual_history(h,1)
        z=o.reserve_occupation(hist,64,32)
        self.assertEqual(z["deep_raw"],33)
        self.assertNotEqual(z["raw_mass"],z["charge_mass"])
        self.assertLess(z["charge_mass"],F(1,1000))
        # This source changes with L, so is not an infinite orbit or raw exclusion.
        self.assertGreater(z["raw_mass"],F(1,4))


if __name__=="__main__":unittest.main()
