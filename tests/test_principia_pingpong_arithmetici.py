import sys, random, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from importlib.util import module_from_spec, spec_from_file_location

# The reciprocal packet has a different pingpong.py. Never select by import order.
source = (Path(__file__).resolve().parents[1] /
          "research/2026-12-26/principia_pingpong_arithmetici/pingpong.py")
spec = spec_from_file_location("principia_pingpong_arithmetici", source)
p = module_from_spec(spec)
sys.modules[spec.name] = p
spec.loader.exec_module(p)

def direct(m):
    x=2*m+1;z=3*x+1;a=0
    while z%2==0:z//=2;a+=1
    return (z-1)//2,a

def replay(m,labels):
    for a in labels:
        m,v=direct(m)
        assert v==a
    return m

class PingPongTests(unittest.TestCase):
    def test_suffixes(self):
        for a in range(1,129):
            u,d=p.suffix(a)
            for q in (0,1,17,2**99+1):
                m=2**a*q+u
                self.assertEqual(direct(m),(3*q+d,a))
        for m in range(10000):
            self.assertEqual((p.turn(m)["end"],p.turn(m)["a"]),direct(m))

    def test_word_canonical_both_sides(self):
        for n in range(5):
            for labels in product(range(1,5),repeat=n):
                w=p.word(labels)
                self.assertTrue(0<=w.U<w.P and 0<=w.W<w.H)
                for q in (0,1,123):self.assertEqual(replay(w.source(q),labels),w.target(q))
                C=0;P=1
                for a in labels:C=3*C+P;P*=2**a
                self.assertEqual((w.C,w.P),(C,P))
                self.assertEqual(w.U, ((2**w.V-C)*pow(w.H,-1,2*w.P)%(2*w.P)-1)//2)

    def test_exact_quotient_and_prefix_birth(self):
        rng=random.Random(7339)
        for _ in range(500):
            m=rng.getrandbits(rng.randint(1,150))
            q=m;u=0
            for row in p.journal(m,30,False):
                w=row["word"];self.assertEqual(row["q_before"],q)
                self.assertEqual(w.source(row["q"]),m)
                self.assertEqual(w.U-u,row["binary_birth"])
                self.assertEqual(w.U,m%w.P)
                self.assertEqual(w.target(row["q"]),row["turn"]["end"])
                self.assertEqual(w.W,row["turn"]["end"]%w.H)
                q=row["q"];u=w.U
                if q==0:self.assertEqual(u,m)

    def test_exhaustion_is_not_root(self):
        for n in range(1,130):
            m=2**n-1;rows=p.exhaustion(m);last=rows[-1]
            self.assertEqual(len(rows),n)
            self.assertEqual(last["q"],0)
            self.assertEqual(last["word"].labels,(1,)*n)
            self.assertEqual(last["word"].W,3**n-1)
            self.assertGreater(last["word"].W,m)
        self.assertEqual(p.exhaustion(0),[])
        self.assertEqual(p.exhaustion(3)[-1]["turn"]["end"],8)

    def test_root_tail_and_negative_control(self):
        for n in range(1,50):
            z=p.word((2,)*n);neg=p.word((1,)*n)
            self.assertEqual((z.U,z.W),(0,0))
            self.assertEqual((neg.U,neg.W),(2**n-1,3**n-1))
            self.assertEqual(p.journal(0,n,False)[-1]["word"],z)
        # finite prefix cannot force next word or positivity of 2-adic limit.
        w=p.word((1,3,2))
        for a in range(1,15):
            v,_,_=w.extend(a)
            self.assertEqual(v.U%w.P,w.U)
            self.assertEqual(replay(v.U,v.labels),v.W)

    def test_uniform_symbolic_merger(self):
        w=p.word((1,1,1,3));v=p.word((1,2,1))
        for q in (0,1,13,10**60):
            r=p.merger_at(w,v,q)
            self.assertTrue(r["uniform"] and r["smaller"])
            self.assertEqual((r["A"],r["B"]),(16,10))
            self.assertEqual(replay(r["left"],w.labels),replay(r["right"],v.labels))
        self.assertIsNone(p.seam(w,p.word((2,))))
        self.assertFalse(p.seam(w,w)["uniform"])

    def test_cover_counts_independent(self):
        out,stats=p.cover(7,6,4,6)
        seen=set()
        for w,v,s in out:
            self.assertTrue(s["uniform"])
            for old in seen:
                # Nested binary cylinders would overlap; all prefix leaves disjoint.
                mod=2**min(old.V,w.V)
                self.assertNotEqual(old.U%mod,w.U%mod)
            seen.add(w)
            for q in (0,31,2**51):
                r=p.merger_at(w,v,q)
                self.assertLess(r["right"],r["left"])
                self.assertEqual(replay(r["left"],w.labels),replay(r["right"],v.labels))
        M=10000
        brute=sum(any(m%w.P==w.U for w,_,_ in out) for m in range(M+1))
        self.assertEqual(p.count_cover(out,M),brute)
        self.assertEqual(stats[-1]["cumulative_mass"],sum((F(1,w.P) for w,_,_ in out),F()))

    def test_gamma_and_native_bridge(self):
        for m in (0,2,3,13,39,47,127):
            if (2*m+1)%3==0:continue
            rows=p.journal(m,8,False)
            mark=p.anchor_bridge(m,rows)
            self.assertEqual(mark["y1"],2*rows[-1]["turn"]["end"]+1)
            for s in (F(1,2),F(3,2),F(-2)):
                g=p.gamma_channels(rows,s,F(1,5))
                self.assertTrue(all(p.GC.apply(-s,F(1,5),v)==g["raw"][k]
                    for k,v in g["transformed"].items()))

    def test_runtime_shell_word_decoder(self):
        shells=p.DB.root_shells(20)
        for L,shell in enumerate(shells):
            words=p.odd_runtime_words(L)
            self.assertEqual(set(words),{x for x in shell if x%2})
            for x,w in words.items():
                self.assertEqual(w.n+w.V,L)
                self.assertEqual(w.U,(x-1)//2)
                self.assertEqual(w.W,0)

    def test_actual_talisman_and_mutation(self):
        src=list(p.DB.CC.talisman_rows(p.DB.TC.SK.CT.birth_bound(4)))[-1]
        x=p.journal(39,4);y=p.journal(29,3)
        mark,decoded=p.talisman_seam(39,x,29,y,src)
        self.assertTrue(mark["merged"]);self.assertEqual(decoded["decoded"],0)
        mark,decoded=p.talisman_seam(39,x,29,p.journal(29,2),src)
        self.assertFalse(mark["merged"]);self.assertNotEqual(decoded["decoded"],0)
        for mut in (-81,81):
            o=p.DB.masked_seam(mut,81,src,81,9)
            self.assertEqual(o["odd"],0);self.assertEqual(o["decoded"],mut)

if __name__=="__main__":unittest.main()
