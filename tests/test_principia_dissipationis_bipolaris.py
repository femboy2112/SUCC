import sys, unittest, random
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/
    "research/2026-12-26/principia_dissipationis_bipolaris"))
import bipolar as b

def T(y):
    z=3*y+1;a=0
    while z%2==0:z//=2;a+=1
    return z,a

def Fwd(x):
    return 3*x+1 if x%2 else x//2

def literal(x,cap=10000):
    word=[];seen=set()
    while x!=1 and len(word)<cap:
        if x in seen:return None
        seen.add(x);word.append(x%2);x=Fwd(x)
    return tuple(word) if x==1 else None

class BipolarTests(unittest.TestCase):
    def test_edge_three_observers_and_boundary(self):
        for y in range(1,7000,2):
            if y%3==0:continue
            x,a=b.TC.representative(y);r=b.edge(x);z,v=T(y)
            q,a1=b.TC.representative(z)
            self.assertEqual((r["core_image"],r["v"]),(q,v))
            self.assertEqual(r["b"],v+a-a1)
            p2,p3=r["observers"][1:]
            self.assertEqual(r["lambda_"]*p2*p3,1)
            self.assertEqual(b.token_product(r["tokens"]),F(3*q+1,3*x+1))
            self.assertEqual(r["actual_ratio"]*r["binary_actual"],F(z,y))
            self.assertEqual(r["rho"],F(3*y+1,3*y))
    def test_cumulative_word_and_meter(self):
        for y in (1,5,7,11,13,17,41,95,1301,3299):
            x=b.TC.representative(y)[0]
            rows=b.word(x,300);w=b.aggregate(x,rows)
            self.assertEqual(w["end"],21)
            self.assertEqual(w["y1"],1)
            self.assertEqual(w["margin"],2**w["V"]*(y-1))
            self.assertEqual(w["n"]+w["V"],len(literal(y)))
            self.assertEqual(w["B"],w["V"]+w["a0"]-6)
            self.assertEqual(w["Z"],0)
            self.assertEqual(w["Y"],2*w["precision"])
            self.assertLessEqual(w["Z"],w["rate"]*(y-1))
            if rows:
                mutant=[dict(rows[0],b=rows[0]["b"]+1)]+rows[1:]
                with self.assertRaises(ValueError):b.aggregate(x,mutant)
    def test_occupation_exact_bound_and_hostile(self):
        for y in range(5,800,2):
            if y%3==0:continue
            x=b.TC.representative(y)[0];rows=b.word(x,100)
            cert=b.occupation_certificate(x,rows)
            self.assertTrue(cert["distinct"])
            self.assertIsNotNone(cert["first_descent"])
            for cut in (0,1,2,5,min(len(rows),20)):
                c=b.occupation_certificate(x,rows[:cut])
                if c["certified_by_envelope"]:self.assertIsNotNone(c["first_descent"])
                G,mins=b.occupation_bound(y,c["n"])
                self.assertEqual(len(set(mins)),c["n"])
                self.assertTrue(all(z>=y and z%2 and z%3 for z in mins))
                self.assertEqual(G,c["bound"])
        # Arbitrarily long a=3 anchor growth then a=6, final a=5; Q=R.
        for n in (1,2,7,19,40):
            m=2**(n+8);x=(2**n*(152*pow(3,-n,256)%256)-3)%m
            x+=m*((-x)*pow(m,-1,3)%3)
            if x<=21:x+=3*m
            rows=b.word(x,n+1);w=b.aggregate(x,rows)
            self.assertEqual([r["a"] for r in rows],[3]*n+[6])
            self.assertGreater(w["end"],x)
            self.assertLessEqual(w["Z"],w["rate"]*(w["y0"]-1))
    def test_occupation_repeat_guard(self):
        rows=b.word(21,2,stop_root=False)
        c=b.occupation_certificate(21,rows)
        self.assertFalse(c["distinct"])
        self.assertGreater(c["threshold"],0)
        self.assertFalse(c["certified_by_envelope"])
        self.assertIsNone(c["first_descent"])

    def test_merge_shared_suffix_and_runtime(self):
        bank=b.TC.rooted_bank([27,63,9,33,39])
        for x,y in [(27,63),(9,33),(33,39),(9,39),(3,3)]:
            z=b.TC.geometry(bank,x,y)["common"]
            l=b.aggregate(x,b.word(x,bank["rank"][x]-bank["rank"][z]))
            r=b.aggregate(y,b.word(y,bank["rank"][y]-bank["rank"][z]))
            self.assertEqual(l["end"],z);self.assertEqual(r["end"],z)
            m=b.merge(l,r);self.assertTrue(m["merged"]);self.assertEqual(m["delta"],0)
            self.assertEqual(m["runtime_difference"],len(literal(l["y0"]))-len(literal(r["y0"])))
            u=b.aggregate(x,b.word(x,1000));v=b.aggregate(y,b.word(y,1000))
            self.assertEqual(u["actual_ratio"]/v["actual_ratio"],l["actual_ratio"]/r["actual_ratio"])
        self.assertFalse(b.merge(b.aggregate(27,b.word(27,1)),b.aggregate(63,b.word(63,1)))["merged"])
    def test_talisman_signed_crt_seam(self):
        q=81;row=list(b.CC.talisman_rows(b.TC.SK.CT.birth_bound(4)))[-1]
        a=b.aggregate(27,b.word(27,7));z=b.aggregate(63,b.word(63,5));m=b.merge(a,z)
        self.assertEqual(m["delta"],0)
        for delta in (0,81,-81,17,-17):
            L=max(abs(delta),m["bound"]);d=(2*L).bit_length()+1
            r=b.masked_seam(delta,L,row,q,d)
            self.assertEqual(r["decoded"],delta)
            self.assertEqual(r["odd"],delta%q)
        self.assertEqual(b.masked_seam(81,81,row,q,8)["odd"],0)
        with self.assertRaises(ValueError):b.masked_seam(81,81,row,q,0)
    def test_gamma_preserves_formal_carry_and_root(self):
        rows=b.word(9,20);q=F(1,64);s=F(1,2)
        t=b.gamma_tokens(s,q,rows)
        for key,val in t.items():
            self.assertEqual(b.GC.apply(-s,q,val),[r["tokens"].get(key,F()) for r in rows])
        with self.assertRaises(ValueError):b.token_product({("carry",2):F(1,2)})
        bank=b.TC.rooted_bank([9,15,27,63])
        gr=b.gamma_bank_tokens(s,q,bank)
        for key,val in gr.items():
            orig=b.TC.gamma_grounded(bank,val,-s,q)
            self.assertEqual(orig,{x:b.edge(x)["tokens"].get(key,F()) if x!=21 else F() for x in bank["parent"]})
    def test_complete_shells_inverse_and_code(self):
        S=b.root_shells(24);seen=set()
        for L,s in enumerate(S):
            self.assertEqual(max(s),2**L)
            self.assertFalse(seen.intersection(s));seen.update(s)
            for i,x in enumerate(s):
                w=literal(x)
                self.assertEqual(len(w),L)
                self.assertEqual(b.parity_code(x,L),w)
                self.assertEqual(b.decode_code(w),x)
                self.assertEqual(b.decode_frame(b.framed_code(w)),x)
                self.assertEqual(b.shell_atom(x,S),(L,i))
                self.assertEqual(b.decode_atom(b.atom_code(L,i,S),S),(L,i,x))
            if L:
                self.assertEqual(set(map(Fwd,s)),set(S[L-1]))
        self.assertEqual(b.parity_code(2,2),(0,))
        self.assertEqual(b.parity_code(4,2),(0,0))
        self.assertIsNone(b.parity_code(27,1))
        with self.assertRaises(ValueError):b.decode_code((1,0,0))
    def test_prefix_free_and_mutant_code(self):
        S=b.root_shells(14)
        codes=sorted(b.atom_code(L,i,S) for L,s in enumerate(S) for i in range(len(s)))
        self.assertTrue(all(a!=z[:len(a)] for a,z in zip(codes,codes[1:])))
        frames=sorted(b.framed_code(literal(x)) for s in S for x in s)
        self.assertTrue(all(a!=z[:len(a)] for a,z in zip(frames,frames[1:])))
        with self.assertRaises(ValueError):b.decode_atom((0,0,0),S)
        with self.assertRaises(ValueError):b.decode_frame((1,0))
    def test_non_descending_merger_reduces_source(self):
        tables=b.inverse_bank(4,6)
        w=b.smaller_merger(79,4,tables)
        self.assertEqual((w["smaller"],w["terminal"],w["prefix"],w["alternative"]),
                         (59,101,(1,1,1,3),(1,2,1)))
        x=79
        for a in w["prefix"]:
            x,z=T(x);self.assertEqual(a,z);self.assertGreater(x,79)
        y=59
        for a in w["alternative"]:
            y,z=T(y);self.assertEqual(a,z)
        self.assertEqual(x,y)
        for n in range(5,1500,2):
            if n%3==0:continue
            w=b.smaller_merger(n,6,tables)
            if w:
                self.assertLess(w["smaller"],n)
                self.assertEqual(b.CC.apply(w["prefix"],n),b.CC.apply(w["alternative"],w["smaller"]))

    def test_capped_components_do_not_invent_root(self):
        c,n=b.components([79,59],4)
        self.assertEqual(c.find(79),c.find(59))
        self.assertFalse(c.rooted(79))
        with self.assertRaises(ValueError):c.link(79,1,1)
        S=b.root_shells(15)
        seeds=[x for row in S for x in row if x%2 and x%3]
        c,n=b.components(seeds,15)
        self.assertTrue(all(c.rooted(x) for x in seeds))

    def test_runtime_gamma_partition(self):
        S=b.root_shells(28)
        for s in (F(1,2),F(1),F(3,2),F(3)):
            for q in (F(1,64),F(1,3)):
                lo,hi=b.runtime_partition(S[:20],s,q)
                l,h=b.runtime_partition(S,s,q)
                self.assertLessEqual(lo,l)
                self.assertLessEqual(l,hi)
                self.assertLessEqual(h,hi)
                self.assertEqual(l,sum((len(z)*g*q**i for i,(z,g) in enumerate(zip(S,b.GC.coefficients(s,len(S))))),F()))
        with self.assertRaises(ValueError):b.runtime_partition(S,1,F(1,2))

    def test_finite_prefix_does_not_force_halt_or_unbounded_information(self):
        for n in (1,2,10,30,100):
            r=b.finite_address((1,)*n)
            self.assertEqual(r["residue"],r["modulus"]-1)
            x=r["residue"]
            for _ in range(n):
                z,a=T(x);self.assertEqual(a,1);self.assertGreater(z,x);x=z
        for w in ((1,2,7),(4,3,1,5),(2,2,2)):
            r=b.finite_address(w);x=r["residue"]
            for a in w:
                x,z=T(x);self.assertEqual(a,z)

if __name__=="__main__":unittest.main()
