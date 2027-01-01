import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_primitive_conductance import *
from observational_succ.talisman_residual_transport import _marked_native
from observational_succ.talisman_ternary_dissipation import inverse_atom

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733
RECHARGE=1019891130781558844585109780060143145404810420035


class PrimitiveConductance(unittest.TestCase):
    def test_exact_local_minimum_and_sharp_toll(self):
        for eta,h,pp,r,j in product(SIGNS,range(1,4),(1,2),(1,2),(1,2,4)):
            lam=1 if eta==1 else 2;a=lam+j*3**h
            A=resonance_form(eta,h,a,pp,r)
            z=local_arrow(A,1);self.assertEqual(z["primitive_before"],A["minimum_primitive"])
            for v in (1,5,7,11):
                R=local_arrow(A,v)
                self.assertEqual(R["primitive_before"]+A["signed_offset"],A["toll_factor"]*v)
                self.assertGreaterEqual(R["toll"],47)
                self.assertGreaterEqual(R["primitive_before"],z["primitive_before"])
        T=conductance_trace(4017,3);E=T["events"][0]
        self.assertEqual((E["arrow"]["source"],E["arrow"]["target"]),(565,53))
        self.assertEqual((E["arrow"]["primitive_before"],E["arrow"]["primitive_after"],E["arrow"]["toll"]),(47,1,47))
        self.assertEqual(E["chronological_minimum"]["minimum_origin"],4017)
        self.assertEqual(E["toll_charge"],F(46,47))
        self.assertEqual(E["form"]["minimum_depletion"],46)
        self.assertGreaterEqual(E["form"]["lower_toll"],47)
        with self.assertRaises(ValueError):resonance_form(-1,2,5,1,1)
        with self.assertRaises(ValueError):local_arrow(E["form"],3)

    def test_sharp_depth_toll_on_actual_paid_words(self):
        for h,r in product(range(1,4),range(1,4)):
            A=resonance_form(-1,h,2+3**h,1,r);L=local_arrow(A,1)
            self.assertEqual(L["toll"],sharp_toll(h,r))
            origin=L["source"];k=h+r
            for j in range(k):
                origin=next(B["state"] for z in range(3) if (B:=inverse_atom(origin,z))["state"]%3 or j==k-1)
            T=conductance_trace(origin,k+1);E=T["events"][-1]
            self.assertEqual((E["clock"],E["paid_extra"],E["uncapped_extra"]),(k,r,r))
            self.assertEqual(E["arrow"]["toll"],sharp_toll(h,r))
            self.assertEqual(E["form"]["sharp_depth_toll"],sharp_toll(h,r))

    def test_chronological_minimum_independent_scan(self):
        for x,n in ((4017,3),(1041,3),(TRIPLE,10),(RETREAT,109),(RECHARGE,133)):
            T=conductance_trace(x,n)
            for E in T["events"]:
                A=E["form"];M=E["chronological_minimum"];v=M["minimum_output"]
                self.assertEqual(odd_arrow(M["minimum_arrow"]["source"]),(A["letter"],M["minimum_arrow"]["target"]))
                if v<=10000:
                    good=[]
                    for w in range(1,v+1):
                        if gcd(w,6)!=1:continue
                        z=local_arrow(A,w)["source"];G=M["gamma"]
                        q=F(G["P"]*z-G["C"],G["H"])
                        if q.denominator==1 and q>0 and int(q)%2 and int(q)%(2*G["P"])==M["origin_residue"]:good.append(w)
                    self.assertEqual(good,[v])
                self.assertLessEqual(M["minimum_origin"],x)
                if E["chronologically_saturated"]:
                    self.assertEqual((M["minimum_origin"],M["minimum_input"]),(x,E["arrow"]["primitive_before"]))
        T=conductance_trace(RECHARGE,133)
        E=T["events"][-1]
        self.assertTrue(E["chronologically_saturated"])
        self.assertEqual(E["chronological_minimum"]["minimum_input"],350484895523224982641571709397489)

    def test_inverse_charge_floor_and_scale_cancellation(self):
        for x,n in ((4017,3),(1041,3),(RECHARGE,133),(RETREAT,109),(TRIPLE,10)):
            T=conductance_trace(x,n)
            for E in T["events"]:
                A=E["form"];v=E["arrow"]["primitive_after"];K=A["toll_factor"];d=A["signed_offset"]
                for S in E["shares"]:
                    p=S["charge"];q=S["anchor_charge"];o=S["odd_letters"]
                    self.assertGreaterEqual(p,S["floor"])
                    self.assertEqual(p/q*E["arrow"]["toll"],F(3**(A["extra_depth"]+1))*F(2)**(A["new_p"]-A["old_p"]-o)*(1-F(d,K*v)))
            self.assertLessEqual(T["log_toll_roof"],T["log_toll_cap"])
            if T["distinct_anchor_end"]>=0:
                W=charged_anchor_window(T,T["distinct_anchor_end"]//2,T["distinct_anchor_end"])
                self.assertLessEqual(W["log_toll_roof"],W["log_toll_cap"])

    def test_actual_moving_origin_arbitrarily_cheap_regeneration(self):
        for k in (0,1,3,8):
            a=4+18*k;x=(55*2**a-1)//3;origin=(32*x-7)//9
            T=conductance_trace(origin,3);E=T["events"][-1];A=E["form"]
            self.assertEqual((E["clock"],A["letter"],E["arrow"]["target"]),(2,a,55))
            self.assertEqual(E["chronological_minimum"]["word"],(2,3))
            self.assertEqual(E["arrow"]["primitive_after"],1)
            self.assertEqual(E["arrow"]["primitive_before"],(55*2**a+2)//18)
            S=E["shares"][0]
            self.assertEqual(S["anchor"],0)
            self.assertEqual(S["charge"],F(1,2**(a+1)))
            self.assertEqual(S["charge"]*E["arrow"]["toll"],F(55,36)+F(1,18*2**a))
            self.assertGreaterEqual(E["arrow"]["toll"],47)

    def test_actual_gross_recharge_and_window(self):
        T=conductance_trace(RECHARGE,133);L=T["links"][-1]
        self.assertEqual(L["clocks"],(125,133))
        self.assertGreater(L["net"],F(18,5))
        self.assertGreater(L["toll"],432)
        self.assertGreater(L["gross"],1556)
        self.assertEqual(L["gross"],L["net"]*L["toll"])
        self.assertGreaterEqual(L["gross_increment"],L["positive_net_minimum_increment"])
        for x,n in ((RECHARGE,133),(TRIPLE,10),(RETREAT,109),(1,8)):
            T=conductance_trace(x,n);W=conductance_window(T,0,n)
            self.assertGreaterEqual(W["positive_gross"],W["minimum_positive_gross"])
            self.assertEqual(W["gross"],W["net"]*W["toll"])
        T=conductance_trace(RETREAT,109)
        self.assertTrue(conductance_window(T,108,109)["crossing"])
        self.assertFalse(conductance_trace(1,8)["events"])

    def test_marked_zappa_independent_pairs(self):
        Z=conductance_zappa(TRIPLE,10,6)
        reports=_marked_native(Z["native"]["native"]["native"]["native"]["native"]["native"])["reports"]
        hits=0
        for f,w in Z["weights"].items():
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for k,s in product(range(3),range(3)):
                    C=Z["spectra"][f][s];val=lambda i:reports[i] if k==2 else reports[i][k]
                    old=new=fr=F(0)
                    for i,j in product(range(10),repeat=2):
                        if i==j:continue
                        u=w[i][a]*w[j][b]/abs(i-j)**s
                        v=w[i+1][a]*w[j+1][b]/abs(i-j)**s
                        I=int(val(i)==val(j));J=int(val(i+1)==val(j+1))
                        old+=u*I;new+=v*J;fr+=u*(J-I)
                    self.assertEqual((old,new,fr),(C["before"][l][k],C["after"][l][k],C["frozen"][l][k]))
                    hits+=bool(fr)
        self.assertGreater(hits,0)

if __name__=="__main__":unittest.main()
