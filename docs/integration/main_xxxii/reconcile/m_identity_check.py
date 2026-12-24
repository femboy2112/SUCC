"""Reconciler receipt: three investigator descriptions of M(r,q) agree.
Toy model (integers, exact): signed atoms x_n on n in [0,N), zero padding, sliding windows at every integer start.
U(R,q) := (1/R) sum_a sum_{beta mod 2^q} |sum_{n in [a,a+R), n = beta mod 2^q} x_n|^2  (gamma and B^2 factors dropped)."""
import random
from fractions import Fraction as F
def U(x,R,q):
    N=len(x); s=F(0)
    for a in range(-R+1,N):
        for b in range(2**q):
            c=sum(x[n] for n in range(max(a,0),min(a+R,N)) if n%(2**q)==b); s+=c*c
    return s/R
def M(x,r,q): return U(x,2*r,q)-U(x,r,q)-U(x,2*r,q+1)+U(x,r,q+1)
def cross(x,r,q):  # A3: sibling cross-correlation across adjacent windows
    N=len(x); s=F(0); m=2**q
    def S(a,cls,mod): return sum(x[n] for n in range(max(a,0),min(a+r,N)) if n%mod==cls)
    for a in range(-2*r+1,N):
        for b in range(m):
            A1,B1=S(a,b,2*m),S(a,b+m,2*m); A2,B2=S(a+r,b,2*m),S(a+r,b+m,2*m)
            s+=A1*B2+A2*B1
    return s/r
def swapU(x,r,q):  # A6: doubled window, later half's bit-q label swapped
    N=len(x); s=F(0); m=2**q
    def S(a,cls,mod): return sum(x[n] for n in range(max(a,0),min(a+r,N)) if n%mod==cls)
    for a in range(-2*r+1,N):
        for b in range(m):
            A1,B1=S(a,b,2*m),S(a,b+m,2*m); A2,B2=S(a+r,b,2*m),S(a+r,b+m,2*m)
            s+=(A1+B2)**2+(B1+A2)**2
    return s/(2*r)
random.seed(1); neg=0; tot=0
for trial in range(200):
    N=random.randint(6,24); x=[random.choice([-1,1]) for _ in range(N)]
    r=random.randint(1,4); q=random.randint(0,2)
    m=M(x,r,q); assert m==cross(x,r,q), "A3 form fails"; assert m==swapU(x,r,q)-U(x,r,q+1), "A6 form fails"
    tot+=1; neg+= m<0
print(f"PASS: M = cross-correlation (A3) = swapped-label energy minus U (A6) in {tot}/{tot} exact cases; M<0 in {neg} cases, so M is signed (A1's commuting-projection form, which would force M>=0, does not apply to sliding windows).")
