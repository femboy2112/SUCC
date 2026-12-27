import random
import unittest
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1] /
    "research/2026-12-26/principia_totientis_signatae"))
import totient as T


class SignedTotientTests(unittest.TestCase):
    def test_prime_gamma(self):
        for N in range(1,150):
            phi,psi=T.phi_psi(N)
            self.assertEqual(phi,sum(gcd(i,N)==1 for i in range(1,N+1)))
            for s in (1,2,3):
                r=T.parity_bank(N,s)
                self.assertEqual(r["signed"],F(phi,psi)**s)
                self.assertEqual(sum(r["joint"].values()),1)
        for N in range(1,35):
            r=T.projective_counts(N)
            # Independent count via all primitive pairs and local unit orbit normalization.
            cells={}
            for a in range(N):
                for b in range(N):
                    if gcd(gcd(a,b),N)!=1:continue
                    key=tuple(int(b%p==0) for p in T.prime_factors(N))
                    cells[key]=cells.get(key,0)+1
            self.assertEqual({k:v//r["phi"] for k,v in cells.items()},r["bank"])
        self.assertEqual(T.projective_counts(6)["plus"],7)
        self.assertEqual(T.projective_counts(6)["minus"],5)
        self.assertEqual(T.parity_bank(6)["signed"],F(1,6))
        self.assertEqual(T.parity_bank(72)["signed"],F(1,6))
        self.assertEqual(T.parity_bank(6,2)["signed"],F(1,36))
        self.assertNotEqual(T.parity_bank(6,2)["signed"],T.parity_bank(6,2)["collision"])
        # Perfectly shared parity, same marginals as p=2, not independent.
        self.assertNotEqual(F(2,3)+F(1,3),T.cayley(F(1,2))**2)
        self.assertEqual(T.cayley(T.cayley(F(1,2))),F(1,2))

    def test_haar_coupled_gamma(self):
        r=T.haar_gamma_signs(F(1,3))
        self.assertEqual((r["V"],r["n"],r["joint"],r["independent"]),
                         (F(3,5),F(1,2),F(3,4),F(3,10)))
        for s in (1,2,3):
            for q in (F(1,3),F(1,2),F(3,4)):
                cells,tail=T.haar_finite_probe(q,s,5,5)
                # Unresolved mass is kept exactly; no fictional assignments.
                self.assertEqual(sum(cells.values())+tail,1)

    def test_affine_group(self):
        rng=random.Random(1226)
        for _ in range(250):
            marks=[T.Chart.of(rng.randrange(1,100),rng.randrange(1,100),
                              rng.randrange(-100,101)) for i in range(3)]
            a,b,c=marks
            self.assertEqual(a.then(b).then(c),a.then(b.then(c)))
            self.assertEqual(a.then(a.inverse()),T.Chart())
            h,k=a.affine();j,l=b.affine()
            self.assertEqual(a.then(b).affine(),(h*j,j*k+l))
        a,b=T.Chart.of(2,3,1),T.Chart.of(8,3,1)
        self.assertEqual(a.then(b).b,b.then(a).b)
        self.assertNotEqual(a.then(b).k,b.then(a).k)

    def test_native_chronology(self):
        rng=random.Random(771)
        for x in (1,3,5,165,27,2**80-1,*[2*rng.randrange(2**30)+1 for _ in range(70)]):
            n=rng.randrange(1,19)
            h=T.history(x,n)
            y=x
            for a,z in zip(h["labels"],h["x"][1:]):
                v=3*y+1
                self.assertEqual(v//2**a,z)
                self.assertEqual(v%2**a,0)
                self.assertEqual(z%2,1)
                y=z
            self.assertEqual(h["charts"][-1].signed(x),F(x-y,x+y))
            self.assertEqual(h["R"][-1],h["word"].P*(y-1))

    def test_hostile_carry_and_root(self):
        h=T.history(165,17)
        self.assertGreater(h["charts"][-1].b,0)
        self.assertEqual(h["charts"][-1].signed(165),F(-1,166))
        self.assertEqual(h["D"][-1],-2*h["word"].P)
        self.assertEqual(T.tail_threshold(h["word"]),1)
        c=T.cylinder_certificate(h["word"],32,128)
        self.assertEqual(c["exceptions"],[(0,165,1)])
        for n in (1,4,20):
            root=T.history(1,n)
            m=2*4**n+1
            other=T.history(m,n)
            self.assertEqual(root["charts"],other["charts"])
            self.assertEqual(root["charts"][-1].b,root["charts"][-1].k)
            self.assertEqual(root["D"][-1],0)
            self.assertGreater(other["D"][-1],0)
            self.assertNotEqual(other["R"][-1],0)
        grow=T.history(2**81-1,80)
        self.assertEqual(grow["labels"],[1]*80)
        self.assertLess(grow["charts"][-1].b,0)

    def test_talisman_and_merger(self):
        src=list(T.DB.CC.talisman_rows(T.DB.TC.SK.CT.birth_bound(4)))[-1]
        for x,n in ((3,0),(1,4),(165,17),(7,5),(27,25),(5,1)):
            h=T.history(x,n)
            p=T.talisman(h,src)
            self.assertEqual(p["packet"]["decoded"],h["D"][-1])
            self.assertEqual(p["signed"],h["charts"][-1].signed(x))
        # Discover authentic nontrivial mergers from inherited bank.
        tables=T.PP.inverse_bank(3,5)
        found=0
        for v in tables[-1].values():
            for w in v:
                for u in tables[2].get(w.W%9,[]):
                    for q in (0,1,100):
                        r=T.co_terminal(w,u,q)
                        self.assertEqual(r["signed"],F(r["x"]-r["y"],r["x"]+r["y"]))
                        found+=1
        self.assertGreater(found,0)

    def test_cover(self):
        hits,rows=T.cover(10,8,32,128)
        for w,c in hits:
            self.assertIsNotNone(c)
            q=c["threshold"]
            self.assertGreater(w.source(q),w.target(q))
            for k,x,n in c["exceptions"]:
                self.assertEqual(T.finite_descent(x,n),n)
        self.assertEqual(rows[-1]["mass"],sum((F(1,w.P) for w,c in hits),F()))
        # Independent cylinder disjointness via prefix-free labels.
        labels={w.labels for w,c in hits}
        self.assertTrue(all(a[:i] not in labels for a in labels for i in range(len(a))))
        # Disabled exception patch leaves root cylinder unresolved.
        self.assertGreater(T.cover(1,8,32,128)[1][-1]["mass"],
                           T.cover(1,8,0,128)[1][-1]["mass"])


if __name__=="__main__":
    unittest.main()
