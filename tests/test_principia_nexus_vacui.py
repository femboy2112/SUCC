import unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from math import gcd
from collections import Counter

P0=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_nexus_vacui/probe.py"
SPEC=spec_from_file_location("nexus",P0); P=module_from_spec(SPEC); SPEC.loader.exec_module(P)

class Nexus(unittest.TestCase):
    def test_dyadic_retained_branch_injective(self):
        for q in (1,2,4,8,16,64):
            for w in (-17,0,11):
                out=[(16*d+w)%(16*q) for d in range(q)]
                self.assertEqual(len(set(out)),q)
                self.assertTrue(all((y-w)%16==0 for y in out))
                self.assertEqual([(y-w)//16%q for y in out],list(range(q)))
    def test_chontraction_and_inverse(self):
        # Unnormalised index certificate; normalized contraction factor 1/q.
        q=7; U=lambda x:(16*x-2)%q;V=lambda x:(16*x+7)%q
        contracted=[(x,V(y)) for x in range(q) for y in range(q) if y==U(x)]
        self.assertEqual(contracted,[(x,V(U(x))) for x in range(q)])
        self.assertEqual([(x,y) for x,y in contracted],[(x,V(U(x))) for x in range(q)])
        self.assertTrue(all((u+2)*pow(16,-1,q)%q==x for x,u in [(x,U(x)) for x in range(q)]))
    def test_crt_factorization(self):
        for x in range(35):
            y=(16*x-8)%35
            self.assertEqual((y%5,y%7),((16*(x%5)-8)%5,(16*(x%7)-8)%7))
    def test_nested_schmidt_from_full_sparse_amplitudes(self):
        # Independently calculate coarse reduced Gram from full Choi support.
        q,m,w=7,7,-3
        hits=Counter()
        for x in range(q*m):
            y=(16*x+w)%(q*m); d,k=x%q,x//q; e,l=y%q,y//q
            hits[(d,e,k,l)]+=1
        fine=[{(k,l) for a,e,k,l in hits if a==d} for d in range(q)]
        purity=sum(F(len(a&b),q*m)**2 for a in fine for b in fine)
        self.assertEqual(purity,F(P.nested(q,m,w)["purity"]))
        self.assertLess(purity,1)
    def test_section_coprime_negative_control(self):
        self.assertTrue(P.nested(7,11,-9)["constant_sections"])
    def test_section_non_growth_negative_control(self):
        r=P.prime_lift(1093,1,9)
        self.assertFalse(r["grows"])
        self.assertTrue(r["constant_sections"])
    def test_section_rigidity_signed_w(self):
        for w in (-31,0,2,15):
            r=P.prime_lift(17,1,w)
            self.assertTrue(r["grows"])
            self.assertFalse(r["constant_sections"])
    def test_thinned_tower(self):
        r=[P.prime_lift(7,a,4) for a in (1,2,3)]
        self.assertTrue(all(not v["constant_sections"] for v in r))
        self.assertGreater(F(r[0]["thin_nonzero"],7),F(r[-1]["thin_nonzero"],343))
        self.assertTrue(all(v["thin_nonzero"]<=v["cycle_count"] for v in r))
    def test_digit_limit_four_bits(self):
        # q chosen larger than b; actual fixed w, m>16. Near uniform.
        q=17**2; r=P.nested(q,19,-3)
        self.assertLessEqual(len(r["spectrum"]),17)
        self.assertTrue(all(v<=q//16+1 for v in r["spectrum"].values()))
    def test_history_schmidt_and_cells(self):
        r=P.history_receipt(1,64,13)
        self.assertEqual(r["schmidt_counts"],[1]*12+[2])
        self.assertEqual(F(r["purity"]),F(4,49))
        self.assertEqual(len(r["heralded_pairs"]),45)
        self.assertTrue(all(F(x["linear_entropy"])>0 for x in r["heralded_pairs"]))
    def test_heralded_matrix_purity_independent_control(self):
        # Coincident three-stage clocks still entangle when the common
        # orthogonal history is coherently projected, not when traced.
        st=[(0,0),(1,1),(2,2)]
        r=P.pair_herald(st,0,1)
        self.assertEqual(r["matrix"],[[1,0,0],[0,1,0],[0,0,1]])
        self.assertEqual(F(r["success"]),F(1,3))
        self.assertEqual(F(r["purity"]),F(1,3))
    def test_heralded_staggered(self):
        r=P.pair_herald([(0,0),(0,1),(1,1),(1,2),(2,2)],0,1)
        self.assertGreater(F(r["linear_entropy"]),0)
        self.assertGreater(r["corner_minor"],0)
    def test_unentangled_control_empty_or_constant_label(self):
        vectors=[()]*4
        self.assertEqual(P.gram_hist(vectors),([4],F(1)))
        M=[[2,1,1],[0,0,0],[0,0,0]]
        Z=sum(x*x for row in M for x in row)
        G=[[sum(M[a][c]*M[b][c] for c in range(3)) for b in range(3)] for a in range(3)]
        self.assertEqual(F(sum(x*x for row in G for x in row),Z**2),1)
    def test_cell_projection_phase_blind(self):
        T=4; a=[1,1,-1,-1]; b=[1,1,1,1]
        self.assertNotEqual(sum(a),sum(b))
        self.assertEqual(P.gram_hist([(0,),(0,),(1,),(1,)]),([2,2],F(1,2)))
        # Two same-marginal states: coherence gives off-diagonal witness.
        lam=[F(1,2),F(1,2)]
        self.assertEqual(sum(x*x for x in lam),F(1,2))
        self.assertEqual(max(lam),F(1,2))
    def test_fresh_curvature_generates_exact_subgroup(self):
        r=P.history_receipt(2,122,17)
        v=r["joint_curvature"]
        self.assertEqual(gcd(int(v["Q"]),*map(int,v["delta"])),r["old_q"])
        self.assertTrue(all(v["per_prime_nonzero_loops"].values()))
    def test_history_holdout(self):
        r=P.history_receipt(3,200,16)
        self.assertTrue(r["heralded_pairs"])
        self.assertTrue(all(F(p["purity"])<1 for p in r["heralded_pairs"]))
    def test_partition_path_quotient(self):
        r=P.history_receipt(1,495,12)
        self.assertEqual(len(set(r["path_coordinates"])),len(r["schmidt_counts"]))
    def test_wrong_origin_choi_discrimination(self):
        r=P.wrong_origin()
        self.assertTrue(r["fresh_spectra_preserved"])
        self.assertEqual(r["choi_overlaps"].count(0),13)
    def test_propagation_exact(self):
        n=P.AP.Native(1,71)
        r=P.propagation_receipt(n.w[64:70],7)
        self.assertEqual(r["T"],7)
        self.assertEqual(F(r["gap_lower_with_seed_pin"]),F(1,196))
    def test_maximal_choi_refinement_overlap_square(self):
        # Count matching pairs in embedded coarse state vs fine Choi.
        q,r=7,49; w=2
        matches=sum((16*x+w)%r%q==(16*(x%q)+w)%q for x in range(r))
        self.assertEqual(matches,r)
        self.assertEqual(F(matches*matches*q,r**3),F(q,r))
    def test_birth_geometry_resistance(self):
        h=P.history_receipt(1,64,13)
        g=P.geometry_receipt(h)
        self.assertEqual(len(g["pair_resistances"]),78)
        self.assertEqual(sum(g["edge_resistances"]),20)
        self.assertGreater(F(g["gap_lower"]),0)
    def test_birth_geometry_steps_not_number_of_cells(self):
        g=P.geometry_receipt({"path_coordinates":[0,0,3,4,4],"T":5})
        self.assertEqual(g["weights"],["2/5","1/5","2/5"])
        self.assertEqual(g["edge_resistances"],[3,1])
        self.assertEqual(g["pair_resistances"],[[0,1,"3"],[0,2,"4"],[1,2,"1"]])
