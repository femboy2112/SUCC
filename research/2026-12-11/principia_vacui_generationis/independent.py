"""Independent rational Machin and interval/conditional-energy checks.
Does not import cucc_vacuum; does not use supplied pi digits or floats.
"""
from fractions import Fraction as Q
from collections import Counter


def arctan_bounds(q,N):
    a=sum((Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(N)),Q())
    b=a+Q((-1)**N,(2*N+1)*q**(2*N+1))
    return min(a,b),max(a,b)


lo5,hi5=arctan_bounds(5,180)
lo239,hi239=arctan_bounds(239,180)
# Machin: pi/16=arctan(1/5)-arctan(1/239)/4.
lo,hi=lo5-hi239/4,hi5-lo239/4
counts=Counter()
U=Q(0); P=[]
for k in range(1,129):
    # Integrate the literal numerator polynomial against t^(8k-8).
    r=sum((Q(c,8*k-7+j) for j,c in enumerate((4,0,0,-2,-1,-1))),Q())
    P=[(16*x)%1 for x in P]+[r%1]
    U=16*U+r
    s=U/16**k
    assert s<lo<hi<s+Q(1,16**k*(8*k+1)**2)
    counts['independent Machin source boundary brackets']+=1
    assert sum(P)%1==U%1
    counts['incremental rail-carry identities']+=1
    # Every threshold has a distinct partial cell in a separate exit shell.
    A=0; partial=[]
    for n in range(1,k+1):
        r=sum((Q(c,8*n-7+j) for j,c in enumerate((4,0,0,-2,-1,-1))),Q())
        x=(1+r)*16**(k-n)
        j=int(x); p=x-j
        assert 16**(k-n)<=j<16**(k-n+1) and 0<p<1
        A+=j-16**(k-n); partial.append(p)
    assert partial==P and A+sum(P)==U
    counts['independent partial-cell mass identities']+=k
print(dict(sorted(counts.items())))
