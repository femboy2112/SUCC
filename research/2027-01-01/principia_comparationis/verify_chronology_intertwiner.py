"""Exact formal coordinate and finite residue controls; NOT period independence."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random


def report(x, y, m):
    return ((x-y) % m, (x+y) % m)


def invert(a, s, c, m):
    if m % 2:
        if c != 0:
            raise ValueError("odd modulus has no complementary bit")
        return ((a+s)*pow(2,-1,m)%m, (s-a)*pow(2,-1,m)%m)
    if (a-s)%2 or c not in (0,1):
        raise ValueError("unattained pair or illegal carry")
    x = (a+s)//2 % (m//2) + c*(m//2)
    return (x,(s-x)%m)


def check():
    dyadic = odd = 0
    for m in (2,4,8,16,32,64,3,5,7,9,11,25):
        fibers = Counter()
        for x,y in product(range(m), repeat=2):
            a,s = report(x,y,m)
            c = x//(m//2) if m%2==0 else 0
            assert invert(a,s,c,m)==(x,y)
            fibers[a,s]+=1
            if m%2==0: dyadic+=1
            else: odd+=1
        assert len(fibers)==m*m//(2 if m%2==0 else 1)
        assert set(fibers.values())==({2} if m%2==0 else {1})
        for a,s in product(range(m),repeat=2):
            assert ((a,s) in fibers)==(m%2==1 or (a-s)%2==0)
    assert report(0,0,2)==report(1,1,2)
    try:
        invert(0,1,0,8)
    except ValueError:
        pass
    else:
        raise AssertionError("illegal image accepted")
    rng=Random(20270101)
    for _ in range(500):
        gamma,L,ell=(F(rng.randrange(-1000,1001),rng.randrange(1,101)) for _ in range(3))
        xi=gamma+L
        beta=gamma-(L+ell)/2
        assert (2*beta+xi+ell)/3==gamma
        assert (2*xi-2*beta-ell)/3==L
        assert 2*beta+xi==3*gamma-ell
    print(f"reflected/trace finite pairs: {dyadic} dyadic; {odd} odd-modulus; exact restore and fiber counts")
    print("500 rational coordinate-change controls; one unattained-report rejection; explicit mod-2 alias")
    print("No analytic convergence or algebraic independence tested.")

if __name__=="__main__":
    check()
