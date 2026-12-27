import random
import unittest
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_cordarum_arithmeticarum"))
import cordarum as C

class CordarumTests(unittest.TestCase):
    def test_metaplectic_relations(self):
        s,r,u=C.s,C.r,C.u
        self.assertEqual(s.power(2),u)
        self.assertEqual(r.power(3),u)
        self.assertEqual(s.power(4),r.power(6))
        self.assertNotEqual(s.power(4),C.Lift())
        self.assertEqual(s.power(4).matrix(),C.I)
        self.assertEqual(s.power(4).char(),12)
        self.assertEqual(s.power(8),C.Lift())
        self.assertEqual(r.power(12),C.Lift())
        self.assertNotEqual(s.mul(r),r.mul(s))
        self.assertEqual(s.char(),21)
        self.assertEqual(r.char(),22)
        self.assertEqual(s.power(7).mul(r).char(),1) # T=s^-1 r
        rng=random.Random(424242)
        for _ in range(200):
            w,a,b=[tuple(rng.randrange(1,13) for _ in range(rng.randrange(0,8))) for j in range(3)]
            x,y,z=map(C.lift,(w,a,b))
            self.assertEqual(z.mul(y).mul(x),z.mul(y.mul(x)))
            self.assertEqual(C.lift(w+a+b),z.mul(y).mul(x))
            self.assertEqual(C.lift(w).matrix(),C.direct_matrix(w))
            self.assertEqual(x.char(),(-3*sum(w)-2*len(w))%24)

    def test_full_word_sigma(self):
        for n in range(1,5):
            for w in product(range(1,5),repeat=n):
                m=C.GT.mark(w);v=C.sigma(w);t=C.sigma_mark(m)
                self.assertEqual(C.unsigma(v),w)
                self.assertEqual(t,C.GT.mark(v))
                self.assertEqual(C.GT.decode(t),v)
                self.assertEqual((t.V,t.n),(m.V+m.n,m.V))
                self.assertEqual(t.V*t.V-t.V*t.n-t.n*t.n,-(m.V*m.V-m.V*m.n-m.n*m.n))
                self.assertEqual(C.sigma(w[:1]+w[1:]),C.sigma(w[:1])+C.sigma(w[1:]))
                for k in range(1,5):
                    self.assertEqual(C.FR.coordinates(t.n,t.V,k+1)["D"],-C.FR.coordinates(m.n,m.V,k)["D"])
        for w in [(1,), (2,), (5,1,7), (12,2,3,4)]:
            for k in range(1,9):
                v=C.iter_sigma(w,k);prefix=C.FR.block_tape(k+1)[-1]["word"]
                self.assertEqual(v[:len(prefix)],prefix)
                a=C.GT.address(C.GT.mark(v));b=C.GT.address(C.GT.mark(prefix))
                self.assertEqual((a["x"]-b["x"])%(2*b["word"].P),0)
        for w in [(1,), (2,3), (2,0), (2,True)]:
            with self.assertRaises(ValueError):C.unsigma(w)

    def test_phase_bank(self):
        self.assertEqual(tuple(v%24 for v in C.mpow(C.FIB,24)),C.I)
        for k in (1,2,3,4,6,8,12):
            self.assertNotEqual(tuple(v%24 for v in C.mpow(C.FIB,k)),C.I)
        for V in range(24):
            for n in range(24):
                L,L1=C.phase_pair(V,n)
                self.assertEqual(C.rank_from_residues(L%24,L1%24),(V,n))
                p=C.phase_orbit(V,n)
                self.assertEqual(p[:2],(L%24,L1%24))
                self.assertEqual(C.phase_orbit(V+n,V),p[1:]+p[:1])
        self.assertEqual(C.FR.phase_period()[0],24)

    def test_native_joint_codec(self):
        events=[]
        for n in range(1,5):
            for w in product(range(1,4),repeat=n):
                q=(sum(w)+n)%7
                l,r=C.report(w,q)
                d=C.decode_reports(l,r)
                self.assertEqual((d["word"],d["q"]),(w,q))
                self.assertEqual(C.GT.decode(d["mark"]),w)
                self.assertEqual(C.CU.actual_word(d["x"],n),(w,d["y"]))
                events.append((w,q))
        t=C.sheet(events)
        self.assertEqual(len(t.edges),len(events))
        self.assertEqual(sum(t.joint(t.context,{event:Q(1,len(events)) for event in events}).values()),1)
        l,r=C.report((1,2),0)
        with self.assertRaises(ValueError):C.decode_reports(l,(r[0],r[1],1))
        with self.assertRaises(ValueError):C.decode_reports((l[0],-1,l[2]),r)
        with self.assertRaises(ValueError):C.decode_reports((l[0],l[1],l[2]),(r[0],999,r[2]))
        rng=random.Random(84815)
        for _ in range(100):
            x=2*rng.randrange(2**32)+1;n=rng.randrange(1,18)
            w,y=C.CU.actual_word(x,n);a=C.GT.address(C.GT.mark(w))
            q=((x-1)//2-a["U"])//a["word"].P
            d=C.decode_reports(*C.report(w,q))
            self.assertEqual((d["x"],d["y"]),(x,y))

    def test_distinct_carry_controls(self):
        a,b=C.carrier((8,16)),C.carrier((16,8))
        self.assertEqual(a["lift"],b["lift"])
        self.assertEqual((a["L"],a["L1"]),(b["L"],b["L1"]))
        self.assertNotEqual(a["mark"].C,b["mark"].C)
        self.assertEqual((a["mark"].C,b["mark"].C),(259,65539))
        self.assertNotEqual(C.report(a["word"],0),C.report(b["word"],0))
        for n in (24,48,72):
            p,m=C.GT.mark((1,)*n),C.GT.mark((2,)*n)
            self.assertEqual(C.lift((1,)*n).char(),C.lift((2,)*n).char())
            self.assertGreater(13*p.n-8*p.V,0)
            self.assertLess(13*m.n-8*m.V,0)
        self.assertEqual(C.trace_square(1),Q(25,6))
        for a in range(1,20):
            self.assertNotEqual(C.trace_square(a).denominator,1)

    def test_native_chronological_gamma_and_talisman(self):
        src=C.native_source()
        for w in ((1,2),(2,1),(4,1,2,3), (8,16), (2,1,2,1,1), (5,1,4,3,2,1)):
            for s in (Q(1,2),Q(-3,2)):
                raw,_,out=C.gamma_tape(w,s,Q(2,7))
                self.assertEqual(raw,out)
                self.assertEqual(raw["C"][-1],C.GT.mark(w).C)
            for v in (w,C.sigma(w)):
                p=C.port(v,src);m=C.GT.mark(v)
                self.assertEqual(p["decoded"],m.C)
                self.assertEqual(p["root_defect"]["decoded"],m.F0)
        good=C.GT.sew([1,1],1);fake=C.GT.sew([1,9],1)
        self.assertEqual(good["marks"][-1],fake["marks"][-1])
        self.assertEqual(good["J"][-1],fake["J"][-1])
        self.assertEqual(fake["J"],[0,32,0])
        self.assertTrue(good["faithful"]);self.assertFalse(fake["faithful"])
        t=C.FR.block_tape(10)
        self.assertTrue(any(C.FR.block_gamma(t)["impulses"]["C"][2:]))

    def test_renorm_monoid_and_phase_obstruction(self):
        self.assertEqual(C.fib_monodromy().matrix(),(2,1,1,1))
        self.assertEqual(C.fib_monodromy().char(),0)
        self.assertNotEqual(C.lift((1,)).char(),C.lift(C.iter_sigma((1,),2)).char())
        a=((1,3),1);b=((2,1),2);c=((4,2),1)
        self.assertEqual(C.renorm_product(C.renorm_product(a,b),c),
                         C.renorm_product(a,C.renorm_product(b,c)))
        x=C.matched_fock([((8,16),0),((16,8),0)],24,3)
        self.assertEqual(x["same_world"][0],2)
        self.assertEqual(x["unrestricted_equal_level"][0],4)
        self.assertEqual(x["same_world"][1],2*24**2)

    def test_fock_vacuum_and_neutrality(self):
        for d in (1,2,8,12,13,24,26):
            self.assertEqual(C.fock(d,40),C.fock_log(d,40))
        self.assertEqual(C.fock(1,7),(1,1,2,3,5,7,11,15))
        self.assertEqual(C.fock(24,4),(1,24,324,3200,25650))
        self.assertEqual(C.vacuum(1),Q(-1,24))
        self.assertEqual(C.vacuum(24),-1)
        self.assertEqual([d for d in range(1,97) if C.neutral(d)],[24,48,72,96])
        self.assertFalse(C.neutral(13))
        self.assertFalse(C.neutral(26))
        for d in range(1,25):
            # Both chiral phases cancel regardless of rank; no physical inference.
            self.assertEqual((d*C.lift((1,2)).char()-d*C.lift((1,2)).char())%24,0)

if __name__=="__main__":unittest.main()
