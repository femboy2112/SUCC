import unittest
from itertools import combinations, product
from fractions import Fraction as F
from observational_succ.talisman_discriminative_dimension import (
    live_observation, fibre_audit, late_split, ordered_coupling,
    coupling_composition, fourth_pole, rational_null_witness, sector_transition_census, native_section_seam,
)
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_entanglement import decode_address

def rank(matrix):
    A=[list(map(F,r)) for r in matrix]; i=0
    for j in range(len(A[0])):
        pivot=next((k for k in range(i,len(A)) if A[k][j]),None)
        if pivot is None: continue
        A[i],A[pivot]=A[pivot],A[i]; p=A[i][j]
        A[i]=[v/p for v in A[i]]
        for k in range(i+1,len(A)):
            p=A[k][j]; A[k]=[a-p*b for a,b in zip(A[k],A[i])]
        i+=1
        if i==len(A): break
    return i

class DiscriminativeDimension(unittest.TestCase):
    def test_fourth_native_rank_and_boundary(self):
        r=fibre_audit((3,9,13,69))
        self.assertEqual((r["coarse_rank"],r["refined_rank"],r["extra_rank"]),(3,4,1))
        self.assertEqual(rank([x["coarse"] for x in r["rows"]]),3)
        self.assertEqual(rank([x["refined"] for x in r["rows"]]),4)
        self.assertEqual(len(r["unresolved_pairs"]),1)
        self.assertEqual((live_observation(13)["rug"],live_observation(69)["rug"]),(-1,1))
        self.assertEqual(fibre_audit((3,9,13))["extra_rank"],0)
        self.assertTrue(live_observation(1)["terminal"])
        with self.assertRaises(ValueError): fibre_audit((1,3))
        for x in range(3,4096,2):
            z=live_observation(x)
            self.assertEqual(decode_address(z["mark"]),(43,x,0))
            self.assertEqual(z["y"]%3,z["orientation"]%3)

    def test_sector_dynamic_defect_full_factorial(self):
        # Every possible native one-step source/target class, with real seeds.
        z=sector_transition_census((3,5,7,9,11,13,17,29,33,45))
        self.assertEqual(len(z["transition_classes"]),10)
        self.assertEqual(rank([r["raw"]["coarse"]+r["next_vector"] for r in z["rows"]]),6)
        self.assertEqual(rank([r["signed_defect"] for r in z["rows"]]),3)
        # The one-bit virtual chirality does not close the whole sector map.
        a,b=live_observation(69),live_observation(101)
        self.assertEqual(a["refined"],b["refined"])
        from observational_succ.talisman_causal_machine import sector
        self.assertNotEqual(sector(a["y"]),sector(b["y"]))

    def test_native_section_composition_seam(self):
        z=native_section_seam()
        a=z["rows"][0]
        self.assertEqual(a["hidden_pair"],(5,13))
        self.assertEqual((a["direct"],a["compressed"]),("S","D"))
        self.assertEqual(a["seam"],(0,0,-1,1))
        self.assertEqual(z["rows"][-1]["seam"],(0,0,0,0))
        # Changing the reference makes this particular seam vanish,
        # but not the canonical counterpair 5 versus 13.
        b=native_section_seam((3,9,5,1))
        self.assertEqual(b["rows"][0]["seam"],(0,0,0,0))
        with self.assertRaises(ValueError): native_section_seam((3,9,7,1))

    def test_unbounded_refinement(self):
        for k in range(1,65):
            r=late_split(k)
            self.assertNotEqual(r["left"][-1]["sector"],r["right"][-1]["sector"])
            for side in ("left","right"):
                self.assertEqual(len({z["origin"] for z in r[side]}),1)
                self.assertEqual(decode_address(r[side][-1]["mark"]),(43,r[side][0]["x"],k))
            self.assertEqual([z["form"] for z in r["left"][:-1]],
                             [z["form"] for z in r["right"][:-1]])

    def test_semidirect_and_necessary_carry(self):
        a,b=map(ordered_coupling,((1,1,2),(2,1,1)))
        self.assertEqual(a["counts"],b["counts"])
        self.assertEqual(a["slope"],b["slope"])
        self.assertEqual(a["coupling"]-b["coupling"],F(-10,16))
        for w in product((1,2,3,4),repeat=4):
            for k in range(5): coupling_composition(w[:k],w[k:])
        # Counts and C alone do not recover discharge exponents.
        a,b=map(ordered_coupling,((3,),(5,)))
        self.assertEqual((a["counts"],a["gamma"]["C"]),(b["counts"],b["gamma"]["C"]))
        self.assertNotEqual(a["slope"],b["slope"])

    def test_four_exact_taps_and_gamma(self):
        for clocks in combinations(range(1,9),4):
            for j in range(4):
                z=fourth_pole(clocks,j)
                self.assertEqual(rank(z["matrix"]),4)
                self.assertEqual(sum(v!=0 for v in z["responses"]),1)
                self.assertEqual(z["residual"],z["responses"][j])
                for row in z["raw"]:
                    self.assertEqual(row["numerator"],z["conductor"]*row["state"])
        self.assertEqual(rank([signed_taps(n) for n in (1,2,3)]),3)
        with self.assertRaises(ValueError): fourth_pole((1,2,2,4))
        with self.assertRaises(ValueError): fourth_pole((0,2,3,4))

    def test_mutations_and_holdouts(self):
        for train in combinations(range(1,10),3):
            d=rational_null_witness(train)
            for n in range(1,13):
                z=sum((a*b for a,b in zip(d,signed_taps(n))),F(0))
                self.assertEqual(z==0,n in train)
            # three-component lane model cannot hide missing lane on four ticks
            q=fourth_pole(tuple(sorted(train+(13,))))
            self.assertNotEqual(q["residual"],0)
            self.assertEqual(sum(q["weights"][i]*sum(q["matrix"][i][:3])
                                 for i in range(4)),0)

if __name__=="__main__": unittest.main()
