"""Independent exact controls for finite moment debt and smooth rivals."""
from fractions import Fraction as Q
from importlib import import_module
from math import ceil, comb
from unittest import TestCase
from unittest.mock import patch

D = import_module("research.2026-12-24.positive_moment_rivals.rivals")


def literal(j):
    return sum(Q(c, 8*j+d+1) for c, d in ((4, 0), (-2, 3), (-1, 4), (-1, 5)))


def difference(row, j, k):
    return sum((-1)**i * comb(k, i)*row[j+i] for i in range(k+1))


def semicircle(j):
    # Catalan beta integral of y^j sqrt(y(1-y))/pi.
    return Q(comb(2*j+2, j+1), (j+2)*8*4**j)


def independent(r, n, j):
    # U_{m+1}(2y-1) = (4y-2)U_m(2y-1)-U_{m-1}(2y-1).
    prev, now = [0], [1]
    for _ in range(n+1):
        nxt = [0]*(len(now)+1)
        for i, v in enumerate(now):
            nxt[i] -= 2*v
            nxt[i+1] += 4*v
        for i, v in enumerate(prev):
            nxt[i] -= v
        prev, now = now, nxt
    return r**(j+1) * sum(v*(semicircle(j+i+1)-semicircle(j+i))
                          for i, v in enumerate(now))


class PositiveMomentRivals(TestCase):
    def test_signed_directions_annihilate_only_up_to_the_claimed_degree(self):
        for r in (Q(1, 7), Q(1, 2), Q(1)):
            for n in range(9):
                for j in range(13):
                    self.assertEqual(D.moment(r, n, j), independent(r, n, j))
                self.assertEqual(D.moment(r, n, n), r**(n+1)/(8*4**(n+1)))

    def test_resolvent_against_partial_geometric_sum(self):
        for r in (Q(1, 8), Q(1, 2), Q(1)):
            for n in (1, 2, 5, 12):
                a, b = D.response(r, n, 384)
                self.assertGreater(a, 0)
                approx = sum(D.moment(r, n, j)/16**(j+1) for j in range(38))
                error = (r/16)**38/15
                self.assertTrue(approx-error < a <= b < approx+error)
                self.assertFalse(approx-error < 2*a < approx+error)

    def test_certified_periodic_splice_and_consistent_extensions(self):
        for r, first in ((Q(1), 1), (Q(1, 2), 4), (Q(3, 4), 8), (Q(1, 256), 3)):
            target, steps = D.periodic_coefficients(r, first, 20)
            self.assertEqual((target, steps[:11]), D.periodic_coefficients(r, first, 11))
            self.assertEqual(target.denominator & (target.denominator-1), 0)
            prefix = []
            for i, (a, bits) in enumerate(steps):
                self.assertLess(abs(a), Q(1, 8 << i))
                prefix.append(a)
                lo, hi = D.residual(r, first, target, prefix, bits)
                self.assertLess(max(abs(lo),abs(hi)), D.response(r, first+i+1, bits)[0]/(16 << i))
            moments = [D.rival_moment(r, first, prefix, j) for j in range(first+20)]
            self.assertEqual(moments[:first], [literal(j) for j in range(first)])
            self.assertTrue(any(v != literal(j) for j,v in enumerate(moments)))
            for j, value in enumerate(moments):
                self.assertLess(abs(value-literal(j)), r**(j+1)/16)
                for k in range(len(moments)-j):
                    self.assertGreater(difference(moments,j,k), 0)
            partial = sum(v/16**(j+1) for j,v in enumerate(moments))
            self.assertTrue(partial < target < partial+moments[-1]/(15*16**len(moments)))

    def test_sharp_extrema_are_computed_without_looking_ahead(self):
        for n in range(1, 14):
            endpoints = []
            def limited(i):
                self.assertTrue(1 <= i <= n)
                return literal(i-1)
            with patch.object(D.IR, "force", side_effect=limited):
                for upper in (False, True):
                    target, support = D.extremum(n, upper)
                    row = D.endpoint_moments(n, upper, n+24)
                    self.assertEqual(row[:n], tuple(literal(j) for j in range(n)))
                    self.assertNotEqual(row[n], literal(n))
                    self.assertEqual(support[-1], 1)
                    self.assertEqual(sum(support)==0, upper)
                    for j in range(len(row)):
                        for k in range(5):
                            if j+k<len(row):
                                self.assertGreaterEqual(difference(row,j,k), 0)
                    partial = sum(v/16**(j+1) for j,v in enumerate(row))
                    self.assertTrue(partial <= target <= partial+row[-1]/(15*16**len(row)))
                    endpoints.append(target)
            lo, hi = D.IR.tail_box(0, n*3+5)
            self.assertTrue(endpoints[0] < lo < hi < endpoints[1])
            a,b = D.response(1, n, 160)
            self.assertGreater(endpoints[1]-endpoints[0], b/4)
            if n==12:
                ratio = D.IR.terminal_bound(n)/16**n/(endpoints[1]-endpoints[0])
                self.assertTrue(20423 < ratio < 20424)
        self.assertEqual(D.extremum(1, False)[0], Q(47,240))
        self.assertEqual(D.extremum(1, True)[0], Q(47,225))

    def test_atom_at_zero_and_scalar_splice_controls(self):
        # A mass at zero affects the first moment only. Omitting it
        # would invalidate the superexponential rigidity conclusion.
        self.assertEqual([Q(0)**j for j in range(4)], [1, 0, 0, 0])
        # Strictly decreasing positive terms need not be Hausdorff.
        self.assertLess(difference([Q(1), Q(9,10), Q(1,10)],0,2),0)

    def test_missing_inputs_rejected(self):
        for r in (False, 0, -1, Q(11,10), 0.5):
            with self.assertRaises(ValueError):
                D.periodic_target(r, 3)
        with self.assertRaises(ValueError):
            D.extremum(0, False)
        with self.assertRaises(ValueError):
            D.rival_moment(1, 3, [Q(0)], 4)
        with self.assertRaises(ValueError):
            D.rival_moment(1, 3, [Q(1,8)], 3)

    def test_critical_denominator_boundary(self):
        for r in (Q(1), Q(1,2), Q(1,7), Q(3,7)):
            n = 3
            b = r.denominator
            target, steps = D.periodic_coefficients(r, n, 24, critical=True)
            prefix = []
            errors = []
            for i,(c,bits) in enumerate(steps):
                prefix.append(c)
                lo,hi = D.residual(r, n, target, prefix, bits, critical=True)
                w = Q(1,8*4**((i+2).bit_length()-1))
                self.assertLess(max(abs(lo),abs(hi)), w*D.response(r,n+i+1,bits)[0])
                j = n+i
                value = D.rival_moment(r, n, prefix, j, critical=True)
                errors.append(value-literal(j))
                common = 32*b*ceil(512/r)*8*4**((i+1).bit_length()-1)
                for k,error in enumerate(errors,n):
                    self.assertEqual((common*(4/r)**k*error).denominator,1)
            self.assertTrue(any(errors))
            self.assertLess(sum(map(abs,prefix)),Q(1,4))
