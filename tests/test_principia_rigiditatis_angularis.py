import unittest, runpy, math, cmath
from pathlib import Path
from fractions import Fraction as F
from itertools import product
A=runpy.run_path(str(Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_rigiditatis_angularis/angular.py"))

class Angular(unittest.TestCase):
    def test_fixed_frame_endpoint(self):
        for d in (7,23,29):
            for s in (1,-1):
                r=A["frame_aperture"](F(s*19**2,d),2,48)
                self.assertGreaterEqual(2*r["mismatches"],r["B"]-r["L"])
    def test_scope_negative_controls(self):
        for xi,k in [(F(1,7),2),(F(19,23),1),(F(19**2,16),2)]:
            with self.assertRaises(ValueError):A["frame_aperture"](xi,k,40)
        with self.assertRaises(ValueError):A["stable_floor"](F(9,10),F(11,10))
    def test_grid_controls(self):
        for M in (2,3,4):
            for a in (F(0),F(1,3),F(1)):
                self.assertEqual(A["interaction_energy"](A["grid_control"](M,a),M),(M-1)*a*a)
    def test_independent_binary_contrast(self):
        rows=[(0,(),b,F(1+sum(b))) for b in product(range(2),repeat=6)]
        total=sum(r[3] for r in rows)
        direct=sum((-1)**sum(b)*w for _,_,b,w in rows)/total
        self.assertEqual(A["interaction_energy"](rows,2),direct**2)
        rows[0]=(0,(),rows[0][2],F(19))
        total=sum(r[3] for r in rows)
        direct=sum((-1)**sum(b)*w for _,_,b,w in rows)/total
        self.assertEqual(A["interaction_energy"](rows,2),direct**2)
    def test_actual_cells(self):
        P=A["P"];rows,ledger=A["selected_cells"](48,{p:1 for p in P},{p:p for p in P},2,2)
        self.assertEqual(len(rows),48)
        for rec in ledger:
            self.assertEqual(rec["raw"],rec["complement"]+sum(rec["augmented"].values()))
            self.assertEqual(len(rec["primary"]),5)
            self.assertEqual(rec["bins"][-1],A["stable_floor"](*(2*x for x in rec["residual_interval"]))%2)
        self.assertGreaterEqual(A["interaction_energy"](rows,2),0)
    def test_primitive_negative_values(self):
        for r in range(1,9):
            self.assertEqual(A["pole_energy"](r),A["negative_value_energy"](r))
            self.assertEqual(A["green"](r,0),(-1)**r*A["negative_zeta"](r)/math.factorial(2*r-1))
        self.assertEqual(A["pole_energy"](1),F(65,24))
        self.assertEqual(A["pole_energy"](2),F(5455,82944))
    def test_literal_fourier_independent(self):
        for h in range(1,64,2):
            z=sum(w*cmath.exp(2j*math.pi*h*float(x)) for x,w in A["POLES"])
            self.assertAlmostEqual(abs(z)**2,30+15*math.sqrt(2)*A["chi8"](h),places=10)
        mutant=tuple((x,w) for (x,_),w in zip(A["POLES"],[3,-1,-1,-1]))
        self.assertNotEqual(A["pole_energy"](1,mutant),A["negative_value_energy"](1))
    def test_grid_reference(self):
        for r in range(1,5):
            for N in (2,4,16):
                u=sum(A["green"](r,F(j,N)) for j in range(N))/N
                self.assertEqual(A["grid_ceiling"](r,N),A["green"](r,0)-u)
    def test_radix_diagonal_transport_independent(self):
        # Exact rational orbit, analytic phase and bin errors checked independently.
        M=1024;J=2;h=1;B=61;phase=F(1,257)
        g=[(16**n*phase)%1 for n in range(B+J)]
        vals=[sum(cmath.exp(2j*math.pi*h*16**j*float(x)) for x in g[:B])/B for j in range(J)]
        self.assertLessEqual(abs(vals[1]-vals[0]),2/B+1e-11)
        for n,x in enumerate(g[:B]):
            five=[F((n*(i+3)+1)%29,29) for i in range(5)]
            six=five+[(x-sum(five))%1]
            for j in range(J):
                exact=cmath.exp(2j*math.pi*h*16**j*float(sum(six)))
                approx=cmath.exp(2j*math.pi*h*16**j*sum(math.floor(M*y) for y in six)/M)
                self.assertLessEqual(abs(exact-approx),42*h*16**j/M+1e-11)
