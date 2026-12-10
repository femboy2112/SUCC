from fractions import Fraction
from math import isqrt, log, pi, cos, sin
import cmath

def source(B):
    R=Fraction(0)
    for n in range(1,2*B+2):
        R=16*R+15*(Fraction(4,8*n-7)-Fraction(2,8*n-4)-Fraction(1,8*n-3)-Fraction(1,8*n-2))
    a,q=R.numerator,R.denominator
    S=16**B
    rem=q; pp=[]
    for p in range(3,8*(2*B+1)+1,2):
        if rem%p: continue
        P=1
        while rem%p==0: rem//=p;P*=p
        pp.append((p,P,(a*pow(q//P,-1,P))%P))
        if rem==1:break
    assert rem==1
    Q,c=next((P,c) for p,P,c in pp if p==3)
    w=(a*pow(q,-1,S)-sum(c0*pow(P,-1,S) for p,P,c0 in pp if p!=3))%S
    return Q,c,w

def probe(B,h):
    Q,c,w=source(B); a=0; q=Q
    while q%3==0:q//=3;a+=1
    hh=abs(h); s=0
    while hh%3==0:hh//=3;s+=1
    a-=s
    if a<2:return None
    L=3**((a-1)//2);H=max(2,isqrt(isqrt(B))); M=B+2*(H-1)*L
    D=[16**t for t in range(B+1)]
    def z(t):return Fraction((h*c*pow(D[t],-1,Q))%Q,Q)+Fraction((h*w)%D[t],D[t])
    zs=[None]+[z(t) for t in range(1,B+1)]
    e=lambda x:cmath.exp(2j*pi*float(x%1))
    mean=abs(sum(e(zs[t]) for t in range(1,B+1))/B)
    count=0; C=0.0
    for j in range(1,H):
      for k in range(1,H):
        d=j*L;v=k*L
        mult=h*(16**d-1)*(16**v-1)
        ss=0.
        for t in range(1,B-d-v+1):
            left=zs[t+d+v]-zs[t+d]-zs[t+v]+zs[t]
            right=Fraction((mult*w)%D[t+d+v],D[t+d+v])
            assert (left-right)%1==0
            assert (mult&-mult)==(h&-h)
            count+=1; ss+=e(right).real
        C+=4*(H-j)*(H-k)/H**4*ss/B
    rhs=(M/B)**3*(2/H-1/H**2+C)
    assert mean**4<=rhs+1e-12
    return dict(B=B,h=h,a=a,L=L,H=H,M=M,checks=count,mean=round(mean,9),rect=round(C,9),upper=round(rhs,9))

for B in [32,63,64,81,127,128,255,256,511,512,1000]:
 for h in [1,-2,3,9]:
    v=probe(B,h)
    if v:print(v,flush=True)
