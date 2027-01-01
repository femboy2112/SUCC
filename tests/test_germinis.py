"""Independent power-series, rational-product, parity and carry controls."""
import random
import unittest
from fractions import Fraction as Q

from observational_succ.germinis import (
    LaurentJet, companion, convolution, euler_from_unit, native_emission,
    log_from_unit, unit_from_log, paper_to_native, native_to_paper,
    parity_split, reflect, euler_factor_chart, compensated_crossing,
)


BBP = (("a",1,4),("b",4,-2),("c",5,-1),("d",6,-1))


def log_by_powers(u):
    """Independent definition log(1+v)=sum (-1)^(k+1)v^k/k."""
    N = len(u)-1
    v = (Q(0),)+u[1:]
    p = (Q(1),)+(Q(0),)*N
    out = [Q(0)]*(N+1)
    for k in range(1,N+1):
        p = convolution(p,v,N)
        out = [x+Q((-1)**(k+1),k)*y for x,y in zip(out,p)]
    return tuple(out)


def solve(a,b):
    """Independent rational elimination on the odd moment Vandermonde."""
    a = [list(map(Q,r))+[Q(y)] for r,y in zip(a,b)]
    n = len(a)
    for j in range(n):
        k = next(k for k in range(j,n) if a[k][j])
        a[j],a[k] = a[k],a[j]
        p = a[j][j]
        a[j] = [v/p for v in a[j]]
        for k in range(n):
            if k != j:
                p = a[k][j]
                a[k] = [v-p*w for v,w in zip(a[k],a[j])]
    return tuple(row[-1] for row in a)


class GerminisTests(unittest.TestCase):
    def test_authentic_bbp_moments_and_intertwiner(self):
        h = native_emission(BBP,7)
        self.assertEqual(h,(0,-30,-178,-930,-4858,-25890,-140938,-781650))
        j = log_by_powers(companion(BBP,7))
        self.assertEqual(paper_to_native(j),h)
        # Orientation x=i*t: the first three derivatives are -30i, 356, 5580i.
        self.assertEqual((h[1],-2*h[2],-6*h[3]),(-30,356,5580))

    def test_random_units_against_log_powers(self):
        rng = random.Random(20270101)
        for _ in range(150):
            N = rng.randrange(1,15)
            u = (Q(1),)+tuple(Q(rng.randrange(-5,6),rng.randrange(1,7))
                               for _ in range(N))
            j = log_by_powers(u)
            self.assertEqual(log_from_unit(u),j)
            self.assertEqual(unit_from_log(j),u)
            self.assertEqual(native_to_paper(paper_to_native(j)),j)
            ev,od = parity_split(j)
            self.assertEqual(tuple(a+b for a,b in zip(ev,od)),j)
            self.assertEqual(log_from_unit(reflect(u)),reflect(j))

    def test_signed_spectra_100_independent_products(self):
        rng = random.Random(1629)
        for _ in range(100):
            atoms = tuple((k,rng.randrange(-5,6),Q(rng.randrange(-5,6),rng.randrange(1,5)))
                          for k in range(rng.randrange(0,8)))
            u = companion(atoms,10)
            native = native_emission(atoms,10)
            self.assertEqual(paper_to_native(log_by_powers(u)),native)
            self.assertEqual(tuple(2*v for v in euler_from_unit(u)),native)

    def test_full_seam_on_poles_units_zeros(self):
        u = companion(BBP,10)
        for r in (-7,-2,0,1,4):
            for a in (Q(3,2),Q(-2,9)):
                g = LaurentJet(r,a,u,BBP,("endpoint",8,"anchor",Q(1,3)))
                self.assertEqual(g.to_native().to_laurent(),g)
                self.assertEqual(g.to_paper().to_laurent(),g)
                self.assertEqual(g.reflected().reflected(),g)
                self.assertEqual(g.reflected().to_paper().log,reflect(g.to_paper().log))
                self.assertEqual(g.reflected().leading,a*(-1)**(r%2))

    def test_odd_product_loss_vs_full_emission(self):
        # exp(x^2) differs from 1, but every odd log jet is zero.
        j = (Q(0),Q(0),Q(1),Q(0),Q(0),Q(0))
        self.assertEqual(parity_split(j)[1],(0,)*len(j))
        self.assertNotEqual(unit_from_log(j),(1,)+(0,)*(len(j)-1))
        self.assertEqual(paper_to_native(j)[2],4)
        # Paired +/- addresses have nonzero even, zero odd moments.
        atoms = (("plus",2,1),("minus",-2,1))
        h = native_emission(atoms,8)
        self.assertEqual(parity_split(h)[1],(0,)*9)
        self.assertNotEqual(h,(0,)*9)

    def test_positive_odd_moments_recover_fixed_marked_support(self):
        addresses = [a for _,a,_ in BBP]
        h = native_emission(BBP,7)
        mat = [[a**(2*k+1) for a in addresses] for k in range(4)]
        self.assertEqual(solve(mat,[h[2*k+1]/2 for k in range(4)]),(4,-2,-1,-1))

    def test_duplicate_zero_weight_and_anchor_aliases(self):
        invisible = (("a",2,7),("b",2,-7),("zero",0,99))
        self.assertEqual(native_emission(invisible,8),(0,)*9)
        self.assertEqual(companion(invisible,8),(1,)+(0,)*8)
        g = LaurentJet(0,Q(1),companion(invisible,8),invisible,("a",))
        q = LaurentJet(0,Q(1),companion((),8),(),("b",))
        self.assertEqual(g.to_native().emission,q.to_native().emission)
        self.assertNotEqual(g.to_native(),q.to_native())
        self.assertEqual(g.to_native().to_laurent(),g)

    def test_aperture_not_full_germ(self):
        for N in range(1,15):
            j = (Q(0),)*(N+1)+(Q(1),)
            self.assertEqual(paper_to_native(j)[:N+1],(0,)*(N+1))
            self.assertNotEqual(unit_from_log(j)[-1],0)

    def test_marked_product_adds_logs_and_keeps_ledger(self):
        left,right = BBP[:2],BBP[2:]
        x,y = companion(left,12),companion(right,12)
        self.assertEqual(convolution(x,y,12),companion(left+right,12))
        self.assertEqual(log_from_unit(companion(left+right,12)),
                         tuple(a+b for a,b in zip(log_from_unit(x),log_from_unit(y))))
        self.assertEqual(native_emission(left+right,12),
                         tuple(a+b for a,b in zip(native_emission(left,12),native_emission(right,12))))
    
    def test_euler_factor_seam_pole_zero_and_regular(self):
        for c in (-3,-1,1,4):
            atoms = (("unit-eigenvalue",1,c),("other",Q(2,3),2))
            ell = Q(5,2)
            g = euler_factor_chart(atoms,ell,10,("literal-log-scale",))
            self.assertEqual(g.order,-c)
            self.assertEqual(g.leading,ell**(-c)*9)
            self.assertEqual(g.to_native().emission,
                             compensated_crossing(atoms,ell,10))
            self.assertEqual(g.to_native().to_laurent(),g)
        g = euler_factor_chart((("regular",Q(2,3),2),),Q(5,2),10)
        self.assertEqual(g.order,0)
        self.assertEqual(g.to_native().emission,
                         compensated_crossing(g.marks,Q(5,2),10))

    def test_crossing_80_random_signed_eigenvalue_ledgers(self):
        rng = random.Random(52026)
        for _ in range(80):
            atoms = tuple((k,rng.choice([Q(1),Q(1),Q(0),Q(-2),Q(2,3),Q(3,2)]),
                           rng.randrange(-3,4)) for k in range(rng.randrange(1,7)))
            ell = Q(rng.choice([1,2,3,5]),rng.choice([1,2,3]))
            g = euler_factor_chart(atoms,ell,9)
            self.assertEqual(g.order,-sum(c for _,lam,c in atoms if lam==1))
            self.assertEqual(g.to_native().emission,
                             compensated_crossing(atoms,ell,9))
    
    def test_invalid_unit_and_zero_leading(self):
        with self.assertRaises(ValueError):
            LaurentJet(0,Q(0),(Q(1),))
        with self.assertRaises(ValueError):
            LaurentJet(0,Q(1),(Q(0),))
        with self.assertRaises(ValueError):
            native_to_paper((Q(1),))
    
if __name__ == '__main__':
    unittest.main()
