"""Exact controls for the native signed-winding classification."""
import importlib.util
from fractions import Fraction as F
from pathlib import Path
from random import Random
import unittest

PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_cancellationis_volventis/probe.py"
SPEC=importlib.util.spec_from_file_location("wind_probe",PATH)
P=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(P)


class WindingRigidity(unittest.TestCase):
    def test_native_word_carry_and_collision_holdout(self):
        for k,B,L in ((4,80,1),(5,100,2),(2,177,3)):
            r=P.window(k,B,24,L)
            self.assertLessEqual(r["ordinary_collisions"],2*r["winding_collisions"])
            self.assertLessEqual(r["winding_collisions"],2*r["ordinary_collisions"])
            self.assertLessEqual(r["winding_collisions"],r["near_collisions"])
            self.assertLessEqual(r["near_collisions"],r["reverse_factor"]*r["winding_collisions"])

    def test_signed_shadow_carry_including_negative(self):
        # Arbitrary exact bounded corrections, not literal BBP.
        rng=Random(98142)
        for a in (F(16,17),F(7,13),F(1,7)):
            for positive in (True,False):
                eps=[F(rng.randrange(1,9)* (1 if positive or j%2 else -1),32)
                     for j in range(41)]
                f=[16*eps[j]-eps[j+1] for j in range(40)]
                alpha,raw,E=P.shadow_raw(a+eps[0],f,eps[-1])
                self.assertEqual(alpha,a)
                self.assertEqual(E,eps)
                w=[P.floor(raw[j+1])-16*P.floor(raw[j]) for j in range(40)]
                for L in (1,2,4):
                    x=[]; y=[]
                    for j in range(41-L):
                        T=P.floor(16**(j+L)*a)%16**L
                        Z=P.winding_word(w,L,j)
                        c=P.floor(raw[j+L])-P.floor(16**(j+L)*a)
                        self.assertEqual(Z,(T+c)%16**L)
                        x.append(T); y.append(Z)
                    factor=2 if positive else 3
                    self.assertLessEqual(P.ccount(x),factor*P.ccount(y))
                    self.assertLessEqual(P.ccount(y),factor*P.ccount(x))

    def test_carry_collision_factor_sharp(self):
        self.assertEqual(P.ccount([0,0]),2*P.ccount([0,1]))
        self.assertEqual(P.ccount([1,1]),2*P.ccount([0,1]))

    def test_seed_transport_holdout(self):
        n=P.AP.Native(4,220)
        for q in (F(13,31),F(-7,255),F(9,2**27*11),F(5,1)):
            got=P.shifted_word_counts(n,100,50,3,q)
            self.assertLessEqual(got["literal_collisions"],got["bound_factor"]*got["shifted_collisions"])
            self.assertLessEqual(got["shifted_collisions"],got["bound_factor"]*got["literal_collisions"])

    def test_protected_winding_macro_lags(self):
        n=P.AP.Native(2,256)
        for j,k in ((80,120),(100,150),(120,179),(160,239),(247,248)):
            r=P.prime_pair(n,j,k)
            self.assertGreater(int(r["survived"]),1)
            self.assertEqual(int(r["packet"]),int(r["lost"])*int(r["survived"]))
            self.assertGreater(len(r["prime_marks"]),0)

    def test_plateau_and_extra_denominator_wrong_source_holdout(self):
        # Spans the actual j=128 and j=501 plateau events for k=1.
        for a,b in ((122,135),(495,507)):
            r=P.matched_locked(1,a,b,127)
            self.assertTrue(r["all_winding_emissions_zero"])
            self.assertTrue(r["all_genuine_current_odd_primaries_retained"])
            self.assertTrue(r["all_genuine_force_odd_primaries_retained"])
            self.assertLess(F(r["max_force_error"]),F(17,2**80))

    def test_wrong_source_lock_requires_late_small_residual(self):
        # Early native residual can exceed one, so zero winding is not
        # asserted for that exact finite fixture.
        with self.assertRaises(AssertionError):
            P.matched_locked(1,29,42,127)

    def test_circle_near_collision_seam(self):
        self.assertEqual(P.near_count([F(1,1000),F(999,1000)],F(1,100)),4)
        self.assertEqual(P.near_count([F(1,1000),F(999,1000)],F(1,10000)),2)

    def test_sample_capacity(self):
        # A window of N starts cannot give entropy > log N no matter L.
        for n in (3,19,32):
            self.assertGreaterEqual(P.ccount(list(range(n))),n)

if __name__=="__main__":
    unittest.main()
