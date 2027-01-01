import unittest
from fractions import Fraction as F
from random import Random
from itertools import product
from observational_succ.talisman_transcendence import *
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.duck_bbp import lifted_orbit

class TranscendenceTest(unittest.TestCase):
    def test_native_cofinal_and_tower(self):
        qs=(3,5,7,9,15,27,49,81,101,105,125,143)
        w=tuple((q,*odd_cofinal(q)) for q in qs)
        T=conductor_tower(max(r[1] for r in w))
        for q,n,taps,r in w:
            self.assertEqual((T[n].taps,T[n].force),(taps,r))
            self.assertEqual(T[n].D%q,0)
        for a,b in zip(T,T[1:]):
            self.assertEqual(b.D%a.D,0)
            self.assertEqual(b.scaled,16*b.ratio*a.scaled+b.increment)
        for n in (0,1,9,len(T)-1):
            self.assertEqual(F(T[n].scaled,T[n].D),lifted_orbit(n))
        self.assertRaises(ValueError,odd_cofinal,16)

    def test_gamma_duality(self):
        for a in range(15):
            for x in range(315):
                b=gamma_inject(15,45,a,3)
                c=gamma_inject(45,315,b,2)
                self.assertEqual(c,gamma_inject(15,315,a,5))
                y=gamma_dual(15,315,x,5)
                self.assertEqual(y,gamma_dual(15,45,gamma_dual(45,315,x,2),3))
                self.assertEqual(F(c*x,315)%1,F(a*y,15)%1)
                self.assertEqual(untwist(15,y,4),untwist(315,x,9)%15)

    def test_zeno_prefix(self):
        A=(0,0,1,2);B=(0,0,1,3);C=(0,1,0,0)
        self.assertEqual(zeno_distance(A,B,16),F(1,16**3))
        self.assertLessEqual(zeno_distance(A,C,16),max(zeno_distance(A,B,16),zeno_distance(B,C,16)))

    def test_integer_moment_mutation(self):
        rng=Random(1097)
        for _ in range(100):
            S=rng.randrange(1,100);h=rng.randrange(1,90);L=rng.randrange(1,6)
            a=alias_moments(S,h,L)
            v=tuple(h*16**j for j in range(L))
            m1=sum((x-y)%S==0 for x,y in product(v,repeat=2))
            m2=sum((w+x-y-z)%S==0 for w,x,y,z in product(v,repeat=4))
            self.assertEqual((a["first_alias"],a["second_alias"]),(m1,m2))
        bad=alias_moments(3,1,4)
        self.assertIsNone(bad["mean"])
        self.assertIsNone(bad["second"])
        good=alias_moments(100003,17,4)
        self.assertEqual(good["mean"],F(1,4))
        self.assertEqual(good["second"],F(28,256))
        # Mean diagonal alone is not fourth moment: 1,16,256 mod 7
        search=[alias_moments(s,1,3) for s in range(3,70,2)]
        self.assertTrue(any(x["mean"] is not None and x["second"] is None for x in search))

    def test_period_partition(self):
        for S in range(1,90,2):
            for k in (1,2,3,5):
                L=9;p=clipped_period(S,k,L)
                for i,j in product(range(L),repeat=2):
                    self.assertEqual((k*16**i-k*16**j)%S==0,(i-j)%p==0)
        self.assertRaises(ValueError,clipped_period,16,1,9)

    def test_native_coarse_lock(self):
        o=Overlap.replay(certified_bank(1664));B=o.start;b=B//8;N=18;t=3;K=3;L=7
        D=historical_conductor(o,B);Db=historical_conductor(o,b)
        a=coarse_report(D,o.Q,Db,N,t,K,L)
        self.assertEqual(a["mu"],F(K*3,N))
        self.assertTrue(all(z[3]["degree_safe"] for z in a["records"]))
        P,marks=reserve_primes(B,b,D,a["E"])
        self.assertEqual(a["S"]%P,0)
        lock=coarse_lock(o,B,b,N,t,K)
        self.assertEqual(lock.offset_numerator%a["E"],0)
        self.assertTrue(lock.delta%1)
        self.assertGreater(a["E"],o.Q)
        other=coarse_lock(o,B,b,N,t,K,coset=o.Q)
        self.assertEqual(other.offset_numerator%a["E"],o.Q)
        self.assertGreater(other.block_energy_lower,F(9,10))
        x=selected_energy(o,B,N,t,K,L,scaled=lock.tape)
        self.assertGreater(x["energy"][0],F(9*K,10))
        self.assertGreaterEqual(x["energy"][1],K*lock.block_energy_lower)
        self.assertEqual(x["blocks"][-1][1],N)
        path=selected_shell_path(conductor_tower(B),o.Q,x,B,K,L)
        self.assertEqual(path["first"],(a["mu"],a["mu"]))
        self.assertGreaterEqual(path["positive"][1],x["energy"][0]-a["mu"])
        self.assertTrue(all(v==L for v in path["levels"][b][-1]))
        self.assertRaises(ValueError,coarse_lock,o,B,b,N,t,K,1)

if __name__=="__main__":unittest.main()
