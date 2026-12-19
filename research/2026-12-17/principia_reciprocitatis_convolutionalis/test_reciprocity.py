import unittest
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import probe as p

class Reciprocity(unittest.TestCase):
    def test_literal_shift_and_autonomous_inverse(self):
        u=F(0)
        for N in range(1,257):
            prev=u
            u=16*u+p.force(N)
            r=u-16*prev
            self.assertEqual(p.decode(N,r),p.mark(N))
            self.assertEqual(p.invert_force(r),N)
            k=2*N-1
            self.assertEqual(p.signal(N),F(1,2*k)+F(1,2*(2*k+1)))
            self.assertEqual(p.form(N)-r,p.signal(N))

    def test_recursive_feedback_from_only_two_accumulators(self):
        for k in (1,3,7,27,31,97,255,871):
            edges=p.path((k+1)//2,"C"*30)
            V=p.histories(edges,F(19,23))
            for i,(N,_,K) in enumerate(edges[:-1]):
                guess,w,h=p.feedback(V[i],V[i+1])
                self.assertEqual((guess,w,h),(K,V[i+2],p.mark(N)[0]))
                # independent unaccelerated odd-even run
                x=3*(2*N-1)+1; j=0
                while x%2==0: x//=2; j+=1
                self.assertEqual((2*K-1,h),(x,j))

    def test_free_affine_semigroup(self):
        seen=set()
        for m in range(1,6):
            for w in product(range(1,5),repeat=m):
                n,H,B=p.semigroup(w)
                slope,intercept=F(1),F(0)
                for h in w:
                    slope,intercept=3*slope/2**h,(3*intercept+1)/2**h
                self.assertEqual((slope,intercept),(F(3**n,2**H),F(B,2**H)))
                self.assertNotIn((slope,intercept),seen)
                seen.add((slope,intercept))
                self.assertEqual(p.unword(n,H,B),w)

    def test_cylinder_complete_binary_small_words(self):
        for m in range(1,4):
            for w in product(range(1,4),repeat=m):
                x,y,t=p.cylinders(w)
                n,H,B=p.semigroup(w)
                q=2**(H+1)
                # All odd residues, independent iteration of actual map
                hits=[k for k in range(1,q,2) if p.marked_walk(k,m)[0]==w]
                self.assertEqual(hits,[x])
                for i in range(5):
                    self.assertEqual(p.marked_walk(x+q*i,m),(w,y+2*3**m*i))
                self.assertEqual(y%3**m,t)
                # least positive odd terminal in the ternary cylinder
                v=t if t%2 else t+3**m
                if v==0: v+=2*3**m
                initial=F(2**H*v-B,3**m)
                self.assertGreater(initial,0)
                self.assertEqual(initial.denominator,1)
                self.assertEqual(p.marked_walk(int(initial),m),(w,v))

    def test_historical_ternary_precision_and_aq_integration(self):
        receipt=p.receipt()
        self.assertGreater(len(receipt["history_to_aq"]),0)
        for k in (3,7,27,31,97):
            edges=p.path((k+1)//2,"C"*12)
            for i,(N,_,K) in enumerate(edges,1):
                w=tuple(p.mark(a)[0] for a,_,_ in edges[:i])
                m,H,B=p.semigroup(w)
                y=2*K-1
                self.assertEqual(y%3**m,B*pow(2**H,-1,3**m)%3**m)
                # Changing cylinder parameter by t changes exactly those
                # higher ternary digits, not the resolved lower m digits.
                x,base,_=p.cylinders(w)
                self.assertEqual(p.marked_walk(x+2**(H+1),m)[1]-base,2*3**m)

    def test_natural_transformation_and_typed_path_fidelity(self):
        for N in range(1,8):
            for w in map("".join,product("SC",repeat=5)):
                edges=p.path(N,w)
                initial=(F(2,5),F(-1,7),F(3,11))
                a,b,s=p.accum(edges,initial)
                c,t=p.discounted(edges,(initial[0]-initial[1],initial[2]))
                self.assertEqual((a-b,s),(c,t))
                for split in range(6):
                    self.assertEqual(p.accum(edges[split:],p.accum(edges[:split],initial)),
                                     (a,b,s))
                    mu=defaultdict(F,p.measures(edges[:split]))
                    for e,v in p.measures(edges[split:]).items(): mu[e]+=F(1,16**split)*v
                    self.assertEqual(dict(mu),p.measures(edges))
            vals=[p.measures(p.path(N,w)) for w in map("".join,product("SC",repeat=5))]
            self.assertEqual(len({tuple(sorted(v.items())) for v in vals}),len(vals))
        # Parallel S,C arrows 2->3: identical scalar readout, distinct typed path.
        a=p.path(2,"S"); b=p.path(2,"C")
        self.assertEqual(a[0][2],b[0][2])
        self.assertEqual(p.discounted(a),p.discounted(b))
        self.assertNotEqual(p.measures(a),p.measures(b))

    def test_discounted_tail_and_shifted_pi_connection(self):
        lo,hi=p.bounds(1,"S",24)
        # Independent exact alternating arctan Machin certificate for pi.
        a,b=p.series_bounds(F(1,5),40,True)
        c,d=p.series_bounds(F(1,239),15,True)
        self.assertLess(lo,16*a-4*d)
        self.assertGreater(hi,16*b-4*c)
        # Independent simple partial fraction sum, closed log/atan bracket.
        B=sum(F(1,16**(N-1))*(F(1,2*(2*N-1))+F(1,2*(4*N-1)))
              for N in range(1,33))
        s,t=p.closed_signal_bounds()
        self.assertLess(B,s)
        self.assertGreater(B+F(32,45*16**32),t)
        a,b,w=p.accum(p.path(1,"S"*32))
        self.assertEqual(a-b,p.discounted(p.path(1,"S"*32))[0])
        # fixed point is a distinct exact scalar boundary.
        C=p.force(1)*F(16,15)
        self.assertGreater(C,hi)
        for k in (1,31,97):
            N=(k+1)//2
            low,high=p.bounds(N,"C",24)
            child=p.step(N,"C")
            l,h=p.bounds(child,"C",23)
            self.assertEqual((low,high),(p.force(N)+l/16,p.force(N)+h/16))

    def test_actual_gap_weighted_contraction_and_vacuum(self):
        for k in (1,3,5,7,27,31,97,871):
            for beta,vacuum,rho in ((1,False,F(1,4)),(2,True,F(25,36))):
                v,w,terminal=p.marked_discount(k,12,beta,vacuum)
                if not vacuum or terminal!=1:
                    self.assertLessEqual(w*terminal**beta,k**beta*rho**12)
                # Independent direct product and sum over real Collatz marks.
                y=k; H=0; direct=F(0)
                for i in range(12):
                    g=p.force((y+1)//2)
                    if vacuum: g-=p.force(1)
                    direct+=F(2**(beta*H),16**i)*g
                    h=p.oc.val(3*y+1,2)
                    H+=h; y=(3*y+1)//2**h
                self.assertEqual((v,w,terminal),(direct,F(2**(beta*H),16**12),y))
                longer,_,_=p.marked_discount(k,30,beta,vacuum)
                self.assertLessEqual(abs(longer-v),p.marked_bound(k,12,beta,vacuum))
        # Exact extremizers at k=1 and at k=3 after vacuum removal.
        for k,beta,rho in ((1,1,F(1,4)),(3,2,F(25,36))):
            h,y=p.mark((k+1)//2)
            self.assertEqual(F(2**(beta*h)*y**beta,16*k**beta),rho)
        # Squared-gap uncentered fixed spin has multiplier 1 at k=1.
        self.assertEqual(F(2**(2*p.mark(1)[0]),16),1)
        self.assertEqual(p.marked_discount(1,20,2,True)[0],0)

    def test_no_fixed_precision_feedback_and_endpoint_holonomy(self):
        for B in range(1,15):
            h=B+1
            N=next(N for N in range(1,2**h+1) if p.mark(N)[0]==h)
            M=N+2**h
            self.assertEqual(p.mark(N)[0],p.mark(M)[0])
            self.assertEqual(p.oc.p2force(N,B),p.oc.p2force(M,B))
            self.assertEqual(p.step(M,"C")-p.step(N,"C"),3)
            self.assertNotEqual(p.oc.p2force(p.step(N,"C"),1),
                                p.oc.p2force(p.step(M,"C"),1))
        # Genuine fixed point self-loop: endpoint-jump transport is identity,
        # path-source transport records the nonzero innovation on every lap.
        a=p.path(1,"C")
        self.assertEqual(a,[(1,"C",1)])
        self.assertEqual(p.histories(a)[-1],F(47,15))
        self.assertNotEqual(p.histories(p.path(1,"CC"))[-1],p.histories(a)[-1])

if __name__=="__main__":
    unittest.main()
