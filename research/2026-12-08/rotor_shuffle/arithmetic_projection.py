"""Finite cylinder refinement, inverse rotor and actual sparse charge checks."""
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json
import sys


def b(x):
    t=x%1
    return t*t-t+F(1,6)


def v(q,r):
    return -F(q,2)*b(F(r,q))


def green(q,r):
    return b(F(r,q))-F(1,6*q*q)


def actual(B,convergents):
    p=convergents(2*B)
    mass=Counter()
    for k in range(B,2*B):
        y=16**k*p[k]
        i=16**(k+1)*(p[k+1]-p[k])
        raw=16*(15*y+i)
        mass[raw%1]+=F(1,B)
        mass[(raw+10*i)%1]-=F(1,B)
    q=lcm(*(x.denominator for x in mass))
    m={int(q*x):w for x,w in mass.items() if w}
    circle=sum(w*z*b(x-y) for x,w in mass.items() for y,z in mass.items())
    finite=sum(w*z*green(q,r-t) for r,w in m.items() for t,z in m.items())
    minus=-F(2,q)*sum(w*z*v(q,r-t) for r,w in m.items() for t,z in m.items())
    assert circle==finite==minus and circle>0
    # Sparse exact evaluation also works when enumerating the whole q-cycle is expensive.
    def u(j): return sum(w*green(q,j-t) for t,w in m.items())
    for r,w in m.items():
        assert F(q*q,2)*(2*u(r)-u(r+1)-u(r-1))==q*w
        z=F(3*r+1,3*q)
        assert (2*u(r)+u(r+1))/3==sum(w*b(z-x) for x,w in mass.items())
    return {"B":B,"denominator_bits":q.bit_length(),"nonzero_charge_nodes":len(m)}


def main():
    n=0
    for q in range(2,49):
        total=sum(v(q,r) for r in range(q))
        assert total==F(-1,12) and green(q,0)==F(q*q-1,6*q*q)
        assert sum(green(q,r) for r in range(q))==0
        for r in range(q):
            assert F(q*q,2)*(2*green(q,r)-green(q,r+1)-green(q,r-1))==q*(r==0)-1
            for d in (2,3,5):
                assert sum(v(d*q,r+k*q) for k in range(d))==v(q,r)
                n+=1
    # Verify transformed minus-grade residues by DFT in Q(i) on all four bins.
    def power_i(j):
        return [(1,0),(0,1),(-1,0),(0,-1)][j%4]
    for k,num in enumerate([F(-1,12),F(-1,2),F(-1,4),F(-1,2)]):
        real=sum(v(4,r)*power_i(-k*r)[0] for r in range(4))
        imag=sum(v(4,r)*power_i(-k*r)[1] for r in range(4))
        assert (real,imag)==(num,0)
    date=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0,str(date/'opposed_green_reflection'))
    from diagonal_drift import convergents
    print(json.dumps({"moduli_checked":47,"refined_cylinders":n,"gaussian_DFT_bins":4,
                      "source_shells":[actual(B,convergents) for B in (2,4,8)]},indent=2))


if __name__=='__main__':
    main()
