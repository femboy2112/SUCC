from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from random import Random
import importlib.util,sys,unittest
ROOT=Path(__file__).resolve().parents[3]


def load(name,path):
    s=importlib.util.spec_from_file_location(name,ROOT/path)
    m=importlib.util.module_from_spec(s);sys.modules[s.name]=m;s.loader.exec_module(m);return m


EX=load("ex_solenoid","research/2026-12-30/principia_exterioris_solenoidis/exterior.py")
SF=load("ex_native_sf","research/2026-12-27/principia_solenoidis_fibonacciani/fibonacci_solenoid.py")
RH=load("ex_native_rh","research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
RHB=RH.RHB
E,U,V=EX.E,EX.U,EX.V


class ExteriorSolenoid(unittest.TestCase):
    def test_chiral_norm_and_native_ramification(self):
        self.assertEqual(U+V,EX.ONE);self.assertEqual(U*V,EX.ONE)
        self.assertEqual(U.conj(),V);self.assertEqual(U.wedge(V),-1)
        for a,b in product(range(-9,10),repeat=2):
            z=E(a,b);d=EX.norm_marks(z)
            self.assertEqual(d["beta"],SF.beta_depth(a,b))
            self.assertEqual((z*U).wedge(z*V),-z.norm())
            self.assertEqual(EX.unchiral(EX.chiral(a,b)),(a,b))
            self.assertEqual(EX.act(EX.multiplication(z),U),z*U)
        z=E(Q(9,4),Q(-3,4))
        self.assertEqual(EX.norm_marks(z)["beta"],EX.vp(z.norm(),3))

    def test_ramified_kernel_exhaustive_and_scalar_restriction(self):
        for ell in range(1,6):
            m=ell//2;q=3**m
            reps=tuple(E(a,b) for a in range(q*(3 if ell%2 else 1)) for b in range(q))
            self.assertEqual(len(reps),3**ell)
            for a,b in product(range(-2,3),repeat=2):
                z=E(a,b);K=EX.ramified_kernel(z,ell)
                k=sum(1 for w in reps if (d:=EX.beta_depth(z*w)) is None or d>=ell)
                self.assertEqual(k,K["kernel"])
                for w in reps[::max(1,len(reps)//5)]:
                    EX.ramified_transport(z,w,ell)
            scalar=K["scalar_conductor"]
            self.assertEqual(scalar,3**((ell+1)//2))
            self.assertEqual(scalar*K["restriction_multiplicity"],3**ell)
            self.assertEqual(EX.beta_depth(E(scalar,0)),2*((ell+1)//2))
        for m in range(1,5):
            q=3**m
            z=E(7,4);w=E(3,-2);t=EX.BETA.scale(q)
            self.assertEqual(EX.deck_wedge(z,w,m,odd=True)["determinant"],
                             EX.deck_wedge(z+t,w,m,odd=True)["determinant"])
            # extra odd digit nonzero as vector, invisible as exterior.
            self.assertEqual(EX.beta_depth(E(q,0)),2*m)
            self.assertEqual(EX.deck_wedge(E(q,0),E(0,1),m,odd=True)["determinant"],0)
            with self.assertRaises(ValueError):EX.deck_wedge(E(Q(1,3),0),w,m)

    def test_quotient_obstruction_and_fibonacci_rank_parity(self):
        for m in range(1,5):
            self.assertEqual(EX.paired_cover(EX.ONE,m)["paired"],EX.ZERO)
            self.assertEqual(EX.paired_cover(E(Q(1,2),0),m)["orders"][2],2)
            # two paired equivalent first operands, different exterior classes
            self.assertEqual(EX.paired_cover(E(),m)["paired"],EX.paired_cover(E(1,0),m)["paired"])
            a=E(0,Q(1,2))
            self.assertNotEqual(EX.paired_cover(E(EX.ZERO.wedge(a),0),m)["paired"],
                                EX.paired_cover(E(EX.ONE.wedge(a),0),m)["paired"])
            for k in (1,2,3,8,8*3**(m-1)):
                M=SF.matpow(SF.F,k)
                self.assertEqual(EX.determinant(M),(-1)**k)
            self.assertEqual(SF.rank_period(m),8*3**(m-1))
        self.assertEqual(EX.paired_cover(E(Q(1,8),0),3)["orders"][2],8)

    def test_marked_convolution_and_chronological_area(self):
        A=EX.Central(U);B=EX.Central(V)
        self.assertEqual(A.then(B).z,B.then(A).z)
        self.assertEqual(A.then(B).s,-1);self.assertEqual(B.then(A).s,1)
        self.assertEqual(A.then(B).then(A.inverse()).then(B.inverse()).s,-2)
        folded,j=EX.central_convolution(((A,1),),((B,1),))
        self.assertEqual(folded,((A.then(B),Q(1)),));self.assertEqual(len(j),1)
        rng=Random(97021)
        for _ in range(80):
            x,y,z=[EX.Central(E(rng.randrange(-10,11),rng.randrange(-10,11)),rng.randrange(-5,6)) for i in range(3)]
            self.assertEqual(x.then(y).then(z),x.then(y.then(z)))
            self.assertEqual(x.scale(Q(3,2)).then(y.scale(Q(3,2))),x.then(y).scale(Q(3,2)))

        for n in range(1,6):
            for w in product((1,2,3),repeat=n):
                mark=EX.Word.from_labels(w).compare_native(SF.Mark.word(w))
                zlist=[EX.Word.letter(a).z.scale(2**sum(w[:i])*3**(n-i-1)) for i,a in enumerate(w)]
                expected=sum((x.wedge(y) for i,x in enumerate(zlist) for y in zlist[i+1:]),Q(0))
                self.assertEqual(mark.S,expected)
                k=n//2
                self.assertEqual(mark,EX.Word.from_labels(w[:k]).then(EX.Word.from_labels(w[k:])))
        for a,b in product(((1,),(2,),(3,),(1,2),(2,1),(1,2,1)),repeat=2):
            w,v=map(EX.Word.from_labels,(a,b))
            e=EX.order_seam(w,v)
            self.assertEqual(e["raw"]==0,a+b==b+a)
    
    def test_actual_central_gamma_and_real_area(self):
        for x in (1,3,7,27,31,703):
            fs,_=RH.EA.history((x-1)//2,28)
            w=fs[-1].word.labels
            t=EX.word_area_tape(w,x)
            raw=tuple(f.S for f in t["words"])
            self.assertEqual(RHB.gamma(t["impulses"],1,9),raw)
            self.assertEqual(RHB.gamma(raw,-1,9),t["impulses"])
            self.assertEqual(tuple(t["states"]),tuple(f.x for f in fs))
            self.assertLessEqual(abs(t["area"][-1]),t["bound"])
        with self.assertRaises(ValueError):EX.word_area_tape((2,),3)

    def test_native_fibonacci_exterior_lift(self):
        ww,mm=SF.fibonacci_blocks(15)
        w=[EX.Word.from_labels(a).compare_native(b) for a,b in zip(ww,mm)]
        for k in range(2,16):
            a=EX.order_seam(w[k],w[k-1])
            self.assertEqual(a["commutator"],SF.quarter_commutator(mm[k],mm[k-1])[0])
            self.assertEqual(a["normalized"],Q((-1)**k,8))
            self.assertEqual(EX.paired_cover(w[k].normalized.z,2)["orders"][2],w[k].P)
            self.assertEqual(w[k].normalized.z.trace(),mm[k].c)
        for k in range(2,15):
            self.assertEqual(w[k+1],w[k].then(w[k-1]))

    def test_exterior_paid_origin_unequal_clock_and_equal_rank(self):
        for h in (1,2,4):
            f=SF.relay_family(h)
            a,b=map(EX.Word.from_labels,(f["w"],f["u"]))
            e=EX.equal_rank(a,b)
            self.assertTrue(e["compatible"]);self.assertEqual(e["source_gap"],2)
            self.assertEqual(e["area"],(a.P-a.H)*a.H)
        mo=RH.bank_cut(27,37)["receipt"]
        e=EX.origin_exterior(mo["left"],mo["right"])
        self.assertEqual(e["source_gap"],12)
        n=mo["left"].word.n+mo["right"].word.n;m=4
        q=3**(n+m)
        self.assertEqual(EX.decode_origin(int(e["raw"])%q,n,m,26),12)
        self.assertEqual(EX.decode_origin(int(-e["raw"])%q,n,m,26),-12)
        with self.assertRaises(ValueError):EX.decode_origin(int(e["raw"])%(3**(n+1)),n,1,26)

    def test_bipolar_current_exterior_and_silent_secondary(self):
        rng=Random(23981)
        cases=[(27,1,42),(703,1,64),(10087,1,82),(1,1,6),(31,3,14)]
        cases +=[(2*rng.randrange(1,2**24)+1,rng.randrange(1,4),rng.randrange(5,28)) for _ in range(45)]
        for x,h,n in cases:
            t=RHB.self_lag(x,h,n);r=EX.pp_tape(t)
            self.assertEqual(r["height"],t.correction_height**2)
            for a in r["marks"]:
                e=a["crossing"]
                self.assertEqual(a["before2"],RHB.shells(e.delta,2,6))
                self.assertEqual(a["after3"],RHB.shells(e.next_delta,3,4))
                self.assertEqual(EX.vp(a["anti_before"]["norm"],3),1+2*e.ternary)
        for R in (1,3,5,8):
            d=RH.silent_prefix(R);x=d["source"];N=d["cut"]
            a=EX.pp_crossing(d["pulse"])
            self.assertEqual(EX.vp(a["local_area"],2),2*R)
            self.assertEqual(EX.vp(a["local_area"],3),-4)
            self.assertEqual([(v.source,v.depth) for v in RH.inverse_census(d["terminal"],x,N)],[(x,N)])
        e=RHB.crossing(3,13);self.assertTrue(e.merged)
        self.assertEqual(EX.pp_crossing(e)["local_area"],0)


if __name__=="__main__":unittest.main()
