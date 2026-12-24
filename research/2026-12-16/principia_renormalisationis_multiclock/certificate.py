#!/usr/bin/env python3
"""Exact interval certificate past log(4); floating Cholesky proposes only."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path
import importlib.util
import json
import sys
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("renorm_prev",HERE.parent/"principia_activationis_multiclock/probe.py")
M=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=M
spec.loader.exec_module(M)
P,I,S,PI,LOG2=M.P,M.I,M.S,M.PI,M.LOG2
LENGTH=Q(139,100)
PERIOD=Q(6)
ALPHA=Q(13,4)
GAP=Q(1,10**14)
ETA=Q(1,10**16)
N=3300
K=64
J=4
BERN={2:Q(1,6),4:-Q(1,30),6:Q(1,42),8:-Q(1,30),10:Q(5,66),12:-Q(691,2730)}
B12BOUND=Q(128)
assert sum(abs(comb(12,k)*b) for k,b in {0:Q(1),1:-Q(1,2),**BERN}.items())<B12BOUND

@lru_cache(None)
def constant():
    n=256
    hn=sum((I.of(Q(1,k)) for k in range(1,n+1)),I.of(0))
    eg=hn-8*LOG2-Q(1,2*n)+sum((b/Q(m*n**m) for m,b in BERN.items()),Q(0))
    err=B12BOUND/(12*n**12)
    eg+=I.bounds(-err,err)
    return -eg-PI/2-3*LOG2-M.log_positive(PI)

@lru_cache(None)
def freq(n): return 2*n/PERIOD*PI

@lru_cache(None)
def gamma(n):
    t=freq(n); t2=t*t
    acc=constant()
    for j in range(K):
        a=Q(4*j+1,2)
        acc+=(2/a)*t2/(a*a+t2)
    a=Q(4*K+1,2)
    acc+=M.log_positive(1+t2/(a*a))/2 if n else I.of(0)
    acc+=(1/a)*t2/(a*a+t2)
    r,im=a/(a*a+t2),t/(a*a+t2)
    pr,pi=r,im
    for m in range(2,13):
        pr,pi=pr*r-pi*im,pr*im+pi*r
        if m in BERN:
            acc+=BERN[m]*Q(2**(m-1),m)*(2/a**m-2*pr)
    err=Q(2**13,12)*B12BOUND/a**12
    return acc+I.bounds(-err,err)

@lru_cache(None)
def phase(n,L): return M.trig_turn(n*L/(2*PERIOD))

@lru_cache(None)
def sinc(n,L):
    n=abs(n)
    return I.of(L/2) if n==0 else phase(n,L)[0]/freq(n)

def deficits(L=LENGTH):
    marks=M.marks_for(L)
    W=sum((w for _,_,_,w in marks),I.of(0))
    tail=gamma(N)-2*W
    assert tail.lo>I.of(ALPHA).hi
    bank=[]
    for n in range(N):
        g=gamma(n)
        for _,_,x,w in marks:
            g-=2*w*M.trig_turn(n*x/PERIOD)[1]
        d=Q(I.of(ALPHA).hi-g.lo,S)
        if d>0: bank.append((n,I.of(d).sqrt()))
    return bank,tail,marks

@lru_cache(None)
def shch(x):
    p,q=P.exponential(x),P.exponential(-x)
    return (p-q)/2,(p+q)/2

def image_coeff(a):
    e=P.exponential(-a*PERIOD)
    return (1 if a==Q(1,2) else e)/(1-e)

def tail_bound(L=LENGTH):
    a=Q(4*J+1,2)
    return 2*L*P.exponential(-a*(PERIOD-L))/(
        (1-P.exponential(-a*PERIOD))*(1-P.exponential(-2*(PERIOD-L))))

def inv(A):
    n=len(A)
    C=[list(row)+[I.of(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for i in range(n):
        pivot=C[i][i]
        assert pivot.lo>0
        C[i]=[x/pivot for x in C[i]]
        for j in range(n):
            if i==j: continue
            z=C[j][i]
            C[j]=[x-z*y for x,y in zip(C[j],C[i])]
    return [row[n:] for row in C]

def dot(x,y): return sum((a*b for a,b in zip(x,y)),I.of(0))

def mat_entries(bank,even,L=LENGTH,images=J):
    R=L/2
    A=I.of(ALPHA-GAP-(0 if even else ETA)); Ai=1/A
    pool=bank if even else [(n,d) for n,d in bank if n>0]
    norms=[I.of((1 if n==0 else 2)/PERIOD).sqrt() for n,_ in pool]
    w=[d for _,d in pool]
    a=[Q(4*j+1,2) for j in range(images)]
    root=[image_coeff(x).sqrt() for x in a]; sqrt2=I.of(2).sqrt()
    pos=[(t,*shch(t*R),r) for t,r in zip(a,root)]
    def s_int(t): return I.of(R) if not t else shch(t*R)[0]/t
    H=[[2*root[i]*root[j]*(s_int(x+y)+(1 if even else -1)*s_int(x-y))
        for j,y in enumerate(a)] for i,x in enumerate(a)]
    z=[]
    for (n,d),B in zip(pool,norms):
        t=freq(n); sn,cs=phase(n,L)
        z.append([2*sqrt2*B*r*((x*sh*cs+t*ch*sn) if even else
                   (x*ch*sn-t*sh*cs))/(x*x+t*t) for x,sh,ch,r in pos])
    if even:
        Ki=inv([[h+A*int(i==j) for j,h in enumerate(row)] for i,row in enumerate(H)])
        zz=[[dot(row,zj) for row in Ki] for zj in z]
    else: w+=[I.of(1)]*images
    m=len(w); b=len(pool)
    G=[[None]*m for _ in range(m)]
    for i in range(m):
        for j in range(i+1):
            if i>=b: val=H[i-b][j-b] if j>=b else z[j][i-b]
            else:
                n,_=pool[i];k,_=pool[j]
                val=norms[i]*norms[j]*(sinc(n-k,L)+(1 if even else -1)*sinc(n+k,L))
                if even: val-=dot(z[i],zz[j])
            G[i][j]=G[j][i]=int(i==j)-Ai*w[i]*w[j]*val
    return G

def verify(G,mutation=False):
    import numpy as np
    m=len(G)
    mid=np.array([[(v.lo+v.hi)/(2*S) for v in row] for row in G])
    delta=Q(1,2*10**13); scale=1<<54
    if mutation: C=np.zeros_like(mid,dtype=np.int64)
    else: C=np.rint(np.linalg.cholesky(mid-float(delta)*np.eye(m))*scale).astype(np.int64)
    base=1<<18
    limbs=[C%base,(C//base)%base,C//(base*base)]
    mx=max(int(np.max(np.abs(x))) for x in limbs)
    assert m*mx**2<2**63
    products={(i,j):limbs[i]@limbs[j].T for i in range(3) for j in range(i,3)}
    def gram(i,j):
        v=0
        for k in range(3):
            for l in range(k,3):
                A=products[k,l]
                v+=base**(k+l)*(int(A[i,j])+(int(A[j,i]) if k!=l else 0))
        return v
    common=scale*scale
    assert common%S==0
    mul=common//S; ds=I.of(delta); worst=0
    for i,row in enumerate(G):
        total=0
        for j,g in enumerate(row):
            g=g-(ds if i==j else 0); h=gram(i,j)
            total+=max(abs(g.lo*mul-h),abs(g.hi*mul-h))
        worst=max(total,worst)
    for i,j in [(0,0),(m-1,0),(m-1,m-1),(m//2,m//3)]:
        assert gram(i,j)==sum(int(x)*int(y) for x,y in zip(C[i],C[j]))
    return {"dimension":m,"delta":str(delta),"factor_scale":str(scale),
            "max_residual_row_sum":str(Q(worst,common)),
            "residual_display":float(Q(worst,common)),
            "certified":Q(worst,common)<delta,
            "minimum_eigenvalue_float_diagnostic":float(np.linalg.eigvalsh(mid)[0])}

def main():
    assert PERIOD>2*LENGTH and tail_bound().hi<I.of(ETA).lo
    bank,tail,marks=deficits()
    print("bank",len(bank),"tail",tail.display(16),flush=True)
    data={"length":str(LENGTH),"period":str(PERIOD),"alpha":str(ALPHA),
          "gap":str(GAP),"eta_odd":str(ETA),"eta_even":"0","tail_n":N,
          "image_rungs":J,"tail_gamma_lower":tail.interval(),
          "image_tail":tail_bound().interval(),
          "source_marks":[[p,k] for p,k,_,_ in marks],"no_zeros_used":True}
    for even in (True,False):
        G=mat_entries(bank,even)
        name="even" if even else "odd"
        data[name]=verify(G)
        print(name,data[name],flush=True)
        assert data[name]["certified"]
        assert not verify(G,mutation=True)["certified"]
        data[name+"_zero_witness_rejected"]=True
    import numpy as np
    G0=mat_entries(bank,True,images=1)
    mid=np.array([[(v.lo+v.hi)/(2*S) for v in row] for row in G0])
    evals,evecs=np.linalg.eigh(mid)
    data["one_image_min_eigenvalue_float_diagnostic"]=float(evals[0])
    # Float finds the vector; interval quadratic evaluation certifies the
    # insufficiency of this *lower model*, not negativity of the true Q.
    v=[Q(int(round(float(x)*(1<<40))),1<<40) for x in evecs[:,0]]
    ray=sum((v[i]*v[j]*G0[i][j] for i in range(len(v)) for j in range(len(v))),I.of(0))
    assert ray.hi<0
    data["one_image_negative_schur_rayleigh_interval"]=ray.interval()
    # Independent earlier order-eight enclosure at same physical frequencies.
    for n in [0,1,7,50,3300]:
        g0,g1=M.gamma(2*n),gamma(n)
        assert g0.lo<=g1.hi and g1.lo<=g0.hi
    data["gamma_donor_overlap_indices"]=[0,1,7,50,3300]
    rounded=2*Q(P.round_log(2,Q(1,16)),16)
    assert rounded==Q(11,8)<Q(69,50) and (2*LOG2).lo>I.of(Q(69,50)).hi
    data["rounded_second_winding_premature_activation"]=str(rounded)
    for n in [1,7,50]:
        c1=M.trig_turn(n*LOG2/PERIOD)[1]
        c2=M.trig_turn(2*n*LOG2/PERIOD)[1]
        cc=2*c1*c1-1
        assert cc.lo<=c2.hi and c2.lo<=cc.hi
    data["double_winding_phase_identity_indices"]=[1,7,50]
    data["matched_non_euler"]=M.matched_non_euler()
    assert [x[:2] for x in M.marks_for(LENGTH,fake6=True)]==[x[:2] for x in marks]
    assert [x[:2] for x in M.marks_for(Q(9,5),fake6=True) if x[0]==6]==[(6,1)]
    assert all(b[3].hi<a[3].lo for a,b in zip(marks,M.marks_for(LENGTH,wrong_half=True)))
    data["controls"]={"fake6_outside":True,"fake6_larger_window":True,"wrong_half_changed":True}
    (HERE/"certificate.json").write_text(json.dumps(data,indent=2)+"\n")
    print("CERTIFIED",flush=True)

if __name__=="__main__": main()
