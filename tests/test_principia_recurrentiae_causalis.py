from pathlib import Path
import sys,unittest
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_recurrentiae_causalis"))
import recurrence as R

class RecurrenceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows,cls.null,cls.births=R.E.recover(322)
        cls.bank=R.IM.cover(2,2,F(3,5))
        cls.shell=R.IM.shell(cls.rows,64,96,1,cls.bank)
    def test_exact_arrival_balance(self):
        for adaptive in (False,True):
            f=R.online(self.rows,self.null,self.shell,self.bank,4,adaptive)
            self.assertEqual(f["debt"]*f["N"]+f["relax"],
                f["shot"]+f["near"]+f["comparison_mean"]+f["early_CRT"]+f["selected_CRT"])
            self.assertEqual(f["records"][0]["new_mass"],f["q"]-1)
    def test_near_and_count_bounds(self):
        f=R.online(self.rows,self.null,self.shell,self.bank,4,True,True)
        self.assertLessEqual(f["shot"],2*f["q"]*f["J"]*R.harmonic(f["N"]))
        self.assertLessEqual(abs(f["near"]),2*f["q"]*4*f["J"]*R.harmonic(f["N"]))
    def test_all_clock_grid(self):
        f=R.online(self.rows,self.null,self.shell,self.bank,4,False)
        for i in (0,7,31,95):
            rec=f["records"][i];v=R.direct_grid_check(rec,f["q"],1)
            self.assertEqual(v["grids"][0]["mean"]*2*f["q"],rec["comparison_mean"])
        self.assertTrue(any(r["m"]>0 and r["complement"]>1 for r in f["records"]))
    def test_exact_endpoints_grid(self):
        for x in (F(0),F(1,7),F(-1,16),F(3,2)):
            for r in (1,7,16,37):
                q=16
                for k in range(q):
                    self.assertEqual(R.grid_count(x,r,q,k),sum(R.IM.cell(x+F(j,r),q)==k for j in range(r)))
    def test_local_reduced_ternary_and_plateau(self):
        n=71;self.assertEqual(self.null[n-1]["g"],3*self.null[n-1]["reduced_g"])
        self.assertEqual(self.rows[n]["birth"],1)
        a=R.local_crt(self.rows,self.null,n,0);b=R.local_crt(self.rows,self.null,n,1)
        self.assertTrue(a["literal"]);self.assertFalse(b["literal"])
        self.assertEqual(b["old"]["complement"],b["new"]["complement"])
        self.assertEqual(b["old_theta"],b["new_theta"])
    def test_ordinary_birth_and_crt_wrap(self):
        b=next(b for b in self.births if b["t"]>=64)
        n=b["t"];r,_,_=R.split_local(self.null[n-1]["reduced_g"])
        for j in (0,r-1):
            x=R.local_crt(self.rows,self.null,n,j)
            self.assertEqual(x["new_m"]-x["old_m"],x["coil_shift"])
            self.assertEqual(x["old"]["complement"],x["new"]["complement"])
    def test_retained_packet_size(self):
        for n in range(2,323):
            g=self.null[n-1]["reduced_g"];a,c,_=R.split_local(g)
            self.assertGreaterEqual(a*a,g);self.assertEqual(R.gcd(a,c),1)
    def test_pressure_product_rule(self):
        p=R.pressure_step(F(30),F(42),5,F(1,3),F(1,7))
        self.assertEqual(p["y1"],p["transport"]+p["source"])
        self.assertEqual(p["y1"]-p["y0"],p["aperture_step"]+p["dilution"]+p["source"])
    def test_chart_jump(self):
        b=R.IM.cover(2,1,F(3,5));s=R.IM.shell(self.rows,64,96,1,b)
        j=R.chart_jump(s,self.shell,b,self.bank,True)
        self.assertEqual(j["new"]-j["old"],j["grid"]+j["mark_add"]-j["mark_remove"])
        self.assertEqual(j["total_jump"],j["beta1"]*j["new"]-j["beta0"]*j["old"])
    def test_all_clock_repeat_capital(self):
        c=R.repeat_capital(self.rows,self.null,self.shell,self.bank,F(2))
        self.assertEqual(c["hits"],self.shell["repeat"])
        self.assertEqual(c["capital"],2**c["hits"]/c["denominator"])
        self.assertTrue(all(r["conditional_capture"]<=c["upper_capture"] for r in c["records"]))
        # Actual adaptive target memory is available before every comparison edit.
        self.assertTrue(all(r["mark_size"]==len(s["pre_memory"]) for r,s in zip(c["records"],self.shell["records"])))
    def test_lock(self):
        c=R.control()
        self.assertEqual(c["debt"],c["q"]-1)
        self.assertGreater(c["weighted_debt"],1)

if __name__=="__main__":unittest.main()
