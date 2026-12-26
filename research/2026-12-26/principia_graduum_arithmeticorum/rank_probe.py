"""Faithful atomic rank: exact arithmetic controls, no random orbit substitution."""
from fractions import Fraction as F
from math import comb, gcd, lcm, isqrt
from pathlib import Path
from collections import defaultdict
import sys, json
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'principia_iterationis_gammae'))
import feedback_probe as ig
cc=ig.cc

def direct(x):
    y=3*x+1
    a=0
    while y%2==0:
        y//=2; a+=1
    return y,a

def delta(e,m):
    r=e%m
    return min(r,m-r)

def crt(r,b,t,d):
    return (r+b*((t-r)*pow(b,-1,d)%d))%(b*d) if d>1 else r%b

def trace(seed,n):
    x=seed; P=1; C=0; w=[]; tau=0 if x==1 else None
    rows=[(x,F(1),F(x),tuple(w),C,P,tau)]
    for j in range(1,n+1):
        y,a=direct(x)
        g,aa=ig.select(x*P,P)
        assert (g,aa)==(F(1,2**a),a)
        C=3*C+P; P*=2**a; w.append(a)
        Q=F(P,4**j); X=Q*y
        assert X==F(3,4)*rows[-1][2]+rows[-1][1]/4
        assert P*y==3**j*seed+C and cc.decode(j,sum(w),C)==tuple(w)
        if y==1 and tau is None: tau=j
        rows.append((y,Q,X,tuple(w),C,P,tau)); x=y
    return rows

def atomic(K=96,N=30):
    tr=[trace(2*k+1,N) for k in range(K)]
    mu=[F(1,2**(k+1)) for k in range(K)]
    totals=[]
    for n in range(N+1):
        active=[(m,r[n]) for m,r in zip(mu,tr) if r[n][-1] is None]
        A=sum((m*r[2] for m,r in active),F())
        S=sum((m for m,r in active),F())
        C=sum((m/r[1] for m,r in active),F())
        h=defaultdict(F)
        for m,r in active: h[r[3]]+=m*2**sum(r[3])
        tilt=sum((F(3**n,4**sum(w))*v for w,v in h.items()),F())
        assert C==F(4,3)**n*tilt
        totals.append((S,A,C))
        if n:
            prev=totals[n-1][1]
            if n>=2: assert A<=F(4,5)*prev
            released=sum((m*r[n-1][2] for m,r in zip(mu,tr) if r[n][-1]==n),F())
            forcing=sum((m*r[n-1][1]/4 for m,r in zip(mu,tr) if r[n][-1] is None),F())
            assert A==F(3,4)*(prev-released)+forcing
    archives={str(2*k+1):[[r[0],str(r[1]),str(r[2]),list(r[3]),r[4],r[5],r[6]] for r in tr[k]] for k in (13,15) if k<K}
    return {"seeds":K,"steps":N,"prefix_mass":str(sum(mu)),"active_totals_S_A1_C1":[list(map(str,t)) for t in totals],"archives":archives}

def shells():
    count=0
    for m in range(3,12):
        seeds=range(2**(m-1)+1,2**m,2)
        for n in range(1,6):
            words=[cc.itinerary(x,n)[0] for x in seeds]
            L=m-2
            t=1-sum((F(comb(A-1,n-1),2**A) for A in range(n,L+1)),F())
            assert F(sum(sum(w)>L for w in words),len(words))==t
            actual=sum((F(4**n,2**sum(w)) for w in words),F())/len(words)
            cap=min(F(2)**n,F(2)**(2*n-m+1))
            assert abs(actual-F(4,3)**n)<=cap*t
            count+=1
    return count

def runways():
    for n in range(1,129):
        x=2**(n+1)-1
        for j in range(n):
            x,a=direct(x); assert a==1
        assert x==2*3**n-1
    return 128

def cubes():
    count=0
    for word in [(1,),(2,3),(1,1,2),(5,2,4)]:
        x,L=cc.cylinder(word); x+=L if not x else 0
        y=cc.apply(word,x); slope=F(3**len(word),2**sum(word))
        for k in range(1,7):
            hs=[(i+1)*L for i in range(k)]
            pts=[]
            for bits in range(2**k):
                p=x+sum(h for i,h in enumerate(hs) if bits>>i&1)
                w,ys=cc.itinerary(p,len(word)); assert w==word
                pts.append(((-1)**(k-bits.bit_count()),p,ys[-1]))
            target=1
            for i,h in enumerate(hs):target*=(i+1)*h
            for j in range(k+1):
                assert sum(s*p**j for s,p,q in pts)==(target if j==k else 0)
                assert sum(s*q**j for s,p,q in pts)==(target*slope**k if j==k else 0)
            count+=1
    return count

def talisman():
    _,R,D,_,_=list(cc.talisman_rows(400))[-1]
    odd=D//2**cc.valuation(D); checks=0
    for a in range(2,81):
        d=a//2**cc.valuation(a)
        assert odd%d==0
        b=2**(1+cc.valuation(a))
        for e in range(-20,21):
            t=cc.masked_report(R,e,d)*d
            assert t.denominator==1
            assert crt(e%b,b,int(t),d)==e%(b*d)
            checks+=1
    return checks

def spectral():
    arc=nested=aliases=0
    for m in range(2,111):
        A=set(range(m//2))
        for e in range(m):
            assert len(A^{(a+e)%m for a in A})==2*delta(e,m)
            arc+=1
        for j in range(2,7):
            for e in range(-2*m,2*m+1):
                assert delta(e,m)<=delta(e,m*j)<=abs(e); nested+=1
        if m>2:
            b=cc.valuation(m);d=m//2**b
            x=1+m if b>=3 else 1+2*m if b==2 else 1+2*d
            assert x>1 and delta(x-1,m)==0 and delta(direct(x)[0]-1,m)>0
            aliases+=1
    return arc,nested,aliases

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]

def mobius(n):
    sign=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p;sign=-sign
            if n%p==0:return 0
        p+=1
    return -sign if n>1 else sign

def radical(n):
    for k in range(isqrt(n),0,-1):
        if n%(k*k)==0:return n//(k*k),k

def jordan():
    for e in range(1,256):
        out=defaultdict(int)
        for d in divisors(e):
            for f in divisors(d):
                r,k=radical(d//f);out[r]+=mobius(f)*k
        r,k=radical(e)
        assert {i:v for i,v in out.items() if v}=={r:k}
    return 255

def aperture():
    _,R,D,_,_=list(cc.talisman_rows(10))[-1]
    d=D//2**cc.valuation(D);count=0
    for n in range(1,41):
        M=2**(2*n+4)*d
        assert M>4*n*F(3,2)**n
        for k in range(n):
            e=cc.itinerary(2*k+1,n)[1][-1]-1
            assert 2*e<M and delta(e,M)==e
            count+=1
    return count

def run():
    return {"atomic":atomic(),"shell_controls":shells(),"runways":runways(),"mixed_cubes":cubes(),"native_talisman_crt":talisman(),"arc_nested_alias":spectral(),"jordan_sqrt":jordan(),"moving_aperture":aperture()}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
