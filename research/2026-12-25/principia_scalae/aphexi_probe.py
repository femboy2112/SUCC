"""Exact marked principal-unit charts and native signed BBP transport.

Complex-valued finite projection measurements are diagnostics only.
"""
from collections import defaultdict
from fractions import Fraction
from math import lcm, log
from pathlib import Path
import cmath
import importlib.util
import json

spec=importlib.util.spec_from_file_location("aureae_probe",Path(__file__).with_name("aureae_probe.py"))
AU=importlib.util.module_from_spec(spec);spec.loader.exec_module(AU)
PS=(2,3,5,7,11)
BASE={2:(5,2),3:(4,1),5:(16,1),7:(729,1),11:(1024,1)}

def ell(p,k,u):
    """Exact digit lifting of a principal unit modulo p**(k+c)."""
    g,c=BASE[p]
    a=0
    for j in range(k):
        m=p**(j+c+1)
        hits=[a+d*p**j for d in range(p) if pow(g,a+d*p**j,m)==u%m]
        if len(hits)!=1:raise ValueError("not a principal unit")
        a=hits[0]
    return a

def coefficients(p,k):
    m=p**k
    if p==2:return ((0,ell(p,k,-3)),(1,ell(p,k,-11)))
    if p==3:return ((pow(2,-1,m),0),(ell(p,k,-5),ell(p,k,-11)))
    if p==5:return ((1,ell(p,k,3**4)),(0,ell(p,k,11**4)))
    if p==7:return ((ell(p,k,2**6),1),(ell(p,k,5**6),ell(p,k,11**6)))
    # Raw first log has one extra digit; second is normalized by d.
    c=ell(p,k+1,3**10)
    assert c%11==0 and c%121!=0
    return ((1,0),(0,c//11))

def matvec(A,v,m):
    return tuple(sum(x*y for x,y in zip(row,v))%m for row in A)

def matmul(A,B,m):
    return tuple(tuple(sum(A[i][h]*B[h][j] for h in range(2))%m for j in range(2)) for i in range(2))

def inverse(A,m):
    (a,b),(c,d)=A
    t=pow(a*d-b*c,-1,m)
    return ((d*t%m,-b*t%m),(-c*t%m,a*t%m))

def chart(p,k,a,b):
    return matvec(coefficients(p,k),(a,b),p**k)

def direct(p,k,a,b):
    """Independent literal modular windows, including signed exponents."""
    if p==11:
        m=p**(k+2)
        F=ell(p,k+1,pow(2,10*a,m)*pow(3,10*b,m)%m)
        G=ell(p,k+1,pow(5,10*a,m))
        d=ell(p,k+1,5**10)
        A=G*pow(d,-1,p**(k+1))%p**(k+1)
        diff=(F-A)%p**(k+1)
        assert diff%11==0
        return A%p**k,diff//11
    _,c=BASE[p];m=p**(k+c)
    if p==2:U=pow(-3,b,m);V=pow(5,a,m)*pow(-11,b,m)%m
    elif p==3:U=pow(-2,a,m);V=pow(-5,a,m)*pow(-11,b,m)%m
    elif p==5:U=pow(2,4*a,m)*pow(3,4*b,m)%m;V=pow(11,4*b,m)
    else:U=pow(2,6*a,m)*pow(3,6*b,m)%m;V=pow(5,6*a,m)*pow(11,6*b,m)%m
    return ell(p,k,U),ell(p,k,V)

def raw11(k,a,b):
    m=11**k
    c=ell(11,k,3**10);d=ell(11,k,5**10)
    return (a+c*b)%m,d*a%m

def crt(residues,moduli):
    M=1
    for m in moduli:M*=m
    return sum(x*(M//m)*pow(M//m,-1,m) for x,m in zip(residues,moduli))%M

def recover(reports,depths):
    ms=[p**depths[p] for p in PS]
    vs=[matvec(inverse(coefficients(p,depths[p]),m),reports[p],m) for p,m in zip(PS,ms)]
    return tuple(crt([v[i] for v in vs],ms) for i in range(2))

def conjugate(p,k,A):
    m=p**k;C=coefficients(p,k)
    return matmul(matmul(C,A,m),inverse(C,m),m)

def chart_checks():
    count=0
    for p in PS:
        for k in range(1,5):
            m=p**k;C=coefficients(p,k);Ci=inverse(C,m)
            for a in (-123,-17,-1,0,1,19,101):
                for b in (-87,-11,0,1,7,113):
                    v=chart(p,k,a,b)
                    assert direct(p,k,a,b)==v
                    assert matvec(Ci,v,m)==(a%m,b%m)
                    if k>1:assert tuple(x%(m//p) for x in v)==chart(p,k-1,a,b)
                    count+=1
    for k in (1,2,3):
        assert len({raw11(k,7,8+i*11**(k-1)) for i in range(11)})==1
        assert len({chart(11,k,7,8+i*11**(k-1)) for i in range(11)})==11
    D={p:2 for p in PS};M=2310**2
    for a,b in ((-M-7,2*M+11),(0,0),(47,-513)):
        v=recover({p:chart(p,2,a,b) for p in PS},D)
        assert v==(a%M,b%M)
        assert tuple(x+M*((y-x)//M) for x,y in zip(v,(a,b)))==(a,b)
    tor={( (2*a+b)%6,(5*a+4*b)%6) for a in range(6) for b in range(6)}
    assert len(tor)==12
    return {"signed_window_roundtrips":count,"mod_p_matrices":{str(p):coefficients(p,1) for p in PS},
        "seven_birth_5":conjugate(7,1,((80,0),(0,16))),
        "seven_birth_11":conjugate(7,1,((16,0),(0,176))),
        "seven_torsion_image_size":len(tor),"raw_11_aliases":11,"rectified_11_aliases":1}

def exact_history(N):
    RP,DC,CP=AU.RP,AU.DC,AU.CP
    cut={5:RP.threshold(N,5),11:11**max(0,int(log(max(1,N/log(2+N)**2),11)))}
    H={p:RP.literal_lane_ports(N,p,cut[p]) for p in (5,11)}
    U=CP.rational_history(N)
    D={5:0,11:0};last=(0,0);steps=0;births={5:0,11:0}
    for n in range(1,N+1):
        old=D.copy()
        for p in (5,11):
            for off,w in DC.POLES:
                den=8*n-off
                if den%cut[p]==0:D[p]=max(D[p],AU.vp(den,p))
            births[p]+=D[p]>old[p]
        v=tuple(int(p**D[p]*H[p][0][n]) for p in (5,11))
        f=tuple(int(p**D[p]*H[p][1][n]) for p in (5,11))
        assert all(Fraction(t,p**D[p])==H[p][0][n] for t,p in zip(v,(5,11)))
        diag=tuple(16*p**(D[p]-old[p]) for p in (5,11))
        assert v==tuple(x*y+z for x,y,z in zip(diag,last,f))
        C=U[n]-H[5][0][n]-H[11][0][n]
        assert C+sum((Fraction(t,p**D[p]) for t,p in zip(v,(5,11))),Fraction(0))==U[n]
        for p in PS:
            k=3;m=p**k;A=((diag[0],0),(0,diag[1]))
            rhs=matvec(conjugate(p,k,A),chart(p,k,*last),m)
            assert chart(p,k,*v)==tuple((x+y)%m for x,y in zip(rhs,chart(p,k,*f)))
            steps+=1
        last=v
    return {"N":N,"exact_affine_chart_steps":steps,"envelope_births":births}

def modular_history(B,depths):
    """Independent signed lane recurrence; phase and report use same lift."""
    RP,DC=AU.RP,AU.DC
    d,q=AU.A.RN.full_lift(B,1);start=B-1-d-1;end=start+B
    cut={5:RP.threshold(B,5),11:11**max(0,int(log(max(1,B/log(2+B)**2),11)))}
    Q={p:1 for p in (5,11)}
    for p in (5,11):
        while Q[p]*p<=8*end:Q[p]*=p
        while Q[p]>8*end:Q[p]//=p
    M=lcm(*(p**depths[p] for p in PS),2,3,5,4,6,10)
    mod={p:lcm(Q[p],M) for p in (5,11)}
    state={5:0,11:0};cells=defaultdict(lambda:[0,0j]);epoch=0;sumz=0j
    # Report equivalence uses CRT + exact torsion residues: no need to
    # evaluate each invertible linear chart on each sample.
    audit={p:RP.literal_lane_ports(end-1,p,cut[p])[0] for p in (5,11)} if B<=512 else None
    for n in range(1,end):
        event=False
        for p in (5,11):
            z=0
            for off,w in DC.POLES:
                den=8*n-off
                if den%cut[p]==0:
                    event=True;r=p**AU.vp(den,p)
                    if r>1:z+=w*(Q[p]//r)*pow(den//r,-1,r)
            state[p]=(16*state[p]+z)%mod[p]
            if audit is not None:assert state[p]==int(Q[p]*audit[p][n])%mod[p]
        if n<start:continue
        if event or n==start:epoch+=1
        x=tuple(q*16*state[p]%Q[p] for p in (5,11))
        phase=cmath.exp(2j*cmath.pi*sum(y/Q[p] for y,p in zip(x,(5,11))))
        key=(epoch,state[5]%M,state[11]%M)
        cells[key][0]+=1;cells[key][1]+=phase;sumz+=phase
    assert sum(c[0] for c in cells.values())==B
    return {"B":B,"depths":depths,"report_modulus_with_torsion":M,"epochs":epoch,
        "cells":len(cells),"projection_power_numeric":sum(abs(z)**2/c for c,z in cells.values())/B,
        "unconditional_power_numeric":abs(sumz/B)**2,"calibration_only":True}

def main():
    print(json.dumps({"status":"marked local equivalence and selected primary extension; full cofactor OPEN",
        "charts":chart_checks(),"exact_history":[exact_history(N) for N in (64,256)],
        "native_report_projection":[modular_history(B,{p:1 for p in PS}) for B in (256,65536,262144)]},
        sort_keys=True,indent=2))

if __name__=="__main__":main()
