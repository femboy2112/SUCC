import sys; sys.path.insert(0,'/home/claude/scratch/A1')
from fractions import Fraction as Fr
from decimal import Decimal as D, getcontext
import math
getcontext().prec=50
# FS-10 C(t) exact check
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
f=[Fr(1),0,Fr(-3),0,Fr(3),0,Fr(-1)]  # (1-x^2)^3
def shift(p,t): # p(x+t)
    r=[Fr(0)]*len(p)
    for k,c in enumerate(p):
        for i in range(k+1): r[i]+=c*math.comb(k,i)*t**(k-i)
    return r
def integ(p,a,b): return sum(c*(b**(k+1)-a**(k+1))/(k+1) for k,c in enumerate(p))
Cc={0:Fr(2048,3003),2:Fr(-512,385),4:Fr(128,105),6:Fr(-32,35),7:Fr(16,35),9:Fr(-4,105),11:Fr(1,385),13:Fr(-1,12012)}
Cp=lambda t: sum(c*t**k for k,c in Cc.items())
ok=all(integ(pmul(f,shift(f,t)),Fr(-1),1-t)==Cp(t) for t in [Fr(k,7) for k in range(0,15)])
fp=[0,Fr(-6),0,Fr(12),0,Fr(-6)]
print('C(t) exact match at 15 rationals:',ok,' ||f\'||^2 =',integ(pmul(fp,fp),Fr(-1),Fr(1)))
# FS-06 sup
p=7; r=p**-0.5; print('FS06', math.log(p)*((1+r)/(1-r)-1), 2*math.log(p)/(math.sqrt(p)-1))
# FS-09
eps=complex(2*math.sin(2*math.pi/5),2*math.sin(math.pi/5))/math.sqrt(5)
zeta=[complex(math.cos(2*math.pi*a/5),math.sin(2*math.pi*a/5)) for a in range(5)]
chi={1:1,2:1j,4:-1,3:-1j}
tau=sum(chi[a]*zeta[a] for a in range(1,5)); print('FS09 eps',eps, tau/(1j*math.sqrt(5)), abs(eps))
k2=(1-eps.real)/(1+eps.real); print('contact', -2*(1+k2)*math.log(6)/math.sqrt(6))
# FS-10 continuum Q(f,f) high precision
pi=D(0); 
def dpi():
    getcontext().prec+=5; t=D(3);  # Machin
    def arctan_inv(x):
        x=D(x); s=D(0); term=1/x; n=1; sign=1; x2=x*x
        while True:
            d=term/n
            if d<D(10)**(-60): break
            s+=sign*d; term/=x2; n+=2; sign=-sign
        return s
    v=4*(4*arctan_inv(5)-arctan_inv(239)); getcontext().prec-=5; return +v
PI=dpi()
GAMMA=D('0.57721566490153286060651209008240243104215933593992')
c0=-GAMMA-PI/2-3*D(2).ln()-PI.ln()
Cd={k:D(v.numerator)/D(v.denominator) for k,v in Cc.items()}
fact=[math.factorial(j) for j in range(14)]
def J(a):
    a=D(a); e=(-2*a).exp(); s=D(0)
    for j,c in Cd.items():
        acc=D(0); term=D(1)
        for k in range(j+1):
            acc+=term; term=term*2*a/(k+1)
        s+=c*fact[j]/a**(j+1)*(1-e*acc)
    return s
def Cdec(t): t=D(t); return sum(c*t**k for k,c in Cd.items())
pole=2*(J(D('0.5'))+J(D('-0.5')))
prime=D(0)
for n,lam in [(2,D(2).ln()),(3,D(3).ln()),(4,D(2).ln()),(5,D(5).ln()),(7,D(7).ln())]:
    prime+=2*lam/D(n).sqrt()*Cdec(D(n).ln())
N=6000; lad=D(0)
for n in range(N):
    a=2*D(n)+D('0.5'); lad+=2*Cd[0]/a-2*J(a)
# asymptotic tail: term ~ -2 sum_j c_j j!/a^(j+1) for j>=2 (j=0 cancels)
tail=D(0)
for n in range(N,N+400000):
    a=2*D(n)+D('0.5'); ia=1/a
    tail+=-2*(Cd[2]*2*ia**3+Cd[4]*24*ia**5)
# integral beyond: sum_{n>=M} 1/(2n+.5)^3 ~ 1/(4*(2M+.5-1)^2)... approx
M=N+400000; tail+=-2*Cd[2]*2/(4*(2*D(M)-D('0.5'))**2)
gam=c0*Cd[0]+lad+tail
Q=pole+gam-prime
print('pole',pole,'\nprime',prime,'\ngammaTotal',gam,'\nQ(f,f)=',Q)
