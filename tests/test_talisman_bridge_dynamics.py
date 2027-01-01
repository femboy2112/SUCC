import unittest
from itertools import product
from fractions import Fraction as F
from collections import Counter

from observational_succ.talisman_bridge_dynamics import *
from observational_succ.talisman_carry_coherence import markov_joint, transition, bits
from observational_succ.talisman_ehhs import bridge, layout, encoded_rows, direct_weighted_blocks, brute_purity
from observational_succ.talisman_perfect_bridge import eisenstein_deck


class Dynamics(unittest.TestCase):
    def test_gap_motion_and_cut_edits(self):
        # independent four-state joint propagation; all short insertions
        for g in range(1,8):
            z=gap_motion(g)
            P=markov_joint(g+1,(g+1,))
            self.assertEqual(z["after"]["purity"],sum(v*v for v in P.values()))
            self.assertGreater(z["entropy2_log_argument"],1)
        for a,b in product(range(1,4),repeat=2):
            P=markov_joint(a+b,(a,a+b))
            self.assertEqual(split_gap(a,b)["entropy2_log_argument"],
                             gap(a+b)["purity"]/sum(v*v for v in P.values()))
        # Complete cut schedules on one reference and all single-bit edits.
        for ell in range(1,7):
            for z in product((0,1),repeat=ell):
                R={i for i,b in enumerate(z) if b}
                for i in range(ell):
                    S=R^{i};a=cut_motion(ell,R,ell,S);b=cut_motion(ell,S,ell,R)
                    self.assertEqual(a["entropy2_log_argument"]*b["entropy2_log_argument"],1)
                for b in (0,1):
                    S=R|({ell} if b else set())
                    T=cut_motion(ell,R,ell+1,S)
                    self.assertEqual(T["entropy2_log_argument"],
                        temporal_spectrum(ell,R)["purity"]/temporal_spectrum(ell+1,S)["purity"])
        with self.assertRaises(ValueError):gap(0)

    def test_fresh_gamma_birth_sections(self):
        for ell in (3,4):
            t=gamma_birth_flow(ell,include_rows=True)
            self.assertEqual(len(t["rows"]),9**ell)
            self.assertEqual(len({r["mark"] for r in t["rows"]}),9**ell)
            for r in t["rows"]:
                self.assertEqual((r["inverse_phase"]+r["source_phase"])%1,0)
        # Phase-free projection has no authority over signed phase spectra.
        self.assertNotEqual(bridge(4,range(2))["weights"],bridge(4,range(2),1)["weights"])

    def test_reversible_marked_updates(self):
        for A,B in product(product(range(2),repeat=4),repeat=2):
            old=dict(enumerate(A));new=dict(enumerate(B));clocks={i:i for i in old}
            t=report_motion(old,new,2,clocks,excluded=((0,1),(1,0)))
            # Independent basis amplitude grouping of (old,delta), (new,delta).
            D=t["message_alphabet"];z=tuple((a,D[j]) for _,_,a,b,_,_,j in t["rail"])
            self.assertEqual(t["rank_trace"][1],len(set(z)))
            self.assertEqual(t["rank_trace"][2],len({((a+d)%2,d) for a,d in z}))
            self.assertEqual(t["rank_trace"][-1],len(set(B)))
            self.assertEqual(t["entropy2_log_argument"],F(sum(A.count(a) for a in A),sum(B.count(b) for b in B)))
            self.assertEqual(time_dirichlet(t),t["signed_current"])
            self.assertEqual(time_dirichlet(t,remaining=True),t["remaining_current"])
            for j in range(len(D)):
                for a in range(2):
                    self.assertEqual(((a+D[j])%2-D[j])%2,a)
        # Same old and increment marginals, different next purity.
        x=dict(enumerate((0,0,1,1)));clocks=dict(enumerate(range(4)))
        A=report_motion(x,dict(enumerate((0,0,0,0))),2,clocks)
        B=report_motion(x,dict(enumerate((0,1,1,0))),2,clocks)
        self.assertEqual(Counter(r[5] for r in A["rail"]),Counter(r[5] for r in B["rail"]))
        self.assertNotEqual(A["purities"][1],B["purities"][1])
        with self.assertRaises(ValueError):report_motion({0:0},{1:0},2,{0:0})

    def test_native_charts_and_full_scope(self):
        for m in (5,6):
            G=gamma_motion(m)
            for name,c in G["charts"].items():
                self.assertEqual(sum(len(x["source"]["carries"])+1 for x in c["cells"]),G["atlas"].raw.B)
                for t in c["cells"]:
                    D=t["motion"]
                    self.assertEqual(time_dirichlet(D),D["signed_current"])
                    self.assertEqual(time_dirichlet(D,remaining=True),D["remaining_current"])
                    self.assertEqual(D["entropy2_log_argument"],D["purities"][0]/D["purities"][1])
                for a,b in zip(c["refinement"],c["refinement"][1:]):
                    self.assertEqual(b["entropy2_log_argument"],a["purity"]/b["purity"])
        for x in (1,3,27,703,10087):
            for depth in (2,3):
                p=pp_motion(x,96,depth)
                self.assertEqual(len(p["rows"]),len(p["source"]["tape"]["edges"]))
                if p["motion"]:
                    D=p["motion"];self.assertEqual(time_dirichlet(D),D["signed_current"])
                    self.assertEqual(D["n"],len(p["rows"]))

    def test_geometry_motion_exact_amplitudes(self):
        L=R=STAR;B=layout(L,R)["boundary"];p=bridge(3,(0,))["weights"];q=gap(2)["factors"]
        p1=tuple(x*y for x in q for y in q)
        D=eisenstein_deck(2);pad=chronological_pad(2)
        old=encoded_rows(L,R,2,p,source_pad=pad);new=encoded_rows(L,R,2,p1,source_pad=pad)
        for z in product((0,1),repeat=6):
            A={a for a,b in zip(B,z) if b};C=A^{B[0]}
            t=geometry_motion(L,R,A,C,9,9,p,p1)
            w=direct_weighted_blocks(old,[i for i,b in enumerate(z) if b],D.moduli[0])
            v=direct_weighted_blocks(new,[i for i,b in enumerate(B) if b in C],D.moduli[0])
            self.assertEqual(t["entropy2_log_argument"],sum(x*x for x in w)/sum(x*x for x in v))
            self.assertEqual(t["after"]["purity"],brute_purity(L,R,C,9,p1))
        # Different code dimension, same bridge and boundary: exact flat factor.
        C={B[0]};t=geometry_motion(L,R,C,C,9,27,p,p)
        self.assertEqual(t["entropy2_log_argument"],3)

    def test_virtual_field_cylinders_and_inverse(self):
        for x,n,d in product((1,3,27,703),(0,1,8),(1,3,8)):
            t=virtual_shadow(x,n,d)
            self.assertNotEqual(t["original"][-1],t["shadow"][-1])
            self.assertEqual(inverse_pp(t["original"][-1],t["letters"]),t["original"])
        for d in range(3,11):projection_counterexample(d)
        # Independent exhaustive odd residue search over a complete CRT period
        # for small words. Fix initial ternary residue via CRT per dyadic row.
        for x,n,d in product((1,3,5,7),(0,1,2),(1,2,3,4)):
            T=valuation_aperture(x,n,d);a=T["letters"];A=sum(a)
            mod=2**(A+d+1);q=3**d;seen=set()
            for r in range(x%2**d,mod,2**d):
                z=r+mod*((x-r)*pow(mod,-1,q)%q)
                if not z:z+=mod*q
                u=z;letters=[]
                for _ in a:
                    b,u=odd_arrow(u);letters.append(b)
                if tuple(letters)==a:seen.add((u%2**d,u%q))
            self.assertEqual(len(seen),T["possible_endpoint_residues"])
        T=valuation_aperture(27,30,32,enumerate_limit=16)
        self.assertFalse(T["enumeration_complete"])
        self.assertEqual(T["necessary_side_bits"],31)
        with self.assertRaises(ValueError):inverse_pp(1,(1,))

if __name__=="__main__":unittest.main()
