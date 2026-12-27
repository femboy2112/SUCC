import random
import unittest
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/
    "research/2026-12-26/principia_gaussianae_transportationis"))
import gaussiana as G

class GaussianaTests(unittest.TestCase):
    def test_ramification_and_norm(self):
        self.assertEqual(G.power(G.II,2),G.scale(G.ONE,-1))
        self.assertEqual(G.add(G.add(G.power(G.W,2),G.W),G.ONE),G.ZERO)
        self.assertEqual(G.power(G.ZETA,12),G.ONE)
        self.assertEqual(G.power(G.ZETA,3),G.II)
        self.assertEqual(G.power(G.ZETA,4),G.W)
        self.assertEqual(G.mul(G.scale(G.ONE,3),G.power(G.ALPHA,2)),
                         G.scale(G.mul(G.power(G.ZETA,5),G.power(G.BETA,2)),2))
        for V in range(1,22):
            for n in range(1,V+1):
                m=G.mark((V-n+1,)+(1,)*(n-1));r=G.ramified(m)
                self.assertEqual(r["split"][0]**2-r["split"][1]**2,m.P*m.H)
        # Multiplying before norm differs from adding filtered amplitudes.
        z=G.add(G.ALPHA,G.scale(G.ONE,F(1,2)))
        self.assertEqual(G.real(G.mul(z,G.conj(z))),F(13,4))
        self.assertNotEqual(F(13,4),F(5,2))

    def test_codec_and_rational_closure(self):
        keys=set()
        for n in range(1,6):
            for a in product(range(1,5),repeat=n):
                m=G.mark(a)
                self.assertNotIn(m,keys);keys.add(m)
                self.assertEqual(G.decode(m),a)
                ar=G.address(m)
                self.assertEqual(ar["word"].replay(0),ar["W"])
                self.assertEqual(G.rooted_stabilizer(m),all(v==2 for v in a))
                c=G.cycle(m)
                if c["cycle"]:self.assertEqual(c["candidate"],1)
        # Physically plausible-looking integer fixed point, but no legal carry.
        fake=G.Mark(5,3,25)
        self.assertEqual(fake.gauss()["fixed"],5)
        self.assertTrue(G.extremes(5,3)[0]<=fake.C<=G.extremes(5,3)[1])
        with self.assertRaises(ValueError):G.decode(fake)
        with self.assertRaises(ValueError):G.cycle(fake)

    def test_commutation_and_order(self):
        a,b=G.mark((1,3)),G.mark((3,1))
        self.assertEqual(G.ramified(a)["cross"],G.ramified(b)["cross"])
        self.assertEqual(a.chart().b,b.chart().b)
        self.assertNotEqual(a.C,b.C)
        self.assertEqual(G.swap_delta(1,3),-6)
        rng=random.Random(809)
        for _ in range(100):
            a,b=rng.randrange(1,20),rng.randrange(1,20)
            p=tuple(rng.randrange(1,10) for _ in range(4))
            s=tuple(rng.randrange(1,10) for _ in range(4))
            self.assertEqual(G.swap_delta(a,b,p,s),G.mark(p).P*G.mark(s).H*(2**a-2**b))

    def test_native_chronology(self):
        rng=random.Random(250)
        for x in (1,3,5,165,27,2**65-1,*[2*rng.randrange(2**20)+1 for _ in range(40)]):
            n=rng.randrange(1,12)
            H=G.history(x,n,F(3,2),F(2,5))
            y=x
            for a,z,m in zip(H["history"]["labels"],H["history"]["x"][1:],H["marks"][1:]):
                y,v=G.LC.literal(y);self.assertEqual((y,v),(z,a))
                self.assertEqual(m.on(x),z)
            self.assertEqual(H["marks"][-1].chart().signed(x),F(x-y,x+y))
        self.assertTrue(G.rooted_stabilizer(G.mark((2,)*40)))
        self.assertFalse(G.rooted_stabilizer(G.mark((4,)*40)))

    def test_native_talisman(self):
        source=list(G.DB.CC.talisman_rows(G.DB.TC.SK.CT.birth_bound(4)))[-1]
        for n in (1,2,3,4):
            for a in product((1,2,5),repeat=n):
                m=G.mark(a);r=G.native_port(m,source)
                self.assertEqual(r["decoded"],m.C)
                self.assertEqual(r["modulus"],m.P*m.H)
        for x in (1,3,165,27):
            h=G.history(x,17,covariance=False)["history"]
            self.assertEqual(G.TS.talisman(h,source)["packet"]["decoded"],h["D"][-1])

    def test_shifted_debt_envelope(self):
        from itertools import permutations
        for a in ((1,4,2,7),(2,2,3,4),(1,1,1,5)):
            for m in (1,5,11,101):
                r=G.envelope(a,m)
                self.assertLessEqual(r["grouped"],r["balanced"])
                for b in set(permutations(a)):
                    self.assertEqual(G.envelope(b,m)["grouped"],r["grouped"])
        a=(1,2,1,2,1,2,2,2)
        r=G.envelope(a,11)
        self.assertEqual(r["uniform"],F(6377292,6436343))
        self.assertGreater(r["coarse"],1)
        self.assertEqual(r["debt"],0)
        z=G.descent_probe(27643,8)
        self.assertEqual(z["labels"],list(a))
        self.assertEqual(z["terminal"],22141)
        for x in (1,3,5,7,9):
            self.assertIn(1,G.LC.raw_history(x,20)[0])
        for n in (1,8,64):
            xs,aa=G.LC.raw_history(2**(n+1)-1,n)
            self.assertEqual(aa,[1]*n)
            self.assertEqual(G.envelope(aa,11)["debt"],5*n)
        rng=random.Random(11)
        for i in range(200):
            G.descent_probe(2*rng.randrange(2**25)+1,rng.randrange(0,30))

    def test_seam_and_guard(self):
        fake=G.sew([1,9],1)
        self.assertEqual(fake["delta"],[8,-6])
        self.assertEqual(fake["J"],[0,32,0])
        self.assertFalse(fake["faithful"])
        self.assertEqual(fake["energy"],1024)
        r=G.sew([7,11,17,13,5],1)
        self.assertTrue(r["faithful"])
        self.assertEqual(r["energy"],0)
        # Finite word guard independent of direct trajectory minima bank.
        bank=G.cycle_bank(10)
        self.assertEqual(sum(row["words"] for row in bank),8967)
        self.assertFalse(any(row["integer_cycles"] for row in bank))

if __name__=="__main__":unittest.main()
