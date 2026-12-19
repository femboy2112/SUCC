# B2 independent recheck of PROOF_SPINE.md (main 58fc90ef) steps 1,2,4 algebra. Exact arithmetic.
from fractions import Fraction as F
from math import gcd, floor
import sys
def lcm(*xs):
    r=1
    for x in xs: r=r*x//gcd(r,x)
    return r
b=16
def rP(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
def rP_alt(n): return F(4,8*n-7)-F(1,8*n-3)-F(3*n-1,(2*n-1)*(4*n-1))
def rQ(n): return F(2,4*n-3)+F(2,8*n-5)+F(3*n,(2*n-1)*(8*n-1))
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 120
out={}
# Step 1: positive split, monotonicity, tail bound via r(n+1)/15 (tail itself bounded by geometric majorant; checked analytically)
ok=True
for n in range(1,NMAX+1):
    s=8*n-7
    split=F(6,s*(s+3))+F(4,s*(s+4))+F(5,s*(s+5))
    ok &= (split==rP(n)) and (rP(n)==rP_alt(n)) and rP(n)>rP(n+1)>0 and rP(n+1)/15<=F(1,(8*n+1)**2)
out['step1_split_monotone_tailmajorant']=ok
out['rP1,rQ1']=(str(rP(1)),str(rQ(1)))
# Step 2: CRT anchor recovers r_P(n) for n>=2; gcd claims
okc=True; okg=True; ok8=True; bad=[]
for n in range(1,NMAX+1):
    h=2*n-1
    P=lcm(h,4*n-1,8*n-7,8*n-3); Q=lcm(h,4*n-3,8*n-5,8*n-1)
    g=gcd(P,Q); okg &= (g==lcm(3,h))
    L=lcm(P,Q); A=P//g; C=Q//g
    assert (rP(n)*P).denominator==1 and (rQ(n)*Q).denominator==1
    s=L*(rP(n)-rQ(n)); assert s.denominator==1; s=s.numerator
    res=0 if A==1 else (s*pow(C,-1,A))%A
    gam=F(res,P)
    if n>=2:
        if not (gam==rP(n) and 0<rP(n)<F(1,g)): okc=False; bad.append(n)
    else:
        out['gamma1']=str(gam); out['rP1-gamma1']=str(rP(1)-gam)
    dP=rP(n).denominator; dQ=rQ(n).denominator
    gg=gcd(dP,dQ)
    exp_=g//3 if n%9==8 else g
    if gg!=exp_: ok8=False
out['g_n=lcm(3,h_n)']=okg; out['CRT_anchor_recovers_rP_n>=2']=okc; out['bad']=bad[:5]
out['reduced_gcd_g/3_iff_n=8mod9']=ok8
# Cofactor recurrence: H_n, V_n, a_n, k_n, c_n integer, recurrence, R_{n,l} identity
N2=min(NMAX,60)
H=[1]; V=[F(0)]; a=[F(0)]; k=[0]; c=[None]; U=[F(0)]
def gamma(n): return rP(n) if n>=2 else F(2,15)
for n in range(1,N2+1):
    Hn=lcm(3,*range(1,2*n,2)); H.append(Hn)
    V.append(b*V[-1]+gamma(n)); U.append(b*U[-1]+rP(n))
    an=F((Hn*V[n])%1) if False else (Hn*V[n]-floor(Hn*V[n]))/Hn
    a.append(an)
    x=U[n]-floor(U[n])
    kn=floor(Hn*x); k.append(kn)
    cn=Hn*(b*a[n-1]+gamma(n)-an); 
    assert cn.denominator==1; c.append(cn.numerator)
    assert (V[n]-U[n]).denominator==1  # phases agree
    assert x-an==F(kn,Hn)
    assert kn==(b*(Hn//H[n-1])*k[n-1]+c[n])%Hn
okR=True
for n in range(0,N2):
    for l in range(n+1,N2+1):
        Hl=H[l]
        R=((b**(l-n)-1)*(Hl//H[n])*k[n]+sum(b**(l-t)*(Hl//H[t])*c[t] for t in range(n+1,l+1)))%Hl
        vl=F(k[l],Hl); vn=F(k[n],H[n]); d=vl-vn; d=d-floor(d)
        if F(R,Hl)!=d: okR=False
out['c_n_integer_and_k_recurrence_n<=%d'%N2]=True
out['R_nl/H_l==(v_l-v_n)mod1']=okR
# B^2 L_B(1) = b G_B - |S_B| with K_1(t)=16(1-16||t||)_+ -1 on an arbitrary mask (exact)
def dist(t): t=t-floor(t); return min(t,1-t)
def K1(t): return 16*max(F(0),1-16*dist(t))-1
import random; random.seed(1)
Bsh=20; nodes=list(range(Bsh,2*Bsh))
mask=[(n,l) for n in nodes for l in nodes if n!=l and random.random()<0.6]
lhs=sum(K1(F(k[l],H[l])-F(k[n],H[n])) for n,l in mask)
G=sum(max(F(0),1-16*dist(F(k[l],H[l])-F(k[n],H[n]))) for n,l in mask)
out['B2L=bG-|S|']=(lhs==16*G-len(mask))
for kk,vv in out.items(): print(kk,vv)
