from fractions import Fraction as F
from math import isqrt, lcm, log
from collections import Counter
import json

def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def order(p):
    x=16%p;t=1
    while x!=1:x=x*16%p;t+=1
    return t

def pick(B,lo,hi):
    for p in range(lo,hi):
        if p%8==1 and prime(p):
            t=order(p)
            if t**3>B:return p,t
    raise ValueError((B,lo,hi))

def run(B,s=3,q=64):
    L=isqrt(B);N=2*B+s*(L-1); M=3*B//2
    r=[F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2) for n in range(1,N+1)]
    H=lcm(*(v.denominator for v in r));v=[0]
    for k in r:v.append((16*v[-1]+k.numerator*(H//k.denominator))%H)
    bins=Counter();gaps=Counter();us=Counter();cs=Counter();locked=Counter();mass=bad=checks=carrychecks=0;ports=[]
    for lo,hi,pl,ph in [(B,M,7*B,15*B//2),(M,2*B,9*B,11*B)]:
        p,t=pick(B,pl,ph);birth=(p+7)//8;hp=H//p;inv=pow(hp,-1,p)
        assert p>4*(hi-1+s*(L-1)) and birth<=lo
        ports.append([p,t])
        for d in range(1,L):
            w=L-d;h=s*d
            if h%t==0:bad+=(hi-lo)*w
            for n in range(lo,hi):
                a=(v[n+h]-v[n])%H
                u=4*(pow(16,h,p)-1)*pow(16,n-birth,p)%p
                assert (a*inv)%p==u;checks+=1
                c=(a-u*hp)%H
                assert c%p==0
                U=q*u//p;C=q*c//H;G=q*a//H
                assert (G-U-C)%q in (0,1);carrychecks+=1
                bins[U,C]+=w;us[U]+=w;cs[C]+=w;gaps[G]+=w
                locked[U,((-u%p)*q)//p]+=w;mass+=w
    assert mass==B*L*(L-1)//2
    def ent(c):return -sum((x/mass)*log(x/mass) for x in c.values())
    I=ent(us)+ent(cs)-ent(bins)
    assert I+1e-12>=ent(us)-ent(gaps)-log(2)
    lockedc=Counter()
    for (u,c),w in locked.items():lockedc[c]+=w
    assert ent(us)+ent(lockedc)-ent(locked)+1e-12>=ent(us)-log(2)
    return dict(B=B,s=s,L=L,q=q,ports=ports,denominator_bits=H.bit_length(),checks=checks,carrychecks=carrychecks,weighted_mass=mass,exception_mass=bad,prime_tv_num=sum(abs(q*us[k]-mass) for k in range(q)),gap_tv_num=sum(abs(q*gaps[k]-mass) for k in range(q)),tv_den=2*q*mass,diagnostic_I=round(I,8),diagnostic_Hgap=round(ent(gaps),8),diagnostic_Hprime=round(ent(us),8))

if __name__=='__main__':print(json.dumps([run(B,s) for B in (257,509,1021) for s in (3,4)],sort_keys=True,indent=2))
