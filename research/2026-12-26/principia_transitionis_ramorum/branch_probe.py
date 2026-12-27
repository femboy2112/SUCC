"""Exact induced Collatz branch marks, bipolar Gamma, and native Talisman."""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from math import gcd, comb
import json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_iterationis_gammae'))
import feedback_probe as ig
cc=ig.cc

def branch(x):
    if type(x) is not int or x<=0 or x%2==0: raise ValueError("positive odd integer")
    r=cc.valuation(x+1); b=(x+1)//2**r
    H=3**r; U=2**r; t=cc.valuation(H*b-1); P=2**(r+t)
    y=(H*b-1)//2**t; C=H-U; D=P-H
    return r,b,t,y,H,U,P,C,D

def certify(x,r,t):
    if r<1 or t<1: raise ValueError("positive depths")
    if (x+1)%2**r or (x+1)//2**r%2!=1: raise ValueError("wrong growth depth")
    b=(x+1)//2**r
    if (3**r*b-1)%2**(t+1)!=2**t: raise ValueError("wrong exit depth")
    return (3**r*b-1)//2**t

def block_word(r,t): return (1,)*(r-1)+(t+1,)

def check(x):
    r,b,t,y,H,U,P,C,D=branch(x)
    assert certify(x,r,t)==y and y%2==1 and y>0
    w,ys=cc.itinerary(x,r)
    assert w==block_word(r,t) and ys[-1]==y
    assert cc.mark(w)[:3]==(r,r+t,C)
    assert cc.decode(r,r+t,C)==w and P*y==H*x+C
    assert 2**t*(x-y)==D*b-(2**t-1)
    assert (y>x)==(D<0)
    if y==x: assert D*b==2**t-1
    s=cc.valuation(y+1); c=(y+1)//2**s
    assert H*b==1-2**t+2**(s+t)*c
    assert H*b%2**(s+t+1)==(1-2**t+2**(s+t))%2**(s+t+1)
    Q=F(1);Y=F(x+1);Z=F(x-1);N=x;Prec=1
    yforce=[Y]; zforce=[Z]
    for a,u,v in zip(w,ys,ys[1:]):
        g,aa=ig.select(N,Prec)
        assert (g,aa)==(F(1,2**a),a)
        fy=Q*(2**a-2)/4; fz=Q*(4-2**a)/4
        yforce.append(fy);zforce.append(fz)
        Y=F(3,4)*Y+fy; Z=F(3,4)*Z+fz; Q*=F(2**a,4)
        N=3*N+Prec;Prec*=2**a
        assert (Y,Z)==(Q*(v+1),Q*(v-1)) and N==Prec*v
        assert (Y-Z)/2==Q and (Y+Z)/(Y-Z)==v
    assert Q==F(P,4**r)
    assert Y==F(H*(x+1)+P-U,4**r)
    assert Z==F(H*(x-1)+2*H-U-P,4**r)
    assert cc.order(1,F(3,4),yforce)[-1]==Y
    assert cc.order(1,F(3,4),zforce)[-1]==Z
    return r,t,y,C,D

def multi(x,jmax):
    seed=x; w=(); H=P=1; C=0; Q=F(1); Y=F(x+1); Z=F(x-1)
    M=F(1); seen={x}; distinct=True; rows=[]
    for j in range(1,jmax+1):
        r,b,t,y,h,u,p,c,d=branch(x)
        w+=block_word(r,t); H,C,P=h*H,h*C+P*c,P*p
        # independently accumulate global bipolar coordinates
        Y=F(h,4**r)*Y+Q*F(p-u,4**r)
        Z=F(h,4**r)*Z+Q*F(2*h-u-p,4**r)
        Q*=F(p,4**r); M*=F(h,p)
        assert (Y,Z)==(Q*(y+1),Q*(y-1))
        assert P*y==H*seed+C and cc.mark(w)[:3]==(len(w),sum(w),C)
        assert cc.decode(len(w),sum(w),C)==w
        if y in seen or y==1: distinct=False
        if distinct:
            assert F(y+1,seed+1)**3 <= M**3*(3*j+1)
            if M**3*(3*j+1)<1: assert y<seed
        rows.append([x,r,b,t,y,c,d,str(Q),str(Y),str(Z),str(M),H,P,C])
        seen.add(y);x=y
        if x==1: break
    return rows

def talisman():
    _,R,D,_,_=list(cc.talisman_rows(200))[-1]
    moduli=[d for d in range(3,100,2) if D%d==0]
    n=0
    for x in range(1,256,2):
        r,b,t,y,H,U,P,C,delta=branch(x)
        for d in moduli:
            phase=lambda v: cc.masked_report(R,v,d)
            assert phase(y)==(pow(P,-1,d)*(H*phase(x)+phase(C)))%1
            assert phase(y+1)==(pow(P,-1,d)*(H*phase(x+1)+phase(P-U)))%1
            assert phase(y-1)==(pow(P,-1,d)*(H*phase(x-1)+phase(2*H-U-P)))%1
            assert phase(x-y)==(pow(P,-1,d)*phase((P-H)*x-C))%1
            br=2**(r+t+2)
            v=2**t*(x-y); rr=int(phase(v)*d)
            z=(v%br+br*((rr-v%br)*pow(br,-1,d)%d))%(br*d)
            assert z==v%(br*d)
            n+=1
    return n

def prime_witnesses():
    records=[]
    for d,r,t in [(5,3,2),(7,2,2),(11,11,7),(13,5,3),(17,38,23),(19,19,12),(23,7,5),(29,33,20),(31,48,29),(25,26,16),(49,30,18)]:
        H=3**r;P=2**(r+t);D=P-H
        assert t==H.bit_length()-r and D>0 and D%d==0 and (2**t-1)%d!=0
        b=pow(H,-1,2**(t+1))*(1+2**t)%2**(t+1)
        x=2**r*b-1
        assert branch(x)[:3]==(r,b,t) and branch(x)[3]<x
        # cofinal source row; genuine phase is nonzero even though D aliases
        _,R,L,_,_=list(cc.talisman_rows(5*d))[-1]
        assert L%d==0
        assert cc.masked_report(R,2**t*(x-branch(x)[3]),d)!=0
        records.append([d,r,t,b,x,branch(x)[3],(2**t-1)%d])
    return records

def clocks():
    count=0
    for m in range(3,15):
        mod=2**m; order=2**(m-2)
        orbit={pow(3,j,mod) for j in range(order)}
        assert len(orbit)==order and orbit=={i for i in range(1,mod,2) if i%8 in (1,3)}
        assert pow(3,order,mod)==1
        count+=1
    return count

def controls():
    n=0
    for x in range(1,512,2):
        r,b,t,y,*_=branch(x)
        for rr,tt in [(r+1,t),(r,t+1)]:
            try: certify(x,rr,tt)
            except ValueError: n+=1
            else: raise AssertionError("mutation accepted")
    # Counterexamples to universal branch descent or vanishing normalized energy implying raw descent.
    assert branch(31)[3]==121
    for r in range(3,100,2):
        x=2**r-1
        assert branch(x)[2]==1 and branch(x)[3]>x
    return n

def finite_shell():
    # Full joint branch word cylinder law for every resolved cell, plus tail mass.
    count=0
    for L in range(4,13):
        seeds=list(range(2**(L-1)+1,2**L,2))
        for j in range(1,4):
            obs=defaultdict(int); large=0
            for x in seeds:
                w=[];A=0
                for _ in range(j):
                    r,b,t,x,*_=branch(x);w.append((r,t));A+=r+t
                if A<=L-2:obs[tuple(w)]+=1
                else:large+=1
            for w,n in obs.items():assert F(n,len(seeds))==F(1,2**sum(r+t for r,t in w))
            ref=1-sum((F(comb(a-1,2*j-1),2**a) for a in range(2*j,L-1)),F())
            assert F(large,len(seeds))==ref
            count+=1
    return count

def run():
    seeds=list(range(1,4096,2))+[2**r-1 for r in range(2,97)]+[2**r*b-1 for r in (7,19,41,83) for b in (3,5,11,29)]
    for x in seeds:check(x)
    cases=[3,7,15,27,31,53,97,871,6171,837799,1048575]
    archives={str(x):multi(x,128) for x in cases}
    j=0
    for x in range(1,1024,2):j+=len(multi(x,12))
    return {"block_checks":len(seeds),"multi_rows":j,"archives":archives,"native_talisman":talisman(),"prime_witnesses":prime_witnesses(),"clock_checks":clocks(),"mutation_rejections":controls(),"shell_cells":finite_shell()}
if __name__=='__main__':print(json.dumps(run(),indent=2))
