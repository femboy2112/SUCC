"""Independent Fraction/literal shortened-clock signed phase oracle."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import hashlib,json

def v(n,p):
    n=abs(n); assert n
    k=0
    while n%p==0:n//=p;k+=1
    return k

def T(x):
    assert x.denominator%2==1
    return (3*x+1)/2 if x.numerator%2 else x/2

def block(x):
    x=F(x); r=s=0
    while x.numerator%2:
        x=T(x);r+=1
        assert r<10000
    while x.numerator%2==0:
        x=T(x);s+=1
        assert s<100000
    return r,s,x

def word(x,d):
    out=[]
    for _ in range(d):
        r,s,x=block(x);out.append((r,s))
    return out,x

def invert(y,w):
    z=F(y)
    for r,s in reversed(w):
        for _ in range(s):z*=2
        for _ in range(r):z=(2*z-1)/3
    return z

def run():
    counts=Counter(); groups={}; classes=Counter()
    # disjoint source range from JS; literal rational T, no closed block compiler
    for n in range(32769,65536,6):
        assert n%3==0 and n%2==1
        for d in range(1,5):
            w,y=word(n,d);R=sum(r for r,s in w);K=sum(r+s for r,s in w)
            z0=invert(0,w);z1=invert(1,w);a=z1-z0;c=z0/(1-a)
            assert word(c,d)==(w,c)
            assert (y-c)*2**K==(n-c)*3**R
            assert v((y-c).numerator,3)==R
            assert v((n-c).numerator,2)>=K+1
            key=(y,c);assert key not in groups;groups[key]=(n,d)
            z=invert(-5,w);V=v((y+5).numerator,3)
            assert z<0 and word(z,d)==(w,F(-5))
            assert z.denominator==3**max(0,R-V)
            cls='fractional' if R>V else ('negative_root' if R<V else 'negative_unit')
            assert (z.denominator==1 and z.numerator%3==0)==(R<V)
            assert (z.denominator==1 and z.numerator%3!=0)==(R==V)
            assert F(n)-z==F(2**K,3**R)*(y+5)
            classes[cls]+=1;counts['words']+=1
    # Exact whole-block horizon for 27 against every smaller lane source.
    p={n:[F(n)] for n in (3,15,27)}
    for _ in range(17):
        for n in p:p[n].append(block(p[n][-1])[2])
    minima=[]
    for h in range(1,18):
        m=min(n for n in p if set(p[n][:h+1])&set(p[27][:h+1]));minima.append(m)
    assert minima==[27]*15+[15,3]
    # Independent small direct termination witnesses, using modular search then literal T.
    witnesses=[]
    for h in range(1,5):
        A,Q=8**h,9**h;M=Q*9
        t=next(t for t in range(M) if (A*((pow(4,t+1,3*M)-1)//3+5)-5*Q)%M==0)
        y=(4**(t+1)-1)//3
        while A*(y+5)<=5*Q or y==1:
            t+=M;y=(4**(t+1)-1)//3
        n=A*(y+5)//Q-5
        assert n%9==0 and n%4==3
        w,end=word(n,h);assert w==[(2,1)]*h and end==y and block(end)[2]==1
        witnesses.append([h,t,n.bit_length()])
    return dict(counts=counts,companion_classes=classes,minimum27=minima,witnesses=witnesses)
if __name__=='__main__':
    b=Path(__file__).read_bytes(); print(json.dumps(dict(blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),**run()),indent=2))
