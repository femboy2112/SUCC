"""Zero-free-input rational interval evaluation of Suzuki's primitive differences.
Independent of the JS direct-band evaluator. No nontrivial zero data.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
import json

S=10**34

def down(x):return F((x*S).__floor__(),S)
def up(x):return -down(-x)

class I:
    def __init__(self,lo,hi=None):
        self.lo=F(lo);self.hi=F(lo if hi is None else hi)
        assert self.lo<=self.hi
    def __add__(self,b):
        b=iv(b);return I(down(self.lo+b.lo),up(self.hi+b.hi))
    __radd__=__add__
    def __neg__(self):return I(-self.hi,-self.lo)
    def __sub__(self,b):return self+-iv(b)
    def __rsub__(self,b):return iv(b)+-self
    def __mul__(self,b):
        b=iv(b);p=[x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(down(min(p)),up(max(p)))
    __rmul__=__mul__
    def __truediv__(self,b):
        b=iv(b);assert b.lo>0
        return self*I(down(1/b.hi),up(1/b.lo))
    def absmax(self):return max(abs(self.lo),abs(self.hi))
    def record(self):return [str(self.lo),str(self.hi)]

def iv(x):return x if isinstance(x,I) else I(x)
def pos(x):return I(max(0,x.lo),max(0,x.hi))

@lru_cache(None)
def exneg(x):
    x=F(x);assert x>=0
    if x>=128:return I(0,F(1,2**128))
    n=0
    while x>F(1,2):x/=2;n+=1
    # Exact alternating Taylor at a rational point, then outward squaring.
    t=F(1);p=t
    for k in range(1,40):t=-t*x/k;p+=t
    v=I(down(p),up(p-t*x/40))
    for _ in range(n):v=v*v
    return v

@lru_cache(None)
def ch(x):
    v=exneg(abs(x));return (v+I(1)/v)/2

@lru_cache(None)
def logunit(x):
    assert 1<=x<=2
    t=(x-1)/(x+1)
    a=sum((2*t**(2*k+1)/F(2*k+1) for k in range(42)),F(0))
    b=2*t**85/(85*(1-t*t))
    return I(down(a),up(a+b))

@lru_cache(None)
def logq(x):
    x=F(x);assert x>0
    n=0
    while x>=2:x/=2;n+=1
    while x<1:x*=2;n-=1
    return logunit(x)+n*logunit(F(2))

def atan(x):
    a=sum(((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(40)),F(0))
    b=x**81/81
    return I(down(a),up(a+b))

pi=16*atan(F(1,5))-4*atan(F(1,239))
# Standard alternating Euler-Maclaurin remainder at N=16.
n=16
H=sum((F(1,k) for k in range(1,n+1)),F(0))
u=I(H-F(1,2*n)+F(1,12*n*n)-F(1,120*n**4)+F(1,252*n**6))-logq(n)
gamma=I(u.lo-F(1,240*n**8),u.hi)
contact=gamma+pi/2+3*logq(2)+I(logq(pi.lo).lo,logq(pi.hi).hi)

# Independent factorization: sieve all primes then enumerate their powers.
primes=[n for n in range(2,65) if all(n%d for d in range(2,isqrt(n)+1))]
TAPE={}
for p in primes:
    n=p
    while n<=64:TAPE[n]=p;n*=p
assert 6 not in TAPE and TAPE[4]==2 and TAPE[49]==7

def invsqrt(n):
    k=isqrt(n*S*S);return I(F(S,k+1),F(S,k))

J=96
d=4*J+1
# Tail of the negative primitive Gamma term lies in [-4 sum d^-2, 0].
TAIL=4*(F(1,d*d)+F(1,4*d))

@lru_cache(None)
def primitive(t,mode='true'):
    t=abs(F(t));assert t<logq(65).lo
    v=-8*(ch(t/2)-1)+I(t)*contact/2
    tape=dict(TAPE)
    if mode=='fake6':tape[6]=6
    for n,p in tape.items():
        w=logq(p)*(F(1,n) if mode=='wrong' else invsqrt(n))
        v+=w*pos(I(t)-logq(n))
    for j in range(J):
        b=4*j+1;v+=F(4,b*b)*(exneg(b*t/2)-1)
    if t==0:return I(0)
    return I(v.lo-TAIL,v.hi)


def band(t,l,mode='true'):
    return 2*primitive(t,mode)-primitive(t+l,mode)-primitive(t-l,mode)


def main():
    rows=[];mutants=[];checks=0
    for l in (F(1,4),F(1,2)):
        diagonal=band(F(0),l);assert diagonal.lo>0
        for j in range(1,41):
            t=F(j,16);k=band(t,l)
            assert k.absmax()<diagonal.lo,(l,t,k.record(),diagonal.record())
            checks+=1
            rows.append(dict(l=str(l),t=str(t),diagonal=diagonal.record(),band=k.record()))
        t=F(7,4)
        fake=band(t,l,'fake6');wrong=band(t,l,'wrong')
        assert fake.hi < -diagonal.hi
        assert band(F(0),l,'fake6').record()==diagonal.record()
        assert band(F(0),l,'wrong').record()==diagonal.record()
        if l==F(1,2):assert wrong.lo>diagonal.hi
        mutants.append(dict(l=str(l),fake6=fake.record(),wrong_halfdensity=wrong.record(),diagonal=diagonal.record(),wrong_violates=wrong.lo>diagonal.hi))
    print(json.dumps(dict(pair_checks=checks,tail=str(TAIL),rows=rows,mutants=mutants),indent=2))

if __name__=='__main__':main()
