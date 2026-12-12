# Exact finite Collatz-Borwein regression; stdlib only.
from fractions import Fraction as F
from math import factorial, prod

def verify_borwein():
    clocks=corners=0; longest=0
    for n in range(1,257):
        x=n; A=1; B=0; M=1; R=F(1); record=F(0); widths=[]; hit=None
        for j in range(1000):
            V=F(3*M-2*B,2*A)
            assert V-n==F(M*(3-2*x),2*A)
            record=max(record,V)
            a=(F(1,2)+F(3,4*x))*max(R,0)
            R-=a
            if a: widths.append(a)
            if x==1 and hit is None: hit=j
            assert (record>n)==(hit is not None)==(R<0)
            clocks+=1
            if hit==j:
                d=-R
                assert 0<d<2*min(widths)
                m=len(widths)
                if m<=10:
                    denom=factorial(m)*prod(2*w for w in widths)
                    D=2*d**m/denom
                    total=F(0)
                    for mask in range(1<<m):
                        q=d-sum((2*widths[i] for i in range(m) if mask>>i&1),F(0))
                        total+=(-1)**mask.bit_count()*max(q,0)**m
                    assert D==2*total/denom
                    assert 0<D<=F(4,5*factorial(m)*4**m*2**(j*(j+1)//2))
                    corners+=1
            if hit is not None and j==hit+3:
                longest=max(longest,hit)
                break
            e=x%2; A*=3**e; B=3**e*B+e*M; M*=2
            x=(3*x+1)//2 if e else x//2
        else: raise AssertionError('finite test limit')
    x=13; A=1; B=0; M=1; record=0; R=F(1)
    for j in range(256):
        V=F(3*M-2*B,2*A);record=max(record,V)
        R-=(F(1,2)+F(3,4*x))*R
        assert x!=1 and R>0 and record<13
        e=x%2; A*=5**e;B=5**e*B+e*M;M*=2
        x=(5*x+1)//2 if e else x//2
    return dict(seeds=256,clocks=clocks,corner_comparisons=corners,max_tau=longest,hostile_clocks=256)

if __name__ == '__main__':
    print(verify_borwein())
