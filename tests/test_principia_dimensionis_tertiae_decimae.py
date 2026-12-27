import unittest
from fractions import Fraction as Q
from itertools import product
import random
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_dimensionis_tertiae_decimae"))
import dimensionis as D
V=D.V

class DimensionisTests(unittest.TestCase):
    def test_real_and_polar_heisenberg(self):
        for polar in (False,True):
            state=((0,1),(1,2),(1,2))
            for i,j,m,n in product(range(2),range(2),range(-3,4),range(-3,4)):
                lhs=V.comm(lambda s:V.matter_mode(i,m,s,polar),lambda s:V.matter_mode(j,n,s,polar),V.ket(state))
                expected=m if m==-n and (i==(j^1 if polar else j)) else 0
                self.assertEqual(lhs,V.scale(V.ket(state),expected))

    def test_matter_virasoro_and_split(self):
        rng=random.Random(1337)
        for p in (1,2,13):
            d=2*p
            for m in range(1,6):
                L=lambda j,s:V.matter_L(d,j,s,True)
                self.assertEqual(V.comm(lambda s:L(m,s),lambda s:L(-m,s),V.ket()),V.scale(V.ket(),Q(d*(m**3-m),12)))
            for _ in range(30):
                s=tuple(sorted((rng.randrange(d),rng.randrange(1,4)) for _ in range(rng.randrange(0,4))))
                m,n=rng.randrange(-4,5),rng.randrange(-4,5)
                self.assertEqual(V.matter_L(d,m,s),V.matter_split(d,m,s))
                for polar in (False,True):
                    self.assertFalse(V.vir_residual(lambda j,x:V.matter_L(d,j,x,polar),d,m,n,V.ket(s)))
                self.assertTrue(all(V.charge(t)==V.charge(s) for t in V.matter_L(d,m,s,True)))
            self.assertEqual(sum(v*v*V.norm(s) for s,v in V.matter_L(d,-2,(),True).items()),p)
        # Fock finite basis independent count.
        for d in (1,2,4):
            b=V.basis_upto(d,5)
            self.assertEqual(len(set(b)),len(b))
            self.assertEqual(len(b),sum(D.C.fock(d,5)))

    def test_ghost_car_and_virasoro(self):
        rng=random.Random(24601)
        for lam in (1,2,3,4):
            pool=[(k,n) for k in ("b","c") for n in range(-4,5) if V.creates(k,n,lam)]
            for m in range(1,9):
                L=lambda j,x:V.ghost_L(j,x,lam)
                self.assertEqual(V.ghost_vacuum_cocycle(lam,m),Q(V.ghost_charge(lam)*(m**3-m),12))
                self.assertEqual(V.comm(lambda x:L(m,x),lambda x:L(-m,x),V.ket()),
                                 V.scale(V.ket(),V.ghost_vacuum_cocycle(lam,m)))
            for _ in range(90):
                s=tuple(sorted(rng.sample(pool,rng.randrange(0,min(4,len(pool))+1))))
                j,k=rng.randrange(-5,6),rng.randrange(-5,6)
                a,b=rng.choice(("b","c")),rng.choice(("b","c"))
                self.assertEqual(V.anti(lambda x:V.ghost_mode(a,j,x,lam),lambda x:V.ghost_mode(b,k,x,lam),V.ket(s)),
                                 V.scale(V.ket(s),int(a!=b and j==-k)))
                m,n=rng.randrange(-4,5),rng.randrange(-4,5)
                self.assertEqual(V.ghost_L(0,s,lam),V.scale(V.ket(s),V.ghost_level(s)))
                self.assertFalse(V.vir_residual(lambda j,x:V.ghost_L(j,x,lam),V.ghost_charge(lam),m,n,V.ket(s)))
        self.assertEqual(V.ghost_charge(2),-26)
        self.assertEqual(V.ghost_vacuum_cocycle(2,2),-13)

    def test_chiral_rigidity_and_word_anomaly(self):
        for p in (1,12,13,14,26):
            for m in (2,3,4):
                L=lambda j,x:V.total_L(p,j,x,2)
                self.assertEqual(V.comm(lambda x:L(m,x),lambda x:L(-m,x),V.ket(((),()))),
                                 V.scale(V.ket(((),())),Q(D.anomaly(p)*(m**3-m),12)))
            s=(((0,1),(1,2)),(("b",-2),("c",1)))
            self.assertFalse(V.vir_residual(lambda j,x:V.total_L(p,j,x),D.anomaly(p),3,-2,V.ket(s)))
        self.assertEqual(D.anomaly(13),0)
        self.assertEqual([p for p in range(1,50) if D.anomaly(p)==0],[13])
        for a in range(1,30):
            L,g=D.rank_compat(a);self.assertEqual(L==g,a==2)
        for w in ((1,),(2,),(3,),(2,2),(1,3),(1,2),(8,16),(16,8)):
            rank=D.word_anomaly(w)
            L=lambda j,x:D.word_L(w,j,x)
            v=V.ket(D.word_vacuum(w))
            self.assertEqual(V.comm(lambda x:L(2,x),lambda x:L(-2,x),v),V.scale(v,Q(rank["c"],2)))
            sig=D.word_anomaly(D.C.sigma(w))
            self.assertEqual(sig["c"],10*(rank["n"]-rank["V"]))
        self.assertEqual(D.word_anomaly((1,3))["c"],0)
        self.assertIsNone(D.loop((1,3)))
        self.assertEqual(D.word_anomaly((2,))["c"],0)
        self.assertEqual(D.word_anomaly(D.C.sigma((2,)))["c"],-10)

    def test_orientation_and_coevaluation(self):
        s=(((0,2),),((0,1),))
        for dl,dr in ((1,1),(2,1),(2,2),(13,13)):
            for m,n in ((1,-1),(2,-2),(3,1),(-2,1)):
                glue=lambda j,x:V.tensor_matter(dl,dr,j,x)
                both=lambda j,x:V.tensor_matter(dl,dr,j,x,glue=False)
                self.assertFalse(V.vir_residual(glue,dl-dr,m,n,V.ket(s)))
                self.assertFalse(V.vir_residual(both,dl+dr,m,n,V.ket(s)))
        for d,N in ((1,5),(2,4),(3,3)):
            g=V.coeval(d,N)
            self.assertEqual(sum(v*v*V.norm(a)*V.norm(b) for (a,b),v in g.items()),len(g))
            for m in range(-3,4):
                seam=V.seam_action(d,m,g)
                self.assertTrue(all(max(V.level(a),V.level(b))>N for a,b in seam))
                if m:self.assertTrue(seam)
                else:self.assertFalse(seam)
        # Paired/unpaired source is not determined by oscillator levels.
        self.assertEqual(V.seam_action(1,0,V.ket(((),()))),{})
        for a,b in product(range(-5,6),repeat=2):
            e,o=D.fold_pair(a,b)
            self.assertEqual(D.unfold_pair(e,o),(a,b))
            self.assertEqual(Q(e*e+o*o,2),a*a+b*b)

    def test_signed_marks_and_root_loop(self):
        rng=random.Random(4321)
        for n in range(1,5):
            for w in product(range(1,4),repeat=n):
                for q in (-2,-1,0,1):
                    r=D.decode_signed(*D.signed_report(w,q))
                    self.assertEqual(D.signed_trace(r["x"],n),(w,r["states"]))
                    self.assertEqual(r["states"][-1],r["y"])
                    self.assertEqual((r["x"]>0),(q>=0))
        for _ in range(100):
            x=(2*rng.randrange(2**40)+1)*rng.choice((-1,1))
            n=rng.randrange(1,20);w,xs=D.signed_trace(x,n)
            a=D.GT.address(D.GT.mark(w));q=((x-1)//2-a["U"])//a["word"].P
            z=D.decode_signed(*D.signed_report(w,q))
            self.assertEqual(z["states"],xs)
        for n in range(1,8):
            for A in range(n,2*n+1):
                for w in D.GT.compositions(A,n):
                    x=D.loop(w)
                    if x:
                        self.assertEqual(x["L1"]==-x["E"],x["x"]==1)
                        self.assertEqual(D.word_anomaly(w)["c"]==0,x["x"]==1)
        for k in range(1,10):
            x=D.loop((2,)*k);r=D.root_lift(k)
            self.assertEqual((x["L"],x["L1"],x["E"]),(r["L"],r["L1"],r["E"]))
            self.assertEqual(x["mark"].C,r["C"])
            self.assertEqual(D.root_then(r,D.root_lift(-k)),D.root_lift(0))
        self.assertEqual(D.root_lift(1)["L1"],13)
        self.assertEqual(D.root_lift(2)["L1"],26)
        l,r=D.signed_report((1,2),-1)
        with self.assertRaises(ValueError):D.decode_signed(l,(*r[:2],0))

    def test_marked_virasoro_alias_and_spoof(self):
        from dataclasses import replace
        a,b=D.event((8,16),-3),D.event((16,8),-3)
        self.assertNotEqual(a,b)
        self.assertEqual((a.V,a.n,a.L,a.L1,a.E),(b.V,b.n,b.L,b.L1,b.E))
        self.assertNotEqual(a.C,b.C)
        self.assertNotEqual(a.states,b.states)
        for e in (a,b,D.event((2,),0)):
            x=(e,D.word_vacuum(e.word));q=V.ket(x)
            c=D.word_anomaly(e.word)["c"]
            self.assertFalse(V.vir_residual(D.marked_L,c,2,-2,q))
            self.assertTrue(all(tag==e for tag,_ in D.marked_L(-2,x)))
        with self.assertRaises(ValueError):
            D.marked_L(-2,(replace(a,C=b.C),D.word_vacuum(a.word)))
        root=D.event((2,),0)
        x=(root,root,(),())
        self.assertFalse(V.vir_residual(D.marked_seam,0,2,-2,V.ket(x)))
        self.assertTrue(all(l==r==root for l,r,_,_ in D.marked_seam(-2,x)))
        with self.assertRaises(ValueError):D.marked_seam(0,(a,b,(),()))

    def test_phase_gamma_and_native_ports(self):
        for a,b in product(range(24),repeat=2):
            self.assertEqual(D.mul24(D.zeta(a),D.zeta(b)),D.zeta(a+b))
        self.assertNotEqual(D.zeta(12),D.ONE)
        self.assertEqual(D.zeta(24),D.ONE)
        root=D.C.carrier((2,))
        self.assertEqual(root["lift"].char(),-root["L"]%24)
        src=D.C.native_source()
        for w in ((2,), (1,2),(8,16),(16,8),(3,1,2,4,2)):
            for q in (-4,0,7):
                g=D.signed_gamma(w,q,((0,1),(0,2),(1,1)))
                z=g["record"]
                self.assertEqual(z["states"],tuple(g["signed"]["x"]))
                p=D.signed_ports(w,q,src)
                self.assertEqual(p["q"],q)
                self.assertEqual((p["x"],p["y"]),(z["x"],z["y"]))
        a,b=(8,16),(16,8)
        z1=D.C.carrier(a);z2=D.C.carrier(b)
        self.assertEqual(z1["lift"],z2["lift"])
        self.assertNotEqual(z1["mark"].C,z2["mark"].C)

if __name__=="__main__":unittest.main()
