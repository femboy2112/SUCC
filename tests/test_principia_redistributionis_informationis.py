from pathlib import Path
from fractions import Fraction as Q
import importlib.util
import unittest
import json
import sys

P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_redistributionis_informationis"
spec=importlib.util.spec_from_file_location("ir",P/"redistribution.py")
R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)

sys.path.insert(0,str(P))
try:
    pspec=importlib.util.spec_from_file_location("ir_poles",P/"poles.py")
    K=importlib.util.module_from_spec(pspec);pspec.loader.exec_module(K)
finally:
    sys.path.pop(0)

class Redistribution(unittest.TestCase):
    def test_null_seed_not_null_path(self):
        self.assertEqual(R.accrued(0),0)
        self.assertEqual(16*R.accrued(1),Q(47,15))
        lo,hi=R.completion_box(0,9)
        self.assertGreater(lo,0)
        self.assertLess(lo,hi)

    def test_nested_boxes_and_transport(self):
        for n,J in ((0,2),(16,30),(103,111)):
            lo,hi=R.completion_box(n,J)
            a,b=R.completion_box(n,J+1)
            self.assertLess(lo,a);self.assertLess(b,hi)
            self.assertEqual(hi-lo,R.terminal_bound(J)/16**(J-n))
            self.assertEqual(R.completion_box(n+1,J),(16*lo,16*hi))

    def test_branch_semigroup_and_failure(self):
        for n,J,K in ((0,3,9),(13,18,29)):
            z=R.terminal_bound(K)/3
            a,b=R.branch(n,K,z)
            t=R.back(J,K,z)
            self.assertEqual(R.branch(n,J,t),(a,b))
            self.assertEqual(R.back(n,K,z),R.back(n,J,t))
            with self.assertRaises(ValueError):R.branch(n,J,R.terminal_bound(J)+1)

    def test_signed_residual_mutation(self):
        n,J=2,8
        z=R.terminal_bound(J)/2
        g=[R.back(i,J,z) for i in range(n,J+1)]
        e,h=R.residual_check(n,J,g);self.assertFalse(any(e))
        g[2]+=Q(1,13)
        e2,h2=R.residual_check(n,J,g)
        self.assertEqual(h,h2);self.assertEqual(e2[1],Q(1,13));self.assertEqual(e2[2],-Q(16,13))

    def test_digit_and_carry(self):
        for n in (0,4,13,19,101):
            r=R.digit_certificate(n,n+14)
            a,b=r["left"],r["right"]
            self.assertIn(a["carry"],(0,1))
            self.assertIn(b["carry"],(0,1))
            self.assertEqual(r["digit"],r["raw_digit_lift"]+b["carry"]-16*a["carry"])
        self.assertEqual(R.digit_certificate(0,14)["digit"],3)

    def test_all_four_carry_controls(self):
        controls=[R.exact_deck_control(u,Q(1,64),Q(1,8)) for u in (0,Q(13,256),Q(127,128),Q(63,64))]
        self.assertEqual(controls,[(0,0,0,0),(0,1,0,1),(1,0,16,0),(1,1,15,0)])
    def test_spliced_rational_completion(self):
        for N in (2,9,19):
            alpha=R.rival_total(N)
            for j in range(1,N+1):self.assertEqual(R.rival_force(j,N),R.force(j))
            for j in range(N+1,N+4):
                f=R.rival_force(j,N);a=R.rival_tail(j)[0];prev=R.rival_tail(j-1)[0]
                self.assertGreater(R.rival_force(j-1,N),f)
                self.assertGreater(f,0);self.assertEqual(f,16*prev-a)
                self.assertLess(abs(f-R.force(j)),16*R.tolerance(j-1)+R.tolerance(j))
            lo,hi=R.completion_box(0,N)
            self.assertLess(lo,alpha);self.assertLess(alpha,hi)
            self.assertLess(alpha,R.accrued(N)+R.tail_box(N,R.rival_tail(N)[1]+1)[0]/16**N)

    def test_posterior_superposition(self):
        self.assertEqual(R.predictive_debt([0,1,1,0],[0,0,1,1],[0,1,0,1],2),(0,0,Q(1,2),Q(1,2),Q(1,2)))
        self.assertEqual(R.predictive_debt([0,1],[0,1],[0,1],2),(Q(1,2),Q(1,2),0,0,Q(1,2)))
        self.assertEqual(R.predictive_debt([0,1],[0,0],[0,0],2),(0,0,0,0,0))

    def test_signed_pole_seed(self):
        s=K.marked_seed(12)
        self.assertEqual([v["residue"] for v in s],[4,-2,-1,-1])
        self.assertTrue(all(v["accrued"]=="0" for v in s))
        lo,hi=K.joint_box(0,12)
        self.assertLessEqual(sum(Q(v["future"][0]) for v in s),lo)
        self.assertGreaterEqual(sum(Q(v["future"][1]) for v in s),hi)
        for d,c in K.LANES:
            a,b=K.lane_box(3,9,d,c)
            self.assertLess(a,b)
            self.assertEqual(a>0,c>0)
    def test_pole_moment_and_gamma(self):
        for n,k in ((0,3),(21,7)):
            for d,c in K.LANES:self.assertEqual(K.beta_lane(n,k,d,c),K.beta_direct(n,k,d,c))
            a,b=K.moment_difference_box(n,k,8)
            self.assertGreater(a,0);self.assertLess(a,b)
        self.assertEqual(K.force_moment(0),Q(47,15))
        self.assertEqual(K.weighted_mellin(5,3,2),sum((Q(16**(1-j),16)*(R.force(6+j)-R.force(9+j)) for j in range(2)),Q()))
    def test_four_pole_grammar(self):
        ns=[0,8,21,55];vs=[K.force_moment(n) for n in ns]
        self.assertEqual(K.solve_four(ns,vs),(4,-2,-1,-1))
        vs[0]+=Q(1,59)
        self.assertNotEqual(K.solve_four(ns,vs),(4,-2,-1,-1))
        with self.assertRaises(ValueError):K.solve_four([1,1,2,3],vs)
    def test_raw_receipt(self):
        r=json.loads((P/"receipt.json").read_text())
        for v in r["native_rows"]:
            self.assertEqual(v["digit"],R.digit_certificate(v["n"],v["J"]))
        for v in r["rival_controls"]:
            self.assertEqual(v,R.rival_receipt(v["N"],v["last"]))
if __name__=="__main__":unittest.main()
