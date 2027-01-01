"""Independent finite controls for EXCLUSIONIS UMBRARUM."""
from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm
import unittest

from observational_succ.ascensio_observers import gamma, first_birth, talisman_history
from observational_succ.cucc import actual_word
from observational_succ.marked_affine import Affine23
from observational_succ.ghost_cycles import (
    CycleWord, MaskReceipt, arch_closure_bound, common_unit_order,
    cyclic_defect, floor_evader, gamma_conjugated_defect, gamma_denominator,
    gamma_integer_carries, height_gate, least_shadow, tl_shadow, valuation,
    carry_functional, forcing_class_order, solve_cyclic_rhs,
)


class GhostCycleTests(unittest.TestCase):
    def test_rotation_invariant_and_generalized_primitive_numerator_cycle(self):
        count=0
        for n in range(1,5):
            for word in product(range(1,5),repeat=n):
                c=CycleWord(word)
                actual=tuple(int(Affine23.word(word[i:]+word[:i]).C) for i in range(n))
                self.assertEqual(c.carries,actual)
                self.assertTrue(all(x.denominator==c.denominator for x in c.states))
                self.assertEqual(cyclic_defect(word,c.states),(0,)*n)
                # Independent numerator equation after positive normalization.
                N=tuple(x.numerator for x in c.states)
                for i,a in enumerate(word):
                    self.assertEqual(2**a*N[(i+1)%n],3*N[i]+c.denominator)
                    self.assertEqual(gcd(N[i],c.denominator),1)
                    self.assertEqual(gcd(c.difference,actual[i]),c.common_divisor)
                self.assertEqual(c.positive_integer_cycle,c.candidate>0 and c.denominator==1)
                count+=1
        self.assertEqual(count,340)
        self.assertEqual(CycleWord((1,)).candidate,-1)
        self.assertEqual(CycleWord((2,)).candidate,1)
        self.assertEqual(CycleWord((3,)).candidate,Q(1,5))

    def test_signed_forcing_cokernel_and_exact_cyclic_solution(self):
        count=0
        for w in ((1,),(2,),(3,),(1,2),(2,3),(1,2,1,4)):
            c=CycleWord(w)
            self.assertEqual(carry_functional(w,(1,)*len(w)),c.carry)
            self.assertEqual(forcing_class_order(w,(1,)*len(w)),c.denominator)
            for rhs in product((-2,Q(1,2),3),repeat=len(w)):
                z=solve_cyclic_rhs(w,rhs)
                # Independent matrix-row evaluation, not just fold equality.
                self.assertEqual(tuple(2**a*z[(i+1)%len(w)]-3*z[i]
                                       for i,a in enumerate(w)),rhs)
                den=tuple(x.denominator for x in z)
                self.assertEqual(lcm(*(d//(d&-d) for d in den)),
                                 forcing_class_order(w,rhs))
                # Integer image via explicit B_w applied to a signed dyadic vector.
                x=tuple(Q((-1)**i*(i+1),2**i) for i in range(len(w)))
                b=tuple(2**a*x[(i+1)%len(w)]-3*x[i] for i,a in enumerate(w))
                self.assertEqual(forcing_class_order(w,b),1)
                count+=1
        self.assertEqual(count,108)
        with self.assertRaises(ValueError):
            forcing_class_order((3,),(Q(1,3),))

    def test_modular_cycle_exact_and_least_replayed_integer_shadow(self):
        count=0
        for n in range(1,4):
            for w in product(range(1,4),repeat=n):
                c=CycleWord(w)
                for m in (1,3,5,7,9,11,15,25):
                    # Independent direct finite recurrence on every seed residue.
                    fixed=[]
                    for x in range(m):
                        y=x
                        for a in w:
                            y=(3*y+1)*pow(2**a,-1,m)%m
                        if y==x:
                            fixed.append(x)
                    g=gcd(c.difference,m)
                    self.assertEqual(len(fixed),g if c.survives(m) else 0)
                    shadow=least_shadow(c,m)
                    self.assertEqual(shadow is not None,bool(fixed))
                    if shadow:
                        self.assertEqual(shadow.stride,2**(sum(w)+1)*(m//g))
                        self.assertEqual(shadow.seed%m in fixed,True)
                        self.assertEqual(actual_word(shadow.seed,n),(w,shadow.endpoint))
                        self.assertEqual((shadow.endpoint-shadow.seed)%m,0)
                        # No smaller seed in genuine legal binary cylinder.
                        # Search exactly over candidate positive legal seeds below it.
                        b=2**(sum(w)+1)
                        for x in range(shadow.seed-b,0,-b):
                            self.assertNotIn(x%m,fixed)
                        w2,y2=actual_word(shadow.seed+shadow.stride,n)
                        self.assertEqual(w2,w)
                        self.assertEqual((y2-shadow.seed-shadow.stride)%m,0)
                        self.assertTrue(height_gate(c,m,shadow.seed))
                        if shadow.seed>1:
                            self.assertFalse(height_gate(c,m,shadow.seed-1))
                        if m>arch_closure_bound(c,shadow.seed):
                            self.assertTrue(shadow.exact)
                    count+=1
        self.assertEqual(count,312)

    def test_gamma_group_and_odd_denominator_preservation(self):
        for n in range(1,4):
            for w in product(range(1,4),repeat=n):
                c=CycleWord(w)
                for s,future in product((-3,-1,0,1,3),(False,True)):
                    scale,d,tape=gamma_integer_carries(c,s,future=future)
                    self.assertEqual(gamma_denominator(c,s,future=future),c.denominator)
                    self.assertEqual(gcd(d,*tape),c.common_divisor)
                    self.assertEqual(scale&(scale-1),0)
                    rho=Q(1,16) if future else 16
                    y=gamma(c.states,s,rho,future=future)
                    self.assertEqual(tuple(Q(v,d*scale) for v in tape),y)
                    self.assertEqual(gamma(y,-s,rho,future=future),c.states)
                    self.assertEqual(gamma_conjugated_defect(w,y,s,future=future),(0,)*n)
                    spoiled=(y[0]+1,)+y[1:]
                    self.assertNotEqual(gamma_conjugated_defect(w,spoiled,s,future=future),(0,)*n)
                    for m in (5,7,25,35):
                        self.assertEqual(all(v%gcd(d,m)==0 for v in tape),c.survives(m))
        with self.assertRaises(ValueError):
            gamma_integer_carries(CycleWord((3,)),Q(1,3))

    def test_raw_paid_talisman_and_normalized_obstruction(self):
        c=CycleWord((1,1,2,4,3))
        self.assertEqual(c.carries,(475,1615,3325,2945,665))
        self.assertEqual(c.difference,1805)
        self.assertEqual(c.denominator,19)
        self.assertEqual(sum(c.states),5)  # scalar sum destroys the ghost witness
        self.assertEqual(c.obstruction_epochs(),((46,19,2),))
        self.assertEqual(c.obstruction_epochs(primitive=True),((5,19,1),))
        self.assertIsNotNone(tl_shadow(c,45))
        self.assertIsNone(tl_shadow(c,46))
        for s,future in product((-2,0,3),(False,True)):
            self.assertFalse(MaskReceipt.build(c,5,19,1,s,future=future).verify())
            self.assertTrue(MaskReceipt.build(c,5,19,1,s,future=future,primitive=True).verify())
            receipt=MaskReceipt.build(c,46,19,2,s,future=future)
            self.assertTrue(receipt.verify())
            with self.assertRaises(ValueError):
                MaskReceipt.build(c,45,19,2,s,future=future)
            with self.assertRaises(ValueError):
                replace(receipt,turns=(Q(1,361),)+receipt.turns[1:]).verify()

    def test_repetition_depth_debt_and_minimal_hiding_count(self):
        for w in ((3,),(4,),(1,2,1,4),(1,1,2,4,3)):
            c=CycleWord(w)
            for k in (1,2,3,5,7,10,19,25):
                r=c.repeat(k)
                self.assertEqual(r.candidate,c.candidate)
                self.assertEqual(r.denominator,c.denominator)
                self.assertEqual(r.obstruction_epochs(primitive=True),
                                 c.obstruction_epochs(primitive=True))
                for _,p,d in c.obstruction_epochs():
                    e=d+valuation(k,p)
                    self.assertIn((first_birth(p,e),p,e),r.obstruction_epochs())
            for m in (1,5,7,19,25,35,49,95,361):
                k=c.hiding_repeat(m)
                self.assertTrue(c.repeat(k).survives(m))
                # Minimal under divisibility: no proper prime-factor deletion.
                for p in (5,7,13,19):
                    if k%p==0:
                        self.assertFalse(c.repeat(k//p).survives(m))
        c=CycleWord((3,))
        self.assertEqual(tuple(c.repeat(k).earliest_exclusion() for k in (1,5,25)),(4,16,79))
        self.assertEqual(c.repeat(25).primitive_word(),c)
        self.assertTrue(c.repeat(5).survives(5))
        self.assertFalse(c.repeat(5).survives(25))
        self.assertEqual(c.repeat(5).repeat(2).denominator,5)

    def test_high_primitive_ghosts_evade_finite_bank_and_real_floor(self):
        for m,h,limit in ((1,10,100),(5,10,500),(7,10,1200),(35,3,2700)):
            c=floor_evader(m,h,limit)
            self.assertIsNotNone(c)
            self.assertEqual(c.primitive_word(),c)
            self.assertEqual(set(c.word),{1,2})
            self.assertGreater(c.denominator,1)
            self.assertEqual(gcd(c.difference,m),1)
            self.assertEqual(gcd(c.denominator,m),1)
            self.assertGreater(min(c.states),h)
            self.assertFalse(c.positive_integer_cycle)
            self.assertTrue(c.survives(m))
            # A positive legal path can match the entire ghost modulo m.
            if m==5:
                shadow=least_shadow(c,m)
                self.assertIsNotNone(shadow)
                x=shadow.seed
                for a,state in zip(c.word,c.states):
                    self.assertEqual(x%m,state.numerator*pow(state.denominator,-1,m)%m)
                    a_actual,y=actual_word(x,1)
                    self.assertEqual(a_actual,(a,))
                    x=y
                self.assertEqual(x%m,shadow.seed%m)
            self.assertGreaterEqual(2**(c.word.count(1)+1)-1,32*(h+1))
        self.assertIsNone(floor_evader(5,10,10))
        with self.assertRaises(ValueError):
            common_unit_order(7,1)

    def test_negative_integer_fixed_point_not_excluded_by_prime_bank(self):
        c=CycleWord((1,))
        self.assertEqual(c.denominator,1)
        self.assertFalse(c.positive_integer_cycle)
        self.assertIsNone(c.earliest_exclusion())
        for m in (1,3,5,7,21,101):
            s=least_shadow(c,m)
            self.assertFalse(s.exact)
            self.assertGreater(s.seed,0)
            self.assertEqual((s.endpoint-s.seed)%m,0)

    def test_invalid_instruments_and_exact_reconstruction(self):
        with self.assertRaises(ValueError):
            CycleWord(())
        with self.assertRaises(ValueError):
            CycleWord((True,))
        with self.assertRaises(ValueError):
            least_shadow(CycleWord((3,)),2)
        c=CycleWord((2,))
        self.assertEqual(least_shadow(c,75).seed,1)
        self.assertEqual(tl_shadow(c,0).seed,1)
        self.assertFalse(MaskReceipt.build(c,4,5,1).verify())


if __name__=="__main__":
    unittest.main()
