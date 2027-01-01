import unittest
from itertools import combinations
from fractions import Fraction as F
from observational_succ.virtual_termini import *
from observational_succ.talisman_transcendence import conductor_tower


class VirtualTerminiTests(unittest.TestCase):
    def test_contact_threshold_all_masks(self):
        prefix=origin_prefix(SOURCE,31)
        for h in range(1,5):
            for hidden in combinations(range(4),h):
                for q in range(h+1):
                    for L in range(h-q+1):
                        clocks=(2,7,13,31)[:L]
                        z=solve_completion({i:SOURCE[i] for i in range(4) if i not in hidden},
                                           moments(SOURCE,q),contact_from_gamma(prefix,clocks))
                        self.assertEqual(z["rank"],q+L)
                        self.assertEqual(len(z["kernel"]),h-q-L)
                        if q+L==h:self.assertEqual(z["particular"],SOURCE)
                        else:
                            v=polynomial_countermodel(hidden,q,clocks)
                            self.assertTrue(any(v))
                            self.assertEqual(moments(v,q),(0,)*q)
                            self.assertTrue(all(force(v,n)==0 for n in clocks))
                            self.assertNotEqual(force(v,43),0)
    def test_extra_incompatible_contact(self):
        with self.assertRaises(ValueError):
            solve_completion({0:4,1:-2,2:-1},(0,),((3,forcing(3)+1),))
        with self.assertRaises(ValueError):
            solve_completion({},(0,),((3,forcing(3)),(3,forcing(3))))
    def test_non_native_neutral(self):
        r=section((0,1),1)["residual"]
        self.assertEqual(r,(0,0,1,-1))
        self.assertEqual(moments(r,2),(0,-1))
        self.assertEqual(force(r,1),F(1,30))
    def test_rank_two(self):
        s=section((0,),2)
        self.assertEqual(s["residual"],(0,-1,2,-1))
        self.assertEqual(moments(s["residual"],3),(0,0,-2))
    def test_differential(self):
        a=weighted_section((1,F(1,3),F(2,5),0),(2,3))
        b=weighted_section((F(1,2),1,F(1,5),F(3,4)),(2,3))
        d=weighted_differential(a,b);back=weighted_differential(b,a)
        self.assertEqual(d["dc"],tuple(-v for v in back["dc"]))
        self.assertEqual(vecadd(vecadd(d["dc"],d["dv"]),d["dr"]),(0,)*4)
    def test_noncommuting_lossy(self):
        A=lambda a:projection(a,(0,1),1)
        B=lambda a:projection(a,(1,2),1)
        u=B(A(SOURCE));v=A(B(SOURCE))
        self.assertEqual(vecsub(u,v),(1,-1,0,0))
        self.assertEqual(moments(vecsub(u,v),1),(0,))
        self.assertNotEqual(force(u,41),force(v,41))
        self.assertEqual(A(A(SOURCE)),A(SOURCE))
    def test_rail_and_origin(self):
        p=origin_prefix(SOURCE,70);T=conductor_tower(70)
        self.assertEqual(p["gamma"],tuple(F(t.scaled,t.D) for t in T[1:]))
        for start,H in ((0,1),(17,4),(51,8)):
            r=marked_rail(SOURCE,start,H)
            u=(F(0),)+p["gamma"]
            self.assertEqual(r["value"],u[start+H]-16**H*u[start])
            self.assertEqual(len(r["rows"]),4*H)
    def test_critical_residual(self):
        for a in [SOURCE,section((0,1),1)["residual"],section((0,),2)["residual"],
                  polynomial_countermodel(range(4),3,())]:
            q=residual_bound(a)["q"]
            for B in (65,257,1024):
                for k in (1,B):
                    r=residual_echo(a,B,2,k)
                    self.assertLessEqual(B**(q+1),k*16**r["H"])
                    self.assertLessEqual(k*16**r["H"],16*B**(q+1))
    def test_raz_full_carry(self):
        r=frame_atlas((0,),2,(),5,8,16,8)
        self.assertEqual(r["labels"][-1],tuple(x["word"].residue for x in r["rows"]))
        self.assertTrue(any(x["seam"] for x in r["rows"]))
        self.assertTrue(any(x["unwrapped"][-2]%16!=x["word"].residue for x in r["rows"]))
        self.assertTrue(any(sum(abs(v) for v in row)>0 for row in r["variation"]))
        self.assertEqual(len(r["pairs"]),28)
    def test_recovered_chart_equality(self):
        p=origin_prefix(SOURCE,33)
        a=frame_atlas((0,),1,contact_from_gamma(p,(2,3)),13,8,256,8)
        b=frame_atlas((0,1,2),1,(),13,8,256,8)
        self.assertEqual(a["labels"][-1],b["labels"][-1])
        self.assertEqual(a["section"]["residual"],(0,)*4)
        self.assertEqual(a["atlases"][-1],b["atlases"][-1])
        with self.assertRaises(ValueError):
            frame_atlas((0,),1,((2,forcing(2)+1),),13,8,256,8)
    def test_zero_and_no_wrap_qualification(self):
        self.assertIsNone(residual_bound((0,0,0,0))["q"])
        with self.assertRaises(ValueError):residual_echo((0,0,0,0),100,2,1)
        with self.assertRaises(ValueError):residual_echo((0,-1,2,-1),2,2,1)


if __name__ == "__main__":
    unittest.main()
