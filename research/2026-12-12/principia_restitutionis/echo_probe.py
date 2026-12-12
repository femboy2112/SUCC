from fractions import Fraction as F
from math import isqrt
from collections import Counter
from functools import lru_cache
import json

C=Counter()
def ck(ok,k):
    if not ok:raise AssertionError(k)
    C[k]+=1

def force(n):return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def val(d,p):
    e=0
    while d%p==0:d//=p;e+=1
    return e

def tag(x,p):
    e=val(x.denominator,p);q=p*p
    assert e>=2
    a=x*p**e;u=a.numerator*pow(a.denominator,-1,q)%q
    return e,u%p,u

# Independent certified pi enclosure (Machin); no selected pi digits as input.
def at(q,N):
    a=sum((F((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(N)),F(0))
    b=a+F((-1)**N,(2*N+1)*q**(2*N+1))
    return min(a,b),max(a,b)
a,b=at(5,24);c,d=at(239,24)
P=F(3141592653589793,10**15);errP=F(1,10**15)
ck(P-errP<16*a-4*d<16*b-4*c<P+errP,'certified pi constant')
M=2**18;S=2**24
# Taylor evaluations at a rational mesh; all output bounds are rational.
# For |angle|<=4, both degree-31 Taylor errors are <=4^32/32!.
from math import factorial
ck(F(4**32,factorial(32))<F(1,S),'Taylor remainder')
# phase approximation <= 8/M + errP; Taylor and integer rounding <=2/S.
err=F(8,M)+errP+F(2,S)
@lru_cache(None)
def char_grid(k):
    x=2*P*F(k if 2*k<=M else k-M,M)
    co=sum(((-1)**j*x**(2*j)/factorial(2*j) for j in range(16)),F(0))
    si=sum(((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(16)),F(0))
    return int(co*S),int(si*S)
def char(x):return char_grid(int((x%1)*M))
def realmean(xs):return F(sum(char(x)[0] for x in xs),S*len(xs))
def mag2_box(xs):
    cs=[char(x) for x in xs];a=F(sum(x for x,y in cs),S*len(cs));b=F(sum(y for x,y in cs),S*len(cs))
    lo=sum(max(F(0),abs(t)-err)**2 for t in (a,b))
    hi=sum((abs(t)+err)**2 for t in (a,b))
    return lo,hi

def prime(n):return n>=2 and all(n%p for p in range(2,isqrt(n)+1))
def ordp(p):
    x=16%p;n=1
    while x!=1:x=x*16%p;n+=1
    return n

u=F(0);raw=[u]
for n in range(1,2049):u=(16*u+force(n))%1;raw.append(u)
rows=[]
for B in (128,256,512,1024):
    # Smaller two-bank rotor for accessible real-phase calibration. Each full
    # cycle has 15 clocks, no additional mod-8 condition in this experiment.
    A=[(tag(raw[n],3),tag(raw[n],5)) for n in range(B,2*B)]
    starts=[B]
    for n in range(B+1,2*B):
        old,new=A[n-B-1],A[n-B]
        if any(x[:2]!=y[:2] or 16*x[2]%(p*p)!=y[2] for p,x,y in zip((3,5),old,new)):
            starts.append(n)
    starts.append(2*B)
    G=[];diffs=[];lock=[];separated=0
    pp=next(p for p in range(8*B+1,10*B) if p%8==1 and prime(p) and ordp(p)>15)
    birth=(pp+7)//8
    for s,t in zip(starts,starts[1:]):
        for k in range(s,t-14,15):
            cycle=range(k,k+15);tags={};comp={};native={}
            for n in cycle:
                (e,c,x),(f,d,y)=A[n-B]
                tags[((x-c)//3,(y-d)//5)]=n
                native[n]=F(x,9)+F(y,25)
                comp[n]=raw[n]-native[n]
            ck(len(tags)==15,'actual full product cycle')
            G.extend(cycle)
            for (i,j),n in tags.items():
                m=tags[((i+1)%3,j)]
                diffs.append(comp[m]-comp[n]);lock.append(native[n]-native[m])
                if k>=birth:
                    z=pp*(comp[m]-comp[n])
                    ck(z.denominator%pp!=0 and z.numerator%pp!=0,'unused-prime exact nonreturn')
                    separated+=1
    if not G:continue
    eps=1-F(len(G),B)
    D=2*(1-realmean(diffs));Dlo=max(F(0),D-2*err);Dhi=min(F(4),D+2*err)
    L=2*(1-realmean(lock))
    ck(L-2*err<=3<=L+2*err,'calibrated locked echo')
    lo,hi=mag2_box([raw[n] for n in G])
    ck(hi<=Dlo/3,'certified separated echo and selected power')
    rows.append(dict(B=B,complete_clocks=len(G),excluded=str(eps),fresh_prime=pp,birth=birth,exact_nonreturns=separated,echo_D_interval=[float(Dlo),float(Dhi)],accepted_W_squared_interval=[float(lo),float(hi)],lock_D_interval=[float(L-2*err),float(L+2*err)],exact_bounds=dict(echo=[str(Dlo),str(Dhi)],power=[str(lo),str(hi)],lock=[str(L-2*err),str(L+2*err)])))
print(json.dumps(dict(checks=sum(C.values()),counts=dict(C),phase_component_error=str(err),rows=rows),indent=2))
