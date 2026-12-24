from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import json
import unittest
from math import gcd
P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_cyclotomiae_reciprocae"
spec=importlib.util.spec_from_file_location("cy_recip",P/"cyclotomic.py")
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)

class CyclotomicReciprocae(unittest.TestCase):
    def test_native_binary_odd_and_phase(self):
        for n in (0,1,16,29,101):
            v=C.lanes(n)
            self.assertEqual([Q(z["phase2"]) for z in v],[0,Q(1,2),0,Q(1,2)])
            self.assertEqual([z["odd_orientation"] for z in v],[1,(2*n+1)%4,1,3])
            self.assertEqual(C.force(n),1+sum(Q(z["phaseodd"])+z["deck"] for z in v))
            self.assertEqual(C.force(n).denominator%2,1)

    def test_frobenius_is_not_binary_permutation(self):
        for a in (1,4,5,6):
            r=C.twist_lane(13,a,1)
            self.assertEqual(r["transport"]["phase2"],"0")
            self.assertEqual(r["birth"]["odd_order"],r["transport"]["odd_order"])
        self.assertEqual(len(C.order_fibers(4,16)),1)
        self.assertEqual(len(C.order_fibers(7,16)),7)
        self.assertNotEqual(C.green_finite([0,1],7),C.green_finite([0,2],7))

    def test_kernel_positive_budget(self):
        for D in (1,4,7,15,24,33):
            self.assertEqual(C.kernel_grid(D),C.laplace_grid(D))
            self.assertEqual(C.green_finite(list(range(D)),D),0)
            self.assertEqual(C.green_finite([0],D),Q(1,6)*(1-Q(1,D*D)))
            rows=[0,1%D,D-1]
            vs=[C.primitive(rows,D,d) for d in C.divs(D)]
            self.assertTrue(all(x>=0 for x in vs))
            self.assertEqual(sum(vs),C.green_finite(rows,D))

    def test_divisor_fold_exact(self):
        for D,m in ((16,4),(12,3),(36,9)):
            rr=[0,1,D//2,D-1]
            a,b,t=C.budget(rr,D,m)
            self.assertEqual(a,b+t)
            self.assertEqual(t,C.green(rr,D)-C.green(rr,D//m)/m**2)
        with self.assertRaises(ValueError):C.budget([0,1],12,5)

    def test_primitive_both_routes(self):
        D=60
        rr=[1,7,19,33,59]
        for d in C.divs(D):
            v=C.primitive(rr,D,d)
            self.assertEqual(v,C.sector_kernel_energy(rr,D,d))
            if d>1:self.assertLessEqual(v,Q(C.j2(d),6*D*D))
        self.assertEqual(C.primitive([0],4,4),Q(1,8))
        self.assertEqual(C.primitive([0],4,2),Q(1,32))

    def test_grid_refinement(self):
        for D,L in ((3,5),(8,7),(17,3)):
            a,b,e=C.refinement_check([0,1,D-1],D,L)
            self.assertEqual(b-a,e)

    def test_native_grid_and_odd_chart(self):
        D,rows=C.grid(13,[0,1,4,12])
        self.assertEqual(Q(rows[1]["raw"]),16*Q(rows[0]["raw"]))
        self.assertEqual(Q(rows[1]["error"]),16*Q(rows[0]["error"]))
        d,r=C.raw_odd_chart(13)
        self.assertEqual(gcd(d,16),1)
        for n in range(13):
            self.assertEqual((16*r[n]["residue"]+int(C.force(n)*d))%d,r[n+1]["residue"])

    def test_primitive_mark_lift(self):
        t=Q(1,3)
        h=C.exact_marked_trace(t)
        self.assertEqual(h[0],4-2*t**3-t**4-t**5)
        self.assertNotEqual(h[1],-h[1])
        self.assertEqual(C.exact_marked_trace(1),[0]*4)

    def test_published_native_receipt_replay(self):
        r=json.loads((P/"receipt.json").read_text())
        for v in r["native"]:
            D,rr=C.grid(v["J"],[row["n"] for row in v["rows"]])
            self.assertEqual(str(D),v["D"]);self.assertEqual(rr,v["rows"])
            p=[z["residue"] for z in rr]
            self.assertEqual([[d,str(C.primitive(p,D,d))] for d,_ in v["selected"]],v["selected"])

if __name__=="__main__":unittest.main()
