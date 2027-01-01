import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_ternary_dissipation import *
from observational_succ.talisman_residual_transport import _marked_native

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733
RECHARGE=1019891130781558844585109780060143145404810420035


class TernaryDissipation(unittest.TestCase):
    def test_six_cells_and_exact_depth_lift(self):
        table={1:F(1,21),2:F(1,21),4:F(4,21),5:F(16,21),7:F(16,21),8:F(4,21)}
        for y in range(-47,48,2):
            if y%3==0:
                self.assertEqual(grounding(y)["ground_mass"],1);continue
            self.assertEqual(grounding(y)["ground_mass"],table[y%9])
            for d in range(1,5):
                A=depth_address(y,d);M=3**d
                # Independent direct enumeration of finite CRT aperture.
                a0=1 if y%3==2 else 2
                hits=[k for k in range(M) if (2**(a0+2*k)*y-1)%(3**(d+1))==0]
                self.assertEqual(hits,[A["residue"]])
                self.assertEqual(address_mass(A),sum((inverse_atom(y,k)["weight"] for k in hits),F(0))/(1-F(1,4**M)))
            self.assertEqual(inverse_atom(y,1)["state"],4*inverse_atom(y,0)["state"]+1)
        for y in (-15,-3,3,21):
            with self.assertRaises(ValueError):inverse_atom(y,0)
        self.assertEqual(inverse_atom(1,2)["state"],21)

    def test_deep_ground_period_and_zero(self):
        for h,k in product(range(2,8),(1,5,7)):
            for sig in SIGNS:
                y=2*k*3**h-sig
                if y%2==0:continue
                R=reserve_ground(y);d=R["depth"];M=3**(d-1);A=R["address"]
                self.assertEqual(A["period"],M)
                self.assertEqual(A["residue"],M-1 if sig==-1 else (M-1)//2)
                # Closed forms only materialized at deliberately small depth.
                if M<=243:
                    expected=F(3 if sig==-1 else 3*2**(M-1),4**M-1)
                    self.assertEqual(address_mass(A),expected)
        self.assertTrue(reserve_ground(1)["zero"])
        self.assertTrue(reserve_ground(-1)["zero"])

    def test_finite_tree_conservation_and_mutation(self):
        for y,w,d in product((1,5,7,21,-1,-5),(2,3,5),(0,1,3)):
            T=finite_route(y,w,d,F(17,19))
            self.assertEqual(T["grounded"]+T["frontier_charge"]+T["unexpanded_charge"],F(17,19))
            self.assertLessEqual(T["frontier_charge"],T["ideal_survival_cap"])
            self.assertTrue(all(r["state"]%3==0 for r in T["ground"]))
            if T["tails"]:
                self.assertNotEqual(T["grounded"]+T["frontier_charge"],F(17,19))
            for E in T["edges"]:
                B=E["native"]
                self.assertEqual(3*B["state"]+1,2**B["letter"]*B["root"])
        T=finite_route(5,8,1)
        self.assertLessEqual(T["grounded"],F(16,21))
        self.assertLessEqual(F(16,21)-T["grounded"],T["unexpanded_charge"])

    def test_paid_gamma_pullback_and_reference_stop(self):
        for x,n in ((1,8),(3,8),(837799,70),(TRIPLE,10),(RETREAT,109)):
            T=dissipation_trace(x,n);Q=F(1);W=F(x)
            states=[x];letters=[];scales=[Q]
            for p in T["packets"]:
                y=states[-1];z=3*y+1;a=(z&-z).bit_length()-1;v=z>>a
                self.assertEqual((p["source"],p["root"],p["letter"],p["charge"]),(y,v,a,Q/3))
                W+=Q/3;Q*=F(2**a,3);scales.append(Q)
                states.append(v);letters.append(a)
                self.assertEqual(Q*v,W)
            self.assertEqual(T["source_charge"],W-x)
            for t,pair in enumerate(T["shadows"]):
                for S in pair:
                    z=-S["sign"];weight=F(1)
                    for r in S["rows"]:
                        s=r["clock"]
                        self.assertEqual((r["reference"],r["actual"],r["price"]),(z,states[s],weight))
                        self.assertEqual(weight,scales[s]/scales[t]*F(1,2**sum(a%2 for a in letters[s:t])))
                        if s>S["stop_clock"]:
                            a=letters[s-1];z0=2**a*z-1
                            self.assertEqual(z0%3,0)
                            z=z0//3;weight*=F(3,2**(a+(a%2)))
                    if S["stop_clock"]:
                        a=letters[S["stop_clock"]-1]
                        self.assertNotEqual((2**a*z-1)%3,0)
                        self.assertEqual(S["stop"],"ground" if z%3==0 else "parity_turn")
                        if z%3:self.assertNotEqual(first_letter(z)%2,a%2)

    def test_historical_reuse_bound_and_assist(self):
        for x,n in ((RECHARGE,133),(RETREAT,109),(837799,70),(1,8)):
            T=dissipation_trace(x,n);seen=set()
            for R in T["reserve"]:
                for S in R["shares"]:
                    k=(S["anchor"],S["landing"]);self.assertNotIn(k,seen);seen.add(k)
            for A in T["anchors"]:
                self.assertLessEqual(A["reserve_exposure"],A["packet_exposure"])
                self.assertLessEqual(A["packet_exposure"],A["packet_cap"])
                self.assertLessEqual(A["reference_exposure"],A["reference_cap"])
            self.assertLessEqual(T["distinct_reserve_exposure"],T["distinct_anchor_price"])
            self.assertLessEqual(T["distinct_anchor_price"],T["distinct_anchor_charge_cap"])
            if T["distinct_anchor_end"]>=0:
                Z=anchor_window(T,T["distinct_anchor_end"]//2,T["distinct_anchor_end"])
                self.assertLessEqual(Z["reserve_exposure"],Z["tail_cap"])
            else:
                with self.assertRaises(ValueError):anchor_window(T,0,0)
        T=dissipation_trace(RECHARGE,133);R=T["assists"][-1]
        self.assertEqual((R["old"]["period"],R["new"]["period"]),(729,81))
        self.assertEqual((R["old"]["residue"],R["new"]["residue"]),(728,80))
        self.assertEqual(R["ternary_period_release"],9)
        self.assertGreater(R["primitive_gain"],F(18,5))
        self.assertEqual(R["reference_stops"],("parity_turn","parity_turn"))

    def test_steady_packet_counterexample(self):
        T=dissipation_trace(1,12)
        self.assertEqual(T["source_charge"],F(4,3)**12-1)
        self.assertEqual(T["distinct_source_charge"],F(1,3))
        self.assertGreater(T["post_distinct_charge"],1)
        self.assertFalse(T["anchors"])
        self.assertTrue(all(p["steady"] for p in T["packets"]))

    def test_chiral_price_mutation(self):
        T=dissipation_trace(837799,32)
        for p in T["packets"]:
            a=p["letter"]
            self.assertEqual(p["branch_price"],F(3,2**(a+a%2)))
            if a%2:
                self.assertNotEqual(p["branch_price"],F(3,2**a))
        self.assertTrue(any(p["letter"]%2 for p in T["packets"]))

    def test_zappa_split_independent_pair_sum(self):
        Z=dissipation_zappa(TRIPLE,10,6)
        reports=_marked_native(Z["native"]["native"]["native"]["native"]["native"])["reports"]
        hits=0
        for field,A in Z["spectra"].items():
            mode,k=field.split("_");w=Z["weights"][mode+"_"+k[0]];v=Z["weights"][mode+"_"+k[1]]
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for m,s in product(range(3),range(3)):
                    C=A[s];val=lambda i:reports[i] if m==2 else reports[i][m]
                    old=new=fr=F(0)
                    for i,j in product(range(10),repeat=2):
                        if i==j:continue
                        u=w[i][a]*v[j][b]/abs(i-j)**s
                        q=w[i+1][a]*v[j+1][b]/abs(i-j)**s
                        I=int(val(i)==val(j));J=int(val(i+1)==val(j+1))
                        old+=u*I;new+=q*J;fr+=u*(J-I)
                    self.assertEqual((old,new,fr),(C["before"][l][m],C["after"][l][m],C["frozen"][l][m]))
                    if k in ("gs","sg"):hits+=bool(fr)
        self.assertGreater(hits,0)

if __name__=="__main__":unittest.main()
