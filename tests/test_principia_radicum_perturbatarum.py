"""Finite exact controls for coupled root polynomials and signed impulse gates."""
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import unittest

P0=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_radicum_perturbatarum/probe.py"
SPEC=spec_from_file_location("radicum",P0)
P=module_from_spec(SPEC);SPEC.loader.exec_module(P)

class Radicum(unittest.TestCase):
    def test_chebyshev_signed_laurent_fold(self):
        for n in (1,2,3,4,7,16,32):
            self.assertEqual(P.cheb(n),({n:F(1,2),-n:F(1,2)},{n:F(1,2),-n:F(-1,2)}))

    def test_fold_group_ring_and_population_alias(self):
        x=[F(0),F(1,32),F(3,17),F(3,17)]
        self.assertEqual(P.fold_fact(P.fact(x),16),P.fact([16*a%1 for a in x]))
        a=x[:2]; f=[F(0),F(1,4)]
        z=[(16*r-s)%1 for r,s in zip(a,f)]
        z2=[(16*r-s)%1 for r,s in zip(a,reversed(f))]
        self.assertNotEqual(P.fact(z),P.fact(z2))

    def test_real_root_and_primitive_prime_power_address(self):
        x=F(-137,2**4*3**3*7**2)
        rows=P.primary(x,[2,3,5,7])
        self.assertEqual(sum((F(a,m) for _,m,a in rows),F(0))%1,x%1)
        self.assertEqual([m for _,m,_ in rows],[16,27,49])

    def test_cos_enclosure_calibration(self):
        for x,want in [(F(0),F(1)),(F(1,2),F(-1)),(F(1,4),F(0)),(F(1,3),F(-1,2))]:
            lo,hi=P.cos_bound(x)
            self.assertLessEqual(lo,want);self.assertGreaterEqual(hi,want)
            self.assertLessEqual(hi-lo,F(1,2**42))

    def test_uniform_and_locked_poisson(self):
        r=F(63,64)
        for n in (1,3,4,9):
            a=[F(i,n) for i in range(n)]
            lo,hi=P.energy(a,r)
            target=(1+r**n)/(1-r**n)
            self.assertLessEqual(lo,target);self.assertGreaterEqual(hi,target)
            lo,hi=P.odd_energy(a,r)
            target=2*r**n/(1-r**(2*n)) if n%2 else F(0)
            self.assertLessEqual(lo,target);self.assertGreaterEqual(hi,target)

    def test_native_tagged_holdout_and_plateau(self):
        r=P.native_window(1,495,12)
        self.assertTrue(any(e["e"]==0 for e in r["edge_marks"]))
        self.assertTrue(r["birth_primes"])
        self.assertEqual(len(r["rows"]),13)

    def test_primitive_channels_held_out(self):
        n=P.AP.Native(4,205)
        r=P.four_channels(n.gam[180:194],F(77,81))
        self.assertTrue(P.overlap(list(map(F,r["primitive_energy"])),list(map(F,r["channel_sum"]))))

    def test_endpoint_transport_small_forcing(self):
        seq=[F(7,17)]; kicks=[F(1,10**5),F(3,10**5),F(2,10**5)]
        for f in kicks:seq.append((16*seq[-1]-f)%1)
        r=P.fold_transport(seq[:-1],kicks,seq[1:],F(15,16))
        self.assertLess(F(r["pair_factor"]),F(2))

    def test_opposite_sheets_not_selected_cancellation(self):
        lift=[F(0),F(1,2)]*5
        lo,hi=P.odd_energy(lift,F(31,32))
        self.assertLessEqual(lo,0);self.assertGreaterEqual(hi,0)
        lo,hi=P.energy([2*x%1 for x in lift],F(31,32))
        self.assertLessEqual(lo,63);self.assertGreaterEqual(hi,63)

    def test_odd_sector_alone_not_enough(self):
        r=P.restricted_digit_control(6)
        self.assertTrue(r["odd_characters_zero_by_pairing"])
        self.assertGreater(F(r["S2_real_lower"]),F(9,10))

    def test_damped_resonator_does_not_equal_sine(self):
        d=F(1,7)
        r=P.oscillator_receipt(d)
        self.assertEqual(F(r["uniform_error_upper"]),d/2)
        self.assertEqual(P.oscillator(d,1),(0,F(-1,2)))
        self.assertNotEqual(P.oscillator(d,3),(0,0))
        self.assertEqual(P.oscillator(d,2),(0,0))

    def test_same_exact_forcing_wrong_seed(self):
        r=P.DLG.exact_force_lock(1,495,12,111)
        self.assertTrue(r["all_order_coefficients_equal"])
        self.assertTrue(r["zero_winding"])
        self.assertTrue(r["old_odd_primaries_preserved"])

if __name__=="__main__":unittest.main()
