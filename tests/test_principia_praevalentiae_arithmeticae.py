import importlib.util
import math
from fractions import Fraction as F
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_praevalentiae_arithmeticae/probe.py"
spec=importlib.util.spec_from_file_location("pa_probe",p)
pa=importlib.util.module_from_spec(spec)
spec.loader.exec_module(pa)

class NativePrimePrevalence(unittest.TestCase):
    def test_unique_birth_and_alias(self):
        B=193;k=3
        cuts=pa.cut_schedule(B,k)
        pp=pa.prime_band(B,k,cuts)
        data=pa.lag_bank(B,pp)
        self.assertTrue(pp)
        self.assertEqual(data[0],[])
        m=16**k-1;j=2*B-1
        for h in (1,3,13,65,127):
            self.assertEqual([p for p in pp if pa.R(p,m,B,j)==pa.R(p,m,B+h,j)],data[h-1])

    def test_source_native_holdout(self):
        d=pa.native(137,3)
        self.assertGreater(d["ports"],100)
        self.assertGreater(d["contact_ports"],0)
        for row in d["rows"]:
            result=row["profile"]
            if result["K"]:
                self.assertEqual(result["mean"],result["histogram_exact"])
                self.assertLessEqual(result["complementary_mean"],403*result["mean"])

    def test_primary_list_positive_control(self):
        r=pa.control_profiles(128,1)
        self.assertTrue(r["mutated_alias_refused"])
        self.assertLess(r["profile"]["mean"],1)
        self.assertLessEqual(r["profile"]["primary_list"][1]**2,r["profile"]["mean"])

    def test_sparse_and_dense_block_shapes(self):
        B=128;k=1;j=2*B-1;m=16**k-1
        pp=pa.prime_band(B,k,pa.cut_schedule(B,k))
        aliases=pa.lag_bank(B,pp)
        for S in ([B],[B,B+63,j-1],list(range(B,j))):
            q={p:{i:(-pa.R(p,m,i,j))%p for i in S} for p in pp}
            r=pa.cp_profile(S,B,j,m,pp,aliases,q)
            self.assertEqual(r["mean"],r["histogram_exact"])
            self.assertEqual(r["mean"],r["complementary_mean"])

    def test_same_envelope_holdout(self):
        d=pa.hostile_envelope(768,2)
        self.assertEqual(d["certain_pairs"],768*767//2)
        self.assertLess(d["uniform_upper"],d["radius"])
        self.assertEqual(math.gcd(d["Q"],2*math.prod(d["primes"])),1)
        self.assertGreater(d["primary_checks"],0)

    def test_prime_birth_causal_shadow(self):
        d=pa.prime_shadow(511,2,3,5)
        self.assertTrue(d["pairs"])
        self.assertTrue(all(0<s-p<=8*3+4 for p,s,_,_ in d["pairs"]))
        self.assertLessEqual(len(d["arrivals"]),3*(2*5+1)*2*len(d["pairs"]))

if __name__=="__main__":
    unittest.main()
