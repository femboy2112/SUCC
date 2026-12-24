"""Exact chronological prime-front tests, not pi-normality tests."""
import importlib.util
import unittest
from fractions import Fraction as Q
from pathlib import Path

P=Path(__file__).resolve().parents[1]/"research/2026-12-21/principia_frontis/probe.py"
spec=importlib.util.spec_from_file_location("principia_frontis_probe",P)
p=importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)

class FrontisTests(unittest.TestCase):
    def test_first_and_second_pole_times(self):
        for prime in (3,5,7,11,13,17,19,29,31):
            for q in (prime,prime**2,prime**3):
                j=p.birth(q); k=p.second_hit(q)
                hits=[n for n in range(1,k+1) if any(x%q==0 for x in
                    (8*n-7,8*n-3,4*n-1,2*n-1))]
                self.assertEqual(hits,[j,k])

    def test_exact_compiler(self):
        U,D=p.native(230)
        for n,qs,ls in p.compile_front(230):
            self.assertEqual(p.lcm(*qs.values()),D[n])
            self.assertEqual(p.carry((n,qs,ls)),((U[n]-p.z(n))/16)%1)
            for prime,q in qs.items():
                self.assertEqual(Q(ls[prime],q),p.primary(U[n],q))

    def test_protected_full_depth(self):
        U,_=p.native(320)
        for q in (9,25,27,49,81,125,169,243,289):
            j=p.birth(q); k=p.second_hit(q)
            prime=next(iter(p.factor(q)))
            for n in range(j,k):
                self.assertEqual(p.mod(q*U[n],prime),
                     p.mod(p.birth_unit(q)*16**(n-j),prime))

    def test_inverse_limit_label_not_angle(self):
        for prime in (3,5,7,11,19,31):
            for a in (1,2,3):
                q=prime**(2*a); big=q*prime**2
                n=p.birth(big)+23
                self.assertEqual(int(big*p.birth_wave(n,big))%q,
                                 int(q*p.birth_wave(n,q)))
                self.assertNotEqual(p.birth_wave(n,big),p.birth_wave(n,q))

    def test_joint_translation_and_remainder(self):
        qs=(9,25); M=16; start=16
        A,B,steps=p.prime_bank(qs,M,start,0)
        self.assertEqual(len(A),15)
        U,_=p.native(256)
        for targets in ((Q(1,3),Q(-2,7)),(Q(9,17),Q(3,11)),(0,0)):
            v,pairs=p.joint_translation(qs,A,B,steps,targets)
            for n,m in pairs:
                self.assertEqual((p.z(m)-p.z(n))%16,1)
                wn=sum((p.birth_wave(n,q) for q in qs),Q())
                wm=sum((p.birth_wave(m,q) for q in qs),Q())
                self.assertEqual((wm-wn)%1,sum((Q(x,q) for x,q in zip(v,qs)),Q())%1)
                rn=(U[n]-p.z(n))/16-wn; rm=(U[m]-p.z(m))/16-wm
                self.assertEqual(((U[m]-U[n]-1)/16)%1,(rm-rn+wm-wn)%1)
        with self.assertRaises(ValueError):
            p.prime_bank((49,),16,16,0)  # unpaid order 3

    def test_ternary_latin_bank(self):
        q=81; M=16
        A,B=p.rotor_fibers(q,M,16,0)
        edges=[]
        for t in range(q//3):
            ps=p.rotor_seam(q,A,B,t)
            edges+=ps
            self.assertEqual(len({m for _,m in ps}),q//3)
        self.assertEqual(len(edges),len(set(edges)))
        self.assertEqual(len(edges),(q//3)**2)

    def test_green_independent_and_all_order_failure(self):
        for primes in ((3,7),(3,5,7,11)):
            A,B=p.rectangle(primes)
            for i in range(len(primes)):
                self.assertEqual(p.projected(A,i),p.projected(B,i))
            av=[sum(v,Q())%1 for v in A];bv=[sum(v,Q())%1 for v in B]
            self.assertEqual(p.green(av,bv),p.green_cdf(av,bv))
            self.assertGreater(p.green(av,bv),0)
        self.assertEqual(p.green([Q(1,5),Q(3,7)],[Q(3,7),Q(1,5)]),0)

    def test_one_seam_algebra(self):
        # First-cover algebra, no finite test is proof of weak-limit theorem.
        for M in (2,3,16,48):
            for x in (Q(3,17),Q(9,49)):
                D=lambda y:(y+Q(1,16))%1
                F=lambda y:16*y%1
                self.assertEqual(F(D(x)),F(x))
                t=x
                for _ in range(M):
                    t=D(-Q(1,8)+F(t)) # F(t)-1/16
                self.assertEqual(t,(16**M*x-Q(1,16))%1)

    def test_full_birth_fold_and_parity_tiling(self):
        U,_=p.native(256)
        phases=[((x-p.z(n))/16)%1 for n,x in enumerate(U)]
        got=p.folded_diagnostics(U,phases)
        self.assertEqual(got["tiled_all_even_odd_pairs"],120)
        self.assertEqual(got["fold_checks"],126)

    def test_old_grid_counterfeit_holdout(self):
        receipt=p.old_grid_counterfeit(31,130)
        self.assertTrue(receipt["same_historical_conductor"])
        self.assertTrue(receipt["positive_decreasing_on_tested_tail"])
        self.assertGreater(receipt["old_grid_changes"],0)
