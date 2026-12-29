from fractions import Fraction as F
from math import gcd
from random import Random
import unittest

from observational_succ.talisman_holography import (
    bernoulli_numbers,bernoulli_polynomial,boundary,power_sum,moments,pascal_report,
    pascal_recover,power_to_pascal,recover_power,translate,gamma_rebase,native_boundary,word_fiber,native_word_fiber,
    prouhet,gram,gram_inverse,projection_from_moments,exact_projection,projection_energy,
    integer_power,birth_taylor_error,rank_dual,resolution_bound,native_resolution,
)
from observational_succ.talisman_activation import alias_safe_age,power_age,tail_intervals,quantized_intervals
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_realization import completion_seam_control,realize
from observational_succ.talisman_memory import completed_words


class HolographyTests(unittest.TestCase):
    def test_bernoulli_zeta_and_finite_jets(self):
        self.assertEqual(bernoulli_numbers(6),(1,F(-1,2),F(1,6),0,F(-1,30),0,F(1,42)))
        self.assertEqual(tuple(boundary(k,1) for k in range(6)),(F(-1,2),F(-1,12),0,F(1,120),0,F(-1,252)))
        self.assertEqual(boundary(0,0),F(1,2))
        for k in range(9):
            for a,b in ((0,1),(0,17),(3,19),(29,43)):
                self.assertEqual(power_sum(k,a,b),sum(j**k for j in range(a,b)))
            x=F(7,5)
            self.assertEqual(bernoulli_polynomial(k+1,x+1)-bernoulli_polynomial(k+1,x),(k+1)*x**k)

    def test_pascal_reconstruction_and_translation(self):
        rng=Random(180)
        for N in (1,4,11,23):
            w=tuple(F(rng.randrange(-17,19),7) for _ in range(N))
            self.assertEqual(pascal_recover(pascal_report(w)),w)
            self.assertEqual(power_to_pascal(moments(w,N-1)),pascal_report(w))
            self.assertEqual(recover_power(moments(w,N-1)),w)
            for h in (-5,0,7):
                self.assertEqual(translate(moments(w,6),h),
                                 tuple(sum(a*(j+h)**k for j,a in enumerate(w)) for k in range(7)))

    def test_gamma_boundary_rebase(self):
        w=tuple(F((-1)**j*(j+1),16**(j+1)) for j in range(15))
        for h in (0,2,8,15):
            a,p,r,t=gamma_rebase(w,h,7)
            self.assertEqual(t,tuple(16**h*x for x in translate(r,-h)))
            self.assertEqual(a,tuple(x+y for x,y in zip(p,r)))

    def test_native_boundary_four_lanes_and_mutation(self):
        o=Overlap.replay(certified_bank(1024));a=source_states(o);n=o.start+2
        for tape in (a,literal_force_lock(o,16,128).scaled):
            c=native_boundary(o,n,11,4,scaled=tape)
            self.assertEqual(c["recovered_start"],c["start"])
            self.assertEqual(c["end"],16**11*c["start"]+c["bridge"])
            self.assertEqual(len(c["lanes"]),4)
            self.assertTrue(all(x[1]==x[3] for x in c["lanes"]))
            self.assertEqual(bool(c["origin"][1][0]),tape!=a)
        bad=list(a);bad[5]+=o.Q
        with self.assertRaises(ValueError):native_boundary(o,n,11,4,scaled=bad)

    def test_exact_raw_word_fiber_exhaustive(self):
        for D,Q in ((20,5),(45,5),(84,7),(96,3),(85,5),(5,5)):
            L=D//Q
            for h in (0,1,2,4):
                for residue in (0,Q-1):
                    for force in (-3,7):
                        M=16
                        for w in range(M):
                            got=word_fiber(D,Q,residue,h,force,M,w)
                            truth=sum(M*((16**h*z+force)%D)//D==w for z in range(residue,D,Q))
                            self.assertEqual(got.count,truth)
                            self.assertEqual(got.kernel,gcd(16**h,L))

    def test_native_odd_conductor_visibility(self):
        o=Overlap.replay(certified_bank(1024));a=source_states(o);self.assertTrue(o.D%2)
        f,z,b=native_word_fiber(o,o.start,17,2,a)
        self.assertEqual(f.kernel,1)
        self.assertGreater(f.count,1)
        self.assertEqual(f.word,256*(b%o.D)//o.D)
        self.assertLessEqual(abs(F(f.count)-F(o.L,256)),1)
        cs=completion_seam_control(o,2);r=realize(o,2,scaled=cs);mt=completed_words(o,2,scaled=cs)
        self.assertEqual(r.completed.integer,mt.integer);self.assertEqual(mt.carry[0],1)
        raw,*_=native_word_fiber(o,o.start,0,2,cs)
        self.assertEqual(raw.word,mt.raw[0]);self.assertNotEqual(raw.word,mt.completed[0])

    def test_prouhet_hiding_and_product_alias(self):
        for d in range(5):
            w=prouhet(d);N=len(w)
            self.assertEqual(moments(w,d),(0,)*(d+1))
            self.assertNotEqual(moments(w,d+1)[-1],0)
            self.assertNotEqual(sum(F(a)*16**(N-1-j) for j,a in enumerate(w)),0)
            self.assertEqual(exact_projection(w,(0,)*N,N,d)[0],0)
            self.assertEqual(exact_projection(tuple(x*x for x in w),(0,)*N,N,d)[0],1)

    def test_exact_gram_projector_and_residual(self):
        for L in (1,2,3,8,19):
            G=gram(L,2);I=gram_inverse(L,2);q=len(G)
            self.assertTrue(all(sum(G[i][k]*I[k][j] for k in range(q))==int(i==j)
                                for i in range(q) for j in range(q)))
        w=tuple(F(j*j+2*j-1,13) for j in range(17))
        E,r,rows,norm=exact_projection(w,(0,)*17,5,2)
        self.assertEqual(E,norm)
        w=tuple(F((-1)**j*j,17) for j in range(17))
        E,r,rows,norm=exact_projection(w,(0,)*17,5,2)
        for i,m,real,imag,ar,ai,e in rows:
            res=tuple(w[i+j]-sum(a*j**k for k,a in enumerate(ar)) for j in range(m))
            self.assertEqual(moments(res,len(ar)-1),(0,)*len(ar))

    def test_trace_law_with_collisions(self):
        roots=((1,0),(0,1),(-1,0),(0,-1))
        for labels in ((0,1,2,3),(0,0,2,2)):
            r,m,cap,counts=rank_dual(labels,4,3,1)
            es=[]
            for s in range(4):
                re,im=zip(*(roots[(s*j+i)%4] for i,j in enumerate(labels)))
                es.append(exact_projection(re,im,3,1)[0])
            avg=sum(es)/4;self.assertLessEqual(avg,cap)
            if m==1:self.assertEqual(avg,F(r,4))

    def test_projection_quantized_and_birth_smoothing(self):
        B=257;t=power_age(B,41,20);L=integer_power(B,9,20);K=4
        rel,_=tail_intervals(B,B,t,4);q=quantized_intervals(rel)
        self.assertTrue(L**20<=B**9<(L+1)**20)
        for k in range(1,K+1):
            p=projection_energy(q,k,L,2,2048)
            self.assertLessEqual(1-p[1],birth_taylor_error(B,t,k,L))
        self.assertEqual(birth_taylor_error(B,t,1,1),0)

    def test_native_resolvability_controls(self):
        o=Overlap.replay(certified_bank(1024));B=o.start;K=3;t=power_age(B,41,20);L=integer_power(B,9,20)
        lock=literal_force_lock(o,16,B-1+t).scaled
        a=native_resolution(o,B,B,t,K,L,grid=2048)
        b=native_resolution(o,B,B,t,K,L,scaled=lock,grid=2048)
        self.assertEqual(a["relative_energy"],b["relative_energy"])
        self.assertEqual(a["trace"],b["trace"])
        self.assertTrue(b["actual_energy"][0]>F(29,10))
        self.assertTrue(a["actual_energy"][1]<F(1,2))
        self.assertLess(sum(x[1][1] for x in a["bound"][1]),sum(x[1][0] for x in b["bound"][1]))


if __name__=="__main__":unittest.main()
