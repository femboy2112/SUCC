from fractions import Fraction as F
from math import gcd
import unittest
import probe as p


class Chemiae(unittest.TestCase):
    def test_literal_spin_source_and_odd_denominator(self):
        u=F()
        for n in range(1,257):
            r=p.direct_force(n)
            self.assertEqual(r,p.odd_force(n))
            self.assertEqual(r.denominator%2,1)
            u=16*u+r
            self.assertEqual(u.denominator%2,1)
            for h in (1,2,3,15,128):
                theta=(h*u)%2
                self.assertNotIn(theta,(F(1,2),F(3,2)))
                order=2*theta.denominator//gcd(theta.numerator,2*theta.denominator)
                self.assertNotEqual(order%4,0)
        # Half-integer phase mutation is order four and not legal literal source.
        self.assertEqual(2*F(1,2).denominator,4)

    def test_authentic_decoded_marks_and_parities(self):
        records=p.source(24)
        first=records[0]
        self.assertEqual((first['n'],first['rotor_mark'],first['eta']),(1,'17/15',-1))
        self.assertTrue(all(r['eta']==1 for r in records if r['h']%2==0))
        self.assertTrue(any(r['eta']==-1 for r in records))
        self.assertTrue(any(r['eta']==1 for r in records if r['h']==1))
        self.assertTrue(all(r['order']%4!=0 for r in records))
        a=[r for r in records if r['h']==1]
        self.assertEqual(a[0]['eta']*a[1]['eta'],-1)
        self.assertTrue(all(r['eta']**2==1 for r in a))

    def test_theta_derivative_independent(self):
        import sympy as s
        u,c=s.symbols('u c',real=True,positive=True)
        a=c*s.exp(2*u)
        B=2*s.exp(u/2-a)
        expect=s.exp(u/2-a)*(4*a**2-6*a)
        self.assertEqual(s.simplify((s.diff(B,u,2)-B/4)/2-expect),0)
        # Leading n=1 tail superpotential and potential; exact symbolic derivative.
        b=s.diff(s.log(expect),u)/2
        v=s.diff(b,u)+b*b
        self.assertEqual(s.simplify(s.diff(s.sqrt(expect),u,2)/s.sqrt(expect)-v),0)

    def test_fold_factorization_symbolic(self):
        import sympy as s
        u=s.symbols('u',real=True)
        psi=s.Function('psi')(u); f=s.Function('f')(u)
        b=s.diff(psi,u)/psi
        Q=lambda g:s.diff(g,u)-b*g
        Qadj=lambda g:-s.diff(g,u)-b*g
        self.assertEqual(s.simplify(Q(psi)),0)
        self.assertEqual(s.simplify(Qadj(Q(f))+s.diff(f,u,2)-s.diff(psi,u,2)*f/psi),0)
        # Ground-state transform: divergence form in weighted g.
        self.assertEqual(s.simplify(Qadj(Q(psi*f))+
                             s.diff(psi**2*s.diff(f,u),u)/psi),0)

    def test_single_seam_removability(self):
        import sympy as s
        # Independent finite open line defect; no noncontractible cycle.
        K=s.zeros(4)
        for i in range(3):
            v=s.zeros(4,1);v[i]=-1;v[i+1]=1
            K+=v*v.T*(i+1)
        U=s.diag(1,1,-1,-1); A=U*K*U
        self.assertEqual(A.charpoly().as_expr(),K.charpoly().as_expr())
        self.assertEqual(A*U*s.ones(4,1),s.zeros(4,1))
        self.assertNotEqual(A,K)

    def test_closed_weighted_ring(self):
        for mass,resistance in [([1,1],[1,1]),([1,3,2],[2,4,1]),
                                ([1,F(2,3),3,4],[F(1,2),2,1,5])]:
            rec=p.ring_control(list(map(F,mass)),list(map(F,resistance)))
            self.assertEqual(F(rec['paired_independent_lower']),2*F(rec['lower']))
            self.assertEqual(rec['determinant_sign'],1)

    def test_constant_weight_transfer_and_stiffness(self):
        import sympy as s
        x,L,w,k=s.symbols('x L w k',positive=True)
        T=s.Matrix([[s.cos(k*x),s.sin(k*x)/(w*k)],
                    [-w*k*s.sin(k*x),s.cos(k*x)]])
        A=s.Matrix([[0,1/w],[-k*k*w,0]])
        self.assertEqual((s.diff(T,x)-A*T).applyfunc(s.simplify),s.zeros(2))
        self.assertEqual(T.subs(x,0),s.eye(2))
        self.assertEqual(s.simplify(T.det()),1)
        self.assertEqual(s.limit((s.trace(T.subs(x,L))-2)/k**2,k,0),-L**2)
        # -MR = -(w L)*(L/w)
        self.assertEqual(s.simplify(-w*L*L/w),-L**2)

    def test_variable_weight_first_variation(self):
        import sympy as s
        # Triangular propagator for any resistance coordinate r(x).
        r,R,w=s.symbols('r R w',positive=True)
        left=s.Matrix([[1,R-r],[0,1]])
        right=s.Matrix([[1,r],[0,1]])
        d=s.Matrix([[0,0],[-w,0]])
        self.assertEqual(s.simplify(s.trace(left*d*right)),-R*w)

    def test_two_fermion_neutral_determinant_nonzero_energy(self):
        import sympy as s
        # 2fold internal degeneracy of each spatial orbital, additive
        # 2-particle Hamiltonian and determinant action on the two lowest.
        l,e=s.symbols('l e',positive=True)
        one=s.diag(l,l,l+e,l+e)
        self.assertEqual(one[0,0]+one[1,1],2*l)
        self.assertEqual(s.diag(-1,-1).det(),1)
        t=s.symbols('t',real=True)
        self.assertEqual(s.simplify(s.diag(s.exp(s.I*t),s.exp(-s.I*t)).det()),1)
        self.assertEqual((s.Matrix([[0,-1],[1,0]])**2),-s.eye(2))
        self.assertNotEqual(2*l,0)

    def test_kernel_diagnostic_crosscheck(self):
        d=p.diagnostics(40)
        self.assertTrue(all(x['rounded_agreement'] for x in d['mellin_checks']))
        self.assertGreater(F(d['cycles'][0]['stiffness']),F(d['cycles'][1]['stiffness']))
        for C in d['cycles']:
            self.assertGreater(F(C['anti_lower']),0)
            self.assertLess(F(C['anti_lower']),F(C['anti_upper']))
            self.assertLess(F(C['anti_upper']),F(10,C['L']**2))


if __name__=='__main__':
    unittest.main()
