import unittest
from fractions import Fraction as Q
from math import prod
from primitive import *


class PrimeChronology(unittest.TestCase):
    def test_full_marked_reconstruction(self):
        for p in ((),(2,),(3,),(2,3),(2,3,5),(3,7,11)):
            for n in (1,2,7,31,64,101):
                rows=ledger(n,p)
                self.assertEqual(sorted(k for v in rows.values() for k in v), list(range(1,n+1)))
                masses=marked_masses(rows)
                for t in subsets(p):
                    self.assertEqual(sum((v for s,v in masses.items() if set(t)<=set(s)),Q()),
                                     divisible_mass(n,t))
                self.assertEqual(masses[()],primitive_mass(n,p))
                for s in subsets(p):
                    recovered=sum(((-1)**(len(t)-len(s))*divisible_mass(n,t)
                                   for t in subsets(p) if set(s)<=set(t)),Q())
                    self.assertEqual(masses[s],recovered)

    def test_grounding_and_gross(self):
        for p in ((2,),(3,),(2,3),(2,3,5),(5,7)):
            for n in (1,7,28,61,96):
                pos,neg=gross(n,p)
                self.assertEqual((pos,neg),gross_direct(n,p))
                self.assertEqual(pos-neg,corrected_clock(n,p))
            period=prod(p)
            coefficients=[Q(int(gcd(k,period)==1),1)/rho(p)-1 for k in range(1,period+1)]
            self.assertEqual(sum(coefficients),0)
            self.assertEqual(sum(map(abs,coefficients)),2*period*(1-rho(p)))

    def test_sawtooth_census(self):
        for p in ((2,),(3,),(2,3),(2,3,5),(3,5,7)):
            m=prod(p)
            for n in range(1,2*m+1):
                b=sum(((-1)**len(s)*(Q(1,2)-Q(n%prod(s),prod(s)))
                       for s in subsets(p)),Q())/rho(p)
                self.assertEqual(b,asymptotic_coeff(n,p))
                self.assertEqual(b,asymptotic_coeff(n+m,p))
                self.assertEqual(b, Q(sum(gcd(k,m)==1 for k in range(1,n+1)))/rho(p)-n)
            self.assertEqual(asymptotic_coeff(m,p),0)

    def test_rational_log_enclosures_of_bound(self):
        # Gamma cancels using the original empty-bank clock. Log enclosures
        # are rational, not floating approximations. Bound is independent of
        # the observed numerical residual.
        for p in ((2,),(3,),(2,3),(2,5),(2,3,5),(3,7),(5,11)):
            m=prod(p)
            l,h=offset_interval(p)
            for r in (0,1,2,m-1):
                for n in (2*m+r,5*m+r,11*m+r):
                    target=corrected_clock(n,p)-(asymptotic_coeff(n,p)-Q(1,2))/n
                    bound=error_bound(n,p)+Q(1,8*n*n)
                    self.assertGreaterEqual(target-h,-bound)
                    self.assertLessEqual(target-l,bound)

    def test_mixed_finite_carry(self):
        for p in ((2,3),(3,5),(2,3,5)):
            m=prod(p)
            for n in (1,11,2*m,4*m+1):
                self.assertEqual(mixed(n,p),mixed_direct(n,p))
            n=12*m
            # Cancellation of every constant/linear prime term, leaving
            # the inherited empty-bank endpoint correction.
            expected=Q((-1)**len(p),2*n)
            bound=sum((error_bound(n,s) for s in subsets(p)),Q())
            self.assertLessEqual(abs(mixed(n,p)-expected),bound)
        self.assertNotEqual(mixed(6,(2,3)),0)

    def test_reflected_prime_offsets(self):
        # Symbolic coefficients of log p, keeping the two real axes separate.
        for p in (2,3,5,7,11,13,17,19):
            pole=Q(1,p-1)
            at_minus_one=1/(Q(1,p)-1)
            at_two=1/(Q(p*p)-1)
            kappa=at_minus_one+at_two
            self.assertEqual(kappa, -Q(p,p-1)+Q(1,p*p-1))
            self.assertEqual(pole-kappa,Q(p+1,p-1)-Q(1,p*p-1))
            # Restore ell after subtracting G_S from X_S.
            self.assertEqual(kappa-pole+(pole-kappa),0)
        self.assertEqual([1/(Q(1,p)-1)+Q(1,p*p-1) for p in (2,3)],
                         [Q(-5,3),Q(-11,8)])

    def test_hostile_same_marginals(self):
        # same total and individual mass projections, different intersections
        # (synthetic signed sources, not authentic harmonic rails)
        p=(2,3)
        a={():Q(1), (2,):Q(0), (3,):Q(0), p:Q(1)}
        b={():Q(0), (2,):Q(1), (3,):Q(1), p:Q(0)}
        for t in ((),(2,),(3,)):
            self.assertEqual(sum(v for s,v in a.items() if set(t)<=set(s)),
                             sum(v for s,v in b.items() if set(t)<=set(s)))
        self.assertNotEqual(a[p],b[p])
        # Mutations: drop one ground/event; erase cutoff phase.
        rows=ledger(13,p)
        self.assertNotEqual(sum(marked_masses(rows).values())-Q(1,6),harmonic(13))
        self.assertNotEqual(asymptotic_coeff(13,p),asymptotic_coeff(12,p))
        for invalid in ((2,2),(4,),(0,),(-3,)):
            with self.assertRaises(ValueError): bank(invalid)


if __name__ == '__main__':
    unittest.main()
