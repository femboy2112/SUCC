import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_primitive_curvature import *
from observational_succ.talisman_causal_adiabaticity import moving_alias
from observational_succ.talisman_causal_machine import odd_arrow
from observational_succ.talisman_residual_transport import _marked_native

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733
RECHARGE=1019891130781558844585109780060143145404810420035


class PrimitiveCurvature(unittest.TestCase):
    def test_affine_and_steady_work(self):
        for a,b in product(range(1,13),repeat=2):
            T=lambda x,k:(3*x+1)/2**k
            x=F(37,5)
            self.assertEqual(T(T(x,a),b)-T(T(x,b),a),affine_commutator(a,b))
            self.assertEqual(T(pole(a),a),pole(a))
        for x,n in ((1,6),(3,10),(837799,70),(TRIPLE,10)):
            T=curvature_trace(x,n);Q=F(1);z=x
            for k,r in enumerate(T["frames"]):
                a,v=odd_arrow(z)
                self.assertEqual((r["state"],r["letter"],r["Q"]),(z,a,Q))
                self.assertEqual(r["energy"],(Q*(z-pole(a)))**2/2)
                if k<n:
                    e=T["steps"][k];Q*=F(2**a,3);z=v
                    self.assertEqual(e["impulse"],Q*(pole(a)-pole(odd_arrow(z)[0])))
            self.assertEqual(sum(e["work"] for e in T["steps"]),T["frames"][-1]["energy"]-T["frames"][0]["energy"])
        T=curvature_trace(1,6)
        self.assertTrue(all(e["gain"] is None and e["work"]==0 for e in T["steps"]))
        with self.assertRaises(ValueError):work_window(T,0,1)
        T=curvature_trace(837799,70);r=max(T["frames"],key=lambda z:z["state"])
        self.assertEqual((r["clock"],r["state"]),(26,991661525))
        self.assertLess(r["Q"]*r["state"]/837799,F(100001,100000))

    def test_homogeneous_geodesic_is_not_zero_raw_amplification(self):
        for k in (3,11,41):
            x=2**(k+2)-1
            z=x;Q=F(1)
            for j in range(k):
                a,y=odd_arrow(z);self.assertEqual(a,1)
                self.assertEqual(Q*(z+1),Q*F(2,3)*(y+1))
                Q*=F(2,3);z=y
            self.assertGreater(F(z,x),F(3,2)**k-F(1,x))

    def test_real_recharge_and_moving_source_control(self):
        T=curvature_trace(RECHARGE,133);L=T["links"][-1]
        self.assertEqual(L["clocks"],(125,133))
        self.assertEqual((L["branch_gain"],L["reserve_gain"],L["frame_gain"]),
                         (F(6561,16384),F(9),F(59049,16384)))
        self.assertEqual(L["depths"],((1,7),(1,5)))
        self.assertGreater(L["primitive_gain"],F(18,5))
        self.assertLess(abs(L["normalized_gain"]-1),F(1,10**32))
        self.assertEqual(log_argument(L["args"],PRIMITIVE),L["primitive_gain"])
        self.assertEqual(log_argument(L["args"],RESERVE),L["reserve_gain"])
        # Removing the local reserve reverses the growth classification.
        self.assertLess(L["normalized_gain"]*L["branch_gain"],1)
        for k in (2**10,2**20,2**80):
            a=moving_alias(RECHARGE,133,k);U=curvature_trace(RECHARGE+a["shift"],133)
            V=U["links"][-1]
            self.assertEqual((V["frame_gain"],V["reserve_gain"]),(L["frame_gain"],L["reserve_gain"]))
            self.assertGreater(V["primitive_gain"],F(18,5))
            self.assertLess(abs(V["normalized_gain"]-1),abs(L["normalized_gain"]-1))
            self.assertLess(V["pole_log_cap"]+V["port_log_cap"],L["pole_log_cap"]+L["port_log_cap"])

    def test_tensor_transport_and_dual_pressure(self):
        T=curvature_trace(RETREAT,109);A=tuple(L["args"] for L in T["links"])
        w=tuple(L["native"]["renewal"]["quantum"] for L in T["links"])
        M=stress(tuple(momentum(a) for a in A),w)
        J=((1,0,2,0,0),(0,1,0,0,0),(0,0,1,0,0),(0,0,0,1,0),(0,0,0,0,1))
        N=stress(tuple(momentum(a,J) for a in A),w)
        self.assertEqual(N,transport_tensor(M,J))
        e=(1,1,-3,1,0)
        self.assertEqual(pressure(N,e),pressure(M,PRIMITIVE))
        self.assertNotEqual(pressure(N,PRIMITIVE),pressure(M,PRIMITIVE))
        # Exact product certificate independent of formal log polynomial.
        for a,L in zip(A,T["links"]):
            self.assertEqual(log_argument(a,PRIMITIVE),L["native"]["renewal"]["primitive_ratio"])
            self.assertEqual(log_argument(a,FRAME),L["branch_gain"]*L["reserve_gain"])

    def test_log_intervals(self):
        for a in (F(1,197),F(1,2),F(1),F(2),F(5,3),F(59049,16384)):
            lo,hi=log_interval(a,12);l,h=log_interval(1/a,12)
            self.assertLessEqual(lo,-l);self.assertGreaterEqual(hi,-h)
            self.assertEqual(lo<=0,a<=1)
            self.assertLess(hi-lo,F(1,10**10))
        l,h=log_interval(F(59049,16384),16)
        self.assertGreater(l,1);self.assertLess(h,2)

    def test_fixed_origin_budgets_and_tail(self):
        T=curvature_trace(RETREAT,109)
        W=work_window(T,0,109)
        self.assertEqual(W["retreat_cost"],24576)
        self.assertLessEqual(W["retreat_cost"],W["first_primitive"]*W["positive_primitive_product"]*W["error_product"])
        self.assertLessEqual(W["retreat_cost"],W["first_primitive"]*W["positive_frame_product"]*W["error_product"])
        self.assertLessEqual(W["positive_primitive_product"],W["positive_expansion_product"]*W["positive_reserve_release_product"]*W["error_product"])
        self.assertTrue(work_window(T,108,109)["native"]["crossing"])
        self.assertLess(shell_moment2(100),shell_moment2(0))
        for x,n in ((RETREAT,109),(TRIPLE,10),(RECHARGE,133)):
            R=curvature_trace(x,n);Z=work_window(R,0,n)
            self.assertLessEqual(Z["source_moment"],Z["shell_moment_cap"])
            # Independent rigorous primitive pressure evaluation, no float.
            roof=F(0)
            for L,w in zip(R["links"],Z["gamma_weights"]):
                a,b=log_interval(L["primitive_gain"],10)
                roof+=w*max(a*a,b*b)
            self.assertLessEqual(roof,Z["gamma_pressure_roof"])
            self.assertLessEqual(Z["gamma_pressure_roof"],Z["gamma_tail_cap"][1])

    def test_marked_pair_direct_recompute(self):
        Z=curvature_zappa(TRIPLE,10,6)
        self.assertEqual(len(Z["events"]),90)
        reports=_marked_native(Z["native"]["native"]["native"]["native"])["reports"]
        pos=0
        for f,w in Z["weights"].items():
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for k,s in product(range(3),repeat=2):
                    val=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=F(0)
                    for i,j in product(range(10),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b]/abs(i-j)**s
                        v=w[i+1][a]*w[j+1][b]/abs(i-j)**s
                        I=int(val(i)==val(j));J=int(val(i+1)==val(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                    C=Z["spectra"][f][s]
                    self.assertEqual((old,new,fr),(C["before"][l][k],C["after"][l][k],C["frozen"][l][k]))
                    pos+=bool(fr)
        self.assertGreater(pos,0)


if __name__=="__main__":unittest.main()
