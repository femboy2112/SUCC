"""Independent symbolic identities and rational receipt replay for PHASIUM."""
import json
from pathlib import Path
import unittest

import sympy as sp
from scripts.native_causal_spectral_probe import run


class NativeCausalSpectralPhaseSpaceTests(unittest.TestCase):
    def test_exact_finite_receipt(self):
        receipt = Path(__file__).resolve().parents[1] / 'research/2026-12-20/principia_phase_space/receipt.json'
        self.assertEqual(run(), json.loads(receipt.read_text()))

    def test_symbolic_native_factorization_and_clock(self):
        # Start from dx/dy and lapse, not the production component formulas.
        y, h = sp.symbols('y h', positive=True)
        c = h**2-sp.Rational(1,4)
        D = y*y-c
        F = 2*(y-h)
        dx = lambda expr: sp.diff(expr,y)*y/sp.sqrt(D)
        fp, fpp = dx(F), sp.simplify(dx(dx(F)))
        self.assertEqual(sp.simplify(fpp+2*c*y/D**2),0)
        primitive = F*fpp-fp**2/2
        self.assertEqual(sp.simplify(dx(primitive)-F*dx(fpp)),0)
        expected = 2*c*F**2*(y*y+2*h*y+c)/D**2
        self.assertEqual(sp.factor(primitive+8*h*h-expected),0)
        self.assertEqual(sp.simplify(fp.subs(y,h)/2-2*h),0)
        self.assertEqual(sp.limit(fp,y,sp.oo)/2,1)
        self.assertEqual(sp.limit(primitive,y,sp.oo),-2)

    def test_mass_family_clock_flux_surface(self):
        h,m,y,c=sp.symbols('h m y c', positive=True)
        yH=h+m/2
        DH=yH*yH-c
        f=2*(y-h)-m
        Dy=y*y-c
        dx=lambda f: sp.diff(f,y)*y/sp.sqrt(Dy)
        horizon_rate=(dx(f).subs(y,yH)/2)**2
        self.assertEqual(sp.simplify(horizon_rate-yH*yH/DH),0)
        self.assertEqual(sp.simplify(horizon_rate-1-c/DH),0)
        self.assertEqual(sp.simplify(sp.diff(c/DH,m)+c*yH/DH**2),0)
        self.assertEqual(sp.simplify((f*dx(dx(f))-dx(f)**2/2+2*horizon_rate).subs(y,yH)),0)

    def test_general_conformal_conservation_and_trace(self):
        u,v = sp.symbols('u v', real=True)
        sigma=sp.Function('sigma')(u,v)
        # Work in B units; t_u,t_v independent functions.
        Tuu=sp.diff(sigma,u,2)-sp.diff(sigma,u)**2+sp.Function('a')(u)
        Tuv=-sp.diff(sigma,u,v)
        Tvv=sp.diff(sigma,v,2)-sp.diff(sigma,v)**2+sp.Function('b')(v)
        self.assertEqual(sp.simplify(sp.diff(Tuu,v)+sp.diff(Tuv,u)-2*sp.diff(sigma,u)*Tuv),0)
        self.assertEqual(sp.simplify(sp.diff(Tvv,u)+sp.diff(Tuv,v)-2*sp.diff(sigma,v)*Tuv),0)
        R=8*sp.exp(-2*sigma)*sp.diff(sigma,u,v)
        self.assertEqual(sp.simplify(-4*sp.exp(-2*sigma)*Tuv-R/2),0)
        eta,zeta=sp.Function('eta')(u,v),sp.Function('zeta')(u,v)
        e,f=sp.symbols('e f')
        pert=sigma+e*eta+f*zeta
        response=sp.diff(pert,u,2)-sp.diff(pert,u)**2
        mixed=sp.diff(response,e,f)
        self.assertEqual(sp.simplify(mixed+2*sp.diff(eta,u)*sp.diff(zeta,u)),0)

    def test_schwarzian_transport_independent_derivatives(self):
        U,k,g=sp.symbols('U k g', real=True, nonzero=True)
        P=U+g*U**3
        # In U coordinates d/du=-kU d/dU; compute chain identity directly.
        def S(p,D):
            q=D(p); r=D(q); s=D(r)
            return s/q-sp.Rational(3,2)*(r/q)**2
        lhs=S(P,lambda x:-k*U*sp.diff(x,U))
        rhs=k*k*U*U*S(P,lambda x:sp.diff(x,U))-k*k/2
        self.assertEqual(sp.factor(lhs-rhs),0)

    def test_interior_endpoint_and_clock_algebra(self):
        # Exact symbolic leading residue, independent of rational grade samples.
        D,z,c,h,Fs,E,a,b=sp.symbols('D z c h Fs E a b', nonzero=True)
        F=sp.symbols('F', nonzero=True)
        fp2=4*z*z/D; fpp=-2*c*z/D**2
        tt=4*F*fpp-fp2+2*(a+b)
        xx=(-fp2+2*(a+b))/F**2
        tx=2*(b-a)/F
        # w is bounded at the endpoint: square root not necessary to check leading term.
        w=sp.symbols('w')
        density=tt*E**2/F**2+2*tx*w*E/F+xx*(E**2-F)
        self.assertEqual(sp.simplify(sp.limit(D**2*density,D,0)+8*c*z*E**2/F),0)
        self.assertEqual(sp.simplify(sp.limit(D*density.subs(E,0),D,0)-4*z*z/F),0)
        # Rationalize dv/dtau before the horizon, avoiding coordinate divergence.
        self.assertEqual(sp.simplify((E-w)*(E+w)-(E**2-w*w)),0)
        # Set w^2=E^2-F; numerator product equals F, hence the reciprocal formula.
        self.assertEqual(sp.expand((E-w)*(E+w)).subs(w*w,E*E-F),F)

    def test_nonlinear_dilaton_constraint_propagation(self):
        # Derive the mixed system and differentiate the constraints on shell.
        u,v=sp.symbols('u v', real=True)
        gamma,G=sp.symbols('gamma G', positive=True)
        sigma=sp.Function('sigma')(u,v)
        psi=sp.Function('psi')(u,v)
        phi=psi-gamma*sigma
        V=sp.Function('V')
        X=sp.symbols('X')
        Vp=sp.diff(V(X),X).subs(X,phi)
        ss=-sp.exp(2*sigma)*Vp/8
        pp=-sp.exp(2*sigma)*V(phi)/4
        for i,j in ((u,v),(v,u)):
            C=sp.diff(psi,i,2)-2*sp.diff(sigma,i)*sp.diff(psi,i)+gamma*sp.diff(sigma,i)**2+G*sp.Function('t')(i)
            derivative=sp.diff(C,j).subs({sp.diff(psi,i,2,j):sp.diff(pp,i),sp.diff(sigma,i,j):ss,sp.diff(psi,i,j):pp},simultaneous=True)
            self.assertEqual(sp.simplify(derivative),0)
        # Distinct stress selected on the same regular characteristic produces
        # the nontrivial exact solution of the constraint, not a fitted trace.
        k,J=sp.symbols('k J', positive=True)
        trace=G*J/k**2*(sp.exp(k*v)-1-k*v)
        self.assertEqual(sp.simplify(sp.diff(trace,v,2)-k*sp.diff(trace,v)-G*J),0)
        self.assertEqual(trace.subs(v,0),0)
        self.assertEqual(sp.diff(trace,v).subs(v,0),0)
        self.assertEqual(sp.diff(trace,v,2).subs(v,0),G*J)



if __name__ == '__main__':
    unittest.main()
