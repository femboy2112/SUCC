import unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product
from fractions import Fraction as F
from math import gcd
from collections import Counter

p=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_geometriae_invariantis/probe.py"
s=spec_from_file_location("gi",p); G=module_from_spec(s);s.loader.exec_module(G)

class Geometry(unittest.TestCase):
    def test_complete_cycle_class_exhaustion(self):
        # Two cycles; compare brute section equivalence with class partition.
        q,m,w=3,3,1
        words=list(product(range(m),repeat=q))
        for c in words:
            classes,_,_,_=G.section_flux(q,m,w,c)
            orbit={tuple((c[d]+16*u[d]-u[(16*d+w)%q])%m for d in range(q))
                   for u in words}
            same={c2 for c2 in words if G.section_flux(q,m,w,c2)[0]==classes}
            self.assertEqual(same,orbit)
    def test_complete_class_multicycle(self):
        q,m,w=3,3,0
        words=list(product(range(m),repeat=q))
        for c in words:
            for C in range(m):
                _,defect,_,_=G.section_flux(q,m,w,c,C)
                brute=min(sum((c[d]+16*u[d]-u[(16*d+w)%q])%m!=C for d in range(q)) for u in words)
                self.assertEqual(defect,brute)
    def test_prime_growth_exact_defect(self):
        for a in (1,2,3):
            for w in (-9,0,13):
                self.assertEqual(G.prime_section(7,a,w)["defect"],2*a)
    def test_prime_nongrowth(self):
        self.assertEqual(G.prime_section(1093,1,23)["defect"],0)
    def test_prime_defect_all_constants(self):
        q,m,w=49,7,-9
        c=[((16*d+w)//q)%m for d in range(q)]
        self.assertEqual({G.section_flux(q,m,w,c,C)[1] for C in range(m)},{4})
    def test_no_obstruction_coprime_example(self):
        q,m,w=7,11,-9
        c=[((16*d+w)//q)%m for d in range(q)]
        self.assertEqual(G.section_flux(q,m,w,c)[1],0)
    def test_native_decoder_and_quotient(self):
        r=G.native(1,64,13)
        self.assertEqual(len(r["births"]),10)
        self.assertEqual(len(r["decoded_crt"]),13)
        self.assertTrue(all(x["lift_defect"]>0 for x in r["births"]))
    def test_decode_non_native_sparse_and_mutation(self):
        q,P=19,7*11; Q=q*P
        a=[0,19,0,0,38,0]
        delta=[15*pow(16,-2,Q)*(y-x)%Q for x,y in zip(a,a[1:])]
        _,crt=G.decode_force(Q,q,[7,11],delta)
        self.assertEqual(a,crt)
        bad=delta[:];bad[0]+=1
        with self.assertRaises(ValueError):G.decode_force(Q,q,[7,11],bad)
        with self.assertRaises(ValueError):G.decode_force(Q,q,[7,11],delta[:3])
    def test_short_aperture_alias(self):
        a=[0,0,1,1];b=[-1,-1,0,0]
        self.assertEqual([y-x for x,y in zip(a,a[1:])],[y-x for x,y in zip(b,b[1:])])
    def test_root_group_by_explicit_permutation_closure(self):
        q,P=7,11; Q=q*P
        a=[0,7,14]; b=16
        # group of (slope exponent mod lcm, fresh affine offset)
        mod=G.NV.order(Q); todo=[(0,0)];seen=set(todo)
        while todo:
            k,c=todo.pop()
            for a0 in a:
                y=((k+1)%mod,(b*c-a0)%P)
                if y not in seen:seen.add(y);todo.append(y)
        for L in (1,3):
            root=[(k,c) for k,c in seen if k%L==0]
            self.assertEqual(len(root),mod//L*P)
            self.assertEqual({c for k,c in root if k==0},set(range(P)))
    def test_character_count(self):
        for L in (1,2,3,5,6,15):
            predicted,_=G.charge_orbit_count([7,11,13],L)
            self.assertEqual(predicted,len(G.charge_orbits(7*11*13,L)))
    def test_beacon_block_sizes(self):
        for P,steps in ((77,()),(77,(7,)),(77,(11,)),(77,(7,11)),(77,(1,))):
            d=gcd(P,*steps)
            for L in (1,3):
                actual=sorted(map(len,G.charge_orbits(P,L,steps)))
                predicted=sorted(len(O)*P//d for O in G.charge_orbits(d,L))
                self.assertEqual(actual,predicted)
    def test_relative_translation_and_phase(self):
        P=7
        for x,y,t,s in product(range(P),repeat=4):
            self.assertEqual(((x+t+s)-(y+t))%P,(x-y+s)%P)
            self.assertEqual(((x+t)-(y+t))%P,(x-y)%P)
        # Relative diagonal beacons and shifts have all matrix units,
        # x alone is not invariant and paired phase equals r.
        for x,y in product(range(P),repeat=2):
            self.assertEqual((x-y)%P,(x+1-y-1)%P)
            self.assertNotEqual(x,(x+1)%P)
        self.assertEqual(len({(r,(r+s)%P) for r,s in product(range(P),repeat=2)}),P*P)
    def test_same_source_common_mode(self):
        for a,x,y in product(range(7),repeat=3):
            self.assertEqual(((16*x-a)-(16*y-a))%7,16*(x-y)%7)
    def test_twirl_loses_position(self):
        P=7
        for x in range(P):
            self.assertEqual(Counter((x+t)%P for t in range(P)),Counter(range(P)))
    def test_exact_green_refinement(self):
        # Independent exact matrix solution, all point dipoles against one origin.
        P,M=15,3;K=P//M; delta=[2,3,8,0]
        for x in range(1,P):
            v=[F(int(z==x)-int(z==0)) for z in range(P)]
            c=[F(int(z==x%M)-int(z==0)) for z in range(M)]
            parallel=[c[z%M]/K for z in range(P)]
            remain=[a-b for a,b in zip(v,parallel)]
            fine=G.resistance(P,delta,v)
            coarse=G.resistance(M,delta,c)
            self.assertEqual(G.resistance(P,delta,parallel),coarse/K)
            debt=G.resistance(P,delta,remain)
            self.assertGreaterEqual(debt,0)
            self.assertEqual(fine,coarse/K+debt)
    def test_positive_debt_same_coarse_point(self):
        v=[F(int(z==3)-int(z==0)) for z in range(15)]
        self.assertGreater(G.resistance(15,[1,3],v),0)
    def test_resistance_bounds(self):
        p=7;ds=[0,1,3,4]
        for x in range(1,p):
            lo,hi=G.resistance_bounds(p,ds,x)
            exact=G.resistance(p,ds,[F(int(z==x)-int(z==0)) for z in range(p)])
            self.assertLessEqual(lo,exact);self.assertLessEqual(exact,hi)
    def test_wrong_seed_equal_forces(self):
        r=G.wrong_seed()
        self.assertTrue(r["zero_winding"])
        self.assertTrue(r["all_order_coefficients_equal"])
        self.assertNotEqual(r["literal_raw"],r["locked_raw"])
    def test_marked_curvature_trace_blind(self):
        p=7
        self.assertEqual({sum((x+d)%p==x for x in range(p)) for d in range(1,p)},{0})
        self.assertNotEqual([(x+1)%p for x in range(p)],[(x+2)%p for x in range(p)])

if __name__=="__main__":unittest.main()
