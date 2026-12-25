import unittest
from fractions import Fraction as F
from itertools import product
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from math import comb,factorial

p=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_continuationis_causalis/probe.py"
s=spec_from_file_location("cc",p);C=module_from_spec(s);s.loader.exec_module(C)
B=C.B

class CausalContinuation(unittest.TestCase):
    def test_literal_four_signed_lanes_and_moment_bounds(self):
        for j in range(60):
            g=C.g(j)
            self.assertEqual(g,C.AP.force(j+1))
            self.assertLessEqual(F(4,(8*j+1)*(8*j+2)),g)
            self.assertLessEqual(g,F(15,(8*j+1)*(8*j+2)))
            e=C.moment(j,1);d=(8*j+1)*(8*j+2)*(8*j+3)
            self.assertLessEqual(F(8,d),e)
            self.assertLessEqual(e,F(240,d))
            for r in (1,2,3):
                self.assertGreater(C.moment(j,r),0)
                self.assertEqual(C.moment(j,r+1),C.moment(j,r)-C.moment(j+1,r))
    def test_four_exact_samples_pin_lane_weights(self):
        ls=[x for x,c in C.LANES]
        js=[0,7,12,40]
        A=[[F(1,8*j+l) for l in ls] for j in js]
        self.assertEqual(C.exact_solve(A,[C.g(j) for j in js]),tuple(F(c) for _,c in C.LANES))
    def test_euler_source_equation_all_shape_orders(self):
        for s,l in product((F(-3),F(-1,2),F(0),F(3,2),F(4)),[l for l,c in C.LANES]):
            for j in range(15):
                q=C.poch(s,j)*F(1,8*j+l)
                self.assertEqual((8*j+l)*q,C.poch(s,j))
    def test_pochhammer_derivative_independent_polynomial(self):
        for n in range(11):
            pol=[F(1)]
            for h in range(n):
                new=[F(0)]*(len(pol)+1)
                for i,v in enumerate(pol):
                    new[i]+=v*h/(h+1);new[i+1]+=v/(h+1)
                pol=new
            for s in (F(-3),F(-1),F(0),F(3,2)):
                val=sum(v*s**i for i,v in enumerate(pol))
                der=sum(i*v*s**(i-1) for i,v in enumerate(pol) if i)
                self.assertEqual(C.poch_jet(s,n),(val,der))
    def test_native_negative_order_inverse(self):
        w=[C.g(i) for i in range(22)];z=F(3,5)
        values=[C.poly_order(w,-n,z)[0] for n in range(len(w))]
        self.assertEqual(C.inverse_negative(values,z),w)
        for n,v in enumerate(values):
            self.assertEqual(v,sum((-1)**j*comb(n,j)*z**j*w[j] for j in range(n+1)))
    def test_finite_jet_does_not_select_continuation(self):
        # A finite Taylor polynomial and a different analytic germ give same finite negative orders.
        w=[C.g(j) for j in range(8)]
        v=w+[F(1),F(0)]
        for n in range(8):
            self.assertEqual(C.poly_order(w,-n,F(1,2))[0],C.poly_order(v,-n,F(1,2))[0])
        self.assertNotEqual(C.poly_order(w,-8,F(1,2))[0],C.poly_order(v,-8,F(1,2))[0])
    def test_gamma_finite_part_at_removable_residue(self):
        # Word 1,z with shape -1 and z=1 makes residue zero but derivative nonzero.
        p=C.gamma_laurent([F(1),F(1)],1,F(1))
        self.assertEqual(p["residue"],"0")
        self.assertEqual(p["fp_rational"],"-1")
        self.assertEqual(p["fp_euler_constant_coefficient"],"0")
    def test_gamma_finite_part_with_residue(self):
        p=C.gamma_laurent([F(3),F(7)],0,F(2))
        self.assertEqual(p,{"residue":"3","fp_rational":"14","fp_euler_constant_coefficient":"-3"})
    def test_exact_root_filter_taylor_log(self):
        for l,c in C.LANES:
            for n in range(1,80):
                v=C.isum(C.phase(a*(l-n)) for a in range(8))
                self.assertEqual(v,C.scale(C.phase(0),8*int(n%8==l)))
    def test_cyclotomic_root_box_paths(self):
        paths=C.root_boxes()
        self.assertEqual(len(paths),8)
        for i,r in enumerate(paths):
            self.assertEqual(r["path"][0],r["path"][-1])
            self.assertEqual(r["winding"],[int(i==j) for j in range(8)])
    def test_winding_quotient_uniform_and_visible(self):
        for nu in ((1,)*8,(-7,)*8,(2,-3,4,0,1,2,7,-8),(0,1,0,0,0,0,0,0)):
            sig=C.observed(nu)
            self.assertEqual(C.recover_winding(sig),tuple(v-nu[-1] for v in nu))
            self.assertEqual(C.recover_winding(sig,sum(nu)),nu)
            self.assertEqual(C.energy(nu),sum((x-y)**2 for i,x in enumerate(nu) for y in nu[i+1:]))
    def test_winding_bad_total_and_mutated_lane(self):
        nu=(1,2,-1,0,1,0,0,2)
        sig=C.observed(nu)
        with self.assertRaises(ValueError):C.recover_winding(sig,sum(nu)+1)
        bad=dict(sig);bad[5]=C.add(bad[5],C.phase(0))
        with self.assertRaises(ValueError):C.recover_winding(bad)
    def test_rotation_and_noncommuting_winding(self):
        nu=tuple(range(8))
        self.assertEqual(C.shift(nu,8),nu)
        for l,c in C.LANES:
            self.assertEqual(C.phase_eval(C.shift(nu),l),C.mul(C.phase(-l),C.phase_eval(nu,l)))
        w=C.path_report("abAB")
        self.assertEqual(w["total"],0)
        self.assertNotEqual(C.energy(w["windings"]),0)
        self.assertEqual(C.path_report("a"*8)["rotor"],0)
        self.assertEqual(C.path_report("bB")["windings"],[0]*8)
    def test_sharp_monodromy_energy(self):
        self.assertEqual(C.energy((1,0,0,0,0,0,0,0)),7)
        self.assertEqual(C.energy((5,5,5,5,5,5,5,4)),7)
        self.assertEqual(C.energy((1,1,0,0,0,0,0,0)),12)
        self.assertEqual(C.energy((-20,)*8),0)
    def test_rational_beta_exact_product(self):
        for l,c in C.LANES:
            self.assertEqual(C.beta_factor(l,0),F(1,l))
            for n in range(9):
                self.assertEqual(C.beta_factor(l,n+1),
                                 C.beta_factor(l,n)*F(n+1,F(l,8)+n+1))
    def test_positive_resonance_uniform_blind(self):
        for m in (1,2,3,7):
            self.assertTrue(all(x==C.ZERO for x in C.positive_resonance(m,(2,)*8).values()))
        n=(1,0,0,0,0,0,0,0)
        self.assertEqual(C.positive_resonance(1,n),{-l:C.scale(C.phase(0),c) for l,c in C.LANES})
    def test_finite_part_uniform_winding_is_nontrivial(self):
        n=(1,)*8
        self.assertTrue(all(x==C.ZERO for x in C.observed(n).values()))
        self.assertEqual(C.fp_branch(0,n),{0:C.scale(C.phase(0),-8*F(47,15))})
        for order in range(5):
            self.assertEqual(C.recover_fp(order,C.fp_branch(order,n)),n)
    def test_finite_part_winding_inverse_and_additivity(self):
        a=(2,1,-2,4,0,-3,1,3);b=(1,0,3,-1,2,1,0,2)
        for n in (0,1,3,9):
            pa=C.fp_branch(n,a);pb=C.fp_branch(n,b)
            ab={k:C.add(pa.get(k,C.ZERO),pb.get(k,C.ZERO)) for k in pa.keys()|pb.keys()}
            self.assertEqual(C.fp_branch(n,tuple(x+y for x,y in zip(a,b))),
                             {k:v for k,v in ab.items() if v!=C.ZERO})
            self.assertEqual(C.recover_fp(n,pa),a)
            bad=pa.copy();bad[8*n+8]=C.phase(0)
            with self.assertRaises(ValueError):C.recover_fp(n,bad)
    def test_retain_branch_log_order(self):
        for r in range(7):
            ls=C.log_coeffs(r,10)
            self.assertEqual(ls[:r+1],[0]*(r+1));self.assertEqual(ls[r+1],(-1)**r*F(15,64))
        ls=C.continuation_boundary_log(8)
        self.assertEqual(ls[:2],[0,0]);self.assertEqual(ls[2],F(-1,64))
    def test_boundary_pole_and_same_force_origin(self):
        v=C.potential_table(25);h=F(3,11)
        for j in range(len(v)):
            self.assertEqual(v[j],C.prefix_potential(j))
        self.assertEqual([a-b for a,b in zip(v[1:],v[:-1])],
                         [(a+h)-(b+h) for a,b in zip(v[1:],v[:-1])])
        self.assertNotEqual(v[0],v[0]+h)
    def test_exact_positive_tail_and_finite_part_bounds(self):
        for fn in (C.alpha_bounds,C.finitepart_bounds):
            prev=fn(4)
            for N in (8,16,32,64):
                v=fn(N)
                self.assertLessEqual(prev[0],v[0]);self.assertLessEqual(v[1],prev[1])
                self.assertGreater(v[1],v[0]);prev=v
        # Independent derivative expression for finite part, with rigorous absolute tail.
        N=40
        value=sum((F(1-(B-1)*j,B)*C.g(j)/B**j for j in range(N)),F(0))
        tail=F(B-1,B)*C.g(N)*F(1,B**N)*(F(N*B,B-1)+F(B,(B-1)**2))
        lo,hi=C.finitepart_bounds(N)
        self.assertLessEqual(value-tail,hi);self.assertLessEqual(lo,value)
    def test_actual_cut_clock_replay(self):
        for k in (1,2,4):
            ap=C.AP.Native(k,120)
            self.assertEqual([C.cut_at(k,j) for j in range(121)],ap.cut)
    def test_chronological_compensation_enclosures(self):
        for k in (1,2,4):
            p=C.chronological_sample(k,4096,10)
            q=C.chronological_sample(k,4096,20)
            lo,hi=map(F,p["compensation_interval"]);a,b=map(F,q["compensation_interval"])
            self.assertLessEqual(lo,a);self.assertLessEqual(b,hi)
            self.assertLess(F(1),F(q["lambda"]));self.assertLess(F(q["lambda"]),17)
            lo,hi=map(F,q["j_times_compensation_minus_2lambda"])
            self.assertLess(max(abs(lo),abs(hi)),F(1,3))
    def test_exact_high_clock_phase_target(self):
        for k in (1,2,4):
            for h in (1,2,3):
                from math import isqrt
                x=F((B**k-1)*15,64*(B-1))*B**12*2**h
                j=isqrt(x.numerator//x.denominator)
                r=C.chronological_sample(k,j)
                lo,hi=map(F,r["j_times_compensation"])
                target=F(2*B,2**h)
                self.assertLess(max(abs(lo-target),abs(hi-target)),F(1,100))
    def test_chronological_power_response_bounds(self):
        r=C.chronological_sample(1,11486574)
        lo,hi=map(F,r["j_times_compensation"])
        target=F(16)
        # Independent exact factorization bound for power-map error at the phase target.
        for q in range(1,5):
            maxerr=max(abs(lo-target),abs(hi-target))
            bound=q*max(hi,target)**(q-1)*maxerr
            self.assertLessEqual(max(abs(lo**q-target**q),abs(hi**q-target**q)),bound)
            self.assertLess(maxerr,F(1,100))
    def test_native_chronological_word_and_source_pole(self):
        x=C.native(2,122,17)
        self.assertEqual(x["cuts"][0],119)
        self.assertEqual(len(x["negative_order_values"]),17)
        self.assertTrue(any(a==b for a,b in zip(x["cuts"],x["cuts"][1:])))

if __name__=="__main__":unittest.main()
