import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_invariant_transport import *

class InvariantTransport(unittest.TestCase):
    def test_branch_selection_exhaustive_and_rebase(self):
        count=0
        for b,c,r,a in product(range(1,5),range(3),(1,3,5,19),range(1,7)):
            T=start(r,2**b*3**c)
            if (common_clock(T) is not None and common_clock(T)!=a) or (common_clock(T) is None and a<b):
                with self.assertRaises(ValueError):advance(T,a)
                continue
            U,E=advance(T,a);K,z=E["local_stride"],E["local_offset"]
            for h in range(2*K):
                same=odd_arrow(T.value(h))[0]==a
                self.assertEqual(same,h%K==z)
                if same:self.assertEqual(U.value((h-z)//K),odd_arrow(T.value(h))[1])
            count+=1
        self.assertGreater(count,100)
        for x in (1,3,27,703,10087,6171):
            T=start(1,2);a=lag_one(x,12)["letters"][:12]
            frames=[T]
            for z in a:frames.append(advance(frames[-1],z)[0])
            W=frames[-1]
            for i,V in enumerate(frames):
                U=start(V.base,V.step)
                for z in a[i:]:U,_=advance(U,z)
                self.assertEqual((U.base,U.step),(W.base,W.step))
                self.assertEqual(W.offset,V.offset+V.stride*U.offset)
                self.assertEqual(W.stride,V.stride*U.stride)
                self.assertEqual(W.C,3**U.clock*V.C+2**V.A*U.C)

    def test_decoder_transport_and_cache(self):
        for x in (1,3,27,703,6171):
            T=start(1,2);D=Decoder.build(T,8,6);U=T;V=D;h=(x-1)//2
            for a in lag_one(x,16)["letters"]:
                W,E=advance(U,a);V=V.transport(U,W)
                self.assertEqual(V,D.transport(T,W))
                self.assertEqual(V,Decoder.build(W,8,6))
                b,c=W.precision;j=(h-W.offset)//W.stride
                for d,e in ((b,c),(b+3,c+2),(b+8,c+6)):
                    R=target_rank(W,d,e);self.assertEqual(V.recover(W,d,e,residue(W,d,e,j)),j%R)
                M=2**8*3**4;P=cache(T,W,M,h%M)
                self.assertEqual(P["new_residue"],j%P["new_modulus"])
                U=W
            with self.assertRaises(ValueError):V.recover(U,U.precision[0]+9,U.precision[1],(0,0))
        T=start(1,2)
        with self.assertRaises(ValueError):Decoder.build(T,2,2).transport(T,start(3,2))
        U,_=advance(T,2)
        with self.assertRaises(ValueError):cache(T,U,4,1)

    def test_stream_history_against_global(self):
        for x,n,d,e in product((1,3,27,703,10087,6171),(4,12),(2,5),(1,3)):
            T=stream_history(x,n,d,e);U=T["frame"]
            self.assertEqual((x-U.root-U.root_step*U.offset)%(U.root_step*U.stride),0)
        with self.assertRaises(ValueError):observe(start(1,2),2,1,0)
        with self.assertRaises(ValueError):observe(start(1,2),2,3,1,kind="delta",a=2)

    def test_online_minimal_wallet_and_no_future(self):
        for x,n,d,e in product((1,3,5,27,703,10087,6171),(1,6,12),(1,5,9),(0,4)):
            T=start(1,2);h=(x-1)//2;actual=lag_one(x,n)
            schedule=tuple((i,d,e) for i in range(n+1));W=wallet(T,actual["letters"][:n],schedule)
            requests=[]
            def oracle(p,k):
                requests.append((p,k));return h//p**k%p
            Q=online_decode(T,n,schedule,oracle,W["dyadic"]+W["ternary"])
            self.assertEqual(Q["status"],"complete")
            self.assertEqual(Q["spent"],(W["dyadic"],W["ternary"]))
            self.assertEqual(len(requests),len(set(requests)))
            self.assertEqual(Q["letters"],actual["letters"][:n])
            for i,d,e,r in Q["reports"]:self.assertEqual(r,(actual["states"][i]%2**d,actual["states"][i]%3**e))
            M=W["modulus"];P=predict_with_cache(T,M,h%M,n,schedule)
            self.assertEqual(P["status"],"complete")
            for p in (2,3):
                if M%p==0:
                    P=predict_with_cache(T,M//p,h%(M//p),n,schedule)
                    self.assertNotEqual(P["status"],"complete")
            if requests:
                P=online_decode(T,n,schedule,oracle,len(requests)-1)
                self.assertNotEqual(P["status"],"complete")
        # Indefinite fixed-loop source does not close an unbounded fibre
        # at finite initial precision, even though actual h=0.
        for u in range(1,20):
            T=start(1,2);Q=predict_with_cache(T,2**u,0,20,())
            self.assertEqual(Q["status"],"valuation debt")
            self.assertEqual(Q["clock"],u//2)

    def test_rz_cohort_covariance_and_native(self):
        for b,c,a in product(range(2,5),range(3),range(1,3)):
            if a>=b:continue
            r=next(x for x in range(1,32,2) if odd_arrow(x)[0]==a)
            T=start(r,2**b*3**c);U,_=advance(T)
            for d,e in product(range(1,5),range(3)):
                C=cohort_motion(T,U,d,e,d,e)
                self.assertEqual(C["motion"]["purities"][2],F(1,lcm(C["R"],C["S"])))
            C=cohort_motion(T,U,b+2,c+1,b-a+2,c+2)
            self.assertEqual(C["motion"]["mergers"]+C["motion"]["splits"],0)
        for x,n in product((1,3,27,703,10087,6171),(6,12)):
            t=lag_one(x,n);C=native_rz(t,3,3)
            self.assertEqual(time_dirichlet(C["motion"]),C["motion"]["signed_current"])
            self.assertEqual(len(C["pairs"]),len(t["letters"])*(len(t["letters"])-1))
        T=start(1,2);U,_=advance(T,2)
        with self.assertRaises(ValueError):cohort_motion(T,U,3,2,3,2)

    def test_exact_restart_no_external_reads(self):
        for x,n in product((1,3,27,703,10087,6171,12345),(2,6,12)):
            t=lag_one(x,n);E=exact_restart(t["C_impulse_delta"],t["B_impulse_delta"],
                     [(i,t["states"][i]-t["states"][i+1]) for i in (0,1)],20)
            self.assertEqual(E["external_reads"],0)
            future=lag_one(x,n+20)
            self.assertEqual(tuple(r["after"] for r in E["predicted"]),future["states"][n+2:])
    def test_gamma_independent_rebase(self):
        for n in (1,8,32,128):
            T=gamma_rebase(n)
            for j,R in enumerate(T["rebasing"]):
                self.assertEqual(R["step"],16**(j+1))
                self.assertEqual(R["after"],16*R["before"]+R["force"])
            for i in (0,n//2,n-1):
                a=T["rebasing"][i]["before"];b=a+F(11,15)
                for R in T["rebasing"][i:]:a=16*a+R["force"];b=16*b+R["force"]
                self.assertEqual(b-a,16**(n-i)*F(11,15))
if __name__=="__main__":unittest.main()
