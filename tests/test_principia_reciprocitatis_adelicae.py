import gzip
import importlib.util
import unittest
import sys
from fractions import Fraction as Q
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_reciprocitatis_adelicae"
sp=importlib.util.spec_from_file_location("reciprocity",P/"reciprocity.py")
R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)

class AdelicReciprocity(unittest.TestCase):
    def test_literal_force_and_exact_event_classes(self):
        for j in range(3**7):
            a=8*j+1;g=R.DG.S.gamma_force(j);v=R.val(g,3)
            self.assertEqual(g,Q(8*R.P(a),5*R.den(a)))
            for m in (0,1,2):
                q,ks=R.event_classes("integral",m)
                self.assertEqual(v>=m,j%q in ks)
            for k in (4,5,6,7):
                q,ks=R.event_classes("pole",k)
                self.assertEqual(v<=-k,j%q in ks)

    def test_root_and_three_charts(self):
        for n in range(1,9):
            q=3**n;a=R.root(n)
            self.assertEqual(R.P(a)%q,0)
            self.assertEqual(R.root(n+1)%q,a)
        for c in (0,1,2):
            for n in (1,2,3,4):
                x=R.chart_census(c,n)
                self.assertEqual(x["squared_character_abs"],0 if c==0 else 3**n)
                self.assertLessEqual(x["largest_fiber"],1 if c==0 else 2*3**(n//2))
            if c:self.assertEqual(R.chart_census(c,4,3)["squared_character_abs"],3**5)

    def test_cross_lag_isometry_and_inverse(self):
        for c in range(3):
            for m in (1,2,3,4):
                q=3**m;r=R.lag_for(c)
                self.assertEqual(len({R.cross_lag(c,z,r)%q for z in range(q)}),q)
        self.assertTrue(R.mixed_census(3,3)["bijective"])
        for j in (0,1,2,9,10,11,60,1034):
            x=R.mixed_address(j,5,5)
            self.assertEqual(R.mixed_inverse(x["c"],x["dyadic"],x["ternary"],5,5),j%(2**5*3**6))
            if j>=9:R.native_mixed_audit(j,5,5)

    def test_mixed_events_against_direct_census(self):
        for kind,depth in (("integral",0),("integral",1),("pole",4),("pole",5)):
            x=R.joint_events(50,1500,2,3,1,kind,depth)
            actual=sum(1 for j in range(50,1550) if R.DG.lag_coordinate(j,2,3)==1 and
                       (R.val(R.force(j),3)>=depth if kind=="integral" else R.val(R.force(j),3)<=-depth))
            self.assertEqual(x["count"],actual)
            self.assertLessEqual(abs(x["count"]-x["expected"]),x["absolute_error_bound"])

    def test_memory_and_geometric_lags(self):
        for n in range(1,12):
            for m in range(n):R.geometric_check(n,m)
        for J,r in ((0,3),(7,5),(60,2)):
            x=R.finite_memory(J,r)
            for delta in (Q(1,3),Q(15,32),Q(7,9)):
                w=R.B**r*(x["initial"]+delta)-x["block"]
                self.assertEqual(R.val(w-x["terminal"],2)-R.val(delta,2),4*r)
                self.assertEqual(R.val(w-x["terminal"],3)-R.val(delta,3),0)

    def test_upper_records_and_native_phase_depth(self):
        max_depth=0;records={}
        for J in range(100):
            dep=-R.val(R.V.upper_raw(J),3)
            if dep>max_depth:records[dep]=J;max_depth=dep
        for a in range(1,7):
            b=R.birth(a)
            self.assertEqual(records[a+1],b["first_upper_cut"])
            for i in range(5):R.phase_depth(b["first_upper_cut"],0,1,9,i)

    def test_actual_three_primary_decoder_improvement(self):
        for j,ell in ((20,17),(35,30),(60,54),(100,86),(160,125)):
            x=R.refined_row(0,1,j,0,ell)
            self.assertEqual(x["old"]["status"],"uncertified_lattice")
            self.assertEqual(x["new"]["status"],"unique")
            self.assertTrue(x["new"]["uniform_gap_certified"])
            self.assertEqual(x["new"]["selected"],x["raw_audit"]%1)
            self.assertEqual(x["binary_and_packet"]["M"],x["ternary"]["modulus"]*x["ternary"]["residual"])

    def test_refined_wrong_fiber(self):
        for j in (20,60,100):
            x=R.refined_fiber_control(0,1,j)
            self.assertNotEqual(x["candidate"],x["actual"])
            self.assertGreater(x["clustered"],j//2)
            self.assertTrue(x["rejected"])

    def test_zeta_norms_euler_and_packet(self):
        R.norm_counts(225)
        for p in R.DG.primes_to(200):R.euler_factor(p)
        for J in (18,56,100):
            x=R.zeta_packet(J,2)
            self.assertEqual(R.prod(x["products"].values()),R.prod(z["p"] for z in R.DG.prime_packet(J,2)))

    def test_receipt(self):
        old=sys.modules.get("reciprocity");sys.modules["reciprocity"]=R
        try:
            sp=importlib.util.spec_from_file_location("reciprocity_probe",P/"probe.py")
            m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
            self.assertEqual(gzip.decompress((P/"receipt.json.gz").read_bytes()),m.payload())
        finally:
            if old is None:sys.modules.pop("reciprocity",None)
            else:sys.modules["reciprocity"]=old

if __name__=="__main__":unittest.main()
