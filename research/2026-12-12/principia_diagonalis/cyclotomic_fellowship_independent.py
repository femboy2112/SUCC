"""Independent rational inverse tree and exact integer shadow construction."""
from fractions import Fraction as F
from collections import Counter

def bit(x):
    return x.numerator % 2

def T(x):
    x = F(x)
    return (3*x+1)/2 if bit(x) else x/2

def debt(x):
    d, q = 0, x.denominator
    while q % 3 == 0:
        q //= 3
        d += 1
    assert q == 1
    return d

# Work backwards on rational values, not cyclotomic exponents.
# Each row also records the integer numerator of its chronological phase.
layer = {F(4): 1, F(1,3): 5}
rows, checks, conjugates, lifts, shadows, rescues, rescue_steps = [],0,0,0,0,0,0
for m in range(1,14):
    P = 2**m
    assert len(layer) == P
    assert set(layer.values()) == {p for p in range(1,3*P,2) if p%3}
    by_phase = {p:x for x,p in layer.items()}
    hist = Counter()
    for x,p in layer.items():
        a,d = x.numerator,debt(x)
        y=x; w=[]
        for _ in range(m):
            assert y not in (1,2)
            e=bit(y); w.append(e)
            z=T(y)
            assert debt(z)==max(0,debt(y)-e)
            assert y<=0 or z>0
            y=z
            checks+=1
        assert y in (1,2)
        K=0
        for e in w: K=2*K+e
        assert p==3*K+(2 if y==1 else 1)
        if d==0:
            assert x>0 and y==2
            assert debt(by_phase[3*P-p])==m-sum(w)
            conjugates+=1
        hist['integral']+=int(d==0)
        hist['positive']+=int(x>0)
        hist['negative']+=int(x<0)
        hist['debt_sum']+=d
        if d and m<=8:
            D=x.denominator
            for extra in (2,5,9):
                ell=max(m+extra,abs(a).bit_length()+1)
                Q=2**ell
                # Direct binary cylinder representative, independently of the ternary coefficient.
                n=a*pow(D,-1,Q)%Q
                assert 0<n<Q
                j=(D*n-a)//Q
                assert D*n==a+Q*j and 0<j<D and j%3
                z=F(n);r=x;s=0
                for _ in range(ell):
                    assert bit(z)==bit(r)
                    s+=bit(r)
                    z,r=T(z),T(r)
                    shadows+=1
                assert r in (1,2) and z-r==3**(s-d)*j
                lifts+=1
                if m<=4 and extra==2:
                    # Independently search for a same-residue terminal repunit endpoint.
                    G=3**s;target=int(z)%G;t=int(r)
                    J=1;k=1
                    while t*J%G!=target:
                        J=(4*J+1)%G;k+=1
                        assert k<=G
                    assert k>1 and (k-1)%3**(s-d)==0 and (k-1)%3**(s-d+1)!=0
                    endpoint=F(t*(4**k-1)//3)
                    # Undo every exact bit from the rational shadow, from the endpoint.
                    r=x;tail=[]
                    for _ in range(ell):
                        tail.append(bit(r));r=T(r)
                    reconstructed=endpoint
                    for e in reversed(tail):
                        reconstructed=(2*reconstructed-e)/(3**e)
                    assert reconstructed>0 and reconstructed.denominator==1
                    r=reconstructed
                    for e in tail:
                        assert bit(r)==e
                        r=T(r)
                    assert r==endpoint
                    j0=0
                    while r not in (1,2):
                        r=T(r);j0+=1
                        assert j0<=2*k+1
                    assert j0==2*k-1+(t==2)
                    rescues+=1;rescue_steps+=j0
    rows.append((m,P,hist['integral'],hist['positive'],hist['negative'],hist['debt_sum']))
    next_layer={}
    for x,p in layer.items():
        for e in (0,1):
            y=(2*x-e)/(3**e)
            assert y not in next_layer
            next_layer[y]=p+e*3*P
    layer=next_layer
assert [r[2] for r in rows]==[1,1,2,3,4,5,6,8,12,18,24,31,39]
print(dict(rows=rows,forward_checks=checks,integer_conjugates=conjugates,matching_lifts=lifts,shadow_checks=shadows,repunit_rescues=rescues,rescue_steps=rescue_steps))
