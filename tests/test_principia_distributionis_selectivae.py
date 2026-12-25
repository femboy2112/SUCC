import gzip
import importlib.util
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_distributionis_selectivae"
sp=importlib.util.spec_from_file_location("distribution",P/"distribution.py")
D=importlib.util.module_from_spec(sp);sp.loader.exec_module(D)

class SelectedDistribution(unittest.TestCase):
    def test_gaussian_disk_splits_and_translated_sandwich(self):
        for R in (3,5,12,25):
            pts=D.gaussian_disk(R)
            primes=D.DG.primes_to(R*R)
            self.assertEqual(len(pts),4+8*sum(p%4==1 for p in primes)+4*sum(p%4==3 and p<=R for p in primes))
            for c in ((1,2),(Q(3,2),Q(-5,3))):
                self.assertLessEqual(len(D.gaussian_disk(R-3)),len(D.gaussian_disk(R,c)))
                self.assertLessEqual(len(D.gaussian_disk(R,c)),len(D.gaussian_disk(R+3)))
    def test_birth_marks_and_gaussian_annuli(self):
        for J,r in ((10,0),(31,1),(56,2),(96,3)):
            x=D.gaussian_births(J,r)
            self.assertEqual(x["protected_product"],D.DG.packet_check(J,r)["protected_product"])
            for z in x["points"]:
                p=z["p"]
                self.assertEqual(z["rho"],pow(4,-1,p) if p%4==1 else -pow(8,-1,p)%p)
                self.assertEqual(len(z["points"]),8 if p%4==1 else 4)
                self.assertTrue(all(a*a+b*b==(p if p%4==1 else p*p) for a,b in z["points"]))
    def test_orders_by_independent_orbit(self):
        for p in D.DG.primes_to(500):
            if p==2:continue
            n=1;v=D.B%p
            while v!=1:v=v*D.B%p;n+=1
            self.assertEqual(D.order(p),n)
    def test_selected_row_lag_and_exceptional_budget(self):
        for c in ((0,1,20,0,1),(0,1,35,1,1),(0,1,60,2,1),(3,2,80,3,-2)):
            b=D.native_bank(*c);self.assertEqual(b["status"],"unique")
            self.assertEqual(len(b["rows"]),c[2])
            self.assertEqual(len(b["gamma"]),c[3])
            self.assertTrue(all(b["birth_complement"].denominator%z["p"] for z in b["packet"]))
            x=D.order_budget(b);self.assertLessEqual(x["mean_loss"],x["mean_loss_cap"])
            self.assertLessEqual(x["mean_loss_cap"],x["generic_mean_cap"])
            a=D.density(b,Q(-1,c[2]),Q(2,c[2]),2)
            self.assertLessEqual(a["selected_exact_range"][1],a["selected_list_bound"])
            self.assertLessEqual(a["local_fraction"],a["local_bound"])
    def test_local_arc_caps_exhaustive(self):
        for p in (7,13,17,31):
            d=D.order(p)
            for L in (1,d,d+3):
                for a in range(p):
                    for w in (Q(0),Q(1,p),Q(3,2*p),Q(1,2),Q(1)):
                        xs=[Q((a-3*pow(D.B,i,p))%p,p) for i in range(L)]
                        c=sum(D.in_arc(v,Q(a,p),w) for v in xs)
                        self.assertLessEqual(c,D.local_count_cap(p,d,L,w,p==3))
    def test_common_source_exact_sweep(self):
        # Opposite orientations and seam equality; do not replace correlated
        # uncertainty with a product of independently movable endpoints.
        coeffs=[1,-1,2,-3,0];lo,hi=Q(1,10),Q(7,10)
        r=D.sweep(coeffs,lo,hi,Q(0),Q(1,4))
        ds=D.discrepancy_sweep(coeffs,lo,hi)
        for k in range(601):
            a=lo+(hi-lo)*Q(k,600);xs=[c*a for c in coeffs]
            n=sum(D.in_arc(x,Q(),Q(1,4)) for x in xs)
            self.assertTrue(r["min_count"]<=n<=r["max_count"])
            self.assertLessEqual(D.discrepancy(xs),ds["max_discrepancy"])
        self.assertEqual(D.discrepancy([Q(0),Q(1,4),Q(1,2),Q(3,4)]),Q(1,4))
        self.assertEqual(D.discrepancy([Q(0)]*4),1)
    def test_wrong_residual_fiber(self):
        for j in (20,60,100):
            x=D.fiber_control(0,1,j)
            self.assertGreater(x["clustered"],j//2)
            self.assertTrue(x["source_screen_rejected_at"])
            self.assertNotEqual(x["candidate"],x["actual"])
    def test_receipt(self):
        old=sys.modules.get("distribution");sys.modules["distribution"]=D
        try:
            sp=importlib.util.spec_from_file_location("distribution_probe",P/"probe.py")
            m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
            self.assertEqual(gzip.decompress((P/"receipt.json.gz").read_bytes()),m.payload())
        finally:
            if old is None:sys.modules.pop("distribution",None)
            else:sys.modules["distribution"]=old

if __name__=="__main__":unittest.main()
