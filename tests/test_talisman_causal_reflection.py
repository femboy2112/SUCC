import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_causal_reflection import *
from observational_succ.talisman_residual_transport import theta_reflection

TRIPLE=133554870028580552267027101660698150873
RETREAT=268932414164392776572772172233326412733


def brute_parity(A,d):
    m,n=d*A["L"],d*A["M"]
    U=[[F(0)]*m for _ in range(n)]
    for q in range(d):
        x,y=rank_value(A,q);U[y%n][x%m]=F(1)
    H=tuple(tuple(sum((U[j][k]+(-1)**h*U[j][-k]+(-1)**e*U[-j][k]+(-1)**(e+h)*U[-j][-k])**2/16
                      for j,k in product(range(n),range(m))) for h in (0,1)) for e in (0,1))
    C=sum((U[-j][k]-U[j][-k])**2 for j,k in product(range(n),range(m)))
    return H,C


class CausalReflection(unittest.TestCase):
    def test_exact_actual_carry_head_poles_and_join(self):
        T=reflect_trace(TRIPLE,10);B=reflect_trace(RETREAT,109);L=B["links"][-1]
        A=L["gate"]["pair"];self.assertEqual((A["a"],A["L"],A["b"],A["M"]),(768,1179648,0,2592))
        self.assertEqual(A["delta"],-768);self.assertEqual(rank_value(A,0),(768,0))
        self.assertEqual(L["gate"]["source_integer"][0],2261)
        self.assertEqual(L["gate"]["target_integer"][0],5)
        self.assertEqual(L["head"]["source_zero_rank"],None);self.assertEqual(L["head"]["target_zero_rank"],0)
        self.assertEqual(L["head"]["count"],1)
        self.assertEqual(tuple(p["res_zero"] for p in L["unit_poles"]),(0,-1))
        self.assertEqual(tuple(p["res_zero"] for p in L["actual_poles"]),(0,0))
        self.assertEqual(L["cell"],2)
        self.assertFalse(L["actual_in_head"])
        self.assertEqual(L["relative_shift"],F(-768,L["native"]["old_residual"]))
        self.assertLessEqual(B["distinct_relative_variation"],B["uniform_relative_cap"])
        self.assertEqual(T["relative_gain"],T["links"][-1]["native"]["normalized_after"]/T["links"][0]["native"]["normalized_before"])
        self.assertEqual(L["parity"]["commutator_hs_squared"],12)
        J=T["joins"][0]["join"]
        for s,e in product((2,3),(0,1)):
            Q=shift_composition(J["first"],J["second"],s,e,7)
            self.assertEqual(len(Q["orders"]),8)
        self.assertEqual((J["first_rank_image_size"],J["second_rank_image_size"]),(3,2))
        self.assertTrue(J["compatible"])
        self.assertEqual(join_pairs(affine_pair(0,1,0,2),affine_pair(1,2,0,1))["compatible"],False)
        self.assertFalse(reflect_trace(1,16)["links"])

    def test_exact_four_parity_blocks_and_mutation(self):
        yes=no=0
        for a,L,b,M in product(range(-1,3),range(1,4),range(-1,3),range(1,4)):
            A=affine_pair(a,L,b,M);C=parity_certificate(A,3);H,c=brute_parity(A,3)
            self.assertEqual(H,C["sector_hs_squared"]);self.assertEqual(c,C["commutator_hs_squared"])
            yes+=C["commutes"];no+=not C["commutes"]
        self.assertTrue(yes and no)
        A=affine_pair(0,2,0,3);B=affine_pair(0,2,3,3)
        self.assertTrue(parity_certificate(A)["commutes"])
        self.assertFalse(parity_certificate(B)["commutes"])

    def test_completed_fourier_dual_independent_matrix(self):
        for A,d in ((affine_pair(1,2,-1,3),6),(affine_pair(0,2,0,3),3),
                    (affine_pair(-3,3,5,2),6)):
            m,n=A["L"]*d,A["M"]*d
            for k in range(m):
                f=tuple(int(j==k) for j in range(m))
                g=reflector(rank_apply(A,reflector(f),d=d))
                direct=tuple(kernel_value(completed_kernel(A,j,k,d)) for j in range(n))
                self.assertLess(max(abs(x-y) for x,y in zip(g,direct)),1e-12)
                self.assertLess(max(abs(x-y) for x,y in zip(reflector(reflector(f)),f)),1e-12)
            w=tuple(complex(q,1-q) for q in range(d));v=rank_injection(A,w,"source")
            self.assertEqual(rank_apply(A,v,d=d),rank_injection(A,w,"target"))
            self.assertEqual(rank_apply(A,rank_apply(A,v,d=d),adjoint=True,d=d),v)
            for values,e in product((v,rank_injection(A,w,"target")),(0,1)):
                self.assertLess(theta_reflection(values,.7,e)["discrepancy"],1e-10)
        A=affine_pair(1,2,-1,3);K=completed_kernel(A,1,1,6)
        mutated=dict(K,terms=tuple(dict(t,turn=0) for t in K["terms"]))
        self.assertGreater(abs(kernel_value(K)-kernel_value(mutated)),1e-3)

    def test_exact_signed_mellin_shift_head_and_mutation(self):
        T=reflect_trace(RETREAT,109);A=T["links"][-1]["gate"]["pair"]
        cases=(A,affine_pair(1,3,-2,5),affine_pair(0,2,0,3),affine_pair(-1,2,4,3))
        for P,e,s in product(cases,(0,1),(2,3)):
            Q=finite_mellin_probe(P,(1,-2,3,0,1,-1),s,e,-8,8,8)
            self.assertLessEqual(abs(Q["error"]),Q["bound"])
            self.assertEqual(shift_term(P,1,s,e)["parity"],1-e)
        Q=finite_mellin_probe(cases[1],(1,)*6,2,0,-8,8,10)
        self.assertGreater(abs(Q["target"]-Q["estimate"]+Q["target_head"]),Q["bound"])
        with self.assertRaises(AssertionError):
            finite_mellin_probe(dict(A,delta=-A["delta"]),(1,)*6,2,0,-4,4,6)

    def test_marked_zappa_preserves_both_chronologies(self):
        Z=reflect_zappa(TRIPLE,10,6);self.assertEqual(Z["spectra"],Z["native"]["spectra"])
        self.assertEqual(len(Z["events"]),90);nonzero=0
        for r in Z["events"]:
            for k in ("before","after"):
                for name,w in r[k]["tensor_cell_weights"].items():
                    self.assertEqual(w,r["native"]["weights"][name][k+"_weight"])
                    if any(w):
                        self.assertIsNotNone(r[k]["rank_cell_pair"]);nonzero+=1
        self.assertGreater(nonzero,0)

if __name__=="__main__":unittest.main()
