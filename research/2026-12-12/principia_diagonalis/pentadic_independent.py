"""Independent exact reference for the six-state 5-normalized gate."""
from itertools import product
from collections import Counter


def T(n):
    return (3*n+1)//2 if n%2 else n//2


def perm(a):
    d,r=divmod(a,2)
    return 3*r+d

nibble_checks=0
for a in range(6):
    x=a
    w=0
    for i in range(4):
        r=x%2
        y=perm(x)
        assert 2*y==x+5*r
        w+=r*2**i
        x=y
    assert x==a and w==3*a
    nibble_checks+=1


def base3(n,s):
    out=[]
    for _ in range(s):
        n,c=divmod(n,3)
        out.append(c)
    assert n==0
    return out[::-1]


def shift_register(q,trits):
    digits=[]
    a=q
    for c in trits:
        d,a=divmod(3*a+c,2)
        digits.append(d)
    if a:
        digits.append(2)
    return a,digits


def value(trits):
    x=0
    for d in trits:
        x=3*x+d
    return x

row_checks=reverse_checks=endpoint_checks=0
for n in range(1,4097):
    s=0;B=0;z=0;actual=n;trits=[]
    for j in range(n.bit_length()+8):
        q=(n>>j)&1
        e,new=shift_register(q,trits)
        assert e==actual%2
        actual=T(actual)
        B=3**e*B+e*2**j
        s+=e
        z=value(new)
        assert len(new)==s and z<3**s
        assert actual==3**s*(n>>(j+1))+z
        assert 2**(j+1)*z==3**s*(n%2**(j+1))+B
        row_checks+=1
        # Reverse through the individual trit gates, rather than the closed scalar formula.
        d=new[:-1] if e else new[:]
        if e: assert new[-1]==2
        carry=e;old=[]
        for c in reversed(d):
            carry,old_digit=divmod(2*c+carry,3)
            old.append(old_digit)
        assert old[::-1]==trits and carry==q
        reverse_checks+=1
        trits=new
        if j+1>=n.bit_length():
            assert s>=1 and actual==B*pow(2**(j+1),-1,3**s)%3**s
            assert (actual==1)==((B-2**(j+1))%3**s==0)
            endpoint_checks+=1

five_checks=0
for b in range(1,129):
    trits=[]
    for j in range(b):
        assert trits==[2]*j
        e,trits=shift_register(1,trits)
        assert e==1 and trits==[2]*(j+1)
        five_checks+=1
    assert value(trits)==3**b-1

# Fixed-register permutation spectrum/cycles, independent direct enumeration.
assert [perm(a) for a in range(6)]==[0,3,1,4,2,5]
print(dict(nibble_checks=nibble_checks,row_checks=row_checks,reverse_checks=reverse_checks,endpoint_checks=endpoint_checks,five_checks=five_checks))
