import unittest
from probe import *


class Inclusion(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw,_,_=rw.sew(900)

    def test_native_sparse_future(self):
        for d,a,lo,hi in ((3,3,7,11),(4,4,11,41),(4,4,41,51),
                           (3,4,51,61),(5,5,61,92),(6,6,92,365),
                           (6,6,365,456),(5,6,456,547)):
            # Only retain exact active segments (avoid manually rounded starts).
            if not (mark(self.raw[lo])[0]==d and ar.active_window(*mark(self.raw[lo]))==(a,lo,hi)):continue
            _,b=mark(self.raw[lo])
            for k in range(1,d+1):
                ev=events(lo,hi-1,d,k)
                self.assertLessEqual(len(ev),4*(1+3**k))
                for n in range(lo,hi):
                    self.assertEqual(reconstruct(lo,n,d,k,b),mark(self.raw[n])[1]%3**k)
        for a in range(2,7):
            q=3**a
            lo=ar.oc.birth(a);hi=ar.oc.birth(a+1)
            for _,ns in split_segments(list(range(lo,hi)),self.raw):
                d,b=mark(self.raw[ns[0]])
                for k in range(1,d+1):
                    for n in ns[::max(1,len(ns)//12)]:
                        self.assertEqual(reconstruct(ns[0],n,d,k,b),mark(self.raw[n])[1]%3**k)

    def test_rotor_order_and_event_period(self):
        for k in range(1,9):
            q=3**k
            self.assertEqual(pow(16,3**(k-1),q),1)
            if k>1:self.assertNotEqual(pow(16,3**(k-2),q),1)
            for A in (4,8,12,24):
                seen={pow(16,A*i,q) for i in range(3**max(0,k-1-val(A)))}
                self.assertEqual(len(seen),3**max(0,k-1-val(A)))

    def test_all_conditional_bins(self):
        for a in range(3,7):
            for word in ((1,1),(2,1),(1,2),(3,2),(2,2,1)):
                rows=rw.cohort(ar.oc.birth(a),ar.oc.birth(a+1),word)
                if not rows or max(max(x[:3]) for x in rows)>900:continue
                E=max(mg.depth(self.raw[n]) for row in rows for n in row[:2])
                for v in (1,2,3,7,9,81):
                    for r in range(E):
                        p=profile(rows,self.raw,v,r)
                        self.assertLessEqual(p["max_bin"],p["occupancy_bound"])
                        q=3**(E-1-r)
                        for N,M,_,_ in rows[:3]:
                            for n in (N,M):
                                for j in (0,1,q-1):
                                    self.assertEqual((v*(phase(self.raw[n],3**r*j)-self.raw[n]))%1,
                                        F(frequency(self.raw[n],v,E,r)*j,q)%1)

    def test_conditional_mean_rational(self):
        rows=rw.cohort(11,41,(1,1))
        E=max(mg.depth(self.raw[n]) for row in rows for n in row[:2])
        for r in sorted({0,(E-1)//2,E-1}):
            for t0 in sorted({0,3**r-1}):
                z=conditional_work(rows,self.raw,r,t0)
                expected=F()
                for N,M,K,w in rows:
                    vals=[]
                    for n in (N,M):
                        U=phase(self.raw[n],t0);d=mg.depth(self.raw[n])
                        q=3**max(0,d-1-r)
                        direct=F(1)
                        for j in rw.D:
                            m=q//mg.gcd(q,j)
                            direct+=(F(1,2)-2*mg.dist(m*j*U))/m**2
                        vals.append(direct)
                    expected+=w*(vals[1]-vals[0])
                self.assertEqual(z["mean"],expected/len(rows))
                if r==E-1:self.assertEqual(z["mean_sq"],z["first"]**2)

    def test_relative_rate_local(self):
        # Independent rational exponent controls for nonresonant cases.
        for d,e in ((5,4),(5,5),(4,6),(4,5)):
            for b,c in ((1,1),(1,2),(2,1),(2,2)):
                U=F(b,3**d);V=F(c,3**e);H,s=3,1
                rate=relative_rate(U,V,H,s)
                D=max(d,e)
                if rate is not None:
                    for t in (1,2,3,9,27):
                        diff=3**(D-e)*c*(16**(3*2**s*t)-1)-3**(D-d)*b*(16**(2**H*t)-1)
                        self.assertEqual(val(diff),rate+val(t))
        # Actual pairs: rate classification agrees on an event-free next step.
        for word in ((1,1),(2,1),(3,2)):
            rows=rw.cohort(61,91,word);H=sum(word);s=H-word[0]
            for a,b in zip(rows,rows[1:]):
                N,M,_,_=a;NN,MM,_,_=b
                d,u=mark(self.raw[N]);e,v=mark(self.raw[M])
                if (d,e)!=(mark(self.raw[NN])[0],mark(self.raw[MM])[0]):continue
                rate=relative_rate(self.raw[N],self.raw[M],H,s)
                k=min(d,e)
                if rate is None or rate>=k or events(N,NN,d,k) or events(M,MM,e,k):continue
                D=max(d,e)
                diff=3**(D-e)*(mark(self.raw[MM])[1]-v)-3**(D-d)*(mark(self.raw[NN])[1]-u)
                self.assertEqual(val(diff),rate)

    def test_resonant_curvature_and_relative_bins(self):
        # The genuine exponent dilation form; aliased base units allowed here
        # to test the worst possible resonance independent of source sampling.
        for H,s in ((2,1),(4,2),(5,2)):
            A,C=2**H,3*2**s
            for b,c in ((1,1),(1,2),(2,1),(2,2)):
                for xs in ((0,1,2),(1,3,5),(0,3,9)):
                    x=pow(16,3*A);z=pow(16,3*C)
                    ys=[c*pow(z,i)-3*b*pow(x,i) for i in xs]
                    dd=divided2(ys,xs)
                    self.assertEqual(val(dd.numerator)-val(dd.denominator),5)
                for k in range(6,10):
                    q=3**k;u=(k-4)//2
                    ys={}
                    for i in range(100):
                        y=(c*pow(16,3*C*i,q)-3*b*pow(16,3*A*i,q))%q
                        ys.setdefault(y,set()).add(i%3**u)
                    self.assertLessEqual(max(map(len,ys.values())),2)
        for a in range(3,7):
            for word in ((1,1),(2,1),(1,2),(3,2)):
                rows=rw.cohort(ar.oc.birth(a),ar.oc.birth(a+1),word)
                if not rows or max(max(row[:3]) for row in rows)>900:continue
                E=max(mg.depth(self.raw[n]) for row in rows for n in row[:2])
                for v in (1,3,7):
                    for r in range(E):
                        p=relative_profile(rows,self.raw,v,r)
                        self.assertLessEqual(p["max_bin"],p["occupancy_bound"])

    def test_identity_spike_control(self):
        # Full uniform frequency occupancy still admits an identity spike.
        for E in range(2,8):
            Q=3**(E-1)
            # Exact character orthogonality: Q modes with coefficient 1/Q.
            for r in range(E):
                block=3**(E-1-r)
                # Conditional evaluation of the normalized Fourier delta.
                vals=[int((3**r*j)%Q==0) for j in range(block)]
                self.assertEqual(F(sum(v*v for v in vals),block),F(1,block))
                self.assertEqual(vals[0],1)

    def test_local_unit_preserving_alien_work(self):
        # Preserve full local active phase and finite binary prefix, but target
        # different real payloads on disjoint source and successor lists.
        rows=rw.cohort(61,91,(3,2))
        self.assertTrue(rows)
        self.assertFalse(set(x[0] for x in rows)&set(x[1] for x in rows))
        for N,M,_,w in rows:
            mutated=[]
            for n,target in ((N,F(0)),(M,F(1,14))):
                U=self.raw[n]
                # 2^5*m/1009 sweeps the entire denominator-1009 grid.
                wanted=(target-U)%1; k=(wanted*1009+F(1,2))//1
                m=k*pow(32,-1,1009)%1009
                V=U+F(32*m,1009)
                self.assertEqual(mark(V),mark(U))
                self.assertEqual(rw.vc.residue(U,5),rw.vc.residue(V,5))
                self.assertLessEqual(mg.dist(V-target),F(1,2018))
                mutated.append(V)
            self.assertLess(rw.p(mutated[1])-rw.p(mutated[0]),-2)


if __name__=="__main__":unittest.main()
