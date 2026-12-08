"""Exact BBP horizon branch excess, two independent arithmetic paths."""
from math import isqrt, prod
from fractions import Fraction as F
import json

def run():
    Bs=[63,127,259,509,1021,2049,4099,8193]
    end=2*Bs[-1]; M=end+36; lim=8*M
    sieve=bytearray(b'\1')*(lim+1);sieve[:2]=b'\0\0'
    for p in range(2,isqrt(lim)+1):
        if sieve[p]:sieve[p*p::p]=b'\0'*((lim-p*p)//p+1)
    powers=[]
    for p in range(3,lim+1,2):
        if sieve[p]:
            a=p
            while a*p<=lim:a*=p
            powers.append(a)
    L=prod(powers)
    def force(n):return (120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
    low=0
    for n in range(1,M+1):
        a,d=force(n);low+=(a<<(4*(M-n)))//d
    # Each floor costs <1 scaled unit. The remaining scaled tail is <1.
    width=M+1
    raw=[0];x=0
    for n in range(1,end+1):
        v=8*(L//(8*n-7))-L//(2*n-1)-2*(L//(8*n-3))-L//(4*n-1)
        assert v%2==0
        x=(16*x+v//2)%L;raw.append(x)
    f=F(0)
    for n in range(1,256):
        r=F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
        assert r==F(*force(n))
        f=(16*f+r)%1
        assert f==F(raw[n],L)
    def truebin(n,q):
        D=1<<(4*(M-n));z=low&(D-1)
        a=q*z//D;c=q*(z+width)//D
        return a if a==c else None
    def stat(t,q):
        u=[sum(t[v::q]) for v in range(q)]
        J=sum(x*x for x in t);S=sum(x*x for x in u)
        return q*(16*J-S),J,S,u
    result=[];pairs=cuts=energy_checks=shift_checks=primary_checks=0
    inv16=pow(L,-1,16)
    for n in range(1,256):
        for r in range(1,5):
            m=16**r; A,Y=divmod(m*raw[n],L)
            assert A==(-Y*pow(L,-1,m))%m
            primary_checks+=1
    for B in Bs:
        qp=1
        while qp*16<=isqrt(B):qp*=16
        for q in sorted({isqrt(B),qp}):
            rawt=[0]*(16*q);ct=[0]*(16*q);cur=[0]*q;items=[];diff=bd=fd=unresolved=0
            for n in range(B,2*B):
                x=raw[n+1];j=16*q*x//L;k=truebin(n+1,16*q);f=truebin(n+1,q)
                if k is None or f is None:unresolved+=1;continue
                assert j//q==16*x//L and j%q==q*((16*x)%L)//L
                assert k//16==f
                assert j//q==(-((16*x)%L)*inv16)%16
                primary_checks+=1
                cuts+=1;rawt[j]+=1;ct[k]+=1;cur[f]+=1;items.append(j)
                diff+=j!=k;bd+=j//q!=k//q;fd+=j%q!=k%q
            assert not unresolved
            E,J,S,u=stat(rawt,q);Ec,Jc,Sc,uc=stat(ct,q)
            assert E>=0 and Ec>=0 and sum(rawt)==B==sum(ct)
            if B<=127:
                brute=sum((16*(j==k)-1) for j in items for k in items if j%q==k%q)
                assert q*brute==E;pairs+=B*B
            nxt=[0]*q
            for n in range(B,2*B):nxt[truebin(n+2,q)]+=1
            assert nxt==uc;shift_checks+=q
            cur[truebin(B+1,q)]-=1;cur[truebin(2*B+1,q)]+=1
            assert cur==nxt;shift_checks+=q
            cur[truebin(B+1,q)]+=1;cur[truebin(2*B+1,q)]-=1
            Sb=sum(c*c for c in cur)
            assert abs(q*(Sc-Sb))<=2*q*B
            assert q*(16*Jc-Sb)-Ec==q*(Sc-Sb);energy_checks+=2
            result.append(dict(B=B,q=q,rawExcess=str(F(E,B*B)),completedExcess=str(F(Ec,B*B)),rawDisplay=E/B**2,completedDisplay=Ec/B**2,diagonalDisplay=q*15/B,rawFutureEnergy=q*S/B**2,diff=diff,branchDiff=bd,futureDiff=fd,unresolved=unresolved,occupiedFuture=sum(c>0 for c in uc)))
    return dict(sourceTerms=M,commonDenominatorBits=L.bit_length(),fractionComparisons=510,primaryChecks=primary_checks,cuts=cuts,pairs=pairs,energyChecks=energy_checks,shiftChecks=shift_checks,rows=result)
if __name__=='__main__':print(json.dumps(run(),indent=2))
