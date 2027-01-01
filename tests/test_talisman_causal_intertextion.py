import unittest
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_causal_intertextion import (
    root_tower,selector,tower_word,precision_alias,native_tape,native_mirror,
    grid_rank,sampled_limit,singular_pair,
)
from observational_succ.talisman_causal_machine import gamma_word,cylinder
from observational_succ.talisman_entanglement import odd_arrow,decode_address
from observational_succ.talisman_chebyshev_discrimination import cosine_equal,inverse_fibre

class CausalIntertextion(unittest.TestCase):
    def test_exact_branch_selector_and_root_tower(self):
        for x in range(1,1024,2):
            a,y=odd_arrow(x)
            for k in range(1,10):
                self.assertEqual(selector(x,k),a if a<k else None)
            z=root_tower(x,15,8)
            self.assertEqual(z[-1]["residue"],x%(15*256))
        with self.assertRaises(ValueError):selector(2,3)

    def test_all_finite_words_and_paid_root_lookahead(self):
        for w in product((1,2,3),repeat=4):
            G=gamma_word(w);x=cylinder(G)["residue"]
            for m,k in ((3,1),(5,2),(15,3)):
                a=tower_word(x,w,m,k)
                self.assertEqual(a["gamma"],G)
                self.assertEqual(len(a["source"]),k+G["A"]+1)
                if k>1:
                    b=precision_alias(w,m,k)
                    self.assertNotEqual(b["left"][-1]%b["target_modulus"],b["right"][-1]%b["target_modulus"])

    def test_moving_frame_and_bipolar_rail(self):
        for x in range(1,256,2):
            r=native_tape(x,8,15,2)
            self.assertEqual(len(r["rows"]),8)
            for i,z in enumerate(r["rows"]):
                self.assertEqual(decode_address(z["mark"]),(48,x,i))
                a=z["a"];c=z["chirality"]
                self.assertEqual(c["orientation"],(-1)**a)
                self.assertEqual(c["moving_ternary"],F(c["scale_before"],3))
                self.assertEqual(z["centered"]["1"]["twist"]==0,a==1)
                self.assertEqual(z["centered"]["-1"]["twist"]==0,a==2)
        forms={native_tape(x,1,5)["rows"][0]["chirality"]["form"] for x in (1,3,9,13,69)}
        self.assertEqual(forms,{"S","A","V","D+","D-"})
        self.assertEqual(native_tape(1,1,5)["rows"][0]["centered"]["1"]["twist"],F(2,5))

    def test_mixed_projection_and_raw_twist_nulls(self):
        # Actual x=11 and x=41 have the same fixed circle report mod 5,
        # but a different branch and different destination.
        x,y=11,41
        a,b=native_tape(x,1,5),native_tape(y,1,5)
        self.assertEqual(a["rows"][0]["source"]["phase"],b["rows"][0]["source"]["phase"])
        self.assertNotEqual(a["target"]%5,b["target"]%5)
        # Native D raw twist may be invisible on a finite root grid.
        z=native_tape(13,1,3)["rows"][0]
        self.assertEqual(z["centered"]["1"]["twist"],2)
        self.assertEqual(z["centered"]["1"]["twist"]%1,0)
        self.assertNotEqual(z["centered"]["1"]["twist"],0)
        for n in range(1,5):
            r=inverse_fibre(F(1,7),F(1,5),3**n)
            self.assertEqual(r["count"],2*3**n)

    def test_native_mirror_rank_and_carry_null(self):
        for m,w in product((5,7,11,25,35),((1,),(2,),(3,),(4,),(1,2),(2,1),(1,1,2),(2,1,1))):
            z=grid_rank(w,m)
            v=[native_mirror(w,m,h=h) for h in range(1,(m+1)//2)]
            self.assertEqual(sum(r["sheet"]["split"] for r in v),((m-1)//2 if z["gcd"]!=m else 0))
            # Harmonic rank varies MODE on a unit mirror pair, not the number of split POINT pairs.
            a=v[0]
            self.assertEqual(sum(not cosine_equal(h*a["left_target"]["raw"],h*a["right_target"]["raw"])
                                 for h in range(1,(m+1)//2)),z["rank"])
        # C_(1,2)=5, so this paid two-step fold descends on modulus 5.
        self.assertEqual(grid_rank((1,2),5)["rank"],0)
        self.assertEqual(grid_rank((1,),5)["rank"],2)
        z=native_mirror((1,),5)
        self.assertTrue(z["sheet"]["split"])
        self.assertNotEqual(z["left"][0],z["right"][0])
        self.assertEqual(odd_arrow(z["left"][0])[0],odd_arrow(z["right"][0])[0])

    def test_full_grid_approximation(self):
        for w,m,lam in product(((1,2),(3,4),(2,1,1)),(5,25,125),(F(2,7),F(0),F(-1,3))):
            z=sampled_limit(w,lam,m)
            self.assertEqual(len(z["rows"]),m)
            self.assertEqual({r["source"]["phase"] for r in z["rows"]},{F(j,m) for j in range(m)})
            self.assertLessEqual(abs(z["eta"]-lam),F(1,m))

    def test_singular_boundary_actual_sources(self):
        for k in range(2,66,2):
            a=singular_pair(k)
            self.assertIsNone(a["paid_selector"])
            self.assertEqual(a["recovered_selector"],k)
            self.assertNotEqual(a["left"][1]%4,a["right"][1]%4)
        for k in range(4,65,4):
            a=singular_pair(k,5)
            self.assertEqual(a["odd_residue"],0)
            self.assertEqual(a["left"][0]%5,a["right"][0]%5)

if __name__=="__main__":unittest.main()
