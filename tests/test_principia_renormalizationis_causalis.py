import importlib.util,sys,unittest
from pathlib import Path
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/"research/2026-12-27/principia_renormalizationis_causalis"
spec=importlib.util.spec_from_file_location("rcn_test",HERE/"renormalization.py")
R=importlib.util.module_from_spec(spec);sys.modules[spec.name]=R;spec.loader.exec_module(R)


class RenormTests(unittest.TestCase):
    def test_exact_triangle_product_tv(self):
        for x,J in ((7,5),(27,18),(1,20)):
            s=R.history(x,J);z=R.critical(s);A=z["births"];M=z["last"];Z=z["Z"]
            tv=F(0)
            for i,a in enumerate(A):
                for j in range(J):
                    P=a/(J*M);Q=a/Z if i<=j else 0
                    tv+=abs(P-Q)/2
            self.assertEqual(tv,z["product_tv"])
            self.assertEqual(z["birth_lag"],J*M-Z)
            self.assertEqual(z["time_tv"],sum(abs(w/Z-F(1,J)) for w in s["W"][:-1])/2)

    def test_multileg_memory(self):
        s=R.history(7,5);z=R.critical(s);w=z["W"];M=z["last"];A=z["births"]
        a=R.jet_memory(s,2);Z=sum(q*q for q in w);tv=F(0)
        for i,b in enumerate(A):
            for l,c in enumerate(A):
                for j in range(len(w)):
                    p=b*c/(len(w)*M*M)
                    q=b*c/Z if max(i,l)<=j else 0
                    tv+=abs(p-q)/2
        self.assertEqual(tv,a["product_tv"])
        self.assertEqual(a["max_plateau"],1)
        self.assertEqual(a["infinite_order_time_tv"],F(4,5))
        self.assertGreater(R.jet_memory(s,256)["time_tv"],F(79,100))

    def test_relative_vertex_and_free_rail(self):
        s=R.history(7,5,True);z=R.critical(s)
        self.assertEqual([e["eta"] for e in z["local"]],[0,0,F(1,28),F(1,8),F(7,16)])
        self.assertEqual(z["survival"],F(243,512))
        self.assertEqual(s["W"][:3],[8]*3)
        self.assertEqual(z["product_tv"],F(19,160))
        self.assertEqual(z["time_tv"],F(19,705))

    def test_censor_and_joint(self):
        s=R.history(127,3)
        a=R.rail_clouds(s)
        self.assertEqual(len(a),1);self.assertEqual((a[0]["a"],a[0]["t"]),(7,3))
        for b in range(1,9):
            for c in range(5):
                q=R.cloud_census(s,b,c,128)
                direct=sum((x+1)%(2**b*3**c)==0 for x in s["states"][:-1])
                self.assertEqual(q["raw_count"],direct)
        with self.assertRaises(ValueError):R.critical(R.history(1,0))

    def test_lattice_independent(self):
        for X in (1,2,17,55,100,255):
            for b,c in ((1,0),(2,1),(1,4),(4,2),(9,1)):
                total=0
                for x in range(1,X+1,2):
                    while True:
                        total+=(x+1)%(2**b*3**c)==0
                        if (3*x+1)%4==0:break
                        x=(3*x+1)//2
                self.assertEqual(total,R.receiver_lattice_bound(X,b,c)["exact_lattice"])
        # Repeated root is NOT a distinct receiver set.
        z=R.cloud_census(R.history(1,40),1,0,1)
        self.assertFalse(z["distinct_receivers"])
        self.assertGreater(z["low_receiver_count"],z["cap"]["exact_lattice"])

    def test_actual_high_receiver_carried(self):
        z=R.native_certificate(27,10,2,1,16,True)
        self.assertEqual((z["J"],z["end"],z["deep"],z["low"],z["funded"],z["q_final"]),
                         (29,911,12,0,2,0))
        self.assertEqual(z["actual_carried_high_lower"],10)
        self.assertEqual(z["lattice_lower"],5)

    def test_actual_long_receiving_rail(self):
        m=16;y=5*2**(4*m)-1;x=(4*y-1)//3
        s=R.history(x,4*m+1);z=R.cloud_census(s,2*m,m);q=R.critical_cells(s,2*m,m)
        self.assertEqual(s["states"][1],y);self.assertEqual(s["d"][0],F(2,3))
        self.assertEqual(z["raw"],F(m+1,4*m+1))
        self.assertEqual(z["local_mass"],F(2*(m+1),3+8*m))
        self.assertLess(q["charge"],F(1,100))
        self.assertLess(abs(q["critical"]-q["raw"]),F(1,1000))

    def test_repeat_root_localization(self):
        for J in (8,32,128):
            s=R.history(1,J);z=R.critical(s)
            self.assertEqual(z["survival"],F(3,4)**J)
            self.assertEqual(z["product_tv"],1-(4-F(4)*F(3,4)**J)/J)
            if J==128:self.assertGreater(z["time_tv"],F(4,5))
            # State marginal can agree even though occurrence-index TV grows.
            self.assertEqual(R.critical_cells(s,1,0)["raw"],1)
            self.assertEqual(R.critical_cells(s,1,0)["critical"],1)

    def test_adelic_exact_and_seven(self):
        s=R.history(7,5,True);e=R.adelic_vertices(s)
        self.assertEqual(e[-1]["unit"],7);self.assertEqual(e[-1]["prime_caps"]["7"],1)
        self.assertEqual(e[-1]["v2"],8);self.assertEqual(e[-1]["v3"],-5)
        for m in (1,3,7):
            z=R.suffix_carry(s,m,True);self.assertEqual(z["source_shifted_residue"],8)
        for k in (2,4,8,16,32):
            e=R.adelic_vertices(R.history((2**k-1)//3,1))[0]
            self.assertEqual(e["unit"],2**(k-1)-1)
        with self.assertRaises(ValueError):R.adelic_vertices(s,(7,7))

    def test_nondiagonal_approximation_control(self):
        # Monotone rational sequence, real limit +1 and binary limit -1.
        old=F(0)
        for n in range(1,8):
            a=F(1)-F(2,3**(2**n))
            self.assertGreater(a,old);self.assertLess(a,1);old=a
            self.assertGreaterEqual(R.rational_v(a+1,2),n)

    def test_cloud_bounds_and_zero_payload(self):
        for a in (2,4,6):
            h=R.OS.zero_quotient_recharge(a)["h"]
            s=R.DG.native_history(h,2,False);rows=R.rail_clouds(s)
            self.assertEqual(rows[1]["a"],a);self.assertEqual(rows[1]["t"],a)
            self.assertEqual(s["macro"]["initial_q"],0)
            self.assertEqual(s["macro"]["executed_carry"],a)
        s=R.history(31,10)
        self.assertLessEqual(R.local_cloud_tail(s,2,2)["actual"],R.local_cloud_tail(s,2,2)["conditional_bound"])
        self.assertLessEqual(R.cloud_moment(s)["moment"],R.cloud_moment(s)["conditional_bound"])

if __name__=="__main__":unittest.main()
