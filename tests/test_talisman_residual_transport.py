import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_residual_transport import *
from observational_succ.talisman_residual_transport import _marked_native

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733


def brute_gate(g):
    A,B=g["old"],g["new"];e=A["c"]+A["s"];f=B["c"]+B["s"];l=g["gamma"]["n"]
    a=B["offset"]["letter"];q=2**a*3**max(e,f-l)
    old=both=0
    for k in range(q):
        x=g["source_residue"]+g["source_period"]*k
        y=g["target_residue"]+2*g["gamma"]["H"]*k
        if x%A["modulus"]==A["residue"]:
            old+=1
            if y%B["modulus"]==B["residue"]:both+=1
    return F(both,q),F(both,old)


class ResidualTransport(unittest.TestCase):
    def test_cocycle_actual_signed_second_resonance(self):
        t=transport_trace(TRIPLE,10);bs=t["blocks"]
        self.assertEqual([(b["i"],b["j"]) for b in bs],[(2,6),(6,9)])
        self.assertEqual(bs[0]["normalized_after"],bs[1]["normalized_before"])
        r=transport_trace(RETREAT,109);b=r["blocks"][-1]
        self.assertEqual((b["i"],b["j"],b["old_frontier"],b["new_frontier"]),(106,108,104,103))
        self.assertEqual(b["mode"],"second_resonance")
        self.assertLess(b["signed_carry"],0)
        self.assertEqual(b["additional_clocks"],(103,))
        self.assertEqual(b["primitive_price"],r["native"]["native"]["native"]["rows"][103]["admittance"])
        self.assertTrue(r["distinct_primitive_price"])
        root=transport_trace(1,16)
        self.assertEqual(root["blocks"],())
        self.assertTrue(all(not any(w) for w in root["signed_weights"]))

    def test_gate_enumeration_and_mutation(self):
        r=transport_trace(RETREAT,109);yes=no=extra=0
        for b in r["blocks"]:
            g=b["gate"];A,B=g["old"],g["new"];w=g["gamma"]["word"]
            for s,t in product(range(1,4),range(1,6)):
                def change(C,h):
                    return resonance_cylinder(C["offset"]["old_sign"],C["offset"]["letter"],h)
                G=transport_gate(change(A,s),w,change(B,t))
                self.assertEqual(brute_gate(G),(G["joint_word_density"],G["conditional_old_density"]))
                yes+=G["compatible"];no+=not G["compatible"]
                extra+=bool(G["compatible"] and G["extra_ternary"])
        self.assertTrue(yes and no and extra)

    def test_fourier_crt_poisson_and_odd_mutation(self):
        for eta,c,s in product(SIGNS,(1,2),(1,2,3)):
            C=resonance_cylinder(eta,(1 if eta==1 else 2)+3**c,s)
            rows=fibre_characters(C)["rows"]
            self.assertEqual(len({(r["beta"],r["tau"]) for r in rows}),6)
            for r in rows:
                self.assertEqual(r["exponents"],tuple(j*r["k"]%6 for j in range(6)))
        for m in (1,2,5):
            f=tuple(complex(r,-r*r) for r in range(m));h=dft(f)
            v=dft(tuple(f[r%m]/6**.5 for r in range(6*m)))
            for j,z in enumerate(v):
                G=lift_character(m,j);expected=h[G["base_frequency"]] if G["sum"] else 0
                self.assertLess(abs(z-expected),1e-12)
        C=resonance_cylinder(1,4,1);f=(1,-2,3,2j,0,4);v=fibre_injection(C,f)
        self.assertLess(max(abs(a-b) for a,b in zip(dft(v),fibre_transform(C,f))),1e-12)
        self.assertAlmostEqual(sum(abs(a)**2 for a in v),sum(abs(a)**2 for a in dft(v)),places=9)
        for values,t,e in product((f,v,(1,)*6,(0,1,0,0,0,-1)),(.4,1.,2.3),(0,1)):
            z=theta_reflection(values,t,e);self.assertLess(z["discrepancy"],1e-10)
        q=theta_reflection((0,1,0,0,0,-1),.4,1)
        self.assertGreater(abs(q["left"]),.1);self.assertGreater(abs(q["left"]+q["right"]),.2)

    def test_marked_signed_spectra_direct(self):
        T=transport_history(TRIPLE,10);Z=transport_zappa(T,6);reports=_marked_native(Z["native"])["reports"]
        self.assertTrue(any(v for row in Z["spectra"]["signed"][0]["frozen"] for v in row))
        for q,w in Z["weights"].items():
            for l,(a,b) in enumerate(product((0,1),repeat=2)):
                for k in range(3):
                    f=lambda i:reports[i] if k==2 else reports[i][k]
                    for s in range(3):
                        old=new=fr=F(0)
                        for i,j in product(range(T["n"]),repeat=2):
                            if i==j:continue
                            u=w[i][a]*w[j][b]/abs(i-j)**s
                            v=w[i+1][a]*w[j+1][b]/abs(i-j)**s
                            I=int(f(i)==f(j));J=int(f(i+1)==f(j+1))
                            old+=u*I;new+=v*J;fr+=u*(J-I)
                        L=Z["spectra"][q][s]
                        self.assertEqual((old,new,fr),(L["before"][l][k],L["after"][l][k],L["frozen"][l][k]))

if __name__=="__main__":unittest.main()
