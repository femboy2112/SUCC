import unittest
from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import product,permutations
from observational_succ.talisman_ehhs import *

def regions(B):
    for z in product((0,1),repeat=len(B)):
        yield tuple(i for i,x in enumerate(z) if x),frozenset(a for a,x in zip(B,z) if x)

class EHHS(unittest.TestCase):
    def test_native_bridge_and_modular(self):
        b=bridge(3,(0,));p=b["weights"]
        self.assertEqual(p,(F(4,9),F(2,9),F(2,9),F(1,9)))
        self.assertEqual(b["code_level"],2)
        for r in b["basis"]:
            self.assertEqual(decode_address(r["mark"]),(12,3,1,0,r["index"]))
            self.assertEqual(r["probability"],prod((a[z] for a,z in zip(b["factors"],r["innovation"])),start=F(1)))
            self.assertEqual(r["sector"],((1,1,(r["innovation"][0],sum(r["innovation"]))),))
        z=modular_bit(b["factors"][0])
        self.assertEqual(z["boltzmann_ratio"],F(1,2))
        self.assertEqual(z["chsh_squared"],F(68,9))
        self.assertGreater(z["chsh_squared"],4)
        self.assertLess(z["dephased_same_witness_squared"],4)
        for i,j in product(range(len(p)),repeat=2):
            M=mirror_matrix_element(p,i,j)
            self.assertEqual((M["row"],M["column"]),(j,i))
            self.assertEqual(p[i]*M["squared_amplitude"],p[j])
        self.assertNotEqual(modular_bit((F(5,9),F(4,9)))["mirror_flip_squared"],z["mirror_flip_squared"])
        V=bridge(4,range(2),1)
        self.assertEqual(len(V["weights"]),81);self.assertEqual(set(V["weights"]),{F(1,81)})
        with self.assertRaises(ValueError):bridge(4,(1,2),1)

    def test_all_weighted_cuts_and_inverse(self):
        b=bridge(3,(0,));p=b["weights"];d=b["deck"];P=chronological_pad(b["code_level"])
        for ix,(L,R) in enumerate(((STAR,STAR),((STAR,None,None),STAR))):
            B=layout(L,R,ix)["boundary"];rows=encoded_rows(L,R,b["code_level"],p,source_pad=P,context=ix)
            self.assertEqual(len(rows),len(p)*d.size**len(layout(L,R)["nodes"]))
            tape={}
            for I,A in regions(B):
                c=cut(L,R,A,d.size,p,weights=True)
                self.assertEqual(c["purity"],brute_purity(L,R,A,d.size,p))
                self.assertEqual(tuple(sorted(c["weights"])),direct_weighted_blocks(rows,I,d.moduli[0]))
                tape[A]=c["purity"]
                v=next(iter(rows));report=dict((B[j],v[j]) for j in I)
                for side,T in ((0,L),(1,R)):
                    decoded,_=decode_basis(T,side,report,d)
                    want=c["left_authorized"] if side==0 else c["right_authorized"]
                    self.assertEqual(decoded is not None,want)
                self.assertEqual(c["left_authorized"],not cut(L,R,set(B)-A,d.size,p)["left_authorized"])
            inv=inverse_geometry(B,tape,d.size)
            self.assertEqual(set(map(frozenset,inv["central"])),{frozenset(a for a in B if a[0]==0),frozenset(a for a in B if a[0]==1)})
            self.assertEqual(inv["edge_splits"],len(B)+len(layout(L,R)["nodes"])-1)
            # Mutate an otherwise legitimate spectrum value and preserve complement.
            A=frozenset(B[:2]);C=frozenset(B)-A;wrong=dict(tape)
            wrong[A]=wrong[C]=F(1,d.size**3)
            with self.assertRaises(ValueError):inverse_geometry(B,wrong,d.size)
        # Flat maximal bond and product bond do not distinguish a central split.
        B=layout(STAR,STAR)["boundary"]
        for p0 in ((F(1),),(F(1,3),)*3):
            tape={A:cut(STAR,STAR,A,3,p0)["purity"] for I,A in regions(B)}
            with self.assertRaises(ValueError):inverse_geometry(B,tape,3)

    def test_authorization_and_native_pad(self):
        b=bridge(3,(0,));d=b["deck"];p=b["weights"];P=chronological_pad(2)
        B=layout(STAR,STAR)["boundary"];rows=encoded_rows(STAR,STAR,2,p,source_pad=P,context=4)
        marks={z["mark"] for z in P["rows"]}
        for r,v in rows.items():
            self.assertTrue(all(z[-1] in marks for z in v["local"]))
            self.assertTrue(all((z[-2]+z[-3])%1==0 for z in v["local"]))
            for I,A in (([0,1],{B[0],B[1]}),([3,5],{B[3],B[5]})):
                decoded,journal=decode_basis(STAR,B[I[0]][0],{B[j]:r[j] for j in I},d)
                self.assertEqual(decoded,divmod(v["logical_index"],d.moduli[1]))
                self.assertTrue(journal)
        altered=dict(P);altered["rows"]=[dict(z) for z in P["rows"]];altered["rows"][0]["probability"]=F(0)
        with self.assertRaises(ValueError):encoded_rows(STAR,STAR,2,p,source_pad=altered)
        # Every single share has the identical distribution for ALL logical
        # inputs, not merely the selected TFD mixture.
        for k in range(6):
            counts=defaultdict(Counter)
            for r,v in rows.items():counts[v["logical_index"]][r[k]]+=1
            self.assertTrue(all(c==Counter({z:d.size for z in d.elements()}) for c in counts.values()))

    def test_radiation_policy(self):
        p=bridge(3,(0,))["weights"];L=(STAR,None,None);R=STAR;d=9;B=layout(L,R)["boundary"];A=[x for x in B if x[0]==0]
        transitions=set()
        for order in permutations(A):
            rows=radiation(L,R,order,d,p)
            flags=[x["authorized"] for x in rows]
            self.assertEqual(flags,sorted(flags))
            transitions.add(flags.index(True))
            self.assertEqual(rows[0]["purity"],1)
            self.assertEqual(rows[-1]["purity"],sum(x*x for x in p))
            self.assertTrue(all(z["bridge_entropy_coefficient"]==2*int(z["authorized"]) for z in rows))
        self.assertEqual(transitions,{2,3,4})
        with self.assertRaises(ValueError):radiation(L,R,A[:-1],d,p)

    def test_resource_and_native_tape(self):
        self.assertTrue(rank_budget(4,[3],[(1,4),(2,3)])["necessary_condition"])
        self.assertFalse(rank_budget(4,[],[(1,4),(2,4)])["necessary_condition"])
        with self.assertRaises(ValueError):rank_budget(4,[],[(1,4),(1,4)])
        t=native_recharge(27,80)
        self.assertEqual(sum(r["volume"]["inert_contrast"] for r in t["rows"]),t["tape"]["recharge"])
        self.assertTrue(all(not r["fresh_factor"] for r in t["rows"]))
        self.assertEqual(prod(r["uncensored_inert"] for r in t["rows"]),4**t["tape"]["recharge"])
        for R in (4,5,8):
            L=silent_parameter(R);n=native_recharge(2**(L+1)-1,L+2+R)
            pulse=next(z for z in n["rows"] if z["raw_edge"][0]==L+1)
            self.assertEqual(pulse["volume"]["inert_contrast"],R)
            self.assertEqual(pulse["volume"]["inert_kernel"],4**4)
            self.assertFalse(pulse["fresh_factor"])

if __name__=="__main__":unittest.main()
