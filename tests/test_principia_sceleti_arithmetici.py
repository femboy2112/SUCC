import sys
import unittest
from fractions import Fraction as F
from itertools import product
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1] /
    "research/2026-12-26/principia_sceleti_arithmetici"))
import skeleton as s


class SceletiTests(unittest.TestCase):
    def test_all_sibling_fibers(self):
        for y in range(1,200,2):
            if y%3==0:
                with self.assertRaises(ValueError): s.I(y)
                continue
            c,a=s.I(y)
            self.assertEqual(s.CC.step(c),(y,a))
            for h in range(6):
                x=s.S(c,h)
                self.assertEqual(x,(2**(a+2*h)*y-1)//3)
                self.assertEqual(s.CC.step(x),(y,a+2*h))

    def test_clock_complete_lift(self):
        for c in (1,3,13,111,-2):
            for h in range(1,6):
                Q=3**h
                residues=[s.sibling_mod(c,k,h) for k in range(Q)]
                self.assertEqual(set(residues),set(range(Q)))
                for k,x in enumerate(residues):
                    self.assertEqual(s.index_mod(c,x,h),k)
                    self.assertEqual(s.S(c,k)%Q,x)
                    self.assertEqual(s.sibling_mod(c,k+Q,h),x)

    def test_root_address(self):
        for x in range(1,1000,2):
            address=s.height_address(x,200)
            self.assertIsNotNone(address)
            out,trail=s.from_address(address)
            self.assertEqual(out,x)
            for a,b in zip(trail,trail[1:]):
                self.assertEqual(s.CC.step(b)[0],a)
        self.assertEqual(s.from_address(()),(1,(1,)))
        with self.assertRaises(ValueError): s.from_address((0,))
        with self.assertRaises(ValueError): s.from_address((1,0,0))

    def test_marked_rail_and_depth(self):
        x=1; depth=0
        expected=(3,9,57,135,1281,8097,43185,204729)
        for j in range(40):
            r=s.marked_block(x,200)
            self.assertTrue(r["complete"])
            y=r["next_anchor"]
            if j<len(expected): self.assertEqual(y,expected[j])
            self.assertEqual(s.CC.step(s.S(x))[0],s.CC.step(x)[0])
            depth+=len(r["inverse_depths"])+(1 if x==1 else 0)
            self.assertEqual(len(s.height_address(y,depth)),depth)
            if x>1:
                b=r["inverse_depths"][1:]
                self.assertEqual(s.return_from_word(x//3,b),y//3)
            x=y
        self.assertEqual(s.marked_block(111)["next_anchor"],27)
        self.assertFalse(s.marked_block(3,0)["complete"])

    def test_return_all_cylinders(self):
        for n in range(7):
            residues=set()
            for b in product((1,2),repeat=n):
                info=s.return_cylinder(b)
                r,Q=info["residue"],info["modulus"]
                self.assertNotIn(r,residues);residues.add(r)
                u=r if r%2 else r+Q
                if u==0:u+=2*Q
                for U in (u,u+2*Q):
                    block=s.marked_block(3*U,n+1)
                    self.assertTrue(block["complete"])
                    self.assertEqual(block["inverse_depths"],(2,)+b)
                    self.assertEqual(block["next_anchor"],3*s.return_from_word(U,b))
                self.assertEqual(s.return_from_word(u+2*Q,b)-s.return_from_word(u,b),2*info["slope"])
            self.assertEqual(len(residues),2**n)
        for N in range(1,10):
            self.assertEqual(sum(s.return_mass(r) for r in range(N)),1-F(2,3)**N)

    def test_return_composition(self):
        words=[()]+[(a,) for a in (1,2)]+list(product((1,2),repeat=2))
        for b,c in product(words,repeat=2):
            info=s.compose_returns((b,c))
            r,Q,A,d=info["residue"],info["modulus"],info["slope"],info["intercept"]
            u=r if r%2 else r+Q
            if not u:u+=2*Q
            for U in (u,u+2*Q):
                y=s.return_from_word(U,b)
                z=s.return_from_word(y,c)
                self.assertEqual(z,A*((U-r)//Q)+d)
            self.assertEqual(Q,3**(len(b)+len(c)+2))
        x=3;words=[]
        for _ in range(32):
            b=s.marked_block(x,100)
            self.assertTrue(b["complete"])
            words.append(b["inverse_depths"][1:])
            x=b["next_anchor"]
        c=s.compose_returns(words)
        self.assertEqual(c["residue"],1)
        self.assertEqual(c["intercept"],x//3)

    def test_return_mutation_and_integer_vs_haar(self):
        b=s.marked_block(3)["inverse_depths"][1:]
        with self.assertRaises(ValueError):s.return_from_word(3,b)
        # The 3-adic parameter u=0 yields 16u+1=1, fixed by minimal I;
        # this is an explicit non-returning control, not a positive anchor.
        y=1
        for _ in range(20):
            y,a=s.I(y)
            self.assertEqual((y,a),(1,2))
        # Not even monotone on actual terminating positive anchors.
        self.assertIsNotNone(s.height_address(111,200))
        self.assertLess(s.marked_block(111)["next_anchor"],111)

    def test_primal_exact_source_rail(self):
        coeff=s.primal_coefficients(256)
        for c in (1,3,13,111):
            for k,j in product(range(64),range(4)):
                self.assertEqual(s.primal_rail_coefficient(c,k,j),coeff[4*k+j])
        for x in range(1,200,2):
            a,b=s.primal_phase(x)
            self.assertEqual(a*a+b*b,1)
            t=1-F(1,x)
            Fp=(2-t*t)/((t-1)**2+1)
            da,dr=s.primal_forms(x)
            self.assertEqual(s.primal_potential(x),Fp)
            self.assertEqual(da,4/(1+(t-1)**2)/x**2)
            self.assertEqual(dr, 2*(-2*t/(2-t*t)-2*(t-1)/((t-1)**2+1))/x**2)
        self.assertEqual(s.primal_phase(1),(1,0))
        self.assertEqual(s.gaussian_product(s.phase_difference(1,5),s.phase_difference(5,9)),s.phase_difference(1,9))

    def test_primal_sign_aperture_and_gamma(self):
        for Q in (3,9,27):
            self.assertEqual(s.sibling_mod(1,0,1),s.sibling_mod(1,Q,1))
            self.assertEqual((-1)**Q,-1)
            for q in (F(1,4),F(1,3),F(1,16)):
                for n in (0,1,2,3):
                    g=s.cyclic_gamma(2*Q,q,n)
                    self.assertEqual(sum(g),1)
                    self.assertEqual(sum((-1)**j*v for j,v in enumerate(g)),((1-q)/(1+q))**n)
                    a=s.signed_gamma(Q,q,n)
                    self.assertEqual(sum((-1)**j*v for j,v in enumerate(a)),((1-q)/(1+q))**n)
                    self.assertEqual(a,[g[j]-g[j+Q] for j in range(Q)])
                # fractional native chronological Gamma inverse, full endpoint.
                history=[s.S(1,k) for k in range(7)]
                self.assertEqual(s.CC.order(1,4,[history[0]]+[1]*6),history)
                self.assertEqual(s.CC.order(1,F(1,4),[-F(1,4)]*6+[history[-1]],False),history)

    def test_actual_talisman_readout(self):
        from observational_succ.duck_bbp import forcing
        rows={j:(R,D,lanes) for j,R,D,K,lanes in s.CC.talisman_rows(s.CT.birth_bound(4))}
        for h in range(1,5):
            Q=3**h;N=s.CT.birth_bound(h);R,D,lanes=rows[N]
            self.assertEqual(D%Q,0)
            self.assertEqual(sum(lanes),15*forcing(N))
            for c,k in product((1,3,13),(0,1,Q-1,Q+1)):
                x=s.S(c,k);r=s.marked_turn(R,x,h)
                self.assertEqual(s.index_mod(c,r,h),k%Q)
                self.assertEqual(s.marked_turn(R,s.S(c,k+Q),h),r)
            for a in (1,2):
                for frequency in (F(1,Q),F(2,7),F(-1,9)):
                    val=(2**a*R-1)/3
                    self.assertEqual(s.CC.turn(val,frequency),
                        (s.CC.turn(R,frequency*F(2**a,3))+s.CC.turn(F(-1,3),frequency))%1)

    def test_authentic_primal_source_split(self):
        rows=list(s.primal_source_rows(40))
        Y=[F(0)];Z=[F(0)];U=[F(0)]
        for (j,y,z,a,b),(N,R,D,K,L) in zip(rows,s.CC.talisman_rows(40)):
            self.assertEqual(j,N)
            self.assertEqual(15*(y+z),R)
            self.assertEqual(15*sum(a+b),sum(L))
            self.assertEqual(tuple(15*v for v in [a[0]+b[0],a[3]+b[3],a[4]+b[4],a[5]+b[5]]),L)
            for h in (F(1,3),F(1,9),F(-2,7)):
                self.assertEqual(s.CC.turn(R,h),(s.CC.turn(15*y,h)+s.CC.turn(15*z,h))%1)
            Y.append(y);Z.append(z);U.append(R/15)
        for q,forward in ((16,True),(F(1,16),False)):
            for shape in (F(1,2),F(-1,2),F(2)):
                a=s.CC.order(shape,q,Y,forward);b=s.CC.order(shape,q,Z,forward)
                self.assertEqual([x+y for x,y in zip(a,b)],s.CC.order(shape,q,U,forward))

    def test_geometric_cone(self):
        for n in range(1,10):
            for w in [(2,)*n,(1,)*max(0,n-1)+(n+2,)]:
                x,M=s.CC.cylinder(w)
                lo=x+3*M;hi=x+10*M
                ok,period=s.certified_interval(w,lo,hi)
                self.assertEqual(period,M)
                self.assertEqual(ok,all(s.CC.apply(w,z)<z for z in range(lo,hi+1,M)))
        with self.assertRaises(ValueError):s.certified_interval((2,),5,9)
        self.assertLess(s.CC.step(5)[0],5);self.assertLess(s.CC.step(9)[0],9)
        self.assertGreater(s.CC.step(7)[0],7)
        # For arbitrary horizon N, root rail endpoint hits 1 in one step
        # but a point in the real interval grows throughout N steps.
        for n in range(2,80):
            x=2**(n+1)-1; k=0
            while s.S(1,k)<=x:k+=1
            self.assertEqual(s.CC.step(s.S(1,k))[0],1)
            self.assertEqual(s.CC.itinerary(x,n)[0],(1,)*n)
            self.assertGreater(s.CC.itinerary(x,n)[1][-1],x)

if __name__=="__main__":
    unittest.main()
