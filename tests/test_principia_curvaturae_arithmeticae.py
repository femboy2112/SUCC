import unittest
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from fractions import Fraction as F
from itertools import permutations

P0=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_curvaturae_arithmeticae/probe.py"
SPEC=spec_from_file_location("curv",P0); P=module_from_spec(SPEC); SPEC.loader.exec_module(P)

class Curvature(unittest.TestCase):
    def test_composite_factor_words(self):
        r=P.factors_receipt((2,2,3))
        self.assertEqual(len(r["records"]),3)
        self.assertEqual({tuple(x["digits"]) for x in r["records"]},
                         {(1,3,6,12),(1,2,6,12),(1,2,4,12)})
        self.assertEqual(P.factor_chart((12,))[2],F(12,16))
        self.assertNotEqual(P.factor_chart((12,))[2],P.factor_chart((2,6))[2])
    def test_factor_holdout(self):
        self.assertEqual(len(P.factors_receipt((2,3,3,5,7))["records"]),60)
    def test_closed_affine_loop_and_fixed_point_control(self):
        l=F(3,19);p,q=3,7;x=F(1,11)
        T=lambda p,x:p*l*x+1
        V=lambda p,x:(x-1)/(p*l)
        self.assertEqual(V(q,V(p,T(q,T(p,x))))-x,F(q-p,p*q)/l)
        U=lambda p,x:p*l*(x-2)+2
        self.assertEqual(U(q,U(p,x)),U(p,U(q,x)))
    def test_birth_decoder_without_positions(self):
        p=101; lo,hi=4,17; b=16; beta=23
        m=[beta*(lo**r-b*hi**r)%p for r in range(4)]
        self.assertEqual(P.decode_jet(m,p,20)[:4],(lo,hi,beta,-b*beta%p))
    def test_rank_deficient_negative(self):
        for m in ([0,0,0,0],[2*3**r%31 for r in range(4)]):
            with self.assertRaises(ValueError):P.decode_jet(m,31,10)
    def test_aliasing_negative(self):
        p=7; m=[(2*2**r+3*9**r)%p for r in range(4)]
        with self.assertRaises(ValueError):P.decode_jet(m,p,10)
    def test_native_birth_window(self):
        r=P.birth_receipt(2,122,17)
        self.assertTrue(any(x["gap"]>1 for x in r["births"]))
        self.assertEqual(F(r["det"]).denominator%int(r["birth_conductor_squared"]),0)
    def test_native_birth_holdout(self):
        r=P.birth_receipt(3,200,16)
        self.assertTrue(r["births"])
    def test_swap_can_vanish(self):
        p=17; b=16; d=2; beta=3
        self.assertEqual(beta*(pow(b,d,p)-1)*(1+pow(b,1-d,p))%p,0)
        self.assertNotEqual(-b*beta**2*d*d%p,0)
    def test_retarded_charts(self):
        r=P.angle_receipt(2,122,17)
        self.assertEqual(r["charts"][0]["correction"],["0","0"])
        self.assertEqual(len(r["charts"]),5)
    def test_single_response_not_injective(self):
        self.assertEqual(P.retarded([F(1),F(0)],(F(1),F(0))),
                         P.retarded([F(0),F(16)],(F(1),F(0))))
        self.assertNotEqual(P.retarded([F(1),F(0)],(F(0),F(1))),
                            P.retarded([F(0),F(16)],(F(0),F(1))))
    def test_old_fibre_actual_coupled(self):
        r=P.old_fibre(1,64,24,True)
        self.assertGreater(len(r["chosen"]),1)
        self.assertTrue(any(F(v["raw_curvature"]) for v in r["checks"]))
        self.assertTrue(all(v["address"]==r["addresses"][0] for v in r["checks"]))
    def test_force_only_wrong_origin(self):
        r=P.DLG.exact_force_lock(1,64,13,96)
        n=P.AP.Native(1,77)
        self.assertEqual(P.moments(list(map(F,r["shared_forces"]))),P.moments(n.kicks[64:77]))
        self.assertTrue(r["zero_winding"])
    def test_birth_partition_and_plateau(self):
        r=P.birth_partition(2,122,17)
        self.assertEqual(sum(r["lengths"]),18)
        self.assertEqual(max(r["lengths"]),2)
        self.assertEqual(len(set(r["addresses"])),len(r["lengths"]))
        self.assertTrue(any(p["p"]==1021 and p["later"]-p["earlier"]==2 for p in r["profiles"]))
    def test_birth_partition_empty_control(self):
        r=P.birth_partition(1,64,1)
        self.assertEqual(r["P"],"1")
        self.assertEqual(r["lengths"],[2])
        self.assertEqual(r["unweighted_gram"],"1")
    def test_exact_angular_dft_inverse(self):
        word=[F(3,7),F(2,3),F(0),F(5,11)]
        roots=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
        values=[P.retarded(word,z) for z in roots]
        for r,f in enumerate(word):
            got=(F(0),F(0))
            for i,v in enumerate(values):
                got=P.add(got,P.mul(v,roots[(-i*(r+1))%4]))
            self.assertEqual(P.scale(got,F(1,4)),(f/16**(r+1),F(0)))
        self.assertEqual(sum(P.norm2(v) for v in values)/4,
                         sum((f/16**(r+1))**2 for r,f in enumerate(word)))
    def test_aperture_collision_mutation(self):
        # Three adjacent origin cells can land in one destination,
        # attaining factor three (strict shift <1/Q).
        from collections import Counter
        a=[F(19,100),F(25,100),F(31,100)]
        b=[F(25,100)]*3; Q=10
        self.assertTrue(all(abs(x-y)<F(1,Q) for x,y in zip(a,b)))
        C=lambda xs:sum(x*x for x in Counter(int(Q*v) for v in xs).values())
        self.assertEqual(C(b),3*C(a))
    def test_temporal_product_dft_and_variation(self):
        # Exact Gaussian DFT for length four (two step cells).
        roots=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
        a=[roots[i] for i in (0,0,0,2)]
        w=[roots[i] for i in (0,0,2,2)]
        def dft(xs):
            out=[]
            for l in range(4):
                z=(F(0),F(0))
                for r,x in enumerate(xs):
                    z=P.add(z,P.mul(x,roots[(-r*l)%4]))
                out.append(P.scale(z,F(1,4)))
            return out
        A,W,C=dft(a),dft(w),dft([P.mul(x,y) for x,y in zip(a,w)])
        for l in range(4):
            z=(F(0),F(0))
            for r in range(4): z=P.add(z,P.mul(A[r],W[(l-r)%4]))
            self.assertEqual(z,C[l])
        self.assertTrue(all(P.norm2(W[l])<=F(4,4*min(l,4-l))**2 for l in range(1,4)))
    def test_cell_scattering_singletons_and_residual(self):
        # Real phases +-1 suffice: same singleton Gram, different selected mean.
        for w in ([1,1,1,1],[1,-1,1,-1]):
            cells=[[i] for i in range(4)]
            mu=[F(sum(w[i] for i in c),len(c)) for c in cells]
            self.assertEqual(sum(1-x*x for x in mu),0)
            self.assertEqual(sum(x*x for x in mu),4)
        self.assertNotEqual(F(sum([1,1,1,1]),4),F(sum([1,-1,1,-1]),4))
        w=[1,-1,1,1];cells=[[0,1],[2,3]]
        mu=[F(sum(w[i] for i in c),len(c)) for c in cells]
        energy=sum(F(len(c),4)*x*x for c,x in zip(cells,mu))
        self.assertEqual(energy,F(1,2))
        self.assertLessEqual(F(sum(w),4)**2,energy)
    def test_wrong_origin_preserves_fresh_quotient(self):
        r=P.birth_partition(1,64,13)
        lock=P.DLG.exact_force_lock(1,64,13,96)
        for v in r["profiles"]:
            p=v["p"]
            got=[P.DLG.p_primary(F(x),p)*pow(16,13-i,p)%p
                 for i,x in enumerate(lock["locked_raw"])]
            self.assertEqual(got,v["marks"])
