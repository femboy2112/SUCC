from fractions import Fraction as F
from math import gcd, log, pi, cos, sqrt
import json
res={}
# PA-05 synthetic pair
c=F(5,4) # cosh(log2)
K=[[F(2),2*c],[2*c,F(2)]]
det=K[0][0]*K[1][1]-K[0][1]**2
res['PA05_det']=str(det); res['PA05_innov']=str(K[1][1]-K[0][1]**2/K[0][0])
res['PA05_eigs']=[str(F(2)+2*c),str(F(2)-2*c)]
# CH-03 rational bound
b=F(22,3)-1-F(11,7)-F(21,10)-F(7,6)-F(1,512)-F(1,2)
res['CH03_bound']=str(b); res['CH03_claim_53399_53760']=(b==F(53399,53760))
# PV-01
def fac(n):
    d={};p=2
    while p*p<=n:
        while n%p==0: d[p]=d.get(p,0)+1;n//=p
        p+=1
    if n>1: d[n]=d.get(n,0)+1
    return d
def mu(n):
    f=fac(n); return 0 if any(e>1 for e in f.values()) else (-1)**len(f)
def J2(n):
    r=F(n*n)
    for p in fac(n): r*=F(p*p-1,p*p)
    return r
N=60
ok=True
for m in range(1,N+1):
    for n in range(1,N+1):
        g=gcd(m,n); fm,fn=fac(m),fac(n); val=F(1)
        for p in set(fm)|set(fn): val*=F(1,p**abs(fm.get(p,0)-fn.get(p,0)))
        if val!=F(g*g,m*n): ok=False
res['PV01_gcd_kernel']=ok
res['PV01_jordan']=all(sum(J2(d) for d in range(1,r+1) if r%d==0)==r*r for r in range(1,200))
# <v_m|v_n> = delta J2/12 with <s_a,s_b>=gcd^2/(12ab)
def ip(a,b): return F(gcd(a,b)**2,12*a*b)
ok=True
for m in range(1,41):
    for n in range(1,41):
        v=sum(mu(m//d)*mu(n//e)*d*e*ip(d,e) for d in range(1,m+1) if m%d==0 for e in range(1,n+1) if n%e==0)
        if v!=(J2(n)/12 if m==n else 0): ok=False
res['PV01_mobius_orthogonal_n<=40']=ok
# PV-02 partial
s=sum(F(mu(n)**2)/J2(n) for n in range(1,2001))
res['PV02_partial_6/pi2*sum_N2000']=float(s)*6/pi**2
# PV-07 Haar Gram of uncentered q_n: mean 1/2, centered gcd kernel; M_n
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
res['PV07_mean_w']=all(sum(F(mu(n//d)*d,n)*F(1,2) for d in range(1,n+1) if n%d==0)==F(phi(n),2*n) for n in range(1,100))
# PV-09 digit identity on rationals
ok=True
for p in (2,3,5):
  for n in range(1,8):
    for num in range(1,400):
        t=F(num,7)
        q=lambda m: t/m-int(t/m)
        j=int(t/n)%p
        if q(p*n)!=(q(n)+j)/p: ok=False
res['PV09_digit']=ok
# CH-02 identities
ok=True
for th in [0.1*i for i in range(1,30)]:
  c=cos(th);E=2-2*c
  if abs((2-2*cos(2*th))-(4*E-E*E))>1e-12: ok=False
  for r in (0.1,0.5,0.9):
    lhs=sum(r**k*(2-2*cos(k*th)) for k in range(1,4000))
    rhs=r*(1+r)/(1-r)*E/(1-2*r*c+r*r)
    if abs(lhs-rhs)>1e-9: ok=False
res['CH02_identities']=ok
print(json.dumps(res,indent=1))
