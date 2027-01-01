import unittest
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_carry_coherence import *
from observational_succ.talisman_horizon_reconstruction import layer_geometry
from observational_succ.talisman_perfect_bridge import phase_purity,decoded_bell_witness

def direct_blocks(rows,I):
    """Independent support-matrix connected components; check rectangles."""
    I=set(I);left=defaultdict(set);right=defaultdict(set)
    for row in rows:
        a=tuple(x for i,x in enumerate(row) if i in I)
        b=tuple(x for i,x in enumerate(row) if i not in I)
        left[a].add(b);right[b].add(a)
    unseen=set(left);weights=[];N=len(rows)
    while unseen:
        a=unseen.pop();B=left[a];A=set().union(*(right[b] for b in B))
        assert all(left[x]==B for x in A) and all(right[y]==A for y in B)
        unseen.difference_update(A)
        weights.append(F(len(A)*len(B),N))
    return tuple(sorted(weights))

class CarryCoherenceTests(unittest.TestCase):
    def test_bit_transition_and_hostile_even(self):
        for b in (3,5,7,9,15):
            T=transition(b)
            self.assertTrue(all(sum(r)==1 for r in T))
            self.assertEqual(T[0][0],F((b+1)**2,4*b*b))
            self.assertEqual(T[1][2],F((b-1)**2,4*b*b))
        with self.assertRaises(ValueError):transition(16)
        # For even radix the 00 row differs from the odd formula.
        C=Counter(digit((0,0),s,t,16)[1] for s,t in product(range(16),repeat=2))
        self.assertNotEqual(F(C[(0,0)],256),F(17**2,4*256))
        # General affine code still fails on even modulus (prior PF-1).
        from observational_succ.talisman_perfect_bridge import Deck,affine_ports
        self.assertEqual(len({(affine_ports(Deck((2,)),(s,),(t,))[1],affine_ports(Deck((2,)),(s,),(t,))[3]) for s,t in product(range(2),repeat=2)}),2)

    def test_scalar_all_bipartitions(self):
        for L in range(1,5):
            rows={tuple(r["ports"] for r in scalar_path(s,t,L)[0]) for s,t in product(range(3**L),repeat=2)}
            self.assertEqual(len(rows),3**(2*L))
            for flags in product((0,1),repeat=L):
                R=tuple(i for i,v in enumerate(flags) if v);S=scalar_spectrum(L,R)
                self.assertEqual(direct_blocks(rows,R),tuple(sorted(S["weights"])))
                # direct census of cut paths and independent four-state transition
                D=Counter(tuple(scalar_path(s,t,L)[1][j] for j in S["cuts"]) for s,t in product(range(3**L),repeat=2))
                M=markov_joint(L,S["cuts"])
                self.assertEqual({k:F(v,len(rows)) for k,v in D.items()},M)
                self.assertEqual(tuple(sorted(M.values())),tuple(sorted(S["weights"])))

    def test_interleaved_all_bipartitions(self):
        for ell in range(1,5):
            rows=digit_tensor_rows(ell)
            for flags in product((0,1),repeat=ell):
                R=tuple(i for i,v in enumerate(flags) if v);S=temporal_spectrum(ell,R)
                self.assertEqual(direct_blocks(rows,R),tuple(sorted(S["weights"])))
        for ell in range(1,5):
            p=temporal_spectrum(ell,range(ell-1))
            self.assertEqual(p["purity"],layer_geometry(ell-1)["purity"])

    def test_long_range_exact(self):
        S=scalar_spectrum(200,(50,51,52),enumerate_weights=False)
        self.assertEqual(S["gaps"],(50,3))
        self.assertEqual(S["charge"],(1+F(1,3**100))**2*(1+F(1,3**6))**2)
        self.assertEqual(temporal_spectrum(32,range(16),enumerate_weights=False)["rank"],16)
        I=separator_information(100,20,30);self.assertEqual(I["upper_log_argument"],(1+F(1,3**60))**2)
        self.assertGreater(I["marginal_bias"],I["innovation_bias"])
        with self.assertRaises(ValueError):separator_information(5,1,4)

    def test_exterior_phase_prefix(self):
        for ell in range(1,5):
            d=eisenstein_deck(ell)
            for c in (0,1,-1,3):
                rows=digit_tensor_rows(ell,c)
                for depth in range(ell+1):
                    p=phase_prefix(ell,depth,c)
                    self.assertEqual(sum(p["weights"]),1)
                    self.assertEqual(p["purity"],phase_purity(rows,range(depth),d.moduli[0]))
                    if c==0:self.assertEqual(tuple(sorted(p["weights"])),tuple(sorted(temporal_spectrum(ell,range(depth))["weights"])))
        p=phase_prefix(4,2,1)
        self.assertEqual(p["rank"],81);self.assertEqual(set(p["weights"]),{F(1,81)})
        self.assertEqual(phase_prefix(4,2,0)["rank"],16)
        # Positive and negative signed phase have same entropy: not a phase witness.
        self.assertEqual(phase_prefix(4,2,1)["weights"],phase_prefix(4,2,-1)["weights"])

    def test_birth_section_reverse_and_composition(self):
        P0=chronological_pad(0)
        for ell in range(1,6):
            P=chronological_pad(ell);d=eisenstein_deck(ell);prev=eisenstein_deck(ell-1)
            old={r["character"]:r for r in P0["rows"]}
            for r in P["rows"]:
                self.assertEqual(decode_address(r["mark"]),(9,0,ell,r["character"]))
                parent=r["history"][-1]["parent"]
                self.assertEqual(prev.reduce(r["pad"]),old[parent]["pad"])
                self.assertEqual((r["history"][-1]["phase"]+old[parent]["phase"])%1,r["phase"])
                j=0
                for B,digit in zip(P["births"],r["digits"]):j=B.join(j,digit)
                self.assertEqual(j,r["character"])
            self.assertEqual(len({r["old_pad"] for r in P["rows"]}),d.size)
            P0=P

    def test_native_rz_and_pp_controls(self):
        N=native_carry_pairs(6,4);R=N["rows"]
        self.assertTrue(R)
        # Fixed conductor raw chiral first coordinate is collapsed (PF-3).
        self.assertTrue(all(r["secret"][0]==r["pad"][0]==0 for r in R))
        for r in R:
            self.assertEqual(decode_address(r["mark"]),(10,0,*r["source"]))
            self.assertEqual(r["determinant"],r["right"].D*r["left"].remainder-r["left"].D*r["right"].remainder)
        C=pp_carry_current(27,80,3);T=C["transport"]
        self.assertEqual(T["complete_current"],4*F(T["mergers"]-T["splits"],T["N"]**2))
        for r in C["rows"]:self.assertEqual(decode_address(r["mark"]),(11,*r["source"]))

if __name__=='__main__':unittest.main()
