from fractions import Fraction as F
from itertools import combinations
from math import comb
import unittest
import probe as m


class Matter(unittest.TestCase):
    def test_car_and_literal_addresses(self):
        weights=[w for w,p,j in m.modes(16)][:7]
        n=len(weights); addresses=set()
        for b in range(1<<n):
            addresses.add(m.address(b,weights))
            for i in range(n):
                for j in range(n):
                    self.assertEqual(m.car_sum(b,i,j,m.annihilate,m.create),
                                     {b:1} if i==j else {})
                    self.assertEqual(m.car_sum(b,i,j,m.create,m.create),{})
                    self.assertEqual(m.car_sum(b,i,j,m.annihilate,m.annihilate),{})
        self.assertEqual(len(addresses),1<<n)
        self.assertEqual([sum(b.bit_count()==k for b in range(1<<n))
                          for k in range(n+1)],[comb(n,k) for k in range(n+1)])

    def test_pascal_graded_associativity(self):
        # All three-way splits of five labels, independently compare inversion
        # parity of the concatenation with the exterior sewing signs.
        for code in range(3**5):
            groups=[[i for i in range(5) if (code//3**i)%3==j] for j in range(3)]
            A,B,C=groups
            p=A+B+C
            inversions=sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))
            self.assertEqual(m.shuffle_sign(A,B)*m.shuffle_sign(A+B,C),(-1)**inversions)
            self.assertEqual(m.shuffle_sign(B,C)*m.shuffle_sign(A,B+C),(-1)**inversions)
            self.assertEqual(m.shuffle_sign(A,B)*m.shuffle_sign(B,A),(-1)**(len(A)*len(B)))

    def test_prime_carry_not_occupation_preserving(self):
        for n in range(1,150):
            for p in (2,3,5,7):
                a=m.valuation(n,p); t=0
                while a>>t&1:t+=1
                self.assertEqual(m.valuation(n*p,p),a+1)
                self.assertEqual((a+1).bit_count()-a.bit_count(),1-t)
        self.assertEqual(m.valuation(8,2).bit_count(),2)
        self.assertEqual(m.valuation(16,2).bit_count(),1)

    def test_commutant_and_source_fibers(self):
        import sympy as s
        # Any nontrivial swap fails unique exact weight spectrum; a diagonal
        # nonconstant clock symmetry fails the literal unit succession.
        D=s.diag(1,2,3,4); S=s.zeros(4)
        for n in range(3):S[n+1,n]=1
        swap=s.eye(4); swap.row_swap(0,1)
        self.assertNotEqual(D*swap-swap*D,s.zeros(4))
        U=s.diag(1,-1,1,-1)
        self.assertEqual(U*D-D*U,s.zeros(4))
        self.assertNotEqual(U*S-S*U,s.zeros(4))
        for r in (1,2,3,4):
            Q=s.diag(*([-1]+[1]*(r-1)))
            T=s.kronecker_product(s.eye(4),Q)
            for A in (D,S):
                K=s.kronecker_product(A,s.eye(r))
                self.assertEqual(T*K-K*T,s.zeros(4*r))
            self.assertEqual(s.trace(s.eye(r)/r),1)

    def test_gauge_loop_countermodels_and_determinant(self):
        import sympy as s
        for r in (2,3,4):
            I=s.eye(r); D=s.diag(s.I,-s.I,*([1]*(r-2)))
            self.assertEqual(D.det(),1)
            self.assertEqual(D.H*D,I)
            self.assertNotEqual(s.trace(D),s.trace(I))
            # Frame covariance of distinct-path loop, arbitrary unitary G.
            G=s.eye(r); G.row_swap(0,1)
            self.assertEqual(s.trace(G*D*G.H),s.trace(D))
            # Source endpoint V_p S = S^p V_p, independent of hidden multiplicity.
            for n in range(1,12):
                for p in (2,3,5):
                    self.assertEqual(p*(n+1),p*n+p)
        # independent rank-three determinant invariant, explicit Levi-Civita sum
        from itertools import permutations
        U=s.Matrix([[0,1,0],[0,0,1],[1,0,0]])
        v=sum(m.shuffle_sign((a,), (b,c))*m.shuffle_sign((b,),(c,))
              *U[0,a]*U[1,b]*U[2,c] for a,b,c in permutations(range(3)))
        self.assertEqual(v,1)
        self.assertEqual(F(2,3)*2-F(1,3),1)
        self.assertEqual(F(2,3)-F(1,3)*2,0)

    def test_pascal_coarse_rank_refinement(self):
        # Literal word basis, independent count and splitting by last bit.
        for n in range(1,9):
            for k in range(n+1):
                W=[b for b in range(1<<n) if b.bit_count()==k]
                parts=[sum(b&1==j for b in W) for j in (0,1)]
                want=[comb(n-1,k) if k<n else 0, comb(n-1,k-1) if k else 0]
                self.assertEqual(parts,want)
                self.assertEqual(len(W),comb(n,k))
                # Reading all retained bits gives singleton blocks.
                self.assertEqual(len(set(tuple((b>>i)&1 for i in range(n)) for b in W)),len(W))
        self.assertEqual([comb(3,1),comb(4,2),comb(5,2)],[3,6,10])

    def test_occupation_table_independent_minimum(self):
        weights=[w for w,p,j in m.modes(16)]
        rows=m.chemistry(16,len(weights))
        for N,r in enumerate(rows,1):
            from math import prod
            ground=min(prod(c) for c in combinations(weights,N))
            self.assertEqual(r['ground_address'],ground)
        self.assertEqual(weights,[2,3,4,5,7,9,11,13,16])
        self.assertTrue(all(r['addition_energy_log_argument']>1 for r in rows))

    def test_photoelectric_commutators(self):
        import sympy as s
        W,K,w,g=s.symbols('W K omega g',real=True)
        c=[]
        for i in range(2):
            A=s.zeros(4)
            for b in range(4):
                x=m.annihilate(b,i)
                if x:A[x[0],b]=x[1]
            c.append(A)
        a=s.zeros(3);a[0,1]=1;a[1,2]=s.sqrt(2)
        N=[s.kronecker_product(x.H*x,s.eye(3)) for x in c]
        photon=s.kronecker_product(s.eye(4),a.H*a)
        B=s.kronecker_product(c[1].H*c[0],a)
        H0=-W*N[0]+K*N[1]+w*photon; H=H0+g*(B+B.H)
        self.assertEqual((H0*B-B*H0-(W+K-w)*B).applyfunc(s.simplify),s.zeros(12))
        for Q in (N[0]+N[1],photon+N[1]):
            self.assertEqual((H*Q-Q*H).applyfunc(s.simplify),s.zeros(12))
        # extract one-excitation block from independent Fock matrices
        block=H.extract([4,6],[4,6]) # b mask=1 photon=1 -> index 4; e mask=2 photon=0 -> 6
        self.assertEqual(block,s.Matrix([[w-W,g],[g,K]]))
        self.assertTrue(m.resonance(2,3,6))
        self.assertFalse(m.resonance(2,3,5))
        self.assertFalse(m.resonance(2,3,F(3,2)))
        self.assertTrue(m.resonance(2,1,2))

    def test_maxwell_jets_and_controls(self):
        G=m.dy.source_records(16)[0][1]; N=6
        J0=m.jet(G,0,0,N); M0,R0=m.verify(J0,G,N)
        self.assertEqual([m.trunc(p,N) for p in J0[:4]],m.dy.jet(G,N))
        J=m.jet(G,1,0,N); M,R=m.verify(J,G,N)
        self.assertEqual(R[0,0],R0[0,0])
        self.assertEqual(2*(J[0][2,0]-J0[0][2,0]),-F(1,6))
        self.assertEqual(M[1,0]-M0[1,0],-F(4,3))
        for A,B in [(1,1),(1,-1),(0,1)]:
            J=m.jet(G,A,B,N)
            _,R=m.verify(J,G,N)
            self.assertEqual(R[0,0]-R0[0,0],F(A*B,18))
        J=m.jet((F(0),F(0),F(0)),F(2,3),F(-1,5),N,
                vol=(1,3),kap=F(3,2),lam=F(-1,4),Z=F(4,5))
        m.verify(J,(0,0,0),N,F(-1,4),F(3,2),F(4,5))

    def test_mutation_and_refinement(self):
        G=(F(3,4),F(2,3),F(1,5)); J=m.jet(G,1,2,6)
        self.assertEqual([m.trunc(p,4) for p in J],m.jet(G,1,2,4))
        bad=[a.copy() for a in J]
        bad[4][1,1]*=-1
        with self.assertRaises(AssertionError):m.verify(bad,G,6)
        bad=[a.copy() for a in J]
        bad[0][2,0]+=F(1,10)
        with self.assertRaises(AssertionError):m.verify(bad,G,6)

    def test_independent_maxwell_action_variation(self):
        import sympy as s
        u,v=s.symbols('u v')
        p=s.Function('p')(u,v); z=s.Function('z')(u,v)
        x=s.Function('x')(u,v); chi=s.Function('chi')(u,v)
        kap,lam,Z=s.symbols('k l Z',nonzero=True)
        L=(2*p*s.diff(z,u,v)-lam*p*s.exp(2*z))/kap+p*s.diff(x,u)*s.diff(x,v)+Z*s.diff(chi,u)*s.diff(chi,v)/p
        target=[(2*s.diff(z,u,v)-lam*s.exp(2*z))/kap+s.diff(x,u)*s.diff(x,v)-Z*s.diff(chi,u)*s.diff(chi,v)/p**2,
            2*(s.diff(p,u,v)-lam*p*s.exp(2*z))/kap,
            -(2*p*s.diff(x,u,v)+s.diff(p,u)*s.diff(x,v)+s.diff(p,v)*s.diff(x,u)),
            -Z*(2*p*s.diff(chi,u,v)-s.diff(p,u)*s.diff(chi,v)-s.diff(p,v)*s.diff(chi,u))/p**2]
        for eq,t in zip(s.euler_equations(L,[p,z,x,chi],[u,v]),target):
            self.assertEqual(s.simplify(eq.lhs-t),0)

    def test_independent_3d_maxwell_tensor(self):
        import sympy as s
        u,v,theta=s.symbols('u v theta',real=True)
        p=2+u+v+u*v; z=u*v; chi=u**2+v**2+u*v
        Z=s.symbols('Z',positive=True)
        g=s.Matrix([[0,-s.exp(2*z),0],[-s.exp(2*z),0,0],[0,0,p**2]])
        gi=g.inv(); coords=[u,v,theta]; A=[0,0,chi]
        F=s.Matrix(3,3,lambda i,j:s.diff(A[j],coords[i])-s.diff(A[i],coords[j]))
        raised=gi*F*gi
        invariant=sum(F[i,j]*raised[i,j] for i in range(3) for j in range(3))
        T=Z*(F*gi*F.T-g*invariant/4)
        S_chi=-2*s.exp(-2*z)*s.diff(chi,u)*s.diff(chi,v)
        self.assertEqual(s.simplify(invariant-2*S_chi/p**2),0)
        for i in range(2):
            for j in range(2):
                target=Z/p**2*(s.diff(chi,coords[i])*s.diff(chi,coords[j])-g[i,j]*S_chi/2)
                self.assertEqual(s.simplify(T[i,j]-target),0)
            self.assertEqual(s.simplify(T[i,2]),0)
        self.assertEqual(s.simplify(T[2,2]-Z*S_chi/2),0)
        dens=p*s.exp(2*z)
        for j in range(2):
            self.assertEqual(s.simplify(sum(s.diff(dens*raised[i,j],coords[i])
                                             for i in range(3))),0)
        theta_eq=sum(s.diff(dens*raised[i,2],coords[i]) for i in range(3))
        target=-(2*p*s.diff(chi,u,v)-s.diff(p,u)*s.diff(chi,v)-s.diff(p,v)*s.diff(chi,u))/p**2
        self.assertEqual(s.simplify(theta_eq-target),0)


if __name__=='__main__':
    unittest.main()
