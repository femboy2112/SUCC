"""Exact field-equation/initial-data discriminators."""
from fractions import Fraction as F
from math import comb, factorial
import unittest
import probe as d


class Dynamics(unittest.TestCase):
    def test_pascal_exact_recursion(self):
        for i in range(12):
            for k in range(12):
                v=d.P(i,k)
                self.assertEqual(v,sum(comb(i,l)*comb(k,l) for l in range(min(i,k)+1)))
                self.assertEqual(d.P(i+1,k+1)-d.P(i+1,k)-d.P(i,k+1)+v,v)
                self.assertEqual(d.corner(i,k),(v,d.P(i+1,k)-v,d.P(i,k+1)-v))

    def test_umbral_trace_and_focus_obstruction(self):
        N=10
        phi={(k,k):F(1,factorial(k)**2) for k in range(N//2+1)}
        self.assertEqual(d.trunc(d.deriv(d.deriv(phi,0),1),N-2),d.trunc(phi,N-2))
        # At positive u,v the finite umbral second derivative, with >=2 terms,
        # is positive, whereas positive matter and constant sigma require <=0.
        dd=d.deriv(d.deriv(phi,0),0)
        self.assertGreater(sum(dd.values()),0)
        self.assertTrue(all(a>0 for a in dd.values()))

    def test_actual_history_initial_data(self):
        cases=d.source_records(16)
        self.assertEqual(len(cases),3)
        for kind,G in cases:
            a,b,c=G
            j=d.jet(G,6)
            charge,R=d.verify(j,G,6)
            self.assertEqual(R[0,0],2-2*c)
            self.assertEqual(j[0][2,0],-3*a)
            self.assertEqual(j[0][0,2],-3*b)
            self.assertEqual(j[0][1,1],6)
            self.assertEqual(charge[0,0],-4)
        self.assertNotEqual(cases[0][1][2],cases[1][1][2])

    def test_vacuum_and_rank_deficient(self):
        for G in [(F(0),F(0),F(0)),(F(1),F(1),F(1)),
                  (F(1),F(1),F(-1)),(F(0),F(3,7),F(0))]:
            j=d.jet(G,6,vol=(1,3),lam=F(2,5),kap=F(4,3))
            charge,R=d.verify(j,G,6,F(2,5),F(4,3))
            if not any(G):
                self.assertEqual(charge,d.const(charge.get((0,0),F())))
        with self.assertRaises(AssertionError):
            d.jet((F(1),F(1),F(2)))

    def test_scale_gauge(self):
        G=(F(5,7),F(3,5),-F(2,7)); N=5
        one=d.jet(G,N,kap=F(1))
        # Raw amplitude squared rescales Gram; compensate kappa.
        two=d.jet(tuple(9*v for v in G),N,kap=F(1,9))
        self.assertEqual(one,two)
        self.assertEqual(d.verify(one,G,N),d.verify(two,tuple(9*v for v in G),N,kap=F(1,9)))

    def test_volume_equation_and_constraint_mutation(self):
        G=(F(1),F(1),F(1,3)); N=5
        j=d.jet(G,N)
        self.assertTrue(d.verify(j,G,N))
        wrong=[p.copy() for p in j]; wrong[1][1,1]+=F(1,100)
        with self.assertRaises(AssertionError):
            d.verify(wrong,G,N)
        wrong=[p.copy() for p in j]; wrong[0][2,0]+=F(1,3)
        with self.assertRaises(AssertionError):
            d.verify(wrong,G,N)

    def test_refinement_jet_consistency(self):
        G=(F(2,3),F(3,4),F(-1,2))
        self.assertEqual(d.jet(G,4),[d.trunc(p,4) for p in d.jet(G,7)])
        d.verify(d.jet(G,7),G,7)

    def test_independent_3d_einstein_tensor(self):
        # Symbolic metric oracle: independent Christoffel/Ricci calculation,
        # not substitution of the derived warped-product formula.
        import sympy as s
        u,v,t=s.symbols('u v t',real=True)
        x=(u,v,t)
        sig=u*v+u**2/3
        phi=2+u+v+u*v+u**2
        g=s.Matrix([[0,-s.exp(2*sig),0],[-s.exp(2*sig),0,0],[0,0,phi**2]])
        gi=g.inv()
        C=[[[s.simplify(sum(gi[a,h]*(s.diff(g[h,c],x[b])+s.diff(g[h,b],x[c])-s.diff(g[b,c],x[h]))/2 for h in range(3)))
             for c in range(3)] for b in range(3)] for a in range(3)]
        Ric=s.Matrix(3,3,lambda b,c:s.simplify(sum(
            s.diff(C[a][b][c],x[a])-s.diff(C[a][b][a],x[c])
            +sum(C[a][a][h]*C[h][b][c]-C[a][c][h]*C[h][b][a] for h in range(3)) for a in range(3))))
        R=s.simplify(s.trace(gi*Ric)); Einstein=Ric-g*R/2
        target=s.Matrix([
            [(-s.diff(phi,u,2)+2*s.diff(sig,u)*s.diff(phi,u))/phi, s.diff(phi,u,v)/phi,0],
            [s.diff(phi,u,v)/phi,(-s.diff(phi,v,2)+2*s.diff(sig,v)*s.diff(phi,v))/phi,0],
            [0,0,-2*phi**2*s.exp(-2*sig)*s.diff(sig,u,v)]])
        for a,b in ((a,b) for a in range(3) for b in range(3)):
            self.assertEqual(s.simplify(Einstein[a,b]-target[a,b]),0)

    def test_conformal_action_euler_lagrange(self):
        # Independently vary the gauge-restricted bulk Lagrangian and
        # recover all three evolution equations. Null constraints
        # require the unrestricted metric variation and are tested above.
        import sympy as s
        u,v=s.symbols('u v')
        p=s.Function('p')(u,v); z=s.Function('z')(u,v)
        X=s.Function('X')(u,v)
        k,l=s.symbols('k l', nonzero=True)
        L= (2*p*s.diff(z,u,v)-l*p*s.exp(2*z))/k+p*s.diff(X,u)*s.diff(X,v)
        eqs=s.euler_equations(L,[p,z,X],[u,v])
        expr=[s.simplify(eq.lhs) for eq in eqs]
        expect=[(2*s.diff(z,u,v)-l*s.exp(2*z))/k+s.diff(X,u)*s.diff(X,v),
                2*(s.diff(p,u,v)-l*p*s.exp(2*z))/k,
                -(2*p*s.diff(X,u,v)+s.diff(p,u)*s.diff(X,v)+s.diff(p,v)*s.diff(X,u))]
        for a,b in zip(expr,expect):
            self.assertEqual(s.simplify(a-b),0)


if __name__=='__main__':
    unittest.main()
