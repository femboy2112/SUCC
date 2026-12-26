import sys,unittest
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_cyclotomiae_geminae"
sys.path.insert(0,str(P))
import geminae as G

class TwinCyclo(unittest.TestCase):
    def test_projectors(self):
        ps={d:G.projector(d) for d in G.DIV}
        self.assertEqual(G.combine(ps),G.basis(0))
        for d,p in ps.items():
            for e,q in ps.items():
                self.assertEqual(G.conv(p,q),p if d==e else (F(),)*12)
        self.assertEqual(ps[12],G.add(G.sub(G.sub(G.basis(0),G.avg(2)),G.avg(3)),G.avg(6)))
    def test_full_modular_crt(self):
        v=tuple(F((-1)**j*(j*j+3),6) for j in range(12))
        for p in (5,7,11):
            for e in (1,3,7):
                r=G.modular_recover(v,p,e)
                self.assertEqual(sum(map(len,r.values())),12)
        with self.assertRaises(ValueError):G.modular_recover(v,3,2)
    def test_local_field_sheets(self):
        for p in (5,7,11):
            for e in (1,2,5,7):
                r=G.local(p,e)
                self.assertEqual(r["scalar"]%p,G.local(p,1)["scalar"])
                if p!=7:self.assertEqual((r["native_scale"]**2*r["quadratic_D"]-73)%p**e,0)
    def test_phase_bookkeeper(self):
        for n in range(-100,120):
            a,b=n%4,n%3
            self.assertEqual((9*a+4*b)%12,n%12)
            self.assertEqual(n,12*(n//12)+n%12)
        for p in (5,7,11):
            f=G.local(p,4)["quadratics"][0]
            self.assertEqual(len({G.poly_rem(G.basis(n),f,p**4) for n in range(12)}),12)
    def test_bernoulli(self):
        self.assertEqual(G.B2(F(1,2)),-F(1,12))
        self.assertEqual(G.B2(0),F(1,6))
        for x in (F(0),F(1,3),F(2,7)):
            self.assertEqual(sum(G.B2((x+j)/12) for j in range(12)),G.B2(x)/12)
        k=G.green()
        self.assertEqual(sum(k),0)
        self.assertEqual(k[0],F(143,864))
        self.assertEqual(k[0]-k[6],F(1,4))
    def test_green_spectrum(self):
        out={d:G.trace_green(G.projector(d)) for d in G.DIV}
        self.assertEqual(out,{1:0,2:F(1,288),3:F(1,108),4:F(1,72),6:F(1,36),12:F(1,9)})
        self.assertEqual(sum(out.values()),F(143,864))
    def test_gamma_trace(self):
        for s in (0,1,2,3,7):
            self.assertEqual(G.gamma_trace(s),G.closed_trace(s))
        self.assertLess(G.gamma_trace(4),G.gamma_trace(1))
        self.assertEqual(G.gamma_cyclic(2),G.conv(G.gamma_cyclic(1),G.gamma_cyclic(1)))
        for s in (1,2,4):
            w=G.gamma_cyclic(s)
            self.assertEqual(sum(w),1)
            self.assertTrue(all(a>0 for a in w))
    def test_gamma_geometric_independent(self):
        a=G.gamma_cyclic(1)
        partial=[sum((1-G.rho)*G.rho**d for d in range(48) if d%12==j) for j in range(12)]
        for x,y in zip(a,partial):self.assertGreaterEqual(x,y);self.assertLessEqual(x-y,G.rho**48)
    def test_alias(self):
        t,u=G.alias()
        self.assertNotEqual(G.sectors(t),G.sectors(u))
        self.assertEqual(G.poly_rem(G.sub(t,u),G.PHI[12]),(0,)*4)
    def test_literal_poles(self):
        r=G.pole_receipt()
        self.assertEqual(r["phase24"],[21,12,9,6])
        self.assertEqual(r["energy"],F(199,32))
        self.assertEqual(r["sectors"][12],F(65,12))
        self.assertEqual(r["primitive_fraction"],F(520,597))
        self.assertEqual(r["primitive_C"],F(35,4))
        self.assertLess(r["gamma_primitive"][2],r["gamma_primitive"][1])
    def test_actual_carry(self):
        _,_,_,v,l,t=G.carry_ledger(32)
        for r,z in zip(l,t):
            n=r["n"]
            self.assertEqual(n,z["address"]+12*z["winding12"])
            for p in (5,11):
                for W in ("P","Q"):
                    self.assertEqual(r["marks"][p][W]["charge"],z["marks"][p][W]["charge"])
        self.assertEqual(len(v),33)
    def test_actual_gamma(self):
        _,_,_,v=G.T.C.recover(24)
        m=G.marked_gamma(v,F(3,2),24)
        for rail in m:
            for r in rail["rows"]:
                self.assertEqual(sum(r["folded"]),r["sum"])
                self.assertEqual(sum(z["force"]*z["weight"] for z in r["terms"]),r["sum"])
    def test_fixed_lag_path(self):
        _,_,_,v=G.T.C.recover(40)
        for bank in G.path_replay(v):
            self.assertEqual({r["grade"] for r in bank["paths"]},{bank["d"]%12})
    def test_selected_resonance(self):
        # For an arbitrary marked input that follows the inverse character,
        # every shifted contribution reaches one grade: scalar gap is inapplicable.
        for n in (0,2,12):
            a=G.gamma_cyclic(3)
            z=(F(),)*12
            for j in range(12):
                z=G.add(z,G.conv(G.scale(G.basis(j),a[j]),G.basis(n-j)))
            self.assertEqual(z,G.basis(n))
if __name__=="__main__":unittest.main()
