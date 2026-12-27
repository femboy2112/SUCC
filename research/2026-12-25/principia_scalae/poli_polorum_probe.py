"""Finite receipts for PP-01--07. Standard library; no theorem inferable from floats."""
from fractions import Fraction as F
from math import floor, gcd, lcm, pi
import cmath
import json


def R(s):
    return F(4,s)-F(2,s+3)-F(1,s+4)-F(1,s+5)


def generator(s):
    return F(6,s*(s+3))+F(4,s*(s+4))+F(5,s*(s+5))


def vp(x,p):
    assert x
    n=0
    while x%p==0:
        n+=1
        x//=p
    return n


def step(x, gap, c, base=16):
    """Exact fractional state; never construct base**gap."""
    m=x.denominator
    return (F((x.numerator*pow(base,gap,m))%m,m)+c)%1


def theta_states(m, count):
    x=F(0)
    prev=0
    for j in range(1,count+1):
        D=9**j
        n=(D+7)//8
        x=step(x,n-prev,F(1,D**m))
        yield j,D,n,x
        prev=n


def synchronized_states(count):
    x=F(0)
    prev=0
    for j in range(2,count+2):
        D=9**j
        kicks=((4,(D//3+1)//4,F(-8,D//3)),
               (1,(D+7)//8,F(64,D)),
               (3,(13*(D//9)+3)//8,F(-16,13*(D//9))),
               (2,(D+1)//2,F(-8,D)))
        for pole,n,c in kicks:
            assert n>prev
            x=step(x,n-prev,c)
            yield j,pole,n,x
            prev=n


def order_mod(b,q):
    if q==1:
        return 1
    assert gcd(b,q)==1
    x=b%q
    n=1
    while x!=1:
        x=x*b%q
        n+=1
    return n


def reduced_difference(q, a, offsets):
    """Compute repeated forward difference coefficient in Z/q without huge powers."""
    c=a%q
    for d in offsets:
        c=c*(pow(16,d,q)-1)%q
    return F(c,q)


def prefix_statistics(x,L,h=1):
    u,q=x.numerator,x.denominator
    a=(h*u)%q
    total=0j
    max_prefix=0.
    for _ in range(L):
        total+=cmath.exp(2j*pi*a/q)
        max_prefix=max(max_prefix,abs(total))
        a=16*a%q
    return abs(total)/L,max_prefix/L


def vdc_rhs(seq,d,H):
    L=len(seq)
    # The finite inequality, computed independently from its correlation formula.
    return (L+(H-1)*d)/(H*H)*(H*sum(abs(z)**2 for z in seq)+
        2*sum((H-s)*abs(sum(seq[t+s*d]*seq[t].conjugate()
                            for t in range(max(0,L-s*d))))
              for s in range(1,H)))


def gap_correction(n,d):
    return sum((16**(d-i)*R(8*(n+i)-7) for i in range(1,d+1)),F(0))


def generate():
    theta=[]
    for j,D,n,x in theta_states(2,5):
        final,prefix=prefix_statistics(x,D)
        theta.append({"j":j,"n":n,"Q":x.denominator,"gap":D,
                      "h1_full":round(final,6),"h1_max_prefix":round(prefix,6),
                      "difference_modulus":reduced_difference(x.denominator,x.numerator,[3**j]).denominator})
    sync=[]
    for j,pole,n,x in synchronized_states(5):
        sync.append({"j":j,"pole":pole,"n":n,"Q":x.denominator,
                     "v3":vp(x.denominator,3)})
    higher=[]
    for m in (1,2,3,5,9):
        for j,D,n,x in theta_states(m,4):
            higher.append({"m":m,"j":j,"Q":x.denominator,"gap":D})
    # Negative control with growing modulus and tiny order; exact order and
    # numerical average over ONE whole orbit. These moduli fall outside PP-02.
    hostile=[]
    for k in (4,8,16,32):
        q=16**k-1
        mean,prefix=prefix_statistics(F(1,q),k)
        hostile.append({"k":k,"Q":q,"order":order_mod(16,q),"one_lap_mean":round(mean,6)})
    return {"scope":"exact integer/rational checks and floating phase diagnostics, NOT proof",
            "theta2":theta,"synchronized":sync,"higher_orders":higher,
            "short_order_mutation":hostile}


if __name__=="__main__":
    print(json.dumps(generate(),indent=2,sort_keys=True))
