import unittest
from fractions import Fraction as F
from observational_succ.virtual_implication import *


class VirtualImplicationTests(unittest.TestCase):
    def setUp(self):
        self.A=chart((0,1),(0,))
        self.B=chart((1,2),(1,))

    def test_original_commutator(self):
        z=interaction(self.A,self.B)
        self.assertEqual(z["c"],(-1,1,0,0))
        self.assertEqual(z["c"],vecsub(z["kab"],z["kba"]))
        self.assertEqual(z["pivcup"],(0,1))
        self.assertEqual(z["rank_upper"],1)
        self.assertEqual(z["operator_rank"],1)
        self.assertTrue(any(z["seen"]))
        self.assertEqual(interaction(self.B,self.A)["c"],tuple(-x for x in z["c"]))

    def test_complement_direction(self):
        z=interaction(self.A,self.B)
        self.assertNotEqual(z["directional"],(True,True))
        self.assertTrue(any(z["c"]))

    def test_same_kernel_blind_commutator(self):
        a,b=chart((2,3),(2,)),chart((2,3),(3,))
        z=interaction(a,b)
        self.assertEqual(z["c"],(0,0,-2,2))
        self.assertTrue(z["jointly_blind_output"])
        self.assertTrue(all(not any(row) for row in z["C2"]))
        self.assertEqual(z["contacts"]["chosen"],(2,))
        self.assertEqual(len(z["fixed"]["basis"]),1)
        self.assertTrue(all(force(z["c"],n) for n in (1,43,271)))
        pre=z["ambiguity_lifts"][0];d=z["contacts"]["missed_outputs"][0]
        self.assertEqual(mv(z["C"],pre),d)
        self.assertFalse(any(moments(pre,1)))
        self.assertNotEqual(d,ZERO)

    def test_joint_reports_inert_common_kernel(self):
        A,B=chart((0,1,2),(0,)),chart((1,2,3),(1,))
        z=interaction(A,B)
        self.assertEqual(len(z["N"]),1)
        for h in z["N"]:
            b=vecadd(SOURCE,h)
            self.assertEqual(mv(A["P"],b),z["pa"])
            self.assertEqual(mv(B["P"],b),z["pb"])
            self.assertEqual(mv(z["C"],b),z["c"])

    def test_shared_pivot_commutes(self):
        z=interaction(chart((0,1,2),(0,)),chart((0,2,3),(0,)))
        self.assertEqual(z["operator_rank"],0)
        self.assertEqual(z["rank_upper"],0)

    def test_higher_boundary_horizon(self):
        z=interaction(chart((0,1,2),(0,2)),chart((1,2,3),(1,3)))
        self.assertEqual(z["first_moment"],3)
        self.assertEqual(z["operator_rank"],2)
        self.assertEqual(z["c"],(F(-1,8),F(5,4),F(-15,8),F(3,4)))
        self.assertEqual(moments(z["c"],3),(0,0,0))
        self.assertEqual(residual_echo(z["c"],257,2,1)["H"],9)

    def test_fixed_boundary_known_offset(self):
        z=interaction(chart((0,1,2,3),(0,1,2)),chart((0,1,2,3),(0,1,3)))
        self.assertTrue(z["jointly_blind_output"])
        self.assertEqual(z["operator_rank"],1)
        self.assertEqual(z["fixed_rank"],0)
        self.assertEqual(z["contacts"]["chosen"],())
        self.assertTrue(any(z["c"]))

    def test_exact_order_seam(self):
        r=order_atlas(self.A,self.B,5,8,16,8)
        self.assertTrue(any(x["order_seam"] for x in r["rows"]))
        self.assertTrue(any(any(x["order"]) for x in r["pairs"]))
        for x in r["rows"]:
            w=x["words"]
            self.assertEqual(w["AB"]-w["BA"],w["C"]+x["order_seam"])
            for g,(d2,d1,seam) in x["restoration"].items():
                self.assertEqual(w[g]+w[d2]+w[d1]+seam,w["source"])
        self.assertTrue(any(not any(x["order"]) and x["gap"]["AB"]!=x["gap"]["BA"] for x in r["pairs"]))

    def test_native_joint_atlas_and_restoration(self):
        a,b=chart((2,3),(2,)),chart((2,3),(3,))
        r=order_atlas(a,b,13,8,256,8)
        s=order_atlas(b,a,13,8,256,8)
        self.assertEqual(r["atlases"]["source"],s["atlases"]["source"])
        self.assertEqual(r["net"],tuple(-x for x in s["net"]))
        self.assertEqual(r["variation"],s["variation"])

    def test_mutation_controls(self):
        with self.assertRaises(ValueError):chart((0,1),(2,))
        A=dict(self.A);A["P"]=I
        with self.assertRaises(ValueError):interaction(A,self.B)
        with self.assertRaises(ValueError):interaction(self.A,chart((1,2),()))
        with self.assertRaises(ValueError):contact_basis(((0,0,-1,1),),())
        with self.assertRaises(ValueError):contact_basis(((0,0,-1,1),),(2,2))

    def test_all_pivot_masks_one_boundary(self):
        charts=all_charts(1)
        for A in charts:
            for B in charts:
                z=interaction(A,B)
                self.assertLessEqual(z["operator_rank"],1)
                if A["pivots"]==B["pivots"]:self.assertEqual(z["operator_rank"],0)
                if any(z["c"]):
                    self.assertEqual(z["first_moment"],1)
                    self.assertTrue(force(z["c"],137))


if __name__=="__main__":unittest.main()
