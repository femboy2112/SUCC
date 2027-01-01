import unittest
from dataclasses import replace
from fractions import Fraction as F
from itertools import product
from math import prod,lcm
from observational_succ.defect_realization import *
from observational_succ.spectral_closure import window
from observational_succ.duck_bbp import lifted_orbit

class DefectRealization(unittest.TestCase):
    def test_virtual_pole_and_half_gauge(self):
        for n in (1,2,3,17,128,1009,1000001):
            Q=virtual_pole(n)
            self.assertEqual(Q["paired"],Q["taps"][1]+Q["taps"][3])
            self.assertTrue(all(x.denominator%2 for x in Q["half_gauge"]))
            self.assertEqual(sum(Q["relative"]),forcing(n))
            self.assertLessEqual(Q["drop_lower"],Q["force_drop"])
        self.assertEqual(15*virtual_pole(1)["force"],47)
        self.assertEqual(tuple((15*x)%1 for x in virtual_pole(1)["taps"]),(0,F(1,2),0,F(1,2)))

    def test_native_marked_gamma_and_inverse(self):
        for n,H in product((0,1,13,97),(1,3,6)):
            Q=virtual_word(n,H)
            self.assertEqual(Q["gamma"][-1],lifted_orbit(n+H)-16**H*lifted_orbit(n))
            self.assertEqual(Q["gamma"][-1],sum(16**(H-1-i)*v for i,v in enumerate(Q["forces"])))
            self.assertEqual(Q["gauge"][0][-1]+Q["gauge"][1][-1]-1,Q["paired"][-1])

    def test_critical_monotone_real_echo(self):
        for B,C,mode in ((3,2,1),(16,6,4),(128,3,1),(513,4,16),(100003,6,125)):
            Q=critical_bounds(B,C,mode);H=Q["H"]
            self.assertTrue(B*B<=mode*16**H<=16*B*B)
            for n,m in ((B,B),(B,B+1),(B,C*B),(C*B,B),(2*B,C*B)):
                P=pair_echo(B,C,mode,n,m)
                self.assertTrue(abs(P["mode_echo"])<F(1,4))
                a=mode*(gamma_value(m,H)-gamma_value(n,H))
                self.assertEqual(a,P["mode_echo"])
            S=target_census(B,C,mode,B,range(B,min(C*B+1,B+140)),F(1,100000),
                            (F(0),F(1,16),F(15,16)))
            self.assertLessEqual(S["count"],S["upper"])

    def test_virtual_omission_changes_horizon(self):
        for B,mode in ((16,1),(1024,3),(1000000,16)):
            Q=omitted_fourth_control(B,mode)
            self.assertLess(abs(Q["native"]),F(1,4))
            self.assertGreaterEqual(abs(Q["omitted"]),F(B,768))
            self.assertTrue(all(x.denominator%4==2 for x in Q["source_first"]))

    def test_exclusive_and_reused_witnesses(self):
        A=window(1000001,4,6,60)
        self.assertTrue(A.complete)
        R=overlap_certificate(A,A);self.assertEqual(R["echo"],0)
        self.assertEqual(len(R["reused"]),16);self.assertEqual(R["conductor"],1)
        for m in (1000001,1000002,1234567,1900001):
            B=window(m+1,4,6,60);Q=overlap_certificate(A,B)
            self.assertEqual(Q["echo"],B.gamma[-1]-A.gamma[-1])
            self.assertEqual(Q["conductor"],prod(z["power"] for z in Q["exclusive"]))
            self.assertEqual(Q["echo"].denominator%Q["conductor"],0)
        with self.assertRaises(ValueError):
            overlap_certificate(replace(A,gamma=(F(0),)*4),A)
        S=overlap_census(A,1000000,2,(1000000,1000001,1000002,1023456,1987654))
        self.assertLessEqual(S["heavy"],S["bound"]["upper"])
        self.assertTrue(any(z["heavy"] for z in S["rows"]))

    def test_selected_actual_pair_winding_and_two_time_price(self):
        T=conductor_tower(151)
        for n,m,H,M,mode in ((11,13,4,16,3),(61,127,4,16,1),(101,103,5,256,7)):
            Q=selected_gap(T,n,m,H,M,mode)
            a,b,c,d=[lifted_orbit(k)%1 for k in (n,m,n+H,m+H)]
            self.assertEqual(Q["gaps"],(b-a,d-c))
            self.assertEqual(Q["echo"]%1,((d-c)-16**H*(b-a))%1)
            self.assertEqual(lcm((mode*(b-a)).denominator,(mode*(d-c)).denominator)%Q["mode_conductor"],0)
            self.assertEqual(Q["words"],tuple((M*x)//1 for x in (a,b,c,d)))
        bad=(replace(T[0],scaled=1),)+T[1:]
        with self.assertRaises(ValueError):selected_gap(bad,61,127,4,16)

    def test_exact_cyclotomic_shell_and_partition(self):
        for M in (16,256):
            for d in (0,1,2,3,M//2,M-1):
                c=first_split(0,d,(M-1).bit_length())
                for j in range(1,(M-1).bit_length()+1):
                    self.assertEqual(ramanujan2(d,j),shell_weight(c,j,(M-1).bit_length()))
        S=actual_atlas(27,9,16,mode=3)
        self.assertEqual(len(S["rows"]),36)
        self.assertEqual(S["parts"]["pair_count"],36)
        self.assertIsNotNone(S["real"])
        with self.assertRaises(ValueError):
            shell_partition((1,2),((0,1,"x"),(0,1,"y")),16)

    def test_actual_full_good_bank_log_proof_and_charge(self):
        S=full_good_bank(1024)
        self.assertEqual(len(S["ports"]),9)
        for z in S["certificates"]:
            lo,hi=z["order_squared_log_bounds"]
            self.assertTrue(lo>z["port"].p if z["good"] else hi<=z["port"].p)
        self.assertEqual(sum(z["good"] for z in S["certificates"]),9)

    def test_tail_cancels_echo_not_a_rational_edit(self):
        for n,m,H in ((1,5,1),(31,57,3),(128,256,4),(100001,150003,5)):
            Q=tail_echo_check(n,m,H,3)
            self.assertEqual(tuple(16**H*v-Q["echo"] for v in Q["relative_left"]),
                             Q["relative_right"])

    def test_short_horizon_real_null_control(self):
        # Huge exact exclusive conductor at high clock yet small real echo.
        n,m,H=1000000,1500000,2
        Q=overlap_certificate(window(n+1,H,H),window(m+1,H,H))
        self.assertGreater(Q["conductor"],1000)
        self.assertLess(abs(Q["echo"]),F(1,1000000))
