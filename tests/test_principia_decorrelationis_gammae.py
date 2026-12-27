import unittest
from fractions import Fraction as Q
from pathlib import Path
import sys,importlib.util
PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_decorrelationis_gammae"
sys.path.insert(0,str(PATH))
import decorrelation as D
s=importlib.util.spec_from_file_location("decorrelation_gammae_probe",PATH/"probe.py")
P=importlib.util.module_from_spec(s);s.loader.exec_module(P)
class TestDecorrelation(unittest.TestCase):
    def test_lag_restricted_isometry(self):
        for r in (1,2,3,4,8,17,48):
            for x in (-33,0,7,16,49):
                self.assertEqual(D.lag_coordinate(x,r,1),x%2)
                for t in (1,2,3,9,16,37):
                    self.assertEqual(D.v2((D.lag_coordinate(x+t,r,30)-D.lag_coordinate(x,r,30))%2**30),D.v2(t))
    def test_lag_odd_valuation(self):
        for r in (1,3,7,15):
            for j in range(-12,19):
                self.assertEqual(D.v2((D.C.U(j+r,24)-D.C.U(j,24))%2**24),2)
    def test_lag_even_root(self):
        for r in (2,4,6,8,48):
            for n in (1,3,8,21,60):
                a=D.lag_root(r,n)
                self.assertEqual((D.lag_coordinate(a,r,n)+r//2)%2**n,0)
                self.assertEqual(D.lag_root(r,n+1)%2**n,a)
            a=D.lag_root(r,40)
            for v in range(9):
                x=a+2**v
                self.assertEqual(D.v2((D.C.U(x+r,50)-D.C.U(x,50))%2**50),3+D.v2(r)+v)
    def test_lag_full_cosets(self):
        for r in (1,2,4,6,9):
            for n in (2,5,8,10):
                for h in (1,2,3):D.lag_complete(n,r,h)
    def test_antipodal_cut(self):
        for n in (8,10,16,40):
            for r in (1,2,7,8):
                for h in (1,2,-15):
                    D.antipode(31,r,n,h)
    def test_weighted_contrast_holdout(self):
        x=D.weighted_antipode(10,1,1,lambda j:Q(j%8,17))
        y=D.weighted_antipode(10,1,1,lambda j:Q(j%13,17))
        self.assertEqual(x["normalized_absolute_bound"],0)
        self.assertGreater(y["normalized_absolute_bound"],0)
    def test_authentic_unique_packets(self):
        for J in (3,9,11,17,31,47,97,113):
            for r in (0,1,4,9):
                p=D.packet_check(J,r)
                self.assertEqual(p["protected_product"],D.prod(z["p"] for z in p["rows"]))
    def test_pair_survival(self):
        for s,k,i,j in ((0,1,0,13),(9,2,2,26),(41,3,11,57)):
            a=D.pair_protection(s,k,i,j)
            self.assertEqual(a["surviving_product"]*a["lost_product"],a["protected_product"])
            self.assertEqual(a["odd_conductor"]%a["surviving_product"],0)
    def test_actual_lag_even_and_odd(self):
        for s,N,k,r,h in ((0,1,1,1,1),(0,20,1,1,1),(0,16,1,2,1),(19,12,3,3,2)):
            a=D.native_lag(s,N,k,r,h)
            for x in a["rows"]:
                self.assertEqual(x["raw"],h*(x["next_phase"]-x["base_phase"]))
                self.assertEqual(x["packet"]["odd_conductor"]%x["packet"]["surviving_product"],0)
    def test_prime_trace(self):
        a=D.pair_protection(0,1,1,17)
        p=a["surviving_product"]
        rest=a["trace_complement"]
        self.assertEqual(D.gcd(rest.denominator,p),1)
        self.assertEqual(a["normalized_algebraic_trace_factor"],D.prod((Q(-1,z["p"]-1) for z in a["rows"] if z["survives"]),start=Q(1)))
        for z in a["rows"]:
            if z["survives"]:
                self.assertEqual(sorted(z["phase_residue"]*u%z["p"] for u in range(1,z["p"])),list(range(1,z["p"])))
    def test_zeta_parity(self):
        for n in range(1,8):
            for x in (Q(0),Q(1),Q(1,2),Q(3,19),Q(-7,13)):
                a=D.parity(x,n)
                self.assertEqual(a["hurwitz_negative_even"]+a["opposite_value"],0)
    def test_parity_blind_green(self):
        a,b=D.parity_control()
        self.assertEqual(a["negative_even_moments"],b["negative_even_moments"])
        self.assertNotEqual(a["green_energy"],b["green_energy"])
    def test_same_cut_column_gram(self):
        for s,N,k,r in ((0,19,1,1),(17,11,2,2)):
            a=D.column_gram(s,N,k,r)
            self.assertTrue(any(x["off_diagonal"] for x in a["groups"]))
            for x in a["groups"]:
                self.assertLessEqual(x["mean_square_trace_cap"],Q(1,x["L"])+x["max_off_diagonal"])
    def test_receipt_replay(self):
        import json,gzip
        self.assertEqual(P.run(),json.loads(gzip.decompress((PATH/"receipt.json.gz").read_bytes())))
if __name__=="__main__":unittest.main()
