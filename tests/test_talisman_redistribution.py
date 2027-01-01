import unittest
from fractions import Fraction as F
from random import Random
from observational_succ.talisman_redistribution import *
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_extension import literal_force_lock

class RedistributionTest(unittest.TestCase):
    def test_force_and_alias(self):
        for B,N,h in [(7,3,1),(100,16,65536),(100,16,10**11),(19,20,16)]:
            c=force_contrast(B,N,h)
            self.assertGreater(c.raw_lower,0)
            self.assertLessEqual(c.q_lower,c.q_upper)
            if c.alias_free:
                self.assertLessEqual(c.raw_lower,c.compensator_upper)
            v=phase_variance_band(tuple((x,x) for x in c.turns))
            self.assertLessEqual(v[0],c.q_upper)
            self.assertGreaterEqual(v[1],c.q_lower)

    def test_alias_null(self):
        from math import lcm
        h=lcm(*(x.denominator for n in range(7,12) for x in lanes(n)))
        c=force_contrast(7,6,h)
        self.assertFalse(c.alias_free)
        self.assertEqual(c.q_lower,0)
        self.assertEqual(c.raw_lower,0)

    def test_cage_exact_bruteforce(self):
        rng=Random(997)
        for _ in range(200):
            Q=rng.randrange(1,10);D=Q*rng.randrange(1,80)
            b=rng.randrange(Q);h=rng.randrange(1,70);r=rng.randrange(1,4)
            u=F(rng.randrange(-100,100),97);eps=F(1,64)
            c=cage_screen(D,Q,b,h,r,eps,(u,u))
            hits=0
            for a in range(b,D,Q):
                x=(h*(F(a,D)+u))%1
                for j in range(15):
                    y=F(j,15)
                    if all(abs((16**i*x-y+F(1,2))%1-F(1,2))<=eps for i in range(r)):
                        hits+=1;break
            self.assertEqual(c.possible,hits)
            self.assertEqual(c.certain,hits)
            self.assertLessEqual(hits,c.upper)
            c2=cage_screen(D,Q,b,h,r,eps,(u-F(1,10**5),u+F(1,10**5)))
            self.assertLessEqual(c2.certain,hits)
            self.assertGreaterEqual(c2.possible,hits)

    def test_boundary_and_mutation(self):
        eps=F(1,64);r=5;eta=eps/16**(r-1)
        for shift,expected in [(eta,1),(eta+eta/100,0),(-eta,1)]:
            c=cage_screen(1,1,0,1,r,eps,(F(2,15)+shift,)*2)
            self.assertEqual(c.possible,expected)
        self.assertEqual(cage_screen(3,1,0,1,5,eps,(F(0),F(2))).possible,3)
        self.assertRaises(ValueError,cage_screen,3,2,0,1,5,eps,(F(0),F(0)))

    def test_coherence_run(self):
        self.assertEqual(coherence_run(100,F(0)),(0,100,F(1,60)))
        self.assertEqual(coherence_run(100,F(1,100))[1:],(0,None))
        self.assertEqual(coherence_run(100,F(1,1000000))[1],100)

    def test_native_including_wrong_origin(self):
        o=Overlap.replay(certified_bank(1120));B=o.start
        N=17;t=3;L=7
        lock=literal_force_lock(o,16,N-1+t)
        a=native_contrast(o,B,N,t,2,L)
        b=native_contrast(o,B,N,t,2,L,scaled=lock.scaled)
        self.assertEqual(tuple(x[1:3] for x in a["aggregate"]),tuple(x[1:3] for x in b["aggregate"]))
        self.assertEqual(a["blocks"][-1][1],N)
        for row in b["aggregate"]:
            self.assertLess(row[-1][2][1],F(1,20))
        c=native_cage(o,B,16**t,8,scaled=lock.scaled)
        self.assertEqual(c[1].certain,1)
        self.assertGreater(c[0].possible,0)
        # Exact bank compatible alternate seed, not an independent source.
        self.assertNotEqual(c[-2],c[-1])

if __name__=="__main__":
    unittest.main()
