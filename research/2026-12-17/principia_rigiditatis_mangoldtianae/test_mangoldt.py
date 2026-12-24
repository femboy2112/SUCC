import unittest
from probe import *


class Mangoldt(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw,cls.corr,cls.anchors=rw.sew(650)
        cls.H=h_table(651)
        cls.L=lcms(5205)

    def test_pascal_conductor_identity(self):
        for n in range(1,201):
            self.assertEqual(pascal(n),self.L[n])
            self.assertGreaterEqual(self.L[n],2**(n-1))
            self.assertEqual(self.L[n]//self.L[n-1],pp(n))
        for N in range(1,101):
            self.assertEqual(self.H[N],lcm(3,odd(pascal(2*N-1))))
            if N>=3:self.assertEqual(self.H[N]//self.H[N-1],pp(2*N-1))
        self.assertEqual(self.H[2]//self.H[1],1)

    def test_raw_common_conductor_and_carry(self):
        for N in range(1,651):
            self.assertEqual(odd(self.L[8*N-3])%self.raw[N].denominator,0)
            self.assertEqual(odd(self.L[8*N-3])%self.H[N],0)
            self.assertEqual(self.corr[N],F((self.raw[N]*self.H[N])//1,self.H[N]))
            self.assertLess(self.anchors[N],F(1,self.H[N]))
            if N>1:
                rho=self.H[N]//self.H[N-1]
                self.assertEqual(self.H[N]*self.anchors[N],
                    (16*rho*self.H[N-1]*self.anchors[N-1]+self.H[N]*cr.force(N))%1)
            z,x,e,a=compensated(N,self.raw,self.corr,self.H)
            self.assertLessEqual(F(1,16*self.H[N+1]),F(2*N+1,16*2**(2*N)))
            self.assertLessEqual(abs(rw.p(z)-rw.p(x)),46*a)

    def test_exact_trace_formula(self):
        for N in range(1,121):
            u=self.raw[N]
            self.assertEqual(trace_payload(u),trace_direct(u))
            self.assertLessEqual(abs(trace_payload(u)-1),trace_bound(u))
            self.assertGreaterEqual(3**max(0,depth(u)-1),F(N,9))
        # Null and general rational controls, not from BBP.
        for u in (F(),F(1,7),F(19,27),F(1,81),F(7,243*5)):
            self.assertEqual(trace_payload(u),trace_direct(u))

    def test_common_subgroup(self):
        for N,M in ((2,3),(8,12),(16,24),(27,3),(58,59),(70,105)):
            U,V=self.raw[N],self.raw[M]
            K=lcm(U.denominator,V.denominator)
            group=subgroup(K)
            self.assertEqual(len(set(group)),len(group))
            for a in group:
                self.assertEqual(gcd(a,K),1)
                self.assertEqual((a-1)%(K//3**ar.oc.val(K,3)),0)
                self.assertEqual(a%3,1)
            self.assertEqual(sum((rw.p(a*U) for a in group),F())/len(group),trace_payload(U))
            self.assertEqual(sum((rw.p(a*V) for a in group),F())/len(group),trace_payload(V))
            for v in (1,2,3,9):
                # Relative character trace vanishes iff exponents occupy a
                # full nontrivial equally spaced cyclic subgroup.
                residues={v*(a-1)*(V-U)%1 for a in group}
                self.assertEqual(len(residues)==1,angle_survives(U,V,v))
                self.assertEqual(residues,{F(j,len(residues)) for j in range(len(residues))})

    def test_active_cohorts_trace_work(self):
        for a in range(3,7):
            q=3**a
            cuts=[(q+1)//4,(3*q+7)//8] if a%2 else [(q+7)//8,(q+1)//2,(5*q+3)//8,(3*q+1)//4]
            for lo,hi in zip(cuts,cuts[1:]):
                for word in ((1,1),(2,1),(1,2),(3,2),(1,1,1)):
                    rows=rw.cohort(lo,hi,word)
                    if not rows or max(max(r[:3]) for r in rows)>650:continue
                    w=rows[0][3]
                    for N,M,K,_ in rows:
                        d,b,*_=ar.from_clock(N,self.raw[N])
                        self.assertEqual(ar.active_window(d,b),(a,lo,hi))
                    W,b=trace_work(rows,self.raw)
                    self.assertLessEqual(b,891*w*sum((F(1,N*N)+F(1,M*M) for N,M,_,_ in rows),F()))

    def test_long_gap_and_frequency_partition(self):
        count=0
        for N in range(1,651):
            h,_=cr.mark(N); M=cr.step(N,"C")
            if h<6: continue
            count+=1
            U,V=self.raw[N],self.raw[M]
            self.assertGreater(depth(U),depth(V))
            self.assertEqual(relative_depth(U,V),depth(U))
            self.assertFalse(angle_survives(U,V))
        self.assertGreater(count,0)
        # Exact frequency-bin identity in Q/Z, no floating root evaluation.
        for N,M in ((16,24),(58,59),(70,105)):
            U,V=self.raw[N],self.raw[M]
            K=lcm(U.denominator,V.denominator)
            E=ar.oc.val(K,3); q=3**(E-1)
            for v in (1,3,7):
                for W in (U,V):
                    d,b,*_=ar.from_clock(N if W==U else M,W)
                    m=v*b*3**(E-d)%q
                    for t,a in enumerate(subgroup(K)):
                        self.assertEqual((v*(a-1)*W)%1,F(m*t,q)%1)

    def test_hostile_embedding_and_angle(self):
        for d in range(3,10):
            u=F(1,3**d)
            self.assertGreater(rw.p(u),F(2))
            self.assertLessEqual(abs(trace_payload(u)-1),F(11,3**(2*(d-1))))
        # Same huge local denominator need not imply large relative depth.
        for d in (4,8,12):
            u=F(1,3**d);v=u+F(1,3)
            self.assertEqual(depth(u),depth(v))
            self.assertEqual(relative_depth(u,v),1)
            self.assertTrue(angle_survives(u,v))
            # Exact expanding relative circle recurrence, with common source.
            A,B=16**2,16**3
            x,y=F(7,81),F(2,81)
            self.assertEqual((B*y-A*x)%1,(B*(y-x)+(B-A)*x)%1)
        # A small relative phase increases under the expanding native form.
        x,y=F(0),F(1,10*16**3)
        self.assertGreater(dist(16**3*y-16**2*x),dist(y-x))


if __name__=="__main__": unittest.main()
